// Arma el sitio que se publica: una página con su propia dirección por cada una del wiki, en los
// dos idiomas. Cada una trae su título, su descripción, lo que se ve al compartirla y su texto, para
// que la lean Google y los agentes. Al abrirla, assets/app.js toma el control y se ve igual que siempre.
// Lo corre GitHub en cada publicación (.github/workflows/publicar.yml). En tu computadora no hace falta.
// Uso: node herramientas/paginas.js carpeta-de-salida [dirección del sitio]
const fs = require("fs"), path = require("path"), { createHash } = require("crypto"), { execFileSync } = require("child_process");
const { RAIZ, SITIO: SUYO, W, X, RUTAS, N, PADRE, ORDEN, secciones, lee, slug, ruta } = require("./direcciones.js");
const { marked } = require("../assets/marked.min.js"), FRASES = require("./frases.js");
const SALE = path.resolve(process.argv[2] || "_site"), SITIO = (process.argv[3] || SUYO).replace(/\/+$/, "") + "/", BASE = new URL(SITIO).pathname;
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const di = (es, en) => en && X.textos[es] || es;
const nombre = (id, en, corto) => { const n = N[id], x = en && X.titulos[id]; return x ? [].concat(x)[corto ? 1 : 0] || [].concat(x)[0] : corto && n.navLabel || n.title; };
const nombreCompleto = (id, en) => nombre(id, en) + (PADRE[id] && Object.keys(N).some((x) => x !== id && nombre(x, en) === nombre(id, en)) ? " · " + nombre(PADRE[id], en, true) : "");      // si otra página se llama igual, dice de qué parte es. Son las mismas cuentas que tabName(), en assets/app.js
const llano = (html) => html.replace(/<[^>]+>/g, "").replace(/&amp;/g, "&").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&quot;/g, '"').replace(/&#39;/g, "'");
const url = (id, sec, en) => BASE + ruta(id, sec, en);
const enlaza = (html, en) => html.replace(/href="#\/(en(?=[/:"])\/?)?([^":]*)(?::([^"]*))?"/g, (_, e, id, sec) => 'href="' + url(id || W.home, sec, en || !!e) + '"');

/* ---- El texto de la página, sin adornos: es lo que se lee antes de que corra el programa, o si no corre ---- */
function cuerpo(id, en, texto) {
  const contacto = "<ul>" + [["mailto:" + W.contacto.correo, W.contacto.correo], [W.contacto.linkedin, "LinkedIn"], [W.contacto.github, "GitHub"]].filter(([a]) => a).map(([a, t]) => '<li><a href="' + esc(a) + '">' + esc(t) + "</a></li>").join("") + "</ul>";
  let html = texto === undefined ? "<h1>" + esc(nombre(id, en)) + "</h1><p>" + di("Esta página está por escribirse.", en) + "</p>" : N[id].portada ? texto : marked.parse(texto, { gfm: true, breaks: false });
  html = html.replace(/<!--[\s\S]*?-->\n?/g, "").replace(/<div data-contacto><\/div>/g, contacto)
    .replace(/<img [^>]*>/g, "<noscript>$&</noscript>");     // con JavaScript los pide el programa: así no se bajan dos veces
  const ya = new Set();
  if (!N[id].portada) html = html.replace(/<(h[2-6])>([\s\S]*?)<\/\1>/g, (todo, h, t) => { const s = slug(llano(t)); if (ya.has(s)) return todo; ya.add(s); return "<" + h + ' id="' + s + '">' + t + "</" + h + ">"; });
  const arriba = []; for (let p = PADRE[id]; p; p = PADRE[p]) arriba.unshift(p);
  const enlace = (x) => '<a href="' + url(x, "", en) + '">' + esc(nombre(x, en, true)) + "</a>", k = ORDEN.indexOf(id);
  const hijas = (N[id].children || []).filter((n) => !n.va).map((n) => "<li>" + enlace(n.id) + "</li>").join("");
  return (arriba.length ? "<p>" + arriba.map(enlace).join(" / ") + "</p>" : "") + enlaza(html, en) + (hijas ? "<ul>" + hijas + "</ul>" : "") +
    (k < 0 ? "" : "<p>" + [ORDEN[k - 1], ORDEN[k + 1]].filter(Boolean).map(enlace).join(" · ") + "</p>");
}

/* ---- Una frase que diga de qué va: la de frases.js o, si no tiene, lo primero que dice la página ---- */
const LARGO = 160;
function frase(texto) {
  const limpio = (t) => llano(marked.parseInline(t)).replace(/\s+/g, " ").trim();
  const partes = texto.replace(/<!--[\s\S]*?-->/g, "").replace(/```[\s\S]*?```/g, "").split(/\n\s*\n/).map((t) => t.trim());
  const p = partes.filter((t) => t && !/^(#|\||>|!\[|---|[-*+] |\d+\. |<|\*[^*]+\*$|_[^_]+_$)/.test(t)).map(limpio).find((t) => t.length > 40) || "";
  if (p.length <= LARGO) return p.replace(/:$/, ".");
  const frases = p.match(/[^.!?]+[.!?]+(?=\s|$)/g) || [];
  let sale = "";
  for (const f of frases) { if ((sale + f).trim().length > LARGO) break; sale += f; }
  return sale.trim() || p.slice(0, LARGO - 1).replace(/\s+\S*$/, "").replace(/[,;:]$/, "") + "…";
}

/* ---- Qué dibujo sale al compartirla: el de su parte ---- */
const PARTES = ["evidencia", "desarrollo", "disciplinas", "recursos", "acerca"];
const parte = (id) => { let x = id; while (PADRE[x]) x = PADRE[x]; return PARTES.includes(x) ? x : N[x].menu === "recursos" ? "recursos" : N[x].menu === "sistema" && x !== "sistema" ? "base" : "inicio"; };

/* ---- La página completa, sobre index.html ---- */
const molde = fs.readFileSync(path.join(RAIZ, "index.html"), "utf8"), DICE = /<meta name="description" content="([^"]*)" \/>/.exec(molde)[1];
const todo = (d) => fs.readdirSync(d, { withFileTypes: true }).filter((e) => !e.name.startsWith(".")).sort((a, b) => a.name < b.name ? -1 : 1).flatMap((e) => e.isDirectory() ? todo(path.join(d, e.name)) : [path.join(d, e.name)]);
/* Cada archivo se pide con un número: así nadie recibe unos nuevos y otros viejos. El de lo que pide assets/app.js es
   el de la publicación (V). El de estilos, letras y programas cambia solo cuando cambia ese archivo. */
const huella = (x) => createHash("sha1").update(x).digest("hex").slice(0, 8), crudo = (f) => fs.readFileSync(path.join(RAIZ, f));
const V = huella([path.join(RAIZ, "index.html"), ...todo(path.join(RAIZ, "assets")), ...todo(path.join(RAIZ, "content"))].map((f) => huella(fs.readFileSync(f))).join(""));
const CSS = Object.fromEntries(fs.readdirSync(path.join(RAIZ, "assets")).filter((f) => f.endsWith(".css")).map((f) => ["assets/" + f, crudo("assets/" + f).toString().replace(/url\("([\w./-]+)"\)/g, (_, u) => 'url("' + u + "?v=" + huella(crudo("assets/" + u)) + '")')]));
const numera = (html, n) => html.replace(/(href|src)="(assets\/[^"?]+)"/g, (_, a, f) => a + '="' + BASE + f + "?v=" + (n || huella(CSS[f] || crudo(f))) + '"');
const cambia = (t, a, b) => { if (!t.includes(a)) throw new Error("index.html cambió y no encuentro: " + a); return t.replace(a, () => b); };
function pagina(id, en) {
  const falta = id === null, hay = !falta && (lee(id, en) || en && lee(id)), suya = !falta && (!en || !!lee(id, true) || !lee(id));      // suya: está en ese idioma
  const sitio = di(W.title, en), titulo = falta ? di("Página no encontrada", en) + " · " + sitio : (id === W.home ? "" : nombreCompleto(id, en) + " · ") + sitio;
  const dice = falta || !hay ? "" : N[id].portada ? di(DICE, en) : FRASES[id]?.[+(en && suya)] || frase(hay.texto), aqui = falta ? "" : new URL(url(id, "", en && suya), SITIO).href;
  const dibujo = SITIO + "assets/compartir/" + (falta ? "inicio" : parte(id)) + (en ? "-en" : "") + ".png";
  const cabeza = [
    "<title>" + esc(titulo) + "</title>",
    dice && '<meta name="description" content="' + esc(dice) + '" />',
    falta || !hay || !suya ? '<meta name="robots" content="noindex" />' : "",
    ...falta ? [] : [
      '<link rel="canonical" href="' + aqui + '" />',
      ...hay && suya ? [["es", false], ["en", true], ["x-default", false]].filter(([, x]) => lee(id, x)).map(([l, x]) => '<link rel="alternate" hreflang="' + l + '" href="' + new URL(url(id, "", x), SITIO).href + '" />') : [],
      '<meta property="og:type" content="' + (id === W.home ? "website" : "article") + '" />',
      '<meta property="og:site_name" content="' + esc(sitio) + '" />',
      '<meta property="og:title" content="' + esc(titulo) + '" />',
      dice && '<meta property="og:description" content="' + esc(dice) + '" />',
      '<meta property="og:url" content="' + aqui + '" />',
      '<meta property="og:image" content="' + dibujo + '" />',
      '<meta property="og:image:width" content="1200" />', '<meta property="og:image:height" content="630" />',
      '<meta property="og:image:alt" content="' + esc(sitio) + '" />',
      '<meta property="og:locale" content="' + (en ? "en_US" : "es_MX") + '" />',
      '<meta name="twitter:card" content="summary_large_image" />',
    ],
    hay && '<link rel="preload" as="fetch" crossorigin="anonymous" href="' + BASE + hay.archivo + "?v=" + V + '" />',
    "<script>document.documentElement.classList.add(\"js\"); window.SITIO = " + JSON.stringify({ base: BASE, v: V, atajos: secciones }) + ";</script>",
  ].filter(Boolean).join("\n  ");
  let t = cambia(molde, '<html lang="es">', '<html lang="' + (en ? "en" : "es") + '">');
  t = cambia(t, "  <title>" + W.title + "</title>\n", "  " + cabeza + "\n");
  t = cambia(t, '  <meta name="description" content="' + DICE + '" />\n', "");
  t = cambia(t, 'href="#/inicio"', 'href="' + url(W.home, "", en) + '"');
  t = cambia(t, 'href="#/en/inicio" hidden', 'href="' + url(falta ? W.home : id, "", !en) + '" hidden');
  t = cambia(t, '<script src="assets/app.js"></script>', '<script src="assets/rutas.js"></script>\n  <script src="assets/app.js"></script>');
  t = numera(t);
  if (!falta) t = cambia(t, '<div id="content"></div>', '<div id="content"><div class="previo' + (N[id].portada ? "" : " style-body-m") + '">' + numera(cuerpo(id, en, hay ? hay.texto : undefined), V) + "</div></div>");
  return t;
}

/* ---- A la carpeta de salida ---- */
if (fs.existsSync(SALE) && fs.readdirSync(SALE).length && !fs.existsSync(path.join(SALE, "sitemap.xml"))) throw new Error("Esa carpeta ya tiene otras cosas, y aquí se borra lo que haya. Dame una nueva: " + SALE);
fs.rmSync(SALE, { recursive: true, force: true });
fs.mkdirSync(SALE, { recursive: true });
for (const f of ["assets", "content", "dist", "LICENSE"]) fs.cpSync(path.join(RAIZ, f), path.join(SALE, f), { recursive: true, filter: (x) => !path.basename(x).startsWith(".") });
const pon = (f, t) => { const p = path.join(SALE, f); fs.mkdirSync(path.dirname(p), { recursive: true }); fs.writeFileSync(p, t); };
for (const f in CSS) pon(f, CSS[f]);
const aviso = [], mapa = [];
const fecha = (f) => { try { return execFileSync("git", ["log", "-1", "--format=%cs", "--", f], { cwd: RAIZ, stdio: ["ignore", "pipe", "ignore"] }).toString().trim(); } catch (e) { return ""; } };
for (const id in N) {
  if (!RUTAS[id]) aviso.push("sin dirección en assets/rutas.js, sale con el nombre de su archivo: " + id);
  for (const en of [false, true]) pon(ruta(id, "", en) + "index.html", pagina(id, en));
  for (const en of [false, true]) {
    const hay = lee(id, en);
    if (!hay) continue;
    const otras = [["es", false], ["en", true]].filter(([, x]) => lee(id, x)).map(([l, x]) => '\n    <xhtml:link rel="alternate" hreflang="' + l + '" href="' + new URL(url(id, "", x), SITIO).href + '"/>').join(""), dia = fecha(hay.archivo);
    mapa.push("  <url>\n    <loc>" + new URL(url(id, "", en), SITIO).href + "</loc>" + (dia ? "\n    <lastmod>" + dia + "</lastmod>" : "") + otras + "\n  </url>");
  }
}
pon("404.html", pagina(null, false));
pon("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + mapa.join("\n") + "\n</urlset>\n");
pon("robots.txt", "User-agent: *\nAllow: /\nSitemap: " + SITIO + "sitemap.xml\n");
if (aviso.length) console.log(aviso.join("\n"));
console.log(Object.keys(N).length * 2 + " páginas en " + SITIO + " · versión " + V + " · " + mapa.length + " en el mapa del sitio");
