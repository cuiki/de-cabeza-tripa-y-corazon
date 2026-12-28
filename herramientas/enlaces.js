// Revisa enlaces internos, atajos (va), archivos que faltan y las páginas en inglés. Uso: node herramientas/enlaces.js
// Con --al-dia anota que el inglés ya dice lo mismo que el español de hoy. Desde ahí avisa si el español cambia.
global.window = {};
require("../assets/manifest.js");
require("../assets/en.js");
const fs = require("fs"), path = require("path"), C = path.join(__dirname, "..", "content"), EN = window.WIKI_EN;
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
const NOTA = path.join(__dirname, "ingles.json"), huella = (t) => require("crypto").createHash("sha1").update(t.trim()).digest("hex").slice(0, 10);
const hoy = Object.fromEntries(EN.paginas.map((id) => [id, huella(read(id) || "")]));
if (process.argv.includes("--al-dia")) fs.writeFileSync(NOTA, JSON.stringify(hoy, null, 2) + "\n");
else {
  const antes = fs.existsSync(NOTA) ? JSON.parse(fs.readFileSync(NOTA, "utf8")) : {}, atras = EN.paginas.filter((id) => antes[id] !== hoy[id]);
  if (atras.length) console.log("el español cambió y falta pasarlo a content/en/: " + atras.join(", ") + "\n  cuando esté, corre node herramientas/enlaces.js --al-dia");
}
console.log(n + " enlaces", bad.length ? bad.join("\n") : "OK", self.length ? "a sí misma: " + self.join(" ") : "");
