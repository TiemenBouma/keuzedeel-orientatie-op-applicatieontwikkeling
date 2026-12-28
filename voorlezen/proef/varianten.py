"""Spreekt een paar alinea's op verschillende manieren in, om te vergelijken."""
import html, json, os, re, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
HIER = Path(__file__).resolve().parent
sys.path[:0] = [str(HIER.parent), str(HIER)]
import maak_audio as M
from klussen import runs
STEM = M.INST["stem"]
KOP = '<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="{}">'
ZOEK = ["Dat is Extensions", "Start VS Code. Je ziet", "Open VS Code. Kijk", "Klik op Install", "Er zijn meer extensions", "Dat is Explorer",
        "Geen www", "Yes, I trust", "Een browser is het programma", "Google Chrome", "Zoek op", "Stap 2", "Open het gedownloade",
        "In deze cursus gebruik je Chrome", "VS Code is gratis", "Maak met New Folder"]


def taalruns(stuk):
    s = stuk["ssml"].split(f'<voice name="{STEM}">')[1]
    return re.findall(r'<lang xml:lang="(..)-..">(.*?)</lang>', s)


def bouw(naam, stuk):
    r, L = taalruns(stuk), '<lang xml:lang="{}">{}</lang>'.format
    c = {"nl": "nl-NL", "en": "en-US"}
    if naam == "A-nu":
        return stuk["ssml"]
    if naam == "B-nl-basis":
        b, k = "".join(L("en-US", t) if l == "en" else t for l, t in r), "nl-NL"
    if naam == "C-genest":
        b, k = L("nl-NL", "".join(L("en-US", t) if l == "en" else t for l, t in r)), "en-US"
    if naam == "D-los":
        return KOP.format("en-US") + "".join(f'<voice name="{STEM}">{L(c[l], t)}</voice>' for l, t in r) + "</speak>"
    if naam == "E-gewoon":
        b, k = L("nl-NL", "".join(t for _, t in r)), "en-US"
    return KOP.format(k) + f'<voice name="{STEM}">{b}</voice></speak>'


import azure.cognitiveservices.speech as sdk
config = sdk.SpeechConfig(subscription=os.environ["AZURE_SPEECH_KEY"].strip(), region=os.environ["AZURE_SPEECH_REGION"].strip())
config.set_speech_synthesis_output_format(sdk.SpeechSynthesisOutputFormat.Audio24Khz48KBitRateMonoMp3)
P = [s for n in ("module-1/blok-1",) for s in M.verzamel()[n]]
kies = [next(s for s in P if z in s["tekst"]) for z in ZOEK]
(HIER / "audio").mkdir(exist_ok=True)
lijst, tekens = [], 0


def doe(v, i, s):
    ssml = bouw(v, s)
    # woordplekken opnieuw bepalen in deze ssml
    plek, zoek = [], 0
    for a, b, d in s["plekken"]:
        t = s["ssml"][a:b]
        if not t.strip():
            continue
        p = ssml.index(t, zoek)
        plek.append((p, p + len(t), d)); zoek = p + len(t)
    try:
        return v, i, s, ssml, M.spreek_in({**s, "ssml": ssml, "plekken": plek}, sdk, config)
    except RuntimeError as e:
        return v, i, s, ssml, str(e)


with ThreadPoolExecutor(4) as pool:
    for v, i, s, ssml, r in pool.map(lambda x: doe(*x), [(v, i, s) for v in ("A-nu", "B-nl-basis", "C-genest", "D-los", "E-gewoon") for i, s in enumerate(kies)]):
        if isinstance(r, str):
            print("FOUT", v, i, r[:300]); continue
        tekens += M.betaald(ssml)
        f = f"voorlezen/proef/audio/{v}-{i:02d}.mp3"
        (M.ROOT / f).write_bytes(r[0])
        lijst.append({"variant": v, "i": i, "tekst": re.sub(r"\s+", " ", s["tekst"]).strip(), "duur": r[1], "mp3": f, "runs": runs(s, r[2])})
json.dump(lijst, open("/tmp/k.json", "w", encoding="utf8"), ensure_ascii=False)
print(len(lijst), "opnames", tekens, "tekens", f"${tekens * 15 / 1e6:.2f}")
