---
nr: 4
titel: Layout met flexbox
kort: Cards in een rij, je naam links en je menu rechts, en op een telefoon alles onder elkaar.
tags: css display: flex; | css gap: | css justify-content: | css @media
---

=== start | Start
## Dit ga je maken

Aan het eind van deze module staan elementen op je site naast elkaar en is je site responsive. Dat betekent dat hij zich aanpast aan de breedte van het scherm, ook op een telefoon.

| Wat zie je? | Hoe doe je dat? |
|---|---|
| Je naam links, je menu rechts | `display: flex` en `justify-content` |
| Cards naast elkaar | `display: flex` en `gap` |
| Een foto naast je tekst | `align-items: center` |
| Onder elkaar op je telefoon | een media query |

```demo titel="Zo kan je site eruitzien"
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

## Dit kun je al

Alles in deze module bouwt verder op wat je al gemaakt hebt.

- **HTML:** een `<div>` of `<section>` als container, met een class zoals `.card`. Nesting: een container in een container.
- **CSS:** een palette, een Google Font, shadow, `:hover` en `transition`. `main` in het midden met `max-width`.
- **Site:** drie pagina's (index, hobbys en contact) met één `style.css`, een navbar en een map `images`.

!!! tip "Iets kwijt?"
    De naslag van module 1 t/m 3 mag je er de hele tijd bij houden.

## Zo werk je

In opdracht 1 maak je in Documenten de map `module4-jouwnaam`, met daarin de mappen `opdracht-1` tot en met `opdracht-8` en `eindopdracht`. In `opdracht-1` zet je een kopie van je eindopdracht van module 3. Bij elke volgende opdracht kopieer je alle bestanden en mappen uit de vorige opdrachtmap naar de volgende. In je HTML verander je een paar dingen: je maakt op `hobbys.html` van je hobby's cards, je zet een `<div>` om je cards, je zet twee extra alinea's in je `<footer>`, je zet een `<div>` om je foto en tekst, en je verplaatst je menu naar binnen je `<header>`. De rest doe je in `style.css`.

Elk blok werkt hetzelfde: eerst de **uitleg**, dan een **check** om te kijken of je het snapt, en daarna een **mini-opdracht** die je meteen in VS Code maakt.

| Blok | Onderwerp |
|---|---|
| 1 | Opfrissen: `block` en `inline`, de flex-knoppen in de DevTools |
| 2 | `display: flex` |
| 3 | `gap` en `flex-direction` |
| 4 | `justify-content` |
| 5 | `align-items` |
| 6 | Cards in een rij |
| 7 | Header en menu |
| 8 | Responsive: op je telefoon |

=== blok-1 | Opfrissen
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **layout** | indeling | Hoe de elementen op je pagina staan. |
    | **flexbox** (flexible box) | flexibele doos | De techniek in CSS om elementen in een rij of onder elkaar te zetten. |
    | **block** | blok | Een element dat de hele breedte pakt, zoals `<div>`. Het volgende element komt eronder. |
    | **inline** | in de regel | Een element dat zo breed is als de inhoud, zoals `<a>`. Het volgende element komt ernaast. |

## Je nieuwe gereedschap: de flex-knoppen

De DevTools van je browser laten je precies zien wat flexbox doet.
{: .sub}

1. **Open je pagina.** Met Live Server. Druk daarna op F12.
2. **Zoek het label `flex`.** In Elements staat een label `flex` achter elk element met `display: flex`.
3. **Klik op `flex`.** Op je pagina zie je paarse lijnen om elk item en de ruimte ertussen.
4. **Klik op het icoontje.** Bij Styles staat naast `display: flex` een klein icoontje met blokjes.
5. **Probeer de knoppen.** Je ziet knoppen voor `justify-content` en `align-items`. Klik en kijk wat er gebeurt.

Zo ziet het stukje Elements eruit:

```html
<main>
  <div class="cards">   flex
    <div class="card">
    <div class="card">
  </div>
</main>
```

!!! tip "Wat heb je eraan?"
    Je ziet de ruimte die flexbox verdeelt. Zonder die lijnen is dat lastig te zien.

!!! let-op "Zie je geen label flex?"
    Nu zie je dit label nog nergens, want je gebruikt `display: flex` pas vanaf blok 2. Kijk er in opdracht 2 opnieuw naar.

## Waar waren we gebleven?

Je site van module 3 is het startpunt.
{: .sub}

1. **Mooie styling.** Een palette, een Google Font, een foto achter je `<header>` en shadow op je cards.
2. **`<main>` in het midden.** Met `max-width` en `margin: 0 auto` staat je inhoud netjes in het midden.
3. **Alles staat onder elkaar.** Je cards staan nog onder elkaar. In deze module zet je ze naast elkaar.

```css
main {
  max-width: 800px;
  margin: 0 auto;
}
.card {
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
  transition: all 0.3s;
}
```

## `block` en `inline`

Waarom staan sommige dingen onder elkaar, en andere naast elkaar?
{: .sub}

1. **`block`** neemt de hele breedte. Het volgende element begint op een nieuwe regel. Bijvoorbeeld `div`, `p`, `h1` en `section`.
2. **`inline`** is zo breed als de inhoud en staat naast andere inline-elementen. Bijvoorbeeld `a`, `img` en `span`.
3. **`display`** verandert dat. In module 2 zette `display: inline-block` je menu naast elkaar.

```demo titel="`block`: onder elkaar · `inline`: naast elkaar"
<style>.b{background:#E8EAF6;padding:6px 10px;margin:4px 0;border-radius:6px}.i{background:#ffe0d6;padding:4px 8px;border-radius:6px}</style>
<div class="b">div</div><div class="b">p</div><div class="b">section</div>
<p><span class="i">a</span> <span class="i">img</span> <span class="i">span</span></p>
```

!!! tip "Kijk het zelf na"
    Klik in de DevTools op een element. Typ bij Computed in het zoekvak (Filter) het woord `display`. Dan zie je of het `block` of `inline` is.

??? check "Check: `block` en `inline`"
    **1. Je hebt drie `<div>`'s achter elkaar in je HTML, met in elke `<div>` een card. In je CSS staat nog geen `display` of `flex`. Hoe staan de `<div>`'s op je pagina?**

    - A. Naast elkaar
    - B. Onder elkaar
    - C. Over elkaar heen
    - D. Schuin

    **2. Welk element is inline?**

    - A. `<div>`
    - B. `<p>`
    - C. `<a>`
    - D. `<section>`

    ??? antwoord "Bekijk de antwoorden"
        **1. B – onder elkaar.** Een `<div>` is een block: hij pakt de hele breedte, dus de volgende begint op een nieuwe regel. Naast elkaar kan wel, maar daar heb je CSS voor nodig.

        **2. C – `<a>`.** Een link staat midden in een zin, dus is hij inline. `<div>`, `<p>` en `<section>` zijn block-elementen die de hele breedte pakken.

!!! opdracht "1. Zet je werkmap klaar en kijk rond"
    Ongeveer 10 minuten · Je werkt in: `opdracht-1`
    {: .meta}

    1. Maak in Documenten een map `module4-jouwnaam`. Maak daarin de mappen `opdracht-1` tot en met `opdracht-8` en de map `eindopdracht`.
    2. Kopieer alle bestanden en mappen uit de map `eindopdracht` van module 3 naar `opdracht-1`.
    3. Open `module4-jouwnaam` in VS Code en start Live Server op `index.html`.
    4. Druk op F12 en klik met het pijltje op een card. Typ bij Computed in het zoekvak (Filter) het woord `display` en kijk wat er staat.
    5. Doe hetzelfde bij een link in je menu en bij je foto.
    6. Schrijf bovenaan in `style.css` tussen `/*` en `*/` een comment met drie voorbeelden van block-elementen en drie voorbeelden van inline-elementen.

    ??? hint "Codehint (niet het antwoord)"
        ```css
        /* block: div, ...
           inline: ... */
        ```

    !!! klaar "Je bent klaar als:"
        Je site van module 3 werkt in `opdracht-1`. Bovenin `style.css` staat een comment met minstens drie block-elementen en drie inline-elementen.

=== blok-2 | `display: flex`
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **container** | houder, doos | Het element met `display: flex`. Je kent het woord al uit module 2. |
    | **item** | onderdeel | Een element dat direct in de container staat. |
    | **parent** | ouder | Het element waar een ander element direct in staat. |
    | **child** (meer dan één: children) | kind | Een element dat direct in een ander element staat. |

## Elementen naast elkaar met flexbox

Met één declaration zet je elementen naast elkaar.
{: .sub}

1. **Een container om je items.** Zet een `<div>` om de elementen die naast elkaar moeten staan. Die `<div>` is de container.
2. **`display: flex` op de container.** Niet op de cards zelf, maar op de container eromheen.
3. **De children worden items.** Alles wat direct in de container staat, is een child van de container. In flexbox noem je die children items. Ze komen naast elkaar te staan. De container zelf is de parent.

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

!!! onthoud "Onthoud: `flex` zet je op de parent"
    Het element met `display: flex` is de container. Wat er direct in staat, zijn de items.

## Alleen de children doen mee

Flexbox werkt op de items die direct in de container staan.
{: .sub}

1. **Direct erin = item.** De cards staan direct in `.cards`. Zij zijn de items en staan naast elkaar.
2. **Wat dieper staat, verandert niet.** De `<h2>` en de `<p>` in een card zijn geen items. Die staan nog gewoon onder elkaar.
3. **Vanzelf even hoog.** Items worden even hoog als het hoogste item. Handig voor cards met veel en weinig tekst.

```demo titel="`.cards` is de container, de cards zijn de items. De `<h2>` en `<p>` in een card doen niet mee."
<style>.cards{display:flex;gap:10px;border:2px dashed #2965F1;padding:8px;border-radius:8px}.card{flex:1;background:#E8EAF6;border:2px solid #E44D26;padding:8px;border-radius:6px}h2{font-size:15px;margin:0 0 4px}p{margin:0;font-size:13px}</style>
<div class="cards"><div class="card"><h2>Gamen</h2><p>Elke vrijdag met vrienden online.</p></div><div class="card"><h2>Fietsen</h2><p>Kort.</p></div></div>
```

!!! tip "Zie je het label flex?"
    In Elements staat nu `flex` achter je container. Klik erop: je ziet paarse lijnen om elk item.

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
        **1. B – op de `<div>` om de cards.** Flex zet je op de parent, de container. Die zet zijn children naast elkaar. Zet je het op een card, dan komt de inhoud van díe card naast elkaar.

        **2. B – onder elkaar.** Alleen de cards zijn items. De `<h2>` en de `<p>` staan een laag dieper, dus daar verandert niets.

!!! opdracht "2. Zet je cards naast elkaar"
    Ongeveer 20 minuten · Je werkt in: `opdracht-2`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-1` naar `opdracht-2`.
    2. Maak op `hobbys.html` van je lijstje hobby's cards: per hobby een `<div>` met de class `card`, met daarin een `<h2>` met de naam van de hobby en een `<p>` met een zin erover. Maak er minstens vier. Het lijstje mag daarna weg.
    3. Zet op `contact.html` je contactgegevens, bijvoorbeeld je mailadres en je stad, in één card.
    4. Zet op alle drie je pagina's een `<div>` met class `cards` om je cards heen.
    5. Geef `.cards` in `style.css` `display: flex`. Sla op en kijk: staan je cards naast elkaar?
    6. Klik in de DevTools op het label `flex` achter je `<div>`.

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
        Op `hobbys.html` staan minstens vier hobbycards en op `contact.html` staat een card met je contactgegevens. Op alle drie je pagina's staan je cards in een `<div>` met de class `cards`, en ze staan naast elkaar. Ze plakken nog tegen elkaar aan. Dat los je op in opdracht 3.

=== blok-3 | `gap` en `flex-direction`
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **gap** | tussenruimte | De ruimte tussen de items. |
    | **row** | rij | De items staan naast elkaar. |
    | **column** | kolom | De items staan onder elkaar. |
    | **direction** | richting | Komt voor in `flex-direction`: `row` of `column`. |
    | **default** | standaard | De value die geldt als je zelf niets invult. |
    | **main axis** | hoofdrichting | De richting waarin de items staan. Bij `row` is dat van links naar rechts. |

## Ruimte ertussen met `gap`

`gap` zet ruimte tussen de items, niet aan de buitenkant.
{: .sub}

1. **`gap` op de container.** Net als `display: flex` zet je `gap` op de container.
2. **Alleen tussen de items.** Aan de randen komt geen extra ruimte. Dat is het verschil met `margin`.
3. **Eén getal is genoeg.** `gap: 20px` zet 20 pixels tussen elk item.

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

!!! tip "Waarom geen `margin`?"
    Met `margin` krijgen ook de eerste en de laatste card ruimte aan de buitenkant. Met `gap` komt de ruimte alleen tussen de cards. Je hoeft niets weg te halen bij de eerste of de laatste card.

## `row` of `column`: `flex-direction`

Je bepaalt zelf of de items naast of onder elkaar staan.
{: .sub}

1. **`row` is de default.** Dat is de value die geldt als je zelf niets invult. Zonder `flex-direction` staan de items naast elkaar, van links naar rechts.
2. **`column` zet ze onder elkaar.** Handig op een telefoon. Daar kom je in blok 8 op terug.
3. **De main axis.** Dat is de richting waarin de items staan. Bij `row` loopt de main axis van links naar rechts. Bij `column` loopt hij van boven naar beneden.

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

!!! tip "Waarom dan `flex` met `column`?"
    Met `column` ziet het er hetzelfde uit als zonder `flex`. Maar met `flex` kun je ook `gap` gebruiken en de items uitlijnen.

??? check "Check: `gap` en `flex-direction`"
    **1. Wat doet `gap: 20px` op een flex container?**

    - A. `20px` om de container
    - B. `20px` tussen de items
    - C. Items `20px` breed
    - D. Tekst `20px` groot

    **2. Welke declaration op een flex container zet de items onder elkaar, in plaats van naast elkaar?**

    - A. `flex-direction: row;`
    - B. `flex-direction: column;`
    - C. `display: column;`
    - D. `direction: down;`

    ??? antwoord "Bekijk de antwoorden"
        **1. B – `20px` tussen de items.** `gap` werkt alleen tussen de items. Ruimte om de hele container geef je met `margin` of `padding`.

        **2. B – `flex-direction: column;`** `row` is naast elkaar, en dat is de default. `display: column` en `direction: down` bestaan niet. De DevTools laten dan een geel driehoekje zien.

!!! opdracht "3. Geef je cards ruimte"
    Ongeveer 10 minuten · Je werkt in: `opdracht-3`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-2` naar `opdracht-3`.
    2. Geef `.cards` een `gap` van `20px`.
    3. Zet in je `<footer>` nog twee alinea's, zoals je stad en © 2026 jouw naam. Doe dit op alle drie je pagina's.
    4. Zet de drie onderdelen in je `<footer>` (je mailadres en de twee nieuwe alinea's) met flexbox naast elkaar, met een `gap`.
    5. Zet in de DevTools `flex-direction: column` op `.cards`. Wat gebeurt er?
    6. Haal die declaration in de DevTools weer weg.

    ??? hint "Codehint (niet het antwoord)"
        ```css
        .row {
          display: flex;
          gap: 40px;
        }
        ```

    !!! klaar "Je bent klaar als:"
        Tussen je cards zit ruimte. De drie onderdelen in je `<footer>` staan naast elkaar.

=== blok-4 | `justify-content`
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **justify** | verdelen | Komt voor in `justify-content`: de items verdelen over de main axis. |
    | **space-between** | ruimte ertussen | Het eerste item staat links, het laatste rechts en de ruimte komt ertussen. |

## Items verdelen met `justify-content`

Met `justify-content` bepaal je waar de lege ruimte in de rij komt.
{: .sub}

1. **`flex-start`:** alles links. Dit is de default.
2. **`center`:** alles in het midden.
3. **`flex-end`:** alles rechts.
4. **`space-between`:** eerste links, laatste rechts, de rest gelijk verdeeld ertussen.

```demo titel="Dezelfde drie items met vier values van `justify-content`"
<style>.r{display:flex;gap:6px;background:#f6f7fc;border:1px dashed #b8bddc;border-radius:6px;padding:6px;margin-bottom:8px}.r div{background:#2965F1;color:#fff;width:34px;text-align:center;border-radius:4px;padding:3px 0}small{display:block;font-family:Consolas,monospace;font-size:12px;color:#5b6075;margin-bottom:2px}</style>
<small>flex-start</small><div class="r" style="justify-content:flex-start"><div>1</div><div>2</div><div>3</div></div>
<small>center</small><div class="r" style="justify-content:center"><div>1</div><div>2</div><div>3</div></div>
<small>flex-end</small><div class="r" style="justify-content:flex-end"><div>1</div><div>2</div><div>3</div></div>
<small>space-between</small><div class="r" style="justify-content:space-between"><div>1</div><div>2</div><div>3</div></div>
```

!!! tip "Alleen als er ruimte over is"
    Vullen je items de hele rij al, dan valt er niets te verdelen. Dan zie je geen verschil.

## `justify-content` in je site

Twee values die je vaak ziet.
{: .sub}

1. **`space-between`.** Het eerste item helemaal links, het laatste helemaal rechts. Goed voor een naam links en een menu rechts.
2. **`center`.** Alles in het midden. Bijvoorbeeld een rij knoppen of één card.
3. **Op de container.** Ook `justify-content` zet je op de container.

```css
footer {
  display: flex;
  justify-content: space-between;
}
```

```demo titel="Zo ziet je footer eruit"
<style>footer{display:flex;justify-content:space-between;background:#1B1F3B;color:#fff;padding:10px 14px;border-radius:6px;font-size:14px}</style>
<footer><span>sam@mail.nl</span><span>Utrecht</span><span>© 2026 Sam Jansen</span></footer>
```

!!! tip "Probeer het met de flex-knop"
    Klik bij Styles op het icoontje naast `display: flex`. Klik op de knoppen bij `justify-content` en kijk wat er gebeurt.

??? check "Check: `justify-content`"
    **1. Je header heeft `display: flex`. Daarin staan je naam en je menu. Je wilt je naam helemaal links en je menu helemaal rechts. Welke value geef je aan `justify-content`?**

    - A. `center`
    - B. `flex-start`
    - C. `space-between`
    - D. `flex-end`

    **2. Je wilt met `justify-content` de items in een flex-rij verdelen. Waar zet je `justify-content`?**

    - A. Op de container
    - B. Op elk item
    - C. In de HTML
    - D. Bij `:hover`

    ??? antwoord "Bekijk de antwoorden"
        **1. C – `space-between`.** De lege ruimte komt tussen de items. Het eerste gaat helemaal naar links, het laatste helemaal naar rechts. Bij `flex-start` staan ze allebei links, bij `flex-end` allebei rechts.

        **2. A – op de container.** Alles wat de rij regelt, zet je op de container: `display: flex`, `gap` en `justify-content`.

!!! opdracht "4. Verdeel de ruimte"
    Ongeveer 10 minuten · Je werkt in: `opdracht-4`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-3` naar `opdracht-4`.
    2. Probeer in de DevTools met de flex-knop alle values van `justify-content` op je `<footer>`.
    3. Kies de value die de drie onderdelen van je `<footer>` over de hele breedte verdeelt. Typ die over in `style.css`.
    4. Zet de cards in `.cards` in het midden van de rij.
    5. Kijk op `contact.html`: je ene card staat nu in het midden.
    6. Kijk op `index.html`. Je cards zijn nog maar zo breed als hun tekst, dus er is ruimte over in de rij. Daarom schuiven ze ook hier naar het midden. In opdracht 6 maak je je cards breder.

    ??? hint "Codehint (niet het antwoord)"
        ```css
        .buttons {
          display: flex;
          justify-content: ...;
        }
        ```

    !!! klaar "Je bent klaar als:"
        De drie onderdelen in je `<footer>` zijn verdeeld over de hele breedte. De card op je contactpagina staat in het midden.

=== blok-5 | `align-items`
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **cross axis** | dwarsrichting | De richting dwars op de main axis. Bij `row` is dat van boven naar beneden. |
    | **align** | uitlijnen | Komt voor in `align-items`: de items goed zetten op de cross axis. |
    | **stretch** | uitrekken | Alle items worden even hoog. |

## Uitlijnen met `align-items`

Bij een rij verdeelt `justify-content` de items van links naar rechts. `align-items` zet ze van boven naar beneden goed.
{: .sub}

1. **`stretch`:** even hoog. De default. Alle items rekken uit tot het hoogste.
2. **`flex-start`:** bovenaan. Elk item houdt zijn eigen hoogte en staat bovenaan.
3. **`center`:** in het midden. Elk item staat in het midden van de hoogte.
4. **`flex-end`:** onderaan. Elk item staat onderaan de rij.

```demo titel="Drie items van verschillende hoogte"
<style>.w{display:flex;gap:10px}.w>div{flex:1}.r{display:flex;gap:4px;height:80px;background:#f6f7fc;border:1px dashed #b8bddc;border-radius:6px;padding:4px}.r div{background:#2965F1;color:#fff;flex:1;text-align:center;border-radius:4px}.a{height:30px}.b{height:50px}.c{height:20px}small{display:block;font-family:Consolas,monospace;font-size:12px;color:#5b6075;margin-bottom:2px}</style>
<div class="w"><div><small>stretch</small><div class="r" style="align-items:stretch"><div>1</div><div>2</div><div>3</div></div></div>
<div><small>flex-start</small><div class="r" style="align-items:flex-start"><div class="a">1</div><div class="b">2</div><div class="c">3</div></div></div>
<div><small>center</small><div class="r" style="align-items:center"><div class="a">1</div><div class="b">2</div><div class="c">3</div></div></div>
<div><small>flex-end</small><div class="r" style="align-items:flex-end"><div class="a">1</div><div class="b">2</div><div class="c">3</div></div></div></div>
```

!!! onthoud "Main axis en cross axis"
    `justify-content` werkt op de main axis: bij `row` van links naar rechts. `align-items` werkt op de cross axis: bij `row` van boven naar beneden.

## Een foto naast tekst

Het bekendste voorbeeld van `align-items: center`.
{: .sub}

1. **Een `<div>` om foto en tekst.** De `<div>` wordt de container. De `<img>` en de `<p>` zijn de items.
2. **`align-items: center`.** De tekst staat netjes in het midden naast de foto, niet bovenaan.
3. **Maak de foto kleiner.** Met `max-width: 40%` pakt de foto niet de hele rij.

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

```demo titel="Een foto links met de tekst in het midden van de hoogte ernaast"
<style>.profile{display:flex;align-items:center;gap:20px}.photo{width:40%;height:110px;background:#c5cae9;border-radius:8px;display:grid;place-items:center;color:#5b6075}</style>
<div class="profile"><div class="photo">foto</div><p>Ik ben Sam. Ik woon in Utrecht en fiets elke dag naar school.</p></div>
```

!!! tip "Waarom zijn je cards even hoog?"
    Zonder `align-items` is de value `stretch`. Daarom zijn je cards sinds opdracht 2 even hoog.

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
        **1. B – door `stretch`.** `align-items: stretch` is de default. De items rekken uit tot het hoogste item. `gap` en `justify-content` gaan over de ruimte in de rij, niet over de hoogte.

        **2. C – `align-items: center;`** `align-items` werkt in de hoogte. `justify-content: center` zet de items in het midden van links naar rechts, en `text-align` zet alleen de tekst in het midden.

!!! opdracht "5. Zet een foto naast je tekst"
    Ongeveer 15 minuten · Je werkt in: `opdracht-5`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-4` naar `opdracht-5`.
    2. Zet op `index.html` een `<div>` met een eigen class om je foto en een nieuwe alinea over jezelf.
    3. Geef die `<div>` `display: flex` en een `gap`.
    4. Zet de tekst in de hoogte in het midden naast de foto.
    5. Maak de foto in die `<div>` kleiner met `max-width: 40%`.
    6. Zet in de DevTools `align-items: flex-start` op `.cards`. Wat zie je? Haal het daarna weer weg.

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
        Op je homepage staat je foto met de tekst in het midden ernaast. En je weet waarom je cards even hoog zijn.

=== blok-6 | Cards in een rij
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **wrap** | laten doorlopen | Items die niet meer passen, gaan naar een nieuwe regel. |
    | **min-width** | minimale breedte | Een element wordt nooit smaller dan deze maat. |

## Te veel cards voor één rij

Met `flex-wrap` schuiven items door naar de volgende regel.
{: .sub}

1. **De default: alles op één regel.** Flexbox propt alle items in één rij. Bij veel cards worden ze heel smal.
2. **`flex-wrap: wrap`.** Past het niet meer, dan gaat het volgende item naar een nieuwe regel.
3. **`gap` werkt ook tussen de regels.** De ruimte tussen de rijen is net zo groot als tussen de cards.

```css
.cards {
  display: flex;
  flex-wrap: wrap;
  gap: 20px;
}
```

<div class="naast" markdown>

```demo titel="Zonder `wrap`: te smal"
<style>.k{display:flex;gap:8px}.k div{background:#E8EAF6;padding:10px 0;min-width:0;flex:1;text-align:center;border-radius:6px;font-weight:bold}</style>
<div class="k"><div>1</div><div>2</div><div>3</div><div>4</div><div>5</div></div>
```

```demo titel="Met `wrap`: door naar de volgende regel"
<style>.k{display:flex;flex-wrap:wrap;gap:8px}.k div{background:#E8EAF6;padding:10px 0;width:28%;text-align:center;border-radius:6px;font-weight:bold}</style>
<div class="k"><div>1</div><div>2</div><div>3</div><div>4</div><div>5</div></div>
```

</div>

!!! tip "Maak je venster smaller"
    Pas bij een smal venster zie je wrap aan het werk. Sleep je browservenster smaller en kijk hoe de cards doorschuiven.

## Even breed met `flex: 1`

Laat de items de ruimte eerlijk verdelen.
{: .sub}

1. **`flex: 1` op de items.** Nu op de card zelf, niet op de container. Elke card krijgt een even groot deel van de rij.
2. **`min-width` als grens.** Met `min-width: 200px` wordt een card nooit smaller. Past het niet, dan schuift hij door.
3. **`flex: 2` is dubbel.** Een item met `flex: 2` wordt twee keer zo breed als een item met `flex: 1`.

```css
.card {
  flex: 1;
  min-width: 200px;
}
```

```demo titel="Boven: alle drie `flex: 1`. Onder: de eerste `flex: 2`"
<style>.r{display:flex;gap:8px;margin-bottom:8px}.r div{background:#E8EAF6;padding:8px;text-align:center;border-radius:6px;font-family:Consolas,monospace;font-size:13px}</style>
<div class="r"><div style="flex:1">flex: 1</div><div style="flex:1">flex: 1</div><div style="flex:1">flex: 1</div></div>
<div class="r"><div style="flex:2;background:#ffe0d6">flex: 2</div><div style="flex:1">flex: 1</div><div style="flex:1">flex: 1</div></div>
```

!!! onthoud "Container of item?"
    `display`, `gap`, `justify-content`, `align-items` en `flex-wrap` zet je op de container. `flex` en `min-width` zet je op het item.

??? check "Check: cards in een rij"
    **1. Wat doet `flex-wrap: wrap` op een flex container?**

    - A. Alle items worden even breed
    - B. Items die niet meer passen, gaan naar een nieuwe regel
    - C. Er komt een rand om de items
    - D. Lange woorden worden afgebroken

    **2. Drie cards staan naast elkaar in een flex container en hebben alle drie `flex: 1`. Hoe breed worden ze?**

    - A. Allemaal even breed
    - B. `1` pixel breed
    - C. De eerste het breedst
    - D. Zo breed als het scherm

    ??? antwoord "Bekijk de antwoorden"
        **1. B – Items die niet meer passen, gaan naar een nieuwe regel.** wrap betekent: laat het doorlopen. Items die niet meer passen, gaan naar de volgende regel. Even breed maken doe je met `flex: 1`, een rand met `border`.

        **2. A – allemaal even breed.** `flex: 1` betekent: neem een even groot deel van de ruimte. Het is geen maat in pixels.

!!! opdracht "6. Laat je cards meeschuiven"
    Ongeveer 15 minuten · Je werkt in: `opdracht-6`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-5` naar `opdracht-6`.
    2. Maak `main` breder: een `max-width` van `1000px`.
    3. Laat de cards in `.cards` doorschuiven naar een nieuwe regel.
    4. Geef `.card` `flex: 1` en een `min-width`.
    5. Rijen te ver uit elkaar? Haal `margin-top` en `margin-bottom` weg bij `.card`. Geef `.cards` `margin: 20px 0`.
    6. Maak je browservenster smaller en kijk op `hobbys.html` hoe de cards doorschuiven.

    ??? hint "Codehint (niet het antwoord)"
        ```css
        .photo {
          flex: 1;
          min-width: 150px;
        }
        ```

    !!! klaar "Je bent klaar als:"
        Op `hobbys.html` staan je cards naast elkaar en zijn ze even breed. Maak je het venster smaller, dan schuiven ze netjes door.

=== blok-7 | Header en menu
## Je menu met flexbox

In module 2 gebruikte je `inline-block`. Met `flex` gaat het makkelijker.
{: .sub}

1. **`display: flex` op de `<ul>`.** De `<ul>` is de container, de `<li>`'s zijn de items. Ze komen vanzelf naast elkaar.
2. **`gap` in plaats van `margin`.** Geen `margin-right` meer op elke `<li>`, maar één `gap` op de `<ul>`.
3. **Haal de oude declarations weg.** `display: inline-block` en `margin-right` bij `nav li` heb je niet meer nodig.

Zo was het (module 2). Deze rule mag weg:
{: .bestandsnaam}

```css
nav li {
  display: inline-block;
  margin-right: 15px;
}
```

Zo wordt het:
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

!!! tip "`margin: 0` op de `<ul>`"
    Een `<ul>` heeft uit zichzelf ruimte boven en onder. Met `margin: 0` staat je menu netjes in de balk.

## Naam links, menu rechts

Het bekendste patroon van het web: een `<header>` met `flex`.
{: .sub}

!!! let-op "Eerst: zet je `<nav>` in je `<header>`"
    In module 2 zette je je `<nav>` onder je `<header>`. Nu moet je `<nav>` **in** je `<header>` staan, direct onder je `<h1>`. Alleen wat direct in de `<header>` staat, is een item. Staat je `<nav>` erbuiten, dan doet hij niet mee en blijft hij onder je `<header>` staan. Verplaats je `<nav>` op alle drie je pagina's.

    Staat de link Mail mij uit module 2 nog in je `<header>`? Zet die dan in je `<main>`, bijvoorbeeld in een card. Blijft hij in je `<header>` staan, dan wordt hij een derde item en komt hij tussen je naam en je menu in.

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
2. **`space-between`.** Je naam gaat naar links, je menu naar rechts.
3. **`align-items: center`.** Naam en menu staan even hoog, in het midden van de balk.

```css
header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
```

```demo titel="Zo ziet je header eruit"
<style>header{display:flex;justify-content:space-between;align-items:center;background:#1B1F3B;color:#fff;padding:12px 16px;border-radius:8px}h1{margin:0;font-size:20px}ul{list-style:none;padding:0;margin:0;display:flex;gap:10px}a{color:#fff;text-decoration:none;padding:4px 10px;border-radius:6px}a.active{background:#E44D26}</style>
<header><h1>Sam Jansen</h1><nav><ul><li><a class="active" href="#">Home</a></li><li><a href="#">Hobby's</a></li><li><a href="#">Contact</a></li></ul></nav></header>
```

!!! tip "`text-align: center` mag weg"
    Stond je `<header>` in het midden met `text-align: center`? Flex regelt nu waar alles staat. Geef je `<h1>` ook `margin: 0`.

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
        **1. B – `display: inline-block` bij `nav li`.** Flex zet de `<li>`'s al naast elkaar. `list-style: none` heb je nog wel nodig, anders komen de bolletjes terug.

        **2. A – `align-items: center;`** In een rij werkt `align-items` in de hoogte. `justify-content: center` zou je naam en je menu allebei naar het midden schuiven.

!!! opdracht "7. Bouw je header met `flex`"
    Ongeveer 15 minuten · Je werkt in: `opdracht-7`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-6` naar `opdracht-7`.
    2. Verplaats op alle drie je pagina's je `<nav>` naar binnen je `<header>`, direct onder je `<h1>`. Staat de link Mail mij nog in je `<header>`? Zet die dan in je `<main>`.
    3. Zet je menu met flexbox naast elkaar, met een `gap`. Haal de oude rule bij `nav li` weg.
    4. Zet in je `<header>` je naam links en je menu rechts.
    5. Zet je naam en je menu in de hoogte netjes in het midden.
    6. Haal `text-align: center` en overbodige margins weg als dat nodig is.

    ??? hint "Codehint (niet het antwoord)"
        ```css
        footer {
          display: flex;
          justify-content: ...;
          align-items: ...;
        }
        ```

    !!! klaar "Je bent klaar als:"
        Op alle drie je pagina's staat je naam links en je menu rechts, op dezelfde hoogte. Bij `nav li` staat geen `inline-block` meer.

=== blok-8 | Responsive: op je telefoon
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **responsive** | past zich aan | Je site past zich aan de breedte van het scherm aan. Zo werkt hij op een laptop en op een telefoon. |
    | **media query** | vraag over het scherm | CSS die alleen geldt bij een bepaalde schermbreedte. |
    | **breakpoint** | omslagpunt | De schermbreedte waarbij je layout verandert, zoals `600px`. |
    | **viewport** | zichtbaar deel | Het deel van het scherm waarin je pagina staat. |
    | **device mode** | telefoonweergave | De stand in de DevTools waarmee je ziet hoe je site er op een telefoon uitziet. |

## Responsive: je site op een telefoon

Drie cards naast elkaar passen niet op een smal scherm. Past je site zich aan het scherm aan, dan is hij responsive.
{: .sub}

1. **Een smal scherm.** Een telefoon is zo'n `400px` breed. Drie cards naast elkaar worden dan heel smal.
2. **Test met Ctrl + Shift + M.** Daarmee zet je in de DevTools device mode aan. Kies bovenin een telefoon, zoals iPhone SE.
3. **De viewport-tag.** In je `<head>` staat `<meta name="viewport" ...>`. Die kwam er met `!` + Tab. Zonder die tag doet een telefoon alsof hij een groot scherm is.

<div class="naast" markdown>

```demo titel="Laptop: past"
<style>.k{display:flex;gap:8px}.k div{flex:1;background:#E8EAF6;padding:14px 6px;text-align:center;border-radius:6px}</style>
<div class="k"><div>card</div><div>card</div><div>card</div></div>
```

```demo titel="Telefoon: te smal"
<style>.t{width:150px;margin:0 auto;border:3px solid #1B1F3B;border-radius:14px;padding:8px}.k{display:flex;gap:4px}.k div{flex:1;background:#E8EAF6;padding:14px 0;text-align:center;border-radius:4px;font-size:10px;overflow:hidden}</style>
<div class="t"><div class="k"><div>card</div><div>card</div><div>card</div></div></div>
```

</div>

!!! tip "Eerst kijken, dan aanpassen"
    Open al je pagina's in device mode. Schrijf op wat te smal is of uitsteekt.

## Andere CSS voor een smal scherm

Met een media query schrijf je rules die alleen op een smal scherm gelden.
{: .sub}

1. **`@media (max-width: 600px)`.** Alles tussen de accolades geldt alleen als het scherm `600px` of smaller is. Die `600px` is je breakpoint: de breedte waarbij je layout verandert.
2. **Twee paar accolades.** Eén paar voor de media query. Daarbinnen staan je gewone rules, met hun eigen accolades.
3. **Onderaan je `style.css`.** Zet de media query helemaal onderaan. Dan gaat hij voor op de rules erboven. Dat is een override.

```css
@media (max-width: 600px) {
  .cards {
    flex-direction: column;
  }
}
```

<div class="naast" markdown>

```demo titel="Breder dan `600px`"
<style>.k{display:flex;gap:8px}.k div{flex:1;background:#E8EAF6;padding:10px;text-align:center;border-radius:6px}</style>
<div class="k"><div>card</div><div>card</div><div>card</div></div>
```

```demo titel="`600px` of smaller"
<style>.k{display:flex;flex-direction:column;gap:6px;width:150px;margin:0 auto}.k div{background:#E8EAF6;padding:8px;text-align:center;border-radius:6px}</style>
<div class="k"><div>card</div><div>card</div><div>card</div></div>
```

</div>

!!! let-op "Tel je accolades"
    Mist er een `}`, dan werkt alles eronder niet meer. Sla op, dan zet Prettier je indentation goed. Staat de laatste `}` niet helemaal links? Dan mist er ergens een `}`.

??? check "Check: op je telefoon"
    **1. In `style.css` staat CSS binnen `@media (max-width: 600px) { }`. Wanneer geldt die CSS?**

    - A. Altijd
    - B. Als het scherm `600px` breed is of smaller
    - C. Als het scherm breder is dan `600px`
    - D. Alleen bij printen

    **2. Waar zet je je media query in `style.css`?**

    - A. Helemaal bovenaan
    - B. In de `<head>`
    - C. Helemaal onderaan
    - D. In een apart bestand

    ??? antwoord "Bekijk de antwoorden"
        **1. B – als het scherm `600px` of smaller is.** `max-width` betekent: tot en met deze breedte. Op een laptop geldt die rule dus niet.

        **2. C – helemaal onderaan.** Zeggen twee rules iets anders over hetzelfde element, dan gaat de onderste voor. Staat je media query bovenaan, dan gaat de gewone rule eronder voor.

!!! opdracht "8. Maak je site responsive"
    Ongeveer 15 minuten · Je werkt in: `opdracht-8`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-7` naar `opdracht-8`.
    2. Druk in de DevTools op Ctrl + Shift + M en kies bovenin een telefoon.
    3. Zet onderaan `style.css` een media query voor schermen tot `600px`.
    4. Zet daarin je cards onder elkaar.
    5. Doe hetzelfde voor je `<header>`, je foto met tekst en je `<footer>`.
    6. Is je foto nu te klein? Maak hem in de media query weer breder.

    ??? hint "Codehint (niet het antwoord)"
        ```css
        @media (max-width: 600px) {
          nav ul {
            flex-direction: ...;
          }
        }
        ```

    !!! klaar "Je bent klaar als:"
        Op een laptop staan je cards naast elkaar. In device mode staat alles onder elkaar en steekt er niets uit.

=== eindopdracht | Eindopdracht
!!! opdracht eind "Zet je site in de rij"
    Je werkt in je map `eindopdracht`. Kopieer eerst alle bestanden en mappen uit `opdracht-8` naar `eindopdracht`.
    {: .meta}

    **Op je site staat:**

    - Map `eindopdracht` met je drie pagina's, `style.css` en de map `images`
    - Een `<header>` met je naam links en je menu rechts, op dezelfde hoogte
    - Een menu met `display: flex` en `gap`, zonder `inline-block`
    - Cards naast elkaar met ruimte ertussen, op al je pagina's
    - Minstens vier hobbycards, even breed, die naar een nieuwe regel schuiven als het venster smaller wordt
    - Op je homepage een foto met tekst ernaast, met de tekst in de hoogte in het midden naast de foto
    - Een `<footer>` met minstens drie onderdelen, zoals je mailadres, je stad en © met je naam, verdeeld over de breedte
    - Een responsive layout: met een media query staat alles onder elkaar op schermen tot `600px`
    {: .checklist}

    !!! klaar "Je bent klaar als:"
        Alles uit de lijst hierboven staat op je site. Op een laptop staan je naam en je menu op dezelfde hoogte en staan je cards naast elkaar. Maak je het venster smaller, dan schuiven je hobbycards naar een nieuwe regel. In device mode staat alles onder elkaar en steekt er niets uit.

    !!! tip "Bonus (niet verplicht)"
        Geef één card `flex: 2`, zodat hij twee keer zo breed wordt. Of zet op je contactpagina twee cards naast elkaar.

Alles wat je nodig hebt, heb je in de mini-opdrachten al een keer gemaakt. Kijk gerust terug in je eigen mappen.

## Inleveren

Zip de hele map `module4-jouwnaam`. Daarin zitten `opdracht-1` tot en met `opdracht-8` en de map `eindopdracht`. Noem de zip `module4-jouwnaam.zip`.

**Checklist: vink af voordat je inlevert**

- Map `module4-jouwnaam` met `opdracht-1` tot en met `opdracht-8`
- Map `eindopdracht` met drie html-bestanden en `style.css`
- Een `<div>` om je cards op elke pagina
- De media query helemaal onderaan `style.css`
- Geen gele driehoekjes meer in de DevTools
- Alle map- en bestandsnamen met kleine letters
- Alles opgeslagen met Ctrl + S
- Elke pagina getest in device mode
{: .checklist}

!!! tip "Zo maak je een zip"
    Rechtsklik op de map `module4-jouwnaam` en kies **Comprimeren naar > ZIP-bestand**. Op oudere Windows: **Kopiëren naar > Gecomprimeerde map**.

!!! tip "Werk je thuis?"
    Je hebt VS Code en een browser nodig, zoals Chrome of Edge. Device mode zit in de DevTools van je browser, je hebt geen echte telefoon nodig. Kom je er niet uit? Schrijf je vraag op en neem hem mee.

Twijfel je of iets af is? Kijk bij **Je bent klaar als** bij die opdracht.

=== werkt-het-niet | Debugging: werkt het niet?
Met de DevTools en het label `flex` vind je de fout meestal binnen een minuut.
{: .sub}

1. **Heb je alles opgeslagen?** Een witte stip op een tabblad in VS Code betekent: nog niet opgeslagen.
2. **Staat `display: flex` op de goede plek?** Op de container, de parent. Niet op de items zelf.
3. **Staan je items direct in de container?** Alleen wat er direct in staat, doet mee. Kijk in Elements hoe je HTML genest is.
4. **`justify-content` doet niets?** Er is geen ruimte over. De items vullen de rij al.
5. **Media query werkt niet?** Staat hij onderaan? Kloppen alle accolades? Staat de viewport-tag in je `<head>`?

!!! tip "Nog steeds niet?"
    Vraag eerst een klasgenoot, daarna je docent. Laat de DevTools openstaan en klik op het label `flex`, dan zoeken jullie samen.

=== naslag | Naslag
## flexbox

Alles van blok 1 t/m 6 bij elkaar. Kijk hier eerst als je iets kwijt bent.
{: .sub}

Op de container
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

Op de items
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
    De container is het element met `display: flex`. Alleen wat er direct in staat, zijn items.

!!! tip "De values op een rij"
    **`justify-content`:** `flex-start`, `center`, `flex-end`, `space-between`.<br>
    **`align-items`:** `stretch`, `flex-start`, `center`, `flex-end`.

## Header, menu en telefoon

Alles van blok 7 en 8, en de DevTools.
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

!!! tip "DevTools"
    F12 opent ze. Klik op het label `flex` voor de paarse lijnen. Het icoontje naast `display: flex` opent de flex-knoppen. Ctrl + Shift + M toont een telefoon.

!!! onthoud "Onthoud"
    Flex zet je op de parent. De media query staat helemaal onderaan je `style.css`.

=== vaktermen | Vaktermen
Leer vooral de Engelse vakterm. De vertaling helpt je om hem te begrijpen, maar in het werk gebruik je de vakterm. De termen van module 1 tot en met 3 staan op de pagina Vaktermen van die modules.
{: .sub}

!!! vakterm "De belangrijkste vaktermen van module 4"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **layout** | indeling | Hoe de elementen op je pagina staan. |
    | **flexbox** (flexible box) | flexibele doos | De techniek in CSS om elementen in een rij of onder elkaar te zetten. |
    | **block** | blok | Een element dat de hele breedte pakt, zoals `<div>`. Het volgende element komt eronder. |
    | **inline** | in de regel | Een element dat zo breed is als de inhoud, zoals `<a>`. Het volgende element komt ernaast. |
    | **container** | houder, doos | Het element met `display: flex`. Je kent het woord al uit module 2. |
    | **item** | onderdeel | Een element dat direct in de container staat. |
    | **parent** | ouder | Het element waar een ander element direct in staat. |
    | **child** (meer dan één: children) | kind | Een element dat direct in een ander element staat. |
    | **gap** | tussenruimte | De ruimte tussen de items. |
    | **row** | rij | De items staan naast elkaar. |
    | **column** | kolom | De items staan onder elkaar. |
    | **default** | standaard | De value die geldt als je zelf niets invult. |
    | **wrap** | laten doorlopen | Items die niet meer passen, gaan naar een nieuwe regel. |
    | **responsive** | past zich aan | Je site past zich aan de breedte van het scherm aan. Zo werkt hij op een laptop en op een telefoon. |
    | **media query** | vraag over het scherm | CSS die alleen geldt bij een bepaalde schermbreedte. |
    | **breakpoint** | omslagpunt | De schermbreedte waarbij je layout verandert, zoals `600px`. |

## Andere vaktermen in deze module

Deze termen kom je in module 4 ook tegen. Je hoeft ze niet uit je hoofd te leren, maar je kunt ze hier opzoeken.
{: .sub}

| Vakterm | Vertaling | Uitleg |
|---|---|---|
| **direction** | richting | Komt voor in `flex-direction`: `row` of `column`. |
| **main axis** | hoofdrichting | De richting waarin de items staan. Bij `row` is dat van links naar rechts. |
| **justify** | verdelen | Komt voor in `justify-content`: de items verdelen over de main axis. |
| **space-between** | ruimte ertussen | Het eerste item staat links, het laatste rechts en de ruimte komt ertussen. |
| **cross axis** | dwarsrichting | De richting dwars op de main axis. Bij `row` is dat van boven naar beneden. |
| **align** | uitlijnen | Komt voor in `align-items`: de items goed zetten op de cross axis. |
| **stretch** | uitrekken | Alle items worden even hoog. |
| **min-width** | minimale breedte | Een element wordt nooit smaller dan deze maat. |
| **viewport** | zichtbaar deel | Het deel van het scherm waarin je pagina staat. |
| **device mode** | telefoonweergave | De stand in de DevTools waarmee je ziet hoe je site er op een telefoon uitziet. |
| **display** | weergave | De property waarmee je kiest tussen `block`, `inline` en `flex`. |
| **start / end** | begin / eind | Komt voor in `flex-start` en `flex-end`: links of rechts, boven of onder. |
