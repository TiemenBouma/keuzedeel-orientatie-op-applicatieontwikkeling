---
nr: 4
titel: Layout met flexbox
kort: Cards in een rij, je naam links en je menu rechts, en op een telefoon alles onder elkaar.
tags: css display: flex; | css gap: | css justify-content: | css @media
---

=== start | Start
## Dit ga je maken

Aan het eind van deze module staan je naam en je menu naast elkaar en staan je cards in een rij. Je site is dan ook responsive. Dat betekent dat de indeling van je site zich aanpast aan de breedte van het scherm, bijvoorbeeld op een telefoon.

| Wat zie je? | Hoe doe je dat? |
|---|---|
| Je naam links, je menu rechts | `display: flex` en `justify-content` |
| Cards naast elkaar | `display: flex` en `gap` |
| Een foto naast je tekst | `align-items: center` |
| Alles onder elkaar op een telefoon | een media query |

```demo titel="Zo kan je site er aan het eind uitzien"
<style>
header{display:flex;justify-content:space-between;align-items:center;background:#1B1F3B;color:#fff;padding:10px 16px;border-radius:8px}
header h1{margin:0;font-size:18px}
nav{display:flex;gap:6px}
nav a{color:#fff;text-decoration:none;padding:4px 10px;border-radius:6px;font-size:14px}
nav a.active{background:#E44D26}
.cards{display:flex;gap:12px;margin:14px 0}
.card{flex:1;background:#E8EAF6;border-radius:8px;padding:10px}
.card h2{font-size:15px;margin:0 0 4px}.card p{margin:0;font-size:13px}
.profile{display:flex;align-items:center;gap:14px}
.photo{width:90px;height:70px;background:#c5cae9;border-radius:8px;display:grid;place-items:center;font-size:12px}
footer{display:flex;justify-content:space-between;margin-top:14px;font-size:13px;color:#5b6075}
</style>
<header><h1>Sam Jansen</h1><nav><a class="active">Home</a><a>Hobby's</a><a>Contact</a></nav></header>
<div class="cards"><div class="card"><h2>Gamen</h2><p>Elke vrijdag</p></div><div class="card"><h2>Fietsen</h2><p>Rondje Utrecht</p></div><div class="card"><h2>School</h2><p>ICT niveau 2</p></div></div>
<div class="profile"><div class="photo">foto</div><p>Ik ben Sam. Ik woon in Utrecht en fiets elke dag naar school.</p></div>
<footer><span>sam@mail.nl</span><span>Utrecht</span><span>© 2026 Sam Jansen</span></footer>
```

!!! tip "Wil je iets terugkijken?"
    Op de pagina's Naslag van [module 1](../module-1/naslag.html), [module 2](../module-2/naslag.html) en [module 3](../module-3/naslag.html) staat alle code van die modules bij elkaar. Je mag deze pagina's bij alle opdrachten gebruiken.

## Zo werk je

Voor deze module maak je in Documenten een nieuwe map: `module4-jouwnaam`. In die map zet je de mappen `opdracht-1` tot en met `opdracht-8` en de map `eindopdracht`. Dat doe je in opdracht 1.

In deze module werk je verder aan de site die je in module 3 hebt gemaakt. In `opdracht-1` zet je daarom een kopie van je eindopdracht van module 3. Vanaf opdracht 2 begin je steeds met een kopie van je vorige opdracht: je kopieert alle bestanden en mappen uit de vorige opdrachtmap naar de volgende opdrachtmap.

In deze module verander je vooral je `style.css`. In een paar opdrachten verander je ook je HTML.

De blokken zijn op dezelfde manier opgebouwd. Je leest eerst de **uitleg**. Daarna beantwoord je de vragen bij de **check**. Zo weet je of je de uitleg begrijpt. Tot slot maak je een **mini-opdracht** in VS Code.

| Blok | Onderwerp |
|---|---|
| 1 | `block` en `inline` |
| 2 | `display: flex` |
| 3 | `gap` en `flex-direction` |
| 4 | `justify-content` |
| 5 | `align-items` |
| 6 | Cards in een rij |
| 7 | Header en menu |
| 8 | Responsive: je site op een telefoon |

=== blok-1 | `block` en `inline`
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **layout** | indeling | De indeling van je pagina: welke elementen naast elkaar staan en welke onder elkaar. |
    | **flexbox** (flexible box) | flexibele doos | Een onderdeel van CSS waarmee je elementen naast elkaar of onder elkaar zet en de ruimte ertussen verdeelt. |
    | **block** | blok | Een element dat de hele breedte inneemt, zoals een `<div>`. Het volgende element staat eronder. |
    | **inline** | in de regel | Een element dat zo breed is als de inhoud, zoals een `<a>`. Het volgende inline-element staat ernaast. |

## Waarom staan je cards onder elkaar?

Op je site van module 3 staan je cards onder elkaar. Je links in een zin staan naast elkaar. Dat komt doordat er twee soorten elementen zijn: block-elementen en inline-elementen.
{: .sub}

1. **Een block-element neemt de hele breedte in.** Het volgende element staat daarom op een nieuwe regel. Voorbeelden zijn `<div>`, `<p>`, `<h1>` en `<section>`.
2. **Een inline-element is zo breed als de inhoud.** Het volgende inline-element staat ernaast. Voorbeelden zijn `<a>`, `<img>` en `<span>`.
3. **Met de property `display` verander je dit gedrag.** In module 2 heb je bijvoorbeeld `display: inline-block` gebruikt om de onderdelen van je menu naast elkaar te zetten.

```demo titel="De block-elementen staan onder elkaar. De inline-elementen staan naast elkaar."
<style>.b{background:#E8EAF6;padding:6px 10px;margin:4px 0;border-radius:6px}.i{background:#ffe0d6;padding:4px 8px;border-radius:6px}</style>
<div class="b">div</div><div class="b">p</div><div class="b">section</div>
<p><span class="i">a</span> <span class="i">img</span> <span class="i">span</span></p>
```

!!! tip "Zoek op of een element `block` of `inline` is"
    Kies in de DevTools een element en open het tabblad Computed. Typ in het zoekvak (Filter) het woord `display`. Je ziet nu de value van `display` voor dat element.

??? check "Check: `block` en `inline`"
    **1. Je hebt drie `<div>`'s achter elkaar in je HTML, met in elke `<div>` een card. In je CSS staat nog geen `display` of `flex`. Hoe staan de `<div>`'s op je pagina?**

    - A. Naast elkaar
    - B. Onder elkaar
    - C. Over elkaar heen
    - D. In twee kolommen

    **2. Welk element is een inline-element?**

    - A. `<div>`
    - B. `<p>`
    - C. `<a>`
    - D. `<section>`

    ??? antwoord "Bekijk de antwoorden"
        **1. B – onder elkaar.** Een `<div>` is een block-element en neemt de hele breedte in. De volgende `<div>` staat daarom op een nieuwe regel. Wil je de `<div>`'s naast elkaar zetten, dan heb je daar CSS voor nodig.

        **2. C – `<a>`.** Een link kan midden in een zin staan en is zo breed als de tekst van de link. `<div>`, `<p>` en `<section>` zijn block-elementen. Die nemen de hele breedte in.

!!! opdracht "1. Zet je werkmap klaar en zoek block- en inline-elementen"
    Ongeveer 10 minuten · Je werkt in: `opdracht-1`
    {: .meta}

    1. Maak in Documenten een map `module4-jouwnaam`. Maak daarin de mappen `opdracht-1` tot en met `opdracht-8` en de map `eindopdracht`.
    2. Kopieer alle bestanden en mappen uit de map `eindopdracht` van module 3 naar `opdracht-1`.
    3. Open `module4-jouwnaam` in VS Code en start Live Server op `index.html`.
    4. Druk op F12 en kies met het icoon met het pijltje een card. Open het tabblad Computed en typ in het zoekvak (Filter) het woord `display`. Lees of de card `block` of `inline` is.
    5. Doe hetzelfde voor een link in je menu en voor je foto.
    6. Schrijf bovenaan in `style.css` een comment. Noem daarin drie block-elementen en drie inline-elementen. Een comment staat tussen `/*` en `*/`.

    ??? hint "Codehint (niet het antwoord)"
        ```css
        /* block: div, ...
           inline: ... */
        ```

    !!! klaar "Je bent klaar als:"
        In `opdracht-1` staat een kopie van je site van module 3 en die site werkt. Bovenaan in `style.css` staat een comment met drie block-elementen en drie inline-elementen.

=== blok-2 | `display: flex`
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **container** | houder, doos | Een element waarin andere elementen staan. Bij flexbox is de container het element met `display: flex`. |
    | **item** | onderdeel | Een element dat direct in een flex container staat. |
    | **parent** | ouder | Het element waar een ander element direct in staat. Een `<ul>` is bijvoorbeeld de parent van de `<li>`'s. |
    | **child** (meer dan één: children) | kind | Een element dat direct in een ander element staat. Een `<li>` is bijvoorbeeld een child van de `<ul>`. |

## Elementen naast elkaar met flexbox

Met de declaration `display: flex` zet je elementen naast elkaar.
{: .sub}

1. **Zet een container om de elementen heen.** In het voorbeeld is dat de `<div>` met de class `cards`. In deze `<div>` staan de cards die naast elkaar moeten komen.
2. **Geef de container `display: flex`.** Je zet deze declaration dus bij `.cards` en niet bij `.card`.
3. **De elementen in de container staan nu naast elkaar.** Een element dat direct in de container staat, heet een child van de container. De container is dan de parent. Bij flexbox noem je de children ook items.

```html
<div class="cards">
  <div class="card">Gamen</div>
  <div class="card">Fietsen</div>
</div>
```

```css
.cards {
  display: flex;
}
```

<div class="naast" markdown>

```demo titel="Zonder `flex`"
<style>.card{background:#E8EAF6;padding:8px 12px;border-radius:6px;margin:4px;font-weight:bold}</style>
<div class="cards"><div class="card">Gamen</div><div class="card">Fietsen</div></div>
```

```demo titel="Met `display: flex`"
<style>.cards{display:flex}.card{background:#E8EAF6;padding:8px 12px;border-radius:6px;margin:4px;font-weight:bold}</style>
<div class="cards"><div class="card">Gamen</div><div class="card">Fietsen</div></div>
```

</div>

!!! onthoud "`display: flex` zet je op de container"
    Het element met `display: flex` is de container. De elementen die direct in de container staan, zijn de items.

## Alleen de children van de container zijn items

Flexbox verandert alleen de plaats van de elementen die direct in de container staan.
{: .sub}

1. **De cards zijn items.** Ze staan direct in de container `.cards` en komen daarom naast elkaar te staan.
2. **De inhoud van een card verandert niet.** De `<h2>` en de `<p>` staan in een card en niet direct in `.cards`. Het zijn dus geen items van `.cards`. Ze staan nog steeds onder elkaar.
3. **De items zijn even hoog.** Alle items worden zo hoog als het hoogste item. Een card met weinig tekst is daardoor even hoog als een card met veel tekst.

```demo titel="De container `.cards` heeft een blauwe rand. De cards zijn de items en hebben een oranje rand."
<style>.cards{display:flex;gap:10px;border:2px dashed #2965F1;padding:8px;border-radius:8px}.card{flex:1;background:#E8EAF6;border:2px solid #E44D26;padding:8px;border-radius:6px}h2{font-size:15px;margin:0 0 4px}p{margin:0;font-size:13px}</style>
<div class="cards"><div class="card"><h2>Gamen</h2><p>Elke vrijdag met vrienden online.</p></div><div class="card"><h2>Fietsen</h2><p>Kort.</p></div></div>
```

## Flexbox bekijken in de DevTools

De DevTools laten zien welke elementen een flex container zijn en hoe de ruimte is verdeeld.
{: .sub}

1. **Open de DevTools en ga naar het tabblad Elements.** Achter elk element met `display: flex` staat het label `flex`.
2. **Klik op het label `flex`.** Op je pagina zie je nu paarse lijnen om de container en om elk item.
3. **Zoek bij Styles de declaration `display: flex`.** Naast deze declaration staat een klein icoon met blokjes. Klik op dat icoon om de flex-knoppen te openen.
4. **Probeer de flex-knoppen uit.** Met deze knoppen verander je de values van bijvoorbeeld `justify-content` en `align-items`. Deze properties leer je in blok 4 en 5.

??? check "Check: `display: flex`"
    **1. Je wilt drie cards naast elkaar zetten. De cards staan samen in één `<div>`. Waar zet je `display: flex`?**

    - A. Op elke card
    - B. Op de `<div>` om de cards
    - C. In de `<head>`
    - D. Op de `<footer>`

    **2. In een card staan een `<h2>` en een `<p>`. De `<div>` om de cards heeft `display: flex`. Hoe staan de `<h2>` en de `<p>`?**

    - A. Naast elkaar
    - B. Onder elkaar
    - C. Ze verdwijnen
    - D. Over elkaar

    ??? antwoord "Bekijk de antwoorden"
        **1. B – op de `<div>` om de cards.** Je zet `display: flex` op de container. De elementen die direct in de container staan, komen dan naast elkaar. Zet je `display: flex` op een card, dan komt de inhoud van die card naast elkaar.

        **2. B – onder elkaar.** Alleen de cards staan direct in de container, dus alleen de cards zijn items. De `<h2>` en de `<p>` staan in een card. Voor deze elementen verandert er niets.

!!! opdracht "2. Zet je cards naast elkaar"
    Ongeveer 20 minuten · Je werkt in: `opdracht-2`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-1` naar `opdracht-2`.
    2. Maak op `hobbys.html` voor elke hobby een card. Een card is een `<div>` met de class `card`. Zet in elke card een `<h2>` met de naam van de hobby en een `<p>` met een zin over de hobby. Maak minstens vier cards. Haal daarna je oude lijst met hobby's weg.
    3. Maak op `contact.html` één card met je contactgegevens, bijvoorbeeld je mailadres en je stad.
    4. Zet op alle drie je pagina's een `<div>` met de class `cards` om je cards heen.
    5. Maak in `style.css` een rule voor `.cards` met `display: flex`. Sla het bestand op en controleer of je cards naast elkaar staan.
    6. Klik in de DevTools op het label `flex` achter je `<div class="cards">`. Bekijk de paarse lijnen op je pagina.

    ??? hint "Codehint (niet het antwoord)"
        ```html
        <footer class="row">
          <p>...</p>
          <p>...</p>
        </footer>
        ```
        ```css
        .row {
          display: ...;
        }
        ```

    !!! klaar "Je bent klaar als:"
        Op `hobbys.html` staan minstens vier cards met hobby's. Op `contact.html` staat een card met je contactgegevens. Op alle drie je pagina's staan je cards in een `<div>` met de class `cards`. De cards staan naast elkaar, maar er is nog geen ruimte tussen. Die ruimte maak je in opdracht 3.

=== blok-3 | `gap` en `flex-direction`
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **gap** | tussenruimte | De ruimte tussen de items in een flex container. |
    | **row** | rij | De items staan in een rij naast elkaar. |
    | **column** | kolom | De items staan in een kolom onder elkaar. |
    | **direction** | richting | Komt voor in `flex-direction`: `row` of `column`. |
    | **default** | standaard | De value die de browser gebruikt als je zelf geen value opgeeft. |
    | **main axis** | hoofdrichting | De richting waarin de items staan. Bij `row` is dat van links naar rechts. Bij `column` is dat van boven naar beneden. |

## Ruimte tussen de items met `gap`

Met `gap` maak je ruimte tussen de items in een flex container.
{: .sub}

1. **Zet `gap` op de container.** Je schrijft `gap` in dezelfde rule als `display: flex`.
2. **Schrijf één getal op.** Met `gap: 20px` komt er tussen alle items 20 pixels ruimte.
3. **Aan de buitenkant komt geen extra ruimte.** Links van het eerste item en rechts van het laatste item verandert er niets.

```css
.cards {
  display: flex;
  gap: 20px;
}
```

<div class="naast" markdown>

```demo titel="Zonder `gap`"
<style>.k{display:flex;border:2px dashed #b8bddc}.k div{flex:1;background:#E8EAF6;border:1px solid #b8bddc;padding:10px;text-align:center}</style>
<div class="k"><div>card</div><div>card</div><div>card</div></div>
```

```demo titel="Met `gap: 20px`"
<style>.k{display:flex;gap:20px;border:2px dashed #b8bddc}.k div{flex:1;background:#E8EAF6;border:1px solid #b8bddc;padding:10px;text-align:center}</style>
<div class="k"><div>card</div><div>card</div><div>card</div></div>
```

</div>

!!! tip "Waarom gebruik je geen `margin`?"
    Met `margin` krijgen ook de eerste en de laatste card extra ruimte aan de buitenkant. De cards staan dan niet meer recht onder de rest van je pagina. Met `gap` heb je dat probleem niet.

## Naast elkaar of onder elkaar met `flex-direction`

Met `flex-direction` bepaal je of de items naast elkaar of onder elkaar staan.
{: .sub}

1. **Met `row` staan de items naast elkaar.** Dit is de default. Schrijf je geen `flex-direction` op, dan gebruikt de browser dus `row`.
2. **Met `column` staan de items onder elkaar.** In blok 8 gebruik je `column` om je cards op een telefoon onder elkaar te zetten.
3. **De richting waarin de items staan, heet de main axis.** Bij `row` loopt de main axis van links naar rechts. Bij `column` loopt de main axis van boven naar beneden.

```css
.cards {
  display: flex;
  flex-direction: column;
}
```

<div class="naast" markdown>

```demo titel="`flex-direction: row`"
<style>.k{display:flex;gap:8px}.k div{background:#E8EAF6;padding:8px 14px;border-radius:6px;font-weight:bold}</style>
<div class="k"><div>1</div><div>2</div><div>3</div></div>
```

```demo titel="`flex-direction: column`"
<style>.k{display:flex;flex-direction:column;gap:8px}.k div{background:#E8EAF6;padding:8px 14px;border-radius:6px;font-weight:bold}</style>
<div class="k"><div>1</div><div>2</div><div>3</div></div>
```

</div>

!!! tip "Waarom gebruik je flexbox als de elementen onder elkaar staan?"
    Zonder flexbox staan block-elementen ook onder elkaar. Met flexbox kun je daarnaast `gap` gebruiken en de items uitlijnen.

??? check "Check: `gap` en `flex-direction`"
    **1. Wat doet `gap: 20px` op een flex container?**

    - A. Er komt `20px` ruimte om de container heen.
    - B. Er komt `20px` ruimte tussen de items.
    - C. Elk item wordt `20px` breed.
    - D. De tekst in de items wordt `20px` groot.

    **2. Welke declaration op een flex container zet de items onder elkaar, in plaats van naast elkaar?**

    - A. `flex-direction: row;`
    - B. `flex-direction: column;`
    - C. `display: column;`
    - D. `direction: down;`

    ??? antwoord "Bekijk de antwoorden"
        **1. B – er komt `20px` ruimte tussen de items.** Met `gap` maak je alleen ruimte tussen de items. Ruimte om de container heen maak je met `margin`.

        **2. B – `flex-direction: column;`** Met `row` staan de items naast elkaar. `display: column` en `direction: down` bestaan niet. In de DevTools zie je bij die declarations een geel driehoekje.

!!! opdracht "3. Geef je cards ruimte"
    Ongeveer 10 minuten · Je werkt in: `opdracht-3`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-2` naar `opdracht-3`.
    2. Geef `.cards` een `gap` van `20px`.
    3. Zet op alle drie je pagina's twee extra alinea's in je `<footer>`: één met je stad en één met © 2026 en je naam.
    4. In je `<footer>` staan nu drie alinea's: je mailadres, je stad en © met je naam. Zet deze drie alinea's met flexbox naast elkaar. Gebruik ook een `gap`.
    5. Kies in de DevTools je `<div class="cards">` en voeg bij Styles `flex-direction: column` toe. Je cards staan nu onder elkaar.
    6. Ververs de pagina met F5. De wijziging uit de DevTools is dan weg en je cards staan weer naast elkaar.

    ??? hint "Codehint (niet het antwoord)"
        ```css
        .row {
          display: flex;
          gap: 40px;
        }
        ```

    !!! klaar "Je bent klaar als:"
        Er is ruimte tussen je cards. De drie alinea's in je `<footer>` staan naast elkaar, ook met ruimte ertussen.

=== blok-4 | `justify-content`
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **justify** | verdelen | Komt voor in `justify-content`: de property waarmee je de items over de main axis verdeelt. |
    | **space-between** | ruimte ertussen | Het eerste item staat helemaal links en het laatste item helemaal rechts. De lege ruimte wordt gelijk verdeeld tussen de items. |

## Items verdelen met `justify-content`

Met `justify-content` bepaal je waar de items in de rij staan en waar de lege ruimte komt. Je zet deze property op de container.
{: .sub}

1. **`flex-start`:** alle items staan links in de rij. Dit is de default.
2. **`center`:** alle items staan in het midden van de rij.
3. **`flex-end`:** alle items staan rechts in de rij.
4. **`space-between`:** het eerste item staat helemaal links en het laatste item helemaal rechts. De lege ruimte wordt gelijk verdeeld tussen de items.

```demo titel="Dezelfde drie items met vier values van `justify-content`"
<style>.r{display:flex;gap:6px;background:#f6f7fc;border:1px dashed #b8bddc;border-radius:6px;padding:6px;margin-bottom:8px}.r div{background:#2965F1;color:#fff;width:34px;text-align:center;border-radius:4px;padding:3px 0}small{display:block;font-family:Consolas,monospace;font-size:12px;color:#5b6075;margin-bottom:2px}</style>
<small>flex-start</small><div class="r" style="justify-content:flex-start"><div>1</div><div>2</div><div>3</div></div>
<small>center</small><div class="r" style="justify-content:center"><div>1</div><div>2</div><div>3</div></div>
<small>flex-end</small><div class="r" style="justify-content:flex-end"><div>1</div><div>2</div><div>3</div></div>
<small>space-between</small><div class="r" style="justify-content:space-between"><div>1</div><div>2</div><div>3</div></div>
```

!!! tip "Zie je geen verschil?"
    `justify-content` werkt alleen als er lege ruimte in de rij is. Vullen je items samen de hele rij, dan is er geen ruimte om te verdelen.

## `justify-content` op je eigen site

Op veel websites worden vooral `space-between` en `center` gebruikt.
{: .sub}

1. **Gebruik `space-between` om items over de hele breedte te verdelen.** Dat doe je bijvoorbeeld in een `<header>` met links de naam en rechts het menu.
2. **Gebruik `center` om items in het midden te zetten.** Dat doe je bijvoorbeeld bij een rij knoppen of bij één card.

```css
footer {
  display: flex;
  justify-content: space-between;
}
```

```demo titel="Een `<footer>` met `justify-content: space-between`"
<style>footer{display:flex;justify-content:space-between;background:#1B1F3B;color:#fff;padding:10px 14px;border-radius:6px;font-size:14px}</style>
<footer><span>sam@mail.nl</span><span>Utrecht</span><span>© 2026 Sam Jansen</span></footer>
```

!!! tip "Probeer de values uit in de DevTools"
    Kies in de DevTools je container. Klik bij Styles op het icoon naast `display: flex`. Klik daarna op de knoppen bij `justify-content`. Op je pagina zie je wat elke value doet.

??? check "Check: `justify-content`"
    **1. Je header heeft `display: flex`. Daarin staan je naam en je menu. Je wilt je naam helemaal links en je menu helemaal rechts. Welke value geef je aan `justify-content`?**

    - A. `center`
    - B. `flex-start`
    - C. `space-between`
    - D. `flex-end`

    **2. Je wilt met `justify-content` de items in een flex container verdelen. Waar zet je `justify-content`?**

    - A. Op de container
    - B. Op elk item
    - C. In de HTML
    - D. Bij `:hover`

    ??? antwoord "Bekijk de antwoorden"
        **1. C – `space-between`.** Het eerste item staat dan helemaal links en het laatste item helemaal rechts. Bij `flex-start` staan je naam en je menu allebei links. Bij `flex-end` staan ze allebei rechts.

        **2. A – op de container.** De properties `display: flex`, `gap` en `justify-content` bepalen de plaats van alle items samen. Daarom zet je ze op de container.

!!! opdracht "4. Verdeel de ruimte in je footer"
    Ongeveer 10 minuten · Je werkt in: `opdracht-4`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-3` naar `opdracht-4`.
    2. Kies in de DevTools je `<footer>`. Probeer met de flex-knoppen de values van `justify-content` uit.
    3. Zoek de value die de drie alinea's in je `<footer>` over de hele breedte verdeelt. Zet deze declaration in `style.css`.
    4. Zet met `justify-content` ook je cards in het midden van de rij. Dat doe je in de rule `.cards`.
    5. Bekijk `contact.html`. De card met je contactgegevens staat nu in het midden.
    6. Bekijk `index.html`. Je cards zijn zo breed als hun tekst. Is er lege ruimte in de rij, dan staan ook deze cards in het midden. In opdracht 6 maak je je cards breder.

    ??? hint "Codehint (niet het antwoord)"
        ```css
        .buttons {
          display: flex;
          justify-content: ...;
        }
        ```

    !!! klaar "Je bent klaar als:"
        De drie alinea's in je `<footer>` zijn verdeeld over de hele breedte. De card op `contact.html` staat in het midden.

=== blok-5 | `align-items`
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **cross axis** | dwarsrichting | De richting dwars op de main axis. Bij `row` is dat van boven naar beneden. |
    | **align** | uitlijnen | Komt voor in `align-items`: de property waarmee je de items op de cross axis uitlijnt. |
    | **stretch** | uitrekken | Alle items worden zo hoog als het hoogste item. |

## Uitlijnen met `align-items`

Met `align-items` bepaal je waar de items in de hoogte staan: bovenaan, in het midden of onderaan de rij. Je zet deze property op de container.
{: .sub}

1. **`stretch`:** alle items worden zo hoog als het hoogste item. Dit is de default.
2. **`flex-start`:** elk item houdt zijn eigen hoogte en staat bovenaan in de rij.
3. **`center`:** elk item houdt zijn eigen hoogte en staat in het midden van de hoogte.
4. **`flex-end`:** elk item houdt zijn eigen hoogte en staat onderaan in de rij.

```demo titel="Drie items van verschillende hoogte"
<style>.w{display:flex;gap:10px}.w>div{flex:1}.r{display:flex;gap:4px;height:80px;background:#f6f7fc;border:1px dashed #b8bddc;border-radius:6px;padding:4px}.r div{background:#2965F1;color:#fff;flex:1;text-align:center;border-radius:4px}.a{height:30px}.b{height:50px}.c{height:20px}small{display:block;font-family:Consolas,monospace;font-size:12px;color:#5b6075;margin-bottom:2px}</style>
<div class="w"><div><small>stretch</small><div class="r" style="align-items:stretch"><div>1</div><div>2</div><div>3</div></div></div>
<div><small>flex-start</small><div class="r" style="align-items:flex-start"><div class="a">1</div><div class="b">2</div><div class="c">3</div></div></div>
<div><small>center</small><div class="r" style="align-items:center"><div class="a">1</div><div class="b">2</div><div class="c">3</div></div></div>
<div><small>flex-end</small><div class="r" style="align-items:flex-end"><div class="a">1</div><div class="b">2</div><div class="c">3</div></div></div></div>
```

!!! onthoud "Het verschil tussen `justify-content` en `align-items`"
    Met `justify-content` verdeel je de items over de main axis. Bij een rij is dat van links naar rechts. Met `align-items` lijn je de items uit op de cross axis. Bij een rij is dat van boven naar beneden.

## Een foto naast een tekst

Met flexbox en `align-items: center` zet je een foto en een tekst naast elkaar. De tekst staat dan in het midden van de hoogte van de foto.
{: .sub}

1. **Zet een `<div>` om de foto en de tekst.** De `<div>` is de container. De `<img>` en de `<p>` zijn de items.
2. **Geef de container `align-items: center`.** Zonder deze declaration staat de tekst bovenaan naast de foto.
3. **Maak de foto kleiner met `max-width: 40%`.** De foto neemt dan niet meer dan 40% van de breedte in. Zo blijft er genoeg ruimte over voor de tekst.

```html
<div class="profile">
  <img src="images/sam.jpg" alt="Sam op de fiets">
  <p>Ik ben Sam ...</p>
</div>
```

```css
.profile {
  display: flex;
  align-items: center;
  gap: 20px;
}
.profile img {
  max-width: 40%;
}
```

```demo titel="Links staat de foto. De tekst staat ernaast, in het midden van de hoogte."
<style>.profile{display:flex;align-items:center;gap:20px}.photo{width:40%;height:110px;background:#c5cae9;border-radius:8px;display:grid;place-items:center;color:#5b6075}</style>
<div class="profile"><div class="photo">foto</div><p>Ik ben Sam. Ik woon in Utrecht en fiets elke dag naar school.</p></div>
```

!!! tip "Waarom zijn je cards even hoog?"
    De default van `align-items` is `stretch`. Omdat je bij `.cards` geen `align-items` hebt opgegeven, zijn al je cards zo hoog als de hoogste card.

??? check "Check: `align-items`"
    **1. Cards staan met `display: flex` naast elkaar in een rij. Ze zijn allemaal even hoog, ook de card met weinig tekst. Hoe komt dat?**

    - A. Door `gap`
    - B. Door `stretch`
    - C. Door `justify-content`
    - D. Door `max-width`

    **2. Een foto en een stuk tekst staan met `display: flex` naast elkaar. De tekst moet in de hoogte in het midden staan, naast de foto. Welke declaration zet je op de container?**

    - A. `justify-content: center;`
    - B. `text-align: center;`
    - C. `align-items: center;`
    - D. `margin: 0 auto;`

    ??? antwoord "Bekijk de antwoorden"
        **1. B – door `stretch`.** De default van `align-items` is `stretch`. Alle items worden dan zo hoog als het hoogste item. Met `gap` en `justify-content` verander je de ruimte in de breedte, niet de hoogte van de items.

        **2. C – `align-items: center;`** Met `align-items` bepaal je in een rij waar de items in de hoogte staan. Met `justify-content: center` zet je de items in de breedte in het midden. Met `text-align` zet je alleen de tekst in het midden van een element.

!!! opdracht "5. Zet een foto naast je tekst"
    Ongeveer 15 minuten · Je werkt in: `opdracht-5`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-4` naar `opdracht-5`.
    2. Schrijf op `index.html` een nieuwe alinea over jezelf, direct onder je foto. Zet een `<div>` om de foto en de alinea heen en geef deze `<div>` een eigen class.
    3. Geef deze `<div>` in `style.css` `display: flex` en een `gap`.
    4. Zorg dat de tekst in de hoogte in het midden naast de foto staat.
    5. Maak de foto in deze `<div>` kleiner met `max-width: 40%`.
    6. Kies in de DevTools op `hobbys.html` je `<div class="cards">` en voeg bij Styles `align-items: flex-start` toe. Je cards zijn nu niet meer even hoog als ze niet evenveel tekst hebben. Ververs daarna de pagina met F5.

    ??? hint "Codehint (niet het antwoord)"
        ```css
        .row {
          display: flex;
          align-items: ...;
        }
        .row img {
          max-width: ...;
        }
        ```

    !!! klaar "Je bent klaar als:"
        Op je homepage staan je foto en je tekst naast elkaar. De tekst staat in het midden van de hoogte. Je kunt uitleggen waarom je cards even hoog zijn.

=== blok-6 | Cards in een rij
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **wrap** | laten doorlopen | Komt voor in `flex-wrap: wrap`: items die niet meer in de rij passen, komen op een nieuwe rij te staan. |
    | **min-width** | minimale breedte | De kleinste breedte die een element mag hebben. Het element mag wel breder worden. |

## Te veel cards voor één rij

Met `flex-wrap` verdeel je de items over meerdere rijen als ze niet in één rij passen.
{: .sub}

1. **Standaard zet flexbox alle items in één rij.** Heb je veel cards, dan worden de cards heel smal.
2. **Met `flex-wrap: wrap` komt er een nieuwe rij.** Een item dat niet meer in de rij past, komt op de volgende rij te staan.
3. **De `gap` geldt ook tussen de rijen.** De ruimte tussen de rijen is even groot als de ruimte tussen de cards.

```css
.cards {
  display: flex;
  flex-wrap: wrap;
  gap: 20px;
}
```

<div class="naast" markdown>

```demo titel="Zonder `wrap` staan alle cards in één rij"
<style>.k{display:flex;gap:8px}.k div{background:#E8EAF6;padding:10px 0;min-width:0;flex:1;text-align:center;border-radius:6px;font-weight:bold}</style>
<div class="k"><div>1</div><div>2</div><div>3</div><div>4</div><div>5</div></div>
```

```demo titel="Met `wrap` staan de cards op twee rijen"
<style>.k{display:flex;flex-wrap:wrap;gap:8px}.k div{background:#E8EAF6;padding:10px 0;width:28%;text-align:center;border-radius:6px;font-weight:bold}</style>
<div class="k"><div>1</div><div>2</div><div>3</div><div>4</div><div>5</div></div>
```

</div>

!!! tip "Zo test je `flex-wrap`"
    Op een breed scherm passen je cards vaak in één rij. Maak je browservenster smaller. De cards die niet meer passen, komen dan op een nieuwe rij te staan.

## Items even breed maken met `flex: 1`

Met `flex: 1` verdeel je de breedte van de rij gelijk over de items.
{: .sub}

1. **Zet `flex: 1` op de items.** Je schrijft deze declaration dus bij `.card` en niet bij `.cards`. Elke card krijgt dan een even groot deel van de rij.
2. **Geef de items ook een `min-width`.** Met `min-width: 200px` wordt een card nooit smaller dan 200 pixels. Past een card niet meer in de rij, dan komt hij door `flex-wrap: wrap` op een nieuwe rij te staan.
3. **Met `flex: 2` krijgt een item een groter deel.** Een item met `flex: 2` krijgt een twee keer zo groot deel van de rij als een item met `flex: 1`.

```css
.card {
  flex: 1;
  min-width: 200px;
}
```

```demo titel="In de bovenste rij hebben alle items `flex: 1`. In de onderste rij heeft het eerste item `flex: 2`."
<style>.r{display:flex;gap:8px;margin-bottom:8px}.r div{background:#E8EAF6;padding:8px;text-align:center;border-radius:6px;font-family:Consolas,monospace;font-size:13px}</style>
<div class="r"><div style="flex:1">flex: 1</div><div style="flex:1">flex: 1</div><div style="flex:1">flex: 1</div></div>
<div class="r"><div style="flex:2;background:#ffe0d6">flex: 2</div><div style="flex:1">flex: 1</div><div style="flex:1">flex: 1</div></div>
```

!!! onthoud "Welke properties zet je op de container en welke op de items?"
    Op de container zet je `display`, `gap`, `justify-content`, `align-items` en `flex-wrap`. Op de items zet je `flex` en `min-width`.

??? check "Check: cards in een rij"
    **1. Wat doet `flex-wrap: wrap` op een flex container?**

    - A. Alle items worden even breed.
    - B. Items die niet meer in de rij passen, komen op een nieuwe rij te staan.
    - C. Er komt een rand om de items.
    - D. Lange woorden worden afgebroken.

    **2. Drie cards staan naast elkaar in een flex container en hebben alle drie `flex: 1`. Hoe breed worden ze?**

    - A. Alle cards worden even breed.
    - B. Elke card wordt `1` pixel breed.
    - C. De eerste card wordt het breedst.
    - D. Elke card wordt zo breed als het scherm.

    ??? antwoord "Bekijk de antwoorden"
        **1. B – items die niet meer in de rij passen, komen op een nieuwe rij te staan.** Even brede items maak je met `flex: 1`. Een rand maak je met `border`.

        **2. A – alle cards worden even breed.** Met `flex: 1` krijgt elke card een even groot deel van de rij. Het getal `1` is dus geen maat in pixels.

!!! opdracht "6. Verdeel je cards over meerdere rijen"
    Ongeveer 15 minuten · Je werkt in: `opdracht-6`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-5` naar `opdracht-6`.
    2. Maak `main` breder. Geef `main` daarvoor een `max-width` van `1000px`.
    3. Zorg dat cards die niet meer in de rij passen, op een nieuwe rij komen te staan. Dat doe je in de rule `.cards`.
    4. Geef `.card` de declaration `flex: 1` en een `min-width`.
    5. Staan de rijen te ver uit elkaar? Haal dan bij `.card` de `margin-top` en de `margin-bottom` weg. Geef `.cards` een `margin` van `20px 0`.
    6. Open `hobbys.html` en maak je browservenster smaller. Controleer of de cards op een nieuwe rij komen te staan.

    ??? hint "Codehint (niet het antwoord)"
        ```css
        .photo {
          flex: 1;
          min-width: 150px;
        }
        ```

    !!! klaar "Je bent klaar als:"
        Op `hobbys.html` staan je cards naast elkaar. Cards in dezelfde rij zijn even breed. Maak je het venster smaller, dan komen cards die niet meer passen op een nieuwe rij te staan.

=== blok-7 | Header en menu
## Je menu met flexbox

In module 2 heb je je menu met `display: inline-block` gemaakt. Met flexbox heb je minder CSS nodig en kun je de ruimte beter verdelen.
{: .sub}

1. **Zet `display: flex` op de `<ul>`.** De `<ul>` is dan de container en de `<li>`'s zijn de items. De `<li>`'s komen naast elkaar te staan.
2. **Zet een `gap` op de `<ul>`.** Met `gap` maak je de ruimte tussen de links. In module 2 deed je dat met `margin-right` bij elke `<li>`.
3. **Haal de oude rule `nav li` weg.** De declarations `display: inline-block` en `margin-right` heb je niet meer nodig.

De rule uit module 2. Deze rule haal je weg:
{: .bestandsnaam}

```css
nav li {
  display: inline-block;
  margin-right: 15px;
}
```

De nieuwe rule met flexbox:
{: .bestandsnaam}

```css
nav ul {
  list-style: none;
  padding: 0;
  margin: 0;
  display: flex;
  gap: 10px;
}
```

!!! tip "Waarom krijgt de `<ul>` `margin: 0`?"
    De browser geeft een `<ul>` standaard een `margin` aan de boven- en onderkant. Met `margin: 0` haal je die ruimte weg. Je menu wordt dan niet onnodig hoog.

## Je naam links en je menu rechts

Op veel websites staat links in de `<header>` een naam of logo en rechts het menu. Dat maak je met flexbox.
{: .sub}

!!! let-op "Verplaats eerst je `<nav>` naar je `<header>`"
    In module 2 stond je `<nav>` onder je `<header>`. Nu moet je `<nav>` **in** je `<header>` staan, direct onder je `<h1>`. Alleen elementen die direct in de `<header>` staan, zijn items van de `<header>`. Verplaats je `<nav>` op alle drie je pagina's.

    Staat de link Mail mij uit module 2 nog in je `<header>`? Verplaats deze link dan naar je `<main>`, bijvoorbeeld in een card. Anders is de link een derde item en komt hij tussen je naam en je menu te staan.

    ```html
    <header>
      <h1>Sam Jansen</h1>
      <nav>
        <ul>
          <li><a href="index.html" class="active">Home</a></li>
          ...
        </ul>
      </nav>
    </header>
    ```

1. **De `<header>` is de container.** De `<h1>` en de `<nav>` zijn de items.
2. **Met `justify-content: space-between` verdeel je de breedte.** Je naam staat links en je menu staat rechts.
3. **Met `align-items: center` lijn je de hoogte uit.** Je naam en je menu staan allebei in het midden van de hoogte van de `<header>`.

```css
header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
```

```demo titel="Een `<header>` met links de naam en rechts het menu"
<style>header{display:flex;justify-content:space-between;align-items:center;background:#1B1F3B;color:#fff;padding:12px 16px;border-radius:8px}h1{margin:0;font-size:20px}ul{list-style:none;padding:0;margin:0;display:flex;gap:10px}a{color:#fff;text-decoration:none;padding:4px 10px;border-radius:6px}a.active{background:#E44D26}</style>
<header><h1>Sam Jansen</h1><nav><ul><li><a class="active" href="#">Home</a></li><li><a href="#">Hobby's</a></li><li><a href="#">Contact</a></li></ul></nav></header>
```

!!! tip "Welke oude CSS haal je weg?"
    Heeft je `<header>` nog `text-align: center`? Die declaration kun je weghalen, want flexbox bepaalt nu waar je naam en je menu staan. Geef je `<h1>` ook `margin: 0`. Daarmee haal je de extra ruimte boven en onder je naam weg.

??? check "Check: header en menu"
    **1. Je menu-items (de `<li>`'s) stonden naast elkaar met `display: inline-block`. Nu zet je `display: flex` op `nav ul`, zodat `flex` de `<li>`'s naast elkaar zet. Welke declaration mag nu weg?**

    - A. `display: flex` bij `nav ul`
    - B. `display: inline-block` bij `nav li`
    - C. `list-style: none`
    - D. `color` bij `nav a`

    **2. Je header heeft `display: flex`. Je naam en je menu staan naast elkaar, maar niet op dezelfde hoogte. Welke declaration zet je op de header?**

    - A. `align-items: center;`
    - B. `justify-content: center;`
    - C. `text-align: center;`
    - D. `flex-wrap: wrap;`

    ??? antwoord "Bekijk de antwoorden"
        **1. B – `display: inline-block` bij `nav li`.** Door `display: flex` op de `<ul>` staan de `<li>`'s al naast elkaar. `list-style: none` heb je nog wel nodig, want anders zie je de bolletjes weer.

        **2. A – `align-items: center;`** Met `align-items` bepaal je in een rij waar de items in de hoogte staan. Met `justify-content: center` zet je je naam en je menu in de breedte in het midden.

!!! opdracht "7. Bouw je header met `flex`"
    Ongeveer 15 minuten · Je werkt in: `opdracht-7`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-6` naar `opdracht-7`.
    2. Verplaats op alle drie je pagina's je `<nav>` naar je `<header>`, direct onder je `<h1>`. Staat de link Mail mij nog in je `<header>`? Verplaats die link dan naar je `<main>`.
    3. Zet de links in je menu met flexbox naast elkaar en geef ze een `gap`. Haal de oude rule `nav li` weg.
    4. Zet in je `<header>` je naam links en je menu rechts.
    5. Zet je naam en je menu in het midden van de hoogte van je `<header>`.
    6. Haal `text-align: center` weg bij je `<header>`, als dat er staat. Geef je `<h1>` `margin: 0`.

    ??? hint "Codehint (niet het antwoord)"
        ```css
        footer {
          display: flex;
          justify-content: ...;
          align-items: ...;
        }
        ```

    !!! klaar "Je bent klaar als:"
        Op alle drie je pagina's staan je naam links en je menu rechts, op dezelfde hoogte. In je `style.css` staat geen `display: inline-block` meer voor je menu.

=== blok-8 | Responsive: je site op een telefoon
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **responsive** | past zich aan | Een responsive site past zich aan de breedte van het scherm aan. De site is dan goed te gebruiken op een laptop en op een telefoon. |
    | **media query** | vraag over het scherm | Een deel van je CSS dat alleen geldt bij een bepaalde schermbreedte. |
    | **breakpoint** | omslagpunt | De schermbreedte waarbij je layout verandert, zoals `600px`. |
    | **viewport** | zichtbaar deel | Het deel van het scherm waarin de browser je pagina laat zien. |
    | **device mode** | telefoonweergave | Een onderdeel van de DevTools waarmee je ziet hoe je site er op een telefoon uitziet. |

## Hoe ziet je site eruit op een telefoon?

Een site die er op een laptop goed uitziet, past vaak niet op een telefoon. Een site die zich aan de breedte van het scherm aanpast, heet responsive.
{: .sub}

1. **Een telefoon heeft een smal scherm.** Het scherm van een telefoon is voor de browser ongeveer `400px` breed. Op zo'n scherm is er te weinig ruimte voor drie cards naast elkaar.
2. **Test je site met device mode.** Open de DevTools en druk op Ctrl + Shift + M. Kies bovenin een telefoon, bijvoorbeeld iPhone SE. Je ziet nu hoe je site er op die telefoon uitziet.
3. **Controleer of de viewport-tag in je `<head>` staat.** Deze tag begint met `<meta name="viewport"`. VS Code heeft de tag in je bestand gezet toen je `!` en Tab gebruikte. Zonder deze tag toont een telefoon je site alsof het scherm van een computer is. Alles is dan heel klein.

<div class="naast" markdown>

```demo titel="Op een laptop is er genoeg ruimte voor drie cards"
<style>.k{display:flex;gap:8px}.k div{flex:1;background:#E8EAF6;padding:14px 6px;text-align:center;border-radius:6px}</style>
<div class="k"><div>card</div><div>card</div><div>card</div></div>
```

```demo titel="Op een telefoon worden drie cards te smal"
<style>.t{width:150px;margin:0 auto;border:3px solid #1B1F3B;border-radius:14px;padding:8px}.k{display:flex;gap:4px}.k div{flex:1;background:#E8EAF6;padding:14px 0;text-align:center;border-radius:4px;font-size:10px;overflow:hidden}</style>
<div class="t"><div class="k"><div>card</div><div>card</div><div>card</div></div></div>
```

</div>

!!! tip "Bekijk eerst al je pagina's"
    Open al je pagina's in device mode. Schrijf op welke elementen te smal zijn en welke elementen buiten het scherm vallen. Dan weet je wat je moet aanpassen.

## Andere CSS voor een smal scherm

Met een media query schrijf je rules die alleen gelden bij een bepaalde schermbreedte.
{: .sub}

1. **Een media query begint met `@media`.** Bij `@media (max-width: 600px)` gelden de rules tussen de accolades alleen als het scherm `600px` breed is of smaller. De breedte `600px` heet het breakpoint. Bij die breedte verandert je layout.
2. **Een media query heeft eigen accolades.** Tussen de accolades van de media query staan rules. Elke rule heeft daarnaast ook zelf twee accolades.
3. **Zet de media query helemaal onderaan in `style.css`.** Geven twee rules hetzelfde element een andere value, dan gebruikt de browser de onderste rule. Staat je media query onderaan, dan gaan de rules in de media query dus voor.

```css
@media (max-width: 600px) {
  .cards {
    flex-direction: column;
  }
}
```

<div class="naast" markdown>

```demo titel="Op een scherm dat breder is dan `600px`"
<style>.k{display:flex;gap:8px}.k div{flex:1;background:#E8EAF6;padding:10px;text-align:center;border-radius:6px}</style>
<div class="k"><div>card</div><div>card</div><div>card</div></div>
```

```demo titel="Op een scherm van `600px` of smaller"
<style>.k{display:flex;flex-direction:column;gap:6px;width:150px;margin:0 auto}.k div{background:#E8EAF6;padding:8px;text-align:center;border-radius:6px}</style>
<div class="k"><div>card</div><div>card</div><div>card</div></div>
```

</div>

!!! let-op "Controleer of je alle accolades hebt gesloten"
    Ontbreekt er een `}`, dan werkt de CSS eronder niet goed. Sla je bestand op, zodat Prettier de indentation verbetert. Staat de laatste `}` niet helemaal links? Dan ontbreekt er ergens een `}`.

??? check "Check: responsive"
    **1. In `style.css` staat CSS binnen `@media (max-width: 600px) { }`. Wanneer geldt die CSS?**

    - A. Altijd, op elk scherm
    - B. Als het scherm `600px` breed is of smaller
    - C. Als het scherm breder is dan `600px`
    - D. Alleen als je de pagina print

    **2. In `style.css` staat een rule voor `.cards`. Je wilt met een media query een andere rule voor `.cards` maken voor smalle schermen. Waar zet je de media query?**

    - A. Helemaal bovenaan in `style.css`
    - B. In de `<body>` van je HTML
    - C. Helemaal onderaan in `style.css`
    - D. Binnen de accolades van de eerste rule

    ??? antwoord "Bekijk de antwoorden"
        **1. B – als het scherm `600px` breed is of smaller.** `max-width` is de grootste breedte waarbij de CSS geldt. Een laptopscherm is breder dan `600px`. Daar geldt deze CSS dus niet.

        **2. C – helemaal onderaan in `style.css`.** Geven twee rules hetzelfde element een andere value, dan gebruikt de browser de onderste rule. Staat de media query bovenaan, dan gaat de andere rule voor `.cards` voor.

!!! opdracht "8. Maak je site responsive"
    Ongeveer 15 minuten · Je werkt in: `opdracht-8`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-7` naar `opdracht-8`.
    2. Open de DevTools en druk op Ctrl + Shift + M. Kies bovenin een telefoon.
    3. Zet onderaan in `style.css` een media query voor schermen van `600px` of smaller.
    4. Zet in de media query een rule die je cards onder elkaar zet.
    5. Zet in de media query ook rules die de items in je `<header>`, de foto met je tekst en de alinea's in je `<footer>` onder elkaar zetten.
    6. Is je foto naast je tekst nu te klein? Geef de foto dan in de media query een grotere `max-width`.

    ??? hint "Codehint (niet het antwoord)"
        ```css
        @media (max-width: 600px) {
          nav ul {
            flex-direction: ...;
          }
        }
        ```

    !!! klaar "Je bent klaar als:"
        Op een laptop staan je cards naast elkaar. In device mode staan je cards onder elkaar en past je hele pagina op het scherm.

=== eindopdracht | Eindopdracht
!!! opdracht eind "Maak de layout van je site af"
    Je werkt in je map `eindopdracht`. Kopieer eerst alle bestanden en mappen uit `opdracht-8` naar `eindopdracht`.
    {: .meta}

    **In je map `eindopdracht` staan:**

    - Je drie pagina's: `index.html`, `hobbys.html` en `contact.html`
    - `style.css`
    - De map `images` met je foto's
    {: .checklist}

    **Op je site staan:**

    - Een `<header>` met je naam links en je menu rechts, op dezelfde hoogte
    - Een menu met `display: flex` en `gap`, zonder `inline-block`
    - Op `index.html` en `hobbys.html`: cards naast elkaar, met ruimte ertussen
    - Op `hobbys.html`: minstens vier cards met hobby's. Cards die niet meer passen, komen op een nieuwe rij te staan.
    - Op `contact.html`: een card met je contactgegevens
    - Op `index.html`: een foto met een tekst ernaast. De tekst staat in het midden van de hoogte.
    - Een `<footer>` met minstens drie alinea's, verdeeld over de hele breedte
    - Een media query die op schermen van `600px` of smaller je cards, je `<header>`, je foto met tekst en je `<footer>` onder elkaar zet
    {: .checklist}

    !!! klaar "Je bent klaar als:"
        Je hebt alles uit de twee lijsten hierboven gemaakt. Op een laptop staan je naam en je menu op dezelfde hoogte en staan je cards naast elkaar. Maak je het venster smaller, dan komen de cards op `hobbys.html` op een nieuwe rij te staan. In device mode staan je cards onder elkaar en past je hele pagina op het scherm.

    !!! tip "Bonus (niet verplicht)"
        Geef één card `flex: 2`. Deze card krijgt dan een groter deel van de rij. Je kunt ook op `contact.html` een tweede card naast de eerste zetten.

Alle onderdelen van de eindopdracht heb je al geoefend in de mini-opdrachten. Je mag je eigen mini-opdrachten erbij houden.

## Inleveren

Maak een zip-bestand van de hele map `module4-jouwnaam`. In deze map staan de mappen `opdracht-1` tot en met `opdracht-8` en de map `eindopdracht`. Geef het zip-bestand de naam `module4-jouwnaam.zip`.

**Checklist: vink af voordat je inlevert**

- In de map `module4-jouwnaam` staan de mappen `opdracht-1` tot en met `opdracht-8`.
- In de map `eindopdracht` staan drie HTML-bestanden, `style.css` en de map `images`.
- Op elke pagina staan je cards in een `<div>` met de class `cards`.
- De media query staat helemaal onderaan in `style.css`.
- In de DevTools staan bij Styles geen gele driehoekjes bij jouw rules.
- Alle namen van mappen en bestanden zijn met kleine letters geschreven.
- Alle bestanden zijn opgeslagen met Ctrl + S.
- Elke pagina is getest in device mode.
{: .checklist}

!!! tip "Zo maak je een zip"
    Rechtsklik op de map `module4-jouwnaam` en kies **Comprimeren naar > ZIP-bestand**. Op oudere Windows: **Kopiëren naar > Gecomprimeerde map**.

!!! tip "Werk je thuis?"
    Je hebt VS Code en een browser nodig, zoals Chrome of Edge. Device mode is een onderdeel van de DevTools in je browser. Je hebt dus geen echte telefoon nodig. Kom je er niet uit? Schrijf je vraag dan op en stel hem in de les.

Weet je niet zeker of een opdracht af is? Lees dan bij die opdracht de tekst onder **Je bent klaar als**.

=== werkt-het-niet | Debugging: werkt het niet?
Staan je elementen niet op de goede plek? Controleer dan eerst deze vijf punten.
{: .sub}

1. **Heb je alle bestanden opgeslagen?** Staat er in VS Code een witte stip op het tabblad van een bestand? Dan is dat bestand nog niet opgeslagen.
2. **Staat `display: flex` op de container?** Je zet `display: flex` op het element om de items heen, niet op de items zelf. In de DevTools zie je bij Elements achter welk element het label `flex` staat.
3. **Staan je items direct in de container?** Flexbox werkt alleen voor elementen die direct in de container staan. Bekijk bij Elements hoe de nesting van je HTML is.
4. **Zie je geen verschil met `justify-content`?** Dan is er waarschijnlijk geen lege ruimte in de rij. De items vullen samen al de hele breedte.
5. **Werkt je media query niet?** Controleer of de media query helemaal onderaan in `style.css` staat. Controleer ook of alle accolades gesloten zijn en of de viewport-tag in je `<head>` staat.

!!! tip "Werkt het nog steeds niet?"
    Vraag eerst een klasgenoot om mee te kijken. Vraag daarna je docent om hulp. Laat de DevTools openstaan, zodat jullie samen naar de fout kunnen zoeken.

=== naslag | Naslag
## Flexbox

Hieronder staat de code van blok 2 tot en met 6 bij elkaar. Gebruik deze pagina om op te zoeken hoe je iets schrijft.
{: .sub}

Properties voor de container
{: .bestandsnaam}

```css
.cards {
  display: flex;
  flex-direction: row;
  gap: 20px;
  justify-content: center;
  align-items: center;
  flex-wrap: wrap;
}
```

Properties voor de items
{: .bestandsnaam}

```css
.card {
  flex: 1;
  min-width: 200px;
}

.wide {
  flex: 2;
}
```

!!! onthoud "Container en items"
    De container is het element met `display: flex`. De elementen die direct in de container staan, zijn de items.

!!! tip "De values van `justify-content` en `align-items`"
    **`justify-content`:** `flex-start`, `center`, `flex-end`, `space-between`.<br>
    **`align-items`:** `stretch`, `flex-start`, `center`, `flex-end`.

## Header, menu en telefoon

Hieronder staan de code van blok 7 en 8 en de sneltoetsen van de DevTools.
{: .sub}

Header en menu
{: .bestandsnaam}

```css
header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
nav ul {
  display: flex;
  gap: 10px;
  margin: 0;
}
```

Media query
{: .bestandsnaam}

```css
@media (max-width: 600px) {
  header,
  .cards {
    flex-direction: column;
  }
}
```

!!! tip "De DevTools"
    | Wat wil je doen? | Zo werkt het |
    |---|---|
    | De DevTools openen | Druk op F12. |
    | De lijnen om de items zien | Klik bij Elements op het label `flex`. |
    | De flex-knoppen openen | Klik bij Styles op het icoon naast `display: flex`. |
    | Je site bekijken als op een telefoon | Druk op Ctrl + Shift + M. |

!!! onthoud "Onthoud"
    Zet `display: flex` op de container en niet op de items. Zet je media query helemaal onderaan in `style.css`.

=== vaktermen | Vaktermen
Leer vooral de Engelse vakterm. De vertaling helpt je om de term te begrijpen, maar in je werk gebruik je de Engelse vakterm. De termen van module 1 tot en met 3 staan op de pagina Vaktermen van die modules.
{: .sub}

!!! vakterm "De belangrijkste vaktermen van module 4"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **layout** | indeling | De indeling van je pagina: welke elementen naast elkaar staan en welke onder elkaar. |
    | **flexbox** (flexible box) | flexibele doos | Een onderdeel van CSS waarmee je elementen naast elkaar of onder elkaar zet en de ruimte ertussen verdeelt. |
    | **block** | blok | Een element dat de hele breedte inneemt, zoals een `<div>`. Het volgende element staat eronder. |
    | **inline** | in de regel | Een element dat zo breed is als de inhoud, zoals een `<a>`. Het volgende inline-element staat ernaast. |
    | **container** | houder, doos | Een element waarin andere elementen staan. Bij flexbox is de container het element met `display: flex`. |
    | **item** | onderdeel | Een element dat direct in een flex container staat. |
    | **parent** | ouder | Het element waar een ander element direct in staat. Een `<ul>` is bijvoorbeeld de parent van de `<li>`'s. |
    | **child** (meer dan één: children) | kind | Een element dat direct in een ander element staat. Een `<li>` is bijvoorbeeld een child van de `<ul>`. |
    | **gap** | tussenruimte | De ruimte tussen de items in een flex container. |
    | **row** | rij | De items staan in een rij naast elkaar. |
    | **column** | kolom | De items staan in een kolom onder elkaar. |
    | **default** | standaard | De value die de browser gebruikt als je zelf geen value opgeeft. |
    | **wrap** | laten doorlopen | Komt voor in `flex-wrap: wrap`: items die niet meer in de rij passen, komen op een nieuwe rij te staan. |
    | **responsive** | past zich aan | Een responsive site past zich aan de breedte van het scherm aan. De site is dan goed te gebruiken op een laptop en op een telefoon. |
    | **media query** | vraag over het scherm | Een deel van je CSS dat alleen geldt bij een bepaalde schermbreedte. |
    | **breakpoint** | omslagpunt | De schermbreedte waarbij je layout verandert, zoals `600px`. |

## Andere vaktermen in deze module

Deze termen kom je in module 4 ook tegen. Je hoeft ze niet uit je hoofd te leren, maar je kunt ze hier opzoeken.
{: .sub}

| Vakterm | Vertaling | Uitleg |
|---|---|---|
| **direction** | richting | Komt voor in `flex-direction`: `row` of `column`. |
| **main axis** | hoofdrichting | De richting waarin de items staan. Bij `row` is dat van links naar rechts. Bij `column` is dat van boven naar beneden. |
| **justify** | verdelen | Komt voor in `justify-content`: de property waarmee je de items over de main axis verdeelt. |
| **space-between** | ruimte ertussen | Het eerste item staat helemaal links en het laatste item helemaal rechts. De lege ruimte wordt gelijk verdeeld tussen de items. |
| **cross axis** | dwarsrichting | De richting dwars op de main axis. Bij `row` is dat van boven naar beneden. |
| **align** | uitlijnen | Komt voor in `align-items`: de property waarmee je de items op de cross axis uitlijnt. |
| **stretch** | uitrekken | Alle items worden zo hoog als het hoogste item. |
| **min-width** | minimale breedte | De kleinste breedte die een element mag hebben. Het element mag wel breder worden. |
| **viewport** | zichtbaar deel | Het deel van het scherm waarin de browser je pagina laat zien. |
| **device mode** | telefoonweergave | Een onderdeel van de DevTools waarmee je ziet hoe je site er op een telefoon uitziet. |
| **display** | weergave | De property waarmee je bepaalt hoe de browser een element plaatst. Values zijn bijvoorbeeld `block`, `inline` en `flex`. |
| **start / end** | begin / eind | Komt voor in `flex-start` en `flex-end`. Bij `justify-content` in een rij is dat links en rechts. Bij `align-items` in een rij is dat boven en onder. |
