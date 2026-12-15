---
nr: 3
titel: Meer CSS
kort: Je mini-site gaat eruitzien als een echte website: fonts, kleuren, achtergronden en beweging.
tags: css font-family: | css linear-gradient() | css box-shadow: | css :hover
---

=== start | Start
## Dit ga je maken

Aan het eind van deze module ziet je mini-site eruit als een echte website.

| Wat zie je? | Hoe doe je dat? |
|---|---|
| Een eigen font van Google | een `<link>` en `font-family` |
| Een foto achter je naam | `background-image` |
| Cards die zweven | `box-shadow` en `:hover` |
| Alles netjes in het midden | `max-width` en `margin` |

```demo titel="Zo kan je site eruitzien. Ga met je muis over een card."
<style>body{background:#E8EAF6;padding:0;font-family:Verdana,sans-serif}header{background:linear-gradient(rgba(0,0,0,.5),rgba(0,0,0,.5)),linear-gradient(135deg,#5b7bd5,#e48a5a);color:#fff;padding:28px 16px;text-align:center}h1{margin:0;font-family:Georgia,serif;text-shadow:1px 1px 3px #000}header p{margin:4px 0 0;font-size:14px}nav{background:linear-gradient(to right,#2965F1,#1B1F3B);padding:6px 10px}nav a{color:#fff;text-decoration:none;padding:6px 12px;font-size:14px}nav a.active{background:#E44D26}main{max-width:420px;margin:0 auto;padding:12px}.card{background:#fff;padding:12px 14px;border-radius:8px;margin-bottom:10px;box-shadow:0 4px 12px rgba(0,0,0,.15);transition:all .3s}.card:hover{transform:translateY(-4px);box-shadow:0 8px 20px rgba(0,0,0,.25)}.card h2{margin:0 0 2px;font-size:16px}.card p{margin:0;font-size:13px}</style>
<header><h1>Sam Jansen</h1><p>Student ICT in Utrecht</p></header>
<nav><a class="active" href="#">Home</a><a href="#">Hobby's</a><a href="#">Contact</a></nav>
<main><div class="card"><h2>Mijn hobby's</h2><p>Gamen en fietsen</p></div><div class="card"><h2>Over mij</h2><p>Ik woon in Utrecht</p></div></main>
```

## Dit kun je al

- **HTML:** `<header>`, `<nav>`, `<main>`, `<footer>` en `<section>`. Een `<div>` als container, en nesting met goede indentation.
- **CSS:** een tag, een `.class` en een `#id`. Een spatie betekent binnen: `nav a` pakt alleen je menulinks.
- **Site:** drie pagina's met één `style.css`, een navbar en paths naar je map `images`.

!!! tip "Iets kwijt?"
    De naslag van module 1 en 2 mag je er de hele tijd bij houden. Blok 1 herhaalt kort wat je in module 1 en 2 hebt geleerd. Je leert ook meer over de DevTools, die je in module 1 al gebruikte om naar het box model te kijken.

## Zo werk je

In opdracht 1 maak je in Documenten de map `module3-jouwnaam`, met daarin de mappen `opdracht-1` tot en met `opdracht-8` en `eindopdracht`. In `opdracht-1` zet je een kopie van je eindopdracht van module 2. Bij elke volgende opdracht kopieer je alle bestanden en mappen uit de vorige opdrachtmap naar de volgende. In deze module verandert vooral je `style.css`.

| Blok | Onderwerp |
|---|---|
| 1 | Opfrissen en de DevTools |
| 2 | Fonts |
| 3 | Google Fonts |
| 4 | Kleuren |
| 5 | Background image |
| 6 | Gradient en shadow |
| 7 | Breedte en centreren |
| 8 | Hover en `transition` |

=== blok-1 | Opfrissen
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **override** | overschrijven, voorgaan | Een declaration gaat voor op een andere declaration voor dezelfde property. |
    | **Console** | berichtenvenster | Het tabblad in de DevTools met meldingen en fouten. |
    | **404** (not found) | niet gevonden | De browser kan een bestand niet vinden. |
    | **inspect** | inspecteren, bekijken | Met de DevTools kijken hoe een element gemaakt is. |

## De DevTools: kijken in je CSS

In module 1 keek je met F12 al naar het box model van je knop. In hetzelfde venster kun je ook de CSS van elke pagina bekijken.
{: .sub}

1. **Open je pagina.** Met Live Server. Je browser opent vanzelf.
2. **Druk op F12.** Of rechtsklik op je pagina en kies Inspecteren.
3. **Tabblad Elements.** Links zie je je HTML, rechts je CSS.
4. **Klik op het pijltje.** Sneltoets: Ctrl + Shift + C. Klik daarna op iets op je pagina.
5. **Kijk rechts bij Styles.** Daar staat de CSS van het element dat je aanklikte.

Zo ziet het stukje Styles eruit:

```css
element.style {
}
.card {
  background-color: white;
  padding: 20px;
  border-radius: 8px;
}
```

!!! tip "Wat heb je eraan?"
    Je ziet precies welke CSS de browser gebruikt, en uit welke rule die komt.

!!! let-op "Gebeurt er niets bij F12?"
    Op veel laptops moet je Fn ingedrukt houden: Fn + F12.

## Waar waren we gebleven?

Je mini-site van module 2 is het startpunt.
{: .sub}

1. **Drie pagina's, één `style.css`.** `index.html`, `hobbys.html` en `contact.html` gebruiken allemaal dezelfde styling.
2. **Een `<nav>` op elke pagina.** Een `<ul>` met links, naast elkaar gezet met `display: inline-block`.
3. **Tag, punt of hekje.** `nav` is een tag, `.card` een class en `#contact` een id. Een spatie betekent binnen.

```css
nav a {
  color: white;
  text-decoration: none;
}
.card {
  background-color: white;
  padding: 20px;
}
#contact {
  padding: 30px;
}
```

## Wat vertellen de DevTools je?

Vier dingen die je in deze module steeds tegenkomt.
{: .sub}

| Wat zie je? | Wat betekent het? |
|---|---|
| **Streep erdoor** | Een override: een andere declaration gaat voor. Er staat nog een declaration voor dezelfde property. De browser gebruikt die andere en slaat deze over. |
| **Geel driehoekje** | Een typefout. Deze property of value bestaat niet, bijvoorbeeld `colr` in plaats van `color`. |
| **Vinkje** | Hiermee zet je een declaration tijdelijk uit en weer aan. Haal het vinkje voor een declaration weg en kijk wat er verandert. Zet het daarna weer aan. |
| **Console: 404** | De browser kan een bestand (bijvoorbeeld een foto) niet vinden. Het staat niet op de plek die in je code staat. De Console is een tabblad bovenin de DevTools. |

!!! let-op "Let op: niets wordt opgeslagen"
    Wat je in de DevTools verandert, is weg zodra je de pagina ververst. Werkt het? Typ het dan over in je `style.css` en sla op met Ctrl + S.

??? check "Check: opfrissen en DevTools"
    **1. Hoe open je de DevTools in je browser?**

    - A. F5
    - B. Ctrl + P
    - C. Ctrl + S
    - D. F12

    **2. Je kijkt in de DevTools bij Styles. Daar staat een declaration met een streep erdoor. Wat betekent dat?**

    - A. Er zit een typefout in
    - B. Een andere declaration gaat voor
    - C. De declaration is opgeslagen
    - D. Het bestand is kwijt

    ??? antwoord "Bekijk de antwoorden"
        **1. D – F12.** Je kunt ook rechtsklikken op je pagina en Inspecteren kiezen. F5 ververst alleen de pagina.

        **2. B – een andere declaration gaat voor.** Dat heet een override. De browser gebruikt voor die property een andere declaration. Een typefout herken je juist aan het gele driehoekje.

!!! opdracht "1. Zet je werkmap klaar en kijk rond"
    Ongeveer 10 minuten · Je werkt in: `opdracht-1`
    {: .meta}

    1. Maak in Documenten een map `module3-jouwnaam`. Maak daarin de mappen `opdracht-1` tot en met `opdracht-8` en de map `eindopdracht`.
    2. Kopieer alle bestanden en mappen uit de map `eindopdracht` van module 2 naar `opdracht-1`.
    3. Open `module3-jouwnaam` in VS Code en start Live Server op `index.html`.
    4. Druk op F12, klik op het pijltje en klik daarna op een card.
    5. Verander bij Styles de achtergrondkleur van `.card`.
    6. Typ die nieuwe kleur over in `style.css` en sla op met Ctrl + S.

    ??? hint "Codehint (niet het antwoord)"
        ```css
        .card {
          background-color: #FFF3E0;
        }
        ```

    !!! klaar "Je bent klaar als:"
        Je cards hebben een nieuwe kleur, en die kleur blijft staan als je de pagina ververst met F5.

=== blok-2 | Fonts
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **fallback** | reserve | Wat de browser gebruikt als het eerste font niet werkt. |
    | **sans-serif** | zonder schreef | Een font zonder kleine voetjes aan de letters. Een font met voetjes heet serif. |
    | **weight** | gewicht, dikte | Hoe dik de letters zijn, met `font-weight`. |
    | **italic** | cursief, schuin | Schuine letters, met `font-style: italic`. |
    | **line-height** | regelhoogte | De ruimte tussen de regels van je tekst. |

## Een font kiezen

Met `font-family` bepaal je welk font de browser gebruikt.
{: .sub}

```demo titel="Vier fonts die op elke Windows-laptop staan"
<style>.r{display:flex;gap:10px;flex-wrap:wrap}.r div{flex:1;min-width:130px;background:#f6f7fc;border-radius:8px;padding:10px}.n{font-size:20px;margin-bottom:4px}small{color:#5b6075;font-family:Arial;font-size:12px}</style>
<div class="r">
<div><div class="n" style="font-family:Arial">Sam Jansen</div><small><b>Arial</b> · zonder schreef. Strak en rustig.</small></div>
<div><div class="n" style="font-family:Verdana">Sam Jansen</div><small><b>Verdana</b> · extra breed. Makkelijk te lezen.</small></div>
<div><div class="n" style="font-family:Georgia">Sam Jansen</div><small><b>Georgia</b> · met schreef. Voelt als een boek.</small></div>
<div><div class="n" style="font-family:'Courier New'">Sam Jansen</div><small><b>Courier New</b> · allemaal even breed, zoals code.</small></div>
</div>
```

!!! onthoud "Zet er altijd een fallback achter"
    `font-family: Verdana, sans-serif;` De komma betekent: lukt het eerste font niet, gebruik dan het volgende. Heeft een computer Verdana niet, dan pakt de browser een ander font zonder schreef (zonder de kleine voetjes onderaan de letters).

## Weight, `italic` en `line-height`

Drie properties die je tekst beter leesbaar maken.
{: .sub}

1. **`font-weight`.** Hoe dik de letters zijn. `bold` is dik, `normal` is gewoon.
2. **`font-style`.** `italic` maakt je tekst schuin. `normal` zet het weer recht.
3. **`line-height`.** De ruimte tussen de regels. Hier schrijf je een getal zonder `px`. `1.5` betekent: elke regel is anderhalf keer zo hoog als de letters.

```css
body {
  font-family: Verdana, sans-serif;
  line-height: 1.5;
}
h2 {
  font-weight: bold;
}
footer p {
  font-style: italic;
}
```

<div class="naast" markdown>

```demo titel="`line-height: 1`"
<p style="line-height:1;margin:0">Ik ben Sam. Ik woon in Utrecht en fiets elke dag naar school. In het weekend game ik met vrienden.</p>
```

```demo titel="`line-height: 1.5`"
<p style="line-height:1.5;margin:0">Ik ben Sam. Ik woon in Utrecht en fiets elke dag naar school. In het weekend game ik met vrienden.</p>
```

</div>

!!! tip "Probeer het in de DevTools"
    Klik op een alinea en verander `line-height` van `1` naar `2`. Zie je de regels uit elkaar schuiven?

??? check "Check: fonts"
    **1. Wat betekent de komma in `font-family: Verdana, sans-serif;`?**

    - A. `Verdana`, en anders `sans-serif`
    - B. Gebruik ze allebei tegelijk
    - C. `Verdana` wordt schuin
    - D. Het is een typefout

    **2. Welke property zet meer ruimte tussen de regels?**

    - A. `font-size`
    - B. `font-weight`
    - C. `line-height`
    - D. `padding`

    ??? antwoord "Bekijk de antwoorden"
        **1. A – `Verdana`, en anders `sans-serif`.** De browser probeert eerst het eerste font. Heeft de computer dat niet, dan pakt hij het volgende uit het rijtje.

        **2. C – `line-height`.** `font-size` maakt de letters zelf groter. `padding` maakt ruimte binnen de rand van een element, niet tussen de regels.

!!! opdracht "2. Geef je site een eigen font"
    Ongeveer 10 minuten · Je werkt in: `opdracht-2`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-1` naar `opdracht-2`.
    2. Geef `body` een `font-family` met een fallback.
    3. Kies een ander font voor je `<h1>`.
    4. Geef `body` een `line-height` van `1.5`.
    5. Maak de tekst in je `<footer>` schuin met `font-style`.
    6. Druk op F12 en klik met het pijltje op een alinea. Kijk rechts bij het tabblad Computed. Helemaal onderaan, bij **Rendered Fonts**, staat welk font de browser echt gebruikt.

    ??? hint "Codehint (niet het antwoord)"
        ```css
        footer {
          font-family: "Courier New", monospace;
          line-height: 2;
        }
        ```

    !!! klaar "Je bent klaar als:"
        Je heading heeft een ander font dan je gewone tekst, je regels staan wat verder uit elkaar en je `<footer>` is schuin gedrukt.

=== blok-3 | Google Fonts
!!! vakterm "Nieuwe vakterm"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **embed code** | insluitcode | Code die je kopieert om iets van een andere site te gebruiken, zoals een Google Font. |

## Fonts van internet

Op Google Fonts kies je uit honderden gratis fonts.
{: .sub}

1. **Ga naar fonts.google.com.** Typ het adres in je browser.
2. **Klik op een font.** Bijvoorbeeld Poppins of Roboto.
3. **Klik op Get font.** De knop staat rechtsboven.
4. **Klik op Get embed code.** Je ziet nu stukjes code.
5. **Kopieer de link-tags.** Onder het kopje Web staan drie regels. Kopieer ze alle drie.

Dat plak je in de `<head>`:

```html
<head>
  <title>Sam Jansen</title>
  <link rel="preconnect" ...>
  <link rel="preconnect" ...>
  <link href="https://fonts..." rel="stylesheet">
  <link rel="stylesheet" href="style.css">
</head>
```

!!! tip "Waarom boven `style.css`?"
    Dan kent de browser het font al als hij je CSS gaat lezen.

!!! onthoud "Kies er hooguit twee"
    Eén voor headings, één voor tekst. Meer maakt je site onrustig en traag.

## Het font gebruiken

Na het koppelen gebruik je de naam gewoon in je CSS.
{: .sub}

1. **Google geeft je een voorbeeld.** Onder de link-tags staat een stukje CSS met `font-family`. Dat mag je overnemen.
2. **Spatie in de naam? Aanhalingstekens.** `"Open Sans"` schrijf je tussen aanhalingstekens. Een naam van één woord mag zonder.
3. **Op elke pagina koppelen.** De link-tags van Google horen in de `<head>` van al je drie pagina's.

```css
body {
  font-family: "Open Sans", sans-serif;
}
h1 {
  font-family: Poppins, sans-serif;
}
```

!!! let-op "Verandert er niets?"
    Kijk of de naam precies zo gespeld is als op Google Fonts, met precies dezelfde hoofdletters. Zonder internet laadt het font niet.

??? check "Check: Google Fonts"
    **1. Google Fonts geeft je een paar `<link>`-tags om te kopiëren. Waar in je HTML plak je die?**

    - A. In `style.css`
    - B. In de `<body>`
    - C. In de `<head>`
    - D. In de `<footer>`

    **2. Je wilt het font Open Sans gebruiken. Welke declaration is het best geschreven?**

    - A. `font-family: "Open Sans", sans-serif;`
    - B. `font-family: Open Sans;`
    - C. `font: "Open Sans";`
    - D. `font-family = "Open Sans";`

    ??? antwoord "Bekijk de antwoorden"
        **1. C – in de `<head>`.** Net als de koppeling naar je `style.css`. Zet ze daarboven, en doe het op elke pagina.

        **2. A – `font-family: "Open Sans", sans-serif;`** Aanhalingstekens om een naam met een spatie, en een fallback erachter voor als het font niet laadt. Bij B mist de fallback, C en D zijn geen goede CSS.

!!! opdracht "3. Haal een font van Google"
    Ongeveer 15 minuten · Je werkt in: `opdracht-3`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-2` naar `opdracht-3`.
    2. Kies op fonts.google.com een font voor je headings.
    3. Kopieer de link-tags via Get font en Get embed code.
    4. Plak ze in de `<head>` van alle drie je pagina's, boven `style.css`.
    5. Gebruik het font in `style.css` voor `h1` en `h2`.
    6. Controleer met F12 bij Computed, helemaal onderaan bij **Rendered Fonts**, of het echt gebruikt wordt.

    ??? hint "Codehint (niet het antwoord)"
        ```css
        nav a {
          font-family: Roboto, sans-serif;
        }
        ```

    !!! klaar "Je bent klaar als:"
        Je headings staan in het font van Google, op alle drie je pagina's. Bij Computed in de DevTools zie je de naam van dat font staan.

=== blok-4 | Kleuren
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **color palette** | kleurenpalet | De vaste kleuren van je site. |
    | **contrast** | verschil | Het verschil tussen de tekstkleur en de achtergrond. Veel contrast is goed leesbaar. |
    | **opacity** | dekking | Hoe dekkend een kleur is: `0` is onzichtbaar en `1` is helemaal dekkend. |
    | **comment** | opmerking | Tekst in je code die de browser overslaat. In CSS zet je die tussen `/*` en `*/`. |

## Kleuren die bij elkaar passen

Een color palette is een vast rijtje kleuren voor je hele site. Kies het voordat je begint, en gebruik daarna alleen die kleuren.
{: .sub}

1. **Kies drie of vier kleuren.** Een donkere, een lichte en één opvallende. Meer heb je niet nodig.
2. **Gebruik een palette-site.** Op coolors.co druk je op de spatiebalk voor een nieuw palette. Met het slotje houd je een kleur vast.
3. **Verdeel ze 60 · 30 · 10.** 60% licht voor de achtergrond, 30% donker voor tekst en balken, 10% opvallend voor knoppen.

```demo titel="Voorbeeld van een palette"
<style>.r{display:flex;gap:8px}.r div{flex:1;border-radius:8px;padding:30px 8px 8px;font-size:12px;border:1px solid #b8bddc}b{display:block;font-size:13px}</style>
<div class="r">
<div style="background:#E8EAF6"><b>Licht</b>#E8EAF6<br>achtergrond</div>
<div style="background:#FFFFFF"><b>Wit</b>#FFFFFF<br>cards</div>
<div style="background:#1B1F3B;color:#fff"><b>Donker</b>#1B1F3B<br>tekst en balken</div>
<div style="background:#E44D26;color:#fff"><b>Opvallend</b>#E44D26<br>knoppen en active</div>
</div>
```

!!! tip "Twijfel je?"
    Kijk hoe een site die je vaak gebruikt het doet. Ook daar zie je meestal maar een paar kleuren terugkomen.

## Contrast en opacity

Een mooie kleur is pas goed als je de tekst ook kunt lezen.
{: .sub}

```demo titel="Contrast: tekst tegen achtergrond"
<style>.r{display:flex;gap:8px}.r div{flex:1;padding:10px;border-radius:6px;font-weight:bold;text-align:center;border:1px solid #ddd}</style>
<div class="r"><div style="background:#fff;color:#1B1F3B">Goed</div><div style="background:#fff;color:#ddd">Slecht</div><div style="background:#fff;color:#f5e663">Slecht</div><div style="background:#1B1F3B;color:#fff">Goed</div></div>
```

Klik in de DevTools bij Styles op het gekleurde vierkantje naast de tekstkleur (`color`). In het venster dat opent staat Contrast ratio. Staat daar een vinkje, dan is je tekst goed te lezen.

**`rgba`: een kleur die doorzichtig is**

```css
.card {
  background-color: rgba(255, 255, 255, 0.8);
}
```

1. **`255, 255, 255`** is rood, groen, blauw: elk van 0 tot 255. Dit is wit.
2. **`0.8`** is de opacity: hoe dekkend de kleur is. `0` = helemaal doorzichtig (je ziet niets), `1` = helemaal niet doorzichtig.

!!! tip "Waar heb je dit in blok 5 en 6 voor nodig?"
    In blok 5 zet je een foto achter je `<header>`. Met `rgba` leg je er een card of een donkere overlay overheen, waar de foto nog een beetje doorheen schijnt.

??? check "Check: kleuren"
    **1. Wat doet de 0.5 in `rgba(0, 0, 0, 0.5)`?**

    - A. Maakt de kleur 5x meer doorzichtig
    - B. Maakt de tekst half zo groot
    - C. Maakt de kleur rood
    - D. Maakt de kleur half doorzichtig

    **2. Welke kleur tekst op welke achtergrond is het best te lezen?**

    - A. Lichtgrijze tekst op wit
    - B. Gele tekst op wit
    - C. Donkerblauwe tekst op wit
    - D. Rode tekst op groen

    ??? antwoord "Bekijk de antwoorden"
        **1. D – de kleur wordt half doorzichtig.** De eerste drie getallen zijn rood, groen en blauw. Het vierde getal is de opacity, dus hoe dekkend de kleur is: 1 is helemaal dekkend en 0 is helemaal doorzichtig. 0.5 zit precies in het midden, dus de kleur is half doorzichtig.

        **2. C – donkerblauwe tekst op wit.** Donker op licht geeft veel contrast. Lichtgrijs en geel op wit zijn slecht te lezen. Rood en groen kunnen sommige mensen niet goed uit elkaar houden.

!!! opdracht "4. Kies je eigen palette"
    Ongeveer 15 minuten · Je werkt in: `opdracht-4`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-3` naar `opdracht-4`.
    2. Maak op coolors.co een palette en kies drie of vier kleuren.
    3. Schrijf de hexcodes bovenaan in `style.css` tussen `/*` en `*/`. Zo'n stukje heet een comment: de browser slaat het over.
    4. Pas de kleuren van `body`, `header`, `nav` en `footer` aan je palette aan.
    5. Geef `.active` en de hover van je menu je opvallende kleur.
    6. Controleer met de DevTools het contrast van je tekst.

    ??? hint "Codehint (niet het antwoord)"
        ```css
        /* mijn palette
           #E8EAF6 licht
           #1B1F3B donker
           #E44D26 opvallend */

        body {
          background-color: #E8EAF6;
        }
        ```

    !!! klaar "Je bent klaar als:"
        Je hele site gebruikt alleen de kleuren uit je palette, en in de DevTools staat een vinkje bij het contrast van je tekst.

=== blok-5 | Background image
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **background image** | achtergrondafbeelding | Een foto achter de inhoud van een element. |
    | **cover** | bedekken | De foto vult het hele vlak. |
    | **repeat** | herhalen | De foto komt steeds opnieuw naast en onder elkaar, als tegels. |

## Een foto als achtergrond

Met `background-image` zet je een image achter je tekst.
{: .sub}

1. **`background-image: url()`.** Tussen de haakjes staat het path naar je foto, tussen aanhalingstekens.
2. **Het path begint bij `style.css`.** De browser zoekt vanaf je CSS-bestand. `style.css` staat naast `images`, dus: `images/header.jpg`.
3. **Je tekst staat erbovenop.** De foto ligt achter alles wat in het element staat. Je `<h1>` staat er gewoon overheen.

```text
opdracht-5/
   index.html
   style.css
   images/
      header.jpg
```

```css
header {
  background-image: url("images/header.jpg");
}
```

!!! tip "Waarom geen `<img>`?"
    Een `<img>` is inhoud: een foto die bij je verhaal hoort. Een achtergrond is versiering. Daar zet je tekst overheen, en hij staat in je CSS.

## De foto netjes laten passen

Zonder extra declarations herhaalt de foto zich als tegels, of zie je maar een stukje.
{: .sub}

| Declaration | Wat doet het? |
|---|---|
| `background-size: cover` | Vult het hele vlak. Geen lege plekken. Past de foto niet precies, dan wordt er een stukje van de rand afgesneden. |
| `background-position: center` | Het midden van de foto blijft altijd zichtbaar. Wordt er iets afgesneden, dan gebeurt dat aan de randen. |
| `background-repeat: no-repeat` | Zonder deze declaration herhaalt de browser een foto die kleiner is dan het vlak, als tegels naast en onder elkaar. |
| `background-color` | Kleur als fallback. Laadt de foto niet, dan zie je deze kleur. Kies er een die past. |

```css
header {
  background-image: url("images/header.jpg");
  background-size: cover;
  background-position: center;
  background-repeat: no-repeat;
  background-color: #1B1F3B;
}
```

!!! tip "Is je tekst slecht te lezen?"
    Kies een rustige foto en maak je tekst wit. In blok 6 leer je een donkere overlay over de foto te leggen.

??? check "Check: background image"
    **1. Je wilt in `style.css` de foto `header.jpg` als achtergrond gebruiken. De foto staat in de map `images`, en die map staat naast `style.css`. Welke code is goed?**

    - A. `url("header.jpg")`
    - B. `url("images/header.jpg")`
    - C. `url("../header.jpg")`
    - D. `src("images/header.jpg")`

    **2. Een element heeft een background image. Met welke declaration vult de foto het hele vlak, zonder lege plekken?**

    - A. `background-size: cover;`
    - B. `background-repeat: repeat;`
    - C. `background-color: cover;`
    - D. `width: 100%;`

    ??? antwoord "Bekijk de antwoorden"
        **1. B – `url("images/header.jpg")`.** Het path begint bij `style.css`. Vanaf daar ga je de map `images` in. `src` gebruik je bij `<img>`, niet in je CSS.

        **2. A – `background-size: cover;`** `cover` maakt de foto zo groot dat het hele vlak bedekt is. `repeat` zet hem juist als tegels naast elkaar, en `cover` is geen kleur.

!!! opdracht "5. Zet een foto achter je header"
    Ongeveer 15 minuten · Je werkt in: `opdracht-5`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-4` naar `opdracht-5`.
    2. Zet een brede foto in `images`, bijvoorbeeld van unsplash.com. Noem hem `header.jpg`.
    3. Geef je `<header>` een `background-image` met het path naar die foto.
    4. Voeg `background-size: cover` en `background-position: center` toe.
    5. Geef je `<header>` `padding: 60px 20px`, zodat de foto ruimte krijgt.
    6. Zie je geen foto? Kijk met F12 in de Console naar een rode 404.

    ??? hint "Codehint (niet het antwoord)"
        ```css
        .card {
          background-image: url("images/patroon.png");
          background-size: ...;
        }
        ```

    !!! klaar "Je bent klaar als:"
        Achter je naam bovenaan staat een foto die het hele vlak vult, op alle drie je pagina's.

=== blok-6 | Gradient en shadow
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **gradient** | kleurverloop | De ene kleur loopt langzaam over in de andere. |
    | **overlay** | laag eroverheen | Een doorzichtige laag over een foto, zodat je de tekst beter kunt lezen. |
    | **shadow** | schaduw | Een schaduw achter een element of achter letters. |
    | **blur** | vervaging | Hoe vaag de rand van de shadow is. |

## Een gradient

Met `linear-gradient` loopt de ene kleur langzaam over in de andere.
{: .sub}

1. **Een gradient is een image.** Daarom schrijf je hem bij `background-image`, niet bij `background-color`.
2. **Eerst de richting, dan de kleuren.** `to right` loopt van links naar rechts. Zonder richting gaat het van boven naar beneden.
3. **Ook voor een donkere overlay.** Een gradient kan ook bovenop je foto liggen. Hoe dat werkt, zie je hieronder.

```css
nav {
  background-image: linear-gradient(to right, #2965F1, #1B1F3B);
}
```

```demo titel="`linear-gradient(to right, #2965F1, #1B1F3B)`"
<div style="height:50px;border-radius:8px;background-image:linear-gradient(to right,#2965F1,#1B1F3B)"></div>
```

## Een donkere overlay over je foto

Je foto wordt donkerder, zodat witte tekst er goed op te lezen is.
{: .sub}

1. **Wat is het?** Een doorzichtige zwarte laag over je foto. Net een zonnebril: je ziet de foto nog, maar donkerder.
2. **Waarom een gradient?** `background-color` ligt altijd ónder je foto. Een gradient is een image, en die mag erbovenop.
3. **Twee keer dezelfde kleur.** Je gaat van zwart naar hetzelfde zwart. Daardoor zie je geen gradient, maar één egale laag. Een opacity van `0.5` is half doorzichtig.

```css
header {
  background-image:
    linear-gradient(rgba(0, 0, 0, 0.5), rgba(0, 0, 0, 0.5)),
    url("images/header.jpg");
  background-size: cover;
}
```

<div class="naast" markdown>

```demo titel="Zonder overlay"
<div style="padding:26px;color:#fff;text-align:center;font-size:20px;font-weight:bold;background:linear-gradient(135deg,#bcd3f5,#f5d7a8)">Sam Jansen</div>
```

```demo titel="Met donkere overlay"
<div style="padding:26px;color:#fff;text-align:center;font-size:20px;font-weight:bold;background:linear-gradient(rgba(0,0,0,.5),rgba(0,0,0,.5)),linear-gradient(135deg,#bcd3f5,#f5d7a8)">Sam Jansen</div>
```

</div>

!!! let-op "Eén `background-image`, met een komma"
    Zet de overlay vóór je `url()`, in dezelfde declaration. Wat je als eerste noemt, ligt bovenop. Typ je een tweede `background-image` eronder, dan gaat die voor (override) en is je foto weg.

## Shadow geven

Een shadow laat je card een beetje boven de pagina zweven.
{: .sub}

```css
box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
/*          opzij omlaag blur  kleur          */
```

<div class="naast" markdown>

```demo titel="Zonder shadow"
<style>body{background:#E8EAF6}</style><div style="background:#fff;padding:16px;border-radius:8px">Plakt plat op de pagina</div>
```

```demo titel="Met shadow"
<style>body{background:#E8EAF6}</style><div style="background:#fff;padding:16px;border-radius:8px;box-shadow:0 4px 12px rgba(0,0,0,.15)">Lijkt los van de pagina</div>
```

</div>

Houd het rustig: een lichte, vage shadow ziet er netter uit dan een harde zwarte rand.

!!! tip "`text-shadow` werkt net zo"
    Alleen om de letters, niet om het hele element. Handig voor witte tekst op een foto. De vier values betekenen hetzelfde als bij `box-shadow`: opzij, omlaag, blur (hoe vaag) en de kleur. `h1 { text-shadow: 1px 1px 3px black; }`

??? check "Check: gradient en shadow"
    **1. Je wilt een gradient van twee kleuren als achtergrond maken met `linear-gradient`. Bij welke CSS-property schrijf je dat?**

    - A. `color`
    - B. `background-image`
    - C. `background-color`
    - D. `border`

    **2. Wat doet de `12px` in `box-shadow: 0 4px 12px gray;`?**

    - A. Shadow `12px` naar rechts
    - B. Shadow `12px` omlaag
    - C. Hoe dik de rand is
    - D. Blur: hoe vaag de shadow is

    ??? antwoord "Bekijk de antwoorden"
        **1. B – `background-image`.** Voor de browser is een gradient een image. Daarom hoort hij bij `background-image`, net als een foto.

        **2. D – blur: hoe vaag de shadow is.** Het eerste getal is opzij, het tweede omlaag en het derde de blur. Hoe groter dat getal, hoe zachter de shadow.

!!! opdracht "6. Gradient en shadow"
    Ongeveer 15 minuten · Je werkt in: `opdracht-6`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-5` naar `opdracht-6`.
    2. Geef je `<nav>` een gradient met twee kleuren uit je palette.
    3. Leg een donkere overlay over de foto in je `<header>`. Hoe? Zie 'Een donkere overlay over je foto' hierboven.
    4. Geef je `<h1>` witte tekst en een `text-shadow`.
    5. Geef `.card` een `box-shadow`.
    6. Verander in de DevTools de getallen van je shadow tot je hem mooi vindt.

    ??? hint "Codehint (niet het antwoord)"
        ```css
        footer {
          background-image: linear-gradient(to bottom, #E8EAF6, #FFFFFF);
        }
        img {
          box-shadow: 0 2px 6px gray;
        }
        ```

    !!! klaar "Je bent klaar als:"
        Je navbar loopt van de ene kleur in de andere, je naam is goed te lezen op de foto, en je cards zweven een beetje.

=== blok-7 | Breedte en centreren
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **max-width** | maximale breedte | Een element wordt nooit breder dan deze maat. |
    | **width** | breedte | Hoe breed een element is. |
    | **center** | midden | Iets in het midden zetten. In het Nederlands zeg je ook wel centreren. |

## Hoe breed is een element?

Uit zichzelf is een element zoals `<div>` of `<main>` net zo breed als het scherm.
{: .sub}

1. **`width`.** Een vaste breedte, zoals `width: 300px`. Op een klein scherm past dat soms niet. In deze module gebruik je `width` niet.
2. **`max-width`.** Nooit breder dan dit, bijvoorbeeld `max-width: 800px`. Op een klein scherm wordt hij smaller. In deze module gebruik je alleen `max-width`.
3. **Procenten.** `width: 50%` is de helft van de container waar het element in staat.

```demo titel="Boven: zo breed als het scherm. Onder: `max-width`, de rest blijft leeg."
<style>div{background:#E8EAF6;border-radius:6px;padding:8px;margin-bottom:8px;font-size:13px}</style>
<div>Zonder max-width: zo breed als het scherm</div>
<div style="max-width:60%">Met max-width: stopt bij een vaste breedte</div>
```

!!! tip "Lange regels lezen lastig"
    Bij heel lange regels raak je de draad kwijt. Daarom maken sites hun tekst meestal niet breder dan zo'n `800px`.

## Een element in het midden zetten

Met `margin: 0 auto` verdeelt de browser de lege ruimte eerlijk.
{: .sub}

1. **`margin: 0 auto`.** `0` is boven en onder. `auto` is links en rechts: de browser verdeelt de lege ruimte gelijk.
2. **Werkt alleen met een breedte.** Zonder `max-width` is het element al zo breed als het scherm. Dan valt er niets te verdelen.
3. **Images die meekrimpen.** `img` met `max-width: 100%` wordt nooit breder dan de container waar hij in staat.

```css
main {
  max-width: 800px;
  margin: 0 auto;
}

img {
  max-width: 100%;
}
```

```demo titel="`<main>` met `max-width` en `margin: 0 auto`"
<style>body{background:#f6f7fc}main{max-width:60%;margin:0 auto;background:#E8EAF6;border-radius:6px;padding:12px;text-align:center}</style>
<main>main staat in het midden</main>
```

!!! onthoud "Niet hetzelfde als `text-align`"
    `text-align: center` zet de tekst in het midden. `margin: 0 auto` zet het hele element in het midden.

??? check "Check: breedte en centreren"
    **1. Een element heeft `max-width: 800px` en staat links op de pagina. Welke declaration zet het element in het midden?**

    - A. `margin: 0 auto;`
    - B. `text-align: center;`
    - C. `padding: auto;`
    - D. `align: middle;`

    **2. Een element heeft `max-width: 800px`. Wat gebeurt er met dat element op een telefoon met een scherm van `400px` breed?**

    - A. Het element steekt uit het scherm
    - B. De letters worden kleiner
    - C. Het element verdwijnt
    - D. Het element wordt smaller

    ??? antwoord "Bekijk de antwoorden"
        **1. A – `margin: 0 auto;`** `auto` verdeelt de lege ruimte links en rechts gelijk. `text-align: center` zet alleen de tekst in het midden, niet het element.

        **2. D – het element wordt smaller.** `max-width` is een grens, geen vaste maat. Is het scherm smaller, dan wordt het element gewoon mee smaller. Met `width: 800px` zou het wel uitsteken.

!!! opdracht "7. Zet je inhoud in het midden"
    Ongeveer 10 minuten · Je werkt in: `opdracht-7`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-6` naar `opdracht-7`.
    2. Geef `main` een `max-width` van `800px`.
    3. Zet `main` in het midden met `margin: 0 auto`.
    4. Geef `img` een `max-width` van `100%`.
    5. Maak je browservenster smaller en kijk wat er gebeurt.
    6. Druk in de DevTools op Ctrl + Shift + M en kies bovenin een telefoon.

    ??? hint "Codehint (niet het antwoord)"
        ```css
        footer p {
          max-width: 400px;
          margin: 0 auto;
        }
        ```

    !!! klaar "Je bent klaar als:"
        Op een breed scherm staan je cards netjes in het midden. Op een telefoon steekt er niets uit, ook je foto niet.

=== blok-8 | Hover en `transition`
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **transition** | overgang | Een verandering die rustig gaat, in plaats van in één keer. |
    | **transform** | vervormen | De property waarmee je een element verschuift of groter maakt. |

## Reageren op je muis

`:hover` kende je al van je menu. Het werkt op elk element.
{: .sub}

1. **`:hover` op een card.** `.card:hover` geldt alleen zolang je muis op de card staat.
2. **Geen spatie voor de dubbele punt.** `.card:hover` werkt. `.card :hover` niet, want een spatie betekent binnen.
3. **`transform`.** `translateY(-4px)` schuift iets 4 pixels omhoog. `scale(1.05)` maakt het een beetje groter.

```css
.card:hover {
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.25);
  transform: translateY(-4px);
}
```

!!! tip "Testen met `:hov`"
    In de DevTools staat bij Styles een knopje `:hov`. Vink daar hover aan. Dan blijft het element in de hover-stand staan, ook als je je muis weghaalt.

## Rustig veranderen met `transition`

Zonder `transition` springt een kleur in één keer om. Met `transition` glijdt hij.
{: .sub}

1. **Zet `transition` in de gewone rule.** Dus in `.card`, niet in `.card:hover`. Dan gaat het heen én terug soepel.
2. **Eerst schrijf je wát er verandert, dan hoe lang het duurt.** `transition: background-color 0.3s;` `0.3s` is drie tiende van een seconde.
3. **`all` voor alles tegelijk.** `transition: all 0.3s;` Handig als er meerdere dingen veranderen.

```css
nav a {
  transition: background-color 0.3s;
}

.card {
  transition: all 0.3s;
}
```

<div class="naast" markdown>

```demo titel="Zonder `transition`: ga met je muis erover"
<style>body{background:#E8EAF6}.card{background:#fff;padding:16px;border-radius:8px;box-shadow:0 4px 12px rgba(0,0,0,.15);margin-top:6px}.card:hover{transform:translateY(-4px);box-shadow:0 8px 20px rgba(0,0,0,.25)}</style>
<div class="card">Springt in één keer</div>
```

```demo titel="Met `transition: all 0.3s`"
<style>body{background:#E8EAF6}.card{background:#fff;padding:16px;border-radius:8px;box-shadow:0 4px 12px rgba(0,0,0,.15);margin-top:6px;transition:all .3s}.card:hover{transform:translateY(-4px);box-shadow:0 8px 20px rgba(0,0,0,.25)}</style>
<div class="card">Glijdt rustig omhoog</div>
```

</div>

!!! tip "Houd het kort"
    Tussen `0.2s` en `0.5s` voelt goed. Duurt het langer, dan zit je bezoeker te wachten.

??? check "Check: hover en `transition`"
    **1. Een element met de class `card` krijgt bij `.card:hover` een andere kleur. Je wilt dat die kleur rustig verandert, met `transition`. Waar zet je `transition`?**

    - A. Alleen bij `:hover`
    - B. In je HTML
    - C. Bij de gewone rule, zoals `.card`
    - D. In de `<head>`

    **2. Een element met de class `card` moet veranderen als je muis erop staat. Welke selector is goed geschreven?**

    - A. `.card :hover`
    - B. `.card:hover`
    - C. `.card.hover`
    - D. `card:hover`

    ??? antwoord "Bekijk de antwoorden"
        **1. C – bij de gewone rule, zoals `.card`.** Dan werkt de `transition` als je muis erop gaat én als je muis weggaat. Staat hij alleen bij `:hover`, dan springt het terug.

        **2. B – `.card:hover`.** Geen spatie, en een dubbele punt. Met een spatie zoekt de browser binnen de card. Met een punt zoekt hij een class `hover`, en zonder punt een tag `card`.

!!! opdracht "8. Laat je site reageren"
    Ongeveer 15 minuten · Je werkt in: `opdracht-8`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-7` naar `opdracht-8`.
    2. Maak een rule `.card:hover` met een grotere shadow.
    3. Laat de card bij hover `4px` omhoog schuiven met `transform`.
    4. Geef `.card` een `transition: all 0.3s`.
    5. Geef ook `nav a` een `transition` op `background-color`.
    6. Test je hover met het knopje `:hov` in de DevTools.

    ??? hint "Codehint (niet het antwoord)"
        ```css
        img {
          transition: all 0.5s;
        }
        img:hover {
          transform: scale(1.05);
        }
        ```

    !!! klaar "Je bent klaar als:"
        Gaat je muis over een card, dan komt die soepel een stukje omhoog. De knoppen in je menu veranderen rustig van kleur.

=== eindopdracht | Eindopdracht
!!! opdracht eind "Maak je site echt mooi"
    Je werkt in je map `eindopdracht`. Kopieer eerst alle bestanden en mappen uit `opdracht-8` naar `eindopdracht`.
    {: .meta}

    **Op je site staat:**

    - Map `eindopdracht` met je drie pagina's, `style.css` en de map `images`
    - Je palette als comment bovenin `style.css`, en je site gebruikt alleen die kleuren
    - Een Google Font, gekoppeld in de `<head>` van elke pagina
    - Een `font-family` met fallback en een `line-height` voor je tekst
    - Een foto achter je `<header>`, met `cover` en een donkere overlay
    - Een gradient op je `<nav>` of je `<footer>`
    - Cards met een shadow die bij hover soepel omhoog komen
    - `<main>` met een `max-width`, netjes in het midden
    {: .checklist}

    !!! klaar "Je bent klaar als:"
        Alles uit de lijst hierboven staat op je site. Op alle drie je pagina's zie je je Google Font, de kleuren uit je palette en de foto achter je `<header>`. De tekst op die foto is goed te lezen. Ga je met je muis over een card, dan komt die soepel een stukje omhoog.

    !!! tip "Bonus (niet verplicht)"
        Laat je menuknoppen groter worden met `transform: scale(1.1)`, of geef je foto bij hover ronde hoeken met `border-radius`.

Alles wat je nodig hebt, heb je in de mini-opdrachten al een keer gemaakt. Kijk gerust terug in je eigen mappen.

## Inleveren

Zip de hele map `module3-jouwnaam`. Daarin zitten `opdracht-1` tot en met `opdracht-8` en de map `eindopdracht`. Noem de zip `module3-jouwnaam.zip`.

**Checklist: vink af voordat je inlevert**

- Map `module3-jouwnaam` met `opdracht-1` tot en met `opdracht-8`
- Map `eindopdracht` met drie html-bestanden en `style.css`
- De `<link>`-tags van Google Fonts in de `<head>` van elke pagina
- Je foto's in de map `images`
- Geen gele driehoekjes meer in de DevTools
- Alle map- en bestandsnamen met kleine letters
- Alles opgeslagen met Ctrl + S
- Elke pagina opent goed met Live Server
{: .checklist}

!!! tip "Zo maak je een zip"
    Rechtsklik op de map `module3-jouwnaam` en kies **Comprimeren naar > ZIP-bestand**. Op oudere Windows: **Kopiëren naar > Gecomprimeerde map**.

!!! tip "Werk je thuis?"
    Je hebt VS Code, een browser (Chrome of Edge) en internet nodig. Zonder internet laadt je Google Font niet. Kom je er niet uit? Schrijf je vraag op en neem hem mee.

Twijfel je of iets af is? Kijk bij **Je bent klaar als** bij die opdracht.

=== werkt-het-niet | Debugging: werkt het niet?
Met de DevTools vind je de fout meestal binnen een minuut.
{: .sub}

1. **Heb je alles opgeslagen?** Een witte stip op een tabblad in VS Code betekent: nog niet opgeslagen.
2. **Streep erdoor in de DevTools?** Dat is een override: een andere declaration gaat voor. Kijk welke declaration wel geldt, zonder streep.
3. **Geel driehoekje?** Typefout in de property of value. Controleer letter voor letter.
4. **Google Font doet niets?** Staan de link-tags in de `<head>` van déze pagina? Klopt de naam precies?
5. **Background image zie je niet?** Kijk in de Console naar een rode 404. Het path begint bij `style.css`.
6. **`margin: 0 auto` werkt niet?** Heeft het element een `max-width`? Zonder breedte valt er niets te verdelen.

!!! tip "Nog steeds niet?"
    Vraag eerst een klasgenoot, daarna je docent. Laat de DevTools openstaan, dan zoeken jullie samen.

=== naslag | Naslag
## Letters, kleur en achtergrond

Alles van blok 1 t/m 5 bij elkaar. Kijk hier eerst als je iets kwijt bent.
{: .sub}

Fonts en kleur
{: .bestandsnaam}

```css
font-family: Verdana, sans-serif;
font-family: "Open Sans", sans-serif;
font-weight: bold;
font-style: italic;
line-height: 1.5;

color: #1B1F3B;
background-color: rgba(0, 0, 0, 0.5);
```

Background image
{: .bestandsnaam}

```css
header {
  background-image: url("images/header.jpg");
  background-size: cover;
  background-position: center;
  background-repeat: no-repeat;
  background-color: #1B1F3B;
}
```

!!! tip "Google Fonts in het kort"
    fonts.google.com, Get font, Get embed code. Plak de link-tags in de `<head>`, boven `style.css`, op elke pagina.

!!! onthoud "Paths in CSS"
    Een path in `url()` begint bij `style.css`, niet bij je HTML-bestand. Rode 404 in de Console? Dan klopt het path niet.

## Shadow, breedte en hover

Alles van blok 6 t/m 8, en de sneltoetsen van de DevTools.
{: .sub}

Gradient, shadow en breedte
{: .bestandsnaam}

```css
background-image: linear-gradient(to right, #2965F1, #1B1F3B);
box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
text-shadow: 1px 1px 3px black;

main {
  max-width: 800px;
  margin: 0 auto;
}
img { max-width: 100%; }
```

Hover en transition
{: .bestandsnaam}

```css
.card {
  transition: all 0.3s;
}
.card:hover {
  transform: translateY(-4px);
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.25);
}
```

!!! tip "DevTools"
    F12 opent ze. Ctrl + Shift + C wijst iets aan. Ctrl + Shift + M toont een telefoon. Streep erdoor: override. Geel driehoekje: typefout.

!!! onthoud "Onthoud"
    Wat je in de DevTools verandert, is weg na verversen. Typ het over in `style.css` en sla op met Ctrl + S.

=== vaktermen | Vaktermen
Leer vooral de Engelse vakterm. De vertaling helpt je om hem te begrijpen, maar in het werk gebruik je de vakterm. De termen van module 1 tot en met 2 staan op de pagina Vaktermen van die modules.
{: .sub}

!!! vakterm "De belangrijkste vaktermen van module 3"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **override** | overschrijven, voorgaan | Een declaration gaat voor op een andere declaration voor dezelfde property. |
    | **Console** | berichtenvenster | Het tabblad in de DevTools met meldingen en fouten. |
    | **fallback** | reserve | Wat de browser gebruikt als het eerste font niet werkt. |
    | **color palette** | kleurenpalet | De vaste kleuren van je site. |
    | **contrast** | verschil | Het verschil tussen de tekstkleur en de achtergrond. Veel contrast is goed leesbaar. |
    | **opacity** | dekking | Hoe dekkend een kleur is: `0` is onzichtbaar en `1` is helemaal dekkend. |
    | **comment** | opmerking | Tekst in je code die de browser overslaat. In CSS zet je die tussen `/*` en `*/`. |
    | **background image** | achtergrondafbeelding | Een foto achter de inhoud van een element. |
    | **gradient** | kleurverloop | De ene kleur loopt langzaam over in de andere. |
    | **overlay** | laag eroverheen | Een doorzichtige laag over een foto, zodat je de tekst beter kunt lezen. |
    | **shadow** | schaduw | Een schaduw achter een element of achter letters. |
    | **max-width** | maximale breedte | Een element wordt nooit breder dan deze maat. |
    | **transition** | overgang | Een verandering die rustig gaat, in plaats van in één keer. |

## Andere vaktermen in deze module

Deze termen kom je in module 3 ook tegen. Je hoeft ze niet uit je hoofd te leren, maar je kunt ze hier opzoeken.
{: .sub}

| Vakterm | Vertaling | Uitleg |
|---|---|---|
| **404** (not found) | niet gevonden | De browser kan een bestand niet vinden. |
| **inspect** | inspecteren, bekijken | Met de DevTools kijken hoe een element gemaakt is. |
| **sans-serif** | zonder schreef | Een font zonder kleine voetjes aan de letters. Een font met voetjes heet serif. |
| **weight** | gewicht, dikte | Hoe dik de letters zijn, met `font-weight`. |
| **italic** | cursief, schuin | Schuine letters, met `font-style: italic`. |
| **line-height** | regelhoogte | De ruimte tussen de regels van je tekst. |
| **embed code** | insluitcode | Code die je kopieert om iets van een andere site te gebruiken, zoals een Google Font. |
| **cover** | bedekken | De foto vult het hele vlak. |
| **repeat** | herhalen | De foto komt steeds opnieuw naast en onder elkaar, als tegels. |
| **blur** | vervaging | Hoe vaag de rand van de shadow is. |
| **width** | breedte | Hoe breed een element is. |
| **center** | midden | Iets in het midden zetten. In het Nederlands zeg je ook wel centreren. |
| **transform** | vervormen | De property waarmee je een element verschuift of groter maakt. |
| **styles** | stijlen | Het tabblad in de DevTools met de CSS van een element. |
| **computed** | berekend | Het tabblad in de DevTools met de values die de browser echt gebruikt. |
| **font-family** | lettertypefamilie | De property waarmee je een font kiest. |
| **contrast ratio** | contrastverhouding | Het getal in de DevTools dat zegt hoe goed je tekst te lezen is. |
| **rgba** (red, green, blue, alpha) | rood, groen, blauw, dekking | Een kleur met een eigen opacity. |
| **url** (uniform resource locator) | webadres, path | Geeft in CSS aan waar je foto staat. |
| **position** | positie, plek | Komt voor in `background-position`: welk deel van de foto zichtbaar blijft. |
| **linear** | in een rechte lijn | Komt voor in `linear-gradient`: een gradient in één richting. |
| **auto** | automatisch | De browser verdeelt de lege ruimte zelf. |
| **translate** | verplaatsen | Komt voor in `translateY(-4px)`: het element schuift omhoog. |
| **scale** | schalen | Een element groter of kleiner maken. |
