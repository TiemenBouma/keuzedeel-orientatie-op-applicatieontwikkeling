---
nr: 1
titel: HTML & CSS basis
kort: Je bouwt je eerste eigen webpagina: een profielpagina met HTML, opgemaakt met CSS.
tags: html <h1> | html <img> | html class="" | css padding:
---

=== start | Start
## Dit ga je maken

Aan het eind van deze module heb je je eigen profielpagina.

| Wat zie je? | Hoe doe je dat? |
|---|---|
| Een heading met je naam | HTML |
| Een lijst met je hobby's | HTML |
| Kleuren en een link die eruitziet als een knop | CSS |
| Tekst in het midden en ruimte om je knop | CSS |

```demo titel="Zo kan je profielpagina er aan het eind uitzien"
<style>body{background:#E8EAF6}.heading{background:#2965F1;color:#fff;text-align:center;padding:14px;border-radius:8px;margin:0 0 10px}.button{display:inline-block;background:#E44D26;color:#fff;text-decoration:none;padding:10px 22px;border-radius:8px;margin-top:6px}h2{font-size:17px;margin:12px 0 4px}</style>
<h1 class="heading">Sam Jansen</h1>
<p>Student ICT in Utrecht.</p>
<h2>Mijn hobby's</h2>
<ul><li>Gamen</li><li>Fietsen</li></ul>
<a class="button" href="#">Mail mij</a>
```

## Leer de Engelse vaktermen

In deze cursus gebruik je de Engelse vaktermen die webdevelopers in hun werk ook gebruiken.
{: .sub}

1. **Je ziet de vaktermen overal.** Ze staan in VS Code, in foutmeldingen, op websites met uitleg en in de DevTools. De DevTools zijn een onderdeel van je browser waarmee je een webpagina onderzoekt.
2. **Onthoud de Engelse term, niet alleen de vertaling.** Als je de vakterm kent, vind je sneller een oplossing op internet. Je begrijpt ook beter wat collega's op je stage of werk bedoelen.
3. **Elke nieuwe term wordt uitgelegd.** Komt er een nieuwe term, dan zie je bovenaan de pagina een paars kader. Daarin staan de vakterm, de Nederlandse vertaling en de uitleg.

Alle termen van een module staan bij elkaar op de pagina **Vaktermen**. Deze pagina vind je onderaan in het menu van elke module.

## Zo werk je

De blokken zijn op dezelfde manier opgebouwd. Je leest eerst de **uitleg**. Daarna beantwoord je de vragen bij de **check**. Zo weet je of je de uitleg begrijpt. Tot slot maak je een **mini-opdracht** in VS Code.

!!! tip "Neem de tijd"
    Je werkt meerdere lessen aan deze module. Begrijp je iets niet? Vraag dan uitleg aan je docent. Werk je zelfstandig? Dan vind je hulp op drie pagina's in het menu: **Naslag** (alle code van deze module), **Vaktermen** (alle termen met uitleg) en **Debugging** (veelgemaakte fouten en hoe je ze oplost).

| Blok | Onderwerp |
|---|---|
| 1 | Aan de slag: VS Code en Live Server installeren en je mappen maken |
| 2 | Tags: `<h1>`, `<h2>`, `<p>` |
| 3 | De boilerplate: `<head>` en `<body>` |
| 4 | Headings en lijsten |
| 5 | Links en images |
| 6 | CSS koppelen |
| 7 | Selectors: tagnaam en class |
| 8 | Kleur en tekst |
| 9 | Box model: `padding`, `border` en `margin` |

### Eén map per opdracht

Elke opdracht maak je in een eigen map. Daardoor kun je je eerdere opdrachten altijd terugkijken. Aan het eind van de module lever je alle mappen samen in.

```text
module1-jouwnaam/
   opdracht-1/
   opdracht-2/
   ...
   opdracht-9/
   eindopdracht/
```

In elke opdrachtmap staan je bestanden, bijvoorbeeld:

```text
opdracht-6/
   index.html
   style.css
   foto.jpg
```

!!! let-op "Regel voor alle namen van mappen en bestanden"
    Gebruik alleen kleine letters, cijfers en streepjes. Gebruik geen hoofdletters en geen spaties. Bestaat een naam uit twee woorden? Zet dan een streepje tussen de woorden: `mijn-foto.jpg`.

### Zo kopieer je je vorige opdracht

In opdracht 1 maak je de mappen voor alle opdrachten in één keer. Vanaf opdracht 5 begin je steeds met een kopie van je vorige opdracht. Die kopie maak je zo:

1. **Open de map van je vorige opdracht in de Verkenner.** De Verkenner is het programma van Windows waarin je je mappen en bestanden ziet. Je opent het met **Windows-toets + E**.
2. **Selecteer alle bestanden.** Druk op Ctrl + A.
3. **Kopieer de bestanden.** Druk op Ctrl + C.
4. **Open de map van je nieuwe opdracht en plak de bestanden.** Druk op Ctrl + V.

Laat de bestanden in de map van je vorige opdracht staan, want je levert alle mappen in.

=== blok-1 | Aan de slag
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **HTML** (HyperText Markup Language) | opmaaktaal voor webpagina's | De standaard opmaaktaal waarmee je de structuur en de inhoud van een webpagina beschrijft. |
    | **CSS** (Cascading Style Sheets) | opmaakbladen | De taal waarmee je bepaalt hoe een webpagina eruitziet, zoals de kleuren, het font en de ruimte. |
    | **styling** | opmaak, vormgeving | De vormgeving van je pagina, bijvoorbeeld de kleuren en de ruimte. De styling maak je met CSS. |
    | **browser** | webbrowser | Het programma waarmee je websites bekijkt, zoals Chrome of Edge. De browser leest je code en laat de pagina zien. |
    | **extension** | uitbreiding | Een extra onderdeel dat je aan een programma toevoegt. Live Server is een extension voor VS Code. |
    | **file** | bestand | Een document, foto of ander bestand op je computer, bijvoorbeeld `index.html`. In VS Code maak je een bestand met New File. |
    | **folder** | map | Een plek op je computer waarin je bestanden bewaart. In VS Code maak je een map met New Folder. |

## Hoe werkt een webpagina?

Een webpagina maak je met HTML en CSS. De browser laat de pagina op je scherm zien.
{: .sub}

| Onderdeel | Wat doet het? | Voorbeeld |
|---|---|---|
| **HTML** | HTML bepaalt de structuur en de inhoud: wat staat er op de pagina? | Headings, tekst, images |
| **CSS** | CSS bepaalt de styling: hoe ziet de pagina eruit? | Kleuren, ruimte, fonts |
| **Browser** | De browser leest je code en laat de webpagina op je scherm zien. | Chrome, Edge of Firefox |

!!! onthoud "Vergelijk het met een huis"
    HTML is het huis zelf: de muren, de deuren en het dak. CSS is de verf en de inrichting. Zonder CSS staat het huis er wel, maar ziet het er kaal uit.

??? info "Welke browser gebruik je?"
    Een browser is het programma waarmee je websites bekijkt. Deze vier browsers worden veel gebruikt:

    - **Microsoft Edge.** Deze browser staat al op elke Windows-laptop.
    - **Google Chrome.** Dit is de meest gebruikte browser ter wereld.
    - **Mozilla Firefox.** Dit is een gratis browser van een organisatie zonder winstdoel.
    - **Safari.** Dit is de browser op een iPhone, iPad en Mac.

    In deze cursus gebruik je **Chrome of Edge**. Deze twee browsers zijn met dezelfde techniek gemaakt. Alles wat je in de lessen leert, werkt in beide browsers bijna hetzelfde. Je kunt ook Firefox gebruiken, maar daar hebben sommige knoppen een andere naam of een andere plek dan in de uitleg.

    **Waarom moet je als webdeveloper meerdere browsers kennen?** Niet al je bezoekers gebruiken dezelfde browser. Een pagina kan er in de ene browser iets anders uitzien dan in de andere. Daarom test een webdeveloper een site altijd in meer dan één browser. Bekijk je eigen pagina dus af en toe ook in een andere browser.

    **Live Server en je browser.** Live Server opent je pagina in je standaardbrowser. Dat is de browser die Windows gebruikt als je een link opent. Wil je je pagina in een andere browser bekijken? Kopieer dan het adres uit de adresbalk, bijvoorbeeld `http://127.0.0.1:5500/opdracht-1/index.html`. Plak dat adres in de adresbalk van de andere browser.

## Stap 1: VS Code installeren

VS Code is het programma waarin je je code typt.
{: .sub}

1. **Ga naar code.visualstudio.com.** Typ dit adres in de adresbalk van je browser. Je hoeft er geen `www` voor te zetten.
2. **Klik op de grote blauwe knop.** De website kiest zelf de versie voor Windows.
3. **Open het gedownloade bestand.** Klik in je browser op het bestand dat je net hebt gedownload. Je vindt het rechtsboven of onderin het venster van je browser.
4. **Doorloop de installatie.** Accepteer de voorwaarden en klik daarna steeds op Volgende. Je hoeft geen instellingen te veranderen. Klik aan het eind op Installeren.
5. **Start VS Code.** Je ziet een welkomstscherm. Dat scherm mag je sluiten.

!!! tip "Gratis en veilig"
    VS Code is gratis en wordt gemaakt door Microsoft. Je hoeft geen account aan te maken.

## Stap 2: Live Server installeren

Live Server is een extension voor VS Code. Live Server opent je pagina in de browser en ververst de pagina elke keer dat je je bestand opslaat.
{: .sub}

1. **Open VS Code.** Helemaal links in het venster staat een smalle balk met icoontjes.
2. **Klik in die balk op het icoon met de blokjes.** Dit onderdeel heet Extensions. De sneltoets is Ctrl + Shift + X.
3. **Zoek op Live Server.** Typ deze naam in het zoekvak bovenaan.
4. **Kies de extension van Ritwick Dey.** Er zijn meer extensions met de naam Live Server. Kies de extension waar Ritwick Dey onder staat.
5. **Klik op Install.** Live Server is nu klaar voor gebruik. Je hoeft niets in te stellen.

!!! onthoud "Zo start je Live Server"
    Rechtsklik op je bestand `index.html` en kies **Open with Live Server**. Je pagina opent in je standaardbrowser. Sla je je bestand op met Ctrl + S, dan ververst Live Server de pagina in de browser.

## Stap 3: Een vaste plek voor je werk

Bewaar al je werk op één vaste plek op je laptop. Dan vind je het altijd terug.
{: .sub}

1. **Bewaar alles in Documenten.** Open de Verkenner met **Windows-toets + E**. Links in het venster staat **Documenten**.
2. **Maak voor elke module een eigen map.** De map voor deze module heet `module1-jouwnaam`. Vervang `jouwnaam` door je eigen naam, bijvoorbeeld `module1-sam`.
3. **Maak in die map een aparte map voor elke opdracht.** Dat doe je in opdracht 1 voor alle opdrachten tegelijk.

```text
Documenten/
   module1-jouwnaam/
      eindopdracht/
      opdracht-1/
      opdracht-2/
      ...
      opdracht-9/
```

| Plek | Geschikt? | Waarom? |
|---|---|---|
| **Documenten** | Ja | Je vindt deze map snel terug, in de Verkenner en in VS Code. |
| Downloads | Nee | In deze map komen alle bestanden die je downloadt. Daardoor gooi je je werk makkelijk per ongeluk weg. |
| Bureaublad | Liever niet | Met veel bestanden op het bureaublad raak je snel het overzicht kwijt. |
| USB-stick | Nee | Als je de USB-stick vergeet of verliest, kun je niet verder werken. |

!!! tip "Waarom staat eindopdracht bovenaan?"
    VS Code zet mappen op alfabetische volgorde. De e van eindopdracht komt in het alfabet eerder dan de o van opdracht.

## Stap 4: Mappen en bestanden maken in VS Code

Je maakt je mappen en bestanden in VS Code. Daar zie je direct of alles op de goede plek staat.
{: .sub}

![Schermafbeelding van VS Code. 1 is het Explorer-icoon. Naast de mapnaam module1-jouwnaam staan 2 New File en 3 New Folder.](../assets/img/vscode-nieuw-bestand-map.png){: .scherm}

1. **Klik links op het icoon met de twee blaadjes.** Dit onderdeel heet Explorer. Hierin zie je je mappen en bestanden. De sneltoets is Ctrl + Shift + E. Explorer is een onderdeel van VS Code. De Verkenner is een programma van Windows.
2. **Ga met je muis over de naam van je map.** Er verschijnen vier icoontjes. Het eerste is **New File** (nieuw bestand), het tweede is **New Folder** (nieuwe map).
3. **Typ de naam en druk op Enter.** Gebruik kleine letters en geen spaties.

!!! let-op "Let op waar je nieuwe map komt"
    Een nieuwe map komt **in** de map die je net hebt aangeklikt. Klik je eerst op `opdracht-1`, dan komt de nieuwe map in `opdracht-1`. Moet de nieuwe map direct in `module1-jouwnaam` komen? Klik dan eerst op de lege plek onder je mappen. Staat een map toch op de verkeerde plek? Sleep de map dan naar de lege plek onder je mappen.

!!! tip "Heb je een verkeerde naam getypt?"
    Klik op de map of het bestand en druk op **F2**. Daarna kun je de naam veranderen.

!!! opdracht "1. Maak je mappen voor module 1"
    Ongeveer 15 minuten · Je werkt in: `module1-jouwnaam`
    {: .meta}

    1. Open VS Code en kies File > Open Folder. Klik links in het venster op **Documenten**.
    2. Klik bovenin op **Nieuwe map**. Geef de map de naam `module1-jouwnaam`, met je eigen naam in plaats van `jouwnaam`. Druk op Enter.
    3. Klik één keer op je nieuwe map en daarna op **Map selecteren**. Vraagt VS Code of je de makers van de bestanden in deze map vertrouwt? Klik dan op **Yes, I trust the authors**.
    4. Maak met New Folder de mappen `opdracht-1` tot en met `opdracht-9` en de map `eindopdracht`.
    5. Klik op `opdracht-1` en maak met New File het bestand `index.html`. Typ de regel uit de codehint met je eigen naam erin. Sla het bestand op met Ctrl + S.
    6. Rechtsklik op `index.html` en kies **Open with Live Server**.

    ??? hint "Codehint"
        ```html
        <h1>Hallo, ik ben ...</h1>
        ```

    !!! klaar "Je bent klaar als:"
        Links in VS Code zie je `module1-jouwnaam` met 10 mappen erin. In de map `opdracht-1` staat `index.html`. In je browser zie je de tekst 'Hallo, ik ben ...' met je eigen naam. Verander daarna de tekst, sla het bestand op en controleer of de pagina in je browser ook verandert.

=== blok-2 | Tags
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **tag** | label | Een code in HTML die tussen `<` en `>` staat, zoals `<h1>`. Met tags bouw je je pagina op. |
    | **opening tag** | openingslabel, begin | De tag waarmee een element begint, zoals `<h1>`. |
    | **closing tag** | sluitlabel, einde | De tag waarmee een element eindigt. In deze tag staat een `/`, zoals in `</h1>`. |
    | **element** | onderdeel | Een opening tag, de inhoud en een closing tag samen. |
    | **heading** (&lt;h1&gt; tot en met &lt;h6&gt;) | kop, titel | Een titel boven je pagina of boven een deel van je tekst. |
    | **paragraph** (&lt;p&gt;) | alinea | Een stuk gewone tekst van een of meer zinnen. |

## HTML werkt met tags

Met een tag geef je aan wat een stuk tekst is, bijvoorbeeld een heading, een alinea of een lijst.
{: .sub}

```html
<h1>Sam Jansen</h1>
```

1. **Elke tag staat tussen punthaken.** Het teken `<` typ je met Shift + komma. Het teken `>` typ je met Shift + punt.
2. **Bij een opening tag hoort een closing tag.** De closing tag is gelijk aan de opening tag, maar heeft een `/` direct na de `<`. Bij `<h1>` hoort dus `</h1>`.
3. **De tekst tussen de tags zie je op de pagina.** De tags zelf zie je niet in de browser.

## Drie tags om mee te beginnen

| Tag | Wat is het? | Voorbeeld |
|---|---|---|
| `<h1>` | De belangrijkste heading van de pagina. Je gebruikt `<h1>` één keer per pagina. Op jouw pagina is dat je naam. | `<h1>Sam Jansen</h1>` |
| `<p>` | Een alinea: een stuk gewone tekst. De letter `p` staat voor paragraph. | `<p>Ik woon in Utrecht.</p>` |
| `<h2>` | Een kleinere heading. Je zet een `<h2>` boven een deel van je tekst. | `<h2>Mijn hobby's</h2>` |

```html
<h1>Sam Jansen</h1>
<p>Ik woon in Utrecht.</p>
<h2>Mijn hobby's</h2>
```

```demo titel="Zo ziet de code hierboven eruit in je browser"
<h1>Sam Jansen</h1>
<p>Ik woon in Utrecht.</p>
<h2>Mijn hobby's</h2>
```

HTML heeft ruim honderd verschillende tags. Voor je eerste pagina heb je alleen deze drie tags en de tags uit de volgende blokken nodig.

??? check "Check: tags"
    **1. Hoe sluit je `<h1>` af?**

    - A. `</h1>`
    - B. `<h1/>`
    - C. `/h1`
    - D. `<stop>`

    **2. De titel bovenaan je pagina staat in een `<h1>`. Welke tag gebruik je voor een heading daaronder?**

    - A. `<p>`
    - B. `<h2>`
    - C. `<h6>`
    - D. `<kop>`

    ??? antwoord "Bekijk de antwoorden"
        **1. A – `</h1>`.** De closing tag is gelijk aan de opening tag, maar heeft een schuine streep direct na de `<`.

        **2. B – `<h2>`.** `<h1>` is de grootste heading. Die gebruik je één keer, bovenaan de pagina. Voor de headings daaronder gebruik je `<h2>`. `<h6>` bestaat ook, maar dat is de kleinste heading. `<kop>` bestaat niet.

!!! opdracht "2. Je eerste tekst op de pagina"
    Ongeveer 5 minuten · Je werkt in: `opdracht-2`
    {: .meta}

    1. Maak in je map `opdracht-2` een nieuw bestand `index.html`.
    2. Maak een `<h1>` met je eigen naam erin.
    3. Zet daaronder een `<p>` met een zin over jezelf.
    4. Maak nog een `<p>`. Schrijf daarin wat je favoriete game of sport is.
    5. Sla je bestand op met Ctrl + S en bekijk je pagina met Live Server.

    ??? hint "Codehint (niet het antwoord)"
        <div class="naast omgekeerd" markdown>

        ```html
        <h1>Jouw naam</h1>
        ```

        ```html
        <p>Ik ben 17 jaar.</p>
        ```

        </div>

    !!! klaar "Je bent klaar als:"
        Je naam staat in grote, dikke letters op de pagina. Daaronder staan twee alinea's in gewone letters.

=== blok-3 | De boilerplate
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **boilerplate** | vaste basiscode | De standaardcode waarmee elke HTML-pagina begint. |
    | **head** | hoofd | Het deel van je HTML met informatie over de pagina, zoals de titel. De bezoeker ziet dit deel niet op de pagina. |
    | **body** | lichaam | Het deel van je HTML met alles wat de bezoeker op de pagina ziet. |
    | **title** | titel | De tekst die in het tabblad van je browser staat. |

## Elke pagina heeft dezelfde boilerplate

Elke HTML-pagina is opgebouwd uit dezelfde vaste onderdelen.
{: .sub}

```html
<!DOCTYPE html>
<html lang="nl">
  <head>
    <meta charset="UTF-8">
    <title>Mijn pagina</title>
  </head>
  <body>
    <h1>Sam Jansen</h1>
  </body>
</html>
```

| Onderdeel | Wat doet het? |
|---|---|
| `<!DOCTYPE html>` | Vertelt de browser dat dit bestand een moderne HTML-pagina is. |
| `<html lang="nl">` | Het element om je hele pagina heen. De `<head>` en de `<body>` staan erin. Met `lang="nl"` geef je aan dat de tekst op je pagina Nederlands is. |
| `<head>` | Bevat informatie over de pagina. De bezoeker ziet dit deel **niet** op de pagina. |
| `<meta charset="UTF-8">` | Zorgt ervoor dat alle tekens goed op het scherm komen, ook letters met een accent, zoals é. |
| `<title>` | Bevat de tekst die in het tabblad van je browser staat. |
| `<body>` | Bevat alles wat de bezoeker **wel** op de pagina ziet. |

!!! onthoud "VS Code typt de boilerplate voor je"
    Typ in een leeg `.html`-bestand een uitroepteken (`!`) en druk op Tab. VS Code zet dan de hele boilerplate in je bestand.

### Pas de boilerplate van VS Code aan

De boilerplate die VS Code maakt, is iets anders dan het voorbeeld hierboven. Let op deze drie regels:

| Regel van VS Code | Wat doe je ermee? |
|---|---|
| `<html lang="en">` | Verander `en` in `nl`. De code `en` betekent dat de tekst Engels is, maar jouw tekst is Nederlands. |
| `<meta name="viewport" ...>` | Laat deze regel staan. Deze regel zorgt ervoor dat je pagina ook op een telefoon goed te lezen is. In module 4 leer je hier meer over. |
| `<title>Document</title>` | Vervang `Document` door de titel van je eigen pagina. |

## `<head>` of `<body>`: waar hoort het?

De tekst uit de `<title>` zie je in het tabblad van je browser. De inhoud van de `<body>` zie je op de pagina zelf.
{: .sub}

| In de `<head>` | In de `<body>` |
|---|---|
| De titel van het tabblad. In blok 6 zet je hier ook de koppeling naar je CSS-bestand. | Al je tekst, headings, lijsten, links en images. |
| `<title>Sam Jansen</title>` | `<h1>Sam Jansen</h1>` |

```demo titel="De `<title>` zie je in het tabblad, de `<h1>` op de pagina zelf"
<style>.tab{display:inline-block;background:#E8EAF6;border-radius:8px 8px 0 0;padding:6px 14px;font-size:13px}.pagina{border:1px solid #b8bddc;padding:10px 14px}small{color:#E44D26;font-size:12px}</style>
<div class="tab">Sam Jansen</div> <small>← dit is de &lt;title&gt; uit de head</small>
<div class="pagina"><h1 style="margin:0">Sam Jansen</h1><small>↑ dit is de &lt;h1&gt; uit de body</small></div>
```

??? check "Check: de boilerplate"
    **1. Waar zet je de tekst die de bezoeker moet zien?**

    - A. In de `<head>`
    - B. In de `<body>`
    - C. In de `<title>`
    - D. In de `<meta>`

    **2. Je hebt in VS Code een leeg bestand `index.html`. Wat typ je om in één keer de HTML-boilerplate (de basiscode van een pagina) te krijgen?**

    - A. `?` en Tab
    - B. `!` en Tab
    - C. `#` en Tab
    - D. `*` en Tab

    ??? antwoord "Bekijk de antwoorden"
        **1. B – in de `<body>`.** In de `<head>` staat alleen informatie over de pagina, zoals de titel van het tabblad.

        **2. B – `!` en dan Tab.** Dit werkt alleen in een leeg bestand dat op `.html` eindigt.

!!! opdracht "3. Zet je tekst in de boilerplate"
    Ongeveer 5 minuten · Je werkt in: `opdracht-3`
    {: .meta}

    1. Maak in je map `opdracht-3` een leeg bestand `index.html`.
    2. Typ een uitroepteken en druk op Tab.
    3. Verander `lang="en"` in `lang="nl"`. Zet daarna je eigen naam tussen `<title>` en `</title>`.
    4. Open `index.html` uit `opdracht-2`. Kopieer de `<h1>` en de twee `<p>`'s die je daar hebt gemaakt.
    5. Plak deze regels in je nieuwe bestand tussen `<body>` en `</body>`. Sla het bestand op met Ctrl + S.
    6. Open je pagina met Live Server en kijk naar het tabblad bovenin je browser.

    ??? hint "Codehint (niet het antwoord)"
        <div class="naast" markdown>

        ```html
        <head>
          <title>Sam Jansen</title>
        </head>
        ```

        ```html
        <body>
          <h1>Sam Jansen</h1>
          <p>...</p>
          <p>...</p>
        </body>
        ```

        </div>

    !!! klaar "Je bent klaar als:"
        In het tabblad van je browser staat je naam. Op de pagina zelf staan je heading en je twee alinea's.

=== blok-4 | Headings en lijsten
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **unordered list** (&lt;ul&gt;) | lijst zonder volgorde | Een lijst met bolletjes. |
    | **ordered list** (&lt;ol&gt;) | lijst met volgorde | Een lijst met nummers. |
    | **list item** (&lt;li&gt;) | onderdeel van de lijst | Eén onderdeel van een lijst, met een bolletje of een nummer ervoor. |

## Headings en lijsten

Met headings en lijsten verdeel je je tekst in duidelijke delen. Daardoor is je pagina makkelijker te lezen.
{: .sub}

1. **Headings: `<h1>` tot en met `<h6>`.** `<h1>` is de grootste heading en `<h6>` is de kleinste. Gebruik `<h1>` voor de titel van je pagina en `<h2>` voor de headings daaronder.
2. **Lijst met bolletjes: `<ul>` met `<li>`'s erin.** De `<ul>` is de lijst zelf. Elke `<li>` is één onderdeel van de lijst. De browser zet voor elke `<li>` een bolletje.
3. **Lijst met nummers: `<ol>` met `<li>`'s erin.** Gebruik `<ol>` in plaats van `<ul>`. De browser zet dan nummers voor de `<li>`'s. De `<li>`'s zelf schrijf je op dezelfde manier.

```html
<h2>Mijn hobby's</h2>
<ul>
  <li>Gamen</li>
  <li>Fietsen</li>
  <li>Tekenen</li>
</ul>

<ol>
  <li>Eerst dit</li>
  <li>Daarna dit</li>
</ol>
```

```demo titel="`<ul>` geeft bolletjes, `<ol>` geeft nummers"
<h2 style="margin:0 0 4px">Mijn hobby's</h2>
<ul style="margin-top:0"><li>Gamen</li><li>Fietsen</li><li>Tekenen</li></ul>
<ol><li>Eerst dit</li><li>Daarna dit</li></ol>
```

??? check "Check: headings en lijsten"
    **1. Welke tag maakt een lijst met bolletjes?**

    - A. `<ol>`
    - B. `<li>`
    - C. `<ul>`
    - D. `<list>`

    **2. Onder je `<h1>` wil je een heading zetten. Welke tag gebruik je?**

    - A. `<h0>`
    - B. `<h2>`
    - C. `<head>`
    - D. `<li>`

    ??? antwoord "Bekijk de antwoorden"
        **1. C – `<ul>`.** `<ul>` is de lijst met bolletjes. `<ol>` geeft nummers. `<li>` is één onderdeel van de lijst, niet de lijst zelf. `<list>` bestaat niet.

        **2. B – `<h2>`.** Onder de `<h1>` komen de `<h2>`'s. `<h0>` bestaat niet: de headings gaan van `<h1>` tot en met `<h6>`. `<head>` is het deel met informatie over de pagina. `<li>` is een onderdeel van een lijst.

!!! opdracht "4. Headings en lijsten"
    Ongeveer 5 minuten · Je werkt in: `opdracht-4`
    {: .meta}

    1. Maak in je map `opdracht-4` een nieuw bestand `index.html`. Typ `!` en druk op Tab. Pas `lang` en `<title>` aan, net als in opdracht 3.
    2. Open `index.html` uit `opdracht-3` en kopieer alles wat tussen `<body>` en `</body>` staat. Plak dit in je nieuwe bestand tussen `<body>` en `</body>`.
    3. Zet onder je alinea's een `<h2>` met de tekst Mijn hobby's.
    4. Maak daaronder een lijst met bolletjes. Zet drie hobby's in de lijst.
    5. Zet onder de lijst nog een `<h2>` met een eigen tekst, bijvoorbeeld Dit wil ik leren.
    6. Maak daaronder een lijst met nummers. Zet drie dingen in de lijst die je wilt leren.

    ??? hint "Codehint (niet het antwoord)"
        ```html
        <h2>Mijn favoriete eten</h2>
        <ul>
          <li>...</li>
        </ul>
        ```

    !!! klaar "Je bent klaar als:"
        Op je pagina staan je naam en je twee alinea's. Daaronder staat een heading met een lijst met bolletjes. Daar weer onder staat een heading met een lijst met nummers.

=== blok-5 | Links en images
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **attribute** | kenmerk, extra informatie | Extra informatie die je in een opening tag zet, zoals `href` of `src`. |
    | **link** (&lt;a&gt;) | koppeling | Een tekst, knop of image waarop je klikt om naar een andere pagina te gaan. |
    | **href** (hypertext reference) | adres van de link | Het attribute met het adres waar een link naartoe gaat. |
    | **image** (&lt;img&gt;) | afbeelding, plaatje | Een foto of tekening op je pagina. |
    | **src** (source) | bron | Het attribute met de naam en de plek van je image. |
    | **alt** (alternative text) | vervangende tekst | Het attribute met een beschrijving van je image. Je ziet deze tekst als de browser de image niet kan laden. |

## Links en images

Een link en een image hebben extra informatie nodig, bijvoorbeeld het adres van de link. Die extra informatie heet een **attribute**. Een attribute zet je in de opening tag.
{: .sub}

1. **Een link maak je met `<a>`.** In `href` zet je het adres waar de link naartoe gaat. Tussen `<a>` en `</a>` zet je de tekst waarop de bezoeker klikt.
2. **Een image maak je met `<img>`.** In `src` zet je de bestandsnaam van je foto. In `alt` beschrijf je wat er op de foto staat. Een `<img>` heeft geen closing tag: `</img>` bestaat niet.

```html
<a href="https://nu.nl">Naar het nieuws</a>

<img src="foto.jpg" alt="Foto van Sam">
```

```demo titel="Een link en een foto die de browser niet kan vinden. In plaats van de foto zie je de `alt`-tekst."
<a href="#">Naar het nieuws</a><br><br>
<img src="bestaat-niet.jpg" alt="Foto van Sam" style="border:1px dashed #b8bddc;padding:20px">
```

!!! let-op "Zet je foto in dezelfde map als je `index.html`"
    Staat de foto in een andere map, dan kan de browser hem niet vinden. Je ziet dan alleen de alt-tekst.

!!! tip "Waarom schrijf je een `alt`-tekst?"
    Blinde bezoekers kunnen de foto niet zien. Hun computer leest de alt-tekst aan hen voor. Ook als de browser de foto niet kan laden, toont hij de alt-tekst.

??? check "Check: links en images"
    **1. Welk attribute geef je een `<img>` mee, zodat de browser weet waar de image staat?**

    - A. `href`
    - B. `src`
    - C. `link`
    - D. `file`

    **2. Welke regel maakt een link die werkt?**

    - A. `<a src="https://nu.nl">Nieuws</a>`
    - B. `<a href="https://nu.nl">Nieuws</a>`
    - C. `<a>https://nu.nl</a>`
    - D. `<link href="https://nu.nl">Nieuws</link>`

    ??? antwoord "Bekijk de antwoorden"
        **1. B – `src`.** `src` betekent source, oftewel bron. `href` gebruik je bij een link, niet bij een image. `link` en `file` bestaan niet als attribute van `<img>`.

        **2. B.** Een link is een `<a>` met het adres in `href`. Bij A staat `src`, maar dat attribute is voor images. Bij C ontbreekt `href`, dus de browser weet niet naar welk adres de link gaat. Bij D staat `<link>`. Dat is een andere tag, waarmee je in blok 6 je CSS koppelt.

!!! opdracht "5. Een link en een foto"
    Ongeveer 10 minuten · Je werkt in: `opdracht-5`
    {: .meta}

    1. Kopieer alle bestanden uit `opdracht-4` naar `opdracht-5`.
    2. Zet onder je lijsten een link naar een website die je vaak gebruikt.
    3. Zoek een foto van jezelf of van een hobby. Zet de foto in de map `opdracht-5`.
    4. Zet de foto met `<img>` op je pagina.
    5. Geef de foto een alt-tekst die beschrijft wat er op de foto staat.
    6. Klik in je browser op je link en controleer of de goede website opent.

    ??? hint "Codehint (niet het antwoord)"
        ```html
        <a href="https://...">Tekst om op te klikken</a>

        <img src="logo.png" alt="...">
        ```

    !!! klaar "Je bent klaar als:"
        Je link opent de goede website en je foto staat op je pagina. Controleer ook je alt-tekst: typ de bestandsnaam in `src` met opzet verkeerd en sla op. Je ziet dan de alt-tekst in plaats van de foto. Verbeter daarna de bestandsnaam.

=== blok-6 | CSS koppelen
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **style sheet** | opmaakblad | Een bestand met CSS, bijvoorbeeld `style.css`. |
    | **rule** | regel met opmaak | Een selector met de declarations die erbij horen. De declarations staan tussen `{` en `}`. |
    | **selector** | aanwijzer | Geeft aan welke elementen de styling krijgen, zoals `h1`. |
    | **property** | eigenschap | De eigenschap die je verandert, zoals de tekstkleur (`color`). |
    | **value** | waarde | De waarde die je aan de property geeft, zoals `blue`. |
    | **declaration** | opdracht in CSS | Een property met een value, zoals `color: blue;`. |

## Wat is CSS?

Met HTML bepaal je **wat** er op je pagina staat. Met CSS bepaal je **hoe** je pagina eruitziet.
{: .sub}

<div class="naast" markdown>

```demo titel="Zonder CSS"
<h1>Sam Jansen</h1><p>Student ICT in Utrecht.</p><a href="#">Contact</a>
```

```demo titel="Met CSS (dezelfde HTML)"
<style>body{background:#E8EAF6;font-family:Arial}h1{background:#2965F1;color:#fff;text-align:center;padding:10px;border-radius:8px}a{background:#E44D26;color:#fff;padding:6px 16px;border-radius:8px;text-decoration:none}</style>
<h1>Sam Jansen</h1><p>Student ICT in Utrecht.</p><a href="#">Contact</a>
```

</div>

1. **De HTML is in beide voorbeelden hetzelfde.** Bij het tweede voorbeeld is alleen CSS toegevoegd.
2. **CSS is de afkorting van Cascading Style Sheets.** Een style sheet is een bestand waarin de opmaak van je pagina staat.
3. **Zonder CSS gebruikt de browser zijn standaardopmaak.** Je ziet dan zwarte tekst op een witte achtergrond, in een standaard font.

## Zo maak en koppel je je CSS

Je schrijft je CSS in een apart bestand. Dat bestand koppel je daarna aan je HTML.
{: .sub}

1. **Maak het bestand `style.css`.** Zet het in dezelfde opdrachtmap als je `index.html`.
2. **Koppel `style.css` aan je HTML.** Dat doe je met een link-tag in de `<head>` van `index.html`.
3. **Schrijf je rules in `style.css`.** De rule in het voorbeeld hieronder geeft de hele pagina een lichtblauwe achtergrond.

style.css
{: .bestandsnaam}

```css
body {
  background-color: lightblue;
}
```

index.html, in de head
{: .bestandsnaam}

```html
<link rel="stylesheet" href="style.css">
```

| Onderdeel | In het voorbeeld | Betekenis |
|---|---|---|
| selector | `body` | Welk element krijgt de styling? |
| property | `background-color` | Welke eigenschap van dat element verander je? |
| value | `lightblue` | Welke waarde krijgt die eigenschap? |
| declaration | `background-color: lightblue;` | De property en de value samen. |

!!! onthoud "Zo schrijf je een rule"
    Tussen de property en de value staat een dubbele punt. Achter elke declaration staat een puntkomma. Alle declarations van een rule staan samen tussen `{` en `}`.

??? check "Check: CSS koppelen"
    **1. Je koppelt je CSS-bestand aan je HTML met `<link rel="stylesheet" href="style.css">`. In welk deel van je HTML zet je die regel?**

    - A. In de `<body>`
    - B. In de `<head>`
    - C. Helemaal onderaan, onder `</html>`
    - D. In `style.css`

    **2. Welke declaration (een property met een value) is goed geschreven?**

    - A. `color = blue;`
    - B. `color: blue;`
    - C. `color blue`
    - D. `{color blue}`

    ??? antwoord "Bekijk de antwoorden"
        **1. B – in de `<head>`.** De browser leest eerst de `<head>` en daarna de `<body>`. Daardoor kent de browser je styling al voordat hij de inhoud van de pagina laat zien.

        **2. B – `color: blue;`** Tussen de property en de value staat een dubbele punt. Achter de value staat een puntkomma.

!!! opdracht "6. Je eerste kleur op de pagina"
    Ongeveer 5 minuten · Je werkt in: `opdracht-6`
    {: .meta}

    1. Kopieer alle bestanden uit `opdracht-5` naar `opdracht-6`: je `index.html` en je foto.
    2. Maak in `opdracht-6` een tweede bestand: `style.css`.
    3. Koppel `style.css` met een link-tag in de `<head>` van `index.html`.
    4. Geef de `<body>` een achtergrondkleur met `background-color` en je `<h1>` een andere tekstkleur met `color`.
    5. Sla beide bestanden op met Ctrl + S.

    ??? hint "Codehint (niet het antwoord)"
        ```css
        h2 {
          background-color: yellow;
        }
        p {
          color: green;
        }
        ```

    !!! klaar "Je bent klaar als:"
        Je pagina heeft een gekleurde achtergrond en je naam heeft een andere kleur dan de rest.

=== blok-7 | Selectors
!!! vakterm "Nieuwe vakterm"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **class** | klasse, groepsnaam | Een naam die je aan een of meer elementen geeft, zodat je die elementen in CSS kunt aanwijzen. Je mag dezelfde class aan meerdere elementen geven. |

## Twee soorten selectors

Met een selector geef je aan welke elementen je wilt aanpassen. In deze module leer je twee soorten selectors: de tagnaam en de class.
{: .sub}

| Soort | Zo schrijf je de selector | Welke elementen krijgen de styling? |
|---|---|---|
| Tagnaam | `p { }` (zonder teken voor de naam) | Alle `<p>`'s op de hele pagina. |
| Class | `.button { }` (met een punt voor de naam) | Alle elementen met `class="button"`. Je mag dezelfde class aan zoveel elementen geven als je wilt. |

!!! let-op "Let op: de punt staat alleen in je CSS"
    In je HTML schrijf je `class="button"`, zonder punt. In je CSS wordt dat `.button { }`.

## Voorbeeld met beide selectors

Hieronder staat eerst de HTML en daarna de CSS die erbij hoort.
{: .sub}

index.html
{: .bestandsnaam}

```html
<h1 class="heading">Sam</h1>
<p>Ik woon in Utrecht.</p>
<p>Ik game graag.</p>
<a href="#" class="button">Mail</a>
```

style.css
{: .bestandsnaam}

```css
.heading { color: navy; }
p { color: gray; }
.button { color: red; }
```

```demo titel="Beide alinea's zijn grijs, want de selector `p` geldt voor elke `<p>`. De `<h1>` en de link hebben elk een eigen class."
<style>.heading{color:navy}p{color:gray}.button{color:red}</style>
<h1 class="heading">Sam</h1><p>Ik woon in Utrecht.</p><p>Ik game graag.</p><a href="#" class="button">Mail</a>
```

!!! tip "In module 2 leer je een derde soort selector"
    Deze derde soort is het `id`. In module 1 gebruik je alleen de tagnaam en de class.

??? check "Check: selectors"
    **1. Je hebt `class="button"`. Hoe schrijf je dat in je CSS?**

    - A. `#button`
    - B. `.button`
    - C. `button`
    - D. `*button`

    **2. Je geeft een element de class `button` en maakt daar een CSS-rule voor. Waar schrijf je de punt voor `button`?**

    - A. In je HTML
    - B. In je CSS
    - C. In allebei
    - D. Nergens

    ??? antwoord "Bekijk de antwoorden"
        **1. B – `.button`.** In CSS staat er een punt voor de naam van een class. Zonder punt zoekt de browser naar een tag met de naam `button`.

        **2. B – in je CSS.** In je HTML staat `class="button"` zonder punt. In je CSS schrijf je `.button { }`. Door die punt weet de browser dat `button` de naam van een class is.

!!! opdracht "7. Wijs je eigen elementen aan"
    Ongeveer 5 minuten · Je werkt in: `opdracht-7`
    {: .meta}

    1. Kopieer alle bestanden uit `opdracht-6` naar `opdracht-7`: `index.html`, `style.css` en je foto.
    2. Geef je link in `index.html` de class `button`.
    3. Geef je `<h1>` de class `heading`.
    4. Maak in `style.css` een rule voor `.button` met een kleur.
    5. Maak een rule voor `.heading` met een andere kleur.

    ??? hint "Codehint (niet het antwoord)"
        ```html
        <p class="intro">Ik woon in Utrecht.</p>
        ```
        ```css
        .intro { color: green; }
        ```

    !!! klaar "Je bent klaar als:"
        Je link en je heading hebben allebei een eigen kleur. De kleur van je alinea's is niet veranderd.

=== blok-8 | Kleur en tekst
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **font** | lettertype | De vorm van de letters. Arial en Georgia zijn bijvoorbeeld twee verschillende fonts. |
    | **background** | achtergrond | Het vlak achter de inhoud van een element. De kleur ervan stel je in met `background-color`. |
    | **hex code** | hexcode, kleurcode | Een code voor een kleur. De code begint met een `#`, zoals `#2965F1`. |
    | **pixel** (px) | beeldpunt | Een puntje op je scherm. In CSS geef je maten op in pixels, zoals `20px`. |

## Properties: kleur

Met deze twee properties geef je elementen een kleur.
{: .sub}

| Property | Wat doet het? | Voorbeeld |
|---|---|---|
| `color` | Bepaalt de kleur van de tekst. | `h1 { color: white; }` |
| `background-color` | Bepaalt de kleur van het vlak achter de tekst. | `h1 { background-color: navy; }` |

Je kunt een kleur op twee manieren opgeven:

1. **Met een naam.** Voorbeelden zijn `red`, `blue`, `white`, `navy`, `lightblue` en `gray`. Een naam is makkelijk te onthouden, maar niet elke kleur heeft een naam.
2. **Met een hexcode.** Een hexcode is een `#` met daarachter zes cijfers of letters (0 tot en met 9 en A tot en met F), bijvoorbeeld `#2965F1`. Met een hexcode kun je kiezen uit ruim 16 miljoen kleuren. VS Code toont een gekleurd vierkantje naast de code. Ga met je muis op dat vierkantje staan om de kleurenkiezer te openen.

```demo titel="Kleuren met een naam en met een hexcode. Onder: witte tekst op een navy achtergrond."
<style>.r{display:flex;gap:8px;margin-bottom:10px}.r div{color:#fff;padding:8px 12px;border-radius:6px;font-family:Consolas,monospace;font-size:13px}</style>
<div class="r"><div style="background:red">red</div><div style="background:navy">navy</div><div style="background:#2965F1">#2965F1</div><div style="background:#1E8E4E">#1E8E4E</div></div>
<h1 style="color:white;background-color:navy;margin:0;padding:8px 12px">Sam Jansen</h1>
```

## Properties: tekst

Met deze vier properties bepaal je hoe je tekst eruitziet.
{: .sub}

| Property | Wat doet het? | Voorbeeld |
|---|---|---|
| `font-size` | Bepaalt hoe groot de letters zijn. | `font-size: 20px;` |
| `font-family` | Bepaalt welk font de tekst heeft. | `font-family: Arial;` |
| `text-align` | Bepaalt of de tekst links, in het midden of rechts staat. | `text-align: center;` |
| `text-decoration` | Bepaalt of er een streep bij de tekst staat. Met de value `none` haal je de streep onder een link weg. | `text-decoration: none;` |

```demo titel="Wat de vier tekst-properties doen"
<p style="font-size:22px;margin:4px 0">font-size: 22px</p>
<p style="font-family:Georgia;margin:4px 0">font-family: Georgia</p>
<p style="text-align:center;margin:4px 0;background:#f6f7fc">text-align: center</p>
<a href="#" style="text-decoration:none">text-decoration: none (geen streep)</a>
```

!!! tip "Wat is `px`?"
    De afkorting `px` staat voor pixels. Pixels zijn de puntjes waaruit je scherm bestaat. Met `font-size: 20px` geef je de letters een grootte van 20 pixels.

??? check "Check: properties"
    **1. Waarmee geef je iets een achtergrondkleur?**

    - A. `color`
    - B. `background-color`
    - C. `bgcolor`
    - D. `fill`

    **2. Waarmee haal je de streep onder een link weg?**

    - A. `font-size`
    - B. `text-align`
    - C. `text-decoration`
    - D. `color`

    ??? antwoord "Bekijk de antwoorden"
        **1. B – `background-color`.** `color` is de kleur van de tekst zelf. `background-color` is de kleur van het vlak erachter.

        **2. C – `text-decoration`.** Met `text-decoration: none` verdwijnt de streep. Dat is de eerste stap om van een link een knop te maken.

!!! opdracht "8. Geef je pagina een eigen uitstraling"
    Ongeveer 5 minuten · Je werkt in: `opdracht-8`
    {: .meta}

    1. Kopieer alle bestanden uit `opdracht-7` naar `opdracht-8`: `index.html`, `style.css` en je foto.
    2. Geef de `<body>` een `font-family`, bijvoorbeeld Arial.
    3. Geef `.heading` een achtergrondkleur en witte tekst. Zet de tekst in het midden.
    4. Geef `.button` een achtergrondkleur met een hexcode.
    5. Haal met `text-decoration` de streep onder je link weg.

    ??? hint "Codehint (niet het antwoord)"
        ```css
        .intro {
          background-color: #FFE0D6;
          color: #1B1F3B;
          text-align: right;
        }
        ```

    !!! klaar "Je bent klaar als:"
        Je pagina heeft het font dat je hebt gekozen. Bovenaan staat je naam in een gekleurde balk. Je link heeft een achtergrondkleur en geen streep meer.

=== blok-9 | Box model
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **box model** | doosmodel | De drie lagen om de inhoud van een element: `padding`, `border` en `margin`. |
    | **box** | doos, vak | De rechthoek die elk element op je pagina vormt. |
    | **padding** | opvulling | De ruimte binnen de rand, tussen de inhoud en de rand. |
    | **border** | rand | De lijn om een element. |
    | **margin** | marge | De ruimte buiten de rand, tussen een element en de elementen eromheen. |
    | **DevTools** (developer tools) | gereedschap voor ontwikkelaars | Een onderdeel van je browser waarmee je een webpagina onderzoekt. Je ziet er de HTML en de CSS van de pagina en je kunt er fouten mee opsporen. Je opent de DevTools met F12. |

## Ruimte maken: het box model

Elk element op je pagina is een rechthoek. Zo'n rechthoek heet een box. Om de inhoud van de box zitten drie lagen: `padding`, `border` en `margin`.
{: .sub}

| Laag | Wat is het? |
|---|---|
| `padding` | De ruimte **binnen** de rand, tussen de inhoud en de rand. Met meer `padding` wordt het element groter. |
| `border` | De **lijn** om het element. De `border` zit tussen de `padding` en de `margin`. Verderop op deze pagina lees je hoe je een `border` maakt. |
| `margin` | De ruimte **buiten** de rand, tussen dit element en de elementen eromheen. |

```demo titel="Van binnen naar buiten: tekst (blauw), `padding` (groen), `border` (zwart), `margin` (oranje). Dezelfde kleuren zie je later in de DevTools."
<style>.m{background:#f9cc9d;padding:16px;display:inline-block}.b{border:4px solid #1B1F3B}.p{background:#c3d08b;padding:16px}.t{background:#8cb6c0;padding:6px 14px}</style>
<div class="m"><div class="b"><div class="p"><div class="t">jouw tekst</div></div></div></div>
```

!!! onthoud "Ezelsbruggetje"
    Vergelijk het box model met een winterjas. De `padding` is de vulling in je jas. De `margin` is de afstand tussen jou en de persoon naast je.

## Hoeveel values schrijf je op?

Bij `padding` en `margin` schrijf je één, twee of vier getallen op.
{: .sub}

| Zo schrijf je het | Wat gebeurt er? |
|---|---|
| `padding: 20px;` | Eén getal: alle vier de kanten krijgen 20 pixels ruimte. |
| `padding: 12px 24px;` | Twee getallen: het eerste getal is voor boven en onder, het tweede getal is voor links en rechts. |
| `padding: 10px 20px 30px 40px;` | Vier getallen: de volgorde is boven, rechts, onder, links. Dat is met de klok mee. |

```demo titel="Dezelfde knop met drie verschillende paddings"
<style>a{display:inline-block;background:#2965F1;color:#fff;text-decoration:none;border-radius:8px;margin-right:10px}</style>
<a style="padding:20px">padding: 20px</a><a style="padding:12px 24px">padding: 12px 24px</a><a style="padding:10px 20px 30px 40px">10px 20px 30px 40px</a>
```

Bij `margin` gebruik je de getallen op dezelfde manier.

### De rand en ronde hoeken

```css
border: 2px solid black;
border-radius: 8px;
```

Achter `border:` schrijf je drie values met een spatie ertussen: de dikte, de soort en de kleur. Bij `border: 2px solid black;` betekenen ze:

| Onderdeel | In het voorbeeld | Wat betekent het? |
|---|---|---|
| Dikte | `2px` | Hoe dik de lijn is, in pixels. Hoe hoger het getal, hoe dikker de lijn. |
| Soort | `solid` | Hoe de lijn eruitziet. `solid` is een doorgetrokken lijn, `dashed` zijn streepjes en `dotted` zijn puntjes. |
| Kleur | `black` | De kleur van de lijn. Je gebruikt een naam, zoals `black`, of een hexcode, zoals `#2965F1`. |

```demo titel="Drie soorten rand: `solid`, `dashed` en `dotted`"
<style>div{display:inline-block;padding:10px 16px;margin-right:10px}</style>
<div style="border:3px solid #1B1F3B">3px solid</div><div style="border:3px dashed #2965F1">3px dashed</div><div style="border:3px dotted #E4572E">3px dotted</div>
```

Met `border-radius` maak je de hoeken van een element rond. Hoe hoger het getal, hoe ronder de hoeken. Bij `8px` zijn de hoeken een beetje rond en bij `30px` veel ronder.

## Een link als knop: `display: inline-block`

Wil je dat een link eruitziet als een knop? Dan heb je ook de declaration `display: inline-block` nodig.
{: .sub}

1. **Een link staat op dezelfde regel als de tekst eromheen.** De browser behandelt een `<a>` als een woord in een zin en niet als een apart vak.
2. **Daardoor werken `margin` en `padding` niet aan alle kanten goed.** De `margin` aan de boven- en onderkant heeft geen effect. De `padding` aan de boven- en onderkant valt over de tekst erboven en eronder heen.
3. **`display: inline-block` lost dit op.** De link blijft op dezelfde regel staan, maar de browser behandelt hem nu als een apart vak. Daardoor werken `padding` en `margin` aan alle vier de kanten.

```css
.button {
  display: inline-block;
}
```

<div class="naast" markdown>

```demo titel="Zonder `display: inline-block`"
<p style="margin:0">Regel erboven<br><a href="#" style="background:#2965F1;color:#fff;text-decoration:none;padding:12px 24px;margin:20px;border-radius:8px;opacity:.9">Mail mij</a><br>Regel eronder</p>
```

```demo titel="Met `display: inline-block`"
<p style="margin:0">Regel erboven<br><a href="#" style="display:inline-block;background:#2965F1;color:#fff;text-decoration:none;padding:12px 24px;margin:20px;border-radius:8px">Mail mij</a><br>Regel eronder</p>
```

</div>

??? check "Check: het box model"
    **1. Een element heeft een rand (`border`). Hoe heet de ruimte tussen de rand en de inhoud, dus binnen de rand?**

    - A. `margin`
    - B. `padding`
    - C. `border`
    - D. `radius`

    **2. Een element heeft `padding: 10px 30px;`. Aan welke kanten van het element komt de `30px` ruimte?**

    - A. boven en onder
    - B. links en rechts
    - C. alleen links
    - D. alleen boven

    ??? antwoord "Bekijk de antwoorden"
        **1. B – `padding`.** De `padding` is de ruimte tussen de inhoud en de rand. De ruimte buiten de rand heet `margin`.

        **2. B – links en rechts.** Bij twee getallen is het eerste getal voor boven en onder. Het tweede getal is voor links en rechts.

## Kijken in de browser: de DevTools

De DevTools zijn een onderdeel van je browser waarmee je een webpagina onderzoekt. Je ziet er de HTML en de CSS van de pagina. Webdevelopers gebruiken de DevTools om hun code te controleren en om fouten op te sporen.
{: .sub}

In deze module gebruik je de DevTools alleen om het box model van je knop te bekijken. In de volgende modules leer je de andere onderdelen. Zo bekijk je het box model:

1. **Open je pagina in je browser.** Dat doe je met Live Server.
2. **Druk op F12.** De DevTools openen aan de rechterkant of aan de onderkant van je browser. Je kunt ook rechtsklikken op je pagina en *Inspecteren* kiezen.
3. **Open het tabblad *Elements*.** De tabbladen staan bovenaan in de DevTools. Bij *Elements* zie je de HTML van je pagina.
4. **Kies een element.** Linksboven in de DevTools staat een icoon van een pijltje in een vierkantje. Klik op dat icoon. Klik daarna op je pagina op het element dat je wilt bekijken, bijvoorbeeld je knop. In de HTML is dat element nu gemarkeerd.
5. **Open het tabblad *Computed*.** Rechts naast de HTML staan de tabbladen *Styles* en *Computed*. Is het venster smal, dan staan ze onder de HTML.
6. **Bekijk de tekening van het box model.** De tekening hoort bij het element dat je hebt gekozen. De getallen zijn de maten in pixels.

```demo titel="De tekening bij Computed voor een knop met `padding: 12px 24px` en `margin: 20px`"
<style>.bx{font:12px Arial,sans-serif;color:#1B1F3B;position:relative;text-align:center;padding:4px 30px;display:block}.bx>.l{position:absolute;left:6px;top:3px}.bx>.t{display:block;margin-bottom:3px}.bx>.o{display:block;margin-top:3px}.bx>.zij{display:flex;align-items:center;gap:10px}.bx>.zij>.bx{flex:1}.mar{background:#f9cc9d;border:1px dashed #333;max-width:420px}.brd{background:#fddd9b;border:2px solid #1B1F3B}.pad{background:#c3d08b;border:1px dashed #333}.cnt{background:#8cb6c0;border:1px solid #555;padding:8px;flex:1}</style>
<div class="bx mar"><span class="l">margin</span><span class="t">20</span><div class="zij"><span>20</span><div class="bx brd"><span class="l">border</span><span class="t">0</span><div class="zij"><span>0</span><div class="bx pad"><span class="l">padding</span><span class="t">12</span><div class="zij"><span>24</span><div class="cnt">je knop</div><span>24</span></div><span class="o">12</span></div><span>0</span></div><span class="o">0</span></div><span>20</span></div><span class="o">20</span></div>
```

!!! let-op "Zie je geen Computed?"
    In een smal venster zijn sommige tabbladen verborgen. Klik dan op het dubbele pijltje **»** naast de tabbladen en kies *Computed*. Staat er bovenaan een melding dat de DevTools ook in het Nederlands beschikbaar zijn? Die melding mag je sluiten met het kruisje.

!!! tip "Je bestanden veranderen niet"
    Wat je in de DevTools verandert, wordt niet opgeslagen in je bestanden. Ververs de pagina met F5 en je ziet je eigen code weer.

!!! opdracht "9. Maak je knop af en bekijk het box model"
    Ongeveer 15 minuten · Je werkt in: `opdracht-9`
    {: .meta}

    1. Kopieer alle bestanden uit `opdracht-8` naar `opdracht-9`.
    2. Zet in de rule `.button` de declaration `display: inline-block`. Geef de knop een `padding` van `12px 24px`.
    3. Geef `.button` een `border-radius` van `8px` en een `margin` van `20px`.
    4. Open je pagina in je browser en druk op F12 om de DevTools te openen. Gebeurt er niets? Druk dan op Fn + F12.
    5. Klik linksboven in de DevTools op het icoon met het pijltje. Klik daarna op je pagina op je knop.
    6. Klik op het tabblad Computed. Je hoeft hier niets te veranderen. Je bekijkt alleen de gekleurde tekening van het box model.
    7. Controleer de getallen in de tekening. Bij `margin` staat aan alle kanten 20. Bij `padding` staat boven en onder 12, en links en rechts 24.

    ??? hint "Codehint (niet het antwoord)"
        ```css
        .button {
          display: ...;
          padding: ... ...;
          border-radius: ...;
          margin: ...;
        }
        ```

    !!! klaar "Je bent klaar als:"
        Je knop heeft ronde hoeken en er is ruimte om de knop. Je kunt in de tekening bij Computed de `margin` (oranje) en de `padding` (groen) van je knop aanwijzen.

=== eindopdracht | Eindopdracht
!!! opdracht eind "Maak je profielpagina af"
    Je werkt in je map `eindopdracht`. Kopieer eerst alle bestanden uit `opdracht-9` naar `eindopdracht`.
    {: .meta}

    **In je map `eindopdracht` staan:**

    - `index.html` met de complete boilerplate
    - `style.css`, gekoppeld in de `<head>` van `index.html`
    - Je foto
    {: .checklist}

    **Op je pagina staan:**

    - Een `<h1>` met je naam en een eigen class
    - Twee alinea's over jezelf
    - Een lijst met drie hobby's
    - Een foto met een alt-tekst
    - Een link naar een andere website, opgemaakt als knop met een class
    - Minstens één element met een `border` en een `border-radius`
    - Minstens drie verschillende kleuren
    {: .checklist}

    !!! klaar "Je bent klaar als:"
        Je hebt alles uit de twee lijsten hierboven gemaakt. Je opent `index.html` met Live Server en je ziet je naam, je twee alinea's, je lijst en je foto. Klik je op je knop, dan opent de website waar je knop naartoe linkt.

    !!! tip "Bonus (niet verplicht)"
        Maak je foto rond met `border-radius: 50%`.

Alle onderdelen van de eindopdracht heb je al geoefend in de mini-opdrachten. Je mag je eigen mini-opdrachten erbij houden.

## Inleveren

Maak een zip-bestand van de hele map `module1-jouwnaam`. In deze map staan de mappen `opdracht-1` tot en met `opdracht-9` en de map `eindopdracht`. Geef het zip-bestand de naam `module1-jouwnaam.zip`.

**Checklist: vink af voordat je inlevert**

- In de map `module1-jouwnaam` staan de mappen `opdracht-1` tot en met `opdracht-9`.
- In de map `eindopdracht` staan `index.html`, `style.css` en je foto.
- Alle namen van mappen en bestanden zijn met kleine letters geschreven.
- Alle bestanden zijn opgeslagen met Ctrl + S.
- De pagina opent goed met Live Server.
{: .checklist}

!!! tip "Zo maak je een zip"
    Rechtsklik op de map `module1-jouwnaam` en kies **Comprimeren naar > ZIP-bestand**. Op oudere Windows: **Kopiëren naar > Gecomprimeerde map**.

!!! tip "Werk je thuis?"
    Je hebt alleen VS Code en een browser nodig, zoals Chrome of Edge. Kom je er niet uit? Schrijf je vraag dan op en stel hem in de les.

Weet je niet zeker of een opdracht af is? Lees dan bij die opdracht de tekst onder **Je bent klaar als**.

=== werkt-het-niet | Debugging: werkt het niet?
!!! vakterm "Nieuwe vakterm"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **debugging** | fouten zoeken en oplossen | Uitzoeken waarom je code niet werkt en de fout oplossen. |

Werkt je pagina niet zoals je wilt? Dan ga je debuggen: je zoekt de fout en lost hem op. Controleer eerst deze zes punten. Dit zijn fouten die vaak voorkomen.
{: .sub}

1. **Heb je alle bestanden opgeslagen?** Opslaan doe je met Ctrl + S. Als je niet opslaat, verandert er niets in de browser.
2. **Klopt de bestandsnaam?** Schrijf `style.css` met kleine letters en zonder spaties. Op internet zijn `Style.CSS` en `style.css` twee verschillende bestanden. Op je eigen laptop werkt een naam met een verkeerde hoofdletter vaak wel, maar op internet niet. Gebruik daarom altijd kleine letters.
3. **Staan de bestanden in dezelfde map?** `index.html`, `style.css` en je foto horen in dezelfde opdrachtmap.
4. **Heeft elke opening tag een closing tag?** Bij `<p>` hoort bijvoorbeeld `</p>`. De tags `<img>`, `<link>` en `<meta>` zijn uitzonderingen. Die hebben geen closing tag.
5. **Staat er achter elke declaration een puntkomma?** Dat ziet er zo uit: `color: blue;`. Achter een selector, zoals `h1 {`, staat geen puntkomma.
6. **Zie je alleen je alt-tekst en niet je foto?** Dan klopt de bestandsnaam in `src` waarschijnlijk niet. Windows verbergt vaak het laatste deel van een bestandsnaam: de extensie, zoals `.jpg` of `.png`. Je foto heet dan misschien `foto.jpeg`, `foto.png` of `foto.jpg.jpg`, terwijl je in je HTML `foto.jpg` hebt getypt. Zet de extensies aan in de Verkenner: in Windows 11 bij **Weergave > Weergeven > Bestandsnaamextensies**, in Windows 10 bij het tabblad **Beeld** en dan **Bestandsnaamextensies**. Dan zie je hoe je bestand echt heet.

!!! tip "Werkt je pagina nog steeds niet?"
    Vraag eerst een klasgenoot om mee te kijken. Vraag daarna je docent om hulp. Werk je zelfstandig? Vergelijk je code dan met de voorbeelden op de pagina Naslag.

=== naslag | Naslag
## HTML

Op deze pagina staat alle code van module 1 bij elkaar. Gebruik de pagina om op te zoeken hoe je iets schrijft.
{: .sub}

De tags van module 1
{: .bestandsnaam}

```html
<h1>Grote heading</h1>
<h2>Kleinere heading</h2>
<p>Een alinea tekst</p>
<ul>
  <li>Onderdeel met een bolletje</li>
</ul>
<ol>
  <li>Onderdeel met een nummer</li>
</ol>
<a href="https://nu.nl">Tekst waarop je klikt</a>
<img src="foto.jpg" alt="Foto van Sam">
```

Een complete pagina
{: .bestandsnaam}

```html
<!DOCTYPE html>
<html lang="nl">
<head>
  <meta charset="UTF-8">
  <title>Mijn pagina</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <h1>Sam Jansen</h1>
</body>
</html>
```

!!! onthoud "Onthoud"
    De meeste elementen hebben een opening tag en een closing tag: `<p> ... </p>`. De tags `<img>`, `<link>` en `<meta>` hebben geen closing tag. De boilerplate maak je door `!` te typen en op Tab te drukken.

## CSS

De properties van module 1
{: .bestandsnaam}

```css
color: navy;
background-color: #2965F1;
font-family: Arial;
font-size: 20px;
text-align: center;
text-decoration: none;
display: inline-block;
padding: 12px 24px;
margin: 20px;
border: 2px solid black;
border-radius: 8px;
```

Een complete style.css
{: .bestandsnaam}

```css
body {
  background-color: lightblue;
  font-family: Arial;
}
.heading {
  color: white;
  text-align: center;
}
.button {
  display: inline-block;
  padding: 12px 24px;
  border-radius: 8px;
}
```

!!! onthoud "Zo schrijf je een rule"
    Een rule ziet er zo uit: `selector { property: value; }`. Tussen de property en de value staat een dubbele punt. Achter de value staat een puntkomma.

!!! tip "Zo koppel je je CSS aan je HTML"
    Zet `<link rel="stylesheet" href="style.css">` in de `<head>` van je HTML-bestand. Zorg dat `style.css` in dezelfde map staat als je HTML-bestand.

=== vaktermen | Vaktermen
Leer vooral de Engelse vakterm. De vertaling helpt je om de term te begrijpen, maar in je werk gebruik je de Engelse vakterm.
{: .sub}

!!! vakterm "De belangrijkste vaktermen van module 1"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **HTML** (HyperText Markup Language) | opmaaktaal voor webpagina's | De standaard opmaaktaal waarmee je de structuur en de inhoud van een webpagina beschrijft. |
    | **CSS** (Cascading Style Sheets) | opmaakbladen | De taal waarmee je bepaalt hoe een webpagina eruitziet, zoals de kleuren, het font en de ruimte. |
    | **styling** | opmaak, vormgeving | De vormgeving van je pagina, bijvoorbeeld de kleuren en de ruimte. De styling maak je met CSS. |
    | **tag** | label | Een code in HTML die tussen `<` en `>` staat, zoals `<h1>`. Met tags bouw je je pagina op. |
    | **element** | onderdeel | Een opening tag, de inhoud en een closing tag samen. |
    | **heading** (&lt;h1&gt; tot en met &lt;h6&gt;) | kop, titel | Een titel boven je pagina of boven een deel van je tekst. |
    | **head** | hoofd | Het deel van je HTML met informatie over de pagina, zoals de titel. De bezoeker ziet dit deel niet op de pagina. |
    | **body** | lichaam | Het deel van je HTML met alles wat de bezoeker op de pagina ziet. |
    | **attribute** | kenmerk, extra informatie | Extra informatie die je in een opening tag zet, zoals `href` of `src`. |
    | **link** (&lt;a&gt;) | koppeling | Een tekst, knop of image waarop je klikt om naar een andere pagina te gaan. |
    | **image** (&lt;img&gt;) | afbeelding, plaatje | Een foto of tekening op je pagina. |
    | **rule** | regel met opmaak | Een selector met de declarations die erbij horen. De declarations staan tussen `{` en `}`. |
    | **selector** | aanwijzer | Geeft aan welke elementen de styling krijgen, zoals `h1`. |
    | **property** | eigenschap | De eigenschap die je verandert, zoals de tekstkleur (`color`). |
    | **value** | waarde | De waarde die je aan de property geeft, zoals `blue`. |
    | **class** | klasse, groepsnaam | Een naam die je aan een of meer elementen geeft, zodat je die elementen in CSS kunt aanwijzen. Je mag dezelfde class aan meerdere elementen geven. |
    | **font** | lettertype | De vorm van de letters. Arial en Georgia zijn bijvoorbeeld twee verschillende fonts. |
    | **box model** | doosmodel | De drie lagen om de inhoud van een element: `padding`, `border` en `margin`. |
    | **padding** | opvulling | De ruimte binnen de rand, tussen de inhoud en de rand. |
    | **border** | rand | De lijn om een element. |
    | **margin** | marge | De ruimte buiten de rand, tussen een element en de elementen eromheen. |
    | **debugging** | fouten zoeken en oplossen | Uitzoeken waarom je code niet werkt en de fout oplossen. |

## Andere vaktermen in deze module

Deze termen kom je in module 1 ook tegen. Je hoeft ze niet uit je hoofd te leren, maar je kunt ze hier opzoeken.
{: .sub}

| Vakterm | Vertaling | Uitleg |
|---|---|---|
| **browser** | webbrowser | Het programma waarmee je websites bekijkt, zoals Chrome of Edge. De browser leest je code en laat de pagina zien. |
| **extension** | uitbreiding | Een extra onderdeel dat je aan een programma toevoegt. Live Server is een extension voor VS Code. |
| **file** | bestand | Een document, foto of ander bestand op je computer, bijvoorbeeld `index.html`. In VS Code maak je een bestand met New File. |
| **folder** | map | Een plek op je computer waarin je bestanden bewaart. In VS Code maak je een map met New Folder. |
| **opening tag** | openingslabel, begin | De tag waarmee een element begint, zoals `<h1>`. |
| **closing tag** | sluitlabel, einde | De tag waarmee een element eindigt. In deze tag staat een `/`, zoals in `</h1>`. |
| **paragraph** (&lt;p&gt;) | alinea | Een stuk gewone tekst van een of meer zinnen. |
| **boilerplate** | vaste basiscode | De standaardcode waarmee elke HTML-pagina begint. |
| **title** | titel | De tekst die in het tabblad van je browser staat. |
| **unordered list** (&lt;ul&gt;) | lijst zonder volgorde | Een lijst met bolletjes. |
| **ordered list** (&lt;ol&gt;) | lijst met volgorde | Een lijst met nummers. |
| **list item** (&lt;li&gt;) | onderdeel van de lijst | Eén onderdeel van een lijst, met een bolletje of een nummer ervoor. |
| **href** (hypertext reference) | adres van de link | Het attribute met het adres waar een link naartoe gaat. |
| **src** (source) | bron | Het attribute met de naam en de plek van je image. |
| **alt** (alternative text) | vervangende tekst | Het attribute met een beschrijving van je image. Je ziet deze tekst als de browser de image niet kan laden. |
| **style sheet** | opmaakblad | Een bestand met CSS, bijvoorbeeld `style.css`. |
| **declaration** | opdracht in CSS | Een property met een value, zoals `color: blue;`. |
| **background** | achtergrond | Het vlak achter de inhoud van een element. De kleur ervan stel je in met `background-color`. |
| **hex code** | hexcode, kleurcode | Een code voor een kleur. De code begint met een `#`, zoals `#2965F1`. |
| **pixel** (px) | beeldpunt | Een puntje op je scherm. In CSS geef je maten op in pixels, zoals `20px`. |
| **box** | doos, vak | De rechthoek die elk element op je pagina vormt. |
| **DevTools** (developer tools) | gereedschap voor ontwikkelaars | Een onderdeel van je browser waarmee je een webpagina onderzoekt. Je ziet er de HTML en de CSS van de pagina en je kunt er fouten mee opsporen. Je opent de DevTools met F12. |
| **save** | opslaan | Een bestand bewaren met de laatste wijzigingen. Dat doe je met Ctrl + S. |
| **anchor** (&lt;a&gt;) | anker | De officiële naam van de tag voor een link. |
| **color** | kleur | De property voor de kleur van de tekst. |
| **size** | grootte | Komt voor in `font-size`: de grootte van de letters. |
| **align** | uitlijnen | Komt voor in `text-align`: tekst links, in het midden of rechts zetten. |
| **decoration** | versiering | Komt voor in `text-decoration`, zoals de streep onder een link. |
| **none** | geen | Een value waarmee je iets uitzet, zoals de streep onder een link met `text-decoration: none`. |
| **radius** | straal | Komt voor in `border-radius`: hoe rond de hoeken zijn. |
| **solid** | doorgetrokken | Een soort `border`: een doorgetrokken lijn. |
