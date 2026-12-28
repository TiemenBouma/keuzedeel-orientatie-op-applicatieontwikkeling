"""Luistertest: laat tien zinnen uit de cursus inspreken met Azure Speech.

In zinnen.json staat {tekst|uitspraak} voor Engelse vaktermen en
[ tekst] voor Nederlandse tekst die alleen wordt uitgesproken.
De sleutel komt uit de omgevingsvariabelen en staat nergens in dit bestand.
"""
import json, os, re, sys, urllib.request
from html import escape
import azure.cognitiveservices.speech as sdk

HIER = os.path.dirname(os.path.abspath(__file__))
UIT = os.path.join(HIER, "audio")
SLEUTEL = os.environ["AZURE_SPEECH_KEY"].strip()
REGIO = os.environ["AZURE_SPEECH_REGION"].strip()

# manier "gewoon": de stem krijgt de zin zonder taalwissel
# manier "wissel": elke Engelse term krijgt een eigen taalcode
VARIANTEN = [
    ("fenna", "nl-NL-FennaNeural", "gewoon"),
    ("colette", "nl-NL-ColetteNeural", "gewoon"),
    ("maarten", "nl-NL-MaartenNeural", "gewoon"),
    ("ava", "en-US-AvaMultilingualNeural", "gewoon"),
    ("ava-wissel", "en-US-AvaMultilingualNeural", "wissel"),
    ("andrew-wissel", "en-US-AndrewMultilingualNeural", "wissel"),
    # nieuwe Nederlandse stemmen, bij Microsoft nog in de testfase (preview)
    ("fenna-nieuw", "nl-NL-Fenna:DragonLatestNeural", "gewoon"),
    ("harper-nieuw", "nl-NL-Harper:MAI-Voice-2.1-Flash", "gewoon"),
    ("sander-nieuw", "nl-NL-Sander:MAI-Voice-2.1-Flash", "gewoon"),
]


def stukken(zin):
    """Geeft (taal, zichtbare tekst, uitgesproken tekst) per stuk."""
    for deel in re.findall(r"\{[^}]*\}|\[[^\]]*\]|[^{\[]+", zin):
        if deel[0] == "{":
            zicht, _, spraak = deel[1:-1].partition("|")
            yield "en", zicht, spraak or zicht
        elif deel[0] == "[":
            yield "nl", "", deel[1:-1]
        else:
            yield "nl", deel, deel


def maak_ssml(stem, manier, delen):
    if manier == "wissel":
        code = {"nl": "nl-NL", "en": "en-US"}
        inhoud = "".join(f'<lang xml:lang="{code[t]}">{escape(s)}</lang>' if s.strip(" .,:") else escape(s) for t, _, s in delen)
    else:
        inhoud = "".join(escape(s) for _, _, s in delen)
        if stem.startswith("en-"):
            inhoud = f'<lang xml:lang="nl-NL">{inhoud}</lang>'
    basis = "en-US" if stem.startswith("en-") else "nl-NL"
    return (f'<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="{basis}">'
            f'<voice name="{stem}">{inhoud}</voice></speak>')


def stemmenlijst():
    vraag = urllib.request.Request(
        f"https://{REGIO}.tts.speech.microsoft.com/cognitiveservices/voices/list",
        headers={"Ocp-Apim-Subscription-Key": SLEUTEL})
    alles = json.load(urllib.request.urlopen(vraag, timeout=30))
    goed = [v for v in alles if v["Locale"].startswith("nl-") or "nl-NL" in v.get("SecondaryLocaleList", [])]
    velden = ("ShortName", "Gender", "Locale", "VoiceType", "Status")
    return [{k: v.get(k) for k in velden} for v in goed]


def main():
    os.makedirs(UIT, exist_ok=True)
    with open(os.path.join(HIER, "stemmen.json"), "w") as f:
        json.dump(stemmenlijst(), f, indent=1)
    zinnen = json.load(open(os.path.join(HIER, "zinnen.json"), encoding="utf8"))
    config = sdk.SpeechConfig(subscription=SLEUTEL, region=REGIO)
    config.set_speech_synthesis_output_format(sdk.SpeechSynthesisOutputFormat.Audio24Khz48KBitRateMonoMp3)
    vorige = os.path.join(HIER, "resultaat.json")
    resultaat = json.load(open(vorige, encoding="utf8")) if os.path.exists(vorige) else []
    af = {(x["variant"], x["zin"], x["ssml"]) for x in resultaat}
    fouten, tekens = 0, 0
    for naam, stem, manier in VARIANTEN:
        for nr, z in enumerate(zinnen, 1):
            delen = list(stukken(z["zin"]))
            ssml = maak_ssml(stem, manier, delen)
            if (naam, nr, ssml) in af:
                continue  # al ingesproken, niet nog een keer betalen
            woorden = []
            maker = sdk.SpeechSynthesizer(speech_config=config, audio_config=None)
            maker.synthesis_word_boundary.connect(lambda e: woorden.append({
                "tekst": e.text, "start": e.audio_offset / 1e7,
                "duur": e.duration.total_seconds(), "plek": e.text_offset,
                "soort": e.boundary_type.name}))
            r = maker.speak_ssml_async(ssml).get()
            if r.reason != sdk.ResultReason.SynthesizingAudioCompleted:
                fouten += 1
                print("MISLUKT", naam, nr, r.cancellation_details.reason, r.cancellation_details.error_details.replace(SLEUTEL, "***"))
                continue
            bestand = f"{naam}-{nr:02d}.mp3"
            with open(os.path.join(UIT, bestand), "wb") as f:
                f.write(r.audio_data)
            tekens += sum(len(s) for _, _, s in delen)
            resultaat.append({"variant": naam, "stem": stem, "manier": manier, "zin": nr,
                              "bestand": bestand, "duur": r.audio_duration.total_seconds(),
                              "ssml": ssml, "woorden": woorden})
        print("klaar:", naam)
    with open(os.path.join(HIER, "resultaat.json"), "w", encoding="utf8") as f:
        json.dump(resultaat, f, ensure_ascii=False, indent=1)
    print(len(resultaat), "opnames,", tekens, "tekens,", fouten, "mislukt")
    sys.exit(0 if resultaat else 1)


if __name__ == "__main__":
    main()
