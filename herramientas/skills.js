#!/usr/bin/env node
/* Arma las skills de plugin/ con el texto del wiki.

   El wiki es la fuente. Cada skill lleva copias de las páginas que usa en su
   carpeta references/, y este archivo las vuelve a sacar de content/. Así una
   regla se cambia en un solo lugar.

     node herramientas/skills.js           genera references/ y los ZIP de dist/
     node herramientas/skills.js --revisa  dice si algo quedó desactualizado

   Lo único que se escribe a mano en plugin/ son los SKILL.md y plugin.json. */

const fs = require("fs"), path = require("path"), { execFileSync } = require("child_process");
const RAIZ = path.join(__dirname, ".."), SITIO = "https://cuiki.github.io/de-cabeza-tripa-y-corazon/";
const lee = (p) => fs.readFileSync(path.join(RAIZ, p), "utf8");

/* Cada referencia es una página completa ("evidencia/x") o varias secciones.
   Una sección va del encabezado que empieza con ese texto hasta el siguiente
   del mismo nivel. */
const REGLAS = { "reglas.md": "personas-y-agentes" };
const SKILLS = {
  mesa: { ...REGLAS, "la-mesa.md": "plantillas/la-mesa" },
  cabeza: {
    ...REGLAS,
    "rutas.md": "desarrollo/la-bifurcacion-discovery-vs-delivery",
    "evidencia.md": { titulo: "Evidencia: qué cuenta y qué tan firme es", partes: [
      ["evidencia/fundamentos", ["## Principio rector: justo la investigación necesaria", "## Lo que genera una IA no es evidencia"]],
      ["evidencia/analisis", ["## La pirámide Datos → Hallazgos → Aprendizajes", "## Anatomía de un aprendizaje bien formado", "## Análisis a ciegas", "## Qué tan firme es lo que sabemos"]],
      ["evidencia/estandares-de-calidad", ["## Estándares de planeación", "## Estándares de análisis", "## Tamaños de muestra"]],
      ["evidencia/anti-patrones-y-red-flags", ["## Anti-patrones en la planeación", "## Anti-patrones en el análisis y reporte"]],
    ] },
    "metodos.md": { titulo: "Cómo elegir método", partes: [["evidencia/metodos-disponibles", ["## Matriz de decisión: cómo elegir método", "## Catálogo de métodos"]]] },
    "prd.md": "plantillas/prd",
    "opportunity-solution-tree.md": "plantillas/opportunity-solution-tree",
    "plan-de-investigacion.md": "plantillas/plan-de-investigacion",
    "estrategia-de-analisis.md": "plantillas/estrategia-de-analisis",
    "reporte-de-hallazgos.md": "plantillas/reporte-de-hallazgos",
  },
  tripa: {
    ...REGLAS,
    "controles.md": { titulo: "Fases, controles y cadencia", partes: [
      ["desarrollo/el-ciclo-de-las-5ds", null], ["desarrollo/mecanismos-de-validacion-y-control", null],
      ["desarrollo/la-cadencia-sprint-cooldown", ["## La junta diaria", "## Lo que corre", "## Lo que se cierra", "## La Retrospectiva"]],
    ] },
    "urgencias.md": "desarrollo/protocolo-de-urgencias",
    "initiative-spec.md": "plantillas/initiative-spec",
    "product-design-brief.md": "plantillas/product-design-brief",
    "product-design-spec.md": "plantillas/product-design-spec",
    "rfc.md": "plantillas/rfc", "adr.md": "plantillas/adr",
    "release-checklist.md": "plantillas/release-checklist",
    "impact-report.md": "plantillas/impact-report",
    "post-mortem.md": "plantillas/post-mortem",
    "cierre-de-ciclo.md": "plantillas/cierre-de-ciclo",
  },
  corazon: {
    ...REGLAS,
    "auditar-a-un-agente.md": "guias/auditar-a-un-agente",
    "design-review.md": "guias/design-review",
    "design-system.md": { titulo: "Reglas de diseño que una IA puede leer", partes: [
      ["sistema-de-diseno", ["## Qué quiere decir agéntico", "## En qué caso estás", "## Lo que vale en los tres casos"]],
      ["sistema-de-diseno/como-se-escribe-una-decision", ["## Primero, el porqué completo", "## Las cuatro partes de una regla", "## De la frase suelta a la regla", "## Para copiar"]],
      ["sistema-de-diseno/las-cuatro-capas", ["## Qué hace un script"]],
      ["sistema-de-diseno/revisar-y-corregir", null],
      ["sistema-de-diseno/quien-hace-que", ["## El reparto por tema"]],
    ] },
    "rubricas.md": { titulo: "Rúbricas de Diseño de Producto", partes: [["disciplinas/diseno/escalera-de-carrera-y-rubricas", ["## Los cuatro niveles IC", "## Las seis dimensiones de competencia", "## Rúbricas detalladas", "## Planes de Desarrollo Individual (PDP)", "## Crecer cuando un agente puede hacer la tarea"]]] },
  },
};

const nivel = (l) => (/^(#+) /.exec(l) || ["", ""])[1].length;
function seccion(texto, inicio) {
  const ls = texto.split("\n"), i = ls.findIndex((l) => l.startsWith(inicio));
  if (i < 0) throw new Error(`No encontré «${inicio}»`);
  let j = i + 1, bloque = false;
  while (j < ls.length) { if (ls[j].startsWith("```")) bloque = !bloque; if (!bloque && nivel(ls[j]) && nivel(ls[j]) <= nivel(ls[i])) break; j++; }
  return ls.slice(i, j).join("\n").trim();
}

/* Lo que en el sitio es un enlace interno o un gráfico, aquí apunta al sitio.
   Si la página destino también viene en la skill, apunta al archivo de al lado. */
function limpia(texto, vecinas) {
  return texto
    .replace(/^\*Sección de .*\*\n+/m, "")
    .replace(/^<!-- \/?plantilla -->\n?/gm, "")
    .replace(/^<!-- \/?tarjetas -->\n?|^!\[\]\(assets\/portadas\/[^)]*\)\n?/gm, "")
    .replace(/!\[([^\]]*)\]\(assets\/[^)]*\)/g, (_, alt) => `*Gráfico: ${alt}*`)
    .replace(/<br>/g, " · ")
    .replace(/\]\(#\/([^)]*)\)/g, (_, id) => vecinas[id.replace(/:.*$/, "")] ? `](${vecinas[id.replace(/:.*$/, "")]})` : `](${SITIO}#/${id})`)
    .replace(/\n{3,}/g, "\n\n").trim();
}
const baja = (t) => t.split("\n").reduce((o, l) => { if (l.startsWith("```")) o.b = !o.b; o.r.push(!o.b && nivel(l) ? "#" + l : l); return o; }, { r: [], b: false }).r.join("\n");

function arma(skill) {
  const mapa = SKILLS[skill], vecinas = {}, sale = {};
  for (const [arch, f] of Object.entries(mapa)) if (typeof f === "string") vecinas[f] = arch;
  for (const [arch, f] of Object.entries(mapa)) {
    const de = typeof f === "string" ? [f] : f.partes.map((p) => p[0]);
    const cuerpo = typeof f === "string" ? lee(`content/${f}.md`)
      : `# ${f.titulo}\n\n` + f.partes.map(([p, h]) => { const t = lee(`content/${p}.md`); return h ? h.map((x) => seccion(t, x)).join("\n\n") : baja(t); }).join("\n\n");
    sale[arch] = `<!-- Copia de ${de.map((x) => `content/${x}.md`).join(", ")}. Se genera con herramientas/skills.js: los cambios van en el wiki. -->\n\n${limpia(cuerpo, vecinas)}\n`;
  }
  return sale;
}

const revisa = process.argv.includes("--revisa"); let viejas = 0, total = 0;
for (const skill of Object.keys(SKILLS)) {
  const dir = path.join(RAIZ, "plugin/skills", skill, "references"), sale = arma(skill), md = lee(`plugin/skills/${skill}/SKILL.md`);
  for (const r of new Set(md.match(/references\/[\w-]+\.md/g) || [])) if (!sale[r.slice(11)]) { console.error(`✗ ${skill}: SKILL.md cita ${r} y no existe`); viejas++; }
  for (const r of Object.keys(sale)) if (!md.includes(`references/${r}`)) console.warn(`· ${skill}: ${r} no se menciona en SKILL.md`);
  if (!revisa) { fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true }); }
  for (const [arch, t] of Object.entries(sale)) {
    total++; const f = path.join(dir, arch);
    if (!revisa) fs.writeFileSync(f, t);
    else if (!fs.existsSync(f) || fs.readFileSync(f, "utf8") !== t) { console.error(`✗ Desactualizado: plugin/skills/${skill}/references/${arch}`); viejas++; }
  }
}
if (!revisa && !viejas) {
  const dist = path.join(RAIZ, "dist"); fs.rmSync(dist, { recursive: true, force: true }); fs.mkdirSync(dist);
  const zip = (salida, cwd, que) => execFileSync("zip", ["-qrX", path.join(dist, salida), ...que, "-x", "*.DS_Store"], { cwd });
  zip("cabeza-tripa-corazon.zip", path.join(RAIZ, "plugin"), ["."]);
  for (const s of Object.keys(SKILLS)) zip(`${s}.zip`, path.join(RAIZ, "plugin/skills"), [s]);
}
console.log(viejas ? `\n${viejas} por corregir. Corre: node herramientas/skills.js` : `${total} referencias en ${Object.keys(SKILLS).length} skills. ${revisa ? "Todo al día." : "ZIP listos en dist/."}`);
process.exit(viejas ? 1 : 0);
