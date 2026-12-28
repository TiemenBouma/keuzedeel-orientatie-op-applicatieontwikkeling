"""Vijf alinea's uit module 5: Fenna met Ava voor de Engelse termen, en Fenna alleen."""
import json, os, re, sys
from pathlib import Path
HIER = Path(__file__).resolve().parent
sys.path[:0] = [str(HIER.parent)]
import maak_audio as M
import azure.cognitiveservices.speech as sdk
Z = {
 "8344de0b9007": "Zoek de knop. Zoek de knop op met {query selector} en bewaar hem in een {const}, net als in blok 3.",
 "ffc6329fb722": "{JavaScript} maakt verschil tussen tekst, een {string}, en een getal, een {number}.",
 "181c296f5acd": "Haal eerst de oude kleur weg. Haal met {class list remove} de {classes correct} en {wrong} weg. Zo begint elke klik zonder kleur.",
 "a967698ed018": "Maak de {class} in CSS. In {style} punt CSS maak je een {class} met de {styling} die je wilt, bijvoorbeeld {correct} met een groene kleur.",
 "ce6f16b37243": "{else if}: anders, als. Klopt de eerste niet, dan kijkt {JavaScript} naar de volgende: {else if}, gok kleiner dan geheim.",
}
FENNA, AVA = "nl-NL-FennaNeural", "en-US-AvaMultilingualNeural"
KOP = '<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xmlns:mstts="https://www.w3.org/2001/mstts" xml:lang="en-US">'
STIL = '<mstts:silence type="Leading-exact" value="{}ms"/><mstts:silence type="Tailing-exact" value="{}ms"/>'
config = sdk.SpeechConfig(subscription=os.environ["AZURE_SPEECH_KEY"].strip(), region=os.environ["AZURE_SPEECH_REGION"].strip())
config.set_speech_synthesis_output_format(sdk.SpeechSynthesisOutputFormat.Audio24Khz48KBitRateMonoMp3)
(HIER / "audio").mkdir(exist_ok=True)
uit = []
for code, z in Z.items():
    delen = re.findall(r"\{[^}]*\}[.,:]?|[^{]+", z)
    h = ""
    for i, d in enumerate(delen):
        na = 250 if re.search(r"[.:]\s*$", d) else 120 if re.search(r",\s*$", d) else 20
        stil = STIL.format(0, na)
        if d[0] == "{":
            h += f'<voice name="{AVA}">{stil}<lang xml:lang="en-US">{d.replace("{", "").replace("}", "")}</lang></voice>'
        else:
            h += f'<voice name="{FENNA}">{stil}{d.strip()}</voice>'
    kaal = re.sub(r"[{}]", "", z)
    for naam, ssml in (("hybride", KOP + h + "</speak>"), ("fenna", KOP.replace("en-US", "nl-NL") + f'<voice name="{FENNA}">{kaal}</voice></speak>')):
        mp3, duur, _ = M.spreek_in({"ssml": ssml, "tekst": kaal, "delen": [], "plekken": []}, sdk, config)
        (HIER / "audio" / f"{naam}-{code}.mp3").write_bytes(mp3)
        uit.append((naam, code, duur, M.betaald(ssml)))
print(uit, "tekens", sum(u[3] for u in uit))
