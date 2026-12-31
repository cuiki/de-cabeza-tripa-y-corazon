/* ===========================================================================
   app.js — motor del wiki
   Direcciones · menú · Markdown · buscador · gráficos · tema
   =========================================================================== */
(function () {
  "use strict";

  const W = window.WIKI;
  const HOME = W.home;

  /* ---- Aplanado del árbol (orden de lectura) + índice por id ---- */
  const FLAT = [];      // páginas reales, en orden, para prev/next
  const BY_ID = {};     // id -> nodo (incluye atajos)
  const PARENT = {};    // id -> id del padre
  const MENU = {};      // id -> parte del menú de arriba ("sistema", "recursos" o nada)

  (function walk(nodes, parentId, inherited) {
    nodes.forEach((n) => {
      BY_ID[n.id] = n;
      if (parentId) PARENT[n.id] = parentId;
      MENU[n.id] = n.menu || MENU[parentId];
      if (!n.va && MENU[n.id]) FLAT.push(n);   // ni los atajos ni las páginas sueltas van en el orden de lectura
      if (n.estado === undefined && !n.va && !n.hijos) n.estado = inherited;
      if (n.children) walk(n.children, n.id, n.hijos || n.estado);
    });
  })(W.tree, null);

  const small = matchMedia("(max-width: 899px)");
  const calm = matchMedia("(prefers-reduced-motion: reduce)");
  const wait = (name) => calm.matches ? 0 : parseFloat(getComputedStyle(document.documentElement).getPropertyValue(name)) || 0;   // duraciones de styles.css

  /* ---- Idioma ----
     El inglés está en assets/en.js: los nombres, los textos de la interfaz y la lista de páginas que
     ya se tradujeron, que van en content/en/. Su dirección lleva en/. Una página que falta se lee en
     español, con un aviso arriba. ---- */
  const X = window.WIKI_EN || { paginas: [], titulos: {}, secciones: {}, textos: {} };
  let EN = false, READ = false;                             // el idioma del sitio, que lo dice la dirección, y el de la página abierta
  const say = (on, es, vals) => { let i = 0; return (on && X.textos[es] || es).replace(/\{\}/g, () => vals[i++]); };
  const txt = (es, ...vals) => say(EN, es, vals), txp = (es, ...vals) => say(READ, es, vals);   // txt: la interfaz. txp: lo que va dentro de la página
  const hasEn = (id) => X.paginas.includes(id);
  const nameOf = (n, short) => { const x = EN && X.titulos[n.id]; return x ? [].concat(x)[short ? 1 : 0] || [].concat(x)[0] : short && n.navLabel || n.title; };
  /* En la pestaña, en Google y al compartir: si otra página se llama igual, dice de qué parte es. Son las mismas cuentas que en herramientas/paginas.js */
  const tabName = (n) => nameOf(n) + (PARENT[n.id] && Object.values(BY_ID).some((o) => o !== n && !o.va && nameOf(o) === nameOf(n)) ? " · " + nameOf(BY_ID[PARENT[n.id]], true) : "");
  const soloName = (id) => { const m = W.menu.find((x) => x.va === id); return m ? txt(m.title) : nameOf(BY_ID[id], true); };      // lejos de su menú, "Panorama" no dice de qué: va el nombre del menú de arriba
  const fileOf = (id, ext) => "content/" + (EN && hasEn(id) ? "en/" : "") + id + (ext || ".md");
  /* Lo que está escrito en index.html: se anota una vez, en español, y se vuelve a escribir en el idioma que toque */
  const FIXED = [];
  function shell() {
    if (!FIXED.length) document.querySelectorAll('.skip, .topbar *, .sidebar *, .crumbbar *, .toc, .paleta, .paleta *, meta[name="description"]').forEach((n) => {
      ["aria-label", "title", "placeholder", "content"].forEach((a) => { const v = n.getAttribute(a); if (v) FIXED.push(() => n.setAttribute(a, txt(v))); });
      n.childNodes.forEach((c) => { const v = c.data, k = c.nodeType === 3 && v.trim(); if (k) FIXED.push(() => { c.data = v.replace(k, () => txt(k)); }); });
    });
    FIXED.forEach((f) => f());
  }
  function setLang(first) {
    const en = here().en;
    if (en === EN && !first) return;
    EN = en;
    document.documentElement.lang = EN ? "en" : "es";
    index = null;
    shell();
    buildSidebar();
    buildFooter();
    paintTheme();
  }

  /* ---- Helpers ---- */
  const $ = (sel, ctx) => (ctx || document).querySelector(sel);
  const el = (tag, cls, html) => {
    const e = document.createElement(tag);
    if (cls) e.className = cls;
    if (html != null) e.innerHTML = html;
    return e;
  };
  const slug = (t) => t.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
  const ancestors = (id) => {
    const chain = [];
    let cur = id;
    while (cur) {
      chain.unshift(cur);
      cur = PARENT[cur];
    }
    return chain;
  };

  /* ---- Direcciones ----
     En tu computadora, en el editor y en la vista previa, una página es #/evidencia/analisis y una
     de sus secciones, #/evidencia/analisis:apofenia. Ya publicada, cada página tiene la suya:
     /evidencia/analisis/#apofenia y, en inglés, /en/evidence/analysis/. Las arma
     herramientas/paginas.js, que deja en window.SITIO dónde empieza el sitio; cómo se llama cada
     una está en assets/rutas.js. Las que llevan #/ siguen llegando. ---- */
  const SITE = window.SITIO, PATHS = window.RUTAS || {}, FROM = [{}, {}];      // FROM: de una dirección a su página, en español y en inglés
  if (SITE) for (const id in PATHS) PATHS[id].forEach((p, i) => { FROM[i][p] = id; });
  function url(id, sec, en = EN) {
    if (!SITE) return "#/" + (en ? "en/" : "") + id + (sec ? ":" + sec : "");
    const va = BY_ID[id]?.va;                               // un atajo va directo a su sección
    if (va) return url(va[0], (SITE.atajos[id] || [])[+en], en);
    return SITE.base + (en ? "en/" : "") + (id === HOME ? "" : (PATHS[id]?.[+en] || id) + "/") + (sec ? "#" + sec : "");
  }
  function read(hash) {                                     // #/en/pagina:seccion
    const en = /^#?\/?en(?=\/|:|$)/.test(hash), [page, ...sec] = hash.replace(/^#?\/?(en(?=\/|:|$))?\/?/, "").split(":");
    let id = page.replace(/\/+$/, "").trim();
    try { id = decodeURIComponent(id); } catch (e) { /* dirección mal escrita: se busca tal cual */ }
    id = id.replace(/^(cabeza|tripa|corazon)(?=\/|$)/, (old) => ({ cabeza: "evidencia", tripa: "desarrollo", corazon: "disciplinas" })[old]);   // direcciones de antes
    return { id: (W.mudanzas || {})[id] || id || HOME, en, sec: sec.join(":") };
  }
  function goal(a) {                                        // a qué página del sitio lleva un enlace: { id, en, sec }, o nada si sale de él
    if (!SITE) return a === location ? read(a.hash) : /^#\//.test(a.getAttribute("href")) ? read(a.getAttribute("href")) : null;
    if (a.origin !== location.origin || !a.pathname.startsWith(SITE.base)) return null;
    if (/^#\//.test(a.hash)) return read(a.hash);          // una dirección de antes
    let p = a.pathname.slice(SITE.base.length).replace(/(^|\/)index\.html$/, "").replace(/\/+$/, "");
    try { p = decodeURIComponent(p); } catch (e) { /* dirección mal escrita: se busca tal cual */ }
    if (a !== location && /\.\w+$/.test(p)) return null;    // un archivo
    const en = /^en(\/|$)/.test(p);
    if (en) p = p.slice(3);
    return { id: p ? FROM[+en][p] || FROM[+!en][p] || (W.mudanzas || {})[p] || p : HOME, en, sec: a.hash.slice(1) };
  }
  const here = () => goal(location) || { id: HOME, en: false, sec: "" }, routeOf = () => here().id;
  const idOf = (a) => a.dataset.id || (goal(a) || {}).id || "";
  function localize(box) {                                  // los enlaces de una página se escriben #/pagina, en los dos idiomas
    if (EN || SITE) box.querySelectorAll('a[href^="#/"]').forEach((a) => {
      const { id, en, sec } = read(a.getAttribute("href"));
      if (SITE) a.dataset.id = id;
      a.setAttribute("href", url(id, sec, en || EN));
    });
  }
  /* Para lo que se copia: los enlaces y los dibujos llevan su dirección completa, y así sirven fuera del wiki */
  const root = () => SITE ? location.origin + SITE.base : location.href.split("#")[0].replace(/[^/]*$/, "");
  const full = (id, sec) => (SITE ? location.origin : root()) + url(id, sec);
  const outside = (md) => md.replace(/\]\(#\/([^):\s]*)(?::([^)\s]*))?\)/g, (_, id, sec) => "](" + full(id, sec) + ")").replace(/\]\(assets\//g, "](" + root() + "assets/");
  /* Los archivos se piden con el número de la versión publicada: así nadie recibe unos nuevos y otros viejos */
  const asset = (file) => SITE && /^(assets|content)\//.test(file) ? SITE.base + file + "?v=" + SITE.v : file;
  const get = (file, how) => fetch(asset(file), how);
  const dated = (html) => SITE ? html.replace(/(<img [^>]*?src=")(assets\/[^"]+)"/g, (_, a, file) => a + asset(file) + '"') : html;
  /* El botón de compartir del teléfono no lee la barra de direcciones: lee esto */
  function paintHead(id) {
    const put = (sel, attr, v) => document.head.querySelector(sel)?.setAttribute(attr, v);
    if (!SITE || !BY_ID[id]) return;
    put('link[rel="canonical"]', "href", full(id));
    put('meta[property="og:url"]', "content", full(id));
    put('meta[property="og:title"]', "content", document.title);
    document.head.querySelectorAll("link[hreflang]").forEach((l) => { l.href = location.origin + url(id, "", l.hreflang === "en"); });
  }

  /* ---- Menú ----
     Se arma una vez. Al navegar solo cambia la página activa y se abre su rama:
     lo que la persona abrió o cerró se queda como estaba. El nombre navega y el
     botón de la flecha abre o cierra. */
  const NODES = {};      // id -> { row, link, open(bool) }
  function buildSidebar() {
    const nav = $("#nav"), top = $("#topnav");
    nav.innerHTML = top.innerHTML = "";
    W.menu.forEach((m) => {
      const link = top.appendChild(el("a", "style-body-m", esc(txt(m.title))));
      link.href = url(m.va);
      link.dataset.menu = m.menu || m.va;
      const group = nav.appendChild(el("div", "nav-group"));       // en el teléfono se ven todas las partes; en grande, solo la actual
      group.dataset.menu = m.menu || m.va;
      if (m.menu) group.appendChild(el("p", "nav-section-label style-label-m", esc(txt(m.title))));
      const list = group.appendChild(el("ul"));
      W.tree.filter((n) => m.menu ? n.menu === m.menu : n.id === m.va).forEach((n) => list.appendChild(navNode(n)));
    });
    $("#complement").textContent = txt(W.complemento || "");
    $(".brand").href = url(HOME);
    if (W.repo) $("#repo").href = W.repo; else $("#repo")?.remove();
  }
  function markMenu(id) {
    const on = MENU[id] || id, app = $("#app");
    document.querySelectorAll("#topnav a").forEach((a) => a.dataset.menu === on ? a.setAttribute("aria-current", id === idOf(a) ? "page" : "true") : a.removeAttribute("aria-current"));
    document.querySelectorAll(".nav-group").forEach((g) => g.classList.toggle("on", g.dataset.menu === on));
    const pieza = id.split("/")[0];
    document.documentElement.dataset.pieza = BY_ID[id]?.color || (/^(evidencia|desarrollo|disciplinas)$/.test(pieza) ? pieza : MENU[id] ? "neutra" : "");
    app.classList.toggle("solo", !MENU[id]);                        // sin menú lateral
    app.classList.toggle("landing", !!(BY_ID[id] && BY_ID[id].portada));
    app.classList.toggle("sin-nombre", app.classList.contains("landing"));      // en la portada, el nombre grande ya está en la página
  }

  function navNode(node, depth = 0) {
    const item = el("li", "nav-node");
    const row = item.appendChild(el("div", "nav-row"));
    const chev = node.children && row.appendChild(el("button", "marker-chev", '<i class="ph ph-caret-right" aria-hidden="true"></i>'));
    const link = row.appendChild(el("a", "nav-link style-body-s", '<span class="label">' + esc(nameOf(node, true)) + "</span>" + (EN && !hasEn(node.va ? node.va[0] : node.id) ? '<span class="en-es" title="' + esc(txt("Todavía en español")) + '">ES</span>' : "")));
    link.href = url(node.id);
    link.dataset.id = node.id;
    link.addEventListener("pointerenter", (e) => { if (e.pointerType === "mouse") fullLabel(link); });
    link.addEventListener("pointerleave", () => fullLabel());
    link.addEventListener("focus", () => { if (link.matches(":focus-visible")) fullLabel(link); });
    link.addEventListener("blur", () => fullLabel());
    NODES[node.id] = { row, link };
    if (!node.children) return item;

    const kids = el("ul", "nav-children t-acc-panel-inner");
    node.children.forEach((c) => kids.appendChild(navNode(c, depth + 1)));
    chev.type = "button";
    chev.setAttribute("aria-label", txt("Páginas de {}", nameOf(node, true)));
    const open = (on) => {                                         // al abrir una sección se cierran sus vecinas
      if (on) Object.values(NODES).forEach((n) => { if (n.open && n.open !== open && n.depth === depth) n.open(false); });
      item.dataset.open = on;
      chev.setAttribute("aria-expanded", on);
    };
    chev.addEventListener("click", () => open(item.dataset.open !== "true"));
    Object.assign(NODES[node.id], { open, depth });
    open(false);
    item.classList.add("t-acc");
    item.appendChild(el("div", "nav-children-wrap t-acc-panel")).appendChild(kids);
    return item;
  }

  /* Un nombre que no cabe se corta con «…». Al pasar o al llegar con el teclado, se completa ahí
     mismo: la fila crece sobre la página, sin moverse ni esperar. */
  let tip;
  function fullLabel(link) {
    tip?.remove();
    tip = null;
    const label = link && link.querySelector(".label");
    if (!label || label.scrollWidth <= label.clientWidth) return;
    const row = link.closest(".nav-row"), r = row.getBoundingClientRect(), at = label.getBoundingClientRect(), css = getComputedStyle(label);
    tip = document.body.appendChild(el("div", "nav-tip" + (row.classList.contains("active") ? " active" : ""), esc(label.textContent)));
    tip.setAttribute("aria-hidden", "true");                       // el enlace ya dice su nombre completo
    Object.assign(tip.style, { left: r.left + "px", top: r.top + "px", height: r.height + "px", paddingLeft: at.left - r.left + "px", minWidth: r.width + "px", font: css.font, letterSpacing: css.letterSpacing });
    tip.style.clipPath = "inset(0 calc(100% - " + r.width + "px) 0 0)";
    void tip.offsetHeight;
    tip.style.clipPath = "";
  }

  function markActive(id) {
    fullLabel();
    Object.values(NODES).forEach(({ row, link }) => { row.classList.remove("active"); link.removeAttribute("aria-current"); });
    const on = NODES[id];
    if (!on) return;
    const path = ancestors(id);
    Object.entries(NODES).forEach(([k, n]) => n.open && n.open(path.includes(k)));
    on.row.classList.add("active");
    on.link.setAttribute("aria-current", "page");
    // si quedó fuera de la vista, el menú se mueve lo justo; la página no
    setTimeout(() => {
      const box = $(".sidebar-inner"), b = box.getBoundingClientRect(), r = on.row.getBoundingClientRect();
      if (r.top < b.top + 8) box.scrollTop -= b.top - r.top + 48;
      else if (r.bottom > b.bottom - 8) box.scrollTop += r.bottom - b.bottom + 48;
    }, wait("--duration-fast"));
  }

  /* ---- Breadcrumb ---- */
  function buildCrumbs(id) {
    const c = $("#crumbs");
    c.innerHTML = "";
    const chain = ancestors(id);

    // empieza en la parte del menú de arriba
    const top = W.menu.find((m) => m.menu && m.menu === MENU[id]);
    if (top) c.appendChild(el("span", "step", (top.va === id ? esc(txt(top.title)) : '<a href="' + url(top.va) + '">' + esc(txt(top.title)) + "</a>") + '<span class="sep" aria-hidden="true">/</span>'));

    chain.forEach((cid, i) => {
      const node = BY_ID[cid];
      if (!node) return;
      const last = i === chain.length - 1;
      const label = nameOf(node, true);
      if (last) {
        c.appendChild(el("span", "current", esc(label)));
      } else {
        const step = el("span", "step", '<a href="' + url(cid) + '">' + esc(label) + '</a><span class="sep" aria-hidden="true">/</span>');
        c.appendChild(step);
      }
    });
  }

  /* ---- Prev / Next ---- */
  function buildPageNav(id) {
    const idx = FLAT.findIndex((n) => n.id === id);
    if (idx < 0) return "";
    const prev = FLAT[idx - 1];
    const next = FLAT[idx + 1];
    const block = (node, dir, cls) => {
      if (!node) return '<span class="empty"></span>';
      return (
        '<a class="' + cls + '" href="' + url(node.id) + '">' +
        '<span class="dir style-body-s">' + txt(dir === "prev" ? "Anterior" : "Siguiente") + "</span>" +
        '<span class="ttl style-label-m">' + esc(nameOf(node, true)) + "</span>" +
        "</a>"
      );
    };
    return (
      '<nav class="page-nav" aria-label="' + txt("Página anterior y siguiente") + '">' +
      block(prev, "prev", "prev") +
      block(next, "next", "next") +
      "</nav>"
    );
  }

  /* ---- Markdown ---- */
  function renderMarkdown(src) {
    return dated(marked.parse(src, { gfm: true, breaks: false }));
  }

  /* ---- Tipografía: cada elemento recibe su estilo de Tipo (tipo.css) ---- */
  const STYLES = [
    ["h1", "heading-l"], ["h2", "heading-m"], ["h3", "heading-s"], ["h4, h5, h6", "heading-xs"],
    ["p, li, td, blockquote", "body-m"], ["th", "overline"], ["code, pre", "code"],
  ];
  const FIGURE = /^[≈~<>≤≥+\-−$]*\d[\d.,:/–-]*\s?(%|pp|px|h|min|k|K|M|MXN|USD)?$/;   // celda que es solo un número
  /* Las portadas de cada parte llevan su nombre en un letrero */
  function cartel(md, id) {
    const h1 = md.querySelector("h1");
    if (!h1 || (id.split("/").length > 1 && !(id.startsWith("disciplinas/") && id.split("/").length === 2))) return;
    const [, pre, name] = /^(Motor de|Marco de|Manuales de|Manual de|Panorama del|Sistema de|The|About)\s+(.+)$/.exec(h1.textContent.trim()) || [, "", h1.textContent.trim()];
    h1.className = pre && /[áéíóúñ]/i.test(name.split(" ")[0]) ? "con-tilde" : "";      // la tilde sube hasta la línea de arriba
    h1.innerHTML = (pre ? '<span class="antetitulo">' + esc(pre.replace(":", "")) + "</span> " : "") + '<span class="rotulo rotulo-l">' + esc(name) + "</span>";
    const box = el("div", "cartel"), scene = h1.nextElementSibling?.querySelector('img[src*="escenas/"]');
    h1.replaceWith(box);
    box.appendChild(h1);
    if (scene) {                                                    // una escena vista desde arriba, al pie de la pared y del mismo color
      const p = scene.closest("p");
      box.classList.add("con-escena");
      box.appendChild(el("div", "foto")).appendChild(scene);
      p.remove();
    }
    // el rótulo mide lo que deja su palabra más larga: así ninguna se parte
    const wide = (text, less) => Math.max(...text.split(/\s+/).map((w) => [...w.toLowerCase()].reduce((n, c) => n + (WIDTHS[c] || .85) - less, 0)));
    h1.style.setProperty("--ancho", Math.max(wide(name, .04) + .04, .7 * (wide(pre || "", .12) || 0)).toFixed(2));
  }
  const WIDTHS = { c: .73, e: .75, é: .75, f: .72, i: .7, í: .7, m: .95, p: .78, s: .75, t: .76, w: .93, z: .76 };   // ancho de cada letra de Bungee Shade, en em
  function applyType(md, id) {
    STYLES.forEach(([sel, style]) => md.querySelectorAll(sel).forEach((n) => n.classList.add("style-" + style)));
    md.querySelectorAll("td").forEach((td) => {
      const text = td.textContent.trim();
      if (FIGURE.test(text) && !(td.cellIndex === 0 && /^\d+$/.test(text))) td.classList.replace("style-body-m", "style-body-figures");
      if (/^D\d( (a|y|to|and) D\d)?( · \w+)?$/.test(text) || (text.length < 13 && /^[~≥≤]?\d/.test(text))) td.classList.add("short");       // «D1 · Descubrir» y «12 min» no se parten
    });

    // línea de contexto bajo el título; si solo repite la ruta, sobra
    let next = md.querySelector("h1")?.nextElementSibling;
    if (next?.matches("p") && next.children.length === 1 && next.firstElementChild.matches("em") &&
        next.textContent.trim() === next.firstElementChild.textContent.trim()) {
      next.classList.replace("style-body-m", "style-body-s");
      next.classList.add("meta");
      if (/^(Sección de|Section of)/.test(next.textContent)) next.hidden = true;
      next = next.nextElementSibling;
      if (next?.matches("hr")) next = next.nextElementSibling;
    }
    // la frase de entrada solo va en El sistema
    if (id === "sistema" && next?.matches("p")) {
      next.classList.replace("style-body-m", "style-body-l");
      next.classList.add("lead");
    }
    md.querySelectorAll("strong, b").forEach((n) => {
      if (n.closest("h1, h2, h3, h4, h5, h6, th, .meta")) return;      // heredan
      n.classList.add(n.closest(".lead") ? "style-body-l-semibold" : "style-body-m-semibold");
    });
  }

  /* ---- Fichas de herramientas: la tabla que va después de <!-- herramientas --> se ve como
     tarjetas y se filtra por la última columna, que lleva sus valores separados con « · » ---- */
  const logoOf = (name) => {
    const file = W.logos[name.trim()];
    return el("span", "logo" + (file ? "" : " letra"), file ? '<img src="' + asset("assets/logos/" + file) + '" alt="" loading="lazy" decoding="async" />' : esc(name.trim()[0]));
  };
  function placeCards(body) {
    [...body.childNodes].filter((n) => n.nodeType === 8 && n.data.trim() === "herramientas").forEach((mark) => {
      const table = mark.nextElementSibling;
      if (!table || !table.matches("table") || table.rows[0].cells.length !== 3) return;
      const box = el("div", "fichas");
      const bar = box.appendChild(el("div", "filtros"));
      const count = box.appendChild(el("p", "cuenta style-body-s"));
      const list = box.appendChild(el("ul"));
      bar.setAttribute("role", "group");
      bar.setAttribute("aria-label", table.rows[0].cells[2].textContent);
      count.setAttribute("role", "status");
      const part = (cell, tag, cls) => carry(cell, el(tag, cls, cell.innerHTML));
      const jobs = [];
      const items = [...table.tBodies[0].rows].map((row) => {
        const [name, what, uses] = row.cells, tags = uses.textContent.split(" · ").map((x) => x.trim()).filter(Boolean);
        tags.forEach((x) => jobs.includes(x) || jobs.push(x));
        const li = list.appendChild(el("li"));
        const logo = li.appendChild(logoOf(name.textContent));
        logo.setAttribute("aria-hidden", "true");
        li.append(part(name, "h3", "style-heading-xs"), part(what, "p"), carry(uses, el("p", "usos style-body-s", tags.map((x) => "<span>" + esc(x) + "</span>").join(" "))));
        return { li, tags };
      });
      const choose = (job) => {
        items.forEach(({ li, tags }) => { li.hidden = !!job && !tags.includes(job); });
        [...bar.children].forEach((b) => b.setAttribute("aria-pressed", b.dataset.uso === job));
        const n = items.filter(({ li }) => !li.hidden).length;
        count.textContent = n + " " + txp(n === 1 ? "herramienta" : "herramientas") + (job ? " " + txp("para") + " " + job.toLowerCase() : "");
      };
      ["", ...jobs].forEach((job) => {
        const b = bar.appendChild(el("button", "style-body-s-semibold", esc(job || txp("Todas")) + " <span>" + (job ? items.filter(({ tags }) => tags.includes(job)).length : items.length) + "</span>"));
        b.type = "button";
        b.dataset.uso = job;
        b.addEventListener("click", () => { box.classList.add("filtrado"); choose(job); });
      });
      choose("");
      table.replaceWith(box);
    });
  }
  /* ---- Personas: cada sección entre <!-- personas --> y <!-- /personas --> es una tarjeta con su foto
     prendida con una tachuela. Enseña quién es, la cita y los logos de sus herramientas, y se abre completa en
     una ventana; con el editor prendido se abre ahí mismo, porque la ventana taparía al editor. Su título lleva «Nombre · Qué hace». Si la sección trae una imagen, esa es
     la foto; si no, van sus iniciales.
     Entre <!-- tarjetas --> y <!-- /tarjetas --> va lo mismo para lo que no son personas (métodos, técnicas,
     rúbricas): cada título abre una tarjeta, y su primera imagen de assets/portadas/ es la portada. ---- */
  const OPEN = new Set();                                           // con el editor: las que siguen abiertas al guardar
  const placePeople = (body) => ["personas", "tarjetas"].forEach((kind) => {
    let marks;
    while ((marks = [...body.childNodes].filter((n) => n.nodeType === 8 && n.data.trim().replace("/", "") === kind)).length > 1) placeSet(body, marks, kind === "personas");
  });
  function placeSet(body, marks, people) {
    const look = txp(people ? "Ver cómo trabaja" : "Ver completo"), put = (img, box) => getGraphic(img.getAttribute("src")).then((svg) => { box.innerHTML = svg; box.classList.add("lista"); }, () => {});
    const box = el("div", "personas" + (people ? "" : " tarjetas")), names = Object.keys(W.logos).sort((a, b) => b.length - a.length).map((n) => n.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"));
    const tools = new RegExp("(?<![\\p{L}])(" + names.join("|") + ")(?![\\p{L}])", "gu");
    let card, more, level, n = 0;
    for (let x = marks[0].nextSibling, next; x && x !== marks[1]; x = next) {
      next = x.nextSibling;
      if (x.nodeType !== 1) continue;
      if (!level && /^H[2-4]$/.test(x.tagName)) level = x.tagName;    // el primer título dice de qué nivel son las tarjetas
      if (x.tagName !== level) { if (more) more.appendChild(x); continue; }
      const i = n++, key = (people ? x.textContent.split(" · ")[0] : x.textContent).trim();
      card = box.appendChild(el("article", "persona de-" + ["azul", "ambar", "rosa"][i % 3]));
      card.dataset.n = i;
      card.appendChild(people ? el("div", "persona-foto", '<div class="polaroid"><svg class="tachuela" viewBox="0 0 40 46" stroke="#1a0101" stroke-width="3" stroke-linejoin="round" stroke-linecap="round" fill="var(--t)"><path d="M22 26L12 43" stroke-width="3.6"/><ellipse cx="23" cy="21.5" rx="13.5" ry="8.5"/><path d="M15 7.5C16 2.5 31 2.5 32 7.5C32.5 10 30.5 11 30.3 13C30.2 15 31.5 17 32.3 19C28 23.5 18 23.5 13.7 19C14.5 17 15.8 15 15.7 13C15.5 11 14.5 10 15 7.5Z"/><path d="M19.8 7Q19 12 18.4 17" stroke="#fff" stroke-width="2.4"/></svg><span class="cara">' + esc(key.split(/\s+/).slice(0, 2).map((w) => w[0]).join("")) + "</span><i>" + esc(key.split(/\s+/)[0]) + "</i></div>") : el("div", "persona-foto con-portada")).setAttribute("aria-hidden", "true");
      const head = card.appendChild(el("div", "persona-datos"));
      head.appendChild(x);
      const cut = people && x.firstChild && x.childNodes.length === 1 && x.firstChild.nodeType === 3 ? x.textContent.indexOf(" · ") : -1;
      if (cut > 0) x.innerHTML = esc(x.textContent.slice(0, cut)) + '<span class="cargo"><span class="solo-lector"> · </span>' + esc(x.textContent.slice(cut + 3)) + "</span>";
      more = card.appendChild(el("div", "persona-mas"));
      more.id = "persona-" + i;
      const btn = el("button", "persona-abre style-body-s-semibold", '<span></span><i class="ph ph-arrows-out-simple" aria-hidden="true"></i>');
      btn.type = "button";
      btn.setAttribute("aria-controls", more.id);
      Object.assign(card, { head, more, btn, key });
      head.appendChild(btn);
    }
    [...box.children].forEach((c) => {
      const quote = people && c.more.querySelector(":scope > blockquote"), photo = c.more.querySelector(people ? "img" : 'img[src*="assets/portadas/"]');
      if (quote) c.btn.before(quote);
      if (!people) {                                                // la portada, el dato en cursivas y el primer párrafo se quedan a la vista
        if (photo) { put(photo, c.firstChild); (photo.closest("p") || photo).remove(); }
        const lead = c.more.firstElementChild, meta = lead?.matches("p") && lead.childNodes.length === 1 && lead.firstChild.tagName === "EM";
        if (meta) { lead.classList.add("dato"); c.btn.before(lead); }
        if (c.more.firstElementChild?.matches("p")) c.btn.before(c.more.firstElementChild);
      } else if (photo) {
        const p = photo.closest("p");
        photo.alt = "";
        c.querySelector(".cara").replaceChildren(photo);
        c.querySelector(".cara").classList.add("con-foto");
        if (p && !p.textContent.trim()) p.remove();
      }
      if (!people && !c.more.children.length) { c.classList.add("sola"); c.btn.remove(); c.more.remove(); return; }    // todo cabe en la tarjeta
      const line = people && [...c.more.querySelectorAll(":scope > p")].reverse().find((p) => /^(Herramientas|Tools):/.test(p.textContent));
      if (line) {
        const seen = new Set(), list = el("ul", "logos");
        list.setAttribute("aria-label", txp("Herramientas"));
        for (const [t] of line.textContent.matchAll(tools)) {
          if (seen.has(W.logos[t])) continue;
          seen.add(W.logos[t]);
          const li = list.appendChild(el("li"));
          li.appendChild(logoOf(t)).firstChild.alt = t;
          li.title = t;
        }
        if (seen.size) c.btn.before(list);
      }
      const editing = () => document.documentElement.classList.contains("ed-activo");
      const set = (on) => {
        c.classList.toggle("abierta", on);
        if (on) c.more.removeAttribute("hidden"); else c.more.setAttribute("hidden", "until-found");
        c.btn.firstChild.textContent = on ? txp("Cerrar") : look;
        c.btn.setAttribute("aria-label", (on ? txp("Cerrar") : look) + ": " + c.key);
      };
      const inline = (on) => { set(on); if (on) OPEN.add(c.key); else OPEN.delete(c.key); };
      if (!editing()) OPEN.clear();
      set(OPEN.has(c.key));
      const show = () => { if (!editing()) openPerson(win, c, set); else if (!c.classList.contains("abierta")) inline(true); };
      c.btn.addEventListener("click", () => c.classList.contains("abierta") ? inline(false) : show());
      c.more.addEventListener("beforematch", show);                 // buscar en la página con el navegador también la abre
      c.addEventListener("abrir", show);
      c.addEventListener("click", (e) => { if (!c.classList.contains("abierta") && !e.target.closest("a, button, [contenteditable]") && !editing() && !String(getSelection())) show(); });
    });
    const win = box.appendChild(el("dialog", "ventana", '<div class="ventana-caja"><button class="iconbtn ventana-x" type="button" aria-label="' + txp("Cerrar") + '" autofocus><i class="ph ph-x" aria-hidden="true"></i></button></div>'));
    marks[0].replaceWith(box);
    marks[1].remove();
  }
  /* La tarjeta misma pasa a la ventana, y en su lugar se queda una copia para que nada se mueva detrás */
  function openPerson(win, card, set) {
    if (win.open) return;
    const pane = win.firstChild, copy = card.cloneNode(true);
    copy.inert = true;
    copy.classList.remove("por-ver", "ver");
    copy.querySelectorAll("[id]").forEach((n) => n.removeAttribute("id"));
    card.classList.remove("por-ver", "ver");
    card.replaceWith(copy);
    pane.appendChild(card);
    set(true);
    card.more.tabIndex = 0;                                         // para bajar con el teclado
    win.setAttribute("aria-label", card.key);
    win.showModal();
    win.scrollTop = card.more.scrollTop = 0;
    void win.offsetHeight;
    win.classList.add("is-open");
    let gone;
    const leave = (e) => {
      if (e) e.preventDefault();
      if (gone) return;
      gone = true;
      win.classList.remove("is-open");
      win.classList.add("is-closing");
      setTimeout(() => {
        win.close();
        win.classList.remove("is-closing");
        set(false);
        card.more.removeAttribute("tabindex");
        copy.replaceWith(card);
        card.btn.focus({ preventScroll: true });
      }, wait("--duration-quick"));
    };
    win.oncancel = leave;
    win.onclick = (e) => { if (e.target === win || e.target === pane || e.target.closest(".ventana-x")) leave(); };
  }
  /* ---- Catálogos: lo que va después de <!-- catalogo --> se ve como tarjetas.
     Plantillas lleva dos tablas, Fase | Plantilla | Para qué y Disciplina | Plantillas, y cada tarjeta
     enseña la hoja de verdad. Guías y Especialidad llevan una, Nombre | Fase | Disciplina | Para qué, y su
     tarjeta lleva una portada dibujada (assets/portadas/, con herramientas/portadas.py). ---- */
  const VIEWS = {};                                                 // lo que se escogió sigue ahí al volver de una página
  const NOUNS = { plantillas: ["plantilla", "plantillas"], guias: ["guía", "guías"], craft: ["recurso", "recursos"] };
  const wall = (craft) => /^(Investigación|Research)$/.test(craft) ? "azul" : /^(Todo el equipo|The whole team)$/.test(craft) ? "ambar" : "rosa";     // la parte del sistema de donde sale
  const cover = (id) => "assets/portadas/" + id.split("/").pop() + ".svg";
  /* Lo que se lee en las tablas, en los dos idiomas */
  const ALL = /^(Todas|Transversal|All|Across phases)$/, ANY = /^(Cualquiera|Any)$/, TODO = /(?:Por escribirse|Still to be written): (.+)$/;
  function placeCatalog(body, page) {
    const mark = [...body.childNodes].find((n) => n.nodeType === 8 && n.data.trim() === "catalogo");
    let tables = mark ? [...body.querySelectorAll(":scope > table")].filter((t) => mark.compareDocumentPosition(t) & 4) : [];
    if (!tables.length) return;
    const single = tables[0].rows[0].cells.length === 4;
    tables = tables.slice(0, single ? 1 : 2);
    const VIEW = VIEWS[page] ||= { mode: "fase", pick: "" }, noun = NOUNS[page] || NOUNS.craft;
    const box = el("div", "catalogo"), bar = box.appendChild(el("div", "cat-barra"));
    const seg = bar.appendChild(el("div", "segmentos")), chips = bar.appendChild(el("div", "filtros"));
    box.insertBefore(el("h2", "solo-lector", txp("Catálogo")), bar);
    const count = box.appendChild(el("p", "cuenta style-body-s"));
    const list = box.appendChild(el("ul")), note = box.appendChild(el("div", "cat-nota"));
    count.setAttribute("role", "status");
    [seg, chips].forEach((x, i) => { x.setAttribute("role", "group"); x.setAttribute("aria-label", txp(["Ordenar por", "Mostrar"][i])); });

    // disciplina: su nombre, sus plantillas y lo que falta por escribir
    const crafts = single ? [...new Set([...tables[0].tBodies[0].rows].map((x) => x.cells[2].textContent.trim()))].map((name) => ({
      name, ids: [...tables[0].tBodies[0].rows].filter((x) => x.cells[2].textContent.trim() === name).map((x) => idOf(x.querySelector("a"))),
    })) : [...tables[1].tBodies[0].rows].map(({ cells: [name, all] }) => ({
      name: name.textContent.split(" (")[0].trim(), ids: [...all.querySelectorAll("a")].map(idOf),
      falta: (TODO.exec(all.textContent.trim()) || [])[1],
    }));
    const craftOf = (id) => (crafts.find((c) => c.ids.includes(id)) || { name: "" }).name;
    const PHASES = ["D1", "D2", "D3", "D4", "D5"], names = Object.fromEntries(["D1 · Descubrir", "D2 · Diseñar", "D3 · Desarrollar", "D4 · Desplegar", "D5 · Demostrar"].map((x) => [x.slice(0, 2), txp(x)]));
    const cards = [...tables[0].tBodies[0].rows].map((row, n) => {
      const [phase, name, what] = single ? [1, 0, 3].map((i) => row.cells[i]) : row.cells, id = idOf(name.querySelector("a")), craft = craftOf(id);
      const text = phase.textContent.trim(), [from, to] = text.match(/D\d/g) || [];
      if (/^D\d · .+$/.test(text)) names[from] = text;
      const phases = ALL.test(text) ? PHASES : !from ? [text] : / (a|to) /.test(text) ? PHASES.slice(PHASES.indexOf(from), PHASES.indexOf(to) + 1) : [from, to].filter(Boolean);
      const li = list.appendChild(el("li", "de-" + wall(craft)));
      const pared = li.appendChild(el("div", "muro", single ? '<div class="portada" aria-hidden="true"></div>' : '<div class="hoja" aria-hidden="true"><div class="hoja-in md"></div></div>'));
      const tag = carry(phase, el("p", "cat-tag style-body-s", esc(ALL.test(text) ? txp("Todas las fases") : ANY.test(text) ? txp("Cualquier fase") : text)));
      li.append(tag, carry(name, el("h3", null, name.innerHTML)), carry(what, el("p", "cat-para style-body-s", what.innerHTML)));
      pared.firstElementChild.inert = true;
      return { li, id, n, phases, craft, tag, tagText: tag.textContent, pared, order: crafts.findIndex((c) => c.name === craft) * 100 + n };
    });

    const groups = () => VIEW.mode === "fase"
      ? [...new Set(cards.flatMap((c) => c.phases))].sort((a, b) => rank(a) - rank(b)).map((p, i) => ({ name: ANY.test(p) ? txp("Cualquier fase") : names[p] || p, test: (c) => c.phases.includes(p), key: "f" + i }))
      : crafts.map((c, i) => ({ name: c.name, test: (x) => x.craft === c.name, key: "d" + i, falta: c.falta }));     // la clave es el lugar, para que el filtro siga puesto al cambiar de idioma
    const first = {}; cards.forEach((c) => c.phases.forEach((p) => first[p] ??= PHASES.includes(p) ? 10 + PHASES.indexOf(p) : c.n < 2 ? c.n : 20 + c.n));
    const rank = (p) => first[p];

    const show = (animate) => {
      const all = groups(), g = all.find((x) => x.key === VIEW.pick), was = new Map();
      if (!g) VIEW.pick = "";
      if (animate && !calm.matches) cards.forEach((c) => { if (!c.li.hidden) was.set(c, c.li.getBoundingClientRect()); });
      [...cards].sort((a, b) => VIEW.mode === "fase" ? a.n - b.n : a.order - b.order).forEach((c) => {
        c.li.hidden = !!g && !g.test(c);
        c.tag.textContent = VIEW.mode === "fase" ? c.tagText : c.craft;
        list.appendChild(c.li);
      });
      [...seg.children].forEach((b) => b.setAttribute("aria-pressed", b.dataset.modo === VIEW.mode));
      [...chips.children].forEach((b) => b.setAttribute("aria-pressed", b.dataset.uso === VIEW.pick));
      const n = cards.filter((c) => !c.li.hidden).length;
      count.textContent = n + " " + txp(noun[n === 1 ? 0 : 1]);
      count.hidden = !n;
      note.innerHTML = g && g.falta ? '<p class="style-body-m-semibold">' + txp("Por escribirse: {}", esc(g.falta)) + '</p><p class="style-body-m">' + txp("Si este es tu oficio y quieres escribirla, búscame.") + "</p>" + contact(txp("Quiero contribuir: {} de {}", txp(noun[1]), g.name)) : "";
      if (!was.size && !animate) return;
      cards.forEach((c) => {                                       // cada tarjeta viaja de donde estaba a donde queda
        if (c.li.hidden || calm.matches) return;
        const a = was.get(c), b = c.li.getBoundingClientRect();
        if (b.top > innerHeight * 1.5 || b.bottom < 0) return;
        const from = a && Math.abs(a.top - b.top) < innerHeight * 1.5 ? { transform: "translate(" + (a.left - b.left) + "px," + (a.top - b.top) + "px)" } : { opacity: 0, transform: "scale(.97)" };
        c.li.getAnimations().forEach((x) => x.cancel());
        c.li.animate([from, { opacity: 1, transform: "none" }], { duration: 400, easing: "cubic-bezier(.22, 1, .36, 1)" });
      });
    };
    const fill = () => {
      chips.innerHTML = "";
      [{ name: txp("Todas"), key: "", test: () => true }, ...groups()].forEach((g) => {
        const b = chips.appendChild(el("button", "style-body-s-semibold", esc(g.name) + " <span>" + cards.filter(g.test).length + "</span>"));
        b.type = "button";
        b.dataset.uso = g.key;
        b.addEventListener("click", () => { VIEW.pick = g.key; show(true); up(); });
      });
    };
    const up = () => { const y = box.getBoundingClientRect().top; if (y < 0) scrollBy(0, y - $(".topbar").offsetHeight - $("#crumbbar").offsetHeight); };   // con la barra fija arriba, el filtro enseña desde la primera
    [["fase", "Por fase"], ["disciplina", "Por disciplina"]].forEach(([mode, name]) => {
      const b = seg.appendChild(el("button", "style-body-s-semibold", txp(name)));
      b.type = "button";
      b.dataset.modo = mode;
      b.addEventListener("click", () => { if (VIEW.mode === mode) return; VIEW.mode = mode; VIEW.pick = ""; fill(); show(true); up(); });
    });
    fill();
    show(false);

    // la hoja se dibuja al acercarse; es la plantilla de verdad, en chico
    const draw = async (c) => {
      if (single) {
        const box = c.pared.firstElementChild;
        try { box.innerHTML = await getGraphic(cover(c.id)); } catch (e) { return; }      // sin portada queda la pared
        return box.classList.add("lista");
      }
      const sheet = c.pared.querySelector(".hoja");
      size?.observe(sheet);
      try {
        const tpl = await fillSheet(sheet, c.id);
        if (tpl) {
          const b = c.pared.appendChild(el("button", "cat-copiar", iconSwap("ph-copy", "ph-check")));
          b.type = "button";
          const name = nameOf(BY_ID[c.id]), label = txp("Copiar plantilla"), done = txp("Copiada. Pégala en tu documento");
          b.title = label;
          b.setAttribute("aria-label", label + ": " + name);
          let back;
          b.addEventListener("click", async () => {
            clearTimeout(back);
            try { await copyTemplate(tpl); b.firstElementChild.dataset.state = "b"; b.title = done; count.hidden = false; count.textContent = name + ". " + done; }
            catch (e) { count.textContent = txp("Tu navegador no dejó copiar"); }
            back = setTimeout(() => { b.firstElementChild.dataset.state = "a"; b.title = label; show(false); }, 3500);
          });
        }
      } catch (e) { sheet.firstElementChild.innerHTML = '<p class="hoja-titulo">' + esc(nameOf(BY_ID[c.id])) + "</p>"; }
      sheet.classList.add("lista");
    };
    const near = new IntersectionObserver((l) => l.forEach((x) => { if (x.isIntersecting) { near.unobserve(x.target); draw(cards.find((c) => c.li === x.target)); } }), { rootMargin: "500px" });
    cards.forEach((c) => near.observe(c.li));

    const last = tables[tables.length - 1];
    for (let n = mark; n;) { const next = n.nextSibling, end = n === last; if (n !== mark) n.remove(); if (end) break; n = next; }
    mark.after(box);
  }
  /* La hoja de una plantilla, en chico: la plantilla de verdad o, si la página es una guía, su gráfico */
  const size = window.ResizeObserver && new ResizeObserver((l) => l.forEach((x) => x.target.style.setProperty("--s", x.contentRect.width / 560)));
  async function fillSheet(sheet, id) {
    const page = sheet.firstElementChild;
    const res = await get(fileOf(id)), md = await res.text(), tpl = templateOf(md);
    if (!res.ok) throw res.status;
    const art = !tpl && /\((assets\/graficos\/[^)]+)\)/.exec(md);
    if (art) { page.innerHTML = await getGraphic(art[1]); page.classList.add("con-grafico"); return tpl; }
    page.innerHTML = renderMarkdown(tpl ? tpl.rich ? tpl.text.replace(/^# .+\n+/, "") : tpl.text.replace(/<(?!!--)/g, "&lt;") : md);     // ahí <esto> es un hueco por llenar, no HTML: <title> se comía la hoja
    [...page.children].slice(16).forEach((n) => n.remove());
    localize(page);
    page.prepend(el("p", "hoja-titulo", esc(nameOf(BY_ID[id]))));
    applyType(page, id);
    postProcess(page);
    page.querySelectorAll("[tabindex], [id]").forEach((n) => { n.removeAttribute("tabindex"); n.removeAttribute("id"); });
    return tpl;
  }
  const carry = (from, to) => { Object.assign(to.dataset, from.dataset); return to; };   // lo que venga anotado en la celda pasa a la ficha

  function postProcess(container) {
    // casillas: se anuncian con el texto de su línea
    container.querySelectorAll("li > input[type=checkbox]").forEach((c) => c.setAttribute("aria-label", c.parentElement.textContent.trim().slice(0, 120)));
    // enlaces externos → nueva pestaña
    container.querySelectorAll("a[href]").forEach((a) => {
      const href = a.getAttribute("href");
      if (/^https?:\/\//i.test(href)) {
        a.target = "_blank";
        a.rel = "noopener noreferrer";
      }
    });
    // tablas: se desplazan dentro de su caja, no la página
    container.querySelectorAll("table").forEach((t) => {
      const box = el("div", "table-wrap");
      const cols = t.rows[0] ? t.rows[0].cells.length : 1;
      t.style.setProperty("--cols", cols);
      box.classList.toggle("dense", cols >= 6);
      if (cols === 2 && /^(Campo|Elemento|Field|Item|)$/.test(t.rows[0].cells[0].textContent.trim())) t.classList.add("record");
      if (cols === 2 && t.tBodies[0]?.rows.length && [...t.tBodies[0].rows].every((r) => /^https?:/.test(r.cells[0].querySelector("a")?.getAttribute("href") || ""))) t.classList.add("nombres");   // gente y su enlace: el nombre va completo
      const es = READ && t.rows[0] ? [...t.rows[0].cells].findIndex((c) => /^in Spanish$/i.test(c.textContent.trim())) : -1;
      if (es >= 0) [...t.tBodies[0].rows].forEach((r) => { r.cells[es].lang = "es"; });   // para que un lector de pantalla los diga en español
      t.replaceWith(box);
      box.appendChild(t);
    });
    // bloques mermaid: <pre><code class="language-mermaid">
    container.querySelectorAll("pre code.language-mermaid").forEach((code) => {
      const div = el("div", "mermaid");
      div.textContent = code.textContent;
      code.closest("pre").replaceWith(div);
    });
    return drawDiagrams(container.querySelectorAll(".mermaid"));
  }

  /* ---- Gráficos: el SVG se inserta en la página para que siga al tema y a la tipografía ---- */
  const graphics = {};
  const getGraphic = (src) => graphics[src] ||= get(src).then((r) => r.ok ? r.text() : Promise.reject(r.status))
    .catch((e) => { delete graphics[src]; throw e; });
  async function placeGraphics(body) {
    await Promise.all([...body.querySelectorAll('img[src*="assets/graficos/"]')].map(async (img) => {
      const src = img.getAttribute("src");
      try {
        const both = await Promise.all([getGraphic(src), getGraphic(src.replace(".svg", "-vertical.svg"))]);
        const fig = el("figure", "grafico " + (img.dataset.clase || ""));
        fig.setAttribute("role", "img");
        fig.setAttribute("aria-label", img.alt);
        fig.innerHTML = both.join("");
        fig.lastElementChild.classList.add("vertical");
        (img.closest("p") || img).replaceWith(fig);
      } catch (e) { console.error("No se pudo cargar un gráfico", src, e); }   // queda el texto alternativo
    }));
  }

  /* ---- Lo que no cabe a lo ancho se desvanece en el borde y se puede recorrer con el teclado ---- */
  function markOverflow() {
    document.querySelectorAll(".table-wrap, .mermaid, .grafico, .md pre").forEach((box) => {
      const extra = box.scrollWidth - box.clientWidth;
      const named = box.matches(".grafico");                   // el gráfico ya trae su descripción
      if (extra > 1) {
        box.tabIndex = 0;                                     // se recorre con el teclado, y el lector dice qué es
        if (!named) {
          box.setAttribute("role", "group");
          box.setAttribute("aria-label", txp(box.matches("pre") ? "Código que se desplaza hacia los lados" : box.matches(".table-wrap") ? "Tabla que se desplaza hacia los lados" : "Diagrama que se desplaza hacia los lados"));
        }
        if (!box.onscroll) box.onscroll = markOverflow;
      } else (named ? ["tabindex"] : ["tabindex", "role", "aria-label"]).forEach((a) => box.removeAttribute(a));
      box.classList.toggle("more", extra - box.scrollLeft > 4);
    });
  }

  /* ---- Diagramas: Mermaid pesa 3 MB y solo se pide si la página trae uno.
     Mide el texto, así que necesita la fuente ya cargada ---- */
  let mermaidLib;
  const loadMermaid = () => mermaidLib ||= new Promise((ok, fail) => {
    const tag = el("script");
    tag.src = "https://cdn.jsdelivr.net/npm/mermaid@10.9.8/dist/mermaid.min.js";
    tag.onload = ok;
    tag.onerror = () => { mermaidLib = null; fail(new Error("sin conexión")); };
    document.head.appendChild(tag);
  });
  async function drawDiagrams(nodes) {
    if (!nodes.length) return;
    const probe = document.body.appendChild(el("span", "style-body-s", "Aa"));
    const { fontFamily, fontSize } = getComputedStyle(probe);
    probe.remove();
    try {
      await Promise.all([loadMermaid(), document.fonts.load(fontSize + " " + fontFamily)]);
      window.mermaid.initialize({
        startOnLoad: false, theme: "base", securityLevel: "strict",
        themeVariables: { fontFamily, fontSize },
        flowchart: { useMaxWidth: false, padding: 22 },
      });
      await window.mermaid.run({ nodes });
      markOverflow();
    } catch (e) {
      console.error("No se pudo dibujar un diagrama", e);
      nodes.forEach((n) => { if (!n.dataset.processed) n.replaceWith(el("p", "none style-body-s", txp("El diagrama no cargó. Vuelve a abrir la página con conexión."))); });
    }
  }

  /* ---- En esta página ---- */
  /* La barra de la ruta se queda fija. Sobre una pared toma su color, y lo suelta justo donde la pared termina */
  function paintBar() {
    const bar = $("#crumbbar"), wall = $("#content .cartel"), r = bar.getBoundingClientRect();
    const left = wall ? Math.max(0, Math.min(r.height, wall.getBoundingClientRect().bottom - r.top)) : 0;
    bar.style.setProperty("--corte", left + "px");
    bar.classList.toggle("en-pared", left > r.height / 2);
    bar.classList.toggle("suelta", scrollY > 8 && !left);
  }
  let tocItems = [], wallEye;
  /* La pared llega a la orilla de la hoja y el índice empieza debajo de ella */
  function wallHeight() {
    const wall = $("#content .cartel"), app = $("#app");
    wallEye?.disconnect();
    const set = () => app.style.setProperty("--pared", (wall ? Math.round(wall.getBoundingClientRect().bottom - $(".main").getBoundingClientRect().top) + "px" : "var(--barra)"));
    set();
    if (wall && window.ResizeObserver) (wallEye = new ResizeObserver(set)).observe(wall);
  }
  function buildToc(body) {
    const toc = $("#toc");
    toc.innerHTML = "";
    const heads = body ? [...body.querySelectorAll(":scope > h2, :scope > .sheet > h2")] : [];
    tocItems = heads.length < 2 ? [] : heads.map((h) => {
      const b = el("button", "style-body-s", esc(h.textContent));
      b.type = "button";
      b.addEventListener("click", () => {
        h.tabIndex = -1;
        h.focus({ preventScroll: true });
        h.scrollIntoView({ behavior: calm.matches ? "auto" : "smooth" });      // solo aquí: el resto del scroll es el del navegador
      });
      return { h, b };
    });
    if (!tocItems.length) return;
    toc.appendChild(el("h2", "style-overline", txt("En esta página")));
    const list = toc.appendChild(el("div", "toc-list"));
    tocItems.forEach((t) => list.appendChild(t.b));
    list.appendChild(el("span", "toc-mark"));
    markToc();
  }
  function markToc() {
    if (!tocItems.length) return;
    let on = tocItems.filter((t) => t.h.getBoundingClientRect().top < 180).pop() || tocItems[0];
    if (innerHeight + scrollY >= document.documentElement.scrollHeight - 2 && scrollY > 0) on = tocItems[tocItems.length - 1];
    tocItems.forEach((t) => t === on ? t.b.setAttribute("aria-current", "true") : t.b.removeAttribute("aria-current"));
    const bar = $(".toc-mark");
    bar.style.transform = "translateY(" + on.b.offsetTop + "px) scaleY(" + on.b.offsetHeight / 100 + ")";
    if (!bar.classList.contains("ready")) requestAnimationFrame(() => bar.classList.add("ready"));   // la primera vez aparece en su lugar
  }

  /* ---- Render de página ----
     La página anterior se queda a la vista hasta que la nueva está lista. */
  let currentReq = 0, busy = false;
  async function render(id, first) {
    const node = BY_ID[id];
    const reqId = ++currentReq;
    const main = $("#content");

    const { sec } = here();
    if (sec && !pending && !(history.state && history.state.y)) pending = { id, slug: (W.secciones || {})[sec] || sec };
    if (node && node.va) {                       // el recurso vive en una sección de otra página
      pending = { id: node.va[0], text: EN && hasEn(node.va[0]) && X.secciones[id] || node.va[1] };
      return location.replace(url(node.va[0]));
    }
    busy = true;
    const y = history.state && history.state.y || 0;       // al volver atrás, donde se quedó
    markActive(id);
    main.setAttribute("aria-busy", "true");

    const finish = (content, body, drawn) => {
      markMenu(node ? id : HOME === id ? id : "");
      $("#crumbbar .split")?.remove();
      buildCrumbs(id);
      document.title = (node ? (id === HOME ? "" : tabName(node) + " · ") : txt("Página no encontrada") + " · ") + txt(W.title);
      if (EN && !READ && node) main.lang = "es"; else main.removeAttribute("lang");
      paintLang(id);
      paintHead(id);
      main.replaceChildren(...content);
      main.removeAttribute("aria-busy");
      buildToc(body);
      wallHeight();
      markOverflow();
      busy = false;
      paintBar();
      if (body && goToHeading(body, drawn)) return;
      window.scrollTo(0, y);
      if (y) Promise.resolve(drawn).then(() => { if (reqId === currentReq) window.scrollTo(0, y); });
      const h1 = main.querySelector("h1");
      if (h1 && !first) { h1.tabIndex = -1; h1.focus({ preventScroll: true }); }        // el lector de pantalla anuncia la página nueva
    };
    const message = (title, text, tail) => {
      const box = el("div", null, placeholder(title, text) + (tail || ""));
      finish(box.childNodes);
      return box;
    };

    READ = EN && hasEn(id);
    if (!node) return message(txt("Página no encontrada"), txt("No hay nada en {}. Búscala arriba o empieza por el {}.", "<code>" + esc(SITE ? location.pathname : "#/" + id) + "</code>", '<a href="' + url("sistema") + '">' + txt("Panorama") + "</a>"));

    let md, status = 0;
    try {
      const res = await get(fileOf(id, node.portada ? ".html" : ".md"), SITE ? {} : { cache: "no-cache" });
      status = res.status;
      if (res.ok) md = await res.text();
    } catch (e) { /* sin conexión */ }
    if (reqId !== currentReq) return;                      // ya se pidió otra página

    if (!md || !md.trim()) {
      if (md !== undefined || status === 404) return message(esc(nameOf(node)), txt("Esta página está por escribirse."), buildPageNav(id) + footer(node));
      message(txt("No se pudo cargar la página"), txt("Revisa tu conexión.") + ' <button class="retry style-body-m-semibold" type="button">' + txt("Volver a intentar") + "</button>");
      return main.querySelector(".retry").addEventListener("click", () => render(id));
    }

    if (node.portada) {
      const land = el("div", "land", dated(md));
      localize(land);
      await placeGraphics(land);
      if (reqId !== currentReq) return;
      finish([land]);
      return wireLanding(land);
    }

    const body = el("div", "md", renderMarkdown(md));
    localize(body);
    await placeGraphics(body);
    if (reqId !== currentReq) return;
    const page = el("div", "page");
    page.appendChild(body);
    body.querySelectorAll("[data-contacto]").forEach((n) => { n.outerHTML = contact(txt(W.title)); });
    page.insertAdjacentHTML("beforeend", (MENU[id] ? buildPageNav(id) : "") + footer(node));
    if (id.startsWith("plantillas/")) wrapTemplate(body);
    wrapMessage(body, md);
    placeCards(body);
    placeCatalog(body, id);
    placePeople(body);
    applyType(body, id);
    cartel(body, id);
    placeInvite(body, node);
    if (EN && !READ) (body.querySelector(":scope > .cartel, :scope > h1") || body.firstChild).after(Object.assign(el("p", "aviso-idioma style-body-s", txt("Esta página todavía está en español. En inglés ya están {}.", X.paginas.filter((p) => BY_ID[p] && p !== HOME && !X.paginas.some((q) => p.startsWith(q + "/"))).map((p) => '<a href="' + url(p) + '">' + esc(soloName(p)) + "</a>").join(", "))), { lang: "en" }));
    main.replaceChildren(page);                            // los diagramas se miden ya dentro del documento
    finish([page], body, postProcess(body));
    $("#crumbbar").appendChild(splitButton(node, md, id.startsWith("plantillas/") ? templateOf(md) : null));
    reveal(page, PAGE, scrollY);
  }

  /* ---- Portada: botones que bajan a una sección, plantillas que se ven y se copian, y los testimonios, que no salen mientras estén pendientes ---- */
  function wireLanding(land) {
    land.querySelectorAll("[data-muestra]").forEach((s) => { if (/Testimonio pendiente|Testimonial pending/.test(s.textContent)) s.remove(); });
    land.querySelectorAll('a[href^="http"]').forEach((a) => { a.target = "_blank"; a.rel = "noopener noreferrer"; });
    land.querySelectorAll("[data-ir]").forEach((b) => b.addEventListener("click", () => {
      const to = land.querySelector("#" + b.dataset.ir), h = to.querySelector("h2");
      h.tabIndex = -1;
      h.focus({ preventScroll: true });
      to.scrollIntoView();
    }));

    scrollScenes(land);
    const p = pending;
    pending = null;
    if (p?.spot) toSpot(land, p.spot);                     // viene del botón de idioma: a la misma altura
    reveal(land, LAND, scrollY);
    collage(land.querySelector(".collage"));
    /* El nombre entra a la barra cuando el grande ya se fue con el scroll, y se guarda cuando regresa */
    const title = land.querySelector("h1"), bar = $(".topbar").offsetHeight + 12;
    if (window.IntersectionObserver) new IntersectionObserver((l) => { if (land.isConnected) $("#app").classList.toggle("sin-nombre", l[l.length - 1].isIntersecting); }, { rootMargin: -bar + "px 0px 0px" }).observe(title);
    else $("#app").classList.remove("sin-nombre");
  }

  /* En qué parte de la portada está quien lee: el bloque y qué tanto lleva de él. Los dos idiomas tienen los mismos bloques */
  const spotsOf = (land) => [...land.querySelectorAll(":scope > section, .como-inicio, .paso")];
  function spotOf(land) {
    const top = $(".topbar").offsetHeight, boxes = spotsOf(land).map((n) => n.getBoundingClientRect()), i = boxes.findLastIndex((r) => r.top <= top + 1);
    return i < 0 ? null : [i, (top - boxes[i].top) / boxes[i].height];
  }
  function toSpot(land, [i, part]) {
    const n = spotsOf(land)[i];
    if (!n) return;
    const go = () => { const r = n.getBoundingClientRect(); window.scrollTo(0, scrollY + r.top + r.height * part - $(".topbar").offsetHeight); };
    go();
    const y = scrollY;
    getGraphic(land.querySelector(".cierre").dataset.grafico).then(() => { if (scrollY === y) go(); }, () => {});      // el dibujo del cierre llega después y empuja lo de abajo
  }

  /* ---- Leer con el scroll ----
     Las palabras esperan en gris y se oscurecen una por una. Lo pintan los resaltados del
     navegador (CSS.highlights) y el texto de la página no se toca: ni el lector de pantalla
     ni el editor lo notan. Donde no existen, el texto se ve completo desde el principio.
     Safari no pinta el texto suelto que va junto a un bloque: en ese caso va dentro de un <span>. ---- */
  const SHADES = 6, SOFT = 5;                               // tonos entre el gris y el color final, y cuántas palabras van cambiando a la vez
  const clamp = (n) => Math.max(0, Math.min(1, n)), ease = (n) => n * n * (3 - 2 * n);
  const inks = window.Highlight && CSS.highlights ? Array.from({ length: SHADES }, (_, i) => { const h = new Highlight(); CSS.highlights.set("leo-" + i, h); return h; }) : null;
  function wordsOf(nodes) {
    const out = [];
    nodes.forEach((root) => {
      const walk = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
      for (let n; (n = walk.nextNode());) for (const m of n.data.matchAll(/\S+/g)) out.push({ at: SHADES, r: new StaticRange({ startContainer: n, startOffset: m.index, endContainer: n, endOffset: m.index + m[0].length }) });
    });
    return out;
  }
  function ink(words, p) {                                  // p: qué tanto va leído, de 0 a 1
    const front = p * (words.length + SOFT);
    words.forEach((w, i) => {
      const at = Math.round(clamp((front - i) / SOFT) * SHADES);
      if (at === w.at) return;
      if (w.at < SHADES) inks[w.at].delete(w.r);
      if (at < SHADES) inks[at].add(w.r);
      w.at = at;
    });
  }

  /* ---- La portada y el scroll ----
     El scroll es el del navegador; esto solo lee dónde va.
     1. ¿Te suena?: cada fila se recorre de lado, una hacia un lado y la siguiente hacia el otro.
     2. Cómo funciona: cada paso se queda fijo al centro mientras se lee, y al terminar sigue la
        página. A la derecha hay tres paredes. La de quien lleva el paso se abre y ahí se queda la
        comanda, que pasa de una a otra y se llena con lo que cada una le escribe. Al final las
        paredes se van una por una, y una hoja da la vuelta entre las tres piezas conforme se leen.
     3. Recursos: el muro está fijo y la sección es la ventana por donde se ve. ---- */
  // dónde empieza cada pared y la comanda, en % del escenario. Todo entra por la derecha, y la comanda siempre avanza hacia allá
  const TURNS = { inicio: [100, 118, 136, 8], pedido: [100, 118, 136, 8], cabeza: [0, 64, 82, 18], tripa: [0, 18, 82, 36], corazon: [0, 18, 36, 54] };
  const PACE = 14;                                          // píxeles de scroll por palabra
  let leaveScenes = null;                                   // apaga la portada anterior: los resaltados son de toda la página, y si se limpian tarde borran los de la nueva
  function scrollScenes(land) {
    leaveScenes?.();
    const rows = [...land.querySelectorAll(".fila-t")], stage = land.querySelector(".escena"), wallbox = land.querySelector(".collage"), sec = wallbox.parentElement;
    const lines = [...stage.querySelectorAll("li")], sheet = stage.querySelector(".cierre"), bar = $(".topbar");
    const wide = matchMedia("(min-width: 1100px)");
    // un paso: su caja, lo que se lee y cuánto scroll dura cada tramo. El último lee también las tres piezas, y al final la hoja regresa
    const stops = [land.querySelector(".como-inicio"), ...land.querySelectorAll(".paso")].map((n) => {
      const box = n.firstElementChild, leg = (nodes, min) => { const words = wordsOf(nodes); return { nodes, words, len: Math.max(min, words.length * PACE) }; };
      const legs = [leg([...box.querySelectorAll(":scope > .style-body-l")], 320), ...[...box.querySelectorAll(".piezas > div")].map((d) => leg([d], 280))];
      if (legs.length > 1) legs.push(leg([], 320));
      return { n, box, legs, turn: TURNS[n.dataset.lleva || "inicio"], wait: 0 };
    });
    const end = stops[stops.length - 1];
    // las filas siempre llegan a las dos orillas: si la pantalla es más ancha que la fila, sus papelitos se repiten
    const own = rows.map((row) => [...row.children]);
    const fill = () => rows.forEach((row, i) => {
      while (row.children.length > own[i].length) row.lastChild.remove();
      for (let k = 0; !calm.matches && k < 40 && row.scrollWidth < row.parentElement.clientWidth * 1.32; k++) row.appendChild(own[i][k % own[i].length].cloneNode(true)).setAttribute("aria-hidden", "true");
    });
    getGraphic(sheet.dataset.grafico).then((svg) => { sheet.innerHTML = svg; }, () => {});
    const reads = () => inks && !calm.matches && !document.documentElement.classList.contains("ed-activo");      // con el editor prendido el texto va completo
    const pins = () => wide.matches && reads();
    const measure = () => stops.forEach((s) => {
      s.wait = pins() ? s.legs.reduce((a, l) => a + l.len, 60) : 0;
      s.n.style.setProperty("--espera", s.wait + "px");
    });
    let last = -1;
    const draw = () => {
      if (!live || !land.isConnected) return stop();
      const vh = innerHeight, top = bar.offsetHeight, still = calm.matches;
      if (!still) rows.forEach((row, i) => {
        const r = row.parentElement.getBoundingClientRect();
        if (r.bottom < 0 || r.top > vh) return;
        const p = clamp((vh - r.top) / (vh + r.height)), extra = row.scrollWidth - r.width, way = Math.min(extra, Math.max(420, r.width * .28));
        row.style.transform = "translate3d(" + (way * (i % 2 ? p - .5 : .5 - p) - extra / 2) + "px, 0, 0)";
      });
      const s = stage.getBoundingClientRect(), near = s.top < vh && s.bottom > 0;
      if (wide.matches && near) {
        stops.forEach((x) => { x.gone = top - x.n.getBoundingClientRect().top; });          // cuánto lleva fijo
        let i = 0;
        while (i < stops.length - 1 && stops[i + 1].gone >= -.5) i++;
        const a = stops[i], b = stops[i + 1] || a, away = clamp((a.gone - a.wait) / a.box.offsetHeight);           // de este paso al siguiente
        const out = b === end;
        let t = a === end ? 1 : clamp((away - .3) / .4), x, r = [100, 100, 100], c;
        t = still ? Math.round(t) : ease(t);
        if (out) {                                                                         // la salida: azul, ámbar y rosa, cada una a su tiempo
          const from = stops[stops.length - 2].turn, right = [from[1], from[2], 100], go = a === end ? 1 : clamp((away - .1) / .8);
          const e = right.map((_, k) => still ? Math.round(go) : ease(clamp((go - k * .2) / .6)));
          x = e.map((q, k) => from[k] - right[k] * q);
          r = e.map((q, k) => right[k] * (1 - q));
          c = from[3] - right[0] * e[0];
          t = go;
        } else { x = [0, 1, 2].map((k) => a.turn[k] + (b.turn[k] - a.turn[k]) * t); c = a.turn[3] + (b.turn[3] - a.turn[3]) * t; }
        x.forEach((v, k) => { stage.style.setProperty("--x" + k, v.toFixed(3)); stage.style.setProperty("--r" + k, r[k].toFixed(3)); });
        stage.style.setProperty("--cx", c.toFixed(3));
        stage.classList.toggle("cierra", out && t > 0);
        const now = t > .5 && a !== end ? i + 1 : i;
        if (now !== last) {
          last = now;
          lines.forEach((l, k) => l.classList.toggle("escrita", k < now));
          sheet.classList.toggle("va", now === stops.length - 1);
        }
      } else if (!wide.matches && s.top < vh * .6) sheet.classList.add("va");
      if (reads()) stops.forEach((x) => {
        let gone = x.gone || 0;
        x.legs.forEach((l, k) => {
          if (!l.words.length) return;
          let p = 1;
          if (wide.matches) { p = clamp(gone / l.len); gone -= l.len; }
          else if (!k) { const u = l.nodes[0].getBoundingClientRect().top, d = l.nodes[l.nodes.length - 1].getBoundingClientRect().bottom; p = clamp((vh * .8 - u) / (d - u + vh * .3)); }       // en el celular no se detiene: se lee al pasar
          if (p !== l.p) ink(l.words, l.p = p);
        });
      });
      else stops.forEach((x) => x.legs.forEach((l) => { if (inks && l.p !== 1) ink(l.words, l.p = 1); }));
      // la hoja que da la vuelta: un tercio con cada pieza
      if (near) {
        let v = 0;
        if (pins()) { let gone = end.gone - end.legs[0].len - end.legs[1].len; end.legs.slice(2).forEach((l) => { v += ease(clamp(gone / l.len)) / 3; gone -= l.len; }); }
        else if (!wide.matches) v = clamp((vh * .55 - s.top) / (vh * .5));
        if (!still) sheet.style.setProperty("--v", (v * 100).toFixed(2) + "%");
      }
      const r = sec.getBoundingClientRect();
      if (!still && r.top < vh && r.bottom > 0) wallbox.style.setProperty("--p", ((vh - r.top) / (vh + r.height) - .5).toFixed(4));
    };
    const size = () => { fill(); measure(); draw(); };
    let live = true;
    const stop = leaveScenes = () => { if (!live) return; live = false; removeEventListener("scroll", draw); removeEventListener("resize", size); inks?.forEach((h) => h.clear()); };
    addEventListener("scroll", draw, { passive: true });
    addEventListener("resize", size);
    document.fonts.ready.then(size);
    size();
  }

  /* El muro de recursos: plantillas de verdad y las portadas de Guías y Especialidad. Se dibuja al acercarse */
  const WALL = ["plantillas/la-mesa", "guias/rice", "plantillas/prd", "craft/tecnicas-analisis", "plantillas/opportunity-solution-tree", "guias/auditar-a-un-agente",
    "guias/ost-paso-a-paso", "plantillas/initiative-spec", "craft/workflows-de-diseno", "plantillas/impact-report", "guias/design-critique", "plantillas/release-checklist",
    "plantillas/research-brief", "guias/cadena-release", "plantillas/product-design-brief", "guias/design-review", "plantillas/rfc", "guias/analisis-ciegas",
    "craft/ui-motion-microcopy", "plantillas/post-mortem", "guias/anti-bias", "plantillas/reporte-de-hallazgos", "guias/design-debt-review", "plantillas/adr",
    "plantillas/design-review-deck", "guias/matriz-metodo", "plantillas/notas-de-sesion", "guias/sesion-research", "plantillas/plan-de-investigacion", "craft/catalogo-metodos"];
  const TONES = { "tecnicas-analisis": "azul", "analisis-ciegas": "azul", "anti-bias": "azul", "matriz-metodo": "azul", "sesion-research": "azul", "catalogo-metodos": "azul", "auditar-a-un-agente": "ambar", "explicar-una-decision": "ambar", "cadena-release": "ambar" };   // el mismo color que en su catálogo
  function collage(box) {
    const cols = Array.from({ length: 6 }, () => box.appendChild(el("div", "col")));
    const items = WALL.filter((id) => BY_ID[id]).map((id, i) => {
      const a = cols[i % 6].appendChild(el("a", "pieza p-" + (TONES[id.split("/").pop()] || "rosa"), (id.startsWith("plantillas/") ? '<span class="hoja"><span class="hoja-in md"></span></span>' : '<span class="portada"></span>') + '<span class="pieza-n style-label-m">' + esc(nameOf(BY_ID[id])) + "</span>"));
      a.href = url(id);
      a.tabIndex = -1;                                              // los tres enlaces del letrero llevan a lo mismo con el teclado
      return { a, id };
    });
    const fill = () => items.forEach(async ({ a, id }) => {
      const face = a.firstElementChild;
      try {
        if (face.matches(".portada")) face.innerHTML = await getGraphic(cover(id));
        else { size?.observe(face); await fillSheet(face, id); face.querySelectorAll("a").forEach((l) => l.replaceWith(...l.childNodes)); }
      } catch (e) { return; }
      face.classList.add("lista");
    });
    if (!window.IntersectionObserver) return fill();
    const eye = new IntersectionObserver((l) => { if (l.some((x) => x.isIntersecting)) { eye.disconnect(); fill(); } }, { rootMargin: "1200px 0px" });
    eye.observe(box.parentElement);
  }

  /* ---- Entradas: lo que queda más abajo de la pantalla aparece al llegar a él, una vez por visita a
     la página. No corre con «reducir movimiento», al volver atrás ni mientras se edita. ---- */
  function reveal(root, sel, y) {
    if (calm.matches || y || !window.IntersectionObserver || document.querySelector(".ed-editar[aria-pressed=true]")) return;
    const land = root.matches(".land");
    root.classList.add("entra");
    setTimeout(() => root.classList.remove("entra"), 2400);
    const parts = [...root.querySelectorAll(sel)].filter((n) => n.getBoundingClientRect().top > innerHeight * .95);
    const seenBy = (n) => n.matches(".pared") ? n.parentElement : n;   // una pared recortada del todo no se detecta: se mira su fila
    const show = (n) => { n.classList.remove("por-ver"); setTimeout(() => { n.classList.remove("ver"); n.style.removeProperty("--i"); }, 1800); };
    const eye = new IntersectionObserver((list) => list.forEach((x) => { if (x.isIntersecting || x.boundingClientRect.top < 0) { eye.unobserve(x.target); parts.forEach((n) => { if (seenBy(n) === x.target) show(n); }); } }), { rootMargin: land ? "0px 0px -16% 0px" : "0px 0px -6% 0px" });
    const steps = new Map();                                       // los hermanos entran uno tras otro
    parts.forEach((n) => {
      const k = steps.get(n.parentElement) || 0;
      steps.set(n.parentElement, k + 1);
      if (land && n.matches("li, .pared, p, dl > div, figure") && innerWidth >= 900) n.style.setProperty("--i", Math.min(k, 4));
      n.classList.add("ver", "por-ver");
      eye.observe(seenBy(n));
    });
    const end = () => { if (innerHeight + scrollY >= document.documentElement.scrollHeight - 4) parts.forEach(show); };   // al fondo ya no hay a dónde bajar
    addEventListener("scroll", end, { passive: true });
    root.addEventListener("focusin", (e) => { const n = e.target.closest(".por-ver"); if (n) show(n); });
  }
  const LAND = "section:not(.e-hero, .recursos) :is(h2, .l-two > p, .l-lead, .pared, .fijo > :not(.enlaces), .platillos > li, .l-roles > li, .equipo-t > p, .l-team, .l-quotes > *, .l-faq > div, .l-pair > div, .l-acts)";
  const PAGE = ".md > :is(h2, h3, p, ul, ol, blockquote, .table-wrap, .grafico, .mermaid, .sheet, pre), .fichas li, .catalogo > ul > li, .persona, .page-nav a";

  /* ---- Pie del sitio, igual en todas las páginas ---- */
  let footWired = false;
  function buildFooter() {
    const { correo, linkedin, github } = W.contacto;
    const col = (title, links) => '<div><h2 class="style-label-m">' + txt(title) + '</h2><ul class="style-body-m">' + links.filter((l) => l[1]).map(([text, href, head]) =>
      '<li><a href="' + esc(/^(https?|mailto):/.test(href) ? href : url(href)) + '"' + (/^http/.test(href) ? ' target="_blank" rel="noopener noreferrer"' : "") + (head ? ' data-encabezado="' + txt(head) + '"' : "") + ">" + txt(text) + "</a></li>").join("") + "</ul></div>";
    const name = '<a href="' + url("acerca") + '">Darío Muñoz</a>', credit = '<a href="https://creativecommons.org/licenses/by/4.0/deed.' + (EN ? "en" : "es") + '" target="_blank" rel="noopener noreferrer">' + txt("dando crédito") + "</a>";
    $("#sitefoot").innerHTML = '<div class="l-wrap"><nav class="cols" aria-label="' + txt("Pie de página") + '">' +
      col("El sistema", [["Panorama", "sistema"], ["Evidencia", "evidencia"], ["Desarrollo", "desarrollo"], ["Disciplinas", "disciplinas"], ["Base compartida", "base-compartida"]]) +
      col("Recursos", [["Para tus agentes", "agentes"], ["Plantillas", "plantillas"], ["Guías de proceso", "guias"], ["Especialidad", "craft"]]) +
      col("El proyecto", [["Acerca", "acerca"], ["Licencia", "acerca", "Licencia"], ["Contribuir", "acerca", "Escríbeme"]]) +
      col("Escríbeme", [[correo, correo && "mailto:" + correo], ["LinkedIn", linkedin], ["GitHub", github]]) +
      '</nav><div class="firma style-body-m"><p>' + txt("Cabeza, Tripa y Corazón, por {}. Úsalo y adáptalo {}.", name, credit) + "</p><p>" + txt("Última actualización: {}", new Date(document.lastModified).toLocaleDateString(EN ? "en-US" : "es-MX", { day: "numeric", month: "long", year: "numeric" })) + "</p></div></div>";      // la fecha del archivo publicado: cambia sola con cada publicación
    if (footWired) return;
    footWired = true;
    $("#sitefoot").addEventListener("click", (e) => {
      const a = e.target.closest("a[href]"), id = a && goal(a)?.id;
      if (!id) return;
      if (a.dataset.encabezado) pending = { id, text: a.dataset.encabezado };
      if (routeOf() === id) { e.preventDefault(); if (!goToHeading($("#content .md"))) window.scrollTo(0, 0); }
    });
  }

  /* ---- Bajo el título: la invitación a completar la página ---- */
  function placeInvite(body, node) {
    if (node.estado === "inactivo") {
      const call = el("div", "invite",
        '<p class="style-body-m-semibold">' + txp("Falta quien lo complete") + '</p><p class="style-body-m">' +
        txp("Si este es tu oficio y quieres escribir lo que falta, búscame.") + "</p>" + contact(txp("Quiero contribuir: {}", nameOf(node))));
      (body.querySelector("h1 + .meta") || body.querySelector("h1")).after(call);
    }
  }

  /* Botón de copiar y, en su flecha, las otras salidas de la página */
  function splitButton(node, md, tpl) {
    const file = root() + fileOf(node.id);
    const ask = encodeURIComponent(txt("Lee {} y ayúdame a usarlo con mi equipo. Empieza por preguntarme lo que necesites saber.", file));
    const clean = outside(md.replace(/<!--[\s\S]*?-->\n?/g, "").replace(/<div data-contacto><\/div>\n?/g, ""));
    const page = txt("Fuente: {}", full(node.id)) + "\n\n" + clean;
    const label = txt(tpl ? "Copiar plantilla" : "Copiar página");

    const box = el("div", "split" + (tpl ? " main-action" : ""));
    const b = box.appendChild(el("button", "copy style-body-s-semibold",
      iconSwap("ph-copy", "ph-check") + '<span class="t-text-swap" aria-live="polite">' + label + "</span>"));
    b.type = "button";
    if (!tpl) b.title = txt("Copia el texto para pegarlo en una IA o en tus notas");
    const icons = b.firstElementChild, text = b.lastElementChild;
    let back;
    const copy = async (work, done) => {
      clearTimeout(back);
      try { await work(); icons.dataset.state = "b"; swapText(text, done); }
      catch (e) { swapText(text, txt("Tu navegador no dejó copiar")); }
      back = setTimeout(() => { icons.dataset.state = "a"; swapText(text, label); }, 3500);
    };
    b.addEventListener("click", () => tpl ? copy(() => copyTemplate(tpl), txt("Copiada. Pégala en tu documento")) : copy(() => navigator.clipboard.writeText(page), txt("Copiada")));

    const more = box.appendChild(el("button", "more-btn", '<i class="ph ph-caret-down" aria-hidden="true"></i>'));
    more.type = "button";
    more.setAttribute("aria-label", txt("Más formas de llevarte esta página"));
    more.setAttribute("aria-expanded", "false");
    const menu = box.appendChild(el("div", "menu t-dropdown"));
    menu.hidden = true;
    const row = (icon, name) => '<i class="ph ' + icon + '" aria-hidden="true"></i>' + name;
    if (tpl) {
      const all = menu.appendChild(el("button", "style-body-s", row("ph-copy", txt("Copiar la página completa"))));
      all.type = "button";
      all.addEventListener("click", () => { toggle(false); copy(() => navigator.clipboard.writeText(page), txt("Página copiada")); });
    }
    [["ph-markdown-logo", "Ver en Markdown", file], ["ph-arrow-square-out", "Abrir en Claude", "https://claude.ai/new?q=" + ask], ["ph-arrow-square-out", "Abrir en ChatGPT", "https://chatgpt.com/?q=" + ask]].forEach(([icon, name, href]) => {
      const a = menu.appendChild(el("a", "style-body-s", row(icon, txt(name))));
      a.href = href; a.target = "_blank"; a.rel = "noopener noreferrer";
      a.addEventListener("click", () => toggle(false));
    });
    const items = [...menu.children];
    let shut;
    const toggle = (open) => {
      clearTimeout(shut);
      if (open) { menu.hidden = false; void menu.offsetHeight; menu.classList.remove("is-closing"); menu.classList.add("is-open"); }
      else if (menu.classList.contains("is-open")) {
        menu.classList.replace("is-open", "is-closing");
        shut = setTimeout(() => { menu.hidden = true; menu.classList.remove("is-closing"); }, wait("--dropdown-close-dur"));
      }
      more.setAttribute("aria-expanded", String(open));
    };
    more.addEventListener("click", () => toggle(more.getAttribute("aria-expanded") !== "true"));
    box.addEventListener("keydown", (e) => {
      if (more.getAttribute("aria-expanded") !== "true") return;
      const at = items.indexOf(document.activeElement);
      if (e.key === "Escape") { toggle(false); more.focus(); }
      else if (e.key === "ArrowDown") { e.preventDefault(); items[(at + 1) % items.length].focus(); }
      else if (e.key === "ArrowUp") { e.preventDefault(); items[(at <= 0 ? items.length : at) - 1].focus(); }
    });
    box.addEventListener("focusout", (e) => { if (e.relatedTarget && !box.contains(e.relatedTarget)) toggle(false); });
    box.shut = () => toggle(false);
    return box;
  }
  document.addEventListener("pointerdown", (e) => document.querySelectorAll(".split").forEach((b) => { if (!b.contains(e.target)) b.shut(); }));

  /* La plantilla va en su propia hoja: lo de afuera explica, lo de adentro se copia */
  function wrapTemplate(body) {
    const marks = [...body.childNodes].filter((n) => n.nodeType === 8 && /^\s*\/?plantilla\s*$/.test(n.data));
    const start = marks[0] || body.querySelector("pre > code.language-markdown")?.parentElement;
    if (!start) return;
    const sheet = el("section", "sheet");
    sheet.setAttribute("aria-label", txp("Plantilla"));
    const inside = [];
    if (marks[0]) { for (let n = start.nextSibling; n && n !== marks[1]; n = n.nextSibling) inside.push(n); }
    else inside.push(start);
    start.before(sheet);
    sheet.append(...inside);
    while (sheet.lastElementChild?.matches("hr")) sheet.lastElementChild.remove();
    while (sheet.firstElementChild?.matches("hr")) sheet.firstElementChild.remove();
    if (sheet.previousElementSibling?.matches("hr")) sheet.previousElementSibling.remove();
    if (sheet.nextElementSibling?.matches("hr")) sheet.nextElementSibling.remove();
  }

  /* Un mensaje para mandarle a alguien: va en su hoja y con su botón. Se copia lo que está entre
     <!-- mensaje --> y <!-- /mensaje -->, como texto. Uno por página */
  function wrapMessage(body, md) {
    const text = (md.match(/<!-- mensaje -->([\s\S]*?)<!-- \/mensaje -->/) || [])[1]?.trim();
    const [start, end] = [...body.childNodes].filter((n) => n.nodeType === 8 && /^\s*\/?mensaje\s*$/.test(n.data));
    if (!text || !end) return;
    const sheet = el("section", "sheet mensaje"), inside = [];
    sheet.setAttribute("aria-label", txp("Mensaje"));
    for (let n = start.nextSibling; n && n !== end; n = n.nextSibling) inside.push(n);
    start.before(sheet);
    const label = txt("Copiar mensaje"), box = el("div", "split main-action");
    const b = box.appendChild(el("button", "copy style-body-s-semibold", iconSwap("ph-copy", "ph-check") + '<span class="t-text-swap" aria-live="polite">' + label + "</span>"));
    b.type = "button";
    box.shut = () => {};
    let back;
    b.addEventListener("click", async () => {
      clearTimeout(back);
      try { await navigator.clipboard.writeText(text + "\n"); b.firstElementChild.dataset.state = "b"; swapText(b.lastElementChild, txt("Copiado. Pégalo donde lo vayas a mandar")); }
      catch (e) { swapText(b.lastElementChild, txt("Tu navegador no dejó copiar")); }
      back = setTimeout(() => { b.firstElementChild.dataset.state = "a"; swapText(b.lastElementChild, label); }, 3500);
    });
    sheet.append(...inside, box);
  }

  /* La zona que se copia va entre <!-- plantilla --> y <!-- /plantilla --> (o el final).
     Si la plantilla es un bloque ```markdown, se copia ese bloque tal cual. */
  function templateOf(md) {
    const zone = md.match(/<!-- plantilla -->([\s\S]*?)(?:<!-- \/plantilla -->|$)/);
    if (zone) {
      const title = (md.match(/^# (.+)$/m) || ["", ""])[1];
      return { rich: true, text: "# " + title + "\n\n" + zone[1].trim().replace(/\n+---\s*$/, "") + "\n" };
    }
    const block = md.match(/```markdown\n([\s\S]*?)\n```/);
    return block && { rich: false, text: block[1] + "\n" };
  }
  async function copyTemplate({ text, rich }) {
    if (!rich || !window.ClipboardItem) return navigator.clipboard.writeText(text);
    text = outside(text);
    const doc = el("div", null, renderMarkdown(text));
    doc.querySelectorAll("table").forEach((t) => { t.border = "1"; });
    doc.querySelectorAll("li > input[type=checkbox]").forEach((c) => c.replaceWith(c.checked ? "☑" : "☐"));   // muchos editores descartan las casillas
    return navigator.clipboard.write([new ClipboardItem({
      "text/plain": new Blob([text], { type: "text/plain" }),
      "text/html": new Blob([doc.innerHTML], { type: "text/html" }),
    })]);
  }

  /* ---- Cambios de ícono y de texto en su lugar (transitions.dev) ---- */
  const iconSwap = (a, b) => '<span class="t-icon-swap" data-state="a" aria-hidden="true"><i class="t-icon ph ' + a + '" data-icon="a"></i><i class="t-icon ph ' + b + '" data-icon="b"></i></span>';
  function swapText(n, next) {
    clearTimeout(n.swap);
    n.classList.add("is-exit");
    n.swap = setTimeout(() => {
      n.textContent = next;
      n.classList.replace("is-exit", "is-enter-start");
      void n.offsetHeight;
      n.classList.remove("is-enter-start");
    }, wait("--text-swap-dur"));
  }

  /* ---- Contacto: los canales viven en manifest.js; el asunto dice de qué página viene ---- */
  function contact(subject) {
    const { correo, linkedin, github } = W.contacto;
    const s = encodeURIComponent(subject);
    const link = (href, icon, text) => '<li><a href="' + esc(href) + '"' + (/^http/.test(href) ? ' target="_blank" rel="noopener noreferrer"' : "") +
      ' class="style-body-s-semibold"><i class="ph ' + icon + '" aria-hidden="true"></i>' + text + "</a></li>";
    return '<ul class="contact">' +
      (correo ? link("mailto:" + correo + "?subject=" + s, "ph-envelope-simple", correo) : "") +
      (linkedin ? link(linkedin, "ph-linkedin-logo", "LinkedIn") : "") +
      (github ? link(github + "?title=" + s, "ph-github-logo", txt("Abre un tema en GitHub")) : "") + "</ul>";
  }
  function footer(node) {
    const mail = "mailto:" + W.contacto.correo + "?subject=" + encodeURIComponent(txt("Cómo nos fue con: {}", nameOf(node)));
    return node.id === "acerca" ? "" :       // ahí ya está el contacto completo
      '<p class="foot style-body-s">' + txt("¿Tu equipo ya probó esto? {}.", '<a href="' + esc(mail) + '">' + txt("Cuéntame cómo les fue") + "</a>") + "</p>";
  }

  function placeholder(title, body) {
    return '<div class="empty-page"><h1 class="style-heading-l">' + title + '</h1><p class="style-body-m">' + body + "</p></div>";
  }

  function esc(s) {
    return String(s).replace(/[&<>"]/g, (c) =>
      ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c])
    );
  }

  /* ---- Búsqueda en todo el contenido ----
     El índice se arma en el navegador la primera vez que alguien usa el buscador:
     no hay paso de construcción ni archivo que se quede viejo. */
  const norm = (t) => t.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();
  const plain = (md) => md
    .replace(/<!--[\s\S]*?-->|<[^>]+>/g, " ")
    .replace(/!?\[([^\]]*)\]\([^)]*\)/g, "$1")
    .replace(/^\s*(\||[-*+]\s(\[[ x]\]\s)?|\d+\.\s|>+)/gm, " ")
    .replace(/:?-{3,}:?/g, " ").replace(/\|/g, " · ").replace(/[*`_]{1,3}(?=\S)|(\S)[*`_]{1,3}/g, "$1")
    .replace(/( · ?)+\s*(?=\n|$)/g, " ").replace(/\s+/g, " ").trim();

  let index = null;
  function loadIndex() {
    return index ||= Promise.all(FLAT.map(async (node) => {
      let md = "";
      try { const r = EN && !hasEn(node.id) ? null : await get(fileOf(node.id)); if (r?.ok) md = await r.text(); } catch (e) { /* sin conexión: queda el título */ }
      const out = [{ node, n: 0, head: "", body: "" }];
      let fence = false, n = -1;
      md.split("\n").forEach((line) => {
        if (/^```/.test(line)) { fence = !fence; if (/mermaid/.test(line)) out.skip = true; if (!fence) out.skip = false; return; }
        const h = !fence && line.match(/^#{1,6} (.+)$/);
        if (h) { n++; if (n) out.push({ node, n, head: plain(h[1]), body: "" }); }
        else if (!out.skip) out[out.length - 1].body += line + "\n";
      });
      out.forEach((s) => {
        s.body = plain(s.body);
        s.nt = norm(nameOf(node)); s.nh = norm(s.head); s.nb = norm(s.body);
      });
      return out;
    })).then((all) => all.flat());
  }

  function find(sections, q) {
    const terms = norm(q).split(/\s+/).filter(Boolean).map((t) => new RegExp("(^|[^a-z0-9])" + t.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")));
    const best = {};
    sections.forEach((s) => {
      let score = 0;
      for (const t of terms) {
        const v = t.test(s.nt) ? (s.n ? 6 : 40) : t.test(s.nh) ? 15 : t.test(s.nb) ? 4 : 0;
        if (!v) return;
        score += v;
      }
      if (norm(q).trim() === s.nt) score += s.n ? 0 : 60;
      const phrase = norm(q).trim();                                           // las palabras juntas pesan más que sueltas
      if (s.n && s.nh.includes(phrase)) score += 10;
      score += 2 * Math.min(4, s.nb.split(phrase).length - 1);
      if (s.n && !terms.some((t) => t.test(s.nh) || t.test(s.nb))) return;     // solo coincide el título: basta la página
      (best[s.node.id] ||= []).push({ s, score });
    });
    return Object.values(best)
      .map((l) => l.sort((a, b) => b.score - a.score || a.s.n - b.s.n).slice(0, 2))
      .sort((a, b) => b[0].score - a[0].score).slice(0, 10).flat()
      .map(({ s }) => ({ s, terms }));
  }

  /* fragmento alrededor de la primera coincidencia, con las palabras marcadas */
  function mark(text, terms) {
    const nt = norm(text), hits = [];
    if (nt.length !== text.length) return esc(text);
    terms.forEach((t) => { for (const m of nt.matchAll(new RegExp(t.source, "g"))) hits.push([m.index + m[1].length, m.index + m[0].length]); });
    hits.sort((a, b) => a[0] - b[0]);
    let out = "", at = 0;
    hits.forEach(([a, b]) => { if (a >= at) { out += esc(text.slice(at, a)) + "<mark>" + esc(text.slice(a, b)) + "</mark>"; at = b; } });
    return out + esc(text.slice(at));
  }
  function snippet({ body, nb }, terms) {
    const at = Math.min(...terms.map((t) => { const m = nb.match(t); return m ? m.index : Infinity; }));
    let from = at === Infinity ? 0 : Math.max(0, at - 40);
    if (from) from = body.indexOf(" ", from) + 1;
    const to = from + 130 < body.length ? body.lastIndexOf(" ", from + 130) : body.length;
    return (from ? "…" : "") + mark(body.slice(from, to), terms) + (to < body.length ? "…" : "");
  }

  let pending = null;       // encabezado al que se llega desde un resultado o un atajo
  const headsOf = (root) => [...root.querySelectorAll("h1, h2, h3, h4, h5, h6")].filter((h) => !h.closest("[inert]"));     // sin los de las hojas en chico de un catálogo
  function goToHeading(body, drawn) {
    const p = pending;
    pending = null;
    if (!p || p.id !== routeOf()) return false;
    const heads = headsOf(body), named = p.head && heads.filter((x) => slug(x.textContent) === slug(p.head));     // en un catálogo, el número no basta: las tarjetas también llevan título
    const h = p.slug ? heads.find((x) => slug(x.textContent) === p.slug) : p.text ? heads.find((x) => x.textContent.startsWith(p.text)) : !named || !named.length || named.includes(heads[p.n]) ? heads[p.n] : named[0];
    if (!h || h === heads[0]) return false;
    if (!p.quiet) h.closest(".persona")?.dispatchEvent(new Event("abrir"));
    const go = () => h.scrollIntoView();
    go();
    h.tabIndex = -1;
    h.focus({ preventScroll: true });
    const y = scrollY;
    Promise.resolve(drawn).then(() => { if (scrollY === y) go(); });   // los diagramas pueden mover la página
    return true;
  }

  /* ---- Buscador: una ventana con el campo arriba y los resultados debajo, como las paletas de
     comandos. Vacía, ofrece a dónde ir y qué hacer; al escribir, busca en todo el wiki. ---- */
  function wireSearch() {
    const input = $("#search"), panel = $("#results"), box = $("#palette"), status = $("#paletteStatus");
    const mac = /Mac|iPhone|iPad/.test(navigator.platform);
    $("#searchKey").textContent = mac ? "⌘K" : "Ctrl K";
    let items = [], on = -1, turn = 0, shut;

    const pick = (i, quiet) => {
      if (!items.length) { on = -1; return input.removeAttribute("aria-activedescendant"); }
      on = (i + items.length) % items.length;
      items.forEach((a, k) => a.setAttribute("aria-selected", String(k === on)));
      if (!quiet) items[on].scrollIntoView({ block: "nearest" });
      if (!on) panel.scrollTop = 0;                              // con el primero se ve también el título de su grupo
      input.setAttribute("aria-activedescendant", items[on].id);
    };
    const open = () => {
      if (box.open && !box.classList.contains("is-closing")) return input.select();
      clearTimeout(shut);
      openNav(false);
      if (!box.open) box.showModal();
      box.classList.remove("is-closing");
      void box.offsetHeight;
      box.classList.add("is-open");
      loadIndex();
      input.focus();
      input.select();
      run();
    };
    const close = (now) => {
      if (!box.open || box.classList.contains("is-closing")) return;
      if (now === true) { box.close(); box.classList.remove("is-open"); input.value = ""; return; }      // se va a otra página: el foco es de ella
      box.classList.replace("is-open", "is-closing");
      shut = setTimeout(() => { box.close(); box.classList.remove("is-closing"); input.value = ""; }, calm.matches ? 0 : 150);
    };

    // cada renglón: ícono, título, dónde está y, si buscó, el fragmento
    const option = ({ icon, title, where, text, href, act }) => {
      const a = el(href ? "a" : "div", "hit", '<i class="ph ' + icon + '" aria-hidden="true"></i><span class="ttl style-body-m-semibold">' + title + "</span>" +
        (where ? '<span class="where style-body-s">' + esc(where) + "</span>" : "") + (text ? '<span class="txt style-body-s">' + text + "</span>" : ""));
      if (href) a.href = href;
      a.id = "hit-" + items.length;
      a.tabIndex = -1;
      a.setAttribute("role", "option");
      a.addEventListener("click", (e) => {
        if (e.metaKey || e.ctrlKey) return;                      // abrir en otra pestaña
        close(!!href);
        act && act(e);
      });
      const k = items.push(a) - 1;
      a.addEventListener("pointermove", () => { if (on !== k) pick(k, true); });
      return a;
    };
    const group = (title, list) => {
      if (!list.length) return;
      const g = panel.appendChild(el("div", "grupo"));
      g.setAttribute("role", "group");
      g.setAttribute("aria-label", title);
      g.appendChild(el("p", "style-overline", title)).setAttribute("aria-hidden", "true");
      list.forEach((x) => g.appendChild(option(x)));
    };
    const place = (node) => { const up = BY_ID[PARENT[node.id]]; return up ? nameOf(up, true) : ""; };
    const start = () => {
      const now = routeOf(), node = BY_ID[now];
      const to = (id) => ({ icon: "ph-file-text", title: esc(soloName(id)), href: url(id) });
      group(txt("Ir a"), ["sistema", "evidencia", "desarrollo", "disciplinas", "personas-y-agentes", "sistema-de-diseno", "recursos", "plantillas", "agentes"].filter((id) => BY_ID[id] && id !== now).map(to));
      const dark = $("#themeToggle").getAttribute("aria-label") === txt("Usar tema claro"), copy = $(".crumbbar .split .copy, .md .split .copy");
      group(txt("Hacer"), [
        copy && node && { icon: "ph-copy", title: copy.textContent.trim(), where: soloName(now), act: () => copy.click() },
        { icon: dark ? "ph-sun" : "ph-moon", title: $("#themeToggle").getAttribute("aria-label"), act: () => $("#themeToggle").click() },
        X.paginas.length && { icon: "ph-translate", title: $("#lang").lastElementChild.textContent, act: () => $("#lang").click() },
      ].filter(Boolean));
    };
    const run = async () => {
      const q = input.value.trim(), mine = ++turn;
      const reset = () => { panel.innerHTML = ""; items = []; on = -1; };
      if (!q) { reset(); start(); pick(0); status.textContent = ""; return; }
      const slow = setTimeout(() => { if (mine === turn) { reset(); panel.innerHTML = '<p class="none style-body-m">' + txt("Buscando…") + "</p>"; } }, 150);
      const found = find(await loadIndex(), q);
      clearTimeout(slow);
      if (mine !== turn) return;
      reset();
      const row = ({ s, terms }) => ({
        icon: s.n ? "ph-hash" : "ph-file-text", href: url(s.node.id),
        title: mark(s.head || nameOf(s.node), terms),
        where: [place(s.node), s.head && nameOf(s.node)].filter(Boolean).join(" / "),
        text: snippet(s, terms),
        act: (e) => {
          pending = { id: s.node.id, n: s.n, head: s.head };
          if (routeOf() === s.node.id) { e.preventDefault(); if (!goToHeading($("#content .md"))) window.scrollTo(0, 0); }
        },
      });
      group(txt("Páginas"), found.filter((x) => !x.s.n).map(row));
      group(txt("Dentro de las páginas"), found.filter((x) => x.s.n).map(row));
      if (!items.length) panel.innerHTML = '<p class="none style-body-m">' + txt("Nada con “{}”. Prueba con menos palabras o con otra.", esc(q)) + "</p>";
      status.textContent = items.length === 1 ? txt("1 resultado") : txt("{} resultados", items.length);
      panel.scrollTop = 0;
      pick(0);
    };

    document.addEventListener("keydown", (e) => {
      if ((mac ? e.metaKey : e.ctrlKey) && e.key.toLowerCase() === "k") { e.preventDefault(); box.classList.contains("is-open") ? close() : open(); }
    });
    $("#searchToggle").addEventListener("click", open);
    $("#paletteClose").addEventListener("click", close);
    box.addEventListener("cancel", (e) => { e.preventDefault(); close(); });
    box.addEventListener("pointerdown", (e) => { if (e.target === box) close(); });
    input.addEventListener("input", run);
    input.addEventListener("keydown", (e) => {
      if (e.isComposing) return;
      if (e.key === "ArrowDown") { e.preventDefault(); pick(on + 1); }
      else if (e.key === "ArrowUp") { e.preventDefault(); pick(on - 1); }
      else if (e.key === "Enter" && items[on]) { e.preventDefault(); items[on].click(); }
      else if (e.key === "Escape") { e.preventDefault(); close(); }
    });
  }

  /* ---- Ancho del menú: se arrastra el borde derecho o se ajusta con las flechas ---- */
  function wireResize() {
    const handle = $("#sidebarResize"), root = document.documentElement;
    const MIN = 220, MAX = 600;
    let width = 280;
    const set = (w) => {
      width = Math.max(MIN, Math.min(MAX, w));
      root.style.setProperty("--sidebar", width + "px");
      handle.setAttribute("aria-valuenow", width);
    };
    handle.setAttribute("aria-valuemin", MIN);
    handle.setAttribute("aria-valuemax", MAX);
    handle.setAttribute("aria-valuenow", width);
    handle.addEventListener("pointerdown", (e) => {
      e.preventDefault();
      handle.setPointerCapture(e.pointerId);
      document.body.classList.add("resizing");
      handle.onpointermove = (m) => set(m.clientX);
    });
    handle.addEventListener("lostpointercapture", () => { handle.onpointermove = null; document.body.classList.remove("resizing"); markOverflow(); });
    handle.addEventListener("keydown", (e) => {
      const step = { ArrowLeft: -16, ArrowRight: 16 }[e.key];
      if (step) { e.preventDefault(); set(width + step); markOverflow(); }
    });
  }

  /* ---- Navegación móvil + botones atrás/adelante ---- */
  function openNav(open) {
    const app = $("#app"), b = $("#menuToggle"), was = app.classList.contains("nav-open");
    open = open && small.matches;
    if (open === was) return;
    app.classList.toggle("nav-open", open);
    $(".main").inert = $("#sitefoot").inert = open;                               // con el menú abierto, el teclado no se va a la página
    b.setAttribute("aria-expanded", String(open));
    b.setAttribute("aria-label", txt(open ? "Cerrar menú" : "Abrir menú"));
    b.firstElementChild.dataset.state = open ? "b" : "a";
  }
  function wireChrome() {
    $("#menuToggle").addEventListener("click", () => openNav(!$("#app").classList.contains("nav-open")));
    $("#scrim").addEventListener("click", () => openNav(false));
    small.addEventListener("change", () => openNav(false));
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && $("#app").classList.contains("nav-open")) { openNav(false); $("#menuToggle").focus(); }
    });
    // cerrar al navegar — solo enlaces reales, no el chevron
    document.addEventListener("click", (e) => {
      const a = e.target.closest("a[href]");
      if (a && goal(a)) openNav(false);
    });
    $(".skip").addEventListener("click", (e) => {
      e.preventDefault();                                  // «#content» no es una ruta del wiki
      const h1 = $("#content h1");
      if (h1) { h1.tabIndex = -1; h1.focus(); }
    });
    $("#back").addEventListener("click", () => history.back());
    $("#fwd").addEventListener("click", () => history.forward());
    let t;
    window.addEventListener("scroll", () => {
      markToc();
      paintBar();
      clearTimeout(t);
      const at = location.href;
      t = setTimeout(() => { if (!busy && at === location.href) history.replaceState({ y: Math.round(scrollY) }, ""); }, 120);
    }, { passive: true });
    window.addEventListener("resize", () => { markOverflow(); markToc(); paintBar(); });
  }

  /* ---- Tema claro u oscuro: sigue al sistema hasta que la persona elige ---- */
  let paintTheme = () => {};
  function wireTheme() {
    const root = document.documentElement;
    const system = matchMedia("(prefers-color-scheme: dark)");
    const isDark = () => root.dataset.tema ? root.dataset.tema === "oscuro" : system.matches;
    const b = $("#themeToggle"), tip = b.appendChild(el("span", "tip style-body-s"));
    tip.setAttribute("aria-hidden", "true");
    const paint = paintTheme = () => {
      const label = txt(isDark() ? "Usar tema claro" : "Usar tema oscuro");
      b.firstElementChild.dataset.state = isDark() ? "b" : "a";
      tip.textContent = label;
      b.setAttribute("aria-label", label);
    };
    b.addEventListener("click", () => {
      root.dataset.tema = isDark() ? "claro" : "oscuro";
      try { localStorage.setItem("tema", root.dataset.tema); } catch (e) { /* sin almacenamiento */ }
      paint();
    });
    system.addEventListener("change", paint);
    paint();
  }

  /* ---- Español o inglés: el botón lleva a la misma página en el otro idioma, a la misma altura ---- */
  function paintLang(id) {
    const b = $("#lang"), label = EN ? "Leer en español" : "Read in English";
    if (!X.paginas.length) return b.remove();
    b.hidden = false;
    b.href = url(id, "", !EN);
    b.lang = b.hreflang = EN ? "es" : "en";
    b.setAttribute("aria-label", (EN ? "ES: " : "EN: ") + label);
    b.firstElementChild.textContent = EN ? "ES" : "EN";
    b.lastElementChild.textContent = label;
  }
  function wireLang() {
    $("#lang")?.addEventListener("click", (e) => {
      if (e.metaKey || e.ctrlKey) return;
      try { localStorage.setItem("idioma", EN ? "es" : "en"); } catch (x) { /* sin almacenamiento */ }
      const land = $("#content > .land"), spot = land && scrollY > 0 && spotOf(land);
      if (land) { if (spot) pending = { id: HOME, spot }; return; }
      const md = $("#content .md"), heads = md ? headsOf(md) : [], n = heads.filter((h) => h.getBoundingClientRect().top < 180).length - 1;
      if (n > 0) pending = { id: routeOf(), n, quiet: true };      // sin abrir la tarjeta que estaba a la vista
    });
  }

  /* ---- Arranque ---- */
  function start() {
    history.scrollRestoration = "manual";
    const door = SITE ? location.pathname === SITE.base && !location.hash : /^#?\/?$/.test(location.hash);      // llega a la portada, sin pedir idioma
    try { if (door && localStorage.getItem("idioma") === "en" && X.paginas.length) history.replaceState(null, "", SITE ? url(HOME, "", true) : "#/en"); } catch (e) { /* sin almacenamiento */ }
    const tidy = () => {                                     // una dirección de antes se cambia por la suya
      const { id, en, sec } = here(), to = url(id, sec, en);
      if (SITE && BY_ID[id] && location.pathname + location.hash !== to) history.replaceState(history.state, "", to);
    };
    const move = () => { tidy(); setLang(); render(routeOf()); };
    tidy();
    document.querySelectorAll("[data-swap]").forEach((b) => { b.innerHTML = iconSwap(...b.dataset.swap.split(" ")); });
    wireSearch();
    wireResize();
    wireChrome();
    wireTheme();
    wireLang();
    setLang(true);
    $("#content").addEventListener("click", (e) => {         // un enlace a otra sección de esta misma página solo baja hasta ahí
      const a = e.target.closest("a[href]"), to = a && !a.isContentEditable && goal(a);
      if (!to || !to.sec || to.id !== routeOf()) return;
      e.preventDefault();
      pending = { id: to.id, slug: (W.secciones || {})[to.sec] || to.sec };
      goToHeading($("#content .md"));
    });
    if (SITE) {                                              // cada página ya viene armada, y de una a otra solo cambia el contenido
      addEventListener("popstate", move);
      document.addEventListener("click", (e) => {
        const a = e.target.closest("a[href]");
        if (!a || e.defaultPrevented || e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || /^_blank$/.test(a.target) || !goal(a)) return;
        if (performance.now() > 18e5) return;                // lleva media hora abierta: se carga completa, por si ya hay otra versión
        e.preventDefault();
        if (a.href === location.href) return;
        history.pushState(null, "", a.href);
        move();
      });
    } else addEventListener("hashchange", move);
    markMenu(routeOf());                                    // la forma de la página, antes de pedir el contenido
    render(routeOf(), true);
    requestAnimationFrame(() => requestAnimationFrame(() => document.documentElement.classList.add("ready")));   // la carga inicial no se anima
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", start);
  } else {
    start();
  }
})();
