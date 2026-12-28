"""Controle met spraakherkenning: in welke taal klinkt elk stuk?

Knipt de audio met de woordtijden in Nederlandse en Engelse stukken en vraagt
Whisper hoe Nederlands of Engels elk stuk klinkt. Schrijft ook uit wat Whisper hoort.
"""
import json, re, subprocess, sys
from pathlib import Path
import numpy as np
from faster_whisper import WhisperModel

HIER = Path(__file__).resolve().parent
model = WhisperModel(sys.argv[3] if len(sys.argv) > 3 else "small", device="cpu", compute_type="int8", cpu_threads=4)


def geluid(pad):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(pad), "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32)


def taal(x):
    _, _, alle = model.detect_language(x)
    k = dict(alle)
    nl, en = k.get("nl", 0) + k.get("af", 0), k.get("en", 0)
    return round(nl / (nl + en + 1e-9), 2)


klussen = json.load(open(sys.argv[1], encoding="utf8"))
uit = []
for k in klussen:
    x = geluid(HIER.parent.parent / k["mp3"])
    stukken = []
    for t, tekst, a, b in k["runs"]:
        s = x[int(max(0, a - .05) * 16000):int((b + .08) * 16000)]
        stukken.append([t, tekst, round(b - a, 2), taal(s) if len(s) > 8000 else None])
    segs, _ = model.transcribe(x, language="nl", beam_size=3, condition_on_previous_text=False)
    uit.append({**{n: k[n] for n in k if n != "runs"}, "nl": taal(x), "stukken": stukken, "gehoord": " ".join(s.text.strip() for s in segs)})
    print(uit[-1]["nl"], uit[-1]["gehoord"][:120], flush=True)
json.dump(uit, open(sys.argv[2], "w", encoding="utf8"), ensure_ascii=False, indent=0)
