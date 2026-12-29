// Revisa enlaces internos, atajos (va), archivos que faltan, direcciones y las páginas en inglés. Uso: node herramientas/enlaces.js
// Con --al-dia anota que el inglés ya dice lo mismo que el español de hoy. Desde ahí avisa si el español cambia.
const fs = require("fs"), path = require("path"), { RAIZ, SITIO, RUTAS, X: EN, ruta } = require("./direcciones.js"), C = path.join(RAIZ, "content");
const N = {}, bad = [], self = [];
(function walk(l) { l.forEach((n) => { N[n.id] = n; if (n.children) walk(n.children); }); })(window.WIKI.tree);
const files = (d) => fs.readdirSync(d, { withFileTypes: true }).flatMap((e) => { const q = path.join(d, e.name); return e.isDirectory() ? files(q) : /\.(md|html)$/.test(q) ? [q] : []; });
const read = (id) => [".md", ".html"].map((x) => path.join(C, id + x)).filter((q) => fs.existsSync(q)).map((q) => fs.readFileSync(q, "utf8"))[0];
const slug = (t) => t.replace(/\[([^\]]*)\]\([^)]*\)/g, "$1").replace(/[*`_]/g, "").normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
const heads = (id) => (read(id) || "").split("\n").filter((l) => /^#+ /.test(l)).map((l) => l.replace(/^#+ /, ""));
let n = 0;
for (const f of files(C)) {
  const own = path.relative(C, f).replace(/\\/g, "/").replace(/\.\w+$/, ""), en = own.startsWith("en/"), id = own.replace(/^en\//, "");
  if (!N[id]) bad.push("sin menú: " + own);
  if (en && !EN.paginas.includes(id)) bad.push("falta en la lista de assets/en.js: " + id);
  for (const [, to] of fs.readFileSync(f, "utf8").matchAll(/(?:\]\(|href=")#\/([^)"\s]+)[)"]/g)) {
    n++;
    const [page, sec] = to.split(":");
    if (!N[page]) bad.push(own + " → #/" + to + (/^en\//.test(page) ? " (se escribe sin en/)" : ""));
    else if (sec && !heads((en && EN.paginas.includes(page) ? "en/" : "") + page).map(slug).includes(sec)) bad.push(own + " → sección que no existe: #/" + to);
    if (to === id) self.push(own);
  }
}
EN.paginas.forEach((id) => { if (!read("en/" + id) && read(id)) bad.push("está en la lista de assets/en.js y no tiene archivo: " + id); });     // si tampoco lo tiene en español, sale como página por escribirse
for (const id in N) {
  if (!EN.titulos[id]) bad.push("sin título en inglés: " + id);
  if (N[id].va) {
    const [to, head] = N[id].va, eng = EN.secciones[id];
    if (head && !heads(to).some((h) => h.startsWith(head))) bad.push("va sin encabezado: " + id);
    if (head && EN.paginas.includes(to) && !(eng && heads("en/" + to).some((h) => h.startsWith(eng)))) bad.push("va sin encabezado en inglés: " + id + " (en secciones, de assets/en.js)");
  }
  else if (!read(id)) console.log("sin archivo:", id);
}
// Cada página tiene su dirección en los dos idiomas (assets/rutas.js), y su frase cabe en Google (herramientas/frases.js)
const FRASES = require("./frases.js"), de = {};
for (const id in N) if (!N[id].va && !RUTAS[id]) bad.push("sin dirección en assets/rutas.js: " + id);
for (const id in RUTAS) {
  if (!N[id] || N[id].va) bad.push("está en assets/rutas.js y no es una página: " + id);
  ["", "en/"].forEach((en, i) => {
    const r = RUTAS[id][i];
    if (id !== window.WIKI.home && !/^[a-z0-9]+(-[a-z0-9]+)*(\/[a-z0-9]+(-[a-z0-9]+)*)*$/.test(r || "")) bad.push("dirección mal escrita en assets/rutas.js (minúsculas, sin acentos, con guiones): " + id + " → " + r);
    if (/^(assets|content|dist|en)(\/|$)/.test(r)) bad.push("esa dirección ya es de una carpeta del sitio: " + id + " → " + r);
    if (de[en + r]) bad.push("dos páginas con la misma dirección: " + de[en + r] + " y " + id + " → " + en + r);
    de[en + r] = id;
  });
}
for (const id in FRASES) {
  if (!N[id] || N[id].va) bad.push("está en herramientas/frases.js y no es una página: " + id);
  FRASES[id].forEach((f) => { if (f.length > 160) bad.push("frase de más de 160 caracteres en herramientas/frases.js: " + id + " (" + f.length + ")"); });
}
// Las direcciones completas del sitio, en las páginas, el README y las skills
const todos = (d) => fs.readdirSync(d, { withFileTypes: true }).flatMap((e) => { const q = path.join(d, e.name); return e.isDirectory() ? todos(q) : /\.(md|html|json)$/.test(q) ? [q] : []; });
for (const f of [path.join(RAIZ, "README.md"), ...["content", "plugin", "plugin-en", ".claude-plugin"].flatMap((d) => todos(path.join(RAIZ, d)))])
  for (const [a] of fs.readFileSync(f, "utf8").matchAll(new RegExp(SITIO.replace(/\./g, "\\.") + "[^\\s)>\"'`*]*", "g"))) {
    n++;
    const [r, sec] = a.slice(SITIO.length).replace(/[.,;:]+$/, "").split("#"), en = r.startsWith("en/"), id = de[r.replace(/\/$/, "")] || (r === "en/" ? window.WIKI.home : ""), own = path.relative(RAIZ, f).replace(/\\/g, "/");
    if (/^\//.test(sec || "")) { const [p, s] = sec.replace(/^\/(en(\/|$))?/, "").split(":"), x = /^\/en(\/|$)/.test(sec); bad.push(own + " → dirección de antes: " + a + (N[p || window.WIKI.home] ? " (ahora es " + SITIO + ruta(p || window.WIKI.home, s, x) + ")" : "")); }
    else if (r && !id && !fs.existsSync(path.join(RAIZ, r))) bad.push(own + " → dirección que no existe: " + a);
    else if (sec && !heads((en ? "en/" : "") + (id || window.WIKI.home)).map(slug).includes(sec)) bad.push(own + " → sección que no existe: " + a);
  }
const NOTA = path.join(__dirname, "ingles.json"), huella = (t) => require("crypto").createHash("sha1").update(t.trim()).digest("hex").slice(0, 10);
const hoy = Object.fromEntries(EN.paginas.map((id) => [id, huella(read(id) || "")]));
if (process.argv.includes("--al-dia")) fs.writeFileSync(NOTA, JSON.stringify(hoy, null, 2) + "\n");
else {
  const antes = fs.existsSync(NOTA) ? JSON.parse(fs.readFileSync(NOTA, "utf8")) : {}, atras = EN.paginas.filter((id) => antes[id] !== hoy[id]);
  if (atras.length) console.log("el español cambió y falta pasarlo a content/en/: " + atras.join(", ") + "\n  cuando esté, corre node herramientas/enlaces.js --al-dia");
}
console.log(n + " enlaces", bad.length ? bad.join("\n") : "OK", self.length ? "a sí misma: " + self.join(" ") : "");
