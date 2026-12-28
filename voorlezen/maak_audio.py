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

from tekst import lees_pagina, maak_ssml

ROOT = Path(__file__).resolve().parent.parent
UIT = ROOT / "assets" / "voorlezen"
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


def spreek_in(stuk, sdk, config):
    """Geeft (mp3, duur, tijden); tijden = [[begin, eind, van, tot], ...] per woord."""
    for poging in range(3):
        gehoord = []
        maker = sdk.SpeechSynthesizer(speech_config=config, audio_config=None)
        maker.synthesis_word_boundary.connect(lambda e: gehoord.append(
            (e.text, e.text_offset, e.audio_offset / 1e7, e.duration.total_seconds(), e.boundary_type.name)))
        r = maker.speak_ssml_async(stuk["ssml"]).get()
        if r.reason == sdk.ResultReason.SynthesizingAudioCompleted and r.audio_data:
            break
        d = r.cancellation_details
        fout = f"{d.reason} {d.error_details}".replace(os.environ["AZURE_SPEECH_KEY"].strip(), "***")
    else:
        raise RuntimeError(f"{stuk['tekst'][:50]!r}: {fout}")
    tijden = {}
    for plek, start, duur in koppel([g for g in gehoord if g[4] == "Word"], stuk):
        for a, b, i in stuk["plekken"]:
            if a <= plek < b:
                van, tot = tijden.get(i, (start, 0))
                tijden[i] = (min(van, start), max(tot, start + duur))
                break
    rij = [[*stuk["delen"][i][:2], round(v, 2), round(t, 2)] for i, (v, t) in sorted(tijden.items())]
    return r.audio_data, round(r.audio_duration.total_seconds(), 2), rij


def main():
    paginas = verzamel()
    audio = UIT / "audio"
    audio.mkdir(parents=True, exist_ok=True)
    bekend = {}
    for pad in UIT.glob("module-*/*.json"):
        for s in json.loads(pad.read_text(encoding="utf-8"))["stukken"]:
            bekend[s["code"]] = s
    bekend = {c: s for c, s in bekend.items() if (audio / f"{c}.mp3").exists()}

    te_doen, tekens, later = {}, 0, []
    for naam, rij in paginas.items():
        nieuw = {s["code"]: s for s in rij if s["code"] not in bekend and s["code"] not in te_doen}
        kost = sum(betaald(s["ssml"]) for s in nieuw.values())
        if later or tekens + kost > INST["max_tekens_per_keer"]:
            if nieuw:
                later.append((naam, kost))
            continue
        te_doen.update(nieuw)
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
        with ThreadPoolExecutor(4) as pool:
            for s, klus in [(s, pool.submit(spreek_in, s, sdk, config)) for s in te_doen.values()]:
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
