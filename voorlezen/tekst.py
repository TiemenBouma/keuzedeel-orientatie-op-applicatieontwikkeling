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

KLINK = {"ul": "U L", "ol": "O L", "li": "L I", "a": "A", "p": "P", "img": "image", "href": "H ref", "src": "source"}
BESTAND = {"html": "HTML", "css": "CSS", "js": "JS", "jpg": "J P G", "jpeg": "J P E G", "png": "P N G", "zip": "zip"}

ENGELS = "|".join(re.escape(w) for w in sorted(U["engels"], key=len, reverse=True))
DELEN = re.compile(
    rf"(?P<code></?[a-z][a-z0-9]*>|[a-z]+=\"[^\"]*\"|\B\.[a-z][a-z-]*\b(?!\.))"
    r"|(?P<adres>[a-z]+(?:\.[a-z]+)+(?![\w.]*[a-z]*-))"
    rf"|(?<!\w)(?P<en>{ENGELS})(?!\w)"
    r"|(?P<los>t/m|(?<=\s)!(?=\s))"
    rf"|(?P<woord>[\w'’]+(?:-(?!(?:{ENGELS})(?!\w))[\w'’]+)*)"
    r"|(?P<rest>\.\.\.|[^\w\s])", re.I)


def en(tekst):
    return [("en", tekst)]


def nl(tekst):
    return [("nl", tekst)]


def uit_regel(regel):
    """'{style} punt CSS' -> [('en', 'style'), ('nl', ' punt CSS')]"""
    return [("en", d[1:-1]) if d[0] == "{" else ("nl", d) for d in re.findall(r"\{[^}]*\}|[^{]+", regel)]


def css_waarde(w):
    """'12px 24px' -> Nederlands, 'blue' -> Engels."""
    if re.search(r"\d", w) and not w.startswith("#"):
        w = re.sub(r"(\d)px\b", r"\1 pixels", w).replace("%", " procent")
        uit = []
        for deel in re.findall(r"\d+(?: pixels| procent)?|[a-z]+|\s+", w):
            uit += en(deel) if re.match(r"[a-z]", deel) else nl(deel)
        return uit
    if w.startswith("#"):
        return nl("hekje " + " ".join(w[1:]))
    return en(w.replace("-", " "))


def spreek_code(c, alinea=""):
    c = c.strip()
    for patroon, code, regel in U["als"]:
        if c == code and re.search(patroon, alinea):
            return uit_regel(regel)
    if c in U["code"]:
        return uit_regel(U["code"][c])
    if m := re.fullmatch(r"<(/?)([a-z][a-z0-9]*)>", c):
        naam = KLINK.get(m[2], m[2])
        return en(("slash " if m[1] else "") + naam)
    if m := re.fullmatch(r"([a-z]+)=\"([^\"]*)\"", c):
        return en(f"{KLINK.get(m[1], m[1])} {m[2]}")
    if m := re.fullmatch(r"(.*?)\.(html|css|js|jpe?g|png|zip)(?:\.(jpg))?", c, re.I):
        naam, ext = m[1].replace("-", " "), " punt " + BESTAND[m[2].lower()] + (" punt J P G" if m[3] else "")
        naam = re.sub(r"([a-z])(\d)", r"\1 \2", naam)
        return (en(naam) if naam.lower() in ("index", "style", "script") else nl(naam)) + nl(ext if naam else ext.strip())
    if re.fullmatch(r"(opdracht|module|eindopdracht)[\w-]*", c):
        return nl(re.sub(r"([a-z])(\d)", r"\1 \2", c.replace("-", " ")))
    if m := re.fullmatch(r"([.#*]?)([a-z][a-z0-9-]*)\s*(?:\{\s*(.*?)\s*\}|\{)?", c, re.S):
        teken = {".": "punt ", "#": "hekje ", "*": "sterretje ", "": ""}[m[1]]
        uit = (nl(teken) if teken else []) + en(KLINK.get(m[2], m[2].replace("-", " ")))
        return uit + (nl(", ") + spreek_code(m[3]) if m[3] else [])
    if m := re.fullmatch(r"([a-z-]+):\s*(.*?);?", c):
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
            uit.append((plek, plek + len(tekst), spreek_code(tekst, alinea)))
        else:
            for m in DELEN.finditer(tekst):
                w = m[0]
                if m["code"]:
                    s = spreek_code(w, alinea)
                elif m["los"] == "!":
                    s = nl("uitroepteken")
                elif w in U["tekst"]:
                    s = uit_regel(U["tekst"][w])
                elif m["en"]:
                    s = en(w)
                else:
                    s = nl(w)
                uit.append((plek + m.start(), plek + m.end(), s))
        plek += len(tekst)
    return uit


def in_nederlands(s):
    """Spelling van een Engels woord midden in een Nederlandse alinea."""
    for woord, klank in U["engels_in_nederlands"].items():
        s = re.sub(rf"(?<!\w){re.escape(woord)}(?!\w)", klank, s, flags=re.I)
    return s


def maak_ssml(tekst, delen, stem):
    """Geeft de SSML en per deel waar het in de SSML staat.

    Een alinea met Nederlandse woorden gaat in zijn geheel als Nederlands naar de
    stem. Wisselen van taal per woord maakt dat ook het Nederlands ernaast Engels
    gaat klinken. Alleen een alinea met uitsluitend Engels krijgt de taal Engels.
    """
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
