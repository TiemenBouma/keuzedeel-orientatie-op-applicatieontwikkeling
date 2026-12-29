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
| Een foto die in een aparte map staat | HTML met een path |

```demo titel="Zo kan je mini-site er aan het eind uitzien"
<style>body{background:#E8EAF6;padding:0}header{background:#1B1F3B;color:#fff;padding:12px 16px}header h1{margin:0;font-size:20px}nav{background:#1B1F3B;padding:6px 10px;border-top:1px solid #333a66}nav ul{list-style:none;padding:0;margin:0}nav li{display:inline-block}nav a{color:#fff;text-decoration:none;padding:6px 12px;font-size:14px}nav a.active{background:#E44D26}main{padding:12px 16px}.card{background:#fff;padding:10px 14px;border-radius:8px;margin-bottom:10px}.card h2{margin:0 0 4px;font-size:16px}.card p{margin:0;font-size:14px}footer{background:#1B1F3B;color:#fff;padding:8px 16px;font-size:13px}</style>
<header><h1>Sam Jansen</h1></header>
<nav><ul><li><a class="active" href="#">Home</a></li><li><a href="#">Hobby's</a></li><li><a href="#">Contact</a></li></ul></nav>
<main><div class="card"><h2>Mijn hobby's</h2><p>Gamen en fietsen</p></div><div class="card"><h2>Over mij</h2><p>Ik woon in Utrecht</p></div></main>
<footer>sam@mail.nl</footer>
```

!!! tip "Wil je iets terugkijken?"
    Op de pagina [Naslag van module 1](../module-1/naslag.html) staat alle code van module 1 bij elkaar. Je mag deze pagina bij alle opdrachten gebruiken. In blok 1 van deze module herhaal je ook kort de stof van module 1.

## Zo werk je

Voor deze module maak je in Documenten een nieuwe map: `module2-jouwnaam`. In die map zet je de mappen `opdracht-1` tot en met `opdracht-8` en de map `eindopdracht`. Dat doe je in opdracht 1. Laat je mappen van module 1 staan.

Vanaf opdracht 2 begin je steeds met een kopie van je vorige opdracht. Je kopieert dan alle bestanden en mappen uit de vorige opdrachtmap naar de volgende opdrachtmap. Daarna werk je in de nieuwe map verder.

| Blok | Onderwerp |
|---|---|
| 1 | Herhaling van module 1 en Prettier installeren |
| 2 | Groeperen met `<div>` |
| 3 | Semantic HTML |
| 4 | `id` en anchor links |
| 5 | Een tweede pagina |
| 6 | Paths |
| 7 | De navbar |
| 8 | Navbar stylen |

!!! let-op "Regel voor alle namen van mappen en bestanden"
    Gebruik alleen kleine letters, cijfers en streepjes. Gebruik geen hoofdletters en geen spaties. Bestaat een naam uit twee woorden? Zet dan een streepje tussen de woorden: `mijn-foto.jpg`.

=== blok-1 | Herhaling en Prettier
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **indentation** | inspringing | De ruimte aan het begin van een regel code. Je maakt die ruimte met de Tab-toets. Door de indentation zie je welk element in een ander element staat. |
    | **format** | netjes opmaken | Je code automatisch overzichtelijk laten neerzetten, met de juiste indentation. Dat doet Prettier voor je. |

## Een nieuwe extension: Prettier

Prettier is een extension voor VS Code. Elke keer dat je een bestand opslaat, zet Prettier je code overzichtelijk onder elkaar met de juiste indentation.
{: .sub}

1. **Open VS Code.** Helemaal links in het venster staat een smalle balk met icoontjes.
2. **Klik in die balk op het icoon met de blokjes.** Dit onderdeel heet Extensions. De sneltoets is Ctrl + Shift + X.
3. **Zoek op Prettier.** Klik in de lijst op **Prettier - Code formatter**.
4. **Controleer de naam en klik op Install.** De volledige naam van de goede extension is `esbenp.prettier-vscode`.
5. **Open de instellingen van VS Code.** Druk op Ctrl + Shift + P, typ **settings json** en kies **Open User Settings (JSON)**. Zorg dat de regels hieronder in dit bestand staan en sla het bestand op.

```json
{
  "editor.formatOnSave": true,
  "editor.defaultFormatter": "esbenp.prettier-vscode",
  "editor.formatOnPaste": true
}
```

!!! tip "Wat merk je van Prettier?"
    Sla je een bestand op met Ctrl + S, dan verbetert Prettier de indentation van je code. Ziet de indentation er na het opslaan vreemd uit? Dan ben je waarschijnlijk een closing tag vergeten. Je kunt Prettier ook zelf starten met Shift + Alt + F.

!!! let-op "Staat er al iets in het bestand met instellingen?"
    Er hoort maar één paar accolades `{ }` in het bestand. Staan er al regels tussen de accolades? Zet dan een komma achter de laatste regel. Plak daaronder alleen de drie nieuwe regels, zonder de accolades.

## Herhaling: de boilerplate

Elke HTML-pagina begint met dezelfde boilerplate.
{: .sub}

1. **Maak de boilerplate met `!` en Tab.** Dit werkt in een leeg bestand dat op `.html` eindigt. VS Code typt de boilerplate voor je.
2. **In de `<head>` zet je informatie over de pagina.** Dat zijn de `<title>` voor het tabblad en de koppeling naar `style.css`. Het bestand `style.css` staat in dezelfde map als je HTML-bestand.
3. **In de `<body>` zet je de inhoud van de pagina.** Alles wat de bezoeker moet zien, staat tussen `<body>` en `</body>`.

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

!!! let-op "Vergeet de link-tag niet"
    Met `<link rel="stylesheet" href="style.css">` koppel je `style.css` aan je pagina. Staat deze regel niet in de `<head>`, dan gebruikt de browser je CSS niet. Deze fout wordt vaak gemaakt.

## Herhaling: tags en classes

Je kunt elementen in CSS aanwijzen met de tagnaam of met een class.
{: .sub}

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
2. **Een tagnaam geldt voor alle elementen met die tag.** Met `p { }` pas je elke alinea op je pagina aan. Met een class pas je alleen de elementen aan die jij die class hebt gegeven.

??? check "Check: herhaling"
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
        **1. A – `<link rel="stylesheet" href="style.css">`.** Die regel zet je in de `<head>`. Met `rel` geef je aan wat voor bestand het is. Met `href` geef je aan waar het bestand staat.

        **2. B – `.card { }`.** In CSS staat er een punt voor de naam van een class. Zonder punt zoekt de browser naar een tag met de naam `card`, en die tag bestaat niet.

!!! opdracht "1. Zet je werkmap voor module 2 klaar"
    Ongeveer 10 minuten · Je werkt in: `opdracht-1`
    {: .meta}

    1. Maak in Documenten een map `module2-jouwnaam`. Maak daarin de mappen `opdracht-1` tot en met `opdracht-8` en de map `eindopdracht`.
    2. Open VS Code, kies File > Open Folder en kies `module2-jouwnaam`.
    3. Maak in `opdracht-1` een bestand `index.html`. Typ `!` en druk op Tab. Verander `lang="en"` in `lang="nl"`.
    4. Zet je naam in de `<title>`. Maak in de `<body>` een `<h1>` en twee alinea's.
    5. Maak in `opdracht-1` een bestand `style.css`. Koppel dit bestand in de `<head>` van `index.html`. Geef de `<body>` een achtergrondkleur.
    6. Open je pagina met Live Server en controleer of je de achtergrondkleur ziet.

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
        Je pagina heeft een eigen achtergrondkleur en in het tabblad staat je naam. Weet je niet meer hoe het moet? Gebruik dan de pagina Naslag van module 1.

=== blok-2 | Groeperen met `<div>`
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **container** | houder, doos | Een element waarin je andere elementen zet, bijvoorbeeld een `<div>`. |
    | **card** | kaart | Een vak op je pagina met informatie die bij elkaar hoort, bijvoorbeeld een heading met een alinea. |
    | **nesting** | nesten | Een element in een ander element zetten. Het binnenste element is dan genest. |
    | **div** (division) | deel, vak | Een container waarmee je elementen groepeert. De naam `div` zegt niets over de inhoud. |

## Een container om je elementen heen

Met een `<div>` groepeer je elementen die bij elkaar horen.
{: .sub}

1. **Een `<div>` is een container.** Een container is een element waarin je andere elementen zet. De `<div>` zelf zie je niet op je pagina. Je gebruikt hem alleen om elementen te groeperen.
2. **Alles tussen `<div>` en `</div>` hoort bij elkaar.** In het voorbeeld vormen een heading en een alinea samen één vak. Zo'n vak met informatie die bij elkaar hoort, heet een card.
3. **Geef de `<div>` een class.** Met die class wijs je de `<div>` aan in je CSS. Als je in `.card { }` een achtergrondkleur opgeeft, wordt de `<div>` zichtbaar op je pagina.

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

!!! tip "Waarom gebruik je een container?"
    Met een container kun je meerdere elementen samen opmaken. Je geeft bijvoorbeeld een heading en een alinea samen één achtergrondkleur. In module 4 gebruik je containers om elementen naast elkaar te zetten.

## Nesting: een element in een element

Als je een element in een ander element zet, heet dat **nesting**. In het voorbeeld is de `<div>` de container. De `<h2>` en de `<p>` staan in de `<div>`.
{: .sub}

1. **De tag die je als laatste opent, sluit je als eerste.** Goed is `<div><p>Hoi</p></div>`. Fout is `<div><p>Hoi</div></p>`.
2. **Zorg voor de juiste indentation.** Staat een element in een ander element, zet het dan met de Tab-toets één stap naar rechts. Met Shift + Alt + F doet Prettier dit voor je.

```demo titel="De `<h2>` en de `<p>` staan in de code in de `<div>`. Op de pagina staan ze daarom ook in de `<div>`."
<style>.div{border:3px solid #2965F1;padding:8px;border-radius:8px;position:relative}.l{font-family:Consolas,monospace;font-size:11px;font-weight:bold;color:#fff;padding:1px 6px;border-radius:4px;margin-right:6px}h2,p{margin:4px 0;padding:4px;border-radius:4px}h2{border:2px solid #E44D26;font-size:17px}p{border:2px solid #1E8E4E}</style>
<div class="div"><span class="l" style="background:#2965F1">div</span>
<h2><span class="l" style="background:#E44D26">h2</span>Mijn hobby's</h2>
<p><span class="l" style="background:#1E8E4E">p</span>Ik game graag.</p></div>
```

Zonder CSS zie je een `<div>` niet. Met deze CSS maak je de container zichtbaar:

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
        **1. B – om elementen te groeperen.** Een `<div>` is een container. Met een `<div>` zet je elementen bij elkaar, zodat je ze samen kunt opmaken.

        **2. B – `<div><p>Hoi</p></div>`.** De `<p>` is als laatste geopend, dus de `<p>` sluit je als eerste. Bij A en C worden de tags in de verkeerde volgorde gesloten. Bij D heeft de tweede `<div>` geen `/`, dus dat is geen closing tag.

!!! opdracht "2. Maak je eerste cards"
    Ongeveer 10 minuten · Je werkt in: `opdracht-2`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-1` naar `opdracht-2`.
    2. Zet een `<h2>` en een alinea samen in een `<div class="card">`.
    3. Geef `.card` in `style.css` een achtergrondkleur.
    4. Geef `.card` ook `padding: 20px` en `border-radius: 8px`.
    5. Maak onder de eerste card een tweede card met dezelfde class.
    6. Maak met `margin-bottom: 20px` ruimte tussen de twee cards.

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
        Je ziet twee gekleurde cards onder elkaar. In elke card is er ruimte tussen de rand en de tekst. Ook tussen de twee cards is er ruimte.

=== blok-3 | Semantic HTML
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **semantic HTML** | HTML met betekenis | HTML met tags waarvan de naam aangeeft wat voor inhoud erin staat, zoals `<header>` en `<nav>`. |
    | **header** | bovenkant | Het bovenste deel van je pagina, meestal met je naam of een logo. |
    | **nav** (navigation) | navigatie | Het deel van je pagina met het menu. |
    | **main** | hoofddeel | Het deel met de belangrijkste inhoud van je pagina. |
    | **footer** | onderkant, voettekst | Het onderste deel van je pagina, bijvoorbeeld met je mailadres. |
    | **section** | deel, sectie | Een deel van je pagina over één onderwerp, met een eigen heading. |
    | **screen reader** | schermlezer | Een programma dat een pagina voorleest aan blinde bezoekers. |

## Tags die een deel van je pagina aangeven

De vier tags hieronder zijn containers, net als een `<div>`. Het verschil is dat de naam van de tag aangeeft welk deel van de pagina erin staat. Dat heet **semantic HTML**.
{: .sub}

| Tag | Wat is het? | Wat staat erin? |
|---|---|---|
| `<header>` | De bovenkant van de pagina | Meestal je naam of het logo van de site. |
| `<nav>` | Het menu | De links naar de andere pagina's van je site. |
| `<main>` | De hoofdinhoud | De belangrijkste inhoud van de pagina. Je gebruikt `<main>` één keer per pagina. |
| `<footer>` | De onderkant van de pagina | Bijvoorbeeld je mailadres en het jaartal. |

!!! tip "Waarom gebruik je niet overal een `<div>`?"
    Semantic HTML heeft drie voordelen:

    - In je code zie je snel waar elk deel van je pagina staat.
    - Zoekmachines zoals Google begrijpen beter wat er op je pagina staat.
    - Blinde bezoekers gebruiken een screen reader. Dankzij deze tags kan de screen reader direct naar het menu of de hoofdinhoud gaan.

## De `<body>` met semantic HTML

In dit voorbeeld is de inhoud van de pagina verdeeld over een `<header>`, een `<nav>`, een `<main>` en een `<footer>`.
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

1. **Alle inhoud staat nog steeds in de `<body>`.** Je tekst verandert niet. Je zet alleen containers om de tekst heen.
2. **Een `<section>` is een deel van je pagina over één onderwerp.** In een `<section>` staat meestal een eigen heading. Je mag meerdere `<section>`'s op een pagina gebruiken.
3. **In CSS gebruik je de tagnaam als selector.** Je schrijft `header { }` en `footer { }`, net zoals je `p { }` en `h1 { }` schrijft.

!!! let-op "Let op de volgorde"
    De browser toont de elementen in dezelfde volgorde als in je code. Staat de `<footer>` in je code bovenaan in de `<body>`, dan staat hij ook bovenaan op je pagina.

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
        **1. B – `<nav>`.** `<nav>` is de afkorting van navigation. De tags `<navigatie>` en `<navbar>` bestaan niet. `<header>` is de bovenkant van je pagina. Een `<nav>` mag wel in een `<header>` staan.

        **2. C – de hoofdinhoud van de pagina.** De titel van het tabblad en de koppeling naar je CSS horen in de `<head>`, want dat is informatie over de pagina. In `<main>` mag alle soorten inhoud staan, dus niet alleen images.

!!! opdracht "3. Verdeel je pagina met semantic HTML"
    Ongeveer 10 minuten · Je werkt in: `opdracht-3`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-2` naar `opdracht-3`.
    2. Zet je `<h1>` in een `<header>`.
    3. Zet je alinea's en je cards samen in een `<main>`.
    4. Maak onder de `<main>` een `<footer>` met je mailadres erin.
    5. Geef `header` en `footer` in `style.css` een achtergrondkleur en `padding`.
    6. Verbeter de indentation van je code met Shift + Alt + F.

    ??? hint "Codehint (niet het antwoord)"
        ```css
        header {
          background-color: ...;
          padding: ...;
        }
        ```

    !!! klaar "Je bent klaar als:"
        Bovenaan je pagina staat een gekleurde balk met je naam. Onderaan staat een gekleurde balk met je mailadres. Je cards staan tussen de twee balken.

=== blok-4 | `id` en anchor links
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **id** (identifier) | uniek kenmerk | Een naam die je aan één element geeft. Hetzelfde `id` mag maar één keer op een pagina voorkomen. |
    | **anchor link** | ankerlink | Een link naar een plek op dezelfde pagina. |

## Het `id`: een unieke naam voor één element

Een **`id`** is een naam die je aan één element op de pagina geeft. Met een `id` kun je dat ene element aanwijzen.
{: .sub}

| Verschil | class | id |
|---|---|---|
| Welk teken schrijf je in CSS? | Een punt: `.card` | Een hekje: `#contact` |
| Hoe vaak mag de naam op een pagina voorkomen? | Zo vaak als je wilt | Eén keer |
| Waarvoor gebruik je het? | Voor de styling van elementen die vaker voorkomen, zoals cards en knoppen. Voor styling gebruik je meestal een class. | Voor één bepaalde plek op de pagina, bijvoorbeeld om er met een link naartoe te gaan. |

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

## Een link naar een plek op dezelfde pagina

Met een **anchor link** ga je niet naar een andere pagina, maar naar een plek op dezelfde pagina. De browser scrolt dan naar die plek.
{: .sub}

1. **Geef het element waar je naartoe wilt een `id`.** Voor je `<footer>` schrijf je bijvoorbeeld `<footer id="contact">`. De naam van het `id` kies je zelf.
2. **Zet in de link een hekje met de naam van het `id`.** Je schrijft dus `href="#contact"`. Door het hekje weet de browser dat de link naar een plek op dezelfde pagina gaat.
3. **Bij het `id` zelf schrijf je geen hekje.** In de tag staat `id="contact"`. In de link en in je CSS staat `#contact`.

```html
<header>
  <a href="#contact">Mail mij</a>
</header>

<footer id="contact">
  <p>sam@mail.nl</p>
</footer>
```

!!! tip "Gebeurt er niets als je op de link klikt?"
    De browser kan alleen scrollen als je pagina langer is dan je scherm. Zet tijdelijk een paar extra alinea's op je pagina en klik opnieuw op de link.

??? check "Check: `id` en anchor links"
    **1. Hoe schrijf je in CSS een rule voor `id="contact"`?**

    - A. `.contact { }`
    - B. `#contact { }`
    - C. `contact { }`
    - D. `id=contact { }`

    **2. Op je pagina staat de link `<a href="#contact">Contact</a>`. Wat gebeurt er als je erop klikt?**

    - A. De browser opent een nieuwe pagina.
    - B. De browser scrolt naar het element met `id="contact"`.
    - C. De tekst van de link wordt blauw.
    - D. De browser koppelt je CSS.

    ??? antwoord "Bekijk de antwoorden"
        **1. B – `#contact { }`.** In CSS staat er een hekje voor de naam van een `id`. Met een punt zoekt de browser naar een class met de naam `contact`.

        **2. B – de browser scrolt naar het element met `id="contact"`.** Door het hekje in de `href` blijf je op dezelfde pagina. Zonder hekje gaat een link naar een ander bestand of een andere website.

!!! opdracht "4. Maak een link naar je footer"
    Ongeveer 10 minuten · Je werkt in: `opdracht-4`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-3` naar `opdracht-4`.
    2. Geef je `<footer>` het `id` `contact`.
    3. Zet in je `<header>` een link: `<a href="#contact">Mail mij</a>`.
    4. Maak in `style.css` een rule `#contact` met een eigen achtergrondkleur.
    5. Maak je pagina langer met een paar extra alinea's in de `<main>`.
    6. Klik op de link en controleer of de browser naar je `<footer>` scrolt.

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
        Je klikt bovenaan je pagina op Mail mij en je ziet daarna je `<footer>`. Gebeurt er niets? Dan past je hele pagina nog op één scherm. Zet dan meer alinea's op je pagina.

=== blok-5 | Een tweede pagina
!!! vakterm "Nieuwe vakterm"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **homepage** | startpagina | De eerste pagina van je site. Dat is `index.html`. |

## Elke pagina is een eigen bestand

Een website bestaat meestal uit meerdere pagina's. Voor elke pagina maak je een apart `.html`-bestand.
{: .sub}

```text
opdracht-5/
   index.html
   hobbys.html
   contact.html
   style.css
```

1. **De homepage heet altijd `index.html`.** Dat is een vaste afspraak. Gaat een bezoeker naar het adres van je website, dan opent automatisch `index.html`.
2. **Elke andere pagina krijgt een eigen naam.** Voorbeelden zijn `hobbys.html` en `contact.html`. Zet deze bestanden in dezelfde map als `index.html`.
3. **Gebruik in de namen alleen kleine letters, cijfers en streepjes.** Schrijf bijvoorbeeld `mijn-hobbys.html`. Gebruik geen spaties, accenten, hoofdletters of tekens zoals `'` en `&`.

!!! tip "Waarom gebruik je geen spaties?"
    In een webadres mag geen spatie staan. De browser verandert een spatie daarom in `%20`. Het adres van `mijn hobbys.html` wordt dan `mijn%20hobbys.html`. Dat is moeilijk te lezen en je maakt er snel fouten mee.

## Links tussen je pagina's en één `style.css`

Een link naar een pagina van je eigen site schrijf je anders dan een link naar een andere website.
{: .sub}

Een link naar je eigen pagina en een link naar een andere website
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

1. **Voor een pagina van je eigen site schrijf je alleen de bestandsnaam.** Dat werkt als het bestand in dezelfde map staat. Je zet er geen `https://` en geen `www` voor.
2. **Koppel hetzelfde `style.css` aan al je pagina's.** Verander je een kleur in `style.css`, dan verandert die kleur op al je pagina's. Grote websites gebruiken soms meerdere CSS-bestanden, maar in deze cursus gebruik je er één.

??? check "Check: een tweede pagina"
    **1. Hoe link je naar `hobbys.html` in dezelfde map?**

    - A. `href="www.hobbys.html"`
    - B. `href="hobbys.html"`
    - C. `src="hobbys.html"`
    - D. `href="#hobbys"`

    **2. Een website heeft drie pagina's die er hetzelfde uit moeten zien. Hoeveel CSS-bestanden heb je daarvoor minimaal nodig?**

    - A. Drie bestanden: voor elke pagina één bestand
    - B. Eén bestand, dat je in de `<head>` van elke pagina koppelt
    - C. Geen bestand
    - D. Twee bestanden: één voor de homepage en één voor de andere pagina's

    ??? antwoord "Bekijk de antwoorden"
        **1. B – `href="hobbys.html"`.** Voor een bestand in dezelfde map is de naam genoeg. `src` gebruik je bij een image, niet bij een link. Met een hekje blijf je op dezelfde pagina.

        **2. B – één bestand, dat je in de `<head>` van elke pagina koppelt.** Je maakt één `style.css`. In de `<head>` van elke pagina zet je dezelfde link-tag. Alle pagina's krijgen dan dezelfde styling.

!!! opdracht "5. Maak je tweede pagina"
    Ongeveer 10 minuten · Je werkt in: `opdracht-5`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-4` naar `opdracht-5`.
    2. Maak in `opdracht-5` een nieuw bestand `hobbys.html`. Typ `!` en druk op Tab. Pas `lang` en `<title>` aan.
    3. Koppel `style.css` in de `<head>` van `hobbys.html`.
    4. Zet op `hobbys.html` een `<h1>` en een lijst met drie hobby's.
    5. Zet op `index.html` een link naar `hobbys.html`.
    6. Zet op `hobbys.html` een link terug naar `index.html`.

    ??? hint "Codehint (niet het antwoord)"
        ```html
        <a href="over-mij.html">Over mij</a>
        ```

    !!! klaar "Je bent klaar als:"
        Je kunt met de links van `index.html` naar `hobbys.html` gaan en weer terug. Beide pagina's hebben dezelfde achtergrondkleur. Is `hobbys.html` wit? Dan ontbreekt de link-tag in de `<head>` van die pagina.

=== blok-6 | Paths
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **path** | pad, route | De route naar een bestand, bijvoorbeeld `images/foto.jpg`. Een path bestaat uit namen van mappen en de naam van het bestand. |
    | **subfolder** | submap | Een map in een andere map, zoals `images`. |

## Wat is een path?

Een **path** is de route van je HTML-bestand naar een ander bestand, bijvoorbeeld een foto. De browser gebruikt het path om dat bestand te vinden.
{: .sub}

In de voorbeelden hieronder staan de mappen en bestanden zo:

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

| Waar staat het bestand? | Zo schrijf je het path | Uitleg |
|---|---|---|
| In dezelfde map | In `index.html`: `href="style.css"` | `style.css` staat in dezelfde map als `index.html`. Je schrijft daarom alleen de bestandsnaam. |
| In een submap | In `index.html`: `src="images/foto.jpg"` | De foto staat in de map `images`. Je schrijft eerst de naam van de map, dan een schuine streep en dan de bestandsnaam. |
| In een andere map, naast de map van je HTML-bestand | In `oud.html`: `src="../images/logo.png"` | `oud.html` staat in de map `extra`. Met `../` ga je één map omhoog, dus van `extra` naar `opdracht-6`. Daarna ga je naar de map `images`. |

!!! let-op "Gebruik de goede schuine streep"
    In een path gebruik je altijd `/` en nooit `\`. Op de meeste toetsenborden zit de `/` naast de rechter Shift-toets.

## Waarom zie je je image niet?

Zie je alleen je alt-tekst en niet je foto? Dan kan de browser het bestand niet vinden. Dit zijn zes oorzaken die vaak voorkomen.
{: .sub}

| # | Oorzaak | Oplossing |
|---|---|---|
| 1 | De hoofdletters zijn niet gelijk. | Op internet zijn `Foto.JPG` en `foto.jpg` twee verschillende bestanden. Op je eigen laptop werkt een verkeerde hoofdletter vaak wel, maar op internet niet. Gebruik daarom altijd kleine letters. |
| 2 | Er staat een spatie in de naam. | Een spatie geeft snel fouten. Verander `mijn foto.jpg` in `mijn-foto.jpg`, ook in je HTML. |
| 3 | De naam van de map ontbreekt. | De foto staat in de map `images`, maar in je HTML staat `src="foto.jpg"`. Schrijf dan `src="images/foto.jpg"`. |
| 4 | De schuine streep is verkeerd. | Schrijf `images/foto.jpg` en niet `images\foto.jpg`. |
| 5 | De foto staat niet in je opdrachtmap. | De foto staat bijvoorbeeld nog in de map Downloads. Verplaats de foto naar de map `images` in je opdrachtmap. |
| 6 | De extensie klopt niet. Je foto heet bijvoorbeeld `foto.png` of `foto.jpeg` en niet `foto.jpg`. | Windows verbergt de extensie vaak. De extensie is het deel achter de punt. Zet de extensies aan in de Verkenner: in Windows 11 bij **Weergave > Weergeven > Bestandsnaamextensies**, in Windows 10 bij het tabblad **Beeld** en dan **Bestandsnaamextensies**. Dan zie je hoe je bestand echt heet. |

!!! tip "Laat VS Code het path typen"
    Typ `src=""`, zet je cursor tussen de aanhalingstekens en druk op Ctrl + Spatie. VS Code toont dan de mappen en bestanden in je opdrachtmap. Kies een map of bestand uit deze lijst. Zo maak je geen typefouten in het path.

??? check "Check: paths"
    **1. In een map staan `index.html` en de map `images`. In de map `images` staat `foto.jpg`. Welk path zet je in `index.html` in de `src` van je `<img>`?**

    - A. `foto.jpg`
    - B. `images/foto.jpg`
    - C. `images\foto.jpg`
    - D. `../images/foto.jpg`

    **2. Wat betekent `../` aan het begin van een path?**

    - A. Ga één map omlaag
    - B. Ga naar het bureaublad
    - C. Ga naar internet
    - D. Ga één map omhoog

    ??? antwoord "Bekijk de antwoorden"
        **1. B – `images/foto.jpg`.** Je schrijft eerst de naam van de map, dan een schuine streep en dan de bestandsnaam. De streep `\` hoort niet in een path. Met `../` ga je één map omhoog, maar de map `images` staat naast `index.html`.

        **2. D – ga één map omhoog.** Je gebruikt `../` als het bestand dat je zoekt niet in de map van je HTML-bestand staat en ook niet in een submap daarvan.

!!! opdracht "6. Zet je foto in een eigen map"
    Ongeveer 10 minuten · Je werkt in: `opdracht-6`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-5` naar `opdracht-6`.
    2. Maak in `opdracht-6` een map `images`.
    3. Zet een foto in die map. Gebruik in de bestandsnaam alleen kleine letters en geen spaties.
    4. Zet de foto met `<img>` op `index.html`. Geef de foto een alt-tekst.
    5. Zie je alleen je alt-tekst? Controleer dan de zes oorzaken uit de tabel hierboven.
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
        Je ziet je foto op de pagina. Het bestand staat in de map `images`.

=== blok-7 | De navbar
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **navbar** (navigation bar) | menubalk | Een balk met links naar de pagina's van je site. |
    | **active** | actief | De naam van de class die je geeft aan de link van de pagina die nu open is. |

## Een menu is een lijst met links

Een menu maak je met tags die je al kent. Je zet een lijst met links in een `<nav>`.
{: .sub}

1. **De `<nav>` is de container van het menu.** Met deze tag geef je aan dat de links in de container het menu vormen.
2. **De `<ul>` is de lijst.** Je maakt deze lijst op dezelfde manier als de lijst met je hobby's. In blok 8 haal je de bolletjes weg.
3. **In elke `<li>` staat een `<a>`.** Elk onderdeel van de lijst is een link naar een pagina van je site.

```html
<nav>
  <ul>
    <li><a href="index.html">Home</a></li>
    <li><a href="hobbys.html">Hobby's</a></li>
    <li><a href="contact.html">Contact</a></li>
  </ul>
</nav>
```

```demo titel="Zonder CSS ziet je menu eruit als een lijst met bolletjes. Dat klopt: de CSS maak je in blok 8."
<nav><ul><li><a href="#">Home</a></li><li><a href="#">Hobby's</a></li><li><a href="#">Contact</a></li></ul></nav>
```

!!! onthoud "Zet op elke pagina hetzelfde menu"
    Met hetzelfde menu op elke pagina kan je bezoeker altijd naar alle pagina's gaan. Kopieer daarom de hele `<nav>` van `index.html` naar je andere pagina's. Alleen de plek van `class="active"` is op elke pagina anders. Dat lees je hieronder.

## Laat zien welke pagina open is

Geef de link van de pagina die open is de class `active`. In blok 8 geef je deze class een eigen kleur. Je bezoeker ziet dan op welke pagina hij is. De rest van het menu is op elke pagina gelijk.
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

!!! tip "In welke volgorde werk je?"
    Kopieer eerst je `<nav>` naar alle pagina's. Zet daarna op elke pagina `class="active"` bij de link naar die pagina zelf. Op `hobbys.html` staat `class="active"` dus bij de link naar `hobbys.html`.

??? check "Check: de navbar"
    **1. Je menu is een `<nav>` met daarin een `<ul>`, en elk onderdeel van het menu is een `<li>`. Welke tag zet je in elke `<li>`, zodat de bezoeker erop kan klikken?**

    - A. Een `<ul>`
    - B. Een `<a>`
    - C. Een `<nav>`
    - D. Een `<div>`

    **2. In een menu geef je vaak één link een extra class, bijvoorbeeld `class="active"`. Waarom doe je dat?**

    - A. Omdat de link anders niet werkt
    - B. Om te laten zien welke pagina open is
    - C. Om de link in een nieuw tabblad te openen
    - D. Omdat elke link in HTML een class moet hebben

    ??? antwoord "Bekijk de antwoorden"
        **1. B – een `<a>`.** Een `<a>` is een link. De `<li>` is een onderdeel van de lijst en de link staat in dat onderdeel. De `<ul>` en de `<nav>` staan om de `<li>`'s heen.

        **2. B – om te laten zien welke pagina open is.** De link werkt ook zonder deze class. Met de class kun je de link in je CSS een andere kleur geven dan de andere links.

!!! opdracht "7. Bouw je menu op alle pagina's"
    Ongeveer 15 minuten · Je werkt in: `opdracht-7`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-6` naar `opdracht-7`.
    2. Maak een derde pagina `contact.html` met de boilerplate en een `<h1>`. Koppel `style.css` in de `<head>`.
    3. Maak op `index.html` onder je `<header>` een `<nav>`. Zet daarin een `<ul>` met drie `<li>`'s. Zet in elke `<li>` een link.
    4. Kopieer de hele `<nav>` naar `hobbys.html` en `contact.html`.
    5. Geef op elke pagina de link naar die pagina zelf de class `active`.
    6. Test je menu: klik vanaf elke pagina naar elke andere pagina.

    ??? hint "Codehint (niet het antwoord)"
        ```html
        <nav>
          <ul>
            <li><a href="index.html" class="active">Home</a></li>
          </ul>
        </nav>
        ```

    !!! klaar "Je bent klaar als:"
        Je kunt vanaf elke pagina naar elke andere pagina klikken. Het menu ziet er nog uit als een lijst met bolletjes. Dat klopt, want de styling maak je in blok 8.

=== blok-8 | Navbar stylen
!!! vakterm "Nieuwe vakterm"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **hover** | zweven | Je muis staat op een element, maar je klikt niet. In CSS geef je met `:hover` aan hoe het element er dan uitziet. |

## Van lijst naar navbar

Met drie declarations maak je van je lijst met bolletjes een navbar.
{: .sub}

1. **`list-style: none`** haalt de bolletjes voor je `<li>`'s weg.
2. **`padding: 0`** haalt de lege ruimte links van de lijst weg. De browser geeft een lijst standaard `padding` aan de linkerkant.
3. **`display: inline-block`** zet de `<li>`'s naast elkaar in plaats van onder elkaar. Deze declaration heb je in module 1 ook bij je knop gebruikt.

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

!!! let-op "Wat betekent de spatie in `nav ul`?"
    Een spatie tussen twee selectors betekent "binnen". De selector `nav ul` geldt dus voor elke `<ul>` die in een `<nav>` staat. Je lijst met hobby's verandert dan niet. Schrijf je alleen `ul`, dan geldt de rule voor alle lijsten op je site.

## Kleur, hover en de actieve pagina

Met de CSS hieronder zien de links in je navbar eruit als knoppen.
{: .sub}

1. **`text-decoration: none`** haalt de streep onder je links weg.
2. **`padding`** maakt ruimte om de tekst van de link. Daardoor is de knop groter en kun je er makkelijker op klikken.
3. **`nav a:hover`** bepaalt hoe een link eruitziet als je muis erop staat.
4. **`.active`** bepaalt hoe de link van de open pagina eruitziet.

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

```demo titel="Beweeg je muis over Hobby's of Contact. De achtergrondkleur verandert."
<style>nav{background:#1B1F3B;padding:10px}nav ul{list-style:none;padding:0;margin:0}nav li{display:inline-block;margin-right:15px}nav a{color:#fff;text-decoration:none;padding:10px 15px}nav a:hover{background-color:#2965F1}.active{background-color:#E44D26}</style>
<nav><ul><li><a class="active" href="#">Home</a></li><li><a href="#">Hobby's</a></li><li><a href="#">Contact</a></li></ul></nav>
```



??? check "Check: navbar stylen"
    **1. Je menu is een `<ul>`, en voor elke link staat nog een bolletje. Met welke declaration haal je die bolletjes weg?**

    - A. `text-decoration: none`
    - B. `list-style: none`
    - C. `display: none`
    - D. `padding: 0`

    **2. Wat betekent de spatie in `nav a { }`?**

    - A. De rule geldt voor de `<nav>` en voor alle links op de pagina.
    - B. De rule geldt voor alle links die in een `<nav>` staan.
    - C. De rule geldt voor links met de class `nav`.
    - D. De spatie is een typefout.

    ??? antwoord "Bekijk de antwoorden"
        **1. B – `list-style: none`.** `text-decoration` haalt de streep onder een link weg. `display: none` laat het hele menu verdwijnen. `padding: 0` haalt alleen de lege ruimte links van de lijst weg.

        **2. B – de rule geldt voor alle links die in een `<nav>` staan.** Een spatie tussen twee selectors betekent "binnen". De links in je menu krijgen de styling, maar de links in je `<footer>` niet.

!!! opdracht "8. Maak van je lijst een navbar"
    Ongeveer 15 minuten · Je werkt in: `opdracht-8`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-7` naar `opdracht-8`.
    2. Geef `nav` een achtergrondkleur en `padding: 10px`.
    3. Haal bij `nav ul` met `list-style` de bolletjes weg. Haal met `padding` de lege ruimte links van de lijst weg.
    4. Zet de `<li>`'s in je menu naast elkaar met `display: inline-block`.
    5. Haal de streep onder de links in je menu weg. Geef deze links een tekstkleur en `padding`.
    6. Maak een rule voor `nav a:hover` en een rule voor `.active`. Geef beide rules een eigen achtergrondkleur.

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
        Bovenaan elke pagina staat een gekleurde balk met je drie links naast elkaar. Aan de kleur van de links zie je welke pagina open is. Een link verandert van kleur als je muis erop staat.

=== eindopdracht | Eindopdracht
!!! opdracht eind "Maak je eigen mini-site"
    Je werkt in je map `eindopdracht`. Kopieer eerst alle bestanden en mappen uit `opdracht-8` naar `eindopdracht`.
    {: .meta}

    **In je map `eindopdracht` staan:**

    - `index.html`, `hobbys.html` en `contact.html`
    - Eén `style.css`, gekoppeld in de `<head>` van elke pagina
    - Een map `images` met minstens één foto
    {: .checklist}

    **Op elke pagina staan:**

    - Een `<header>`, een `<main>` en een `<footer>`
    - Dezelfde `<nav>` met drie links naast elkaar
    - De class `active` op de link van de pagina die open is
    {: .checklist}

    **Op minstens één van je pagina's staan:**

    - Minstens twee cards, gemaakt met een `<div>` of een `<section>`
    - Een foto uit de map `images`, met een alt-tekst
    - Een anchor link naar je `<footer>`. De `<footer>` heeft daarvoor een `id`.
    {: .checklist}

    !!! klaar "Je bent klaar als:"
        Je hebt alles uit de lijsten hierboven gemaakt. Je kunt vanaf elke pagina naar elke andere pagina klikken. Aan de kleur in het menu zie je welke pagina open is. Klik je op de anchor link, dan zie je je `<footer>`. Gebeurt er bij die link niets? Dan past je hele pagina nog op één scherm.

    !!! tip "Bonus (niet verplicht)"
        Geef je cards een schaduw (shadow) met `box-shadow: 0 2px 8px gray;`. Je kunt ook de tekst in je `<footer>` in het midden zetten met `text-align: center;`.

Alle onderdelen van de eindopdracht heb je al geoefend in de mini-opdrachten. Je mag je eigen mini-opdrachten erbij houden.

## Inleveren

Maak een zip-bestand van de hele map `module2-jouwnaam`. In deze map staan de mappen `opdracht-1` tot en met `opdracht-8` en de map `eindopdracht`. Geef het zip-bestand de naam `module2-jouwnaam.zip`.

**Checklist: vink af voordat je inlevert**

- In de map `module2-jouwnaam` staan de mappen `opdracht-1` tot en met `opdracht-8`.
- In de map `eindopdracht` staan drie HTML-bestanden, `style.css` en de map `images` met je foto.
- `style.css` is gekoppeld in de `<head>` van elke pagina.
- Op elke pagina staat hetzelfde menu. Alleen `class="active"` staat op elke pagina bij een andere link.
- Alle namen van mappen en bestanden zijn met kleine letters geschreven.
- Alle bestanden zijn opgeslagen met Ctrl + S.
- Elke pagina opent goed met Live Server.
{: .checklist}

!!! tip "Zo maak je een zip"
    Rechtsklik op de map `module2-jouwnaam` en kies **Comprimeren naar > ZIP-bestand**. Op oudere Windows: **Kopiëren naar > Gecomprimeerde map**.

!!! tip "Werk je thuis?"
    Je hebt alleen VS Code en een browser nodig, zoals Chrome of Edge. Kom je er niet uit? Schrijf je vraag dan op en stel hem in de les.

Weet je niet zeker of een opdracht af is? Lees dan bij die opdracht de tekst onder **Je bent klaar als**.

=== werkt-het-niet | Debugging: werkt het niet?
Werkt je site niet zoals je wilt? Controleer dan eerst deze zes punten. Dit zijn fouten die vaak voorkomen bij een site met meerdere bestanden.
{: .sub}

1. **Heb je alle bestanden opgeslagen?** Met Ctrl + S sla je alleen het bestand op dat je nu open hebt. Heb je meer bestanden veranderd? Sla die bestanden dan ook op. Je kunt ook op Ctrl + K drukken en daarna op S. Dan sla je alle bestanden in één keer op.
2. **Klopt de bestandsnaam precies?** Op internet zijn `hobbys.html` en `Hobbys.html` twee verschillende bestanden. Op je eigen laptop werkt een verkeerde hoofdletter vaak wel, maar op internet niet. Gebruik daarom altijd kleine letters.
3. **Is `style.css` gekoppeld in de `<head>` van elke pagina?** Zie je op een pagina je eigen kleuren niet? Dan ontbreekt waarschijnlijk de link-tag naar `style.css` in de `<head>` van die pagina.
4. **Klopt het path naar je foto?** Staat de foto in de map `images`, dan is het path `images/foto.jpg`.
5. **Heeft elke opening tag een closing tag, en is de nesting goed?** Sla je bestand op, zodat Prettier de indentation verbetert. Ziet de indentation er vreemd uit? Dan staat daar waarschijnlijk de fout.
6. **Staat er achter elke declaration een puntkomma?** Als je een puntkomma vergeet, werkt ook de declaration eronder niet.

!!! tip "Werkt je site nog steeds niet?"
    Vraag eerst een klasgenoot om mee te kijken. Vraag daarna je docent om hulp. Werk je zelfstandig? Vergelijk je code dan met de voorbeelden op de pagina Naslag.

=== naslag | Naslag
## HTML

Op deze pagina staat alle nieuwe code van module 2 bij elkaar. Gebruik de pagina om op te zoeken hoe je iets schrijft.
{: .sub}

De nieuwe tags van module 2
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
    Dezelfde class mag je aan meerdere elementen geven. Hetzelfde `id` mag maar één keer op een pagina voorkomen. In je HTML schrijf je `class="card"` en `id="contact"`, zonder punt of hekje. In je CSS schrijf je `.card` en `#contact`.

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

!!! onthoud "Drie soorten selectors"
    Voor een class schrijf je een punt: `.card`. Voor een `id` schrijf je een hekje: `#contact`. Voor een tagnaam schrijf je geen teken: `nav`. Een spatie tussen twee selectors betekent "binnen". De selector `nav a` geldt dus voor alle links in een `<nav>`.

!!! tip "Zo koppel je je CSS aan al je pagina's"
    Zet `<link rel="stylesheet" href="style.css">` in de `<head>` van elke pagina. Zorg dat `style.css` in dezelfde map staat als je pagina's.

=== vaktermen | Vaktermen
Leer vooral de Engelse vakterm. De vertaling helpt je om de term te begrijpen, maar in je werk gebruik je de Engelse vakterm. De termen van module 1 staan op de pagina Vaktermen van module 1.
{: .sub}

!!! vakterm "De belangrijkste vaktermen van module 2"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **indentation** | inspringing | De ruimte aan het begin van een regel code. Je maakt die ruimte met de Tab-toets. Door de indentation zie je welk element in een ander element staat. |
    | **container** | houder, doos | Een element waarin je andere elementen zet, bijvoorbeeld een `<div>`. |
    | **card** | kaart | Een vak op je pagina met informatie die bij elkaar hoort, bijvoorbeeld een heading met een alinea. |
    | **nesting** | nesten | Een element in een ander element zetten. Het binnenste element is dan genest. |
    | **semantic HTML** | HTML met betekenis | HTML met tags waarvan de naam aangeeft wat voor inhoud erin staat, zoals `<header>` en `<nav>`. |
    | **header** | bovenkant | Het bovenste deel van je pagina, meestal met je naam of een logo. |
    | **footer** | onderkant, voettekst | Het onderste deel van je pagina, bijvoorbeeld met je mailadres. |
    | **id** (identifier) | uniek kenmerk | Een naam die je aan één element geeft. Hetzelfde `id` mag maar één keer op een pagina voorkomen. |
    | **homepage** | startpagina | De eerste pagina van je site. Dat is `index.html`. |
    | **path** | pad, route | De route naar een bestand, bijvoorbeeld `images/foto.jpg`. Een path bestaat uit namen van mappen en de naam van het bestand. |
    | **navbar** (navigation bar) | menubalk | Een balk met links naar de pagina's van je site. |
    | **hover** | zweven | Je muis staat op een element, maar je klikt niet. In CSS geef je met `:hover` aan hoe het element er dan uitziet. |

## Andere vaktermen in deze module

Deze termen kom je in module 2 ook tegen. Je hoeft ze niet uit je hoofd te leren, maar je kunt ze hier opzoeken.
{: .sub}

| Vakterm | Vertaling | Uitleg |
|---|---|---|
| **format** | netjes opmaken | Je code automatisch overzichtelijk laten neerzetten, met de juiste indentation. Dat doet Prettier voor je. |
| **div** (division) | deel, vak | Een container waarmee je elementen groepeert. De naam `div` zegt niets over de inhoud. |
| **nav** (navigation) | navigatie | Het deel van je pagina met het menu. |
| **main** | hoofddeel | Het deel met de belangrijkste inhoud van je pagina. |
| **section** | deel, sectie | Een deel van je pagina over één onderwerp, met een eigen heading. |
| **screen reader** | schermlezer | Een programma dat een pagina voorleest aan blinde bezoekers. |
| **anchor link** | ankerlink | Een link naar een plek op dezelfde pagina. |
| **subfolder** | submap | Een map in een andere map, zoals `images`. |
| **active** | actief | De naam van de class die je geeft aan de link van de pagina die nu open is. |
| **index** | inhoudsopgave | Komt voor in `index.html`, de vaste bestandsnaam van een homepage. |
| **list-style** | stijl van de lijst | De property waarmee je de bolletjes van een lijst weghaalt. |
| **inline-block** | vak in de regel | De value die elementen naast elkaar zet, met eigen `padding` en `margin`. |
| **shadow** | schaduw | Komt voor in `box-shadow`. In module 3 leer je er meer over. |
