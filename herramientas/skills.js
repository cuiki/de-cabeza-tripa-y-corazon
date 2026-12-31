#!/usr/bin/env node
/* Arma las skills con el texto del wiki: las de español en plugin/ y las de inglés en plugin-en/.

   El wiki es la fuente. Cada skill lleva copias de las páginas que usa en su
   carpeta references/, y este archivo las vuelve a sacar de content/ y de
   content/en/. Así una regla se cambia en un solo lugar.

     node herramientas/skills.js           genera references/ y los ZIP de dist/
     node herramientas/skills.js --revisa  dice si algo quedó desactualizado

   Lo único que se escribe a mano en plugin/ y plugin-en/ son los SKILL.md, el
   README.md y plugin.json. Los dos plugins llevan el mismo número de versión. */

const fs = require("fs"), path = require("path"), { execFileSync } = require("child_process");
const { RAIZ, SITIO, ruta } = require("./direcciones.js");
const lee = (p) => fs.readFileSync(path.join(RAIZ, p), "utf8");

/* Cada referencia es una página completa ("evidencia/x") o varias secciones.
   Una sección va del encabezado que empieza con ese texto hasta el siguiente
   del mismo nivel. */
const REGLAS = { "reglas.md": "personas-y-agentes" };
const SKILLS = {
  mesa: { ...REGLAS, "la-mesa.md": "plantillas/la-mesa", "bitacora-del-equipo.md": "plantillas/bitacora-del-equipo" },
  cabeza: {
    ...REGLAS,
    "rutas.md": "desarrollo/la-bifurcacion-discovery-vs-delivery",
    "evidencia.md": { titulo: "Evidencia: qué cuenta y qué tan confiable es", partes: [
      ["evidencia/fundamentos", ["## Principio rector: justo la investigación necesaria", "## Lo que genera una IA no es evidencia"]],
      ["evidencia/analisis", ["## La pirámide Datos → Hallazgos → Aprendizajes", "## Anatomía de un aprendizaje bien formado", "## Análisis a ciegas", "## Qué tan confiable es lo que sabemos"]],
      ["evidencia/estandares-de-calidad", ["## Estándares de planeación", "## Estándares de análisis", "## Tamaños de muestra"]],
      ["evidencia/anti-patrones-y-red-flags", ["## Anti-patrones en la planeación", "## Anti-patrones en el análisis y reporte"]],
    ] },
    "metodos.md": { titulo: "Cómo elegir método", partes: [["evidencia/metodos-disponibles", ["## Matriz de decisión: cómo elegir método", "## Catálogo de métodos"]]] },
    "prd.md": "plantillas/prd",
    "opportunity-solution-tree.md": "plantillas/opportunity-solution-tree",
    "plan-de-investigacion.md": "plantillas/plan-de-investigacion",
    "estrategia-de-analisis.md": "plantillas/estrategia-de-analisis",
    "reporte-de-hallazgos.md": "plantillas/reporte-de-hallazgos",
    "explicar-una-decision.md": "guias/explicar-una-decision",
  },
  tripa: {
    ...REGLAS,
    "controles.md": { titulo: "Fases, controles y cadencia", partes: [
      ["desarrollo/el-ciclo-de-las-5ds", null], ["desarrollo/mecanismos-de-validacion-y-control", null],
      ["desarrollo/la-cadencia-sprint-cooldown", ["## La junta diaria", "## Lo que corre", "## Lo que se cierra", "## La Retrospectiva"]],
    ] },
    "iniciativas.md": "desarrollo/iniciativas",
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

/* Las mismas skills en inglés, con sus nombres y sus encabezados. */
const RULES = { "rules.md": "personas-y-agentes" };
const SKILLS_EN = {
  "the-table": { ...RULES, "the-table.md": "plantillas/la-mesa", "team-log.md": "plantillas/bitacora-del-equipo" },
  head: {
    ...RULES,
    "routes.md": "desarrollo/la-bifurcacion-discovery-vs-delivery",
    "evidence.md": { titulo: "Evidence: what counts and how solid it is", partes: [
      ["evidencia/fundamentos", ["## Guiding principle: just enough research", "## What an AI generates isn't evidence"]],
      ["evidencia/analisis", ["## The Data → Findings → Insights pyramid", "## Anatomy of a well-formed insight", "## Blind analysis", "## How solid is what we know"]],
      ["evidencia/estandares-de-calidad", ["## Planning standards", "## Analysis standards", "## Sample sizes"]],
      ["evidencia/anti-patrones-y-red-flags", ["## Planning anti-patterns", "## Analysis and reporting anti-patterns"]],
    ] },
    "methods.md": { titulo: "How to choose a method", partes: [["evidencia/metodos-disponibles", ["## Decision matrix: how to choose a method", "## Catalog of methods"]]] },
    "prd.md": "plantillas/prd",
    "opportunity-solution-tree.md": "plantillas/opportunity-solution-tree",
    "research-plan.md": "plantillas/plan-de-investigacion",
    "analysis-strategy.md": "plantillas/estrategia-de-analisis",
    "findings-report.md": "plantillas/reporte-de-hallazgos",
    "explain-a-decision.md": "guias/explicar-una-decision",
  },
  guts: {
    ...RULES,
    "gates.md": { titulo: "Phases, gates and cadence", partes: [
      ["desarrollo/el-ciclo-de-las-5ds", null], ["desarrollo/mecanismos-de-validacion-y-control", null],
      ["desarrollo/la-cadencia-sprint-cooldown", ["## The daily standup", "## What runs all cycle long", "## What gets closed", "## The cooldown week retrospectives"]],
    ] },
    "initiatives.md": "desarrollo/iniciativas",
    "emergencies.md": "desarrollo/protocolo-de-urgencias",
    "initiative-spec.md": "plantillas/initiative-spec",
    "design-brief.md": "plantillas/product-design-brief",
    "design-spec.md": "plantillas/product-design-spec",
    "rfc.md": "plantillas/rfc", "adr.md": "plantillas/adr",
    "release-checklist.md": "plantillas/release-checklist",
    "impact-report.md": "plantillas/impact-report",
    "post-mortem.md": "plantillas/post-mortem",
    "cycle-close.md": "plantillas/cierre-de-ciclo",
  },
  heart: {
    ...RULES,
    "audit-an-agent.md": "guias/auditar-a-un-agente",
    "design-review.md": "guias/design-review",
    "design-system.md": { titulo: "Design rules an AI can read", partes: [
      ["sistema-de-diseno", ["## What agentic means", "## Which case are you in", "## What holds in all three cases"]],
      ["sistema-de-diseno/como-se-escribe-una-decision", ["## First, the whole why", "## The four parts of a rule", "## From the loose phrase to the rule", "## To copy"]],
      ["sistema-de-diseno/las-cuatro-capas", ["## What a script does"]],
      ["sistema-de-diseno/revisar-y-corregir", null],
      ["sistema-de-diseno/quien-hace-que", ["## The split by topic"]],
    ] },
    "rubrics.md": { titulo: "Product Design rubrics", partes: [["disciplinas/diseno/escalera-de-carrera-y-rubricas", ["## The four IC levels", "## The six competency dimensions", "## Detailed rubrics", "## Personal Development Plans (PDP)", "## Growing when an agent can do the task"]]] },
  },
};

const IDIOMAS = [
  { plugin: "plugin", content: "content", en: false, skills: SKILLS, zip: "cabeza-tripa-corazon.zip", grafico: "Gráfico",
    aviso: (de) => `Copia de ${de}. Se genera con herramientas/skills.js: los cambios van en el wiki.` },
  { plugin: "plugin-en", content: "content/en", en: true, skills: SKILLS_EN, zip: "head-guts-heart.zip", grafico: "Drawing",
    aviso: (de) => `Copy of ${de}. It's generated with herramientas/skills.js: changes go in the wiki.` },
];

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
function limpia(texto, vecinas, L) {
  return texto
    .replace(/^\*(Sección de|Section of) .*\*\n+/m, "")
    .replace(/^<!-- \/?plantilla -->\n?/gm, "")
    .replace(/^<!-- \/?tarjetas -->\n?|^!\[\]\(assets\/portadas\/[^)]*\)\n?/gm, "")
    .replace(/!\[([^\]]*)\]\(assets\/[^)]*\)/g, (_, alt) => `*${L.grafico}: ${alt}*`)
    .replace(/<br>/g, " · ")
    .replace(/\]\(#\/([^):]*)(?::([^)]*))?\)/g, (_, id, sec) => `](${vecinas[id] || SITIO + ruta(id, sec, L.en)})`)
    .replace(/\n{3,}/g, "\n\n").trim();
}
const baja = (t) => t.split("\n").reduce((o, l) => { if (l.startsWith("```")) o.b = !o.b; o.r.push(!o.b && nivel(l) ? "#" + l : l); return o; }, { r: [], b: false }).r.join("\n");

function arma(L, skill) {
  const mapa = L.skills[skill], vecinas = {}, sale = {}, pagina = (id) => lee(`${L.content}/${id}.md`);
  for (const [arch, f] of Object.entries(mapa)) if (typeof f === "string") vecinas[f] = arch;
  for (const [arch, f] of Object.entries(mapa)) {
    const de = typeof f === "string" ? [f] : f.partes.map((p) => p[0]);
    const cuerpo = typeof f === "string" ? pagina(f)
      : `# ${f.titulo}\n\n` + f.partes.map(([p, h]) => { const t = pagina(p); return h ? h.map((x) => seccion(t, x)).join("\n\n") : baja(t); }).join("\n\n");
    sale[arch] = `<!-- ${L.aviso(de.map((x) => `${L.content}/${x}.md`).join(", "))} -->\n\n${limpia(cuerpo, vecinas, L)}\n`;
  }
  return sale;
}

const revisa = process.argv.includes("--revisa"); let viejas = 0, total = 0;
const versiones = IDIOMAS.map((L) => JSON.parse(lee(`${L.plugin}/.claude-plugin/plugin.json`)).version);
if (new Set(versiones).size > 1) { console.error(`✗ Los plugins llevan versiones distintas: ${versiones.join(" y ")}`); viejas++; }
for (const L of IDIOMAS) for (const skill of Object.keys(L.skills)) {
  const dir = path.join(RAIZ, L.plugin, "skills", skill, "references"), sale = arma(L, skill), md = lee(`${L.plugin}/skills/${skill}/SKILL.md`);
  for (const r of new Set(md.match(/references\/[\w-]+\.md/g) || [])) if (!sale[r.slice(11)]) { console.error(`✗ ${skill}: SKILL.md cita ${r} y no existe`); viejas++; }
  for (const r of Object.keys(sale)) if (!md.includes(`references/${r}`)) console.warn(`· ${skill}: ${r} no se menciona en SKILL.md`);
  if (!revisa) { fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true }); }
  for (const [arch, t] of Object.entries(sale)) {
    total++; const f = path.join(dir, arch);
    if (!revisa) fs.writeFileSync(f, t);
    else if (!fs.existsSync(f) || fs.readFileSync(f, "utf8") !== t) { console.error(`✗ Desactualizado: ${L.plugin}/skills/${skill}/references/${arch}`); viejas++; }
  }
}
if (!revisa && !viejas) {
  const dist = path.join(RAIZ, "dist"); fs.rmSync(dist, { recursive: true, force: true }); fs.mkdirSync(dist);
  const zip = (salida, cwd, que) => execFileSync("zip", ["-qrX", path.join(dist, salida), ...que, "-x", "*.DS_Store"], { cwd });
  for (const L of IDIOMAS) {
    zip(L.zip, path.join(RAIZ, L.plugin), ["."]);
    for (const s of Object.keys(L.skills)) zip(`${s}.zip`, path.join(RAIZ, L.plugin, "skills"), [s]);
  }
}
const cuantas = IDIOMAS.reduce((n, L) => n + Object.keys(L.skills).length, 0);
console.log(viejas ? `\n${viejas} por corregir. Corre: node herramientas/skills.js` : `${total} referencias en ${cuantas} skills, en español y en inglés. ${revisa ? "Todo al día." : "ZIP listos en dist/."}`);
process.exit(viejas ? 1 : 0);
