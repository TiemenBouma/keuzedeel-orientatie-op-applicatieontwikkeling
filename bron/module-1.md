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
| Een lijstje met je hobby's | HTML |
| Kleuren en een nette knop | CSS |
| Netjes uitgelijnd met ruimte | CSS |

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

1. **Je ziet de vaktermen overal.** Ze staan in VS Code, in de DevTools, in foutmeldingen en op websites met uitleg.
2. **Onthoud de Engelse term, niet alleen de vertaling.** Als je de vakterm kent, vind je sneller een oplossing op internet. Je begrijpt ook beter wat collega's op je stage of werk bedoelen.
3. **Elke nieuwe term wordt uitgelegd.** Komt er een nieuwe term, dan zie je bovenaan de pagina een paars kader. Daarin staan de vakterm, de Nederlandse vertaling en de uitleg.

Alle termen van een module staan bij elkaar op de pagina **Vaktermen**. Die vind je onderaan in het menu van elke module.

## Zo werk je

Elk blok werkt hetzelfde: eerst de **uitleg**, dan een **check** om te kijken of je het snapt, en daarna een **mini-opdracht** die je meteen in VS Code maakt.

!!! tip "Er is geen haast"
    We doen er meerdere lessen over. Snap je iets niet? Zeg het meteen. Werk je zelfstandig? Kijk dan in het menu bij **Naslag** (alle code op een rij), bij **Vaktermen** (alle termen met uitleg) en bij **Debugging** (veelgemaakte fouten).

| Blok | Onderwerp |
|---|---|
| 1 | Aan de slag: VS Code en Live Server installeren |
| 2 | Tags: `<h1>`, `<h2>`, `<p>` |
| 3 | De boilerplate: `<head>` en `<body>` |
| 4 | Headings en lijstjes |
| 5 | Links en images |
| 6 | CSS koppelen |
| 7 | Selectors: tagnaam en class |
| 8 | Kleur en tekst |
| 9 | Box model: `padding`, `border` en `margin` |

### Eén map per opdracht

Elke opdracht maak je in een eigen map. Zo kun je altijd terugkijken, en zo lever je het aan het eind van de module in.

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
    Gebruik alleen kleine letters en geen spaties. Wil je twee woorden? Zet er een streepje tussen: `mijn-foto.jpg`.

!!! tip "Tip"
    Alle mappen maak je in opdracht 1 in één keer. Bij elke volgende opdracht werk je in de volgende map. Vaak begin je dan met een kopie van je vorige opdracht: je kopieert alle bestanden uit de vorige opdrachtmap naar de volgende. Je oude mappen laat je gewoon staan. Zo kopieer je: open de vorige opdrachtmap in de Verkenner. Selecteer alle bestanden met Ctrl + A en kopieer ze met Ctrl + C. Open de volgende opdrachtmap en plak met Ctrl + V.

=== blok-1 | Aan de slag
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **HTML** (HyperText Markup Language) | opmaaktaal voor webpagina's | De code die zegt wat er op je pagina staat. |
    | **CSS** (Cascading Style Sheets) | opmaakbladen | De code die zegt hoe je pagina eruitziet. |
    | **styling** | opmaak, vormgeving | Hoe je pagina eruitziet, bijvoorbeeld de kleuren en de ruimte. Dat maak je met CSS. |
    | **browser** | webbrowser | Het programma dat je code leest en je pagina laat zien, zoals Chrome of Edge. |
    | **extension** | uitbreiding | Een extra onderdeel dat je aan VS Code toevoegt, zoals Live Server. |
    | **file** | bestand | Bijvoorbeeld `index.html`. In VS Code maak je er een met New File. |
    | **folder** | map | Een plek waar je bestanden bewaart. In VS Code maak je er een met New Folder. |

## Hoe werkt een webpagina?

Drie dingen werken samen om een webpagina op je scherm te krijgen.
{: .sub}

| Wie | Wat doet het? | Voorbeeld |
|---|---|---|
| **HTML** | De structuur: wat staat er op de pagina? | Headings, tekst, images |
| **CSS** | De styling: hoe ziet het eruit? | Kleuren, ruimte, fonts |
| **Browser** | Laat het zien: leest jouw code en tekent de pagina | Chrome, Edge of Firefox |

!!! onthoud "Vergelijk het met een huis"
    HTML zijn de muren. CSS is de verf en de inrichting. Zonder CSS staat je huis er wel, maar ziet het er kaal uit.

??? info "Welke browser gebruik je?"
    Een browser is het programma waarmee je websites bekijkt. Er zijn er een paar die veel gebruikt worden:

    - **Microsoft Edge.** Die staat al op elke Windows-laptop.
    - **Google Chrome.** De meest gebruikte browser ter wereld.
    - **Mozilla Firefox.** Een gratis browser van een organisatie die niet op winst uit is.
    - **Safari.** De browser op een iPhone, iPad en Mac.

    In deze cursus gebruik je **Chrome of Edge**. Die twee zijn op dezelfde techniek gebouwd. Alles wat je in de lessen leert, bijvoorbeeld de DevTools die je met F12 opent, werkt in allebei bijna precies hetzelfde. Firefox werkt ook prima, maar in de DevTools van Firefox heten en staan sommige knoppen anders dan in de uitleg.

    **Waarom moet je als webdeveloper meerdere browsers kennen?** Niet al je bezoekers gebruiken dezelfde browser. Elke browser tekent je pagina op zijn eigen manier, en soms ziet een pagina er in de ene browser net iets anders uit dan in de andere. Daarom test een webdeveloper zijn site altijd in meer dan één browser. Bekijk je eigen pagina dus af en toe ook in een andere browser.

    **Live Server en je browser.** Live Server opent je pagina in je standaardbrowser. Dat is de browser die Windows altijd gebruikt als je een link opent. Wil je je pagina in een andere browser bekijken? Kopieer dan het adres bovenin, bijvoorbeeld `http://127.0.0.1:5500/opdracht-1/index.html`, en plak het in die andere browser.

## Stap 1: VS Code installeren

Dit is het programma waarin je je code typt.
{: .sub}

1. **Ga naar code.visualstudio.com.** Typ dit adres in je browser. Geen www ervoor nodig.
2. **Klik op de grote blauwe knop.** Je krijgt vanzelf de versie voor Windows.
3. **Open het gedownloade bestand.** Klik onderin of rechtsboven in je browser op het bestand dat je net downloadde.
4. **Klik steeds op Volgende.** Accepteer de voorwaarden. De standaardinstellingen zijn prima.
5. **Start VS Code.** Je ziet een welkomstscherm. Dat mag je wegklikken.

!!! tip "Gratis en veilig"
    VS Code is gratis en wordt gemaakt door Microsoft. Je hoeft geen account aan te maken.

## Stap 2: Live Server-extensie installeren in VS Code

Hiermee zie je meteen wat je typt, zonder steeds te verversen.
{: .sub}

1. **Open VS Code.** Kijk in de balk helemaal links.
2. **Klik op het blokjes-icoon.** Dat is Extensions. Sneltoets: Ctrl + Shift + X.
3. **Zoek op: Live Server.** Typ het in het zoekvak bovenaan.
4. **Kies die van Ritwick Dey.** Er zijn meer extensions die Live Server heten. Kies de extension waar Ritwick Dey onder staat.
5. **Klik op Install.** Klaar. Je hoeft niets in te stellen.

!!! onthoud "Zo start je Live Server"
    Rechtsklik op je bestand `index.html` en kies **Open with Live Server**. Je pagina opent in je standaardbrowser en ververst zichzelf zodra je opslaat met Ctrl + S.

## Stap 3: Een vaste plek voor je werk

Kies één plek op je laptop. Dan vind je je werk altijd terug.
{: .sub}

1. **Je bewaart alles in Documenten.** Daar kun je makkelijk bij. Open de Verkenner met **Windows-toets + E**. Links in de balk staat **Documenten**.
2. **Elke module krijgt een eigen map.** Voor deze module is dat `module1-jouwnaam`, met je eigen naam. Bijvoorbeeld `module1-sam`.
3. **In die map komt een map voor elke opdracht.** Die maak je allemaal in opdracht 1.

```text
Documenten/
   module1-jouwnaam/
      eindopdracht/
      opdracht-1/
      opdracht-2/
      ...
      opdracht-9/
```

| Plek | Goed? | Waarom? |
|---|---|---|
| **Documenten** | Ja | Vind je snel terug, in de Verkenner en in VS Code |
| Downloads | Nee | Daar komt van alles in. Je gooit het makkelijk per ongeluk weg. |
| Bureaublad | Liever niet | Wordt snel rommelig |
| USB-stick | Nee | Stick kwijt of vergeten? Dan kun je niet verder. |

!!! tip "Waarom staat eindopdracht bovenaan?"
    VS Code zet mappen op volgorde van het alfabet. De e van eindopdracht komt voor de o van opdracht.

## Stap 4: Mappen en bestanden maken in VS Code

Je maakt je mappen en bestanden in VS Code zelf. Dan zie je meteen of alles op de goede plek staat.
{: .sub}

![Schermafbeelding van VS Code. 1 is het Explorer-icoon. Naast de mapnaam module1-jouwnaam staan 2 New File en 3 New Folder.](../assets/img/vscode-nieuw-bestand-map.png){: .scherm}

1. **Klik links op het icoon met de twee blaadjes.** Dat is Explorer, je mappen en bestanden. Sneltoets: Ctrl + Shift + E.
2. **Ga met je muis over de naam van je map.** Er verschijnen vier icoontjes. Het eerste is **New File** (nieuw bestand), het tweede is **New Folder** (nieuwe map).
3. **Typ de naam en druk op Enter.** Kleine letters, geen spaties.

!!! let-op "Let op waar je nieuwe map komt"
    Een nieuwe map komt **in** de map die je net hebt aangeklikt. Klik je eerst op `opdracht-1`, dan komt je nieuwe map daarin. Wil je hem gewoon in `module1-jouwnaam`? Klik dan eerst op een lege plek onder je mappen. Staat een map toch verkeerd? Sleep hem naar de lege plek.

!!! tip "Verkeerde naam?"
    Klik op de map of het bestand en druk op **F2**. Nu kun je de naam veranderen.

!!! opdracht "1. Maak je mappen voor module 1"
    Ongeveer 15 minuten · Je werkt in: `module1-jouwnaam`
    {: .meta}

    1. Open VS Code en kies File > Open Folder. Klik links in het venster op **Documenten**.
    2. Klik bovenin op **Nieuwe map**. Noem hem `module1-` met je eigen naam erachter en druk op Enter.
    3. Klik één keer op je nieuwe map en daarna op **Map selecteren**. Vraagt VS Code of je de makers vertrouwt? Klik op **Yes, I trust the authors**.
    4. Maak met New Folder de mappen `opdracht-1` tot en met `opdracht-9` en de map `eindopdracht`.
    5. Klik op `opdracht-1` en maak met New File het bestand `index.html`. Typ de regel uit de codehint en sla op met Ctrl + S.
    6. Rechtsklik op `index.html` > Open with Live Server.

    ??? hint "Codehint"
        ```html
        <h1>Hallo, ik ben ...</h1>
        ```

    !!! klaar "Je bent klaar als:"
        Links in VS Code zie je `module1-jouwnaam` met 10 mappen erin, en `index.html` staat in `opdracht-1`. In je browser zie je de tekst 'Hallo, ik ben ...'. Verander de tekst, sla op, en kijk of de pagina meteen verandert.

=== blok-2 | Tags
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **tag** | label | Een stukje HTML tussen `<` en `>`, zoals `<h1>`. |
    | **opening tag** | openingslabel, begin | De tag waarmee een element begint, zoals `<h1>`. |
    | **closing tag** | sluitlabel, einde | De tag waarmee een element eindigt, met een `/` erin, zoals `</h1>`. |
    | **element** | onderdeel | Een opening tag, de inhoud en een closing tag samen. |
    | **heading** (&lt;h1&gt; tot en met &lt;h6&gt;) | kop, titel | Een titel boven je pagina of boven een stukje tekst. |
    | **paragraph** (&lt;p&gt;) | alinea | Een stukje gewone tekst. |

## HTML werkt met tags

Met een tag vertel je de browser wat voor soort tekst het is, bijvoorbeeld een heading, een alinea of een lijstje.
{: .sub}

```html
<h1>Sam Jansen</h1>
```

1. **Elke tag staat tussen punthaken.** `<` typ je met Shift + komma, `>` met Shift + punt.
2. **Openen en sluiten hoort bij elkaar.** De closing tag is dezelfde tag, met een `/` direct na de `<`. Dus `<h1>` wordt `</h1>`.
3. **Wat ertussen staat, zie je op de pagina.** De tags zelf zie je niet in de browser.

## Drie tags om mee te beginnen

| Tag | Wat is het? | Voorbeeld |
|---|---|---|
| `<h1>` | Een grote heading. Gebruik je één keer, voor je naam bovenaan. | `<h1>Sam Jansen</h1>` |
| `<p>` | Een stukje tekst, een alinea. `<p>` staat voor paragraph. | `<p>Ik woon in Utrecht.</p>` |
| `<h2>` | Een kleinere heading, voor boven een stukje tekst. | `<h2>Mijn hobby's</h2>` |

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

Er zijn honderden tags. Deze drie en de tags uit de volgende blokken zijn genoeg voor je eerste pagina.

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
        **1. A – `</h1>`.** De closing tag is dezelfde tag als de opening tag, maar met een schuine streep erin.

        **2. B – `<h2>`.** `<h1>` is de grootste heading en gebruik je één keer, bovenaan. Daaronder gebruik je `<h2>`. `<h6>` bestaat wel, maar is de kleinste. `<kop>` bestaat niet.

!!! opdracht "2. Je eerste tekst op de pagina"
    Ongeveer 5 minuten · Je werkt in: `opdracht-2`
    {: .meta}

    1. Maak in je map `opdracht-2` een nieuw bestand `index.html`.
    2. Maak een `<h1>` met je eigen naam erin.
    3. Zet daaronder een `<p>` met een zin over jezelf.
    4. Maak nog een `<p>` met je favoriete game of sport.
    5. Sla op met Ctrl + S en bekijk het met Live Server.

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
        Je ziet je naam groot en dik. Daaronder staan twee stukjes gewone tekst.

=== blok-3 | De boilerplate
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **boilerplate** | vaste basiscode | De standaardcode waarmee elke HTML-pagina begint. |
    | **head** | hoofd | Het deel met informatie over de pagina. De bezoeker ziet dit niet. |
    | **body** | lichaam | Het deel met alles wat de bezoeker wel ziet. |
    | **title** | titel | De tekst in het tabblad van je browser. |

## Elke pagina heeft dezelfde boilerplate

Deze onderdelen staan op elke website ter wereld.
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
| `<!DOCTYPE html>` | Zegt tegen de browser: dit is een moderne webpagina. |
| `<html>` | Hier begint je pagina. Alles zit hierin. |
| `<head>` | Informatie over de pagina. Dit ziet de bezoeker **niet**. |
| `<body>` | Alles wat de bezoeker **wel** ziet. |

!!! onthoud "De boilerplate in één keer typen"
    Typ in een leeg `.html`-bestand een uitroepteken (`!`) en druk op Tab. De hele boilerplate verschijnt vanzelf.

## `<head>` of `<body>`: waar hoort het?

Het verschil zie je meteen in de browser.
{: .sub}

| In de `<head>` | In de `<body>` |
|---|---|
| De titel van het tabblad. In blok 6 zet je hier ook de koppeling naar je CSS-bestand. | Al je tekst, headings, lijstjes, links en images. |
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

!!! opdracht "3. Zet je pagina netjes in de boilerplate"
    Ongeveer 5 minuten · Je werkt in: `opdracht-3`
    {: .meta}

    1. Maak in je map `opdracht-3` een leeg bestand `index.html`.
    2. Typ een uitroepteken en druk op Tab.
    3. Zet tussen `<title>` en `</title>` jouw naam.
    4. Open je `index.html` uit `opdracht-2`. Daar maakte je in blok 2 je `<h1>` en twee keer een `<p>`. Kopieer die regels.
    5. Plak ze in je nieuwe bestand tussen `<body>` en `</body>`. Sla op met Ctrl + S.
    6. Open met Live Server en kijk naar het tabblad bovenin je browser.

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
        In het tabblad van je browser staat jouw naam. Op de pagina zelf staat je tekst.

=== blok-4 | Headings en lijstjes
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **unordered list** (&lt;ul&gt;) | lijst zonder volgorde | Een lijst met bolletjes. |
    | **ordered list** (&lt;ol&gt;) | lijst met volgorde | Een lijst met nummers. |
    | **list item** (&lt;li&gt;) | regel van de lijst | Eén onderdeel van een lijst. |

## Headings en lijstjes

Zo krijgt je pagina structuur.
{: .sub}

1. **Headings: `<h1>` tot en met `<h6>`.** `<h1>` is de grootste, `<h6>` de kleinste. Gebruik `<h1>` voor de titel van je pagina en `<h2>` voor de headings daaronder.
2. **Lijstje: `<ul>` met `<li>` erin.** De `<ul>` is de lijst zelf. Elke `<li>` is één list item: een regel met een bolletje ervoor.
3. **Nummers in plaats van bolletjes?** Gebruik dan `<ol>` in plaats van `<ul>`. De `<li>`-regels erin verander je niet.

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

??? check "Check: headings en lijstjes"
    **1. Welke tag maakt een lijstje met bolletjes?**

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
        **1. C – `<ul>`.** `<ul>` is de lijst met bolletjes. `<ol>` geeft nummers. `<li>` is één regel in de lijst, niet de lijst zelf. `<list>` bestaat niet.

        **2. B – `<h2>`.** Onder de `<h1>` komen de `<h2>`'s. `<h0>` bestaat niet: de headings gaan van `<h1>` tot en met `<h6>`. `<head>` is het deel van je pagina dat je niet ziet. `<li>` is een regel in een lijstje.

!!! opdracht "4. Headings en lijstjes"
    Ongeveer 5 minuten · Je werkt in: `opdracht-4`
    {: .meta}

    1. Maak in je map `opdracht-4` een nieuw `index.html`: `!` en dan Tab.
    2. Kopieer uit je `index.html` in `opdracht-3` alles tussen `<body>` en `</body>`. Plak het in je nieuwe bestand tussen `<body>` en `</body>`.
    3. Zet onder je alinea's een `<h2>` met Mijn hobby's.
    4. Zet daaronder een lijstje met bolletjes met drie hobby's.
    5. Zet er nog een `<h2>` onder met een eigen heading, bijvoorbeeld Dit wil ik leren.
    6. Zet daaronder een lijstje met nummers met drie dingen die je wilt leren.

    ??? hint "Codehint (niet het antwoord)"
        ```html
        <h2>Mijn favoriete eten</h2>
        <ul>
          <li>...</li>
        </ul>
        ```

    !!! klaar "Je bent klaar als:"
        Je pagina heeft een `<h1>`, je tekst, een heading met een lijstje met bolletjes en een heading met een lijstje met nummers.

=== blok-5 | Links en images
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **attribute** | kenmerk, extra informatie | Extra informatie in een opening tag, zoals `href` of `src`. |
    | **link** (&lt;a&gt;) | koppeling | Een tekst of knop waarmee je naar een andere pagina gaat. |
    | **href** (hypertext reference) | adres van de link | Het attribute dat zegt waar een link naartoe gaat. |
    | **image** (&lt;img&gt;) | afbeelding, plaatje | Een foto of tekening op je pagina. |
    | **src** (source) | bron | Het attribute dat zegt waar je image staat. |
    | **alt** (alternative text) | vervangende tekst | Het attribute met een beschrijving van je image. |

## Links en images

Deze twee tags hebben extra informatie nodig. Die extra informatie heet een **attribute** en zet je in de opening tag.
{: .sub}

1. **Een link: `<a>`.** `href` is het adres waar de link naartoe gaat. De tekst tussen `<a>` en `</a>` is wat je aanklikt.
2. **Een image: `<img>`.** `src` is de bestandsnaam van je foto. `alt` beschrijft wat erop staat. `<img>` sluit je niet: er is geen `</img>`.

```html
<a href="https://nu.nl">Naar het nieuws</a>

<img src="foto.jpg" alt="Foto van Sam">
```

```demo titel="Een link, en een foto die niet gevonden wordt: dan zie je de `alt`-tekst"
<a href="#">Naar het nieuws</a><br><br>
<img src="bestaat-niet.jpg" alt="Foto van Sam" style="border:1px dashed #b8bddc;padding:20px">
```

!!! let-op "Let op: dezelfde map"
    Je foto moet in dezelfde map staan als je `index.html`. Staat hij ergens anders, dan blijft de plek op je pagina leeg.

!!! tip "Waarom `alt`-tekst?"
    Blinde bezoekers laten de tekst voorlezen door hun computer. En als je foto kapot is, zie je de alt-tekst staan.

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

        **2. B.** Een link is een `<a>` met het adres in `href`. Bij A staat `src`: dat is voor images. Bij C mist `href`, dus de browser weet niet waar hij heen moet. D gebruikt `<link>`: dat is een andere tag, die zet je in blok 6 in de `<head>` om je CSS te koppelen.

!!! opdracht "5. Een link en een foto"
    Ongeveer 10 minuten · Je werkt in: `opdracht-5`
    {: .meta}

    1. Kopieer alle bestanden uit `opdracht-4` naar `opdracht-5`.
    2. Zet onder je lijstjes een link naar een site die je vaak gebruikt.
    3. Zoek een foto, van jezelf of van een hobby, en zet hem in de map `opdracht-5`.
    4. Laat de foto op je pagina zien met `<img>`.
    5. Geef de foto een alt-tekst die zegt wat erop staat.
    6. Klik in je browser op je link. Kom je op de goede site?

    ??? hint "Codehint (niet het antwoord)"
        ```html
        <a href="https://...">Tekst om op te klikken</a>

        <img src="logo.png" alt="...">
        ```

    !!! klaar "Je bent klaar als:"
        Je link opent de goede site en je foto staat op je pagina. Typ je de bestandsnaam van je foto even fout, dan zie je je alt-tekst.

=== blok-6 | CSS koppelen
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **style sheet** | opmaakblad | Je CSS-bestand, bijvoorbeeld `style.css`. |
    | **rule** | regel met opmaak | Een selector met alles wat erachter tussen `{ }` staat. |
    | **selector** | aanwijzer | Wat je aanpast, zoals `h1`. |
    | **property** | eigenschap | Wat je verandert, zoals `color`. |
    | **value** | waarde | Wat je invult bij de property, zoals `blue`. |
    | **declaration** | opdracht in CSS | Een property met een value, zoals `color: blue;`. |

## Wat is CSS eigenlijk?

HTML zegt **wat** er staat. CSS zegt **hoe** het eruitziet.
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

1. **De HTML is precies hetzelfde.** Links en rechts staat dezelfde code. Alleen de styling is toegevoegd.
2. **CSS betekent Cascading Style Sheets.** Style sheet betekent letterlijk: opmaakblad.
3. **Zonder CSS kiest de browser zelf.** Dan krijg je zwarte tekst op een witte achtergrond, in een standaard font.

## Zo maak en koppel je je CSS

Je CSS komt in een apart bestand naast je HTML.
{: .sub}

1. **Maak het bestand.** `style.css` hoort in dezelfde opdrachtmap als je `index.html`.
2. **Koppel het aan je HTML.** De link-tag zet je in de `<head>` van `index.html`.
3. **Schrijf je rules.** Zo ziet een rule eruit: `h1 { color: blue; }`

style.css
{: .bestandsnaam}

```css
/* style.css */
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
| selector | `h1` | Welk deel van je pagina pas je aan? |
| property | `color` | Wat van dat deel verander je? |
| value | `blue` | Hoe moet het worden? |
| declaration | `color: blue;` | De property en de value samen. |

!!! onthoud "De vorm van elke rule"
    Tussen property en value staat een dubbele punt. Elke declaration sluit je af met een puntkomma.

??? check "Check: CSS koppelen"
    **1. Je koppelt je CSS-bestand aan je HTML met `<link rel="stylesheet" href="style.css">`. In welk deel van je HTML zet je die regel?**

    - A. In de `<body>`
    - B. In de `<head>`
    - C. Onderaan
    - D. In `style.css`

    **2. Welke declaration (een property met een value) is goed geschreven?**

    - A. `color = blue;`
    - B. `color: blue;`
    - C. `color blue`
    - D. `{color blue}`

    ??? antwoord "Bekijk de antwoorden"
        **1. B – in de `<head>`.** De browser leest eerst de `<head>`. Zo weet hij meteen welke styling hij moet gebruiken.

        **2. B – `color: blue;`** Een dubbele punt tussen property en value, en een puntkomma erachter.

!!! opdracht "6. Je eerste kleur op de pagina"
    Ongeveer 5 minuten · Je werkt in: `opdracht-6`
    {: .meta}

    1. Kopieer alle bestanden uit `opdracht-5` naar `opdracht-6`: je `index.html` en je foto.
    2. Maak in `opdracht-6` een tweede bestand: `style.css`.
    3. Zet de link-tag in de `<head>` van `index.html`.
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
    | **class** | klasse, groepsnaam | Een naam die je aan elementen geeft, zodat je ze in CSS kunt aanwijzen. Je mag dezelfde class bij meer elementen gebruiken. |

## Wie krijgt de styling?

Met een selector wijs je aan wat je wilt aanpassen. Je kent er nu twee.
{: .sub}

| Soort | Zo schrijf je het | Wat pakt het? |
|---|---|---|
| Tagnaam | `p { }` (geen teken ervoor) | Alle `<p>` op je hele pagina. |
| Class | `.button { }` (punt ervoor) | Alles met `class="button"`. Je mag dezelfde class aan zoveel elementen geven als je wilt. |

!!! let-op "Let op: de punt staat alleen in je CSS"
    In je HTML schrijf je `class="button"`, zonder punt. In je CSS wordt dat `.button { }`.

## Allebei in één voorbeeld

Eerst de HTML, daaronder de CSS die erbij hoort.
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

```demo titel="Beide alinea's worden grijs, want `p` pakt ze allebei. De `<h1>` en de link hebben elk hun eigen class."
<style>.heading{color:navy}p{color:gray}.button{color:red}</style>
<h1 class="heading">Sam</h1><p>Ik woon in Utrecht.</p><p>Ik game graag.</p><a href="#" class="button">Mail</a>
```

!!! tip "Er komt er later nog één bij"
    Naast de tagnaam en de class bestaat er ook nog een `id`. Die leer je in module 2. Voor module 1 heb je genoeg aan deze twee.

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
        **1. B – `.button`.** Een class herken je in CSS aan de punt ervoor. Zonder punt zoekt de browser naar een tag.

        **2. B – in je CSS.** In je HTML staat `class="button"` zonder punt. In je CSS schrijf je `.button { }`. Die punt zegt tegen de browser: zoek naar een class.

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
        Je link en je heading hebben allebei hun eigen kleur, terwijl je alinea's onveranderd blijven.

=== blok-8 | Kleur en tekst
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **font** | lettertype | Hoe de letters eruitzien, bijvoorbeeld Arial. |
    | **background** | achtergrond | Het vlak achter de tekst, zoals bij `background-color`. |
    | **hex code** | hexcode, kleurcode | Een kleur als code, zoals `#2965F1`. |
    | **pixel** (px) | beeldpunt | Een puntje op je scherm. Je geeft er een maat mee aan. |

## Properties: kleur

Twee properties die je constant gebruikt.
{: .sub}

| Property | Wat doet het? | Voorbeeld |
|---|---|---|
| `color` | De kleur van de tekst zelf. | `h1 { color: white; }` |
| `background-color` | De kleur van het vlak erachter. | `h1 { background-color: navy; }` |

Een kleur opgeven kan op twee manieren:

1. **Met een naam:** red, blue, white, navy, lightblue, gray. Handig, maar er is maar een beperkt aantal namen.
2. **Met een hexcode:** een `#` met daarachter zes cijfers of letters (0 t/m 9 en A t/m F), bijvoorbeeld `#2965F1`. Hiermee kun je elke kleur maken die bestaat. In VS Code zie je een gekleurd vierkantje naast de code. Klik erop voor de kleurenkiezer.

```demo titel="Kleuren met een naam en met een hexcode. Onder: witte tekst op een navy achtergrond."
<style>.r{display:flex;gap:8px;margin-bottom:10px}.r div{color:#fff;padding:8px 12px;border-radius:6px;font-family:Consolas,monospace;font-size:13px}</style>
<div class="r"><div style="background:red">red</div><div style="background:navy">navy</div><div style="background:#2965F1">#2965F1</div><div style="background:#1E8E4E">#1E8E4E</div></div>
<h1 style="color:white;background-color:navy;margin:0;padding:8px 12px">Sam Jansen</h1>
```

## Properties: tekst

Hiermee bepaal je hoe je tekst eruitziet.
{: .sub}

| Property | Wat doet het? | Voorbeeld |
|---|---|---|
| `font-size` | Hoe groot de letters zijn. | `font-size: 20px;` |
| `font-family` | Welk font je gebruikt. | `font-family: Arial;` |
| `text-align` | Of de tekst links, in het midden of rechts staat. | `text-align: center;` |
| `text-decoration` | Hiermee haal je de streep onder een link weg. | `text-decoration: none;` |

```demo titel="Wat de vier tekst-properties doen"
<p style="font-size:22px;margin:4px 0">font-size: 22px</p>
<p style="font-family:Georgia;margin:4px 0">font-family: Georgia</p>
<p style="text-align:center;margin:4px 0;background:#f6f7fc">text-align: center</p>
<a href="#" style="text-decoration:none">text-decoration: none (geen streep)</a>
```

!!! tip "Wat is `px`?"
    px staat voor pixels: de puntjes waaruit je scherm bestaat. `font-size: 20px` betekent dus letters van twintig puntjes hoog.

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
    3. Geef `.heading` een achtergrondkleur, witte tekst en tekst in het midden.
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
        Je pagina heeft een eigen font, een gekleurde balk bovenaan en je link ziet er niet meer uit als gewone linktekst.

=== blok-9 | Box model
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **box model** | doosmodel | De lagen om de inhoud van elk element: `padding`, `border` en `margin`. |
    | **box** | doos, vak | Elk element op je pagina is een rechthoek. Zo'n rechthoek heet een box. |
    | **padding** | opvulling | De ruimte binnen de rand, om de inhoud heen. |
    | **border** | rand | De lijn om een element heen. |
    | **margin** | marge | De ruimte buiten de rand, tussen een element en de elementen ernaast. |
    | **DevTools** (developer tools) | gereedschap voor ontwikkelaars | Het venster in je browser waarin je ziet hoe een pagina gemaakt is. Je opent het met F12. |

## Ruimte maken: het box model

Elk element is een box: een rechthoek. Om de inhoud heen zitten drie lagen: `padding`, `border` en `margin`.
{: .sub}

| Laag | Wat is het? |
|---|---|
| `padding` | Ruimte **binnen** de rand. Je knop wordt er groter van, want er komt meer ruimte om de tekst. |
| `border` | De **lijn** om het element heen. Die zit tussen de `padding` en de `margin`. Verderop lees je hoe je hem maakt. |
| `margin` | Ruimte **buiten** de rand, tussen dit element en de buren. |

```demo titel="Van binnen naar buiten: tekst (blauw), `padding` (groen), `border` (zwart), `margin` (oranje). Dezelfde kleuren zie je in je browser bij F12 > Computed."
<style>.m{background:#f9cc9d;padding:16px;display:inline-block}.b{border:4px solid #1B1F3B}.p{background:#c3d08b;padding:16px}.t{background:#8cb6c0;padding:6px 14px}</style>
<div class="m"><div class="b"><div class="p"><div class="t">jouw tekst</div></div></div></div>
```

!!! onthoud "Ezelsbruggetje"
    Padding is de vulling in je jas. Margin is de afstand tot degene die naast je staat.

## Hoeveel values schrijf je op?

Bij `padding` en `margin` mag je één, twee of vier getallen geven.
{: .sub}

| Zo schrijf je het | Wat gebeurt er? |
|---|---|
| `padding: 20px;` | Eén getal: alle vier de kanten krijgen 20 pixels ruimte. |
| `padding: 12px 24px;` | Twee getallen: het eerste is boven én onder, het tweede links én rechts. |
| `padding: 10px 20px 30px 40px;` | Vier getallen: met de klok mee. Boven, rechts, onder, links. |

```demo titel="Dezelfde knop met drie verschillende paddings"
<style>a{display:inline-block;background:#2965F1;color:#fff;text-decoration:none;border-radius:8px;margin-right:10px}</style>
<a style="padding:20px">padding: 20px</a><a style="padding:12px 24px">padding: 12px 24px</a><a style="padding:10px 20px 30px 40px">10px 20px 30px 40px</a>
```

`margin` werkt precies hetzelfde: ook daar schrijf je één, twee of vier getallen.

### De rand en ronde hoeken

```css
border: 2px solid black;
border-radius: 8px;
```

Achter `border:` schrijf je drie dingen, met een spatie ertussen. In `border: 2px solid black;` betekent dat:

| Wat? | In het voorbeeld | Wat betekent het? |
|---|---|---|
| Dikte | `2px` | Hoe dik de lijn is, in pixels. Hoe hoger het getal, hoe dikker. |
| Soort | `solid` | Hoe de lijn eruitziet. `solid` is een doorgetrokken lijn, `dashed` zijn streepjes en `dotted` zijn puntjes. |
| Kleur | `black` | De kleur van de lijn. Een naam zoals `black` of een kleurcode zoals `#2965F1`. |

```demo titel="Drie soorten rand: `solid`, `dashed` en `dotted`"
<style>div{display:inline-block;padding:10px 16px;margin-right:10px}</style>
<div style="border:3px solid #1B1F3B">3px solid</div><div style="border:3px dashed #2965F1">3px dashed</div><div style="border:3px dotted #E4572E">3px dotted</div>
```

Met `border-radius` maak je de hoeken rond. Het getal zegt hoe rond: `8px` is een beetje rond, `30px` veel.

## Een link als knop: `display: inline-block`

Maak je van een link een knop, dan moet je op één ding letten.
{: .sub}

1. **Een link staat in de regel.** Een `<a>` staat in je pagina net als een woord in een zin. Hij is geen los vak.
2. **Daardoor werkt niet alles.** `margin` aan de boven- en onderkant doet dan niets. `padding` aan de boven- en onderkant schuift over de tekst erboven en eronder heen.
3. **`display: inline-block` lost het op.** Je link blijft in de regel staan, maar gedraagt zich als een los vak. Nu werken `padding` en `margin` aan alle vier de kanten.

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
        **1. B – `padding`.** Padding zit tussen de rand en je tekst. De ruimte buiten de rand heet `margin`.

        **2. B – links en rechts.** Bij twee getallen is het eerste boven en onder, het tweede links en rechts.

## Kijken in de browser: de DevTools

In je browser zit een extra venster waarin je kunt zien hoe de browser jouw pagina opbouwt. Dat venster heet de DevTools.
{: .sub}

Je hoeft de DevTools nu nog niet te snappen. In deze opdracht gebruik je ze alleen om te **kijken**. Zo werkt het:

1. **Open je pagina in je browser.** Bijvoorbeeld met Live Server.
2. **Druk op F12.** Er opent een venster vol code, rechts of onderaan je scherm. Dat zijn de DevTools. Je kunt ook rechtsklikken op je pagina en *Inspecteren* kiezen.
3. **Kijk naar de linkerkant.** Bovenaan staat het tabblad *Elements*. Daaronder zie je de HTML van je pagina.
4. **Klik op het pijltje.** Linksboven in de DevTools staat een icoontje van een pijltje in een vierkantje. Klik erop en klik daarna op iets op je pagina, bijvoorbeeld je knop. Dat element wordt nu blauw gemarkeerd.
5. **Kijk naar de rechterkant.** Daar staan tabbladen: *Styles*, *Computed*, *Layout* en meer. Klik op *Computed*.
6. **Bovenaan bij Computed staat een tekening.** Dat is het box model van het element dat je aanklikte, met de getallen erbij.

```demo titel="Zo ziet de tekening bij Computed eruit voor je knop (`padding: 12px 24px`, `margin: 20px`)"
<style>.bx{font:12px Arial,sans-serif;color:#1B1F3B;position:relative;text-align:center;padding:4px 30px;display:block}.bx>.l{position:absolute;left:6px;top:3px}.bx>.t{display:block;margin-bottom:3px}.bx>.o{display:block;margin-top:3px}.bx>.zij{display:flex;align-items:center;gap:10px}.bx>.zij>.bx{flex:1}.mar{background:#f9cc9d;border:1px dashed #333;max-width:420px}.brd{background:#fddd9b;border:2px solid #1B1F3B}.pad{background:#c3d08b;border:1px dashed #333}.cnt{background:#8cb6c0;border:1px solid #555;padding:8px;flex:1}</style>
<div class="bx mar"><span class="l">margin</span><span class="t">20</span><div class="zij"><span>20</span><div class="bx brd"><span class="l">border</span><span class="t">0</span><div class="zij"><span>0</span><div class="bx pad"><span class="l">padding</span><span class="t">12</span><div class="zij"><span>24</span><div class="cnt">je knop</div><span>24</span></div><span class="o">12</span></div><span>0</span></div><span class="o">0</span></div><span>20</span></div><span class="o">20</span></div>
```

!!! let-op "Zie je geen Computed?"
    Is het venster smal? Dan staan sommige tabbladen verstopt. Klik op het dubbele pijltje **»** naast de tabbladen en kies daar *Computed*. Staat er bovenaan een melding dat de DevTools ook in het Nederlands kunnen? Die mag je wegklikken met het kruisje.

!!! tip "Je kunt niets kapotmaken"
    Wat je in de DevTools doet, verandert niets aan je bestanden. Sluit je het venster met F12, dan is alles weer zoals het was.

!!! opdracht "9. Maak je knop af en kijk in de browser"
    Ongeveer 15 minuten · Je werkt in: `opdracht-9`
    {: .meta}

    1. Kopieer alle bestanden uit `opdracht-8` naar `opdracht-9`.
    2. Geef `.button` `display: inline-block` en een `padding` van `12px 24px`.
    3. Geef `.button` een `border-radius` van `8px` en een `margin` van `20px`.
    4. Open je pagina in je browser en druk op F12. De DevTools openen. (Gebeurt er niets? Probeer Fn + F12.)
    5. Klik linksboven in de DevTools op het pijltje-icoon en klik daarna op je knop.
    6. Klik rechts op het tabblad Computed. **Je hoeft hier niets te veranderen.** Je kijkt alleen, zodat je weet waar het staat.
    7. Zoek bovenaan de gekleurde tekening. Staat bij `margin` overal 20? Staat bij `padding` boven en onder 12 en links en rechts 24?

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
        Je knop heeft ronde hoeken en ruimte eromheen. En je kunt in de tekening bij Computed aanwijzen waar de `margin` (oranje) en de `padding` (groen) van je knop staan.

=== eindopdracht | Eindopdracht
!!! opdracht eind "Maak je profielpagina af"
    Je werkt in je map `eindopdracht`, met `index.html` en `style.css`.
    {: .meta}

    **Op je pagina staat:**

    - Map `eindopdracht` met `index.html`, `style.css` en je foto
    - De complete boilerplate met `<head>` en `<body>`
    - Een `<h1>` met je naam en een eigen class
    - Twee alinea's over jezelf
    - Een lijstje met drie hobby's
    - Een foto met alt-tekst
    - Een link als knop met een class
    - Minstens één element met een `border` en een `border-radius`, en minstens drie verschillende kleuren
    {: .checklist}

    !!! klaar "Je bent klaar als:"
        Alles uit de lijst hierboven staat op je pagina. Je opent `index.html` met Live Server en je ziet je naam, je twee alinea's, je lijstje en je foto. Klik je op je knop, dan opent de goede pagina.

    !!! tip "Bonus (niet verplicht)"
        Maak je foto rond met `border-radius: 50%` en geef je pagina een tweede kleur.

Alles wat je nodig hebt, heb je in de mini-opdrachten al een keer gemaakt. Kijk gerust terug in je eigen mappen.

## Inleveren

Zip de hele map `module1-jouwnaam`, met `opdracht-1` tot en met `opdracht-9` en de map `eindopdracht` erin. Noem de zip `module1-jouwnaam.zip`.

**Checklist: vink af voordat je inlevert**

- Map `module1-jouwnaam` met `opdracht-1` tot en met `opdracht-9`
- Map `eindopdracht` met `index.html` en `style.css`
- Je foto staat in dezelfde map als je HTML
- Alle namen met kleine letters: `index.html`, `style.css`
- Alles opgeslagen met Ctrl + S
- De pagina opent goed met Live Server
{: .checklist}

!!! tip "Zo maak je een zip"
    Rechtsklik op de map `module1-jouwnaam` en kies **Comprimeren naar > ZIP-bestand**. Op oudere Windows: **Kopiëren naar > Gecomprimeerde map**.

!!! tip "Werk je thuis?"
    Je hebt alleen VS Code en een browser nodig, zoals Chrome of Edge. Kom je er niet uit, schrijf je vraag op en neem hem mee naar de les.

Twijfel je of iets af is? Kijk bij **Je bent klaar als** bij die opdracht.

=== werkt-het-niet | Debugging: werkt het niet?
!!! vakterm "Nieuwe vakterm"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **debugging** | fouten zoeken en oplossen | Uitzoeken waarom je code niet werkt en de fout oplossen. |

Werkt je pagina niet zoals je wilt? Dan ga je debuggen: je zoekt de fout en lost hem op. Bijna altijd komt het door een van deze zes fouten.
{: .sub}

1. **Heb je opgeslagen?** Ctrl + S. Zonder opslaan verandert er niets in de browser.
2. **Klopt de bestandsnaam?** `style.css` met kleine letters en zonder spaties. Op een echte website online is `Style.CSS` (met hoofdletters) een ander bestand dan `style.css`. Op je eigen laptop werkt het soms toch, maar zet je je site later online, dan gaat het mis. Gebruik daarom altijd kleine letters.
3. **Staan de bestanden in dezelfde map?** `index.html`, `style.css` en je foto horen in dezelfde opdrachtmap.
4. **Is de closing tag er?** Kijk of elke `<tag>` ook een `</tag>` heeft.
5. **Puntkomma vergeten in je CSS?** Zet achter elke value een puntkomma, bijvoorbeeld `color: blue;`. Achter een selector zoals `h1 {` komt geen puntkomma.
6. **Zie je je foto niet, maar alleen je alt-tekst?** Windows verbergt vaak het laatste stukje van een bestandsnaam: de extensie, zoals `.jpg` of `.png`. Je foto heet dan misschien `foto.jpeg`, `foto.png` of zelfs `foto.jpg.jpg`, terwijl je in je HTML `foto.jpg` hebt getypt. Zet de extensies aan in de Verkenner: in Windows 11 bij **Weergave > Weergeven > Bestandsnaamextensies**, in Windows 10 bij het tabblad **Beeld** en dan **Bestandsnaamextensies**. Dan zie je hoe je bestand echt heet.

!!! tip "Nog steeds niet?"
    Vraag eerst een klasgenoot, daarna je docent. Werk je zelfstandig? Kijk bij de naslag.

=== naslag | Naslag
## HTML

Alles van module 1 op een rij. Kijk hier eerst als je iets kwijt bent.
{: .sub}

De tags die je nu kent
{: .bestandsnaam}

```html
<h1>Grote heading</h1>
<h2>Kleinere heading</h2>
<p>Een alinea tekst</p>
<ul>
  <li>Regel met bolletje</li>
</ul>
<a href="https://nu.nl">Kliktekst</a>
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
    Openen en sluiten hoort bij elkaar: `<p> ... </p>`. Een paar tags sluit je niet, want ze hebben geen closing tag: `<img>`, `<link>` en `<meta>`. Typ de boilerplate met ! en dan Tab.

## CSS

Properties die je kent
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

!!! onthoud "De vorm van elke rule"
    `selector { property: value; }` Een dubbele punt tussen property en value, en een puntkomma erachter.

!!! tip "Koppelen aan je HTML"
    Zet `<link rel="stylesheet" href="style.css">` in de `<head>`, en houd beide bestanden in dezelfde map.

=== vaktermen | Vaktermen
Leer vooral de Engelse vakterm. De vertaling helpt je om hem te begrijpen, maar in het werk gebruik je de vakterm.
{: .sub}

!!! vakterm "De belangrijkste vaktermen van module 1"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **HTML** (HyperText Markup Language) | opmaaktaal voor webpagina's | De code die zegt wat er op je pagina staat. |
    | **CSS** (Cascading Style Sheets) | opmaakbladen | De code die zegt hoe je pagina eruitziet. |
    | **styling** | opmaak, vormgeving | Hoe je pagina eruitziet, bijvoorbeeld de kleuren en de ruimte. Dat maak je met CSS. |
    | **tag** | label | Een stukje HTML tussen `<` en `>`, zoals `<h1>`. |
    | **element** | onderdeel | Een opening tag, de inhoud en een closing tag samen. |
    | **heading** (&lt;h1&gt; tot en met &lt;h6&gt;) | kop, titel | Een titel boven je pagina of boven een stukje tekst. |
    | **head** | hoofd | Het deel met informatie over de pagina. De bezoeker ziet dit niet. |
    | **body** | lichaam | Het deel met alles wat de bezoeker wel ziet. |
    | **attribute** | kenmerk, extra informatie | Extra informatie in een opening tag, zoals `href` of `src`. |
    | **link** (&lt;a&gt;) | koppeling | Een tekst of knop waarmee je naar een andere pagina gaat. |
    | **image** (&lt;img&gt;) | afbeelding, plaatje | Een foto of tekening op je pagina. |
    | **rule** | regel met opmaak | Een selector met alles wat erachter tussen `{ }` staat. |
    | **selector** | aanwijzer | Wat je aanpast, zoals `h1`. |
    | **property** | eigenschap | Wat je verandert, zoals `color`. |
    | **value** | waarde | Wat je invult bij de property, zoals `blue`. |
    | **class** | klasse, groepsnaam | Een naam die je aan elementen geeft, zodat je ze in CSS kunt aanwijzen. Je mag dezelfde class bij meer elementen gebruiken. |
    | **font** | lettertype | Hoe de letters eruitzien, bijvoorbeeld Arial. |
    | **box model** | doosmodel | De lagen om de inhoud van elk element: `padding`, `border` en `margin`. |
    | **padding** | opvulling | De ruimte binnen de rand, om de inhoud heen. |
    | **border** | rand | De lijn om een element heen. |
    | **margin** | marge | De ruimte buiten de rand, tussen een element en de elementen ernaast. |
    | **debugging** | fouten zoeken en oplossen | Uitzoeken waarom je code niet werkt en de fout oplossen. |

## Andere vaktermen in deze module

Deze termen kom je in module 1 ook tegen. Je hoeft ze niet uit je hoofd te leren, maar je kunt ze hier opzoeken.
{: .sub}

| Vakterm | Vertaling | Uitleg |
|---|---|---|
| **browser** | webbrowser | Het programma dat je code leest en je pagina laat zien, zoals Chrome of Edge. |
| **extension** | uitbreiding | Een extra onderdeel dat je aan VS Code toevoegt, zoals Live Server. |
| **file** | bestand | Bijvoorbeeld `index.html`. In VS Code maak je er een met New File. |
| **folder** | map | Een plek waar je bestanden bewaart. In VS Code maak je er een met New Folder. |
| **opening tag** | openingslabel, begin | De tag waarmee een element begint, zoals `<h1>`. |
| **closing tag** | sluitlabel, einde | De tag waarmee een element eindigt, met een `/` erin, zoals `</h1>`. |
| **paragraph** (&lt;p&gt;) | alinea | Een stukje gewone tekst. |
| **boilerplate** | vaste basiscode | De standaardcode waarmee elke HTML-pagina begint. |
| **title** | titel | De tekst in het tabblad van je browser. |
| **unordered list** (&lt;ul&gt;) | lijst zonder volgorde | Een lijst met bolletjes. |
| **ordered list** (&lt;ol&gt;) | lijst met volgorde | Een lijst met nummers. |
| **list item** (&lt;li&gt;) | regel van de lijst | Eén onderdeel van een lijst. |
| **href** (hypertext reference) | adres van de link | Het attribute dat zegt waar een link naartoe gaat. |
| **src** (source) | bron | Het attribute dat zegt waar je image staat. |
| **alt** (alternative text) | vervangende tekst | Het attribute met een beschrijving van je image. |
| **style sheet** | opmaakblad | Je CSS-bestand, bijvoorbeeld `style.css`. |
| **declaration** | opdracht in CSS | Een property met een value, zoals `color: blue;`. |
| **background** | achtergrond | Het vlak achter de tekst, zoals bij `background-color`. |
| **hex code** | hexcode, kleurcode | Een kleur als code, zoals `#2965F1`. |
| **pixel** (px) | beeldpunt | Een puntje op je scherm. Je geeft er een maat mee aan. |
| **box** | doos, vak | Elk element op je pagina is een rechthoek. Zo'n rechthoek heet een box. |
| **DevTools** (developer tools) | gereedschap voor ontwikkelaars | Het venster in je browser waarin je ziet hoe een pagina gemaakt is. Je opent het met F12. |
| **save** | opslaan | Dat doe je met Ctrl + S. |
| **anchor** (&lt;a&gt;) | anker | De officiële naam van de tag voor een link. |
| **color** | kleur | De property voor de kleur van de tekst. |
| **size** | grootte | Komt voor in `font-size`: de grootte van de letters. |
| **align** | uitlijnen | Komt voor in `text-align`: tekst links, in het midden of rechts zetten. |
| **decoration** | versiering | Komt voor in `text-decoration`, zoals de streep onder een link. |
| **none** | geen | Een value waarmee je iets uitzet. |
| **radius** | straal | Komt voor in `border-radius`: hoe rond de hoeken zijn. |
| **solid** | doorgetrokken | Een soort `border`: een dichte lijn. |
