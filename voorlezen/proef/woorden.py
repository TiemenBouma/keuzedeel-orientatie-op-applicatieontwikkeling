import json, os, re, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
HIER = Path(__file__).resolve().parent
sys.path[:0] = [str(HIER.parent), str(HIER)]
import maak_audio as M
import azure.cognitiveservices.speech as sdk
STEM = M.INST["stem"]
T = ['functie', 'marge', 'rand', 'aanwijzer', 'opmaakblad', 'programmaatje', 'doos, vak', 'versiering', 'tussenruimte', 'menubalk', 'omslagpunt', 'submap', 'deel, sectie', 'kolom', 'Hoe vaak?', 'De hoofdinhoud', 'Onthoud', 'C. hekje card', 'A. font size', 'C. In de head', 'B. padding', 'B. nav', 'C. alleen links', 'D. Een div', 'niets']
DRAAG = {"kaal": "", "nederlands": "In het Nederlands zeg je: ", "luister": "Luister goed naar het volgende antwoord: "}
config = sdk.SpeechConfig(subscription=os.environ["AZURE_SPEECH_KEY"].strip(), region=os.environ["AZURE_SPEECH_REGION"].strip())
config.set_speech_synthesis_output_format(sdk.SpeechSynthesisOutputFormat.Audio24Khz48KBitRateMonoMp3)
(HIER / "audio").mkdir(exist_ok=True)
import subprocess, shutil
def doe(k):
    d, i, t = k
    kop = f'<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US"><voice name="{STEM}"><lang xml:lang="nl-NL">{DRAAG[d]}'
    ssml = kop + t + "</lang></voice></speak>"
    r = M.spreek_in({"ssml": ssml, "tekst": t, "delen": [(0, len(t), 0)], "plekken": [(len(kop), len(kop) + len(t), 0)]}, sdk, config)
    van = r[2][0][2] if DRAAG[d] else 0
    ruw = f"/tmp/{d}-{i}.mp3"; open(ruw, "wb").write(r[0])
    f = f"voorlezen/proef/audio/k-{d}-{i:02d}.mp3"
    if van: subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(max(0, van - .06)), "-i", ruw, "-af", "afade=t=in:d=0.03", "-b:a", "48k", str(M.ROOT / f)], check=True)
    else: shutil.copy(ruw, M.ROOT / f)
    return {"woord": d, "tekst": t, "mp3": f, "runs": []}
with ThreadPoolExecutor(4) as p:
    json.dump(list(p.map(doe, [(d, i, t) for d in DRAAG for i, t in enumerate(T)])), open("/tmp/k.json", "w"), ensure_ascii=False)
