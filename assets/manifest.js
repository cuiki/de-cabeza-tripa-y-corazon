/* ===========================================================================
   manifest.js — el mapa del sitio.
   Cada nodo: { id, title, section, navLabel?, overline?, children? }
   - id        → ruta hash (#/<id>) y archivo en content/<id>.md
   - section   → a qué parte pertenece (evidencia|desarrollo|disciplinas|plantillas|home)
   - portada   → true: no lleva menú lateral y su texto vive en content/<id>.html
   - menu      → parte del menú de arriba a la que pertenece ("marco" | "recursos").
                 El menú lateral muestra solo las páginas de esa parte
   - estado    → "probado" | "validar" | "nuevo" | "revision" | "inactivo". Nota interna: no se ve
                 en el sitio, salvo "inactivo", que invita a escribir la página. Los hijos
                 lo heredan; con estado: null, no aplica. "hijos"
                 fija el estado de las páginas de adentro sin marcar al padre.
   - va        → [id, encabezado]: el recurso vive en una sección de otra página
                 y el menú lleva directo ahí. No lleva archivo .md
   El router lee este árbol para construir nav, breadcrumb, prev/next y enlaces.
   Para AÑADIR una página nueva: agrega el nodo aquí y crea su .md en content/.
   =========================================================================== */
window.WIKI = {
  title: "Cabeza, Tripa y Corazón",
  complemento: "Producto",            // va junto al nombre, en chico. Vacío: no se muestra
  home: "inicio",
  // Menú de arriba, en orden. "menu" abre una parte; sin él, es una página suelta
  menu: [
    { title: "Inicio",   va: "inicio" },
    { title: "El marco", va: "sistema",    menu: "marco" },
    { title: "Recursos", va: "agentes", menu: "recursos" },
    { title: "Acerca",   va: "acerca" },
  ],
  repo: "https://github.com/cuiki/de-cabeza-tripa-y-corazon",      // el botón de GitHub en la barra de arriba
  // Logos de las herramientas: nombre como se escribe en las páginas -> archivo en assets/logos/.
  // De dónde salió cada uno está en assets/logos/LEEME.md. Sin logo, la tarjeta lleva su inicial.
  logos: {
    "Figma": "figma.svg", "FigJam": "figma.svg", "Figma Make": "figma.svg", "Figma Slides": "figma.svg", "Code Connect": "figma.svg",
    "Claude": "claude.svg", "Claude Design": "claude.svg", "Claude Code": "claude-code.svg", "ChatGPT": "chatgpt.svg", "Codex": "codex.svg",
    "Gemini": "gemini.svg", "Gemini Notebook": "notebooklm.svg", "Grok Build": "cursor.svg", "Cursor": "cursor.svg", "Lovable": "lovable.svg",
    "Dessn": "dessn.svg", "Paper": "paper.svg", "Inflight": "inflight.svg", "Storybook": "storybook.svg", "Maze": "maze.svg", "Useberry": "useberry.svg",
    "Granola": "granola.webp", "Wispr Flow": "wispr-flow.svg", "GitHub": "github.svg", "Midjourney": "midjourney.svg", "Slack": "slack.svg", "Zoom": "zoom.svg",
    "Looker": "looker.svg", "Amplitude": "amplitude.svg", "Xcode": "xcode.svg", "Google Meet": "google-meet.svg", "Atlassian Rovo": "atlassian.svg", "shadcn": "shadcn.svg",
  },
  // Por dónde escribirle al autor. Un canal vacío no se muestra.
  contacto: {
    correo: "hola@cuiki.com",
    linkedin: "https://www.linkedin.com/in/cuiki",
    github: "https://github.com/cuiki/de-cabeza-tripa-y-corazon/issues/new",
  },
  tree: [
    { id: "inicio", title: "Inicio", section: "home", portada: true },
    { id: "sistema", title: "El sistema", section: "home", menu: "marco" },
    { id: "personas-y-agentes", title: "Personas y agentes", section: "home", menu: "marco", estado: "nuevo" },
    {
      id: "evidencia",
      title: "Motor de Evidencia",
      section: "evidencia",
      navLabel: "Evidencia",
      menu: "marco",
      estado: "validar",
      children: [
        { id: "evidencia/fundamentos",                       title: "Fundamentos",                          section: "evidencia" },
        { id: "evidencia/tipos-de-research", estado: "probado",                 title: "Tipos de research",                    section: "evidencia" },
        { id: "evidencia/anatomia-del-plan-de-investigacion", title: "Anatomía del Plan de Investigación",  section: "evidencia" },
        { id: "evidencia/metodos-disponibles", estado: "probado",               title: "Métodos disponibles",                  section: "evidencia" },
        { id: "evidencia/ejecucion",                         title: "Ejecución",                            section: "evidencia" },
        { id: "evidencia/analisis",                          title: "Análisis",                             section: "evidencia" },
        { id: "evidencia/comunicacion",                      title: "Comunicación",                         section: "evidencia" },
        { id: "evidencia/estandares-de-calidad",             title: "Estándares de calidad",                section: "evidencia" },
        { id: "evidencia/anti-patrones-y-red-flags",         title: "Anti-patrones y red flags",            section: "evidencia" },
        { id: "evidencia/stack-de-herramientas", estado: "probado",             title: "Stack de herramientas",               section: "evidencia" },
        { id: "evidencia/conexion-con-el-marco-de-desarrollo", title: "Conexión con el Marco de Desarrollo", section: "evidencia" },
        { id: "evidencia/plantillas",                        title: "Plantillas",                          section: "evidencia" },
        { id: "evidencia/recursos-y-referencias", estado: null,            title: "Recursos y referencias",              section: "evidencia" },
        { id: "evidencia/glosario", estado: null,                          title: "Glosario",                            section: "evidencia" },
      ],
    },
    {
      id: "desarrollo",
      title: "Marco de Desarrollo",
      section: "desarrollo",
      navLabel: "Desarrollo",
      menu: "marco",
      estado: "validar",
      children: [
        { id: "desarrollo/el-mindset-dual-track-agile",                 title: "El Mindset: Dual-Track Agile",                     section: "desarrollo" },
        { id: "desarrollo/la-jerarquia-de-metricas", estado: "probado",                    title: "La jerarquía de métricas", section: "desarrollo" },
        { id: "desarrollo/la-cadencia-sprint-cooldown",                 title: "La Cadencia: Sprint + Cooldown",                  section: "desarrollo" },
        { id: "desarrollo/el-ciclo-de-las-5ds",                         title: "El Ciclo de las 5Ds",                            section: "desarrollo" },
        { id: "desarrollo/la-bifurcacion-discovery-vs-delivery",        title: "La Bifurcación: Discovery vs. Delivery",         section: "desarrollo" },
        { id: "desarrollo/el-initiative-spec",                          title: "El Initiative Spec", section: "desarrollo" },
        { id: "desarrollo/tipos-de-requerimientos-y-separacion-de-dominios", title: "Tipos de requerimientos y separación de dominios", section: "desarrollo" },
        { id: "desarrollo/matriz-de-responsabilidades-raci-por-fase",   title: "Matriz de Responsabilidades (RACI) por Fase",    section: "desarrollo" },
        { id: "desarrollo/mecanismos-de-validacion-y-control",          title: "Mecanismos de Validación y Control",             section: "desarrollo" },
        { id: "desarrollo/responsabilidad",                             title: "Responsabilidad",                                section: "desarrollo" },
        { id: "desarrollo/protocolos-de-memoria-tecnica",               title: "Protocolos de Memoria Técnica",                 section: "desarrollo" },
        { id: "desarrollo/red-flags",                                   title: "Red Flags", section: "desarrollo" },
        { id: "desarrollo/protocolo-de-urgencias",                      title: "Protocolo de Urgencias",                        section: "desarrollo" },
        { id: "desarrollo/glosario-operativo",                          title: "Glosario Operativo", section: "desarrollo" },
      ],
    },
    {
      id: "disciplinas",
      title: "Playbooks de Disciplina",
      section: "disciplinas",
      navLabel: "Disciplinas",
      menu: "marco",
      children: [
        { id: "disciplinas/diseno", estado: "validar", title: "Playbook: Diseño de Producto", navLabel: "Diseño de Producto", section: "disciplinas", children: [
          { id: "disciplinas/diseno/filosofia-y-principios",                title: "Filosofía y principios",                  section: "disciplinas" },
          { id: "disciplinas/diseno/el-metodo-de-diseno-de-producto",       title: "El método de Diseño de Producto",         section: "disciplinas" },
          { id: "disciplinas/diseno/agentic-design-system", estado: null,                 title: "Agentic Design System", section: "disciplinas" },
          { id: "disciplinas/diseno/stack-de-herramientas", estado: "validar",                 title: "Stack de herramientas",                   section: "disciplinas" },
          { id: "disciplinas/diseno/escalera-de-carrera-y-rubricas",        title: "Escalera de carrera y rúbricas",          section: "disciplinas" },
          { id: "disciplinas/diseno/reclutamiento",                         title: "Reclutamiento",                           section: "disciplinas" },
          { id: "disciplinas/diseno/cultura-y-liderazgo",                   title: "Cultura y liderazgo",                     section: "disciplinas" },
          { id: "disciplinas/diseno/metricas",                              title: "Métricas",                                section: "disciplinas" },
          { id: "disciplinas/diseno/roadmap-de-implementacion-del-playbook", title: "Roadmap de implementación del playbook", section: "disciplinas" },
          { id: "disciplinas/diseno/plantillas-guias-y-anexos", estado: null,             title: "Plantillas, guías y anexos",              section: "disciplinas" },
          { id: "disciplinas/diseno/glosario", estado: null,                              title: "Glosario",                               section: "disciplinas" },
        ] },
        { id: "disciplinas/ingenieria", estado: "inactivo", title: "Playbook: Ingeniería", navLabel: "Ingeniería", section: "disciplinas" },
        { id: "disciplinas/producto", estado: "inactivo", title: "Playbook: Producto", navLabel: "Producto", section: "disciplinas" },
        { id: "disciplinas/growth-data", estado: "inactivo", title: "Playbook: Growth y Data", navLabel: "Growth y Data", section: "disciplinas" },
        { id: "disciplinas/soporte", estado: "inactivo", title: "Playbook: Customer Success", navLabel: "Customer Success", section: "disciplinas" },
      ],
    },
    { id: "agentes", title: "Llévate el marco a tus agentes", navLabel: "Para tus agentes", section: "plantillas", menu: "recursos", estado: "nuevo" },
    {
      id: "plantillas",
      title: "Plantillas",
      section: "plantillas",
      navLabel: "Plantillas",
      hijos: "probado",
      menu: "recursos",
      children: [
        { id: "plantillas/la-mesa", estado: "nuevo",         title: "La mesa: quién decide qué", navLabel: "La mesa", section: "plantillas" },
        { id: "plantillas/initiative-spec", estado: "validar",          title: "Initiative Spec",                    section: "plantillas" },
        { id: "plantillas/opportunity-solution-tree", estado: "validar",title: "Opportunity Solution Tree",            section: "plantillas" },
        { id: "plantillas/prd", estado: "validar",                      title: "PRD",                                section: "plantillas" },
        { id: "plantillas/product-design-brief", estado: "validar",     title: "Product Design Brief",                 section: "plantillas" },
        { id: "plantillas/plan-de-investigacion", estado: "validar",    title: "Plan de Investigación",                section: "plantillas" },
        { id: "plantillas/research-brief",           title: "Research Brief",                       section: "plantillas" },
        { id: "plantillas/notas-de-sesion",          title: "Notas de Sesión",                      section: "plantillas" },
        { id: "plantillas/debrief-sintesis", estado: "validar",         title: "Debrief y Síntesis Rápida",            section: "plantillas" },
        { id: "plantillas/estrategia-de-analisis", estado: "validar",   title: "Estrategia de Análisis",               section: "plantillas" },
        { id: "plantillas/reporte-de-hallazgos", estado: "validar",     title: "Reporte de Hallazgos",                 section: "plantillas" },
        { id: "plantillas/product-design-spec", estado: "validar",      title: "Product Design Spec",                  section: "plantillas" },
        { id: "plantillas/rfc", estado: "validar",                      title: "RFC",                                section: "plantillas" },
        { id: "plantillas/spec-ingenieria", estado: "revision",          title: "Spec de Ingeniería",                   section: "plantillas" },
        { id: "plantillas/adr", estado: "validar",                      title: "ADR",                                section: "plantillas" },
        { id: "plantillas/pull-request", estado: "revision",             title: "Pull Request",                         section: "plantillas" },
        { id: "plantillas/diario-de-trabajo", estado: "revision",        title: "Diario de Trabajo",                    section: "plantillas" },
        { id: "plantillas/design-review-deck",       title: "Design Review Deck",                   section: "plantillas" },
        { id: "plantillas/release-checklist", estado: "validar",        title: "Release Checklist",                    section: "plantillas" },
        { id: "plantillas/impact-report", estado: "validar",            title: "Impact Report",                        section: "plantillas" },
        { id: "plantillas/post-mortem", estado: null,              title: "Post Mortem",                        section: "plantillas" },
        { id: "plantillas/cierre-de-ciclo", estado: "nuevo", title: "Cierre de ciclo",                    section: "plantillas" },
        { id: "plantillas/probing-questions",        title: "Probing Questions",                    section: "plantillas" },
        { id: "plantillas/guia-de-discusion",        title: "Guía de Discusión para Entrevista",    section: "plantillas" },
        { id: "plantillas/script-usabilidad",        title: "Script para Prueba de Usabilidad",     section: "plantillas" },
        { id: "plantillas/preguntas-dashboard",      title: "Preguntas para Investigación de Dashboard", section: "plantillas" },
      ],
    },
    {
      id: "guias",
      title: "Guías de proceso",
      section: "plantillas",
      navLabel: "Guías de proceso",
      menu: "recursos",
      hijos: "probado",
      children: [
        { id: "guias/auditar-a-un-agente", estado: "nuevo", title: "Cómo auditar el trabajo de un agente", section: "plantillas" },
        { id: "guias/design-review", estado: "validar",        title: "Cómo llevar un Design Review",          section: "plantillas" },
        { id: "guias/design-debt-review", estado: "validar",   title: "Cómo llevar un Design Debt Review",     section: "plantillas" },
        { id: "guias/design-critique",      title: "Cómo llevar un Design Critique informal", section: "plantillas" },
        { id: "guias/ost-paso-a-paso",      title: "Construir el OST paso a paso", va: ["plantillas/opportunity-solution-tree", "Cómo se construye el árbol"],          section: "plantillas" },
        { id: "guias/rice",                 title: "Priorizar con RICE", va: ["plantillas/opportunity-solution-tree", "¿Cómo se usa el RICE"],                    section: "plantillas" },
        { id: "guias/cadena-release",       title: "Cadena de aprobación del Release", va: ["plantillas/release-checklist", "Cadena de Aprobación"],      section: "plantillas" },
        { id: "guias/git-pr-changelog", estado: "revision",     title: "Git · Pull Requests · CHANGELOG · SemVer", section: "plantillas" },
        { id: "guias/sesion-research",      title: "Pre-flight, conducción y moderación", va: ["evidencia/ejecucion", ""],   section: "plantillas" },
        { id: "guias/anti-bias",            title: "Anti-bias checklist", va: ["evidencia/estandares-de-calidad", "Anti-bias checklist"],                   section: "plantillas" },
        { id: "guias/analisis-ciegas",      title: "Análisis a ciegas (procedimiento)", va: ["evidencia/analisis", "Análisis a ciegas"],     section: "plantillas" },
        { id: "guias/matriz-metodo",        title: "Matriz para elegir método de research", va: ["evidencia/metodos-disponibles", "Matriz de decisión: cómo elegir método"], section: "plantillas" },
      ],
    },
    {
      id: "craft",
      title: "Craft / especialidad",
      section: "plantillas",
      navLabel: "Craft / especialidad",
      menu: "recursos",
      hijos: "probado",
      children: [
        { id: "craft/catalogo-metodos",     title: "Catálogo de métodos de research", va: ["evidencia/metodos-disponibles", "Catálogo de métodos"],  section: "plantillas" },
        { id: "craft/tecnicas-analisis",    title: "Técnicas de análisis", va: ["evidencia/analisis", "Técnicas de análisis disponibles"],             section: "plantillas" },
        { id: "craft/workflows-de-diseno", estado: null,  title: "Workflows de diseño con IA",       section: "plantillas" },
        { id: "craft/ui-motion-microcopy", estado: "inactivo",  title: "Craft de UI, motion y microcopy", section: "plantillas" },
        { id: "craft/biblioteca-recursos", estado: null,  title: "Biblioteca de recursos",           section: "plantillas" },
      ],
    },
    { id: "acerca", title: "Acerca de este marco", navLabel: "Acerca", section: "home" },
  ],
};
