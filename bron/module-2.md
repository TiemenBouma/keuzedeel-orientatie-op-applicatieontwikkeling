---
nr: 2
titel: Van pagina naar site
kort: Je pagina wordt een echte website: drie pagina's met een navbar die naar elkaar linken.
tags: html <div> | html <nav> | html id="" | html src=""
---

=== start | Start
## Dit ga je maken

Aan het eind van deze module heb je een site van drie pagina's (Home, Hobby's en Contact) met een navbar.

| Wat zie je? | Hoe doe je dat? |
|---|---|
| Een navbar op elke pagina | HTML en CSS |
| Drie pagina's die naar elkaar linken | HTML |
| Cards met een heading en tekst | HTML en CSS |
| Je foto netjes in een eigen map | een path |

```demo titel="Zo kan je mini-site er aan het eind uitzien"
<style>body{background:#E8EAF6;padding:0}header{background:#1B1F3B;color:#fff;padding:12px 16px}header h1{margin:0;font-size:20px}nav{background:#1B1F3B;padding:6px 10px;border-top:1px solid #333a66}nav ul{list-style:none;padding:0;margin:0}nav li{display:inline-block}nav a{color:#fff;text-decoration:none;padding:6px 12px;font-size:14px}nav a.active{background:#E44D26}main{padding:12px 16px}.card{background:#fff;padding:10px 14px;border-radius:8px;margin-bottom:10px}.card h2{margin:0 0 4px;font-size:16px}.card p{margin:0;font-size:14px}footer{background:#1B1F3B;color:#fff;padding:8px 16px;font-size:13px}</style>
<header><h1>Sam Jansen</h1></header>
<nav><ul><li><a class="active" href="#">Home</a></li><li><a href="#">Hobby's</a></li><li><a href="#">Contact</a></li></ul></nav>
<main><div class="card"><h2>Mijn hobby's</h2><p>Gamen en fietsen</p></div><div class="card"><h2>Over mij</h2><p>Ik woon in Utrecht</p></div></main>
<footer>sam@mail.nl</footer>
```

## Dit kun je al

- **HTML:** `<h1>`, `<h2>`, `<p>`, `<ul>` met `<li>`, `<a>` met `href`, `<img>` met `src` en `alt`. En de boilerplate met `<head>` en `<body>`.
- **CSS:** `style.css` met `<link>` in de `<head>`. Een selector is waarmee je aanwijst wat je aanpast: `p { }` of `.card { }`.
- **Box model:** `padding` binnen de rand, `margin` erbuiten en `border` ertussen.

!!! tip "Iets kwijt?"
    De naslag van module 1 mag je er de hele tijd bij houden. Blok 1 herhaalt kort wat je in module 1 hebt geleerd.

## Zo werk je

In opdracht 1 maak je in Documenten de map `module2-jouwnaam`, met daarin de mappen `opdracht-1` tot en met `opdracht-8` en `eindopdracht`. Je mappen van module 1 laat je gewoon staan. Bij elke volgende opdracht kopieer je alle bestanden en mappen uit de vorige opdrachtmap naar de volgende, en werk je daarin verder.

| Blok | Onderwerp |
|---|---|
| 1 | Opfrissen en Prettier installeren |
| 2 | Groeperen met `<div>` |
| 3 | Semantic HTML |
| 4 | `id` en anchor links |
| 5 | Een tweede pagina |
| 6 | Paths |
| 7 | De navbar |
| 8 | Navbar stylen |

!!! let-op "Regel voor alle namen van mappen en bestanden"
    Gebruik alleen kleine letters en geen spaties. Wil je twee woorden? Zet er een streepje tussen: `mijn-foto.jpg`.

=== blok-1 | Opfrissen
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **indentation** | inspringing | Code naar rechts zetten met Tab, zodat je ziet welk element in welk ander element staat. |
    | **format** | netjes opmaken | Je code automatisch netjes rechtzetten. Dat doet Prettier. |

## Nieuw gereedschap: Prettier

Elke keer als je opslaat, zet deze extension je code netjes onder elkaar, met de goede indentation.
{: .sub}

1. **Open VS Code.** Kijk in de balk helemaal links.
2. **Klik op het blokjes-icoon.** Dat is Extensions. Sneltoets: Ctrl + Shift + X.
3. **Zoek op: Prettier.** Kies **Prettier - Code formatter** van Prettier.
4. **Controleer de naam en klik op Install.** Controleer eerst dat onder de naam `esbenp.prettier-vscode` staat. Klik dan op Install.
5. **Zet de instellingen erin.** Druk Ctrl + Shift + P, typ **settings json** en kies **Open User Settings (JSON)**. Zet de regels hieronder tussen de accolades `{ }`.

```json
{
  "editor.formatOnSave": true,
  "editor.defaultFormatter": "esbenp.prettier-vscode",
  "editor.formatOnPaste": true
}
```

!!! tip "Wat doet het?"
    Bij elke Ctrl + S zet Prettier je code netjes recht, met de goede indentation. Is de indentation na het opslaan vreemd? Dan ben je waarschijnlijk ergens vergeten een tag te sluiten. Handmatig rechtzetten: Shift + Alt + F.

!!! let-op "Staat er al iets in je settings?"
    Staan er al regels tussen de accolades `{ }`? Zet dan een komma achter de laatste regel en plak de drie nieuwe regels eronder. Er hoort maar één paar accolades `{ }` in het bestand.

## Waar waren we gebleven?

Elke pagina begint met dezelfde boilerplate.
{: .sub}

1. **Typ `!` en druk op Tab.** In een leeg bestand dat op `.html` eindigt. VS Code typt de boilerplate voor je.
2. **In de `<head>` zet je informatie.** De `<title>` voor het tabblad, en de koppeling naar je CSS. `style.css` staat in dezelfde map.
3. **In de `<body>` zet je de inhoud.** Alles wat de bezoeker moet zien staat tussen `<body>` en `</body>`.

```html
<!DOCTYPE html>
<html lang="nl">
<head>
  <meta charset="UTF-8">
  <title>Sam Jansen</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <h1>Sam Jansen</h1>
</body>
</html>
```

!!! let-op "Let op die link-tag"
    Zonder die regel in de `<head>` doet je `style.css` helemaal niets. Dit was in module 1 de fout die het vaakst gemaakt werd.

## Tags en classes, kort herhaald

index.html
{: .bestandsnaam}

```html
<h1 class="heading">Sam</h1>
<p>Ik woon in Utrecht.</p>
<ul>
  <li>Gamen</li>
</ul>
<a href="...">Mail mij</a>
```

style.css
{: .bestandsnaam}

```css
.heading {
  color: navy;
}
p {
  color: gray;
}
a { color: red; }
```

1. **De punt staat alleen in je CSS.** In je HTML schrijf je `class="heading"` zonder punt. In je CSS wordt dat `.heading { }`.
2. **Een tagnaam pakt alles.** `p { }` past elke alinea op je pagina aan. Een class gebruik je zo vaak als je wilt.

??? check "Check: opfrissen"
    **1. Welke regel koppelt je CSS aan je HTML?**

    - A. `<link rel="stylesheet" href="style.css">`
    - B. `<css src="style.css">`
    - C. `<style href="style.css">`
    - D. `<link css="style.css">`

    **2. In je HTML staat `class="card"`. Hoe schrijf je die selector in CSS?**

    - A. `card { }`
    - B. `.card { }`
    - C. `#card { }`
    - D. `class card { }`

    ??? antwoord "Bekijk de antwoorden"
        **1. A – `<link rel="stylesheet" href="style.css">`.** Die regel zet je in de `<head>`. `rel` zegt wat voor bestand het is, `href` zegt waar het staat.

        **2. B – `.card { }`.** Een class herken je in CSS aan de punt ervoor. Zonder punt zoekt de browser naar een tag die `card` heet, en die bestaat niet.

!!! opdracht "1. Zet je werkmap voor module 2 klaar"
    Ongeveer 10 minuten · Je werkt in: `opdracht-1`
    {: .meta}

    1. Maak in Documenten een map `module2-jouwnaam`. Maak daarin de mappen `opdracht-1` tot en met `opdracht-8` en de map `eindopdracht`.
    2. Open VS Code, kies File > Open Folder en kies `module2-jouwnaam`.
    3. Maak in `opdracht-1` een bestand `index.html`. Typ `!` en druk op Tab.
    4. Zet je naam in de `<title>`. Maak een `<h1>` en twee alinea's.
    5. Maak `style.css`, koppel hem in de `<head>` en geef de `<body>` een kleur.
    6. Open met Live Server en kijk of je kleur er staat.

    ??? hint "Codehint (niet het antwoord)"
        ```html
        <link rel="stylesheet" href="style.css">
        ```
        ```css
        body {
          background-color: #E8EAF6;
        }
        ```

    !!! klaar "Je bent klaar als:"
        Je pagina heeft een eigen achtergrondkleur en in het tabblad staat je naam. Lukt het niet uit je hoofd? De naslag van module 1 mag erbij. Probeer het daarna nog een keer zonder.

=== blok-2 | Groeperen met `<div>`
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **container** | houder, doos | Een element waar je andere elementen in zet, zoals een `<div>`. |
    | **card** | kaart | Een vak met informatie die bij elkaar hoort, bijvoorbeeld een heading met een stukje tekst. |
    | **nesting** | nesten | Een element in een ander element zetten. Je zegt dan: het element is genest. |
    | **div** (division) | deel, vak | De tag voor een container zonder eigen betekenis. |

## Een container om je elementen heen

Met een `<div>` zet je elementen bij elkaar die bij elkaar horen.
{: .sub}

1. **Een `<div>` is een container.** Dat is een element waar je andere elementen in zet. Een `<div>` heeft zelf geen betekenis en je ziet hem niet. Hij is er alleen om elementen te groeperen.
2. **Alles ertussen hoort bij elkaar.** De heading en de alinea zijn nu samen één vak op je pagina. Zo'n vak met informatie die bij elkaar hoort, heet een card.
3. **Geef hem een class.** Anders kun je hem niet aanwijzen in je CSS. Pas als je in `.card { }` bijvoorbeeld een achtergrondkleur zet, zie je de `<div>` op je pagina.

```html
<div class="card">
  <h2>Mijn hobby's</h2>
  <p>Ik game graag.</p>
</div>
<div class="card">
  <h2>Over mij</h2>
  <p>Ik woon in Utrecht.</p>
</div>
```

!!! tip "Waarom zou je dat doen?"
    Zodra je twee elementen samen een kleur wilt geven, of in module 4 naast elkaar wilt zetten, heb je een container nodig om ze in te zetten.

## Nesting: een element in een element

De `<div>` is hier de container. De andere elementen staan erin. Een element in een ander element zetten heet **nesting**.
{: .sub}

1. **Wat je als laatste opent, sluit je als eerste.** Dus `<div><p>Hoi</p></div>` en niet `<div><p>Hoi</div></p>`.
2. **Zorg voor goede indentation.** Alles wat binnen een tag staat, zet je met de Tab-toets één stap naar rechts. Snel rechtzetten: Shift + Alt + F.

```demo titel="De `<h2>` en de `<p>` staan in de code binnen de `<div>`, dus op de pagina ook"
<style>.div{border:3px solid #2965F1;padding:8px;border-radius:8px;position:relative}.l{font-family:Consolas,monospace;font-size:11px;font-weight:bold;color:#fff;padding:1px 6px;border-radius:4px;margin-right:6px}h2,p{margin:4px 0;padding:4px;border-radius:4px}h2{border:2px solid #E44D26;font-size:17px}p{border:2px solid #1E8E4E}</style>
<div class="div"><span class="l" style="background:#2965F1">div</span>
<h2><span class="l" style="background:#E44D26">h2</span>Mijn hobby's</h2>
<p><span class="l" style="background:#1E8E4E">p</span>Ik game graag.</p></div>
```

Zo maak je de container zichtbaar. Zonder CSS zie je een `<div>` niet.

```css
.card {
  background-color: #E8EAF6;
  padding: 20px;
  border-radius: 8px;
}
```

```demo titel="Twee cards met een achtergrond, `padding`, ronde hoeken en ruimte ertussen"
<style>body{background:#f6f7fc}.card{background:#fff;padding:20px;border-radius:8px;margin-bottom:12px}h2{margin:0 0 4px;font-size:18px}p{margin:0}</style>
<div class="card"><h2>Mijn hobby's</h2><p>Ik game graag.</p></div><div class="card"><h2>Over mij</h2><p>Ik woon in Utrecht.</p></div>
```

??? check "Check: groeperen met `<div>`"
    **1. Waarvoor gebruik je een `<div>`?**

    - A. Om tekst dik te maken
    - B. Om elementen te groeperen
    - C. Om een link te maken
    - D. Om je CSS te koppelen

    **2. Welke code is goed genest?**

    - A. `<div><p>Hoi</div></p>`
    - B. `<div><p>Hoi</p></div>`
    - C. `<p><div>Hoi</p></div>`
    - D. `<div><p>Hoi<div></p>`

    ??? antwoord "Bekijk de antwoorden"
        **1. B – om elementen te groeperen.** Een `<div>` doet uit zichzelf niets. Hij zet dingen bij elkaar, zodat je ze samen kunt stylen of verplaatsen.

        **2. B – `<div><p>Hoi</p></div>`.** De `<p>` is als laatste geopend, dus die sluit je als eerste. Bij de andere antwoorden lopen de tags door elkaar heen.

!!! opdracht "2. Maak je eerste card"
    Ongeveer 10 minuten · Je werkt in: `opdracht-2`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-1` naar `opdracht-2`.
    2. Zet een `<h2>` en een alinea samen in een `<div class="card">`.
    3. Geef `.card` in `style.css` een achtergrondkleur.
    4. Geef `.card` ook `padding: 20px` en `border-radius: 8px`.
    5. Maak eronder een tweede card met dezelfde class.
    6. Zet er ruimte tussen met `margin-bottom: 20px`.

    ??? hint "Codehint (niet het antwoord)"
        ```css
        h2 {
          background-color: #FFE0D6;
          padding: 10px;
          border-radius: 4px;
          margin-bottom: 10px;
        }
        ```

    !!! klaar "Je bent klaar als:"
        Je ziet twee gekleurde cards onder elkaar staan, met ruimte tussen de rand en de tekst, en ruimte tussen de cards.

=== blok-3 | Semantic HTML
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **semantic HTML** | HTML met betekenis | Tags waarvan de naam zegt wat erin staat, zoals `<header>` en `<nav>`. |
    | **header** | bovenkant | Het bovenste deel van je pagina. |
    | **nav** (navigation) | navigatie | Het deel met je menu. |
    | **main** | hoofddeel | Het deel waar het op je pagina om gaat. |
    | **footer** | onderkant, voettekst | Het onderste deel van je pagina. |
    | **section** | deel, sectie | Een stuk van je pagina met een eigen heading. |
    | **screen reader** | schermlezer | Een programma dat een pagina voorleest aan blinde bezoekers. |

## Divs met een naam

Deze vier tags werken net als een `<div>`, maar de naam zegt welk deel van de pagina het is.
{: .sub}

| Tag | Wat is het? | Wat staat erin? |
|---|---|---|
| `<header>` | De bovenkant | Meestal je naam of het logo van de site. |
| `<nav>` | Het menu | De links naar de andere pagina's van je site. |
| `<main>` | De hoofdinhoud | Waar het op deze pagina echt om gaat. Eén keer per pagina, net als `<h1>`. |
| `<footer>` | De onderkant | Contactgegevens, je mailadres, het jaartal. |

!!! tip "Waarom niet gewoon overal `<div>`?"
    Omdat je dan in je code sneller ziet welk deel van de pagina waar staat. Google leest je pagina ook beter. En blinde bezoekers gebruiken een screen reader die met deze tags meteen naar het menu of de hoofdinhoud kan springen. Dat heet **semantic HTML**: de tag zegt wat het is.

## Zo ziet je `<body>` er dan uit

Dezelfde inhoud als in opdracht 2, maar nu netjes verdeeld.
{: .sub}

```html
<body>
  <header>
    <h1>Sam Jansen</h1>
  </header>
  <nav>
    <a href="index.html">Home</a>
  </nav>
  <main>
    <section class="card">
      <h2>Mijn hobby's</h2>
    </section>
  </main>
  <footer>
    <p>sam@mail.nl</p>
  </footer>
</body>
```

```demo titel="Zo verdeelt semantic HTML je pagina"
<style>div{border:2px dashed;border-radius:6px;padding:6px 10px;margin-bottom:6px;font-family:Consolas,monospace;font-size:13px}</style>
<div style="border-color:#2965F1">header</div><div style="border-color:#E44D26">nav</div>
<div style="border-color:#1E8E4E;padding-bottom:30px">main<div style="border-color:#b8bddc;margin-top:6px">section class="card"</div></div>
<div style="border-color:#1B1F3B">footer</div>
```

1. **Alles zit nog steeds in de `<body>`.** Je verandert niets aan je tekst. Je zet er containers omheen.
2. **`<section>` is een stuk pagina.** Een deel met een eigen heading. Je mag er zoveel gebruiken als je wilt.
3. **In CSS gebruik je ze net als elke andere tag.** `header { }` en `footer { }` werken precies zoals `p { }` of `h1 { }`.

!!! let-op "Let op de volgorde"
    De browser tekent de tags van boven naar beneden. Zet je de `<footer>` bovenaan in je `<body>`, dan staat hij ook bovenaan op je pagina.

??? check "Check: semantic HTML"
    **1. Je maakt een menu met links naar de pagina's van je site. In welke tag zet je dat menu?**

    - A. `<navigatie>`
    - B. `<nav>`
    - C. `<navbar>`
    - D. `<header>`

    **2. Wat hoort er in `<main>`?**

    - A. De titel van het tabblad
    - B. De koppeling naar je CSS
    - C. De hoofdinhoud van de pagina
    - D. Alleen images

    ??? antwoord "Bekijk de antwoorden"
        **1. B – `<nav>`.** `<nav>` komt van navigatie. `<navigatie>` en `<navbar>` bestaan niet. `<header>` is de bovenkant van je pagina, en daar staat je `<nav>` vaak wel in.

        **2. C – de hoofdinhoud van de pagina.** De titel van het tabblad en de link naar je CSS staan in de `<head>`. Die zie je niet op de pagina zelf.

!!! opdracht "3. Verdeel je pagina met semantic HTML"
    Ongeveer 10 minuten · Je werkt in: `opdracht-3`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-2` naar `opdracht-3`.
    2. Zet je `<h1>` in een `<header>`.
    3. Zet je cards samen in een `<main>`.
    4. Maak onderaan een `<footer>` met je mailadres erin.
    5. Geef `header` en `footer` in `style.css` een achtergrondkleur en `padding`.
    6. Controleer of de indentation goed is: Shift + Alt + F.

    ??? hint "Codehint (niet het antwoord)"
        ```css
        header {
          background-color: ...;
          padding: ...;
        }
        ```

    !!! klaar "Je bent klaar als:"
        Bovenaan je pagina staat een gekleurde balk met je naam, onderaan een balk met je mailadres, en je cards staan ertussen.

=== blok-4 | `id` en anchor links
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **id** (identifier) | uniek kenmerk | Een naam voor precies één element. Elk `id` mag maar één keer op een pagina staan. |
    | **anchor link** | ankerlink | Een link die naar een plek op dezelfde pagina springt. |

## `id`: elke naam maar één keer per pagina

Naast de class is er nog een manier om iets aan te wijzen: het **`id`**.
{: .sub}

| | class | id |
|---|---|---|
| Teken in CSS | punt: `.card` | hekje: `#contact` |
| Hoe vaak? | Zo vaak je wilt | Elk `id` maar één keer per pagina |
| Gebruik je voor | Styling van alles wat vaker terugkomt: cards, knoppen, headings. Dat is verreweg het meest. | Precies één plek op de pagina aanwijzen. Vooral handig om ergens naartoe te springen. |

HTML
{: .bestandsnaam}

```html
<div class="card">...</div>
<div class="card">...</div>
<footer id="contact">...</footer>
```

CSS
{: .bestandsnaam}

```css
.card {
  padding: 20px;
}
#contact {
  background-color: navy;
}
```

## Springen naar een plek op je pagina

Een link met een hekje gaat niet naar een andere pagina, maar naar een plek op dezelfde pagina. Zo'n link heet een **anchor link**.
{: .sub}

1. **Geef het doel een `id`.** Bijvoorbeeld je `<footer>`: `<footer id="contact">`. De naam verzin je zelf.
2. **Verwijs ernaar met een hekje.** In de link schrijf je `href="#contact"`. Dat hekje zegt: blijf op deze pagina.
3. **In `id="..."` zelf schrijf je geen hekje.** In de HTML: `id="contact"`. In de link en in je CSS: `#contact`. Net als bij de punt van een class.

```html
<header>
  <a href="#contact">Mail mij</a>
</header>

<footer id="contact">
  <p>sam@mail.nl</p>
</footer>
```

!!! tip "Zie je niks gebeuren?"
    Springen kan alleen als je pagina langer is dan je scherm. Zet er tijdelijk wat extra alinea's in en probeer het opnieuw.

??? check "Check: `id` en anchor links"
    **1. Hoe schrijf je in CSS een rule voor `id="contact"`?**

    - A. `.contact { }`
    - B. `#contact { }`
    - C. `contact { }`
    - D. `id=contact { }`

    **2. Op je pagina staat de link `<a href="#contact">Contact</a>`. Wat gebeurt er als je erop klikt?**

    - A. Opent een nieuwe pagina
    - B. Springt naar het element met dat id
    - C. Maakt de tekst blauw
    - D. Koppelt je CSS

    ??? antwoord "Bekijk de antwoorden"
        **1. B – `#contact { }`.** Een `id` herken je in CSS aan het hekje. Met een punt zoekt de browser naar een class, en die heet hier anders.

        **2. B – springt naar het element met dat `id`.** Een `href` zonder hekje gaat naar een ander bestand. Met een hekje blijf je op dezelfde pagina en scrollt de browser erheen.

!!! opdracht "4. Maak een link die naar je footer springt"
    Ongeveer 10 minuten · Je werkt in: `opdracht-4`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-3` naar `opdracht-4`.
    2. Geef je `<footer>` het `id` `contact`.
    3. Zet in je `<header>` een link: `<a href="#contact">Mail mij</a>`.
    4. Maak in `style.css` een rule `#contact` met een eigen achtergrondkleur.
    5. Maak je pagina langer met een paar extra alinea's.
    6. Klik op de link en kijk of de pagina naar beneden springt.

    ??? hint "Codehint (niet het antwoord)"
        ```html
        <a href="#hobbys">Naar mijn hobby's</a>

        <section id="hobbys">
          ...
        </section>
        ```
        ```css
        #hobbys { padding: 30px; }
        ```

    !!! klaar "Je bent klaar als:"
        Je klikt bovenaan op Mail mij en je komt onderaan bij je `<footer>` uit. Gebeurt er niets? Dan past je hele pagina nog op één scherm.

=== blok-5 | Een tweede pagina
!!! vakterm "Nieuwe vakterm"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **homepage** | startpagina | De eerste pagina van je site. Dat is `index.html`. |

## Een site is meer dan één bestand

Elke pagina van je site is een eigen `.html`-bestand.
{: .sub}

```text
opdracht-5/
   index.html
   hobbys.html
   contact.html
   style.css
```

1. **`index.html` is je homepage.** Die naam is geen toeval: een browser opent `index.html` automatisch als eerste.
2. **Elke pagina een eigen naam:** `hobbys.html`, `contact.html`. Allemaal in dezelfde map als je `index.html`.
3. **Kleine letters, geen spaties.** Gebruik een streepje: `mijn-hobbys.html`. Geen accenten, geen hoofdletters en geen tekens als ' of &.

!!! tip "Waarom geen spaties?"
    In een webadres mag geen spatie staan. De browser maakt van `mijn hobbys.html` dan `mijn%20hobbys.html`, en daardoor werken links naar die pagina vaak niet.

## Linken en één `style.css`

Een link naar een pagina van je eigen site is korter dan een link naar een andere website.
{: .sub}

Linken naar je eigen pagina, en naar een andere website
{: .bestandsnaam}

```html
<a href="hobbys.html">Mijn hobby's</a>
<a href="https://nu.nl">Het nieuws</a>
```

In de `<head>` van élke pagina
{: .bestandsnaam}

```html
<head>
  <meta charset="UTF-8">
  <title>Hobby's</title>
  <link rel="stylesheet" href="style.css">
</head>
```

1. **Eigen bestand? Alleen de naam.** Staat het bestand in dezelfde map, dan is de bestandsnaam genoeg. Geen `https://` en geen `www` ervoor.
2. **Wij werken met één `style.css`.** In deze cursus koppel je één CSS-bestand aan al je pagina's. Verander je een kleur, dan verandert hij meteen op alle pagina's. Het is geen wet: bij een grote site, of als één pagina een heel eigen styling krijgt, kun je ook meerdere CSS-bestanden maken.

??? check "Check: een tweede pagina"
    **1. Hoe link je naar `hobbys.html` in dezelfde map?**

    - A. `href="www.hobbys.html"`
    - B. `href="hobbys.html"`
    - C. `src="hobbys.html"`
    - D. `href="#hobbys"`

    **2. Hoeveel `style.css`-bestanden heb je nodig voor drie pagina's?**

    - A. Drie, één per pagina
    - B. Eén, gekoppeld in elke `<head>`
    - C. Geen enkele
    - D. Eén per map

    ??? antwoord "Bekijk de antwoorden"
        **1. B – `href="hobbys.html"`.** Voor een bestand in dezelfde map is de naam genoeg. `src` gebruik je bij een image, niet bij een link. Met een hekje blijf je op dezelfde pagina.

        **2. B – één, gekoppeld in elke `<head>`.** Je maakt één `style.css` en zet in elke pagina dezelfde link-tag in de `<head>`. Zo zien al je pagina's er hetzelfde uit.

!!! opdracht "5. Maak je tweede pagina"
    Ongeveer 10 minuten · Je werkt in: `opdracht-5`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-4` naar `opdracht-5`.
    2. Maak een nieuw bestand `hobbys.html`. Typ `!` en druk op Tab.
    3. Koppel `style.css` in de `<head>` van `hobbys.html`.
    4. Zet op `hobbys.html` een `<h1>` en je lijstje met drie hobby's.
    5. Zet op `index.html` een link naar `hobbys.html`.
    6. Zet op `hobbys.html` een link terug naar `index.html`.

    ??? hint "Codehint (niet het antwoord)"
        ```html
        <a href="over-mij.html">Over mij</a>
        ```

    !!! klaar "Je bent klaar als:"
        Je klikt heen en weer tussen je twee pagina's, en ze hebben allebei dezelfde achtergrondkleur. Is de tweede pagina wit? Dan mist de link-tag in de `<head>`.

=== blok-6 | Paths
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **path** | pad, route | De route naar een bestand, zoals `images/foto.jpg`. |
    | **subfolder** | submap | Een map in een andere map, zoals `images`. |

## Waar staat dat bestand?

Een **path** is de route van je HTML-bestand naar het bestand dat je zoekt.
{: .sub}

```text
opdracht-6/
   index.html
   hobbys.html
   style.css
   images/
      foto.jpg
      logo.png
   extra/
      oud.html
```

| Locatie van bestand | Zo schrijf je het path | Uitleg |
|---|---|---|
| In dezelfde map | In `index.html`: `href="style.css"` | Alleen de naam, want `style.css` staat ernaast. |
| Een map naar beneden | In `index.html`: `src="images/foto.jpg"` | Eerst de mapnaam, dan een schuine streep, dan het bestand. |
| Een map naar boven | In `oud.html`: `src="../images/logo.png"` | Twee puntjes en een streep: ga één map omhoog. `oud.html` staat in de map `extra`. Met `../` ga je terug naar `opdracht-6`, en daarna de map `images` in. Die heb je pas nodig als je bestanden in verschillende mappen staan. |

!!! let-op "Let op de richting"
    Het is een schuine streep vooruit: `/` en niet `\`. Op je toetsenbord zit die naast de rechter Shift.

## Waarom je image niet laadt

Er zijn zes bekende oorzaken. Meestal zie je dan hetzelfde: in plaats van je foto staat alleen je alt-tekst.
{: .sub}

| # | Oorzaak | Oplossing |
|---|---|---|
| 1 | Een hoofdletter te veel | Online is `Foto.JPG` iets anders dan `foto.jpg`. Op je eigen laptop werkt het soms toch, maar zet je je site online, dan gaat het mis. Gebruik altijd kleine letters. |
| 2 | Een spatie in de naam | `mijn foto.jpg` werkt niet. Maak er `mijn-foto.jpg` van. |
| 3 | De map vergeten | `src="foto.jpg"` terwijl hij in `images` staat. Het moet `images/foto.jpg` zijn. |
| 4 | De streep de verkeerde kant op | `images\foto.jpg` werkt niet. Het is `images/foto.jpg`. |
| 5 | Het bestand staat er niet | Hij staat nog in je map Downloads. Sleep hem eerst naar je opdrachtmap. |
| 6 | De extensie klopt niet: je foto heet bijvoorbeeld `foto.png` of `foto.jpeg` en niet `foto.jpg` | Windows verbergt het stukje achter de punt vaak. Zet de extensies aan in de Verkenner: in Windows 11 bij **Weergave > Weergeven > Bestandsnaamextensies**, in Windows 10 bij het tabblad **Beeld** en dan **Bestandsnaamextensies**. Dan zie je hoe je bestand echt heet. |

!!! tip "Laat VS Code het voor je typen"
    Typ `src="` en druk daarna op Ctrl + Spatie. VS Code laat zien welke bestanden en mappen er echt zijn. Kies je er een, dan is het path altijd goed.

??? check "Check: paths"
    **1. Je HTML-bestand staat naast de map `images`. In die map staat `foto.jpg`. Wat zet je in de `src` van je `<img>`?**

    - A. `foto.jpg`
    - B. `images/foto.jpg`
    - C. `images\foto.jpg`
    - D. `../images/foto.jpg`

    **2. Wat betekent `../` aan het begin van een path?**

    - A. Ga één map omlaag
    - B. Ga naar de hoofdmap
    - C. Ga naar internet
    - D. Ga één map omhoog

    ??? antwoord "Bekijk de antwoorden"
        **1. B – `images/foto.jpg`.** Eerst de mapnaam, dan een schuine streep vooruit, dan het bestand. De backslash werkt niet op het web. `../` zou je juist uit de map halen.

        **2. D – ga één map omhoog.** Twee puntjes betekenen: één map terug. Dat heb je nodig als je HTML-bestand in een andere map staat dan het bestand dat je zoekt.

!!! opdracht "6. Zet je foto in een eigen map"
    Ongeveer 10 minuten · Je werkt in: `opdracht-6`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-5` naar `opdracht-6`.
    2. Maak in `opdracht-6` een map `images`.
    3. Zet een foto in die map. Kleine letters, geen spaties in de naam.
    4. Toon de foto op `index.html` met `<img>` en een alt-tekst.
    5. Zie je alleen je alt-tekst? Loop het lijstje 'Waarom je image niet laadt' hierboven af.
    6. Geef de foto in `style.css` een `border-radius` van `8px`.

    ??? hint "Codehint (niet het antwoord)"
        ```html
        <img src="plaatjes/kat.png" alt="Mijn kat op de bank">
        ```
        ```css
        img {
          border: 2px solid navy;
        }
        ```

    !!! klaar "Je bent klaar als:"
        Je foto staat op de pagina, terwijl het bestand netjes in de map `images` zit en niet los in je opdrachtmap.

=== blok-7 | De navbar
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **navbar** (navigation bar) | menubalk | De balk met links naar je pagina's. |
    | **active** | actief | De naam van de class voor de link van de pagina die nu open is. |

## Een menu is een lijstje met links

Drie tags die je allemaal al kent, in elkaar gezet.
{: .sub}

1. **`<nav>` zegt: dit is het menu.** De container eromheen. Hierin zet je je hele menu.
2. **`<ul>` is het lijstje.** Precies hetzelfde lijstje als bij je hobby's. In blok 8 haal je de bolletjes weg.
3. **In elke `<li>` een `<a>`.** Elke regel van het lijstje is een link naar een andere pagina van je site.

```html
<nav>
  <ul>
    <li><a href="index.html">Home</a></li>
    <li><a href="hobbys.html">Hobby's</a></li>
    <li><a href="contact.html">Contact</a></li>
  </ul>
</nav>
```

```demo titel="Zonder CSS ziet je menu eruit als een gewoon lijstje met bolletjes. Dat is goed."
<nav><ul><li><a href="#">Home</a></li><li><a href="#">Hobby's</a></li><li><a href="#">Contact</a></li></ul></nav>
```

!!! onthoud "Op elke pagina plaats je hetzelfde menu."
    Staat het menu op elke pagina anders, dan raakt je bezoeker de weg kwijt. Kopieer daarom de hele `<nav>` van `index.html` naar je andere pagina's. Alleen `class="active"` verplaats je (zie hieronder).

## Laat zien waar je bent

Eén extra class maakt duidelijk welke pagina open is. Het enige verschil tussen de pagina's is waar `class="active"` staat. De rest is letterlijk gelijk.
{: .sub}

index.html
{: .bestandsnaam}

```html
<nav>
  <ul>
    <li><a href="index.html" class="active">Home</a></li>
    <li><a href="hobbys.html">Hobby's</a></li>
  </ul>
</nav>
```

hobbys.html
{: .bestandsnaam}

```html
<nav>
  <ul>
    <li><a href="index.html">Home</a></li>
    <li><a href="hobbys.html" class="active">Hobby's</a></li>
  </ul>
</nav>
```

!!! tip "Werkvolgorde"
    Kopieer eerst je `<nav>` naar alle pagina's. Zet daarna op elke pagina `class="active"` bij de link naar die pagina zelf. Zo vergeet je niets.

??? check "Check: de navbar"
    **1. Je menu is een `<nav>` met daarin een `<ul>`, en elke menuregel is een `<li>`. Wat zet je binnen elke `<li>`?**

    - A. Een `<ul>`
    - B. Een `<a>`
    - C. Een `<nav>`
    - D. Een `<div>`

    **2. In een menu geef je vaak één link een extra class, bijvoorbeeld `class="active"`. Waarom doe je dat?**

    - A. Anders werkt de link niet
    - B. Om te laten zien op welke pagina je bent
    - C. Om de link te openen
    - D. Dat moet van HTML

    ??? antwoord "Bekijk de antwoorden"
        **1. B – een `<a>`.** De `<li>` is de regel van het lijstje, en de link staat daarin. De `<nav>` en de `<ul>` zitten er juist omheen.

        **2. B – om te laten zien op welke pagina je bent.** De link werkt ook zonder die class prima. Hij is er alleen zodat jij hem in je CSS een andere kleur kunt geven.

!!! opdracht "7. Bouw je menu op alle pagina's"
    Ongeveer 15 minuten · Je werkt in: `opdracht-7`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-6` naar `opdracht-7`.
    2. Maak een derde pagina `contact.html` en koppel `style.css`.
    3. Bouw op `index.html` een `<nav>` met een `<ul>` en drie `<li>`'s met links.
    4. Kopieer die hele `<nav>` naar `hobbys.html` en `contact.html`.
    5. Geef op elke pagina de juiste link de class `active`.
    6. Test: klik vanaf elke pagina naar elke andere pagina.

    ??? hint "Codehint (niet het antwoord)"
        ```html
        <nav>
          <ul>
            <li><a href="index.html" class="active">Home</a></li>
          </ul>
        </nav>
        ```

    !!! klaar "Je bent klaar als:"
        Je kunt vanaf elke pagina naar elke andere pagina klikken en je komt nooit vast te zitten. Het menu ziet er nog uit als een lijstje met bolletjes, dat is goed.

=== blok-8 | Navbar stylen
!!! vakterm "Nieuwe vakterm"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **hover** | zweven | Met je muis boven een element staan, zonder te klikken. |

## Van lijstje naar navbar

Met drie declarations wordt je lijstje met bolletjes een navbar.
{: .sub}

1. **`list-style: none`** haalt de bolletjes voor je `<li>`'s weg.
2. **`padding: 0`** zet de indentation uit. Uit zichzelf zet de browser een lijstje iets naar rechts.
3. **`display: inline-block`** zet de `<li>`'s naast elkaar in plaats van onder elkaar. Deze declaration ken je van je knop in module 1.

```css
nav ul {
  list-style: none;
  padding: 0;
}

nav li {
  display: inline-block;
  margin-right: 15px;
}
```

!!! let-op "Let op die spatie"
    `nav ul` betekent: elke `<ul>` die binnen een `<nav>` staat. Zo raak je je lijstje met hobby's niet aan. Schrijf je alleen `ul`, dan pak je álle lijstjes.

## Kleur, hover en de actieve pagina

Nu maak je van de links echte knoppen in de navbar.
{: .sub}

1. **`text-decoration: none`** haalt de streep onder je links weg, net als bij de knop van module 1.
2. **`padding` op de link zelf.** Daardoor wordt het klikvlak groter en lijkt het een knop.
3. **`:hover` en `.active`.** `hover` is hoe het eruitziet als je muis erover gaat. `.active` is de class op de link van de pagina die nu open is.

```css
nav a {
  color: white;
  text-decoration: none;
  padding: 10px 15px;
}

nav a:hover {
  background-color: #2965F1;
}

.active {
  background-color: #E44D26;
}
```

```demo titel="Probeer het: beweeg je muis over Hobby's of Contact"
<style>nav{background:#1B1F3B;padding:10px}nav ul{list-style:none;padding:0;margin:0}nav li{display:inline-block;margin-right:15px}nav a{color:#fff;text-decoration:none;padding:10px 15px}nav a:hover{background-color:#2965F1}.active{background-color:#E44D26}</style>
<nav><ul><li><a class="active" href="#">Home</a></li><li><a href="#">Hobby's</a></li><li><a href="#">Contact</a></li></ul></nav>
```

!!! tip "Probeer het meteen uit"
    Beweeg met je muis over je menu zonder te klikken. Verandert de kleur? Dan werkt je hover.

??? check "Check: navbar stylen"
    **1. Je menu is een `<ul>`, en voor elke link staat nog een bolletje. Met welke declaration haal je die bolletjes weg?**

    - A. `text-decoration: none`
    - B. `list-style: none`
    - C. `display: none`
    - D. `padding: 0`

    **2. Wat betekent de spatie in `nav a { }`?**

    - A. `<nav>` én alle links
    - B. Alle links binnen een `<nav>`
    - C. Een link met class `nav`
    - D. Niets, dat is een typefout

    ??? antwoord "Bekijk de antwoorden"
        **1. B – `list-style: none`.** `text-decoration` haalt de streep onder een link weg. `display: none` laat het hele menu verdwijnen. `padding: 0` haalt alleen de indentation weg.

        **2. B – alle links binnen een `<nav>`.** Een spatie tussen twee selectors betekent binnen. `nav a` pakt dus wel je menulinks, maar niet de links in je `<footer>`.

!!! opdracht "8. Maak van je lijstje een navbar"
    Ongeveer 15 minuten · Je werkt in: `opdracht-8`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-7` naar `opdracht-8`.
    2. Geef `nav` een achtergrondkleur en `padding: 10px`.
    3. Haal met `list-style` en `padding` de bolletjes en de indentation weg.
    4. Zet de `<li>`'s naast elkaar met `display: inline-block`.
    5. Haal de streep onder de links weg en geef ze een kleur.
    6. Maak een rule `nav a:hover` en een rule `.active` met een eigen kleur.

    ??? hint "Codehint (niet het antwoord)"
        ```css
        footer ul {
          list-style: ...;
        }
        footer li {
          display: ...;
        }
        ```

    !!! klaar "Je bent klaar als:"
        Bovenaan elke pagina staat een gekleurde balk met je drie links naast elkaar. Je ziet aan de kleur welke pagina open is, en de links reageren als je er met je muis overheen gaat.

=== eindopdracht | Eindopdracht
!!! opdracht eind "Maak je eigen mini-site"
    Je werkt in je map `eindopdracht`, met drie pagina's en één `style.css`.
    {: .meta}

    **Op je site staat:**

    - Map `eindopdracht` met `index.html`, `hobbys.html`, `contact.html` en `style.css`
    - Een map `images` met minstens één foto erin
    - Op elke pagina dezelfde `<nav>` met drie links naast elkaar
    - De class `active` op de link van de pagina waar je bent
    - `<header>`, `<main>` en `<footer>` op elke pagina
    - Minstens twee cards met een `<div>` of een `<section>`
    - Een foto met alt-tekst uit de map `images`
    - Een link met een hekje die naar je `<footer>` met een `id` springt
    {: .checklist}

    !!! klaar "Je bent klaar als:"
        Alles uit de lijst hierboven staat op je site. Je kunt vanaf elke pagina naar elke andere pagina klikken, en aan de kleur in het menu zie je welke pagina open is. Klik je op de link met het hekje, dan kom je bij je `<footer>` uit. Gebeurt er bij die link niets? Dan past je hele pagina nog op één scherm.

    !!! tip "Bonus (niet verplicht)"
        Geef je cards een schaduw (shadow) met `box-shadow: 0 2px 8px gray;`. Of zet je `<footer>`-tekst in het midden met `text-align: center;`.

Alles wat je nodig hebt, heb je in de mini-opdrachten al een keer gemaakt. Kijk gerust terug in je eigen mappen.

## Inleveren

Zip de hele map `module2-jouwnaam`. Daarin zitten `opdracht-1` tot en met `opdracht-8` en de map `eindopdracht`. Noem de zip `module2-jouwnaam.zip`.

**Checklist: vink af voordat je inlevert**

- Map `module2-jouwnaam` met `opdracht-1` tot en met `opdracht-8`
- Map `eindopdracht` met drie html-bestanden
- Eén `style.css`, gekoppeld in de `<head>` van elke pagina
- Map images met je foto erin
- Op elke pagina hetzelfde menu. Alleen `class="active"` staat steeds bij een andere link.
- Alle map- en bestandsnamen met kleine letters
- Alles opgeslagen met Ctrl + S
- Elke pagina opent goed met Live Server
{: .checklist}

!!! tip "Zo maak je een zip"
    Rechtsklik op de map `module2-jouwnaam` en kies **Comprimeren naar > ZIP-bestand**. Op oudere Windows: **Kopiëren naar > Gecomprimeerde map**.

!!! tip "Werk je thuis?"
    Je hebt alleen VS Code en een browser nodig, zoals Chrome of Edge. Kom je er niet uit, schrijf je vraag op en neem hem mee naar de les.

Twijfel je of iets af is? Kijk bij **Je bent klaar als** bij die opdracht.

=== werkt-het-niet | Debugging: werkt het niet?
Met meerdere bestanden gaat het vaker mis op dezelfde zes plekken.
{: .sub}

1. **Heb je alles opgeslagen?** Ctrl + S slaat alleen het bestand op dat je nu open hebt. Heb je in meer bestanden iets veranderd? Sla ze allemaal op, of druk Ctrl + K en daarna S om alles in één keer op te slaan.
2. **Klopt de bestandsnaam precies?** Online is `hobbys.html` iets anders dan `Hobbys.html`. Op je eigen laptop werkt het soms toch, maar online niet. Gebruik daarom altijd kleine letters.
3. **Staat `style.css` in elke `<head>`?** Is je pagina wit, zonder je eigen kleuren? Dan mist bijna altijd de link-tag naar `style.css` in de `<head>` van die pagina.
4. **Klopt het path naar je foto?** `images/foto.jpg`, met een schuine streep vooruit.
5. **Is elke tag gesloten en genest?** Kijk of elke `<tag>` ook een `</tag>` heeft. Shift + Alt + F helpt.
6. **Puntkomma's in je CSS?** Vergeet je er één, dan doet ook de declaration eronder vaak niets.

!!! tip "Nog steeds niet?"
    Rechtsklik op het stuk van je pagina dat niet goed is en kies Inspecteren. Kijk rechts bij Styles of je rule erbij staat. Vraag daarna een klasgenoot, en dan je docent.

=== naslag | Naslag
## HTML

Alles van module 2 op een rij. Kijk hier eerst als je iets kwijt bent.
{: .sub}

De tags die erbij zijn gekomen
{: .bestandsnaam}

```html
<div class="card">...</div>
<header>...</header>
<nav>...</nav>
<main>...</main>
<section>...</section>
<footer id="contact">...</footer>

<a href="hobbys.html">Hobby's</a>
<a href="#contact">Mail mij</a>
<img src="images/foto.jpg" alt="Foto">
```

Een complete navbar
{: .bestandsnaam}

```html
<nav>
  <ul>
    <li><a href="index.html" class="active">Home</a></li>
    <li><a href="hobbys.html">Hobby's</a></li>
    <li><a href="contact.html">Contact</a></li>
  </ul>
</nav>
```

!!! onthoud "Onthoud"
    Een class mag zo vaak je wilt. Elk `id` mag maar één keer per pagina, maar je mag wel meerdere verschillende id's gebruiken. In je HTML staat er geen punt en geen hekje bij, in je CSS wel.

## CSS

Nieuw in module 2
{: .bestandsnaam}

```css
#contact { }
nav ul { }
nav a:hover { }

list-style: none;
padding: 0;
display: inline-block;
margin-right: 15px;
box-shadow: 0 2px 8px gray;
```

Een complete navbar in CSS
{: .bestandsnaam}

```css
nav {
  background-color: #1B1F3B;
  padding: 10px;
}
nav ul {
  list-style: none;
  padding: 0;
}
nav li { display: inline-block; }
nav a {
  color: white;
  text-decoration: none;
  padding: 10px 15px;
}
.active { background-color: #E44D26; }
```

!!! onthoud "Punt, hekje of niets"
    `.card` is een class, `#contact` is een id, en `nav` is gewoon een tagnaam. Een spatie tussen twee selectors betekent "binnen": `nav a` betekent alle links binnen de `<nav>`.

!!! tip "Koppelen blijft hetzelfde"
    `<link rel="stylesheet" href="style.css">` in de `<head>` van élke pagina, en `style.css` in dezelfde map.

=== vaktermen | Vaktermen
Leer vooral de Engelse vakterm. De vertaling helpt je om hem te begrijpen, maar in het werk gebruik je de vakterm. De termen van module 1 staan op de pagina Vaktermen van module 1.
{: .sub}

!!! vakterm "De belangrijkste vaktermen van module 2"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **indentation** | inspringing | Code naar rechts zetten met Tab, zodat je ziet welk element in welk ander element staat. |
    | **container** | houder, doos | Een element waar je andere elementen in zet, zoals een `<div>`. |
    | **card** | kaart | Een vak met informatie die bij elkaar hoort, bijvoorbeeld een heading met een stukje tekst. |
    | **nesting** | nesten | Een element in een ander element zetten. Je zegt dan: het element is genest. |
    | **semantic HTML** | HTML met betekenis | Tags waarvan de naam zegt wat erin staat, zoals `<header>` en `<nav>`. |
    | **header** | bovenkant | Het bovenste deel van je pagina. |
    | **footer** | onderkant, voettekst | Het onderste deel van je pagina. |
    | **id** (identifier) | uniek kenmerk | Een naam voor precies één element. Elk `id` mag maar één keer op een pagina staan. |
    | **homepage** | startpagina | De eerste pagina van je site. Dat is `index.html`. |
    | **path** | pad, route | De route naar een bestand, zoals `images/foto.jpg`. |
    | **navbar** (navigation bar) | menubalk | De balk met links naar je pagina's. |
    | **hover** | zweven | Met je muis boven een element staan, zonder te klikken. |

## Andere vaktermen in deze module

Deze termen kom je in module 2 ook tegen. Je hoeft ze niet uit je hoofd te leren, maar je kunt ze hier opzoeken.
{: .sub}

| Vakterm | Vertaling | Uitleg |
|---|---|---|
| **format** | netjes opmaken | Je code automatisch netjes rechtzetten. Dat doet Prettier. |
| **div** (division) | deel, vak | De tag voor een container zonder eigen betekenis. |
| **nav** (navigation) | navigatie | Het deel met je menu. |
| **main** | hoofddeel | Het deel waar het op je pagina om gaat. |
| **section** | deel, sectie | Een stuk van je pagina met een eigen heading. |
| **screen reader** | schermlezer | Een programma dat een pagina voorleest aan blinde bezoekers. |
| **anchor link** | ankerlink | Een link die naar een plek op dezelfde pagina springt. |
| **subfolder** | submap | Een map in een andere map, zoals `images`. |
| **active** | actief | De naam van de class voor de link van de pagina die nu open is. |
| **index** | inhoudsopgave | Daarom heet je homepage `index.html`. |
| **list-style** | stijl van de lijst | De property waarmee je de bolletjes van een lijst weghaalt. |
| **inline-block** | vak in de regel | De value die elementen naast elkaar zet, met eigen `padding` en `margin`. |
| **shadow** | schaduw | Komt voor in `box-shadow`. In module 3 leer je er meer over. |
