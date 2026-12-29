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
| Cards met een schaduw die omhoog schuiven als je muis erop staat | `box-shadow` en `:hover` |
| De inhoud in het midden van de pagina | `max-width` en `margin` |

```demo titel="Zo kan je site er aan het eind uitzien. Ga met je muis op een card staan."
<style>body{background:#E8EAF6;padding:0;font-family:Verdana,sans-serif}header{background:linear-gradient(rgba(0,0,0,.5),rgba(0,0,0,.5)),linear-gradient(135deg,#5b7bd5,#e48a5a);color:#fff;padding:28px 16px;text-align:center}h1{margin:0;font-family:Georgia,serif;text-shadow:1px 1px 3px #000}header p{margin:4px 0 0;font-size:14px}nav{background:linear-gradient(to right,#2965F1,#1B1F3B);padding:6px 10px}nav a{color:#fff;text-decoration:none;padding:6px 12px;font-size:14px}nav a.active{background:#E44D26}main{max-width:420px;margin:0 auto;padding:12px}.card{background:#fff;padding:12px 14px;border-radius:8px;margin-bottom:10px;box-shadow:0 4px 12px rgba(0,0,0,.15);transition:all .3s}.card:hover{transform:translateY(-4px);box-shadow:0 8px 20px rgba(0,0,0,.25)}.card h2{margin:0 0 2px;font-size:16px}.card p{margin:0;font-size:13px}</style>
<header><h1>Sam Jansen</h1><p>Student ICT in Utrecht</p></header>
<nav><a class="active" href="#">Home</a><a href="#">Hobby's</a><a href="#">Contact</a></nav>
<main><div class="card"><h2>Mijn hobby's</h2><p>Gamen en fietsen</p></div><div class="card"><h2>Over mij</h2><p>Ik woon in Utrecht</p></div></main>
```

!!! tip "Wil je iets terugkijken?"
    Op de pagina's [Naslag van module 1](../module-1/naslag.html) en [Naslag van module 2](../module-2/naslag.html) staat alle code van die modules bij elkaar. Je mag deze pagina's bij alle opdrachten gebruiken.

## Zo werk je

Voor deze module maak je in Documenten een nieuwe map: `module3-jouwnaam`. In die map zet je de mappen `opdracht-1` tot en met `opdracht-8` en de map `eindopdracht`. Dat doe je in opdracht 1.

In deze module werk je verder aan de site die je in module 2 hebt gemaakt. In `opdracht-1` zet je daarom een kopie van je eindopdracht van module 2. Vanaf opdracht 2 begin je steeds met een kopie van je vorige opdracht: je kopieert alle bestanden en mappen uit de vorige opdrachtmap naar de volgende opdrachtmap. In deze module verander je vooral je `style.css`.

| Blok | Onderwerp |
|---|---|
| 1 | De DevTools en een herhaling van module 2 |
| 2 | Fonts |
| 3 | Google Fonts |
| 4 | Kleuren |
| 5 | Background image |
| 6 | Gradient en shadow |
| 7 | Breedte en centreren |
| 8 | Hover en `transition` |

=== blok-1 | De DevTools en herhaling
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **override** | overschrijven, voorgaan | Twee declarations geven hetzelfde element een andere value voor dezelfde property. De browser gebruikt er maar één. De andere declaration is dan overschreven. |
    | **Console** | berichtenvenster | Het tabblad in de DevTools waarop de browser meldingen en fouten laat zien. |
    | **404** (not found) | niet gevonden | De foutcode die je ziet als de browser een bestand niet kan vinden. |
    | **inspect** | inspecteren, bekijken | Met de DevTools de HTML en de CSS van een element bekijken. |

## De DevTools: de CSS van een element bekijken

De DevTools zijn een onderdeel van je browser waarmee je een webpagina onderzoekt. In module 1 heb je er het box model van je knop mee bekeken. In deze module gebruik je de DevTools om te zien welke CSS bij een element hoort.
{: .sub}

1. **Open je pagina in je browser.** Dat doe je met Live Server.
2. **Druk op F12.** De DevTools openen. Je kunt ook rechtsklikken op je pagina en Inspecteren kiezen.
3. **Open het tabblad Elements.** Op dit tabblad zie je de HTML van je pagina.
4. **Kies een element.** Klik linksboven in de DevTools op het icoon met het pijltje. De sneltoets is Ctrl + Shift + C. Klik daarna op je pagina op het element dat je wilt bekijken.
5. **Bekijk de CSS bij Styles.** Het onderdeel Styles staat rechts naast de HTML. In een smal venster staat het onder de HTML. Je ziet hier alle rules die bij het gekozen element horen.

Bij Styles zie je bijvoorbeeld dit:

```css
element.style {
}
.card {
  background-color: white;
  padding: 20px;
  border-radius: 8px;
}
```

!!! tip "Waarvoor gebruik je Styles?"
    Ziet een element er anders uit dan je wilt? Bij Styles zie je welke CSS de browser voor dat element gebruikt en in welke rule die CSS staat. Zo vind je snel wat je moet veranderen.

!!! let-op "Gebeurt er niets als je op F12 drukt?"
    Op veel laptops moet je de Fn-toets ingedrukt houden. Druk dan op Fn + F12.

## Herhaling: je site van module 2

In deze module werk je verder aan je site van module 2. Die site bestaat uit deze onderdelen:
{: .sub}

1. **Drie pagina's met één `style.css`.** `index.html`, `hobbys.html` en `contact.html` hebben dezelfde styling.
2. **Een `<nav>` op elke pagina.** In de `<nav>` staat een `<ul>` met links. Met `display: inline-block` staan de links naast elkaar.
3. **Drie soorten selectors.** `nav` is een tagnaam, `.card` is een class en `#contact` is een `id`. Een spatie tussen twee selectors betekent "binnen": `nav a` geldt voor alle links in de `<nav>`.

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

## Fouten opsporen met de DevTools

In de DevTools staan tekens en meldingen die je helpen om fouten te vinden. Deze vier kom je vaak tegen:
{: .sub}

| Wat zie je? | Wat betekent het? |
|---|---|
| **Een streep door een declaration** | De browser gebruikt deze declaration niet, want een andere declaration voor dezelfde property gaat voor. Dat heet een override. |
| **Een geel driehoekje voor een declaration** | De browser begrijpt deze declaration niet. Meestal is dat een typefout, bijvoorbeeld `colr` in plaats van `color`. |
| **Een vinkje voor een declaration** | Met dit vinkje zet je de declaration tijdelijk uit en weer aan. Zo zie je wat de declaration op je pagina doet. Het vinkje verschijnt als je muis op de rule staat. |
| **De melding 404 in de Console** | De browser kan een bestand niet vinden, bijvoorbeeld een foto. Het path in je code klopt dan niet. De Console is een tabblad bovenin de DevTools. |

!!! let-op "Wijzigingen in de DevTools worden niet opgeslagen"
    Wat je in de DevTools verandert, verdwijnt als je de pagina ververst. Wil je een wijziging bewaren? Typ de wijziging dan over in je `style.css` en sla het bestand op met Ctrl + S.

??? check "Check: DevTools en herhaling"
    **1. Hoe open je de DevTools in je browser?**

    - A. F5
    - B. Ctrl + P
    - C. Ctrl + S
    - D. F12

    **2. Je kijkt in de DevTools bij Styles. Daar staat een declaration met een streep erdoor. Wat betekent dat?**

    - A. In de declaration staat een typefout.
    - B. Een andere declaration voor dezelfde property gaat voor.
    - C. De declaration is opgeslagen.
    - D. De browser kan het CSS-bestand niet vinden.

    ??? antwoord "Bekijk de antwoorden"
        **1. D – F12.** Je kunt ook rechtsklikken op je pagina en Inspecteren kiezen. F5 ververst alleen de pagina.

        **2. B – een andere declaration voor dezelfde property gaat voor.** Dat heet een override. Een typefout herken je aan het gele driehoekje.

!!! opdracht "1. Zet je werkmap klaar en gebruik de DevTools"
    Ongeveer 10 minuten · Je werkt in: `opdracht-1`
    {: .meta}

    1. Maak in Documenten een map `module3-jouwnaam`. Maak daarin de mappen `opdracht-1` tot en met `opdracht-8` en de map `eindopdracht`.
    2. Kopieer alle bestanden en mappen uit de map `eindopdracht` van module 2 naar `opdracht-1`.
    3. Open `module3-jouwnaam` in VS Code en start Live Server op `index.html`.
    4. Druk op F12. Klik in de DevTools op het icoon met het pijltje en klik daarna op je pagina op een card.
    5. Verander bij Styles de achtergrondkleur van `.card`.
    6. Typ de nieuwe kleur over in `style.css` en sla het bestand op met Ctrl + S.

    ??? hint "Codehint (niet het antwoord)"
        ```css
        .card {
          background-color: #FFF3E0;
        }
        ```

    !!! klaar "Je bent klaar als:"
        Je cards hebben een nieuwe kleur. Ververs je de pagina met F5, dan hebben je cards nog steeds de nieuwe kleur.

=== blok-2 | Fonts
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **fallback** | reserve | Wat de browser gebruikt als de eerste keuze er niet is, bijvoorbeeld een ander font. |
    | **sans-serif** | zonder schreef | Een font zonder schreven. Schreven zijn de kleine streepjes aan de uiteinden van letters. Een font met schreven heet serif. |
    | **weight** | gewicht, dikte | De dikte van de letters. Die stel je in met `font-weight`. |
    | **italic** | cursief, schuin | Schuine letters. Die maak je met `font-style: italic`. |
    | **line-height** | regelhoogte | De hoogte van een regel tekst. Met een grotere `line-height` staan de regels verder uit elkaar. |

## Een font kiezen

Met de property `font-family` bepaal je welk font een tekst heeft.
{: .sub}

```demo titel="Vier fonts die op elke Windows-laptop staan"
<style>.r{display:flex;gap:10px;flex-wrap:wrap}.r div{flex:1;min-width:130px;background:#f6f7fc;border-radius:8px;padding:10px}.n{font-size:20px;margin-bottom:4px}small{color:#5b6075;font-family:Arial;font-size:12px}</style>
<div class="r">
<div><div class="n" style="font-family:Arial">Sam Jansen</div><small><b>Arial</b> · zonder schreven. Ziet er strak en rustig uit.</small></div>
<div><div class="n" style="font-family:Verdana">Sam Jansen</div><small><b>Verdana</b> · zonder schreven, met brede letters. Is makkelijk te lezen.</small></div>
<div><div class="n" style="font-family:Georgia">Sam Jansen</div><small><b>Georgia</b> · met schreven. Lijkt op de letters in een boek.</small></div>
<div><div class="n" style="font-family:'Courier New'">Sam Jansen</div><small><b>Courier New</b> · alle letters zijn even breed. Lijkt op code.</small></div>
</div>
```

!!! onthoud "Geef altijd een fallback op"
    Niet elke computer heeft dezelfde fonts. Zet daarom achter het eerste font een komma en een tweede keuze: `font-family: Verdana, sans-serif;`. Staat Verdana niet op de computer, dan gebruikt de browser een ander font zonder schreven. Zo'n tweede keuze heet een fallback.

## Weight, `italic` en `line-height`

Met deze drie properties bepaal je hoe dik en schuin de letters zijn en hoe ver de regels uit elkaar staan.
{: .sub}

1. **`font-weight` bepaalt de dikte van de letters.** Met `bold` worden de letters dik. Met `normal` hebben ze de normale dikte.
2. **`font-style` bepaalt of de letters schuin staan.** Met `italic` staan de letters schuin. Met `normal` staan ze recht.
3. **`line-height` bepaalt de hoogte van elke regel.** Je schrijft een getal zonder `px`. Bij `1.5` is een regel anderhalf keer zo hoog als de lettergrootte. Er is dan meer ruimte tussen de regels, waardoor een lange tekst makkelijker te lezen is.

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

!!! tip "Probeer `line-height` uit in de DevTools"
    Kies in de DevTools een alinea met meerdere regels. Voeg bij Styles `line-height: 2` toe. De regels staan nu verder uit elkaar.

??? check "Check: fonts"
    **1. Wat betekent de komma in `font-family: Verdana, sans-serif;`?**

    - A. De browser gebruikt Verdana. Is dat font er niet, dan gebruikt hij een ander font zonder schreven.
    - B. De browser gebruikt beide fonts door elkaar in dezelfde tekst.
    - C. De browser maakt de letters van Verdana schuin.
    - D. De komma is een typefout.

    **2. Welke property zet meer ruimte tussen de regels?**

    - A. `font-size`
    - B. `font-weight`
    - C. `line-height`
    - D. `padding`

    ??? antwoord "Bekijk de antwoorden"
        **1. A.** De browser zoekt eerst het eerste font. Staat dat font niet op de computer, dan gebruikt de browser het volgende font. Het woord `sans-serif` staat voor een font zonder schreven.

        **2. C – `line-height`.** `font-size` maakt de letters zelf groter. `padding` maakt ruimte binnen de rand van een element, niet tussen de regels.

!!! opdracht "2. Geef je site een eigen font"
    Ongeveer 10 minuten · Je werkt in: `opdracht-2`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-1` naar `opdracht-2`.
    2. Geef `body` een `font-family` met een fallback.
    3. Kies een ander font voor je `<h1>`.
    4. Geef `body` een `line-height` van `1.5`.
    5. Maak de tekst in je `<footer>` schuin met `font-style`.
    6. Druk op F12 en kies met het icoon met het pijltje een alinea. Open het tabblad Computed. Helemaal onderaan, bij **Rendered Fonts**, staat welk font de browser voor die alinea gebruikt.

    ??? hint "Codehint (niet het antwoord)"
        ```css
        footer {
          font-family: "Courier New", monospace;
          line-height: 2;
        }
        ```

    !!! klaar "Je bent klaar als:"
        Je `<h1>` heeft een ander font dan je gewone tekst. De regels van je tekst staan verder uit elkaar dan eerst. De tekst in je `<footer>` is schuin.

=== blok-3 | Google Fonts
!!! vakterm "Nieuwe vakterm"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **embed code** | insluitcode | Code die je van een andere website kopieert om iets van die website op je eigen site te gebruiken, zoals een Google Font. |

## Een font kiezen op Google Fonts

Google Fonts is een website met meer dan duizend gratis fonts. Deze fonts hoeven niet op de computer van je bezoeker te staan, want de browser haalt ze van internet.
{: .sub}

1. **Ga naar fonts.google.com.** Typ dit adres in de adresbalk van je browser.
2. **Klik op een font.** Kies bijvoorbeeld Poppins of Roboto.
3. **Klik op Get font.** Deze knop staat rechtsboven.
4. **Klik op Get embed code.** Je ziet nu de code die je nodig hebt.
5. **Kopieer de link-tags.** Onder het kopje Web staan drie link-tags. Kopieer ze alle drie.

Plak de link-tags in de `<head>` van je pagina, boven de koppeling naar `style.css`:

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
    De browser leest je code van boven naar beneden. Staan de link-tags van Google bovenaan, dan kent de browser het font al als hij je `style.css` leest.

!!! onthoud "Gebruik niet meer dan twee fonts"
    Kies één font voor je headings en één font voor je tekst. Met meer fonts ziet je site er onrustig uit. Ook duurt het laden van de pagina dan langer.

## Het font gebruiken in je CSS

Heb je het font gekoppeld? Dan gebruik je de naam van het font in `font-family`.
{: .sub}

1. **Google geeft een voorbeeld.** Onder de link-tags staat CSS met de goede `font-family`. Deze declaration mag je overnemen.
2. **Zet een naam met een spatie tussen aanhalingstekens.** Je schrijft dus `"Open Sans"`. Bij een naam van één woord, zoals `Poppins`, zijn aanhalingstekens niet nodig.
3. **Koppel het font op elke pagina.** Zet de link-tags van Google in de `<head>` van alle drie je pagina's.

```css
body {
  font-family: "Open Sans", sans-serif;
}
h1 {
  font-family: Poppins, sans-serif;
}
```

!!! let-op "Verandert het font niet?"
    Controleer of je de naam precies zo hebt geschreven als op Google Fonts. Controleer ook of je internetverbinding werkt. Zonder internet kan de browser het font niet laden.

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
        **1. C – in de `<head>`.** Daar staat ook de koppeling naar je `style.css`. Zet de link-tags van Google boven die koppeling, en doe dat op elke pagina.

        **2. A – `font-family: "Open Sans", sans-serif;`** De naam heeft een spatie en staat daarom tussen aanhalingstekens. Achter de komma staat een fallback, voor als het font niet geladen kan worden. Bij B ontbreken de aanhalingstekens en de fallback. C en D zijn geen geldige CSS.

!!! opdracht "3. Haal een font van Google"
    Ongeveer 15 minuten · Je werkt in: `opdracht-3`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-2` naar `opdracht-3`.
    2. Kies op fonts.google.com een font voor je headings.
    3. Klik op Get font en daarna op Get embed code. Kopieer de drie link-tags.
    4. Plak de link-tags in de `<head>` van alle drie je pagina's, boven de koppeling naar `style.css`.
    5. Gebruik het font in `style.css` voor `h1` en `h2`.
    6. Controleer in de DevTools of de browser het font gebruikt. Kies een heading en open het tabblad Computed. Helemaal onderaan, bij **Rendered Fonts**, staat de naam van het font.

    ??? hint "Codehint (niet het antwoord)"
        ```css
        nav a {
          font-family: Roboto, sans-serif;
        }
        ```

    !!! klaar "Je bent klaar als:"
        Op alle drie je pagina's hebben je headings het font van Google. Bij Computed in de DevTools staat de naam van dat font.

=== blok-4 | Kleuren
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **color palette** | kleurenpalet | De vaste groep kleuren die je op je hele site gebruikt. |
    | **contrast** | verschil | Het verschil tussen de kleur van de tekst en de kleur van de achtergrond. Met veel contrast is tekst goed te lezen. |
    | **opacity** | dekking | Hoe doorzichtig een kleur is. Bij `0` is de kleur onzichtbaar. Bij `1` is de kleur helemaal niet doorzichtig. |
    | **comment** | opmerking | Tekst in je code die alleen voor mensen bedoeld is. De browser slaat een comment over. In CSS zet je een comment tussen `/*` en `*/`. |

## Kleuren die bij elkaar passen

Een color palette is een vaste groep kleuren voor je hele site. Kies eerst je color palette en gebruik daarna alleen die kleuren.
{: .sub}

1. **Kies drie of vier kleuren.** Kies in elk geval een donkere kleur, een lichte kleur en een opvallende kleur.
2. **Gebruik een website die kleuren voor je kiest.** Ga naar coolors.co en druk op de spatiebalk voor een nieuw palette. Wil je een kleur houden? Klik dan op het slotje bij die kleur.
3. **Verdeel de kleuren over je pagina.** Gebruik voor ongeveer 60% van de pagina de lichte kleur, bijvoorbeeld als achtergrond. Gebruik voor ongeveer 30% de donkere kleur, bijvoorbeeld voor tekst en balken. Gebruik voor ongeveer 10% de opvallende kleur, bijvoorbeeld voor knoppen.

```demo titel="Voorbeeld van een palette"
<style>.r{display:flex;gap:8px}.r div{flex:1;border-radius:8px;padding:30px 8px 8px;font-size:12px;border:1px solid #b8bddc}b{display:block;font-size:13px}</style>
<div class="r">
<div style="background:#E8EAF6"><b>Licht</b>#E8EAF6<br>achtergrond</div>
<div style="background:#FFFFFF"><b>Wit</b>#FFFFFF<br>cards</div>
<div style="background:#1B1F3B;color:#fff"><b>Donker</b>#1B1F3B<br>tekst en balken</div>
<div style="background:#E44D26;color:#fff"><b>Opvallend</b>#E44D26<br>knoppen en active</div>
</div>
```

!!! tip "Vind je het moeilijk om kleuren te kiezen?"
    Bekijk een website die je vaak gebruikt. Let op welke kleuren je daar ziet. De meeste websites gebruiken maar een paar kleuren.

## Contrast en opacity

Contrast is het verschil tussen de kleur van de tekst en de kleur van de achtergrond. Zorg voor veel contrast, zodat je bezoekers de tekst goed kunnen lezen.
{: .sub}

```demo titel="Vier teksten met goed en slecht contrast"
<style>.r{display:flex;gap:8px}.r div{flex:1;padding:10px;border-radius:6px;font-weight:bold;text-align:center;border:1px solid #ddd}</style>
<div class="r"><div style="background:#fff;color:#1B1F3B">Goed</div><div style="background:#fff;color:#ddd">Slecht</div><div style="background:#fff;color:#f5e663">Slecht</div><div style="background:#1B1F3B;color:#fff">Goed</div></div>
```

Met de DevTools controleer je het contrast van je tekst. Klik bij Styles op het gekleurde vierkantje naast de tekstkleur (`color`). Er opent een venster met de regel Contrast ratio. Staat bij die regel een vinkje, dan heeft je tekst genoeg contrast.

### Een doorzichtige kleur met `rgba`

Met `rgba` geef je een kleur op die een beetje doorzichtig is. Je schrijft vier getallen:

```css
.card {
  background-color: rgba(255, 255, 255, 0.8);
}
```

1. **De eerste drie getallen bepalen de kleur.** Ze geven aan hoeveel rood, groen en blauw er in de kleur zit. Elk getal ligt tussen 0 en 255. De kleur `255, 255, 255` is wit en de kleur `0, 0, 0` is zwart.
2. **Het vierde getal is de opacity.** Dit getal ligt tussen `0` en `1`. Bij `0` is de kleur onzichtbaar. Bij `1` is de kleur helemaal niet doorzichtig. Bij `0.8` is de kleur dus een klein beetje doorzichtig.

!!! tip "Waarvoor gebruik je `rgba` in deze module?"
    In blok 5 zet je een foto achter je `<header>`. In blok 6 leg je met `rgba` een donkere, doorzichtige laag over die foto. Daardoor is de tekst op de foto beter te lezen.

??? check "Check: kleuren"
    **1. Wat bepaalt de `0.5` in de kleur `rgba(0, 0, 0, 0.5)`?**

    - A. Dat de kleur vijf keer zo donker is
    - B. Dat de tekst half zo groot is
    - C. Dat de kleur rood is
    - D. Dat de kleur half doorzichtig is

    **2. Welke kleur tekst op welke achtergrond is het best te lezen?**

    - A. Lichtgrijze tekst op wit
    - B. Gele tekst op wit
    - C. Donkerblauwe tekst op wit
    - D. Rode tekst op groen

    ??? antwoord "Bekijk de antwoorden"
        **1. D – dat de kleur half doorzichtig is.** De eerste drie getallen bepalen hoeveel rood, groen en blauw er in de kleur zit. Het vierde getal is de opacity. Bij `0` is de kleur onzichtbaar en bij `1` is de kleur helemaal niet doorzichtig. `0.5` ligt daar precies tussenin.

        **2. C – donkerblauwe tekst op wit.** Een donkere tekst op een lichte achtergrond heeft veel contrast. Lichtgrijze en gele tekst op wit hebben weinig contrast. Rood en groen kunnen sommige mensen niet goed uit elkaar houden, omdat ze kleurenblind zijn.

!!! opdracht "4. Kies je eigen palette"
    Ongeveer 15 minuten · Je werkt in: `opdracht-4`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-3` naar `opdracht-4`.
    2. Maak op coolors.co een palette en kies drie of vier kleuren.
    3. Schrijf de hexcodes van je kleuren in een comment bovenaan in `style.css`. Een comment staat tussen `/*` en `*/`. De browser slaat een comment over.
    4. Pas de kleuren van `body`, `header`, `nav` en `footer` aan je palette aan.
    5. Gebruik je opvallende kleur als achtergrondkleur voor `.active` en `nav a:hover`.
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
        Op je hele site gebruik je alleen de kleuren uit je palette. In de DevTools staat bij de Contrast ratio van je tekst een vinkje.

=== blok-5 | Background image
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **background image** | achtergrondafbeelding | Een foto achter de inhoud van een element. |
    | **cover** | bedekken | Komt voor in `background-size: cover`: de foto vult het hele vlak. |
    | **repeat** | herhalen | Dezelfde foto staat meerdere keren naast en onder elkaar, zoals tegels op een muur. |

## Een foto als achtergrond

Met `background-image` zet je een foto achter de inhoud van een element.
{: .sub}

1. **Zet het path naar de foto in `url()`.** Het path staat tussen de haakjes en tussen aanhalingstekens.
2. **Het path begint bij je CSS-bestand.** De browser zoekt de foto vanaf de map waarin `style.css` staat. In dezelfde map staat ook de map `images`. Het path is dus `images/header.jpg`.
3. **De inhoud van het element staat voor de foto.** Zet je een foto achter je `<header>`, dan staat je `<h1>` op de foto.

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

!!! tip "Wanneer gebruik je `<img>` en wanneer `background-image`?"
    Gebruik `<img>` voor een foto die bij de inhoud van je pagina hoort, zoals een foto van jezelf. Gebruik `background-image` voor een foto die alleen versiering is en waar tekst op staat.

## De foto passend maken

Een foto heeft bijna nooit dezelfde vorm als het element. Is de foto te klein, dan herhaalt de browser de foto. Is de foto te groot, dan zie je maar een deel. Met deze declarations zorg je dat de foto goed past:
{: .sub}

| Declaration | Wat doet het? |
|---|---|
| `background-size: cover` | Maakt de foto zo groot dat het hele vlak gevuld is. Past de foto niet precies, dan valt een deel van de foto buiten het vlak. |
| `background-position: center` | Zet het midden van de foto in het midden van het vlak. Valt er een deel buiten het vlak, dan zijn dat de randen van de foto. |
| `background-repeat: no-repeat` | Zorgt ervoor dat de browser de foto maar één keer toont. Zonder deze declaration herhaalt de browser een foto die te klein is. |
| `background-color` | Geeft het vlak een kleur als fallback. Kan de browser de foto niet laden, dan zie je deze kleur. Kies een kleur waarop je tekst goed te lezen is. |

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
    Kies een foto zonder veel details en maak je tekst wit. In blok 6 leer je hoe je een donkere laag over de foto legt. Daardoor is de tekst nog beter te lezen.

??? check "Check: background image"
    **1. Je wilt in `style.css` de foto `header.jpg` als achtergrond gebruiken. De foto staat in de map `images`. De map `images` staat in dezelfde map als `style.css`. Welke code is goed?**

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
        **1. B – `url("images/header.jpg")`.** Het path begint bij de map waarin `style.css` staat. Vanaf die map ga je naar de map `images`. Bij D staat `src`, maar dat gebruik je bij `<img>` en niet in je CSS.

        **2. A – `background-size: cover;`** Met `cover` maakt de browser de foto zo groot dat het hele vlak gevuld is. Met `repeat` herhaalt de browser de foto. C is fout, want `cover` is geen kleur. Met `width` verander je de breedte van het element en niet de grootte van de foto.

!!! opdracht "5. Zet een foto achter je header"
    Ongeveer 15 minuten · Je werkt in: `opdracht-5`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-4` naar `opdracht-5`.
    2. Zoek een brede foto, bijvoorbeeld op unsplash.com. Zet de foto in de map `images` en geef hem de naam `header.jpg`.
    3. Geef je `<header>` een `background-image` met het path naar die foto.
    4. Voeg `background-size: cover` en `background-position: center` toe.
    5. Geef je `<header>` een `padding` van `60px 20px`. De `<header>` wordt daardoor hoger en je ziet meer van de foto.
    6. Zie je geen foto? Open dan de Console in de DevTools. Staat daar een rode melding met 404, dan klopt het path niet.

    ??? hint "Codehint (niet het antwoord)"
        ```css
        .card {
          background-image: url("images/patroon.png");
          background-size: ...;
        }
        ```

    !!! klaar "Je bent klaar als:"
        Op alle drie je pagina's staat een foto achter je naam. De foto vult de hele `<header>`.

=== blok-6 | Gradient en shadow
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **gradient** | kleurverloop | Een vlak waarin de ene kleur geleidelijk overgaat in een andere kleur. |
    | **overlay** | laag eroverheen | Een doorzichtige laag over een foto. Door een donkere overlay is witte tekst op de foto beter te lezen. |
    | **shadow** | schaduw | Een schaduw achter een element of achter letters. |
    | **blur** | vervaging | Hoe onscherp de rand van een shadow is. |

## Een gradient

Met `linear-gradient` maak je een achtergrond waarin de ene kleur geleidelijk overgaat in een andere kleur.
{: .sub}

1. **Schrijf een gradient bij `background-image`.** Voor de browser is een gradient een image en geen kleur. Bij `background-color` werkt een gradient daarom niet.
2. **Schrijf eerst de richting en daarna de kleuren.** Met `to right` gaat de gradient van links naar rechts. Geef je geen richting op, dan gaat de gradient van boven naar beneden.

```css
nav {
  background-image: linear-gradient(to right, #2965F1, #1B1F3B);
}
```

```demo titel="`linear-gradient(to right, #2965F1, #1B1F3B)`"
<div style="height:50px;border-radius:8px;background-image:linear-gradient(to right,#2965F1,#1B1F3B)"></div>
```

## Een donkere overlay over je foto

Een overlay is een doorzichtige laag over je foto. Met een donkere overlay wordt de foto donkerder. Witte tekst op de foto is dan goed te lezen.
{: .sub}

1. **Een overlay maak je met een gradient.** Een `background-color` ligt altijd onder de foto. Een gradient kan wel boven op de foto liggen.
2. **Gebruik in de gradient twee keer dezelfde kleur.** De kleur is dan overal gelijk. Je ziet geen overgang, maar één donkere laag.
3. **Gebruik `rgba` om de laag doorzichtig te maken.** De kleur `rgba(0, 0, 0, 0.5)` is zwart en half doorzichtig. Je ziet de foto dus nog.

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

!!! let-op "Zet de overlay en de foto in één declaration"
    Schrijf na `background-image:` eerst de overlay, dan een komma en dan de `url()` van je foto. Wat je als eerste schrijft, ligt bovenop. Schrijf geen tweede `background-image` in dezelfde rule. De browser gebruikt dan alleen de laatste, en je ziet je foto of je overlay niet meer.

## Een shadow

Met `box-shadow` geef je een element een schaduw. Het lijkt dan alsof het element een beetje boven de pagina zweeft.
{: .sub}

```css
box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
```

De vier values hebben elk een eigen betekenis:

| Value | In het voorbeeld | Wat betekent het? |
|---|---|---|
| Eerste getal | `0` | Hoe ver de shadow naar rechts staat. |
| Tweede getal | `4px` | Hoe ver de shadow naar beneden staat. |
| Derde getal | `12px` | De blur: hoe onscherp de rand van de shadow is. |
| Kleur | `rgba(0, 0, 0, 0.15)` | De kleur van de shadow. Deze kleur is zwart en bijna helemaal doorzichtig. |

<div class="naast" markdown>

```demo titel="Zonder shadow"
<style>body{background:#E8EAF6}</style><div style="background:#fff;padding:16px;border-radius:8px">Deze card heeft geen shadow</div>
```

```demo titel="Met shadow"
<style>body{background:#E8EAF6}</style><div style="background:#fff;padding:16px;border-radius:8px;box-shadow:0 4px 12px rgba(0,0,0,.15)">Deze card heeft een shadow</div>
```

</div>

Kies een lichte shadow met een onscherpe rand. Een donkere shadow met een scherpe rand valt te veel op.

!!! tip "Een schaduw achter letters: `text-shadow`"
    Met `text-shadow` geef je de letters een schaduw in plaats van het hele element. Witte tekst op een foto is daardoor beter te lezen. De vier values betekenen hetzelfde als bij `box-shadow`. Een voorbeeld is `h1 { text-shadow: 1px 1px 3px black; }`.

??? check "Check: gradient en shadow"
    **1. Je wilt een gradient van twee kleuren als achtergrond maken met `linear-gradient`. Bij welke CSS-property schrijf je dat?**

    - A. `color`
    - B. `background-image`
    - C. `background-color`
    - D. `border`

    **2. Wat doet de `12px` in `box-shadow: 0 4px 12px gray;`?**

    - A. Die bepaalt hoe ver de shadow naar rechts staat.
    - B. Die bepaalt hoe ver de shadow naar beneden staat.
    - C. Die bepaalt hoe dik de `border` van het element is.
    - D. Die bepaalt hoe onscherp de rand van de shadow is.

    ??? antwoord "Bekijk de antwoorden"
        **1. B – `background-image`.** Voor de browser is een gradient een image. Daarom schrijf je een gradient bij `background-image`, net als een foto.

        **2. D – die bepaalt hoe onscherp de rand van de shadow is.** Dit heet de blur. Het eerste getal bepaalt hoe ver de shadow naar rechts staat. Het tweede getal bepaalt hoe ver de shadow naar beneden staat.

!!! opdracht "6. Gradient en shadow"
    Ongeveer 15 minuten · Je werkt in: `opdracht-6`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-5` naar `opdracht-6`.
    2. Geef je `<nav>` een gradient met twee kleuren uit je palette.
    3. Leg een donkere overlay over de foto in je `<header>`. Gebruik daarvoor de uitleg onder het kopje Een donkere overlay over je foto.
    4. Geef je `<h1>` witte tekst en een `text-shadow`.
    5. Geef `.card` een `box-shadow`.
    6. Probeer in de DevTools andere getallen voor je `box-shadow`. Typ de getallen die je het mooist vindt over in `style.css`.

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
        Je navbar heeft een gradient van twee kleuren. Je naam is goed te lezen op de foto. Je cards hebben een shadow.

=== blok-7 | Breedte en centreren
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **max-width** | maximale breedte | De grootste breedte die een element mag hebben. Het element mag wel smaller worden. |
    | **width** | breedte | De breedte van een element. |
    | **center** | midden | Een element of tekst in het midden zetten heet centreren. |

## Hoe breed is een element?

Elementen zoals `<div>` en `<main>` zijn standaard zo breed als de container waar ze in staan. Je `<main>` is daardoor zo breed als het scherm.
{: .sub}

1. **Met `width` geef je een element een vaste breedte.** Een voorbeeld is `width: 300px`. Op een smal scherm kan een element met een vaste breedte buiten het scherm vallen.
2. **Met `max-width` geef je de grootste breedte op.** Bij `max-width: 800px` wordt het element nooit breder dan 800 pixels. Op een smal scherm wordt het element vanzelf smaller. Daarom gebruik je in deze module `max-width` en niet `width`.
3. **Je kunt een breedte ook in procenten opgeven.** Bij `50%` is het element half zo breed als de container waar het in staat.

```demo titel="Het bovenste element heeft geen `max-width`. Het onderste element heeft wel een `max-width`."
<style>div{background:#E8EAF6;border-radius:6px;padding:8px;margin-bottom:8px;font-size:13px}</style>
<div>Zonder max-width: zo breed als het scherm</div>
<div style="max-width:60%">Met max-width: niet breder dan de maat die je opgeeft</div>
```

!!! tip "Waarom maak je tekst niet zo breed als het scherm?"
    Heel lange regels zijn moeilijk te lezen, omdat je het begin van de volgende regel lastig vindt. Veel websites maken hun tekst daarom niet breder dan ongeveer `800px`.

## Een element in het midden zetten

Met `margin: 0 auto` zet je een element in het midden van de pagina.
{: .sub}

1. **`margin: 0 auto` heeft twee values.** De `0` is de `margin` aan de boven- en onderkant. Met `auto` maakt de browser de `margin` links en rechts even groot. Daardoor staat het element in het midden.
2. **Het element heeft ook een `max-width` nodig.** Zonder `max-width` is het element zo breed als het scherm. Er is dan links en rechts geen lege ruimte om te verdelen.
3. **Geef images `max-width: 100%`.** Een image wordt dan nooit breder dan de container waar hij in staat. Op een smal scherm wordt de image kleiner.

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

!!! onthoud "Het verschil tussen `margin: 0 auto` en `text-align: center`"
    Met `margin: 0 auto` zet je een element in het midden van de pagina. Met `text-align: center` zet je de tekst in het midden van een element.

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
        **1. A – `margin: 0 auto;`** Met `auto` maakt de browser de `margin` links en rechts even groot. Met `text-align: center` zet je alleen de tekst in het midden, niet het element.

        **2. D – het element wordt smaller.** `max-width` is de grootste breedte die een element mag hebben. Is het scherm smaller dan `800px`, dan wordt het element ook smaller. Met `width: 800px` zou het element wel buiten het scherm vallen.

!!! opdracht "7. Zet je inhoud in het midden"
    Ongeveer 10 minuten · Je werkt in: `opdracht-7`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-6` naar `opdracht-7`.
    2. Geef `main` een `max-width` van `800px`.
    3. Zet `main` in het midden met `margin: 0 auto`.
    4. Geef `img` een `max-width` van `100%`.
    5. Maak je browservenster smaller. Je ziet dat `<main>` en je foto ook smaller worden.
    6. Open de DevTools en druk op Ctrl + Shift + M. Kies bovenin een telefoon. Je ziet nu hoe je site er op een telefoon uitziet.

    ??? hint "Codehint (niet het antwoord)"
        ```css
        footer p {
          max-width: 400px;
          margin: 0 auto;
        }
        ```

    !!! klaar "Je bent klaar als:"
        Op een breed scherm staan je cards in het midden van de pagina. Op een telefoon past je hele pagina op het scherm, ook je foto.

=== blok-8 | Hover en `transition`
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **transition** | overgang | Een verandering die geleidelijk gaat en niet in één keer. |
    | **transform** | vervormen | De property waarmee je een element verschuift, draait of groter maakt. |

## Een element verandert als je muis erop staat

In module 2 heb je `:hover` gebruikt voor de links in je menu. Je kunt `:hover` bij elk element gebruiken.
{: .sub}

1. **De rule `.card:hover` geldt alleen als je muis op de card staat.** Haal je je muis weg, dan ziet de card er weer normaal uit.
2. **Schrijf geen spatie voor de dubbele punt.** Goed is `.card:hover`. Fout is `.card :hover`, want een spatie betekent "binnen". Die rule geldt dan voor elementen in de card.
3. **Met `transform` verschuif je een element of maak je het groter.** Met `translateY(-4px)` schuift het element 4 pixels omhoog. Met `scale(1.05)` wordt het element 5% groter.

```css
.card:hover {
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.25);
  transform: translateY(-4px);
}
```

!!! tip "Je hover testen met de knop `:hov`"
    Kies in de DevTools een element. Klik bij Styles op de knop `:hov` en zet een vinkje bij `:hover`. Het element ziet er nu uit alsof je muis erop staat, ook als je je muis weghaalt. Zo kun je de CSS rustig bekijken.

## Een geleidelijke verandering met `transition`

Zonder `transition` verandert een element in één keer. Met `transition` gaat de verandering geleidelijk.
{: .sub}

1. **Zet `transition` in de rule zonder `:hover`.** Je zet `transition` dus bij `.card` en niet bij `.card:hover`. De verandering gaat dan geleidelijk als je muis op de card komt en ook als je muis weer weggaat.
2. **Schrijf eerst welke property verandert en daarna hoe lang dat duurt.** Een voorbeeld is `transition: background-color 0.3s;`. De letter `s` staat voor seconden. De verandering duurt dus 0,3 seconde.
3. **Gebruik `all` als er meerdere properties veranderen.** Bij `transition: all 0.3s;` veranderen alle properties geleidelijk.

```css
nav a {
  transition: background-color 0.3s;
}

.card {
  transition: all 0.3s;
}
```

<div class="naast" markdown>

```demo titel="Zonder `transition`. Ga met je muis op de card staan."
<style>body{background:#E8EAF6}.card{background:#fff;padding:16px;border-radius:8px;box-shadow:0 4px 12px rgba(0,0,0,.15);margin-top:6px}.card:hover{transform:translateY(-4px);box-shadow:0 8px 20px rgba(0,0,0,.25)}</style>
<div class="card">Deze card verandert in één keer</div>
```

```demo titel="Met `transition: all 0.3s`. Ga met je muis op de card staan."
<style>body{background:#E8EAF6}.card{background:#fff;padding:16px;border-radius:8px;box-shadow:0 4px 12px rgba(0,0,0,.15);margin-top:6px;transition:all .3s}.card:hover{transform:translateY(-4px);box-shadow:0 8px 20px rgba(0,0,0,.25)}</style>
<div class="card">Deze card verandert geleidelijk</div>
```

</div>

!!! tip "Hoe lang laat je een `transition` duren?"
    Kies een tijd tussen `0.2s` en `0.5s`. Duurt de verandering langer, dan lijkt je site traag.

??? check "Check: hover en `transition`"
    **1. Een element met de class `card` krijgt bij `.card:hover` een andere kleur. Je wilt dat de kleur geleidelijk verandert als je muis op het element komt en ook als je muis weggaat. Waar zet je `transition`?**

    - A. In de rule `.card:hover`
    - B. In je HTML, bij de class
    - C. In de rule `.card`
    - D. In de `<head>`

    **2. Een element met de class `card` moet veranderen als je muis erop staat. Welke selector is goed geschreven?**

    - A. `.card :hover`
    - B. `.card:hover`
    - C. `.card.hover`
    - D. `card:hover`

    ??? antwoord "Bekijk de antwoorden"
        **1. C – in de rule `.card`.** De `transition` werkt dan in beide richtingen. Staat `transition` alleen in de rule `.card:hover`, dan verandert de kleur in één keer terug als je muis weggaat.

        **2. B – `.card:hover`.** Tussen `.card` en `:hover` staat geen spatie. Bij A geldt de rule door de spatie voor elementen in de card. Bij C zoekt de browser naar een class met de naam `hover`. Bij D ontbreekt de punt, waardoor de browser naar een tag met de naam `card` zoekt.

!!! opdracht "8. Laat je cards en je menu veranderen bij hover"
    Ongeveer 15 minuten · Je werkt in: `opdracht-8`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-7` naar `opdracht-8`.
    2. Maak een rule `.card:hover` met een grotere shadow.
    3. Laat de card in dezelfde rule `4px` omhoog schuiven met `transform`.
    4. Zet in de rule `.card` de declaration `transition: all 0.3s`.
    5. Zet in de rule `nav a` een `transition` voor `background-color`.
    6. Test je hover met de knop `:hov` in de DevTools.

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
        Staat je muis op een card, dan schuift de card geleidelijk omhoog. De links in je menu veranderen geleidelijk van kleur.

=== eindopdracht | Eindopdracht
!!! opdracht eind "Maak de opmaak van je site af"
    Je werkt in je map `eindopdracht`. Kopieer eerst alle bestanden en mappen uit `opdracht-8` naar `eindopdracht`.
    {: .meta}

    **In je map `eindopdracht` staan:**

    - Je drie pagina's: `index.html`, `hobbys.html` en `contact.html`
    - `style.css`, met bovenaan je palette in een comment
    - De map `images` met je foto's
    {: .checklist}

    **Je site heeft:**

    - Alleen kleuren uit je palette
    - Een Google Font, gekoppeld in de `<head>` van elke pagina
    - Een `font-family` met een fallback en een `line-height` voor je tekst
    - Een foto achter je `<header>`, met `background-size: cover` en een donkere overlay
    - Een gradient op je `<nav>` of je `<footer>`
    - Cards met een shadow, die bij hover geleidelijk omhoog schuiven
    - Een `<main>` met een `max-width`, in het midden van de pagina
    {: .checklist}

    !!! klaar "Je bent klaar als:"
        Je hebt alles uit de twee lijsten hierboven gemaakt. Op alle drie je pagina's zie je je Google Font, de kleuren uit je palette en de foto achter je `<header>`. De tekst op die foto is goed te lezen. Staat je muis op een card, dan schuift de card geleidelijk omhoog.

    !!! tip "Bonus (niet verplicht)"
        Laat bij hover de links in je menu groter worden. Geef ze daarvoor `display: inline-block` en gebruik `transform: scale(1.1)`. Je kunt ook je foto bij hover ronde hoeken geven met `border-radius`.

Alle onderdelen van de eindopdracht heb je al geoefend in de mini-opdrachten. Je mag je eigen mini-opdrachten erbij houden.

## Inleveren

Maak een zip-bestand van de hele map `module3-jouwnaam`. In deze map staan de mappen `opdracht-1` tot en met `opdracht-8` en de map `eindopdracht`. Geef het zip-bestand de naam `module3-jouwnaam.zip`.

**Checklist: vink af voordat je inlevert**

- In de map `module3-jouwnaam` staan de mappen `opdracht-1` tot en met `opdracht-8`.
- In de map `eindopdracht` staan drie HTML-bestanden, `style.css` en de map `images` met je foto's.
- De link-tags van Google Fonts staan in de `<head>` van elke pagina.
- In de DevTools staan bij Styles geen gele driehoekjes bij jouw rules.
- Alle namen van mappen en bestanden zijn met kleine letters geschreven.
- Alle bestanden zijn opgeslagen met Ctrl + S.
- Elke pagina opent goed met Live Server.
{: .checklist}

!!! tip "Zo maak je een zip"
    Rechtsklik op de map `module3-jouwnaam` en kies **Comprimeren naar > ZIP-bestand**. Op oudere Windows: **Kopiëren naar > Gecomprimeerde map**.

!!! tip "Werk je thuis?"
    Je hebt VS Code, een browser (Chrome of Edge) en internet nodig. Zonder internet kan de browser je Google Font niet laden. Kom je er niet uit? Schrijf je vraag dan op en stel hem in de les.

Weet je niet zeker of een opdracht af is? Lees dan bij die opdracht de tekst onder **Je bent klaar als**.

=== werkt-het-niet | Debugging: werkt het niet?
Werkt je styling niet zoals je wilt? Controleer dan eerst deze zes punten. Voor de meeste punten gebruik je de DevTools.
{: .sub}

1. **Heb je alle bestanden opgeslagen?** Staat er in VS Code een witte stip op het tabblad van een bestand? Dan is dat bestand nog niet opgeslagen.
2. **Staat er in de DevTools een streep door je declaration?** Dan gaat een andere declaration voor. Dat heet een override. Zoek bij Styles de declaration voor dezelfde property zonder streep. Die gebruikt de browser.
3. **Staat er een geel driehoekje voor je declaration?** Dan staat er waarschijnlijk een typefout in de property of de value. Controleer de spelling.
4. **Zie je je Google Font niet?** Controleer of de link-tags van Google in de `<head>` van die pagina staan. Controleer ook of je de naam van het font goed hebt geschreven.
5. **Zie je je background image niet?** Open de Console. Staat daar een rode melding met 404, dan klopt het path niet. Het path begint bij de map waarin `style.css` staat.
6. **Staat je element niet in het midden met `margin: 0 auto`?** Controleer of het element ook een `max-width` heeft. Zonder `max-width` is er links en rechts geen lege ruimte.

!!! tip "Werkt het nog steeds niet?"
    Vraag eerst een klasgenoot om mee te kijken. Vraag daarna je docent om hulp. Laat de DevTools openstaan, zodat jullie samen naar de fout kunnen zoeken.

=== naslag | Naslag
## Letters, kleur en achtergrond

Hieronder staat de code van blok 2 tot en met 5 bij elkaar. Gebruik deze pagina om op te zoeken hoe je iets schrijft.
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

!!! tip "Zo koppel je een Google Font"
    Kies een font op fonts.google.com. Klik op Get font en daarna op Get embed code. Kopieer de link-tags en plak ze in de `<head>` van elke pagina, boven de koppeling naar `style.css`.

!!! onthoud "Een path in CSS"
    Een path in `url()` begint bij de map waarin `style.css` staat. Staat er in de Console een rode melding met 404? Dan klopt het path niet.

## Shadow, breedte en hover

Hieronder staan de code van blok 6 tot en met 8 en de sneltoetsen van de DevTools.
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

!!! tip "De DevTools"
    | Wat wil je doen of weten? | Zo werkt het |
    |---|---|
    | De DevTools openen | Druk op F12. |
    | Een element op je pagina kiezen | Druk op Ctrl + Shift + C en klik op het element. |
    | Je site bekijken als op een telefoon | Druk op Ctrl + Shift + M. |
    | Een streep door een declaration | Een andere declaration gaat voor (override). |
    | Een geel driehoekje | De browser begrijpt de declaration niet, meestal door een typefout. |

!!! onthoud "Wijzigingen in de DevTools worden niet opgeslagen"
    Typ een wijziging die je wilt bewaren over in `style.css` en sla het bestand op met Ctrl + S.

=== vaktermen | Vaktermen
Leer vooral de Engelse vakterm. De vertaling helpt je om de term te begrijpen, maar in je werk gebruik je de Engelse vakterm. De termen van module 1 en 2 staan op de pagina Vaktermen van die modules.
{: .sub}

!!! vakterm "De belangrijkste vaktermen van module 3"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **override** | overschrijven, voorgaan | Twee declarations geven hetzelfde element een andere value voor dezelfde property. De browser gebruikt er maar één. De andere declaration is dan overschreven. |
    | **Console** | berichtenvenster | Het tabblad in de DevTools waarop de browser meldingen en fouten laat zien. |
    | **fallback** | reserve | Wat de browser gebruikt als de eerste keuze er niet is, bijvoorbeeld een ander font. |
    | **color palette** | kleurenpalet | De vaste groep kleuren die je op je hele site gebruikt. |
    | **contrast** | verschil | Het verschil tussen de kleur van de tekst en de kleur van de achtergrond. Met veel contrast is tekst goed te lezen. |
    | **opacity** | dekking | Hoe doorzichtig een kleur is. Bij `0` is de kleur onzichtbaar. Bij `1` is de kleur helemaal niet doorzichtig. |
    | **comment** | opmerking | Tekst in je code die alleen voor mensen bedoeld is. De browser slaat een comment over. In CSS zet je een comment tussen `/*` en `*/`. |
    | **background image** | achtergrondafbeelding | Een foto achter de inhoud van een element. |
    | **gradient** | kleurverloop | Een vlak waarin de ene kleur geleidelijk overgaat in een andere kleur. |
    | **overlay** | laag eroverheen | Een doorzichtige laag over een foto. Door een donkere overlay is witte tekst op de foto beter te lezen. |
    | **shadow** | schaduw | Een schaduw achter een element of achter letters. |
    | **max-width** | maximale breedte | De grootste breedte die een element mag hebben. Het element mag wel smaller worden. |
    | **transition** | overgang | Een verandering die geleidelijk gaat en niet in één keer. |

## Andere vaktermen in deze module

Deze termen kom je in module 3 ook tegen. Je hoeft ze niet uit je hoofd te leren, maar je kunt ze hier opzoeken.
{: .sub}

| Vakterm | Vertaling | Uitleg |
|---|---|---|
| **404** (not found) | niet gevonden | De foutcode die je ziet als de browser een bestand niet kan vinden. |
| **inspect** | inspecteren, bekijken | Met de DevTools de HTML en de CSS van een element bekijken. |
| **sans-serif** | zonder schreef | Een font zonder schreven. Schreven zijn de kleine streepjes aan de uiteinden van letters. Een font met schreven heet serif. |
| **weight** | gewicht, dikte | De dikte van de letters. Die stel je in met `font-weight`. |
| **italic** | cursief, schuin | Schuine letters. Die maak je met `font-style: italic`. |
| **line-height** | regelhoogte | De hoogte van een regel tekst. Met een grotere `line-height` staan de regels verder uit elkaar. |
| **embed code** | insluitcode | Code die je van een andere website kopieert om iets van die website op je eigen site te gebruiken, zoals een Google Font. |
| **cover** | bedekken | Komt voor in `background-size: cover`: de foto vult het hele vlak. |
| **repeat** | herhalen | Dezelfde foto staat meerdere keren naast en onder elkaar, zoals tegels op een muur. |
| **blur** | vervaging | Hoe onscherp de rand van een shadow is. |
| **width** | breedte | De breedte van een element. |
| **center** | midden | Een element of tekst in het midden zetten heet centreren. |
| **transform** | vervormen | De property waarmee je een element verschuift, draait of groter maakt. |
| **styles** | stijlen | Het onderdeel van de DevTools waarin je de CSS-rules van een element ziet. |
| **computed** | berekend | Het tabblad in de DevTools met de values die de browser voor een element gebruikt. |
| **font-family** | lettertypefamilie | De property waarmee je een font kiest. |
| **contrast ratio** | contrastverhouding | Een getal voor het contrast tussen tekst en achtergrond. Hoe hoger het getal, hoe beter de tekst te lezen is. |
| **rgba** (red, green, blue, alpha) | rood, groen, blauw, dekking | Een manier om een kleur op te geven met hoeveelheden rood, groen en blauw en een opacity. |
| **url** (uniform resource locator) | webadres, path | Een adres. In CSS zet je in `url()` het path naar je foto. |
| **position** | positie, plek | Komt voor in `background-position`: welk deel van de foto zichtbaar blijft. |
| **linear** | in een rechte lijn | Komt voor in `linear-gradient`: een gradient in één richting. |
| **auto** | automatisch | De browser kiest de value zelf. Komt voor in `margin: 0 auto`. |
| **translate** | verplaatsen | Komt voor in `translateY(-4px)`: het element schuift omhoog. |
| **scale** | schalen | Een element groter of kleiner maken. |
