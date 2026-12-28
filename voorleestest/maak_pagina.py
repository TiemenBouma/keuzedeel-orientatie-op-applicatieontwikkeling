"""Zet resultaat.json om naar pagina/index.html (de luisterpagina)."""
import json, os, re, shutil
HIER = os.path.dirname(os.path.abspath(__file__))
res = json.load(open(f"{HIER}/resultaat.json", encoding="utf8"))
zinnen = json.load(open(f"{HIER}/zinnen.json", encoding="utf8"))


def tokens(zin):
    """[zichtbaar, engels?, uitgesproken] per woord of vakterm."""
    uit = []
    for deel in re.findall(r"\{[^}]*\}|\[[^\]]*\]|[^{\[]+", zin):
        if deel[0] == "{":
            z, _, s = deel[1:-1].partition("|")
            uit.append([z, 1, s or z])
        elif deel[0] == "[":
            uit[-1][2] += deel[1:-1]
        else:
            uit += [[t, 0, t] for t in re.findall(r"\s+|\S+", deel)]
    return uit


teksten = [[t[:2] for t in tokens(z["zin"])] for z in zinnen]
opnames = {}
for r in res:
    tijden, rij = [], [w for w in r["woorden"] if w["soort"] == "Word"]
    for zicht, en, spraak in tokens(zinnen[r["zin"] - 1]["zin"]):
        n = len(re.findall(r"\w+", spraak))
        if not rij or not n:
            tijden.append(0)
            continue
        kop = [rij.pop(0) for _ in range(n)]
        assert re.findall(r"\w+", spraak) == [k["tekst"] for k in kop], (r["bestand"], spraak, kop)
        tijden.append([round(kop[0]["start"], 2), round(kop[-1]["start"] + kop[-1]["duur"], 2)])
    assert not rij, (r["bestand"], rij)
    opnames.setdefault(r["variant"], []).append(tijden if r["woorden"] else 0)
    os.makedirs(f"{HIER}/pagina/audio", exist_ok=True)
    shutil.copy(f"{HIER}/audio/{r['bestand']}", f"{HIER}/pagina/audio/")
html = open(f"{HIER}/sjabloon.html", encoding="utf8").read()
data = json.dumps({"zinnen": teksten, "tijden": opnames}, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
open(f"{HIER}/pagina/index.html", "w", encoding="utf8").write(html.replace("/*DATA*/null", data))
print({k: len(v) for k, v in opnames.items()})
