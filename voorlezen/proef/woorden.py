import json, os, re, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
HIER = Path(__file__).resolve().parent
sys.path[:0] = [str(HIER.parent), str(HIER)]
import maak_audio as M
import azure.cognitiveservices.speech as sdk
STEM = M.INST["stem"]
T = {
 "gedownloade": ["Open het %s bestand." % w for w in ("gedownloade", "gedaunloode", "gedaunlode", "ge-downloade", "gedaun-loode")],
 "downloadde": ["Klik op het bestand dat je net %s." % w for w in ("downloadde", "daunloodde", "daunlode", "daun-loodde", "downloade")],
 "tagnaam": ["Naast de %s en de class bestaat er ook nog een ID." % w for w in ("tagnaam", "tag-naam", "tag naam", "tagname", "tek-naam")] + ["Tag-naam", "tag naam", "Tek-naam"],
 "stap": ["Stap 2: Live Server-extensie installeren in VS Code", "Stap 2: Live Server extensie installeren in VS Code", "Stap 2. De Live Server-extensie installeren in VS Code.", "Stap twee: Live Server-extensie installeren in VS Code."],
 "code": ["Dus h1 wordt slash h1.", "Zet daaronder een P met een zin over jezelf.", "Elke L I is één list item: een regel met een bolletje ervoor.", "De closing tag is dezelfde tag, met een slash direct na de kleiner dan.", "Een image: image tag. source is de bestandsnaam van je foto. alt beschrijft wat erop staat.", "Geef de body een achtergrondkleur met background color en je h1 een andere tekstkleur met color.", "Kies de rule met de juiste value en property.", "Je heading heeft een margin, een border en padding."],
}
config = sdk.SpeechConfig(subscription=os.environ["AZURE_SPEECH_KEY"].strip(), region=os.environ["AZURE_SPEECH_REGION"].strip())
config.set_speech_synthesis_output_format(sdk.SpeechSynthesisOutputFormat.Audio24Khz48KBitRateMonoMp3)
(HIER / "audio").mkdir(exist_ok=True)
def doe(k):
    n, i, t = k
    ssml = f'<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US"><voice name="{STEM}"><lang xml:lang="nl-NL">{t}</lang></voice></speak>'
    r = M.spreek_in({"ssml": ssml, "tekst": t, "delen": [], "plekken": []}, sdk, config)
    f = f"voorlezen/proef/audio/w-{n}-{i}.mp3"; (M.ROOT / f).write_bytes(r[0])
    return {"woord": n, "tekst": t, "mp3": f, "runs": []}
with ThreadPoolExecutor(4) as p:
    json.dump(list(p.map(doe, [(n, i, t) for n, l in T.items() for i, t in enumerate(l)])), open("/tmp/k.json", "w"), ensure_ascii=False)
