"""Maakt de lijst met audio en taalstukken voor controle.py."""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import maak_audio as M


def runs(stuk, woorden):
    """[taal, tekst, begin, eind] per aaneengesloten taalstuk, met de woordtijden."""
    tijd = {(a, b): (t0, t1) for a, b, t0, t1 in woorden}
    uit = []
    for a, b, spraak in stuk["delen"]:
        if (a, b) not in tijd:
            continue
        t0, t1 = tijd[a, b]
        talen = {t for t, s in spraak if re.search(r"\w", s)}
        t = talen.pop() if len(talen) == 1 else "mix"
        s = "".join(s for _, s in spraak)
        if uit and uit[-1][0] == t:
            uit[-1][1] += " " + s
            uit[-1][3] = t1
        else:
            uit.append([t, s, t0, t1])
    return uit


if __name__ == "__main__":
    P, gezien, lijst = M.verzamel(), set(), []
    nieuw = set((Path(__file__).parent / "nieuw.txt").read_text().split())
    for naam in sys.argv[2:]:
        tijden = {s["code"]: s for s in json.loads((M.UIT / f"{naam}.json").read_text())["stukken"]}
        for s in P[naam]:
            if s["code"] in gezien or s["code"] not in tijden or s["code"] not in nieuw:
                continue
            gezien.add(s["code"])
            lijst.append({"pagina": naam, "code": s["code"], "tekst": re.sub(r"\s+", " ", s["tekst"]).strip(),
                          "mp3": f"assets/voorlezen/audio/{s['code']}.mp3", "spraak": re.sub("<[^>]+>", "", s["ssml"]), "runs": []})
    json.dump(lijst, open(sys.argv[1], "w", encoding="utf8"), ensure_ascii=False)
    print(len(lijst), "alinea's")
