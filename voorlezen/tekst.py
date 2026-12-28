"""Bepaalt per alinea wat er wordt uitgesproken, en in welke taal."""
import html
import json
import re
from pathlib import Path

from bs4 import BeautifulSoup, NavigableString

HIER = Path(__file__).resolve().parent
U = json.loads((HIER / "uitspraak.json").read_text(encoding="utf-8"))

# Deze elementen worden voorgelezen. speler.js gebruikt dezelfde lijst.
LEES = "h2, h3, h4, p, li, td, summary > span"
NIET = "pre, figure, .code, .bestandsnaam, .vorige-volgende, nav"

KLINK = {"ul": "U L", "ol": "O L", "li": "L I", "a": "A", "p": "P", "img": "image", "href": "H ref", "src": "source",
         "id": "I D", "rgba": "R G B A"}
BESTAND = {"html": "HTML", "css": "CSS", "js": "JS", "jpg": "J P G", "jpeg": "J P E G", "png": "P N G", "zip": "zip"}

ENGELS = "|".join(re.escape(w) for w in sorted(U["engels"], key=len, reverse=True))
DELEN = re.compile(
    rf"(?P<code></?[a-z][a-z0-9]*>|[a-z]+=\"[^\"]*\"|\B\.[a-z][a-z-]*\b(?!\.))"
    r"|(?P<adres>[a-z]+(?:\.[a-z]+)+(?![\w.]*[a-z]*-))"
    rf"|(?<!\w)(?P<en>{ENGELS})(?!\w)"
    r"|(?P<los>t/m|//|>>|(?<![\d.])\d+\.\d+(?![\d.])|(?<=\s)!(?=\s))"
    rf"|(?P<woord>[\w'’]+(?:-(?!(?:{ENGELS})(?!\w))[\w'’]+)*)"
    r"|(?P<rest>\.\.\.|[^\w\s])", re.I)


def en(tekst):
    return [("en", tekst)]


def nl(tekst):
    return [("nl", tekst)]


def uit_regel(regel):
    """'{style} punt CSS' -> [('en', 'style'), ('nl', ' punt CSS')]"""
    return [("en", d[1:-1]) if d[0] == "{" else ("nl", d) for d in re.findall(r"\{[^}]*\}|[^{]+", regel)]


CODE_DELEN = re.compile(
    r'(?P<attribuut>="(?=.)|="$)|(?P<leeg>"")|"(?P<cijfers>\d+)"|(?P<tag></?[a-zA-Z][\w-]*)|(?P<getal>\d+(?:\.\d+)?)(?P<eenheid>px|s|%)?(?![\w])'
    r'|(?P<woord>[A-Za-zÀ-ÿ_][\wÀ-ÿ]*(?:-[A-Za-z][\w]*)*)|(?P<teken>===|==|=>|\.\.\.|\.\./|//|/\*|\*/|\S)|(?P<wit>\s+)')
# hoe een teken klinkt midden in een stuk code; ontbreekt het, dan wordt het niet gelezen
IN_CODE = {"===": " drie keer is ", "==": " twee keer is ", "=>": " is groter dan ", "=": " is ", "<": " kleiner dan ", ">": " groter dan ",
           "+": " plus ", "*": " keer ", "-": " min ", "#": " hekje ", "%": " procent ", "@": " apenstaartje ", "\\": " backslash ",
           "/": " slash ", "//": " slash slash ", "../": " punt punt slash ", ":": ", ", "(": ", ", ")": ", ", ",": ", ", "...": ""}


def los_woord(w):
    """querySelector -> query selector, max-width -> max width"""
    w = KLINK.get(w, w)
    return re.sub(r"(?<=[a-z])(?=[A-Z])", " ", w.replace("-", " ").replace("_", " ")).lower() if w not in KLINK.values() else w


def in_nederlands(s):
    """Spelling van een Engels woord midden in een Nederlandse alinea."""
    for woord, klank in U["engels_in_nederlands"].items():
        s = re.sub(rf"(?<!\w){re.escape(woord)}(?!\w)", klank, s, flags=re.I)
    return s


def lees_code(c):
    """Leest een langer stuk code woord voor woord."""
    uit, in_tag, vorige = "", False, ""
    c = re.sub(r"\s*;\s*$", "", c)
    for m in CODE_DELEN.finditer(c):
        t = m[0]
        if m["attribuut"]:
            s = " "
        elif m["leeg"]:
            s = " leeg "
        elif m["cijfers"]:
            s = f" {m['cijfers']} tussen aanhalingstekens "
        elif m["tag"] and not re.match(r"<\s", t):
            in_tag, naam = True, t.strip("</")
            s = (" slash " if t[1] == "/" else " ") + los_woord(naam)
        elif m["getal"]:
            eenheid = {"px": " pixel" if m["getal"] == "1" else " pixels", "s": " seconden", "%": " procent", None: ""}[m["eenheid"]]
            s = " " + m["getal"].replace(".", ",") + eenheid
        elif m["woord"]:
            s = " " + BESTAND[t] if vorige == "." and t in BESTAND else " " + los_woord(t)
        elif m["wit"]:
            s = " "
        elif t == ".":
            s = " punt "
        elif t == ">" and in_tag:
            s, in_tag = ", ", False
        elif t == "=" and in_tag:
            s = " "
        elif t == ":" and re.match(r"\s", c[m.end():] or " "):
            s = " "
        elif t == ":":
            s = ", dubbele punt "
        else:
            s = IN_CODE.get(t, "")
        uit += s
        if t.strip():
            vorige = t
    uit = re.sub(r"\s+", " ", uit)
    uit = re.sub(r"(?:\s*,)+", ",", uit)
    uit = re.sub(r",(?= (?:keer|plus|min|is|groter|kleiner|drie|twee) )", "", uit)
    return [("code", uit.strip(" ,"))]


def css_waarde(w):
    """'12px 24px' -> Nederlands, 'blue' -> Engels."""
    if re.search(r"[(\"/+*=<>:@.{]|[a-z][A-Z]", w) or re.search(r"\d\s*s\b", w):
        return lees_code(w)
    if re.search(r"\d", w) and not w.startswith("#"):
        w = re.sub(r"(\d)px\b", r"\1 pixels", re.sub(r"\b1px\b", "1 pixel", w)).replace("%", " procent")
        uit = []
        for deel in re.findall(r"\d+(?: pixels?| procent)?|[a-z]+|\s+", w):
            uit += en(deel) if re.match(r"[a-z]", deel) else nl(deel)
        return uit
    if w.startswith("#"):
        return nl("hekje " + " ".join(w[1:]))
    return en(" ".join(KLINK.get(x, x.replace("-", " ")) for x in w.split(" ")))


def uitzondering(w, alinea):
    for patroon, stuk, regel in U["als"]:
        if w == stuk and re.search(patroon, alinea):
            return uit_regel(regel)
    return None


def spreek_code(c, alinea=""):
    c = c.strip()
    if (s := uitzondering(c, alinea)) is not None:
        return s
    if c in U["code"]:
        return uit_regel(U["code"][c])
    if m := re.fullmatch(r"<(/?)([a-z][a-z0-9]*)>", c):
        naam = KLINK.get(m[2], m[2])
        return en(("slash " if m[1] else "") + naam)
    if m := re.fullmatch(r"([a-z]+)=\"([\w -]*)\"", c):
        return en(f"{KLINK.get(m[1], m[1])} {m[2]}")
    if m := re.fullmatch(r"([\w -]*?)\.(html|css|js|jpe?g|png|zip)(?:\.(jpg))?", c, re.I):
        naam, ext = m[1].replace("-", " "), " punt " + BESTAND[m[2].lower()] + (" punt J P G" if m[3] else "")
        naam = re.sub(r"([a-z])(\d)", r"\1 \2", naam)
        return (en(naam) if naam.lower() in ("index", "style", "script") else nl(naam)) + nl(ext if naam else ext.strip())
    if re.fullmatch(r"(opdracht|module|eindopdracht)[\w-]*", c):
        return nl(re.sub(r"([a-z])(\d)", r"\1 \2", c.replace("-", " ")))
    if m := re.fullmatch(r"([.#*]?)([a-z][a-z0-9-]*)\s*(?:\{\s*(.*?)\s*\}|\{)?", c, re.S):
        teken = {".": "punt ", "#": "hekje ", "*": "sterretje ", "": ""}[m[1]]
        uit = (nl(teken) if teken else []) + en(KLINK.get(m[2], m[2].replace("-", " ")))
        return uit + (nl(", ") + spreek_code(m[3]) if m[3] else [])
    if m := re.fullmatch(r"([a-z-]+):(?:\s+(.*?))?;?", c):
        return en(m[1].replace("-", " ")) + (nl(" ") + css_waarde(m[2]) if m[2] else [])
    return css_waarde(c)


def stukjes(element):
    """De tekst van een element als lijst van (begin, eind, uitspraak).

    begin en eind tellen in de tekst zoals de browser die kent (textContent).
    """
    plek, uit = 0, []
    alinea = re.sub(r"\s+", " ", element.get_text()).strip()
    for knoop in element.descendants:
        if not isinstance(knoop, NavigableString):
            continue
        tekst = str(knoop)
        if knoop.find_parent("code"):
            s = spreek_code(tekst, alinea)
            net = " ".join(x for _, _, d in uit[-4:] for _, x in d if re.search(r"\w", x)).lower()
            if not re.search(r"\w", tekst) and s and net.endswith(" " + "".join(x for _, x in s).lower()):
                s = nl("")  # "een punt (.)": niet twee keer "punt" zeggen
            if tekst.strip().endswith(";") and re.match(r"\s+\w", element.get_text()[plek + len(tekst):]):
                s = s + nl(",")  # korte pauze na een regel code
            uit.append((plek, plek + len(tekst), s))
        else:
            for m in DELEN.finditer(tekst):
                w = m[0]
                if m["code"]:
                    s = spreek_code(w, alinea)
                elif (s := uitzondering(w, alinea)) is not None:
                    pass
                elif m["los"] == "!":
                    s = nl("uitroepteken")
                elif m["los"] and w[0].isdigit():
                    s = nl(w.replace(".", ","))
                elif w in U["tekst"]:
                    s = uit_regel(U["tekst"][w])
                elif m["en"]:
                    s = en(w)
                else:
                    s = nl(w)
                uit.append((plek + m.start(), plek + m.end(), s))
        plek += len(tekst)
    return uit


def maak_ssml(tekst, delen, stem):
    """Geeft de SSML en per deel waar het in de SSML staat.

    Een alinea met Nederlandse woorden gaat in zijn geheel als Nederlands naar de
    stem. Wisselen van taal per woord maakt dat ook het Nederlands ernaast Engels
    gaat klinken. Alleen een alinea met uitsluitend Engels krijgt de taal Engels.
    """
    delen = [(a, b, [("nl", in_nederlands(s)) if taal == "code" else (taal, s) for taal, s in spraak]) for a, b, spraak in delen]
    if any(taal == "nl" and re.search(r"[^\W\d_]", s) for _, _, spraak in delen for taal, s in spraak):
        delen = [(a, b, [("nl", in_nederlands(s) if taal == "en" else s) for taal, s in spraak]) for a, b, spraak in delen]
    runs, plekken, vorige, open_ = [], [], 0, ""
    for i, (a, b, spraak) in enumerate(delen):
        tussen = " " if re.search(r"\s", tekst[vorige:a]) else ""
        for j, (taal, s) in enumerate(spraak):
            if j == 0 and not re.match(r"[,.]", s):
                s = tussen + s
            if s.strip() in ("(", "[", "‘", "“"):
                open_ += s  # een haakje openen hoort bij het stuk erna
                continue
            s, open_ = open_ + s, ""
            if not re.search(r"\w", s) and runs:
                taal = runs[-1][0]  # andere leestekens horen bij het stuk ervoor
            if runs and runs[-1][0] == taal:
                runs[-1][1].append((i, s))
            else:
                runs.append((taal, [(i, s)]))
        vorige = b
    code = {"nl": "nl-NL", "en": "en-US"}
    ssml = ('<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">'
            f'<voice name="{stem}">')
    for taal, rij in runs:
        ssml += f'<lang xml:lang="{code[taal]}">'
        for i, s in rij:
            begin = len(ssml)
            ssml += html.escape(s, quote=False)
            plekken.append((begin, len(ssml), i))
        ssml += "</lang>"
    return ssml + "</voice></speak>", plekken


# ---------- twee stemmen: Nederlands en Engels elk met een eigen stem ----------

NL_IN_CODE = set(U["nederlands_in_code"])


def splits_code(s):
    """Verdeelt uitgesproken code in Nederlandse en Engelse stukken."""
    delen = []
    for m in re.finditer(r"([\w'’]+(?:-[\w'’]+)*)|\s+|[^\w\s]+", s):
        t = m[0]
        if m[1]:
            taal = "nl" if t.lower() in NL_IN_CODE or re.fullmatch(r"[\d,]+", t) else "en"
            delen.append([taal, t])
        elif delen:
            delen[-1][1] += t
    # classList.add: de punt tussen twee namen hoeft niet gezegd te worden
    uit = []
    for i, (taal, t) in enumerate(delen):
        volgt = delen[i + 1] if i + 1 < len(delen) else None
        if t.strip() == "punt" and uit and uit[-1][1].strip()[-1:] != "," and volgt and volgt[0] == "en":
            continue
        uit.append((taal, t))
    return uit


def twee_stemmen(tekst, delen):
    """[(taal, uitspraak, [(begin, eind, deel), ...]), ...] voor een alinea."""
    runs, vorige, open_ = [], 0, ""
    heel = tekst.strip().lower()
    for i, (a, b, spraak) in enumerate(delen):
        tussen = " " if re.search(r"\s", tekst[vorige:a]) else ""
        stuk = []
        for taal, s in spraak:
            code = taal == "code" or (taal == "en" and (tekst[a:b].strip() != s or s.lower() in NL_IN_CODE))
            stuk += splits_code(s) if code and s.strip() else [(taal, s)]
        for j, (taal, s) in enumerate(stuk):
            if s.strip().lower() == "let" and tekst[b:].lower().startswith(" op"):
                taal = "nl"
            if taal == "en" and s.strip().lower() in U["nederlands_in_zin"] and heel != s.strip().lower():
                taal = "nl"
            if j == 0 and not re.match(r"[,.]", s):
                s = tussen + s
            if s.strip() in ("(", "[", "‘", "“", '"', "'") and tussen:
                open_ += s
                continue
            s, open_ = open_ + s, ""
            if not re.search(r"\w", s) and runs:
                taal = runs[-1][0]
            if not runs or runs[-1][0] != taal:
                runs.append([taal, "", []])
            r = runs[-1]
            r[2].append((len(r[1]), len(r[1]) + len(s), i))
            r[1] += s
        vorige = b
    return [(t, s, p) for t, s, p in runs if re.search(r"\w", s)]


def lees_pagina(pad):
    """Alle voor te lezen elementen van een pagina, op volgorde."""
    artikel = BeautifulSoup(Path(pad).read_text(encoding="utf-8"), "html.parser").find("article")
    niet = {id(x) for x in artikel.select(NIET)}
    for el in artikel.select(LEES):
        if id(el) in niet or any(id(p) in niet for p in el.parents) or el.select_one(NIET):
            continue
        tekst = el.get_text()
        if re.search(r"\w", tekst):
            yield tekst, stukjes(el)
