# Webdevelopment – Keuzedeel Oriëntatie op applicatieontwikkeling

Lesmateriaal voor mbo niveau 2: zes modules over HTML, CSS en JavaScript.
De site staat op GitHub Pages:
https://tiemenbouma.github.io/keuzedeel-orientatie-op-applicatieontwikkeling/

## Inhoud aanpassen

De tekst van de site staat in de map `bron`, één bestand per module (`module-1.md` t/m `module-6.md`).
De HTML-pagina's in de mappen `module-1` t/m `module-6` worden daaruit gemaakt. Pas die dus niet met de hand aan.

1. Pas het bestand in `bron` aan.
2. Bouw de site opnieuw (eenmalig eerst `pip install markdown pymdown-extensions`):

   ```
   python bron/build.py
   ```

3. Commit en push. GitHub Pages zet de nieuwe versie vanzelf online.

## Zo werkt een modulebestand

- Bovenaan staan de gegevens van de module (`nr`, `titel`, `kort`, `tags`).
- De `tags` zijn de labels op de startpagina, gescheiden door ` | `. Zet er `html`, `css` of `js` voor om de code kleur te geven, bijvoorbeeld `css padding:`. Zonder taal ervoor wordt het een gewoon label.
- Een nieuwe pagina begint met een regel als `=== blok-2 | display: flex`.
- Kaders: `!!! tip "Titel"`, `!!! onthoud`, `!!! let-op`, `!!! klaar`, `!!! opdracht`.
- Nieuwe vaktermen: een kader `!!! vakterm "Nieuwe vaktermen"` bovenaan de pagina waar de term voor het eerst komt, met een tabel: Vakterm, Vertaling, Uitleg. De vakterm in de eerste kolom is altijd vet en nooit in code-lettertype, ook niet als het een codewoord is, zoals **classList**. Zo zien alle termen er hetzelfde uit. Zet dezelfde regel ook op de pagina `=== vaktermen | Vaktermen` van die module: in het kader met de belangrijkste termen of in de tabel met andere termen.
- Uitklapvelden: `??? check "Titel"`, `??? antwoord`, `??? hint`.
- Verwijst de tekst buiten de kolom Vakterm naar iets uit de code, zet dat dan tussen backticks. Dat werkt ook in titels van pagina's, kaders en voorbeelden.
- Een echt voorbeeld dat in de pagina getekend wordt: een codeblok met ```` ```demo titel="..." ````.
