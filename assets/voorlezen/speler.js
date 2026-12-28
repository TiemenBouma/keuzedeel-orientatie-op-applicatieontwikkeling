/* Voorleesspeler: leest de pagina voor en markeert het woord dat je hoort.
   Zoekt bij elke alinea de audio met precies dezelfde tekst. Is de tekst net
   gewijzigd en is er nog geen nieuwe audio, dan slaat de speler hem over. */
(async function () {
  // dezelfde lijst als LEES in voorlezen/tekst.py
  const LEES = "h2, h3, h4, p, li, td, summary > span";
  const script = document.currentScript;
  const basis = new URL(".", script.src);
  const artikel = document.querySelector("article");
  if (!artikel) return;
  let data;
  try {
    const antwoord = await fetch(new URL(script.dataset.pagina + ".json", basis), { cache: "no-cache" });
    if (!antwoord.ok) return;
    data = await antwoord.json();
  } catch { return; }

  const perTekst = new Map(data.stukken.map(s => [s.tekst, s]));
  const lijst = [...artikel.querySelectorAll(LEES)]
    .map(el => ({ el, s: perTekst.get(el.textContent) }))
    .filter(x => x.s);
  if (!lijst.length) return;

  // audio ophalen; een voorbeeldpagina kan hier een eigen bron opgeven
  const haal = window.leesAudio || (async code => {
    const r = await fetch(new URL("audio/" + code + ".mp3", basis));
    if (!r.ok) throw new Error(r.status);
    return r.blob();
  });
  const bewaard = new Map();
  const laad = code => {
    if (!bewaard.has(code)) {
      const p = haal(code).then(b => URL.createObjectURL(b));
      p.catch(() => bewaard.delete(code));
      bewaard.set(code, p);
    }
    return bewaard.get(code);
  };

  const teken = d => `<svg viewBox="0 0 24 24" aria-hidden="true"><path d="${d}"/></svg>`;
  const icoon = {
    speel: teken("M7 4l13 8-13 8z"),
    pauze: teken("M6 5h4v14H6zM14 5h4v14h-4z"),
    terug: teken("M5 5h3v14H5zM20 5v14L9 12z"),
    verder: teken("M16 5h3v14h-3zM4 5v14l11-7z"),
    dicht: teken("M6.4 5L12 10.6 17.6 5 19 6.4 13.4 12l5.6 5.6-1.4 1.4-5.6-5.6L6.4 19 5 17.6l5.6-5.6L5 6.4z"),
  };
  const start = document.createElement("button");
  start.className = "lees-start";
  start.type = "button";
  start.innerHTML = icoon.speel + "Lees voor";
  artikel.querySelector("h2").after(start);
  const balk = document.createElement("div");
  balk.className = "lees-balk";
  balk.hidden = true;
  balk.setAttribute("role", "group");
  balk.setAttribute("aria-label", "Voorlezen");
  balk.innerHTML =
    `<button type="button" data-doe="terug" aria-label="Vorige alinea" title="Vorige alinea">${icoon.terug}</button>` +
    `<button type="button" data-doe="speel" class="lees-speel"></button>` +
    `<button type="button" data-doe="verder" aria-label="Volgende alinea" title="Volgende alinea">${icoon.verder}</button>` +
    `<button type="button" data-doe="traag" class="lees-traag" aria-pressed="false">Langzamer</button>` +
    `<button type="button" data-doe="dicht" aria-label="Stop met voorlezen" title="Stop met voorlezen">${icoon.dicht}</button>`;
  document.body.append(balk);
  const speelknop = balk.querySelector(".lees-speel");
  const traagknop = balk.querySelector(".lees-traag");

  const geluid = new Audio();
  geluid.preservesPitch = true;
  const licht = window.Highlight && CSS.highlights ? new Highlight() : null;
  if (licht) CSS.highlights.set("lees-woord", licht);
  let plek = -1, tot = 0, los = false, beurt = 0, wacht = 0, bezig = false, woord = null, hervat = 0;
  let traag = false;
  try { traag = localStorage.getItem("lees-traag") === "1"; } catch {}

  // een alinea in een dicht uitklapveld (hint, antwoord) wordt niet voorgelezen
  const zichtbaar = el => {
    let d = el.closest("details:not([open])");
    if (d && el.parentElement.matches("summary") && el.closest("details") === d) d = d.parentElement.closest("details:not([open])");
    return !d;
  };
  const zoek = (van, stap) => {
    for (let i = van; i >= 0 && i < lijst.length; i += stap) if (zichtbaar(lijst[i].el)) return i;
    return -1;
  };

  function bereik(el, a, b) {
    const r = document.createRange(), loop = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
    let n, p = 0, begin = false;
    while ((n = loop.nextNode())) {
      const eind = p + n.length;
      if (!begin && a < eind) { r.setStart(n, a - p); begin = true; }
      if (begin && b <= eind) { r.setEnd(n, b - p); return r; }
      p = eind;
    }
    return null;
  }
  function markeer(w) {
    if (w === woord) return;
    woord = w;
    if (!licht) return;
    licht.clear();
    const r = w && bereik(lijst[plek].el, w[0], w[1]);
    if (r) licht.add(r);
  }
  function toon() {
    speelknop.innerHTML = bezig ? icoon.pauze : icoon.speel;
    speelknop.title = bezig ? "Pauze" : "Verder lezen";
    speelknop.setAttribute("aria-label", speelknop.title);
    traagknop.setAttribute("aria-pressed", traag);
  }
  function kies(i) {
    lijst[plek]?.el.classList.remove("lees-nu");
    plek = i;
    const el = lijst[i].el;
    el.classList.add("lees-nu");
    const v = el.getBoundingClientRect();
    if (v.top < 70 || v.bottom > innerHeight - 100)
      el.scrollIntoView({ block: "center", behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
  }
  function stop() {
    beurt++;
    clearTimeout(wacht);
    geluid.pause();
    bezig = false;
    markeer(null);
    toon();
  }
  function volg(b) {
    if (b !== beurt || geluid.paused) return;
    const t = geluid.currentTime, w = lijst[plek].s.woorden;
    markeer(w.find(x => t >= x[2] - 0.03 && t < x[3] + 0.02) || (woord && t < woord[3] + 0.3 ? woord : null));
    const einde = tot || (w.length ? w[w.length - 1][3] + 0.12 : 0);
    if (einde && t >= einde) return klaar(b);
    requestAnimationFrame(() => volg(b));
  }
  function klaar(b) {
    if (b !== beurt) return;
    hervat = 0;
    if (los) return stop();
    geluid.pause();
    markeer(null);
    const volgende = zoek(plek + 1, 1);
    if (volgende < 0) return sluit();
    const nu = lijst[plek].el;
    const rust = nu.matches("td") && lijst[volgende].el.matches("td") ? 250 : nu.matches("h2, h3, h4, .admonition-title") ? 600 : 450;
    beurt++;
    wacht = setTimeout(() => speel(volgende), rust);
  }
  // speelt alinea i; met einde erbij alleen het stukje van..einde (een los woord)
  async function speel(i, van = 0, einde = 0) {
    const b = ++beurt;
    clearTimeout(wacht);
    geluid.pause();
    markeer(null);
    kies(i);
    bezig = true; tot = einde; los = einde > 0; hervat = 0;
    toon();
    try {
      const bron = await laad(lijst[i].s.code);
      if (b !== beurt) return;
      if (geluid.src !== bron) {
        await new Promise((ok, nee) => {
          geluid.addEventListener("loadedmetadata", ok, { once: true });
          geluid.addEventListener("error", nee, { once: true });
          geluid.src = bron;
        });
        if (b !== beurt) return;
      }
      geluid.playbackRate = traag ? 0.8 : 1;
      geluid.currentTime = van;
      await geluid.play();
      if (b !== beurt) return;
      volg(b);
      const straks = zoek(i + 1, 1);
      if (straks >= 0) laad(lijst[straks].s.code).catch(() => {});
    } catch (e) {
      if (b === beurt) stop();
    }
  }
  function pauze() {
    const t = los || geluid.paused ? 0 : geluid.currentTime;
    stop();
    hervat = t;
  }
  // als het tabblad op de achtergrond staat, loopt volg() niet
  geluid.addEventListener("ended", () => klaar(beurt));

  function sluit() {
    stop();
    lijst[plek]?.el.classList.remove("lees-nu");
    plek = -1;
    document.body.classList.remove("lees-aan");
    lijst.forEach(x => x.el.classList.remove("lees-kan"));
    balk.hidden = true;
    start.hidden = false;
  }
  start.addEventListener("click", () => {
    document.body.classList.add("lees-aan");
    lijst.forEach(x => x.el.classList.add("lees-kan"));
    start.hidden = true;
    balk.hidden = false;
    speelknop.focus({ preventScroll: true });
    speel(zoek(0, 1));
  });
  balk.addEventListener("click", e => {
    const doe = e.target.closest("button")?.dataset.doe;
    if (doe === "speel") bezig ? pauze() : speel(plek, hervat);
    if (doe === "terug") { const i = zoek(plek - 1, -1); speel(i < 0 ? plek : i); }
    if (doe === "verder") { const i = zoek(plek + 1, 1); i < 0 ? sluit() : speel(i); }
    if (doe === "dicht") { sluit(); start.focus(); }
    if (doe === "traag") {
      traag = !traag;
      geluid.playbackRate = traag ? 0.8 : 1;
      try { localStorage.setItem("lees-traag", traag ? "1" : "0"); } catch {}
      toon();
    }
  });
  // klik op een woord: alleen dat woord horen; daarna leest de knop verder vanaf die alinea
  artikel.addEventListener("click", e => {
    if (balk.hidden || e.target.closest("a, button, summary") || String(getSelection())) return;
    const i = lijst.findIndex(x => x.el.contains(e.target));
    if (i < 0) return;
    const w = lijst[i].s.woorden.find(w => {
      const r = bereik(lijst[i].el, w[0], w[1]);
      return r && [...r.getClientRects()].some(v => e.clientX >= v.left - 2 && e.clientX <= v.right + 2 && e.clientY >= v.top - 3 && e.clientY <= v.bottom + 3);
    });
    if (w) speel(i, Math.max(0, w[2] - 0.02), w[3] + 0.06);
  });
  document.addEventListener("keydown", e => { if (e.key === "Escape" && !balk.hidden) { sluit(); start.focus(); } });
  toon();
})();
