// Las direcciones del sitio publicado: cuál le toca a cada página y a cada sección, en los dos idiomas.
// Cómo se llama cada una está en assets/rutas.js. Lo usan paginas.js, skills.js y enlaces.js.
const fs = require("fs"), path = require("path"), RAIZ = path.join(__dirname, "..");
global.window = global.window || {};
for (const f of ["manifest", "en", "rutas"]) require("../assets/" + f + ".js");
const { WIKI: W, WIKI_EN: X, RUTAS } = window, SITIO = "https://cuiki.github.io/de-cabeza-tripa-y-corazon/";

/* Las páginas, en orden de lectura, y los atajos: los que llevan a una sección de otra página */
const N = {}, PADRE = {}, ORDEN = [], ATAJOS = {};
(function anda(lista, padre, menu) {
  lista.forEach((n) => {
    if (n.va) ATAJOS[n.id] = n; else { N[n.id] = n; if (menu || n.menu) ORDEN.push(n.id); }
    if (padre) PADRE[n.id] = padre;
    if (n.children) anda(n.children, n.id, menu || n.menu);
  });
})(W.tree);
const lee = (id, en) => [".md", ".html"].map((x) => "content/" + (en ? "en/" : "") + id + x).filter((f) => fs.existsSync(path.join(RAIZ, f))).map((f) => ({ archivo: f, texto: fs.readFileSync(path.join(RAIZ, f), "utf8") }))[0];
const llano = (t) => t.replace(/\[([^\]]*)\]\([^)]*\)/g, "$1").replace(/[*`_]/g, "");
const slug = (t) => t.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");      // igual que en assets/app.js

const secciones = {};                                       // de cada atajo: [su sección en español, en inglés]
for (const id in ATAJOS) secciones[id] = [false, true].map((en) => {
  const [a, titulo] = ATAJOS[id].va, pide = en ? X.secciones[id] : titulo, h = (lee(a, en)?.texto || "").split("\n").filter((l) => /^#+ /.test(l)).map((l) => llano(l.replace(/^#+ /, "")));
  const hay = pide && h.find((l) => l.startsWith(pide));
  return hay ? slug(hay) : "";
});

/* Lo que va después de la dirección del sitio. Son las mismas cuentas que url(), en assets/app.js */
const ruta = (id, sec, en) => ATAJOS[id] ? ruta(ATAJOS[id].va[0], secciones[id][+en], en)
  : (en ? "en/" : "") + (id === W.home ? "" : (RUTAS[id]?.[+en] || id) + "/") + (sec ? "#" + sec : "");
module.exports = { RAIZ, SITIO, W, X, RUTAS, N, PADRE, ORDEN, ATAJOS, secciones, lee, slug, ruta };
