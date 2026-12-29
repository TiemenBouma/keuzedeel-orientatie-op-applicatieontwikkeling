---
nr: 5
titel: JavaScript: je pagina reageert
kort: Je bouwt het spel Raad het getal op een nieuwe pagina in je eigen site.
tags: js let | js querySelector() | js addEventListener() | js if ()
---

=== start | Start

## Dit ga je maken

Aan het eind van deze module staat er een nieuwe pagina `spel.html` op je site, met een spel dat werkt. De computer kiest een geheim getal van 1 tot en met 100. De speler raadt welk getal het is. Na elke gok staat op de pagina of het geheime getal hoger of lager is.

| Wat zie je?                           | Hoe doe je dat?               |
| ------------------------------------- | ----------------------------- |
| Een veld om een getal in te typen en een knop | een `<input>`, een `<button>` en `addEventListener` |
| De melding Hoger!, Lager! of Goed geraden! | `if`, `else if` en `else` |
| Een geheim getal en een teller met het aantal pogingen | `Math.random` en `let` |
| Een groene melding bij het goede getal en een knop die de spelregels laat zien | `classList` |

```demo titel="Zo kan je spel er aan het eind uitzien. Je kunt het hier al spelen."
<style>
body{font-family:Arial,sans-serif;color:#1B1F3B;margin:0;padding:14px;font-size:15px;background:#fff}
.card{background:#E8EAF6;border-radius:10px;padding:14px 16px}
.card h2{margin:0 0 6px;font-size:19px}.card p{margin:6px 0}
button{padding:7px 14px;border:0;border-radius:6px;background:#2965F1;color:#fff;font-size:15px;cursor:pointer;font-family:Arial,sans-serif}
button.donkerknop{background:#1B1F3B}
input{width:90px;padding:6px;font-size:15px;border:1px solid #9aa0c3;border-radius:5px}
.row{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
#melding{font-weight:bold;min-height:20px}
.correct{color:#1E8E4E}.wrong{color:#E44D26}
.hidden{display:none}
small{color:#5b6075}
.label{font-size:12px;color:#5b6075;margin:0 0 4px}
.twee{display:flex;gap:14px}.twee>div{flex:1}
</style><div class="card"><h2>Raad het getal</h2><p>Ik denk aan een getal van 1 tot en met 100.</p>
<div class="row"><input id="gok" type="number" min="1" max="100" placeholder="1 - 100"><button id="raad">Raad!</button><button id="opnieuw" class="donkerknop">Opnieuw</button></div>
<p id="melding"></p><small>Pogingen: <span id="teller">0</span></small></div><script>
const invoer = document.querySelector("#gok");
const melding = document.querySelector("#melding");
const teller = document.querySelector("#teller");
let geheim = Math.floor(Math.random() * 100) + 1;
let pogingen = 0;
document.querySelector("#raad").addEventListener("click", function () {
  const gok = Number(invoer.value);
  melding.classList.remove("correct");
  melding.classList.remove("wrong");
  if (invoer.value === "") { melding.textContent = "Vul eerst een getal in."; }
  else if (gok > geheim) { melding.textContent = "Lager!"; melding.classList.add("wrong"); pogingen = pogingen + 1; }
  else if (gok < geheim) { melding.textContent = "Hoger!"; melding.classList.add("wrong"); pogingen = pogingen + 1; }
  else { melding.textContent = "Goed geraden!"; melding.classList.add("correct"); pogingen = pogingen + 1; }
  teller.textContent = pogingen;
});
document.querySelector("#opnieuw").addEventListener("click", function () {
  geheim = Math.floor(Math.random() * 100) + 1;
  pogingen = 0; teller.textContent = pogingen;
  melding.textContent = ""; invoer.value = "";
  melding.classList.remove("correct"); melding.classList.remove("wrong");
});
</script>
```

!!! tip "Wil je iets terugkijken?"
    Op de pagina's Naslag van [module 1](../module-1/naslag.html), [module 2](../module-2/naslag.html), [module 3](../module-3/naslag.html) en [module 4](../module-4/naslag.html) staat alle code van die modules bij elkaar. In deze module heb je vooral de selectors nodig: `#` voor een `id` en `.` voor een class. Die gebruik je ook in JavaScript.

## Zo werk je

Voor deze module maak je in Documenten een nieuwe map: `module5-jouwnaam`. In die map zet je de mappen `opdracht-1` tot en met `opdracht-8` en de map `eindopdracht`. Dat doe je in opdracht 1.

In deze module werk je verder aan de site die je in module 4 hebt gemaakt. In `opdracht-1` zet je daarom een kopie van je eindopdracht van module 4. Vanaf opdracht 2 begin je steeds met een kopie van je vorige opdracht: je kopieert alle bestanden en mappen uit de vorige opdrachtmap naar de volgende opdrachtmap.

Je maakt twee nieuwe bestanden: `spel.html` en `script.js`. In `spel.html` staat de pagina met je spel. In `script.js` schrijf je je JavaScript.

De blokken zijn op dezelfde manier opgebouwd. Je leest eerst de **uitleg**. Daarna beantwoord je de vragen bij de **check**. Zo weet je of je de uitleg begrijpt. Tot slot maak je een **mini-opdracht** in VS Code.

| Blok | Onderwerp                                                      |
| ---- | -------------------------------------------------------------- |
| 1    | Kennismaken met JavaScript: de Console en `script.js` koppelen |
| 2    | Variabelen: `const` en `let`, string en number                    |
| 3    | Een element zoeken en de tekst veranderen: `querySelector` en `textContent` |
| 4    | Een knop die werkt: `addEventListener`                           |
| 5    | Classes toevoegen en weghalen: `classList` en `toggle` |
| 6    | Lezen wat de bezoeker typt: `<input>`, `value` en `Number()` |
| 7    | Hoger of lager: `if`, `else if` en `else`                            |
| 8    | Een willekeurig getal, een teller en opnieuw beginnen: `Math.random` en `let` |

=== blok-1 | Kennismaken met JavaScript
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **JavaScript** | programmeertaal voor websites | De programmeertaal waarmee je pagina reageert op wat de bezoeker doet, bijvoorbeeld klikken op een knop. |
    | **script** | programmaatje | Een bestand met JavaScript, zoals `script.js`. |
    | **error** | fout, foutmelding | Een fout in je code. In de Console zie je een rode melding. De browser voert de JavaScript na de fout niet meer uit. |
    | **log** | opschrijven | Komt voor in `console.log`. Daarmee zet je een bericht in de Console. |
    | **defer** | uitstellen | Een attribute van de script-tag. De browser voert je script dan pas uit als alle HTML van de pagina gelezen is. |

## De Console

De Console is een tabblad in de DevTools waarop de browser meldingen en fouten laat zien. In module 3 zag je er de melding 404 als de browser een foto niet kon vinden. In deze module gebruik je de Console om je JavaScript te controleren.
{: .sub}

1. **Open de Console.** Open je pagina met Live Server en druk op F12. Klik daarna bovenin de DevTools op het tabblad Console. Zie je dit tabblad niet? Klik dan op &gt;&gt; om meer tabbladen te zien.
2. **Lees de berichten van je code.** Met `console.log` zet je zelf een bericht in de Console. Rechts naast het bericht staan de naam van het bestand en het nummer van de regel code.
3. **Lees de errors.** Een fout in je JavaScript zie je als een rode melding. Dat heet een error. De browser voert de code na de fout niet meer uit.
4. **Zoek de regel met de fout.** Rechts naast een error staat bijvoorbeeld `script.js:2`. De fout staat dan in `script.js` op regel 2. Klik op deze tekst om de regel te zien.
5. **Maak de Console leeg.** Klik daarvoor linksboven in de Console op het rondje met de streep erdoor.

```demo titel="De Console met een bericht van regel 1 en een error op regel 2"
<style>
.dt{font-family:Consolas,monospace;font-size:13px;border:1px solid #c9ccd8;border-radius:6px;overflow:hidden;background:#fff}
.dt .tabs{background:#f1f3f4;border-bottom:1px solid #c9ccd8;padding:5px 8px;font-family:Arial,sans-serif;font-size:12px;color:#5f6368}
.dt .tabs b{color:#1a73e8;border-bottom:2px solid #1a73e8;padding-bottom:3px;margin:0 8px}
.dt .r{display:flex;justify-content:space-between;gap:10px;padding:4px 10px;border-bottom:1px solid #eee}
.dt .r u{color:#5f6368;text-decoration:underline}
.dt .r.wrong{background:#fdeceb;color:#c5221f;border-color:#f6c6c2}
.dt .r.in{color:#1a73e8}
</style><div class="dt"><div class="tabs">Elements <b>Console</b> Sources</div><div class="r"><span>Hallo vanuit script.js!</span><u>script.js:1</u></div><div class="r wrong"><span>&#9940; Uncaught ReferenceError: consol is not defined</span><u>script.js:2</u></div></div>
```

!!! tip "Laat de Console openstaan"
    Laat de Console openstaan als je aan je JavaScript werkt. Je ziet een error dan direct.

!!! let-op "Een kleine typefout geeft al een error"
    Schrijf je `consol` in plaats van `console`, dan krijg je een error. Ook hoofdletters en kleine letters moeten precies kloppen.

## Wat is JavaScript?

JavaScript is de programmeertaal waarmee je een webpagina laat reageren op de bezoeker. Als de bezoeker op een knop klikt, kan JavaScript bijvoorbeeld een tekst op de pagina veranderen.
{: .sub}

1. **Vergelijk het met een huis.** HTML is het huis zelf: de muren, de deuren en het dak. CSS is de verf en de inrichting. JavaScript is de elektriciteit. Door de elektriciteit gaat er een lamp aan als je op een knop drukt.
2. **De browser voert je JavaScript uit.** Dat gebeurt regel voor regel, van boven naar beneden. Je hebt geen extra programma nodig.
3. **Je JavaScript staat in een eigen bestand.** Je CSS staat in `style.css`. Je JavaScript schrijf je in `script.js`.

```demo titel="Drie knoppen. Alleen de knop met JavaScript reageert als je erop klikt."
<style>
body{font-family:Arial,sans-serif;color:#1B1F3B;margin:0;padding:14px;font-size:15px;background:#fff}
.card{background:#E8EAF6;border-radius:10px;padding:14px 16px}
.card h2{margin:0 0 6px;font-size:19px}.card p{margin:6px 0}
button{padding:7px 14px;border:0;border-radius:6px;background:#2965F1;color:#fff;font-size:15px;cursor:pointer;font-family:Arial,sans-serif}
button.donkerknop{background:#1B1F3B}
input{width:90px;padding:6px;font-size:15px;border:1px solid #9aa0c3;border-radius:5px}
.row{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
#melding{font-weight:bold;min-height:20px}
.correct{color:#1E8E4E}.wrong{color:#E44D26}
.hidden{display:none}
small{color:#5b6075}
.label{font-size:12px;color:#5b6075;margin:0 0 4px}
.twee{display:flex;gap:14px}.twee>div{flex:1}
</style><div class="twee">
<div><p class="label">Alleen HTML</p><button style="all:revert">Klik mij</button></div>
<div><p class="label">HTML + CSS</p><button>Klik mij</button></div>
<div><p class="label">HTML + CSS + JavaScript</p><button id="k">Klik mij</button><p id="m" style="font-weight:bold;margin:6px 0;min-height:20px"></p></div>
</div><script>document.querySelector("#k").addEventListener("click", function () { document.querySelector("#m").textContent = "Je hebt geklikt!"; });</script>
```

!!! onthoud "HTML en JavaScript werken samen"
    In je HTML maak je de knop. In `script.js` schrijf je wat er gebeurt als iemand op de knop klikt.

## `script.js` koppelen

Het bestand `script.js` koppel je in de `<head>` van je pagina, net als `style.css`.
{: .sub}

1. **Maak het bestand `script.js`.** Zet het in dezelfde map als `spel.html`.
2. **Koppel het bestand aan je pagina.** Zet in de `<head>` van `spel.html` een script-tag met `src="script.js"`. Een script-tag heeft een closing tag: `</script>`.
3. **Zet `defer` in de script-tag.** De browser leest dan eerst alle HTML van de pagina en voert daarna pas je script uit. Zonder `defer` zoekt je script naar elementen die er nog niet zijn.

spel.html
{: .bestandsnaam}

```html
<head>
  <link rel="stylesheet" href="style.css" />
  <script src="script.js" defer></script>
</head>
```

script.js
{: .bestandsnaam}

```js
console.log("Hallo vanuit script.js!");
```

```demo titel="In de Console zie je het bericht uit `script.js`"
<style>
.dt{font-family:Consolas,monospace;font-size:13px;border:1px solid #c9ccd8;border-radius:6px;overflow:hidden;background:#fff}
.dt .tabs{background:#f1f3f4;border-bottom:1px solid #c9ccd8;padding:5px 8px;font-family:Arial,sans-serif;font-size:12px;color:#5f6368}
.dt .tabs b{color:#1a73e8;border-bottom:2px solid #1a73e8;padding-bottom:3px;margin:0 8px}
.dt .r{display:flex;justify-content:space-between;gap:10px;padding:4px 10px;border-bottom:1px solid #eee}
.dt .r u{color:#5f6368;text-decoration:underline}
.dt .r.wrong{background:#fdeceb;color:#c5221f;border-color:#f6c6c2}
.dt .r.in{color:#1a73e8}
</style><div class="dt"><div class="tabs">Elements <b>Console</b> Sources</div><div class="r"><span>Hallo vanuit script.js!</span><u>script.js:1</u></div></div>
```

!!! tip "Waarvoor gebruik je `console.log`?"
    Met `console.log("...")` zet je een bericht in de Console. Zie je het bericht, dan weet je dat de browser je script uitvoert. Op de pagina zelf ziet een bezoeker dit bericht niet.

??? check "Check: kennismaken met JavaScript"
    **1. Je koppelt `script.js` aan je HTML-pagina met `<script src="script.js" defer></script>`. Waar zet je die regel?**

    - A. In `style.css`
    - B. In de `<head>` van je HTML-bestand
    - C. In `script.js` zelf
    - D. Achter de `</html>`

    **2. In de Console staat een rode regel met de tekst `Uncaught ReferenceError` en daarachter `script.js:2`. Wat betekent dat?**

    - A. In `script.js` staat op regel 2 een fout.
    - B. Dit is een bericht dat je zelf met `console.log` hebt gemaakt.
    - C. In je CSS staat een typefout.
    - D. Je script is zonder fouten uitgevoerd.

    ??? antwoord "Bekijk de antwoorden"
        **1. B – in de `<head>` van je HTML-bestand.** Daar staat ook de koppeling naar `style.css`. Een script-tag is HTML en hoort dus niet in `style.css` of in `script.js`. Achter `</html>` hoort geen code meer te staan.

        **2. A – in `script.js` staat op regel 2 een fout.** Een rode melding met het woord Error is een fout in je JavaScript. Een bericht van `console.log` is niet rood. Een typefout in je CSS zie je niet in de Console, maar bij Styles.

!!! opdracht "1. Maak je spelpagina en koppel `script.js`"
    Ongeveer 15 minuten · Je werkt in: `opdracht-1`
    {: .meta}

    1. Maak in Documenten een map `module5-jouwnaam`. Maak daarin de mappen `opdracht-1` tot en met `opdracht-8` en de map `eindopdracht`.
    2. Kopieer alle bestanden en mappen uit de map `eindopdracht` van module 4 naar `opdracht-1`.
    3. Maak in `opdracht-1` een kopie van `contact.html` en geef de kopie de naam `spel.html`. Haal in `spel.html` alles weg wat in de `<main>` staat. Zet in de `<main>` een `<h2>` met de tekst Raad het getal. Pas ook de `<title>` aan.
    4. Zet in het menu van al je pagina's een link naar `spel.html` met de tekst Spel. Geef deze link op `spel.html` de class `active`. Haal op `spel.html` de class `active` weg bij de link naar `contact.html`.
    5. Maak in `opdracht-1` een bestand `script.js`. Koppel dit bestand in de `<head>` van `spel.html` met een script-tag met `defer`.
    6. Zet in `script.js` een `console.log` met een eigen bericht. Open `spel.html` met Live Server en controleer of je bericht in de Console staat.

    ??? hint "Codehint (niet het antwoord)"
        ```html
        <script src="..." defer></script>
        ```
        ```js
        console.log("...");
        ```

    !!! klaar "Je bent klaar als:"
        Op elke pagina staat Spel in het menu. Op `spel.html` staat de heading Raad het getal. In de Console staat je eigen bericht en er staan geen errors.

=== blok-2 | Variabelen
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **variable** | variabele | Een naam voor een waarde. Met die naam kun je de waarde later in je code weer gebruiken. |
    | **const** (constant) | vast | Hiermee maak je een variabele waarvan de waarde hetzelfde blijft. |
    | **let** | laten | Hiermee maak je een variabele waarvan de waarde later mag veranderen. |
    | **string** | tekst | Tekst tussen aanhalingstekens, zoals `"Sam"`. |
    | **number** | getal | Een getal waarmee je kunt rekenen, zoals `42`. Een number staat niet tussen aanhalingstekens. |
    | **camelCase** | kameelschrift | Een manier om namen te schrijven. Je schrijft de woorden aan elkaar en begint elk nieuw woord met een hoofdletter, zoals `raadKnop`. |

## Variabelen: namen voor je waarden

Een variabele is een naam voor een waarde. Met die naam gebruik je de waarde later in je code.
{: .sub}

1. **Met het teken `=` geef je een variabele een waarde.** Bij `const naam = "Sam";` krijgt de variabele `naam` de waarde `"Sam"`.
2. **Gebruik `const` als de waarde hetzelfde blijft.** Dat is bijvoorbeeld zo bij je naam. Probeer je de waarde later toch te veranderen, dan krijg je een error.
3. **Gebruik `let` als de waarde later verandert.** Dat is bijvoorbeeld zo bij een score of een aantal pogingen. Je schrijft `let` alleen als je de variabele maakt. Verander je daarna de waarde, dan schrijf je alleen de naam: `punten = 10;`.

script.js
{: .bestandsnaam}

```js
const naam = "Sam";
let punten = 0;
console.log(naam);
console.log(punten);

punten = 10;
console.log(punten);
```

```demo titel="Boven: de onderdelen van een regel met `const`. Onder: wat de code hierboven in de Console zet."
<style>
body{font-family:Arial,sans-serif;color:#1B1F3B;margin:0;padding:14px;font-size:15px;background:#fff}
.card{background:#E8EAF6;border-radius:10px;padding:14px 16px}
.card h2{margin:0 0 6px;font-size:19px}.card p{margin:6px 0}
button{padding:7px 14px;border:0;border-radius:6px;background:#2965F1;color:#fff;font-size:15px;cursor:pointer;font-family:Arial,sans-serif}
button.donkerknop{background:#1B1F3B}
input{width:90px;padding:6px;font-size:15px;border:1px solid #9aa0c3;border-radius:5px}
.row{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
#melding{font-weight:bold;min-height:20px}
.correct{color:#1E8E4E}.wrong{color:#E44D26}
.hidden{display:none}
small{color:#5b6075}
.label{font-size:12px;color:#5b6075;margin:0 0 4px}
.twee{display:flex;gap:14px}.twee>div{flex:1}
</style><style>
.cl{display:flex;flex-wrap:wrap;gap:4px;align-items:flex-start}
.cl .st{display:flex;flex-direction:column;align-items:center;gap:6px}
.cl code{font-family:Consolas,monospace;font-size:17px;background:#1B1F3B;color:#fff;padding:6px 8px;border-radius:6px;border-bottom:4px solid}
.cl span{font-size:13px;font-weight:bold;text-align:center;max-width:130px}
</style><div class="cl"><div class="st"><code style="border-color:#E44D26">const</code><span style="color:#E44D26">soort variabele</span></div><div class="st"><code style="border-color:#2965F1">naam</code><span style="color:#2965F1">de naam</span></div><div class="st"><code style="border-color:#5b6075">=</code><span style="color:#5b6075">krijgt de waarde</span></div><div class="st"><code style="border-color:#1E8E4E">"Sam"</code><span style="color:#1E8E4E">de waarde</span></div><div class="st"><code style="border-color:#5b6075">;</code><span style="color:#5b6075">einde van de regel</span></div></div><div style="height:12px"></div><style>
.dt{font-family:Consolas,monospace;font-size:13px;border:1px solid #c9ccd8;border-radius:6px;overflow:hidden;background:#fff}
.dt .tabs{background:#f1f3f4;border-bottom:1px solid #c9ccd8;padding:5px 8px;font-family:Arial,sans-serif;font-size:12px;color:#5f6368}
.dt .tabs b{color:#1a73e8;border-bottom:2px solid #1a73e8;padding-bottom:3px;margin:0 8px}
.dt .r{display:flex;justify-content:space-between;gap:10px;padding:4px 10px;border-bottom:1px solid #eee}
.dt .r u{color:#5f6368;text-decoration:underline}
.dt .r.wrong{background:#fdeceb;color:#c5221f;border-color:#f6c6c2}
.dt .r.in{color:#1a73e8}
</style><div class="dt"><div class="tabs">Elements <b>Console</b> Sources</div><div class="r"><span>Sam</span><u>script.js:3</u></div><div class="r"><span>0</span><u>script.js:4</u></div><div class="r"><span>10</span><u>script.js:7</u></div></div>
```

!!! tip "Schrijf namen in camelCase"
    In de naam van een variabele mag geen spatie staan. Bestaat een naam uit meer woorden, schrijf de woorden dan aan elkaar en begin elk nieuw woord met een hoofdletter. Voorbeelden zijn `geheimGetal` en `raadKnop`. Deze schrijfwijze heet camelCase, omdat de hoofdletters lijken op de bulten van een kameel (camel).

## String en number

JavaScript maakt verschil tussen tekst en getallen. Tekst heet een string en een getal heet een number.
{: .sub}

1. **Een string is tekst.** Een string staat altijd tussen aanhalingstekens, bijvoorbeeld `"Sam"`.
2. **Een number is een getal.** Een number staat niet tussen aanhalingstekens, bijvoorbeeld `17`. Met numbers kun je rekenen: `+` is optellen, `-` is aftrekken, `*` is vermenigvuldigen en `/` is delen.
3. **Met `+` zet je strings achter elkaar.** De code `"Hoi " + naam` wordt één string: `"Hoi Sam"`. Let op de spatie achter Hoi. Zonder die spatie staat er HoiSam.

script.js
{: .bestandsnaam}

```js
const naam = "Sam";
const leeftijd = 17;

console.log(leeftijd + 1);
console.log("Hoi " + naam);
console.log("5" + 5);
```

```demo titel="Dit staat er in de Console"
<style>
.dt{font-family:Consolas,monospace;font-size:13px;border:1px solid #c9ccd8;border-radius:6px;overflow:hidden;background:#fff}
.dt .tabs{background:#f1f3f4;border-bottom:1px solid #c9ccd8;padding:5px 8px;font-family:Arial,sans-serif;font-size:12px;color:#5f6368}
.dt .tabs b{color:#1a73e8;border-bottom:2px solid #1a73e8;padding-bottom:3px;margin:0 8px}
.dt .r{display:flex;justify-content:space-between;gap:10px;padding:4px 10px;border-bottom:1px solid #eee}
.dt .r u{color:#5f6368;text-decoration:underline}
.dt .r.wrong{background:#fdeceb;color:#c5221f;border-color:#f6c6c2}
.dt .r.in{color:#1a73e8}
</style><div class="dt"><div class="tabs">Elements <b>Console</b> Sources</div><div class="r"><span>18</span><u>script.js:4</u></div><div class="r"><span>Hoi Sam</span><u>script.js:5</u></div><div class="r"><span>55</span><u>script.js:6</u></div></div>
```

!!! let-op "`"5" + 5` is geen `10`"
    De eerste `"5"` staat tussen aanhalingstekens en is dus een string. Is een van de twee waarden een string, dan rekent JavaScript niet. JavaScript zet de waarden achter elkaar en de uitkomst is `"55"`. In blok 6 is dit belangrijk als je een getal uit een input leest.

??? check "Check: variabelen"
    **1. Je maakt een variabele `pogingen` die begint bij `0`. Later in je code wordt de waarde steeds 1 groter. Hoe maak je die variabele?**

    - A. `const pogingen = 0;`
    - B. `let pogingen = 0;`
    - C. `change pogingen = 0;`
    - D. `pogingen == 0;`

    **2. Wat staat er in de Console na `console.log("3" + 4);`?**

    - A. `7`
    - B. `34`
    - C. `"3" + 4`
    - D. Een rode error

    ??? antwoord "Bekijk de antwoorden"
        **1. B – `let pogingen = 0;`.** De waarde verandert later, dus je gebruikt `let`. Bij `const` krijg je een error als je de waarde verandert. `change` bestaat niet in JavaScript. Met `==` vergelijk je twee waarden. Je geeft er geen waarde mee.

        **2. B – `34`.** `"3"` staat tussen aanhalingstekens en is dus een string. JavaScript rekent dan niet, maar zet de twee waarden achter elkaar. Je krijgt geen error.

!!! opdracht "2. Maak je eerste variabelen"
    Ongeveer 10 minuten · Je werkt in: `opdracht-2`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-1` naar `opdracht-2`.
    2. Maak in `script.js` een variabele met je eigen naam als waarde. Bedenk of je daarvoor `const` of `let` nodig hebt.
    3. Maak met `const` een variabele `geheim` met de waarde `42`. Maak ook een variabele `pogingen` met de waarde `0`. De waarde van `pogingen` moet later kunnen veranderen.
    4. Zet met `console.log` een zin in de Console waarin je naam staat, bijvoorbeeld Hoi Sam. Gebruik daarvoor een string, het teken `+` en je variabele. Zet daarna ook `pogingen` in de Console.
    5. Geef `pogingen` daaronder de waarde `1` en zet `pogingen` opnieuw in de Console.
    6. Geef onderaan in `script.js` ook `geheim` een andere waarde: `geheim = 50;`. Lees de error in de Console. Haal deze regel daarna weer weg.

    ??? hint "Codehint (niet het antwoord)"
        ```js
        const stad = "Utrecht";
        let score = 0;
        score = 5;
        console.log("Ik woon in " + ...);
        ```

    !!! klaar "Je bent klaar als:"
        In de Console staan je zin met je naam en daarna de getallen 0 en 1. Je hebt de error over `geheim` gezien. Je hebt de regel met de fout weggehaald, dus nu staan er geen errors meer.

=== blok-3 | Een element zoeken en veranderen
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **function** | functie | Een groep regels code die bij elkaar horen. De browser voert deze regels pas uit als de function wordt gebruikt. |
    | **document** | document | De naam waarmee je in JavaScript de hele pagina aanwijst. |
    | **querySelector** | zoeken met een selector | Een function waarmee je een element op je pagina zoekt. Je gebruikt daarvoor een selector, net als in CSS. |
    | **textContent** | tekstinhoud | De tekst die in een element staat. |
    | **null** | niets | De waarde die je krijgt als `querySelector` geen element heeft gevonden. |

## Een element zoeken

Wil je met JavaScript een element veranderen? Dan zoek je eerst dat element op je pagina.
{: .sub}

1. **Geef het element in je HTML een `id`.** Een voorbeeld is `<p id="melding">`. Hetzelfde `id` mag maar één keer op een pagina voorkomen.
2. **Zoek het element met `querySelector`.** De code `document.querySelector("#melding")` zoekt het element met `id="melding"`. Je gebruikt dezelfde selectors als in CSS. Voor een `id` schrijf je dus een `#`.
3. **Bewaar het element in een variabele.** Je hoeft het element dan maar één keer te zoeken. Daarna gebruik je in je code de naam van de variabele. Gebruik `const`, want het is steeds hetzelfde element.

spel.html
{: .bestandsnaam}

```html
<p id="melding">Ik denk aan een getal.</p>
```

script.js
{: .bestandsnaam}

```js
const melding = document.querySelector("#melding");
console.log(melding);
```

```demo titel="De onderdelen van `document.querySelector`"
<style>
body{font-family:Arial,sans-serif;color:#1B1F3B;margin:0;padding:14px;font-size:15px;background:#fff}
.card{background:#E8EAF6;border-radius:10px;padding:14px 16px}
.card h2{margin:0 0 6px;font-size:19px}.card p{margin:6px 0}
button{padding:7px 14px;border:0;border-radius:6px;background:#2965F1;color:#fff;font-size:15px;cursor:pointer;font-family:Arial,sans-serif}
button.donkerknop{background:#1B1F3B}
input{width:90px;padding:6px;font-size:15px;border:1px solid #9aa0c3;border-radius:5px}
.row{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
#melding{font-weight:bold;min-height:20px}
.correct{color:#1E8E4E}.wrong{color:#E44D26}
.hidden{display:none}
small{color:#5b6075}
.label{font-size:12px;color:#5b6075;margin:0 0 4px}
.twee{display:flex;gap:14px}.twee>div{flex:1}
</style><style>
.cl{display:flex;flex-wrap:wrap;gap:4px;align-items:flex-start}
.cl .st{display:flex;flex-direction:column;align-items:center;gap:6px}
.cl code{font-family:Consolas,monospace;font-size:17px;background:#1B1F3B;color:#fff;padding:6px 8px;border-radius:6px;border-bottom:4px solid}
.cl span{font-size:13px;font-weight:bold;text-align:center;max-width:130px}
</style><div class="cl"><div class="st"><code style="border-color:#2965F1">document</code><span style="color:#2965F1">de hele pagina</span></div><div class="st"><code style="border-color:#E44D26">.querySelector</code><span style="color:#E44D26">zoek een element</span></div><div class="st"><code style="border-color:#1E8E4E">("#melding")</code><span style="color:#1E8E4E">met deze selector</span></div></div>
```

!!! tip "Wat betekent de punt in deze code?"
    Links van de punt staat waar je iets mee doet, bijvoorbeeld de pagina. Rechts van de punt staat wat je ermee doet.

    **Voorbeeld 1**

    ```js
    document.querySelector("#melding");
    ```

    Links van de punt staat `document`. Dat is de pagina. Rechts van de punt staat `querySelector`. Dat is een function die een element zoekt. De hele regel betekent: zoek op de pagina het element met `id="melding"`.

    **Voorbeeld 2**

    ```js
    console.log(melding);
    ```

    Links van de punt staat `console`. Dat is de Console in de DevTools. Rechts van de punt staat `log`. Dat is een function die een bericht opschrijft. De hele regel betekent: zet de waarde van `melding` in de Console.

## De tekst veranderen

Met `textContent` verander je de tekst in een element.
{: .sub}

1. **`textContent` is de tekst die in het element staat.** De code `melding.textContent` is dus de tekst in het element dat je in de variabele `melding` hebt bewaard.
2. **Met `=` geef je het element een nieuwe tekst.** De oude tekst verdwijnt.
3. **Je HTML-bestand verandert niet.** JavaScript verandert alleen de pagina in de browser. In VS Code staat in `spel.html` nog steeds de oude tekst. In de DevTools zie je bij Elements de nieuwe tekst.

script.js
{: .bestandsnaam}

```js
const melding = document.querySelector("#melding");
melding.textContent = "Raad maar!";
```

```demo titel="De tekst op de pagina zonder en met deze twee regels JavaScript"
<style>
body{font-family:Arial,sans-serif;color:#1B1F3B;margin:0;padding:14px;font-size:15px;background:#fff}
.card{background:#E8EAF6;border-radius:10px;padding:14px 16px}
.card h2{margin:0 0 6px;font-size:19px}.card p{margin:6px 0}
button{padding:7px 14px;border:0;border-radius:6px;background:#2965F1;color:#fff;font-size:15px;cursor:pointer;font-family:Arial,sans-serif}
button.donkerknop{background:#1B1F3B}
input{width:90px;padding:6px;font-size:15px;border:1px solid #9aa0c3;border-radius:5px}
.row{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
#melding{font-weight:bold;min-height:20px}
.correct{color:#1E8E4E}.wrong{color:#E44D26}
.hidden{display:none}
small{color:#5b6075}
.label{font-size:12px;color:#5b6075;margin:0 0 4px}
.twee{display:flex;gap:14px}.twee>div{flex:1}
</style><div class="twee"><div><p class="label">Zonder JavaScript</p><div class="card"><p id="a">Ik denk aan een getal.</p></div></div>
<div><p class="label">Met JavaScript</p><div class="card"><p><b>Raad maar!</b></p></div></div></div>
```

!!! let-op "Staat er `null` in de Console?"
    Dan heeft `querySelector` geen element gevonden. Controleer of het `id` in je HTML precies hetzelfde is geschreven als in je JavaScript. Controleer ook of je in `querySelector` een `#` voor de naam hebt gezet.

??? check "Check: een element zoeken en veranderen"
    **1. Welke regel vindt het element `<p id="uitslag">`?**

    - A. `document.querySelector("uitslag");`
    - B. `document.querySelector("#uitslag");`
    - C. `document.querySelector(".uitslag");`
    - D. `document.find("#uitslag");`

    **2. Met `querySelector` heb je een `<p>` op je pagina gezocht en in de variabele `melding` bewaard. Wat doet `melding.textContent = "Hoger!";`?**

    - A. In de Console komt de tekst Hoger! te staan.
    - B. In de `<p>` op de pagina komt de tekst Hoger! te staan.
    - C. In je HTML-bestand in VS Code komt de tekst Hoger! te staan.
    - D. Op de pagina komt een tweede `<p>` met de tekst Hoger! te staan.

    ??? antwoord "Bekijk de antwoorden"
        **1. B – `document.querySelector("#uitslag");`.** Voor een `id` schrijf je een hekje, net als in CSS. Zonder hekje zoekt JavaScript naar een tag met de naam `uitslag`. Met een punt zoekt JavaScript naar een class. `document.find` bestaat niet en geeft een error.

        **2. B – in de `<p>` op de pagina komt de tekst Hoger! te staan.** `textContent` is de tekst in het element. Met `=` verander je die tekst op de pagina in de browser. Je HTML-bestand verandert niet. Een bericht in de Console maak je met `console.log`.

!!! opdracht "3. Zet tekst op je pagina met JavaScript"
    Ongeveer 10 minuten · Je werkt in: `opdracht-3`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-2` naar `opdracht-3`. Bewaar in `script.js` alleen de regels `const geheim = 42;` en `let pogingen = 0;`. Haal de andere regels weg.
    2. Maak in de `<main>` van `spel.html` een `<div>` met de class `card`. Zet je `<h2>` in deze card. Zet onder de `<h2>` een `<p>` met de tekst Ik denk aan een getal van 1 tot en met 100.
    3. Zet onder deze `<p>` nog een `<p>` zonder tekst. Geef de lege `<p>` het `id` `melding`.
    4. Zoek in `script.js` het element met `id="melding"` en bewaar het in een `const`.
    5. Geef dit element met `textContent` een tekst, bijvoorbeeld Succes!
    6. Bekijk je pagina in de browser. Zoek in de DevTools bij Elements de `<p>` met `id="melding"`. Vergelijk die met dezelfde `<p>` in `spel.html` in VS Code.

    ??? hint "Codehint (niet het antwoord)"
        ```js
        const titel = document.querySelector("#titel");
        titel.textContent = "...";
        ```

    !!! klaar "Je bent klaar als:"
        In je browser staat op de pagina de tekst die je in `script.js` hebt geschreven. In VS Code is de `<p>` in `spel.html` nog steeds leeg. In de Console staan geen errors.

=== blok-4 | Een knop die werkt
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **event** | gebeurtenis | Iets wat op je pagina gebeurt, bijvoorbeeld een klik op een knop. |
    | **click event** | klik | Het event dat plaatsvindt als iemand op een element klikt. |
    | **event listener** | luisteraar | Code die op een event wacht. Vindt het event plaats, dan voert de browser een function uit. |
    | **button** | knop | Een element waarop de bezoeker kan klikken. De tag is `<button>`. |

## Wachten op een klik

Met `addEventListener` zorg je dat de browser code uitvoert als iemand op een knop klikt.
{: .sub}

1. **Maak een knop in je HTML.** Gebruik daarvoor de tag `<button>` en geef de knop een `id`.
2. **Zoek de knop in je JavaScript.** Dat doe je met `querySelector`, net als in blok 3. Bewaar de knop in een `const`.
3. **Geef de knop een event listener.** Een event is iets wat op de pagina gebeurt, zoals een klik. Een event listener wacht op een event. Met `knop.addEventListener("click", function () { ... });` wacht de browser op een klik op de knop.
4. **Zet de code voor na de klik tussen de accolades `{ }`.** De browser voert deze code uit bij elke klik op de knop.

spel.html
{: .bestandsnaam}

```html
<button id="raad">Raad!</button>
<p id="melding"></p>
```

script.js
{: .bestandsnaam}

```js
const knop = document.querySelector("#raad");
const melding = document.querySelector("#melding");

knop.addEventListener("click", function () {
  melding.textContent = "Je hebt geklikt!";
});
```

```demo titel="Klik op de rechterknop Raad! om te zien wat de code doet"
<style>
body{font-family:Arial,sans-serif;color:#1B1F3B;margin:0;padding:14px;font-size:15px;background:#fff}
.card{background:#E8EAF6;border-radius:10px;padding:14px 16px}
.card h2{margin:0 0 6px;font-size:19px}.card p{margin:6px 0}
button{padding:7px 14px;border:0;border-radius:6px;background:#2965F1;color:#fff;font-size:15px;cursor:pointer;font-family:Arial,sans-serif}
button.donkerknop{background:#1B1F3B}
input{width:90px;padding:6px;font-size:15px;border:1px solid #9aa0c3;border-radius:5px}
.row{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
#melding{font-weight:bold;min-height:20px}
.correct{color:#1E8E4E}.wrong{color:#E44D26}
.hidden{display:none}
small{color:#5b6075}
.label{font-size:12px;color:#5b6075;margin:0 0 4px}
.twee{display:flex;gap:14px}.twee>div{flex:1}
</style><div class="twee"><div><p class="label">Voor de klik</p><div class="card"><button>Raad!</button><p style="min-height:20px"></p></div></div>
<div><p class="label">Na de klik</p><div class="card"><button id="raad">Raad!</button><p id="melding" style="font-weight:bold;min-height:20px"></p></div></div></div>
<script>document.querySelector("#raad").addEventListener("click", function () { document.querySelector("#melding").textContent = "Je hebt geklikt!"; });</script>
```

!!! let-op "Sluit de code af met `});`"
    Elk teken heeft een eigen betekenis. De `}` sluit de `function` af. De `)` sluit `addEventListener` af. De `;` is het einde van de regel.

## Drie stappen: vind, wacht, verander

De meeste JavaScript die je in deze module schrijft, bestaat uit dezelfde drie stappen.
{: .sub}

1. **Vind het element.** Zoek met `querySelector` de elementen die je nodig hebt, bijvoorbeeld een knop en een melding.
2. **Wacht op een event.** Geef de knop met `addEventListener` een event listener. De browser wacht dan op een klik.
3. **Verander iets op de pagina.** Verander de tekst van een element met `textContent`. In blok 5 leer je hoe je met `classList` ook de styling verandert.

script.js
{: .bestandsnaam}

```js
// 1. vind
const knop = document.querySelector("#raad");
const melding = document.querySelector("#melding");

// 2. wacht
knop.addEventListener("click", function () {
  // 3. verander
  melding.textContent = "Je hebt geklikt!";
});
```

```demo titel="De drie stappen achter elkaar"
<style>
body{font-family:Arial,sans-serif;color:#1B1F3B;margin:0;padding:14px;font-size:15px;background:#fff}
.card{background:#E8EAF6;border-radius:10px;padding:14px 16px}
.card h2{margin:0 0 6px;font-size:19px}.card p{margin:6px 0}
button{padding:7px 14px;border:0;border-radius:6px;background:#2965F1;color:#fff;font-size:15px;cursor:pointer;font-family:Arial,sans-serif}
button.donkerknop{background:#1B1F3B}
input{width:90px;padding:6px;font-size:15px;border:1px solid #9aa0c3;border-radius:5px}
.row{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
#melding{font-weight:bold;min-height:20px}
.correct{color:#1E8E4E}.wrong{color:#E44D26}
.hidden{display:none}
small{color:#5b6075}
.label{font-size:12px;color:#5b6075;margin:0 0 4px}
.twee{display:flex;gap:14px}.twee>div{flex:1}
</style><div style="display:flex;gap:8px"><div style="flex:1;background:#E8EAF6;border-radius:10px;padding:10px 12px"><b style="font-size:16px">1. Vind</b><div style="font-size:14px;margin-top:4px">querySelector zoekt de knop en de melding</div></div><div style="font-size:26px;color:#2965F1;align-self:center">&#10140;</div><div style="flex:1;background:#ffe0d6;border-radius:10px;padding:10px 12px"><b style="font-size:16px">2. Wacht</b><div style="font-size:14px;margin-top:4px">addEventListener wacht op een klik</div></div><div style="font-size:26px;color:#2965F1;align-self:center">&#10140;</div><div style="flex:1;background:#e9f8ee;border-radius:10px;padding:10px 12px"><b style="font-size:16px">3. Verander</b><div style="font-size:14px;margin-top:4px">textContent of classList verandert de pagina</div></div></div>
```

!!! onthoud "In JavaScript begint een comment met `//`"
    De browser slaat een comment over. Schrijf in comments in je eigen woorden wat je code doet. Dat helpt je ook om je code op het examen uit te leggen.

??? check "Check: een knop die werkt"
    **1. In de variabele `knop` staat een `<button>`. Je schrijft `knop.addEventListener("click", function () { ... });`. Wanneer wordt de code tussen de `{ }` van de `function` uitgevoerd?**

    - A. Als de browser de pagina opent
    - B. Elke keer als iemand op de knop klikt
    - C. Als je het bestand opslaat in VS Code
    - D. Alleen de eerste keer dat iemand op de knop klikt

    **2. Wat ontbreekt er aan het eind van deze code?**

    ```js
    knop.addEventListener("click", function () {
      melding.textContent = "Hoi";
    ```

    - A. Een punt `.`
    - B. `});`
    - C. Een hekje `#`
    - D. Er ontbreekt niets

    ??? antwoord "Bekijk de antwoorden"
        **1. B – elke keer als iemand op de knop klikt.** De event listener wacht op het event `"click"`. Bij elke klik voert de browser de code tussen de accolades uit. Code buiten de accolades voert de browser al uit als de pagina opent.

        **2. B – `});`.** De `{` van de `function` en de `(` van `addEventListener` zijn nog niet gesloten. Dat doe je met `});`. Ontbreken deze tekens, dan krijg je een error in de Console.

!!! opdracht "4. Maak een knop die reageert op een klik"
    Ongeveer 10 minuten · Je werkt in: `opdracht-4`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-3` naar `opdracht-4`.
    2. Zet op `spel.html` in je card een `<button>` met de tekst Raad! boven de `<p>` met `id="melding"`. Geef de knop het `id` `raad`.
    3. Zoek de knop in `script.js` en bewaar de knop in een `const`.
    4. Geef de knop een event listener voor een klik.
    5. Verander in de `function` de tekst van je melding, bijvoorbeeld in Je hebt geklikt! Zet in de `function` ook een `console.log` met een bericht.
    6. Klik een paar keer op de knop en bekijk de Console. De browser zet hetzelfde bericht niet steeds op een nieuwe regel. Naast het bericht staat een getal. Dat getal geeft aan hoe vaak het bericht is gekomen.

    ??? hint "Codehint (niet het antwoord)"
        ```js
        const hallo = document.querySelector("#hallo");
        hallo.addEventListener("click", function () {
          ...
        });
        ```

    !!! klaar "Je bent klaar als:"
        Klik je op Raad!, dan staat je nieuwe tekst onder de knop. In de Console staat je bericht. Het getal naast het bericht wordt bij elke klik één hoger.

=== blok-5 | Classes toevoegen en weghalen
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **classList** | lijst met classes | De lijst met classes van een element. Met `classList` voeg je in JavaScript een class toe of haal je een class weg. |
    | **toggle** | wisselen, aan en uit | Voegt een class toe als het element die class niet heeft. Heeft het element de class al, dan haalt `toggle` de class weg. |
    | **hidden** | verborgen | De naam van de class waarmee je in deze module een element verbergt. |
    | **dark mode** | donkere modus | Een versie van je pagina met donkere kleuren en lichte tekst. |

## Een class toevoegen en weghalen

Met `classList` geef je een element in JavaScript een class of haal je een class weg. Zo verander je de styling van het element.
{: .sub}

1. **Maak eerst een rule in `style.css`.** Maak bijvoorbeeld een rule voor `.correct` met een groene tekstkleur.
2. **Voeg de class toe met `classList.add`.** Met `melding.classList.add("correct")` krijgt het element de class `correct`. Het element krijgt dan ook de styling van `.correct`.
3. **Haal de class weg met `classList.remove`.** Met `melding.classList.remove("correct")` heeft het element de class `correct` niet meer. De styling van `.correct` verdwijnt dan ook.

<div class="naast" markdown>
<div markdown>

**De speler raadt het goede getal**

style.css
{: .bestandsnaam}

```css
.correct {
  color: #1e8e4e;
}
```

script.js
{: .bestandsnaam}

```js
melding.textContent = "Goed geraden!";
melding.classList.add("correct");
```

```demo titel="Resultaat"
<style>.card{background:#E8EAF6;border-radius:10px;padding:14px 16px}.card p{margin:0}.correct{color:#1E8E4E}.wrong{color:#E44D26}</style>
<div class="card"><p class="correct"><b>Goed geraden!</b></p></div>
```

</div>
<div markdown>

**De speler raadt een te hoog getal**

style.css
{: .bestandsnaam}

```css
.wrong {
  color: #e44d26;
}
```

script.js
{: .bestandsnaam}

```js
melding.textContent = "Lager!";
melding.classList.add("wrong");
```

```demo titel="Resultaat"
<style>.card{background:#E8EAF6;border-radius:10px;padding:14px 16px}.card p{margin:0}.correct{color:#1E8E4E}.wrong{color:#E44D26}</style>
<div class="card"><p class="wrong"><b>Lager!</b></p></div>
```

</div>
</div>

!!! let-op "Schrijf bij `classList` geen punt"
    In CSS schrijf je `.correct` met een punt. Bij `classList` schrijf je `"correct"` zonder punt, want `classList` werkt alleen met classes.

## Een class wisselen met `toggle`

Met `toggle` maak je een knop die iets laat zien en bij de volgende klik weer verbergt.
{: .sub}

1. **`toggle` voegt een class toe of haalt hem weg.** Heeft het element de class `hidden` niet, dan voegt `classList.toggle("hidden")` de class toe. Heeft het element de class al, dan haalt `toggle` de class weg.
2. **Met de class `hidden` verberg je een element.** In `style.css` staat daarvoor `.hidden { display: none; }`. Een element met `display: none` zie je niet op de pagina.
3. **Je kunt `toggle` ook voor dark mode gebruiken.** Dan voeg je met `toggle` een class `dark` toe aan de `<body>`. In `style.css` schrijf je bij `body.dark { ... }` de donkere kleuren.

style.css
{: .bestandsnaam}

```css
.hidden {
  display: none;
}
```

script.js
{: .bestandsnaam}

```js
const regelsKnop = document.querySelector("#regels-knop");
const regels = document.querySelector("#regels");

regelsKnop.addEventListener("click", function () {
  regels.classList.toggle("hidden");
});
```

```demo titel="Klik op Spelregels om de tekst te laten zien. Klik nog een keer om de tekst te verbergen."
<style>
body{font-family:Arial,sans-serif;color:#1B1F3B;margin:0;padding:14px;font-size:15px;background:#fff}
.card{background:#E8EAF6;border-radius:10px;padding:14px 16px}
.card h2{margin:0 0 6px;font-size:19px}.card p{margin:6px 0}
button{padding:7px 14px;border:0;border-radius:6px;background:#2965F1;color:#fff;font-size:15px;cursor:pointer;font-family:Arial,sans-serif}
button.donkerknop{background:#1B1F3B}
input{width:90px;padding:6px;font-size:15px;border:1px solid #9aa0c3;border-radius:5px}
.row{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
#melding{font-weight:bold;min-height:20px}
.correct{color:#1E8E4E}.wrong{color:#E44D26}
.hidden{display:none}
small{color:#5b6075}
.label{font-size:12px;color:#5b6075;margin:0 0 4px}
.twee{display:flex;gap:14px}.twee>div{flex:1}
</style><div class="card" style="min-height:105px;box-sizing:border-box"><button id="regels-knop" class="donkerknop">Spelregels</button>
<p id="regels" class="hidden">De computer kiest een getal van 1 tot en met 100. Jij raadt welk getal het is. Na elke gok lees je of het getal hoger of lager is.</p></div>
<script>document.querySelector("#regels-knop").addEventListener("click", function () { document.querySelector("#regels").classList.toggle("hidden"); });</script>
```

!!! tip "Controleer de class in de DevTools"
    Open in de DevTools het tabblad Elements en zoek het element. Klik daarna op je knop. In de HTML zie je dat de class wordt toegevoegd of weggehaald. Verandert de class wel, maar ziet de pagina er hetzelfde uit? Dan zit de fout in je CSS.

??? check "Check: classes toevoegen en weghalen"
    **1. In de variabele `melding` staat een `<p>` van je pagina. Welke regel geeft dat element de class `correct`?**

    - A. `melding.classList.add(".correct");`
    - B. `melding.classList.add("correct");`
    - C. `melding.class = correct;`
    - D. `melding.classList.remove("correct");`

    **2. In je CSS staat `.hidden { display: none; }`. Op je pagina staat een `<p>` met de class `hidden`, dus je ziet die tekst niet. Die `<p>` staat in de variabele `regels`. Je voert `regels.classList.toggle("hidden");` uit. Wat gebeurt er?**

    - A. De class `hidden` wordt weggehaald en je ziet de tekst.
    - B. De class `hidden` wordt nog een keer toegevoegd.
    - C. De `<p>` wordt uit de pagina verwijderd.
    - D. Je krijgt een error in de Console.

    ??? antwoord "Bekijk de antwoorden"
        **1. B – `melding.classList.add("correct");`.** Bij `classList` schrijf je de naam van de class tussen aanhalingstekens en zonder punt. Bij A staat er een punt voor de naam. Met `melding.class` geef je een element geen class. Met `remove` haal je een class weg.

        **2. A – de class `hidden` wordt weggehaald en je ziet de tekst.** De `<p>` had de class `hidden` al, dus `toggle` haalt de class weg. De declaration `display: none` geldt dan niet meer. Voer je de regel nog een keer uit, dan wordt de class weer toegevoegd.

!!! opdracht "5. Maak een knop die je spelregels laat zien"
    Ongeveer 15 minuten · Je werkt in: `opdracht-5`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-4` naar `opdracht-5`.
    2. Maak in `style.css` drie rules: `.correct` met een groene tekstkleur, `.wrong` met een andere tekstkleur en `.hidden` met `display: none`.
    3. Zet in je card een knop met de tekst Spelregels en geef deze knop een eigen `id`. Zet onder de knop een `<p>` met een eigen `id` en de class `hidden`. Schrijf in deze `<p>` de spelregels in je eigen woorden.
    4. Zoek de nieuwe knop en de nieuwe `<p>` in `script.js`. Geef de knop een event listener. Gebruik in de `function` `toggle` om de class `hidden` van de `<p>` te wisselen.
    5. Voeg in de `function` van je knop Raad! met `classList.add` de class `correct` toe aan je melding. Controleer of de melding na een klik groen is.
    6. Open in de DevTools het tabblad Elements en klik op je knoppen. Bekijk hoe de classes in de HTML veranderen.

    ??? hint "Codehint (niet het antwoord)"
        ```css
        .large {
          width: 300px;
        }
        ```
        ```js
        foto.classList.toggle("...");
        ```

    !!! klaar "Je bent klaar als:"
        Klik je op Spelregels, dan zie je de tekst met de spelregels. Klik je nog een keer, dan is de tekst weer verborgen. Na een klik op Raad! is je melding groen.

=== blok-6 | Lezen wat de bezoeker typt
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **input** | invoerveld, invoer | Een veld op je pagina waarin de bezoeker iets kan typen. De tag is `<input>`. |
    | **value** | waarde | Bij een input is de value wat de bezoeker heeft ingevuld. |
    | **placeholder** | tijdelijke hulptekst | Een grijze hulptekst in een lege input. De tekst verdwijnt als de bezoeker iets typt. |

## Een veld waarin de bezoeker iets typt

Met een `<input>` maak je een veld waarin de bezoeker iets kan typen. Met attributes bepaal je hoe dit veld werkt.
{: .sub}

1. **Met `type="number"` maak je een veld voor getallen.** In het veld staan pijltjes waarmee de bezoeker het getal hoger of lager maakt.
2. **Met `min` en `max` geef je het kleinste en het grootste getal op.** De pijltjes gaan niet lager dan `min` en niet hoger dan `max`. De bezoeker kan wel zelf een ander getal typen.
3. **Met `placeholder` zet je een hulptekst in het lege veld.** Deze tekst is grijs en verdwijnt als de bezoeker iets typt.

spel.html
{: .bestandsnaam}

```html
<input id="gok" type="number" min="1" max="100" placeholder="1 - 100" />
<button id="raad">Raad!</button>
```

```demo titel="Links staat een lege input met een `placeholder`. Rechts is het getal 50 ingevuld."
<style>
body{font-family:Arial,sans-serif;color:#1B1F3B;margin:0;padding:14px;font-size:15px;background:#fff}
.card{background:#E8EAF6;border-radius:10px;padding:14px 16px}
.card h2{margin:0 0 6px;font-size:19px}.card p{margin:6px 0}
button{padding:7px 14px;border:0;border-radius:6px;background:#2965F1;color:#fff;font-size:15px;cursor:pointer;font-family:Arial,sans-serif}
button.donkerknop{background:#1B1F3B}
input{width:90px;padding:6px;font-size:15px;border:1px solid #9aa0c3;border-radius:5px}
.row{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
#melding{font-weight:bold;min-height:20px}
.correct{color:#1E8E4E}.wrong{color:#E44D26}
.hidden{display:none}
small{color:#5b6075}
.label{font-size:12px;color:#5b6075;margin:0 0 4px}
.twee{display:flex;gap:14px}.twee>div{flex:1}
</style><div class="twee"><div><p class="label">Leeg</p><div class="row"><input type="number" placeholder="1 - 100"><button>Raad!</button></div></div>
<div><p class="label">Ingevuld</p><div class="row"><input type="number" value="50"><button>Raad!</button></div></div></div>
```

!!! onthoud "Een input heeft geen closing tag"
    Je schrijft alleen `<input ...>`. De closing tag `</input>` bestaat niet. Bij `<img>` is dat ook zo.

## Lezen wat de bezoeker heeft ingevuld

Met `value` lees je in JavaScript wat de bezoeker in een input heeft getypt.
{: .sub}

1. **Zoek de input en lees de `value`.** Staat de input in de variabele `invoer`, dan is `invoer.value` wat de bezoeker heeft getypt.
2. **Lees de `value` in de `function` van je knop.** Schrijf deze code dus tussen de accolades `{ }` van je event listener. De browser leest de input dan na de klik. Buiten de accolades leest de browser de input al als de pagina opent. De input is dan nog leeg.
3. **Maak van de `value` een number.** De `value` van een input is altijd een string, ook bij `type="number"`. Met `Number(invoer.value)` maak je er een number van. Daarna kun je ermee rekenen en vergelijken.

script.js
{: .bestandsnaam}

```js
const invoer = document.querySelector("#gok");

knop.addEventListener("click", function () {
  const gok = Number(invoer.value);
  melding.textContent = "Jij raadt " + gok;
});
```

```demo titel="Typ een getal en klik op Raad!"
<style>
body{font-family:Arial,sans-serif;color:#1B1F3B;margin:0;padding:14px;font-size:15px;background:#fff}
.card{background:#E8EAF6;border-radius:10px;padding:14px 16px}
.card h2{margin:0 0 6px;font-size:19px}.card p{margin:6px 0}
button{padding:7px 14px;border:0;border-radius:6px;background:#2965F1;color:#fff;font-size:15px;cursor:pointer;font-family:Arial,sans-serif}
button.donkerknop{background:#1B1F3B}
input{width:90px;padding:6px;font-size:15px;border:1px solid #9aa0c3;border-radius:5px}
.row{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
#melding{font-weight:bold;min-height:20px}
.correct{color:#1E8E4E}.wrong{color:#E44D26}
.hidden{display:none}
small{color:#5b6075}
.label{font-size:12px;color:#5b6075;margin:0 0 4px}
.twee{display:flex;gap:14px}.twee>div{flex:1}
</style><div class="card"><div class="row"><input id="gok" type="number" min="1" max="100" placeholder="1 - 100"><button id="raad">Raad!</button></div><p id="melding"></p></div>
<script>const invoer = document.querySelector("#gok"); document.querySelector("#raad").addEventListener("click", function () { const gok = Number(invoer.value); document.querySelector("#melding").textContent = "Jij raadt " + gok; });</script>
```

!!! let-op "Vergeet `Number()` niet"
    Zonder `Number()` werk je met een string. Typt de bezoeker 50, dan is de uitkomst van `invoer.value + 1` niet `51` maar `"501"`. In blok 2 zag je hetzelfde bij `"5" + 5`.

??? check "Check: lezen wat de bezoeker typt"
    **1. In de variabele `invoer` staat het element `<input id="gok">`. Met welke code lees je wat de bezoeker in deze input heeft getypt?**

    - A. `invoer.textContent`
    - B. `invoer.value`
    - C. `invoer.input`
    - D. `invoer.number`

    **2. In de variabele `invoer` staat een `<input>`. Iemand typt 8 in die input. Wat is de uitkomst van `invoer.value + 2`?**

    - A. `10`
    - B. `82`
    - C. `8`
    - D. Een error

    ??? antwoord "Bekijk de antwoorden"
        **1. B – `invoer.value`.** De `value` van een input is wat de bezoeker heeft ingevuld. `textContent` is de tekst tussen een opening tag en een closing tag. Een `<input>` heeft geen closing tag en dus ook geen tekst. `invoer.input` en `invoer.number` bestaan niet. Je krijgt dan `undefined`.

        **2. B – `82`.** De `value` van een input is altijd een string. JavaScript zet de 8 en de 2 daarom achter elkaar. Wil je `10` als uitkomst, dan schrijf je `Number(invoer.value) + 2`. Je krijgt geen error.

!!! opdracht "6. Lees wat de speler typt"
    Ongeveer 15 minuten · Je werkt in: `opdracht-6`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-5` naar `opdracht-6`.
    2. Zet in `spel.html` direct boven je knop Raad! een `<input>` voor getallen van 1 tot en met 100. Geef de input een `id` en een `placeholder`.
    3. Zet een `<div>` om de input en de knop Raad! heen. Zet de input en de knop met flexbox naast elkaar en gebruik een `gap`.
    4. Zoek de input in `script.js` en bewaar de input in een `const`.
    5. Lees in de `function` van je knop Raad! de `value` van de input. Maak van de `value` een number en bewaar dat number in een `const` met de naam `gok`.
    6. Verander in de `function` de tekst van je melding in een zin met het getal, bijvoorbeeld Jij raadt 50. Zet ook `console.log(gok + 1)` in de `function`. Typ 50 en klik op de knop. In de Console moet `51` staan.

    ??? hint "Codehint (niet het antwoord)"
        ```js
        const leeftijdVak = document.querySelector("#leeftijd");

        const leeftijd = Number(...);
        uitslag.textContent = "Jij bent " + leeftijd;
        ```

    !!! klaar "Je bent klaar als:"
        Typ je 50 en klik je op Raad!, dan staat er op de pagina een zin met het getal 50. In de Console staat 51.

=== blok-7 | Hoger of lager
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **if / else** | als / anders | Hiermee voert de browser code alleen uit als een voorwaarde waar is. Is de voorwaarde niet waar, dan voert de browser de code bij `else` uit. |
    | **condition** | voorwaarde | De voorwaarde die tussen de haakjes van `if` staat. Een condition is waar of niet waar. |
    | **true / false** | waar / niet waar | De twee mogelijke uitkomsten van een condition. |
    | **validation** | controle van de invoer | Controleren of de bezoeker een input goed heeft ingevuld. |

## Kiezen met `if` en `else`

Met `if` en `else` bepaal je welke code de browser uitvoert. In je spel kies je hiermee welke melding de speler ziet.
{: .sub}

1. **`if` betekent "als".** Tussen de haakjes `( )` staat een voorwaarde. Die voorwaarde heet een condition. Bij `if (gok > geheim) { ... }` voert de browser de code tussen de accolades alleen uit als `gok` groter is dan `geheim`.
2. **`else if` betekent "anders, als".** Is de eerste condition niet waar, dan controleert de browser de volgende condition: `else if (gok < geheim) { ... }`.
3. **`else` betekent "anders".** Is geen van de conditions waar, dan voert de browser de code bij `else` uit. In je spel is `gok` dan gelijk aan `geheim`. De speler heeft het getal dus geraden.

script.js
{: .bestandsnaam}

```js
const geheim = 42;

if (gok > geheim) {
  melding.textContent = "Lager!";
} else if (gok < geheim) {
  melding.textContent = "Hoger!";
} else {
  melding.textContent = "Goed geraden!";
}
```

```demo titel="Drie gokken en de meldingen als het geheime getal 42 is"
<style>
body{font-family:Arial,sans-serif;color:#1B1F3B;margin:0;padding:14px;font-size:15px;background:#fff}
.card{background:#E8EAF6;border-radius:10px;padding:14px 16px}
.card h2{margin:0 0 6px;font-size:19px}.card p{margin:6px 0}
button{padding:7px 14px;border:0;border-radius:6px;background:#2965F1;color:#fff;font-size:15px;cursor:pointer;font-family:Arial,sans-serif}
button.donkerknop{background:#1B1F3B}
input{width:90px;padding:6px;font-size:15px;border:1px solid #9aa0c3;border-radius:5px}
.row{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
#melding{font-weight:bold;min-height:20px}
.correct{color:#1E8E4E}.wrong{color:#E44D26}
.hidden{display:none}
small{color:#5b6075}
.label{font-size:12px;color:#5b6075;margin:0 0 4px}
.twee{display:flex;gap:14px}.twee>div{flex:1}
</style><style>.w{display:grid;grid-template-columns:auto auto auto;gap:6px 12px;align-items:center;font-size:15px}.w div{padding:6px 10px;border-radius:6px;background:#E8EAF6}.w .k{font-family:Consolas,monospace}</style>
<div class="w"><b>Gok</b><b>Condition</b><b>Melding</b>
<div>50</div><div class="k">50 &gt; 42 is waar</div><div class="wrong"><b>Lager!</b></div>
<div>30</div><div class="k">30 &lt; 42 is waar</div><div class="wrong"><b>Hoger!</b></div>
<div>42</div><div class="k">beide zijn niet waar</div><div class="correct"><b>Goed geraden!</b></div></div>
```

!!! onthoud "Waarden vergelijken"
    | Teken | Betekenis |
    |---|---|
    | `>` | is groter dan |
    | `<` | is kleiner dan |
    | `===` | is gelijk aan |

    Een condition is waar (`true`) of niet waar (`false`). Met één `=` vergelijk je niet. Daarmee geef je een variabele een waarde.

## Een lege input en de kleur van de melding

Klikt de speler op Raad! zonder een getal in te vullen, dan moet er een andere melding komen. Controleren of een input goed is ingevuld, heet validation.
{: .sub}

1. **Controleer eerst of de input leeg is.** De condition `invoer.value === ""` is waar als de speler niets heeft ingevuld. Zet deze condition als eerste, dus vóór de conditions voor hoger en lager.
2. **Haal aan het begin van de `function` de oude kleur weg.** Dat doe je door met `classList.remove` de classes `correct` en `wrong` weg te halen. Anders houdt de melding de kleur van de vorige gok.
3. **Voeg daarna de goede class toe.** Bij Lager! en Hoger! voeg je de class `wrong` toe. Bij Goed geraden! voeg je de class `correct` toe.

script.js
{: .bestandsnaam}

```js
melding.classList.remove("correct");
melding.classList.remove("wrong");

if (invoer.value === "") {
  melding.textContent = "Vul eerst een getal in.";
} else if (gok > geheim) {
  melding.textContent = "Lager!";
  melding.classList.add("wrong");
} else if (gok < geheim) {
  ...
} else {
  ...
}
```

```demo titel="De vier meldingen van je spel"
<style>
body{font-family:Arial,sans-serif;color:#1B1F3B;margin:0;padding:14px;font-size:15px;background:#fff}
.card{background:#E8EAF6;border-radius:10px;padding:14px 16px}
.card h2{margin:0 0 6px;font-size:19px}.card p{margin:6px 0}
button{padding:7px 14px;border:0;border-radius:6px;background:#2965F1;color:#fff;font-size:15px;cursor:pointer;font-family:Arial,sans-serif}
button.donkerknop{background:#1B1F3B}
input{width:90px;padding:6px;font-size:15px;border:1px solid #9aa0c3;border-radius:5px}
.row{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
#melding{font-weight:bold;min-height:20px}
.correct{color:#1E8E4E}.wrong{color:#E44D26}
.hidden{display:none}
small{color:#5b6075}
.label{font-size:12px;color:#5b6075;margin:0 0 4px}
.twee{display:flex;gap:14px}.twee>div{flex:1}
</style><div class="twee"><div class="card"><p class="label">Lege input</p><p><b>Vul eerst een getal in.</b></p></div>
<div class="card"><p class="label">Gok 50</p><p class="wrong"><b>Lager!</b></p></div>
<div class="card"><p class="label">Gok 30</p><p class="wrong"><b>Hoger!</b></p></div>
<div class="card"><p class="label">Gok 42</p><p class="correct"><b>Goed geraden!</b></p></div></div>
```

!!! tip "Test alle vier de meldingen"
    Test je spel met een lege input, met een te hoog getal, met een te laag getal en met het goede getal. Dan weet je dat elk deel van je `if` werkt. Deze vier tests kun je ook gebruiken voor het testrapport in module 6.

??? check "Check: hoger of lager"
    **1. De variabele `geheim` heeft de waarde `42` en de variabele `gok` heeft de waarde `30`. Welke tekst zet deze code in de Console?**

    ```js
    if (gok > geheim) {
      console.log("Lager!");
    } else if (gok < geheim) {
      console.log("Hoger!");
    } else {
      console.log("Goed geraden!");
    }
    ```

    - A. Lager!
    - B. Hoger!
    - C. Goed geraden!
    - D. Er komt geen tekst in de Console.

    **2. Met welke regel controleer je of de variabele `gok` gelijk is aan de variabele `geheim`?**

    - A. `if (gok = geheim)`
    - B. `if (gok === geheim)`
    - C. `if (gok is geheim)`
    - D. `if (gok => geheim)`

    ??? antwoord "Bekijk de antwoorden"
        **1. B – Hoger!** De condition `30 > 42` is niet waar, dus de browser slaat de eerste code over. De condition `30 < 42` is wel waar, dus in de Console komt Hoger! te staan. De code bij `else` voert de browser niet uit, want er was al een condition waar.

        **2. B – `if (gok === geheim)`.** Met `===` controleer je of twee waarden gelijk zijn. Met één `=` geef je `gok` de waarde van `geheim`. `is` bestaat niet in JavaScript. Met `=>` vergelijk je geen waarden.

!!! opdracht "7. Laat zien of het getal hoger of lager is"
    Ongeveer 15 minuten · Je werkt in: `opdracht-7`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-6` naar `opdracht-7`. Haal in `script.js` de regel `console.log(gok + 1)` weg.
    2. Bovenaan in `script.js` staat nog de regel `const geheim = 42;` uit opdracht 2. Schrijf in de `function` van je knop Raad! een `if` die `gok` met `geheim` vergelijkt.
    3. Zet met `if`, `else if` en `else` de goede melding op de pagina: Lager!, Hoger! of Goed geraden!
    4. Controleer als eerste of de input leeg is. Is de input leeg, zet dan een eigen melding op de pagina, bijvoorbeeld Vul eerst een getal in.
    5. Haal aan het begin van de `function` de classes `correct` en `wrong` weg bij je melding. Voeg daarna bij elke melding over een getal de goede class toe: `wrong` bij Lager! en Hoger! en `correct` bij Goed geraden!
    6. Test je spel vier keer: met een lege input, met 10, met 90 en met 42. Controleer elke keer de melding en de kleur.

    ??? hint "Codehint (niet het antwoord)"
        ```js
        if (leeftijd > 17) {
          uitslag.textContent = "...";
        } else {
          uitslag.textContent = "...";
        }
        ```

    !!! klaar "Je bent klaar als:"
        Bij 10 staat er Hoger!, bij 90 staat er Lager! en bij 42 staat er Goed geraden! Bij een lege input staat er je eigen melding. Goed geraden! is groen. Hoger! en Lager! hebben een andere kleur.

=== blok-8 | Random, counter en reset
!!! vakterm "Nieuwe vaktermen"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **random** | willekeurig | Niet te voorspellen. Met `Math.random` kiest de computer een willekeurig getal. |
    | **floor** | vloer, naar beneden | Komt voor in `Math.floor`. Daarmee rond je een getal naar beneden af op een heel getal. |
    | **counter** | teller | Een variabele die telt hoe vaak iets gebeurt. |
    | **reset** | terugzetten | Alles terugzetten naar hoe het aan het begin was. |

## De computer kiest een geheim getal

Tot nu toe was het geheime getal altijd 42. Met `Math.random` kiest de computer elke keer een ander getal.
{: .sub}

1. **`Math.random()` geeft een willekeurig kommagetal.** Het getal is 0 of hoger en altijd lager dan 1, bijvoorbeeld `0.7312`. In code schrijf je een punt in plaats van een komma.
2. **Met `* 100` maak je het getal honderd keer zo groot.** Uit `0.7312` komt dan `73.12`.
3. **`Math.floor` rondt het getal naar beneden af.** Uit `73.12` komt dan `73`. De uitkomst is een heel getal van 0 tot en met 99.
4. **Met `+ 1` tel je er één bij op.** De uitkomst is dan een heel getal van 1 tot en met 100.

script.js
{: .bestandsnaam}

```js
let geheim = Math.floor(Math.random() * 100) + 1;
console.log(geheim);
```

```demo titel="De vier stappen van `Math.random()` naar een getal van 1 tot en met 100"
<style>
body{font-family:Arial,sans-serif;color:#1B1F3B;margin:0;padding:14px;font-size:15px;background:#fff}
.card{background:#E8EAF6;border-radius:10px;padding:14px 16px}
.card h2{margin:0 0 6px;font-size:19px}.card p{margin:6px 0}
button{padding:7px 14px;border:0;border-radius:6px;background:#2965F1;color:#fff;font-size:15px;cursor:pointer;font-family:Arial,sans-serif}
button.donkerknop{background:#1B1F3B}
input{width:90px;padding:6px;font-size:15px;border:1px solid #9aa0c3;border-radius:5px}
.row{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
#melding{font-weight:bold;min-height:20px}
.correct{color:#1E8E4E}.wrong{color:#E44D26}
.hidden{display:none}
small{color:#5b6075}
.label{font-size:12px;color:#5b6075;margin:0 0 4px}
.twee{display:flex;gap:14px}.twee>div{flex:1}
</style><div style="display:flex;gap:6px"><div style="flex:1;background:#E8EAF6;border-radius:10px;padding:10px 12px"><b style="font-size:16px">Math.random()</b><div style="font-size:14px;margin-top:4px"><code>0.7312</code></div></div><div style="font-size:26px;color:#2965F1;align-self:center">&#10140;</div><div style="flex:1;background:#E8EAF6;border-radius:10px;padding:10px 12px"><b style="font-size:16px">* 100</b><div style="font-size:14px;margin-top:4px"><code>73.12</code></div></div><div style="font-size:26px;color:#2965F1;align-self:center">&#10140;</div><div style="flex:1;background:#E8EAF6;border-radius:10px;padding:10px 12px"><b style="font-size:16px">Math.floor</b><div style="font-size:14px;margin-top:4px"><code>73</code></div></div><div style="font-size:26px;color:#2965F1;align-self:center">&#10140;</div><div style="flex:1;background:#e9f8ee;border-radius:10px;padding:10px 12px"><b style="font-size:16px">+ 1</b><div style="font-size:14px;margin-top:4px"><code>74</code></div></div></div>
```

!!! let-op "Verander de regel die je al hebt"
    Bovenaan in je `script.js` staat al `const geheim = 42;` uit opdracht 2. Verander in deze regel `const` in `let`. Vervang daarna `42` door de berekening met `Math.random`.

    Maak geen tweede regel met `let geheim`. Een naam mag je maar één keer met `let` of `const` maken. Doe je dat twee keer, dan krijg je de error *Identifier 'geheim' has already been declared*. Dat betekent dat de naam `geheim` al bestaat. Ook de regel `let pogingen = 0;` heb je al sinds opdracht 2.

!!! tip "Bekijk het geheime getal tijdens het testen"
    Met `console.log(geheim)` zie je in de Console welk getal de computer heeft gekozen. Dan kun je testen wat er gebeurt als je het goede getal invult. Haal deze regel weg als je spel af is.

## Het aantal pogingen tellen en opnieuw beginnen

Met een counter tel je hoe vaak de speler heeft geraden. Met een reset zet je het spel terug naar het begin.
{: .sub}

1. **De counter begint bij 0.** Daarvoor gebruik je de regel `let pogingen = 0;` uit opdracht 2. Deze regel staat bovenaan in je script, buiten de `function`.
2. **Bij elke gok tel je één op.** Met `pogingen = pogingen + 1;` wordt de waarde van `pogingen` één hoger. Een lege input is geen gok en telt niet mee. Zet deze regel daarom alleen bij Lager!, bij Hoger! en bij Goed geraden!
3. **Zet het aantal pogingen op de pagina.** Dat doe je onder je `if` met `textContent`.
4. **Met de knop Opnieuw doe je een reset.** De computer kiest een nieuw geheim getal en de counter wordt 0. De melding en de input worden leeg. De input maak je leeg met `invoer.value = "";`. De kleur van de melding haal je weg met `classList.remove`, net als in blok 7.

script.js
{: .bestandsnaam}

```js
let pogingen = 0;

knop.addEventListener("click", function () {
  // Hier staat je if uit blok 7.
  // Zet bij Lager!, Hoger! en Goed geraden! deze regel:
  // pogingen = pogingen + 1;
  teller.textContent = pogingen;
});

opnieuwKnop.addEventListener("click", function () {
  geheim = Math.floor(Math.random() * 100) + 1;
  pogingen = 0;
  teller.textContent = pogingen;
  melding.textContent = "";
  invoer.value = "";
});
```

```demo titel="Het hele spel. Je kunt het hier spelen."
<style>
body{font-family:Arial,sans-serif;color:#1B1F3B;margin:0;padding:14px;font-size:15px;background:#fff}
.card{background:#E8EAF6;border-radius:10px;padding:14px 16px}
.card h2{margin:0 0 6px;font-size:19px}.card p{margin:6px 0}
button{padding:7px 14px;border:0;border-radius:6px;background:#2965F1;color:#fff;font-size:15px;cursor:pointer;font-family:Arial,sans-serif}
button.donkerknop{background:#1B1F3B}
input{width:90px;padding:6px;font-size:15px;border:1px solid #9aa0c3;border-radius:5px}
.row{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
#melding{font-weight:bold;min-height:20px}
.correct{color:#1E8E4E}.wrong{color:#E44D26}
.hidden{display:none}
small{color:#5b6075}
.label{font-size:12px;color:#5b6075;margin:0 0 4px}
.twee{display:flex;gap:14px}.twee>div{flex:1}
</style><div class="card"><h2>Raad het getal</h2><p>Ik denk aan een getal van 1 tot en met 100.</p>
<div class="row"><input id="gok" type="number" min="1" max="100" placeholder="1 - 100"><button id="raad">Raad!</button><button id="opnieuw" class="donkerknop">Opnieuw</button></div>
<p id="melding"></p><small>Pogingen: <span id="teller">0</span></small></div><script>
const invoer = document.querySelector("#gok");
const melding = document.querySelector("#melding");
const teller = document.querySelector("#teller");
let geheim = Math.floor(Math.random() * 100) + 1;
let pogingen = 0;
document.querySelector("#raad").addEventListener("click", function () {
  const gok = Number(invoer.value);
  melding.classList.remove("correct");
  melding.classList.remove("wrong");
  if (invoer.value === "") { melding.textContent = "Vul eerst een getal in."; }
  else if (gok > geheim) { melding.textContent = "Lager!"; melding.classList.add("wrong"); pogingen = pogingen + 1; }
  else if (gok < geheim) { melding.textContent = "Hoger!"; melding.classList.add("wrong"); pogingen = pogingen + 1; }
  else { melding.textContent = "Goed geraden!"; melding.classList.add("correct"); pogingen = pogingen + 1; }
  teller.textContent = pogingen;
});
document.querySelector("#opnieuw").addEventListener("click", function () {
  geheim = Math.floor(Math.random() * 100) + 1;
  pogingen = 0; teller.textContent = pogingen;
  melding.textContent = ""; invoer.value = "";
  melding.classList.remove("correct"); melding.classList.remove("wrong");
});
</script>
```

!!! let-op "Zet `let pogingen = 0;` buiten de `function`"
    De browser voert alle code in de `function` bij elke klik opnieuw uit. Staat `let pogingen = 0;` in de `function`, dan begint de counter dus bij elke klik weer bij 0. Zet deze regel daarom bovenaan in je script, buiten de `function`.

??? check "Check: random, counter en reset"
    **1. Welke getallen kan `Math.floor(Math.random() * 10) + 1` geven?**

    - A. 0 tot en met 10
    - B. 1 tot en met 10
    - C. 1 tot en met 11
    - D. Altijd 10

    **2. De variabele `pogingen` telt hoe vaak iemand op de knop Raad! klikt. Bij elke klik doet de `function` van die knop `pogingen = pogingen + 1;`. Waarom staat `let pogingen = 0;` buiten die `function`?**

    - A. Omdat de counter anders bij elke klik weer bij 0 begint
    - B. Omdat je code dan overzichtelijker is
    - C. Omdat je in een `function` geen `let` mag gebruiken
    - D. Omdat `Math.random` anders niet werkt

    ??? antwoord "Bekijk de antwoorden"
        **1. B – 1 tot en met 10.** De uitkomst van `Math.random() * 10` is 0 of hoger en altijd lager dan 10. Met `Math.floor` wordt dat een heel getal van 0 tot en met 9. Met `+ 1` wordt het een heel getal van 1 tot en met 10.

        **2. A – omdat de counter anders bij elke klik weer bij 0 begint.** De browser voert alle code in de `function` bij elke klik opnieuw uit. Staat `let pogingen = 0;` in de `function`, dan wordt `pogingen` dus bij elke klik weer 0. Je mag `let` wel in een `function` gebruiken.

!!! opdracht "8. Maak je spel compleet"
    Ongeveer 15 minuten · Je werkt in: `opdracht-8`
    {: .meta}

    1. Kopieer alle bestanden en mappen uit `opdracht-7` naar `opdracht-8`.
    2. Verander bovenaan in `script.js` de regel `const geheim = 42;`. Gebruik `let` in plaats van `const`, want bij Opnieuw krijgt `geheim` een nieuwe waarde. Laat de computer een getal van 1 tot en met 100 kiezen. Zet `geheim` daaronder met `console.log` in de Console.
    3. Zet in je card een `<p>` met de tekst Pogingen: en daarachter een `<span>` met het getal `0`. Geef de `<span>` een `id`.
    4. Tel in de `function` van je knop Raad! bij elke gok één op bij `pogingen`. Een lege input telt niet mee. Zet daarna het aantal pogingen in de `<span>`.
    5. Maak een knop met de tekst Opnieuw die een reset doet. De computer kiest dan een nieuw getal en de counter wordt 0. De melding en de input worden leeg en de kleur van de melding verdwijnt.
    6. Speel je spel een paar keer en controleer of alles werkt. Haal daarna de regel `console.log(geheim)` weg.

    ??? hint "Codehint (niet het antwoord)"
        ```js
        let score = 0;

        score = score + ...;
        scoreVak.textContent = ...;
        ```

    !!! klaar "Je bent klaar als:"
        De computer kiest bij elk nieuw spel een willekeurig getal. Bij elke gok wordt de counter één hoger. Klik je op Raad! met een lege input, dan krijg je een melding en verandert de counter niet. Klik je op Opnieuw, dan ziet je spel er weer uit zoals aan het begin.

=== eindopdracht | Eindopdracht
!!! opdracht eind "Maak je spel Raad het getal af"
    Je werkt in je map `eindopdracht`. Kopieer eerst alle bestanden en mappen uit `opdracht-8` naar `eindopdracht`.
    {: .meta}

    **De pagina `spel.html`:**

    - In het menu van al je pagina's staat een link naar `spel.html`. Op `spel.html` heeft deze link de class `active`.
    - Het spel staat in een card.
    - Er is een input voor een getal van 1 tot en met 100 en een knop Raad!
    - De input en de knoppen Raad! en Opnieuw staan met flexbox naast elkaar.
    {: .checklist}

    **Het spel:**

    - De computer kiest zelf een geheim getal.
    - Na elke gok staat er een melding op de pagina: Hoger!, Lager! of Goed geraden!
    - De melding is groen bij het goede getal. Bij hoger en lager heeft de melding een andere kleur.
    - Bij een lege input staat er een andere melding op de pagina.
    - Een counter toont het aantal pogingen. Een lege input telt niet mee.
    - De knop Opnieuw doet een reset.
    - Een andere knop laat met `toggle` een tekst zien en verbergt die weer, bijvoorbeeld je spelregels.
    - In de Console staan geen errors. De regel `console.log(geheim)` staat niet meer in je code.
    {: .checklist}

    !!! klaar "Je bent klaar als:"
        Alles uit de twee lijsten hierboven werkt en je kunt je spel helemaal spelen. Na elke gok lees je of het geheime getal hoger of lager is. Bij het goede getal is de melding groen. Klik je op Opnieuw, dan staat de counter weer op 0 en kiest de computer een nieuw getal.

    !!! tip "Bonus (niet verplicht)"
        Geef de speler maximaal 10 pogingen. Is de tiende gok ook fout, zet dan een melding op de pagina met het geheime getal, bijvoorbeeld Helaas, het getal was 42. Je kunt ook een knop maken die met `toggle` dark mode aan- en uitzet op `spel.html`.

Alle onderdelen van de eindopdracht heb je al geoefend in de mini-opdrachten. Je mag je eigen mini-opdrachten erbij houden.

## Inleveren

Maak een zip-bestand van de hele map `module5-jouwnaam`. In deze map staan de mappen `opdracht-1` tot en met `opdracht-8` en de map `eindopdracht`. Geef het zip-bestand de naam `module5-jouwnaam.zip`.

**Checklist: vink af voordat je inlevert**

- In de map `module5-jouwnaam` staan de mappen `opdracht-1` tot en met `opdracht-8`.
- In de map `eindopdracht` staan vier HTML-bestanden, `style.css`, `script.js` en de map `images`.
- In de `<head>` van `spel.html` staat de script-tag met `defer`.
- Op elke pagina staat Spel in het menu.
- Je hebt je spel getest met een lege input, een te hoog getal, een te laag getal en het goede getal.
- In de Console staan geen errors.
- Alle namen van mappen en bestanden zijn met kleine letters geschreven.
- Alle bestanden zijn opgeslagen met Ctrl + S.
{: .checklist}

!!! tip "Zo maak je een zip"
    Rechtsklik op de map `module5-jouwnaam` en kies Comprimeren naar &gt; ZIP-bestand. Op oudere Windows: Kopiëren naar &gt; Gecomprimeerde map.

!!! tip "Werk je thuis?"
    Je hebt VS Code en een browser nodig, zoals Chrome of Edge. Kom je er niet uit? Schrijf je vraag dan op, samen met de error uit de Console. Stel je vraag in de les.

Weet je niet zeker of een opdracht af is? Lees dan bij die opdracht de tekst onder **Je bent klaar als**.

=== werkt-het-niet | Debugging: werkt het niet?
Werkt je JavaScript niet? Open dan de Console en controleer deze zeven punten.
{: .sub}

1. **Heb je alle bestanden opgeslagen?** Staat er in VS Code een witte stip op het tabblad van een bestand? Dan is dat bestand nog niet opgeslagen. Sla het bestand op met Ctrl + S.
2. **Gebeurt er niets en zie je ook geen error?** Controleer of de script-tag in de `<head>` van `spel.html` staat, met `defer` en de goede bestandsnaam. Zet daarna bovenaan in je script een `console.log`. Zie je dat bericht niet in de Console, dan is `script.js` niet goed gekoppeld.
3. **Staat het woord `null` in de error?** Dan heeft `querySelector` geen element gevonden. Controleer of het `id` in je HTML precies hetzelfde is geschreven als in je JavaScript. Controleer ook of er een `#` voor de naam staat.
4. **Staat er `is not defined` in de error?** Dan gebruik je een naam die niet bestaat. Meestal is dat een typefout of een verkeerde hoofdletter. `Melding` en `melding` zijn bijvoorbeeld twee verschillende namen.
5. **Staat er `Unexpected end of input` in de error?** Dan ontbreekt er een `}` of een `)`. Controleer of elke event listener eindigt met `});`.
6. **Staat er `has already been declared` in de error?** Dan heb je dezelfde naam twee keer met `let` of `const` gemaakt, bijvoorbeeld `geheim`. Zoek deze naam in `script.js` en haal één van de twee regels weg.
7. **Kloppen de meldingen Hoger! en Lager! niet?** Controleer of je `Number()` hebt gebruikt en of je `>` en `<` niet hebt omgedraaid. Zet `console.log(gok, geheim)` in je `function`. In de Console zie je dan welke waarden je vergelijkt.

!!! tip "Werkt het nog steeds niet?"
    Vraag eerst een klasgenoot om mee te kijken. Vraag daarna je docent om hulp. Laat de Console openstaan, zodat jullie samen naar de fout kunnen zoeken.

=== naslag | Naslag

## JavaScript: de basis

Hieronder staat de code van blok 1 tot en met 5 bij elkaar. Gebruik deze pagina om op te zoeken hoe je iets schrijft.
{: .sub}

Je script koppelen in de `<head>`
{: .bestandsnaam}

```html
<script src="script.js" defer></script>
```

Variabelen
{: .bestandsnaam}

```js
const naam = "Sam"; // de waarde blijft hetzelfde
let pogingen = 0; // de waarde mag veranderen
pogingen = pogingen + 1;
console.log("Hoi " + naam);
```

Vind, wacht, verander
{: .bestandsnaam}

```js
const knop = document.querySelector("#raad");
const melding = document.querySelector("#melding");

knop.addEventListener("click", function () {
  melding.textContent = "Hoi!";
  melding.classList.add("correct");
  melding.classList.remove("wrong");
  regels.classList.toggle("hidden");
});
```

!!! onthoud "Vind, wacht, verander"
    Vind het element met `querySelector`. Wacht op een klik met `addEventListener`. Verander de tekst met `textContent` of de styling met `classList`.

!!! tip "Selectors in JavaScript"
    In `querySelector` schrijf je `#` voor een `id` en `.` voor een class, net als in CSS. Bij `classList` schrijf je de naam van de class zonder punt.

## Het spel

Hieronder staat de code van blok 6 tot en met 8 bij elkaar.
{: .sub}

Lezen wat de bezoeker heeft ingevuld
{: .bestandsnaam}

```js
const gok = Number(invoer.value);
invoer.value = ""; // maakt de input leeg
```

Kiezen met `if` en `else`
{: .bestandsnaam}

```js
if (invoer.value === "") {
  melding.textContent = "Vul eerst een getal in.";
} else if (gok > geheim) {
  melding.textContent = "Lager!";
} else if (gok < geheim) {
  melding.textContent = "Hoger!";
} else {
  melding.textContent = "Goed geraden!";
}
```

Een willekeurig getal van 1 tot en met 100
{: .bestandsnaam}

```js
let geheim = Math.floor(Math.random() * 100) + 1;
```

!!! tip "Waarden vergelijken"
    Het teken `>` betekent "is groter dan". Het teken `<` betekent "is kleiner dan". De tekens `===` betekenen "is gelijk aan". Met één `=` geef je een variabele een waarde.

!!! onthoud "Errors zoeken in de Console"
    Druk op F12 en open het tabblad Console. Een fout in je JavaScript zie je als een rode melding. Klik rechts naast de melding op `script.js` met het regelnummer om de regel met de fout te zien.

=== vaktermen | Vaktermen
Leer vooral de Engelse vakterm. De vertaling helpt je om de term te begrijpen, maar in je werk gebruik je de Engelse vakterm. De termen van module 1 tot en met 4 staan op de pagina Vaktermen van die modules.
{: .sub}

!!! vakterm "De belangrijkste vaktermen van module 5"
    | Vakterm | Vertaling | Uitleg |
    |---|---|---|
    | **JavaScript** | programmeertaal voor websites | De programmeertaal waarmee je pagina reageert op wat de bezoeker doet, bijvoorbeeld klikken op een knop. |
    | **script** | programmaatje | Een bestand met JavaScript, zoals `script.js`. |
    | **error** | fout, foutmelding | Een fout in je code. In de Console zie je een rode melding. De browser voert de JavaScript na de fout niet meer uit. |
    | **variable** | variabele | Een naam voor een waarde. Met die naam kun je de waarde later in je code weer gebruiken. |
    | **const** (constant) | vast | Hiermee maak je een variabele waarvan de waarde hetzelfde blijft. |
    | **let** | laten | Hiermee maak je een variabele waarvan de waarde later mag veranderen. |
    | **string** | tekst | Tekst tussen aanhalingstekens, zoals `"Sam"`. |
    | **number** | getal | Een getal waarmee je kunt rekenen, zoals `42`. Een number staat niet tussen aanhalingstekens. |
    | **function** | functie | Een groep regels code die bij elkaar horen. De browser voert deze regels pas uit als de function wordt gebruikt. |
    | **event** | gebeurtenis | Iets wat op je pagina gebeurt, bijvoorbeeld een klik op een knop. |
    | **event listener** | luisteraar | Code die op een event wacht. Vindt het event plaats, dan voert de browser een function uit. |
    | **toggle** | wisselen, aan en uit | Voegt een class toe als het element die class niet heeft. Heeft het element de class al, dan haalt `toggle` de class weg. |
    | **input** | invoerveld, invoer | Een veld op je pagina waarin de bezoeker iets kan typen. De tag is `<input>`. |
    | **if / else** | als / anders | Hiermee voert de browser code alleen uit als een voorwaarde waar is. Is de voorwaarde niet waar, dan voert de browser de code bij `else` uit. |
    | **condition** | voorwaarde | De voorwaarde die tussen de haakjes van `if` staat. Een condition is waar of niet waar. |
    | **validation** | controle van de invoer | Controleren of de bezoeker een input goed heeft ingevuld. |
    | **counter** | teller | Een variabele die telt hoe vaak iets gebeurt. |
    | **reset** | terugzetten | Alles terugzetten naar hoe het aan het begin was. |

## Andere vaktermen in deze module

Deze termen kom je in module 5 ook tegen. Je hoeft ze niet uit je hoofd te leren, maar je kunt ze hier opzoeken.
{: .sub}

| Vakterm | Vertaling | Uitleg |
|---|---|---|
| **log** | opschrijven | Komt voor in `console.log`. Daarmee zet je een bericht in de Console. |
| **defer** | uitstellen | Een attribute van de script-tag. De browser voert je script dan pas uit als alle HTML van de pagina gelezen is. |
| **camelCase** | kameelschrift | Een manier om namen te schrijven. Je schrijft de woorden aan elkaar en begint elk nieuw woord met een hoofdletter, zoals `raadKnop`. |
| **document** | document | De naam waarmee je in JavaScript de hele pagina aanwijst. |
| **querySelector** | zoeken met een selector | Een function waarmee je een element op je pagina zoekt. Je gebruikt daarvoor een selector, net als in CSS. |
| **textContent** | tekstinhoud | De tekst die in een element staat. |
| **null** | niets | De waarde die je krijgt als `querySelector` geen element heeft gevonden. |
| **click event** | klik | Het event dat plaatsvindt als iemand op een element klikt. |
| **button** | knop | Een element waarop de bezoeker kan klikken. De tag is `<button>`. |
| **classList** | lijst met classes | De lijst met classes van een element. Met `classList` voeg je in JavaScript een class toe of haal je een class weg. |
| **hidden** | verborgen | De naam van de class waarmee je in deze module een element verbergt. |
| **dark mode** | donkere modus | Een versie van je pagina met donkere kleuren en lichte tekst. |
| **value** | waarde | Bij een input is de value wat de bezoeker heeft ingevuld. |
| **placeholder** | tijdelijke hulptekst | Een grijze hulptekst in een lege input. De tekst verdwijnt als de bezoeker iets typt. |
| **true / false** | waar / niet waar | De twee mogelijke uitkomsten van een condition. |
| **random** | willekeurig | Niet te voorspellen. Met `Math.random` kiest de computer een willekeurig getal. |
| **floor** | vloer, naar beneden | Komt voor in `Math.floor`. Daarmee rond je een getal naar beneden af op een heel getal. |
| **click** | klik | De naam van het event in `addEventListener("click", ...)`. |
| **undefined** | niet bepaald | Je krijgt `undefined` als iets nog geen waarde heeft of niet bestaat. |
