/* Busca en content/ las muletillas que CONTENT-GUIDE.md pide evitar: contrastes
   («no es X, es Y»), rayas, emojis y palabras de relleno. Marca candidatos; una
   persona decide, porque algunos «no» son instrucciones y se quedan.
   Uso: node herramientas/estilo.js [carpeta o archivo] */
const fs = require("fs"), path = require("path");
const RAIZ = path.join(__dirname, "..", "content");
const REGLAS = [
  ["no es X, es Y", /\b[Nn]o (es|son|fue|era|está|están|se trata|consiste|significa|busca|importa|hace falta|necesitas?)\b[^.\n|]{2,90}[.,;:] ?(Es|es|Son|son|Está|está|Se trata|se trata|Busca|busca|Significa)\b/],
  ["sino", /\bsino\b/],
  ["no solo", /\b[Nn]o (solo|sólo|solamente|únicamente)\b/],
  ["en lugar de", /\b[Ee]n (lugar|vez) de\b/],
  ["más que", /\b[Mm]ás que (un|una|por|el|la|los|las|de|como)\b/],
  ["X, no Y", /[^|\s][,;] (y )?no (un|una|unos|unas|el|la|los|las|lo|al|del|de|por|para|con|en|como|a|sobre|desde|cuando|porque|que|su|sus)\b/],
  ["y no Y", /\by no (un|una|el|la|los|las|lo|al|del|de|por|para|con|en|como|a|sobre|desde|cuando|porque|su|sus)\b/],
  ["deja de ser", /\bdeja(n)? de ser\b/],
  ["raya", /[—–]/],
  ["emoji", /\p{Extended_Pictographic}/u],
  ["relleno", /\b(crucial|fundamentalmente|robust[oa]s?|holístic[oa]s?|potenci(ar|a)|empoder\w+|sinergia|es importante (notar|mencionar|destacar)|cabe (destacar|mencionar)|en definitiva|en resumen|a fin de cuentas|la verdad es que|el verdadero|la verdadera)\b/i],
];
const archivos = (d) => fs.statSync(d).isFile() ? [d] : fs.readdirSync(d).flatMap((n) => archivos(path.join(d, n))).filter((f) => /\.(md|html)$/.test(f));
let total = 0;
for (const f of archivos(process.argv[2] || RAIZ)) {
  fs.readFileSync(f, "utf8").split("\n").forEach((l, i) => {
    const t = l.replace(/\]\([^)]*\)/g, "]").replace(/<[^>]+>/g, " ");
    for (const [n, r] of REGLAS) { const m = t.match(r); if (m) { total++; console.log(`${path.relative(RAIZ, f)}:${i + 1}  [${n}]  …${t.slice(Math.max(0, m.index - 90), m.index + 130).trim()}…`); } }
  });
}
console.log(total ? `\n${total} por revisar` : "Nada que revisar");
