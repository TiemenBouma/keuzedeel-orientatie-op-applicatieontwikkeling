"""Maakt de voorleesaudio. Alleen nieuwe of gewijzigde alinea's gaan naar Azure.

    python voorlezen/maak_audio.py          audio maken (sleutel nodig)
    python voorlezen/maak_audio.py --tel    alleen tellen wat het zou kosten

Elke alinea krijgt een code op basis van tekst, stem en uitspraak. Bestaat
assets/voorlezen/audio/<code>.mp3 al, dan wordt die alinea niet opnieuw gemaakt.
"""
import hashlib
import html
import json
import os
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from difflib import SequenceMatcher
from pathlib import Path

import numpy as np

from tekst import lees_pagina, maak_ssml, twee_stemmen

ROOT = Path(__file__).resolve().parent.parent
UIT = ROOT / "assets" / "voorlezen"
HZ = 24000
VERTRAGING = 0.04  # mp3 begint met een fractie stilte
INST = json.loads((ROOT / "voorlezen" / "instellingen.json").read_text(encoding="utf-8"))


def volgorde(pad):
    """Start en blokken eerst, daarna de eindopdracht en de naslagpagina's."""
    m = re.match(r"blok-(\d+)", pad.stem)
    if pad.stem == "index":
        return 0, 0
    if m:
        return 1, int(m[1])
    return 2, ["eindopdracht", "werkt-het-niet", "naslag", "vaktermen"].index(pad.stem) if pad.stem in ("eindopdracht", "werkt-het-niet", "naslag", "vaktermen") else 9


def betaald(ssml):
    """Microsoft rekent alles behalve de speak- en voice-tags."""
    return len(re.sub(r"</?(?:speak|voice)[^>]*>", "", ssml))


def verzamel():
    paginas = {}
    for nr in INST["modules"]:
        for pad in sorted((ROOT / f"module-{nr}").glob("*.html"), key=volgorde):
            rij = []
            for tekst, delen in lees_pagina(pad):
                ssml, plekken = maak_ssml(tekst, delen, INST["stem"])
                code = hashlib.sha1(ssml.encode()).hexdigest()[:12]
                if nr in INST["twee_stemmen"]["modules"]:
                    runs = twee_stemmen(tekst, delen)
                    kern = json.dumps([INST["twee_stemmen"], [r[:2] for r in runs]], ensure_ascii=False)
                    code = hashlib.sha1(kern.encode()).hexdigest()[:12]
                    rij.append({"tekst": tekst, "code": code, "runs": runs, "delen": delen})
                    continue
                rij.append({"tekst": tekst, "code": code, "ssml": ssml, "plekken": plekken, "delen": delen})
            paginas[f"module-{nr}/{pad.stem}"] = rij
    return paginas


def koppel(gehoord, stuk):
    """Zoekt bij elk gehoord woord de plek in de SSML: (plek, start, duur)."""
    ssml = stuk["ssml"]
    if all(ssml[g[1]:].startswith(html.escape(g[0], quote=False)) for g in gehoord):
        return [(g[1], g[2], g[3]) for g in gehoord]
    # Azure geeft soms een verkeerde plek: leg dan de woorden op volgorde naast elkaar
    print("plekken hersteld:", stuk["tekst"][:60].strip(), [(g[0], g[1]) for g in gehoord])
    wil = [(m[0].lower(), a + m.start()) for a, b, _ in stuk["plekken"] for m in re.finditer(r"\w+", html.unescape(ssml[a:b]))]
    heb = [(w.lower(), g) for g in gehoord for w in re.findall(r"\w+", g[0])]
    paren = SequenceMatcher(None, [w for w, _ in wil], [w for w, _ in heb], autojunk=False).get_matching_blocks()
    return [(wil[p.a + k][1], heb[p.b + k][1][2], heb[p.b + k][1][3]) for p in paren for k in range(p.size)]


# ---------- twee stemmen in een alinea ----------

def fragment(taal, tekst):
    """Wat er naar de stem gaat. Een Engelse term gaat zonder leesteken, zodat hij maar een keer nodig is."""
    t = tekst.strip()
    return re.sub(r"^\W+|[^\w?]+$", "", t) if taal == "en" else t


def fragment_ssml(taal, tekst):
    t = html.escape(tekst, quote=False)
    stem = INST["stem"] if taal == "en" else INST["twee_stemmen"]["nederlands"]
    if taal == "en":
        t = f'<lang xml:lang="en-US">{t}</lang>'
    return ('<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="' + ("en-US" if taal == "en" else "nl-NL")
            + f'"><voice name="{stem}">{t}</voice></speak>')


def knip(pcm):
    """Haalt de stilte aan het begin en eind weg: (geluid, seconden eraf aan het begin)."""
    luid = np.flatnonzero(np.abs(pcm) > 0.008)
    if not len(luid):
        return pcm, 0
    a, b = max(0, luid[0] - int(.02 * HZ)), min(len(pcm), luid[-1] + int(.04 * HZ))
    stuk = pcm[a:b].copy()
    n = min(len(stuk), int(.008 * HZ))
    stuk[:n] *= np.linspace(0, 1, n)
    stuk[-n:] *= np.linspace(1, 0, n)
    return stuk, a / HZ


def voeg_samen(stuk, klanken):
    """Zet de stukken van Fenna en Ava achter elkaar: (mp3, duur, tijden)."""
    import lameenc
    geluid, nu, tijden = [], 0.0, {}
    for n, (taal, tekst, plekken) in enumerate(stuk["runs"]):
        kaal = fragment(taal, tekst)
        pcm, gehoord = klanken[taal, kaal]
        pcm, eraf = knip(pcm)
        if taal == "en":
            pcm = np.clip(pcm * INST["twee_stemmen"]["volume_engels"], -1, 1)
        ssml = fragment_ssml(taal, kaal)
        # plekken in de alinea omrekenen naar plekken in dit fragment
        kop = ssml.index(html.escape(kaal, quote=False))
        schuif = tekst.index(kaal)
        esc = lambda k: len(html.escape(tekst[schuif:schuif + max(0, min(len(kaal), k - schuif))], quote=False))
        hier = [(kop + esc(a), kop + esc(b), i) for a, b, i in plekken]
        for plek, start, duur in koppel(gehoord, {"ssml": ssml, "plekken": hier, "tekst": kaal}):
            for a, b, i in hier:
                if a <= plek < b:
                    t = nu + start - eraf + VERTRAGING
                    van, tot = tijden.get(i, (t, 0))
                    tijden[i] = (min(van, t), max(tot, t + duur))
                    break
        slot = tekst.rstrip()
        rust = 0 if n == len(stuk["runs"]) - 1 else .32 if re.search(r"[.!?:]\W*$", slot) else .16 if re.search(r"[,;]\W*$", slot) else .05
        geluid += [pcm, np.zeros(int(rust * HZ), np.float32)]
        nu += len(pcm) / HZ + rust
    alles = np.concatenate(geluid + [np.zeros(int(.2 * HZ), np.float32)])
    lame = lameenc.Encoder()
    lame.set_bit_rate(48); lame.set_in_sample_rate(HZ); lame.set_channels(1); lame.set_quality(2); lame.silence()
    mp3 = bytes(lame.encode((alles * 32767).astype(np.int16).tobytes()) + lame.flush())
    rij = [[*stuk["delen"][i][:2], round(max(0, v), 2), round(t, 2)] for i, (v, t) in sorted(tijden.items())]
    return mp3, round(len(alles) / HZ, 2), rij


def spreek(ssml, sdk, config, naam):
    """Stuurt een stuk naar Azure: (audio, duur, [(woord, plek, start, duur, soort), ...])"""
    for poging in range(3):
        gehoord = []
        maker = sdk.SpeechSynthesizer(speech_config=config, audio_config=None)
        maker.synthesis_word_boundary.connect(lambda e: gehoord.append(
            (e.text, e.text_offset, e.audio_offset / 1e7, e.duration.total_seconds(), e.boundary_type.name)))
        r = maker.speak_ssml_async(ssml).get()
        if r.reason == sdk.ResultReason.SynthesizingAudioCompleted and r.audio_data:
            return r.audio_data, r.audio_duration.total_seconds(), gehoord
        d = r.cancellation_details
        fout = f"{d.reason} {d.error_details}".replace(os.environ["AZURE_SPEECH_KEY"].strip(), "***")
    raise RuntimeError(f"{naam[:50]!r}: {fout}")


def spreek_in(stuk, sdk, config):
    """Geeft (mp3, duur, tijden); tijden = [[begin, eind, van, tot], ...] per woord."""
    data, totaal, gehoord = spreek(stuk["ssml"], sdk, config, stuk["tekst"])
    tijden = {}
    for plek, start, duur in koppel([g for g in gehoord if g[4] == "Word"], stuk):
        for a, b, i in stuk["plekken"]:
            if a <= plek < b:
                van, tot = tijden.get(i, (start, 0))
                tijden[i] = (min(van, start), max(tot, start + duur))
                break
    rij = [[*stuk["delen"][i][:2], round(v, 2), round(t, 2)] for i, (v, t) in sorted(tijden.items())]
    return data, round(totaal, 2), rij


def main():
    paginas = verzamel()
    audio = UIT / "audio"
    audio.mkdir(parents=True, exist_ok=True)
    bekend = {}
    for pad in UIT.glob("module-*/*.json"):
        for s in json.loads(pad.read_text(encoding="utf-8"))["stukken"]:
            bekend[s["code"]] = s
    bekend = {c: s for c, s in bekend.items() if (audio / f"{c}.mp3").exists()}

    te_doen, tekens, later, fragmenten = {}, 0, [], set()
    for naam, rij in paginas.items():
        nieuw = {s["code"]: s for s in rij if s["code"] not in bekend and s["code"] not in te_doen}
        frag = {(t, fragment(t, x)) for s in nieuw.values() if "runs" in s for t, x, _ in s["runs"]} - fragmenten
        kost = sum(betaald(s["ssml"]) for s in nieuw.values() if "ssml" in s) + sum(betaald(fragment_ssml(*f)) for f in frag)
        if later or tekens + kost > INST["max_tekens_per_keer"]:
            if nieuw:
                later.append((naam, kost))
            continue
        te_doen.update(nieuw)
        fragmenten |= frag
        tekens += kost
    prijs = INST["dollar_per_miljoen_tekens"] / 1e6
    print(f"Nieuw: {len(te_doen)} alinea's, {tekens} tekens, ongeveer ${tekens * prijs:.2f}")
    if later:
        n = sum(k for _, k in later)
        print(f"Door de limiet nog niet: {', '.join(p for p, _ in later)} ({n} tekens, ongeveer ${n * prijs:.2f})")
    if "--tel" in sys.argv:
        return 0

    fouten = 0
    if te_doen:
        import azure.cognitiveservices.speech as sdk
        config = sdk.SpeechConfig(subscription=os.environ["AZURE_SPEECH_KEY"].strip(), region=os.environ["AZURE_SPEECH_REGION"].strip())
        config.set_speech_synthesis_output_format(sdk.SpeechSynthesisOutputFormat.Audio24Khz48KBitRateMonoMp3)
        ruw = sdk.SpeechConfig(subscription=os.environ["AZURE_SPEECH_KEY"].strip(), region=os.environ["AZURE_SPEECH_REGION"].strip())
        ruw.set_speech_synthesis_output_format(sdk.SpeechSynthesisOutputFormat.Raw24Khz16BitMonoPcm)

        def haal(f):
            data, _, gehoord = spreek(fragment_ssml(*f), sdk, ruw, f[1])
            return np.frombuffer(data, np.int16).astype(np.float32) / 32768, [g for g in gehoord if g[4] == "Word"]

        with ThreadPoolExecutor(4) as pool:
            klanken = dict(zip(fragmenten, pool.map(haal, fragmenten)))
            for s, klus in [(s, pool.submit(voeg_samen, s, klanken) if "runs" in s else pool.submit(spreek_in, s, sdk, config)) for s in te_doen.values()]:
                try:
                    mp3, duur, tijden = klus.result()
                except RuntimeError as e:
                    fouten += 1
                    print("MISLUKT", e)
                    continue
                (audio / f"{s['code']}.mp3").write_bytes(mp3)
                bekend[s["code"]] = {"code": s["code"], "duur": duur, "woorden": tijden}

    # per pagina een lijst; een alinea zonder audio staat er niet in
    gebruikt = set()
    for pad in UIT.glob("module-*/*.json"):
        if f"{pad.parent.name}/{pad.stem}" not in paginas:
            pad.unlink()
    for naam, rij in paginas.items():
        stukken = [{"code": s["code"], "tekst": s["tekst"], "duur": bekend[s["code"]]["duur"], "woorden": bekend[s["code"]]["woorden"]}
                   for s in rij if s["code"] in bekend]
        gebruikt |= {s["code"] for s in stukken}
        pad = UIT / f"{naam}.json"
        if len(stukken) < 0.8 * len(rij):  # nog niet klaar: dan geen voorleesknop
            pad.unlink(missing_ok=True)
            continue
        pad.parent.mkdir(exist_ok=True)
        regels = ",\n".join(json.dumps(s, ensure_ascii=False, separators=(",", ":")) for s in stukken)
        pad.write_text(f'{{"stukken":[\n{regels}\n]}}\n', encoding="utf-8")
    for mp3 in audio.glob("*.mp3"):
        if mp3.stem not in gebruikt:
            mp3.unlink()  # oude audio van gewijzigde of verwijderde tekst
    print(f"Klaar: {len(gebruikt)} alinea's met audio, {fouten} mislukt")
    return 1 if fouten else 0


if __name__ == "__main__":
    sys.exit(main())
