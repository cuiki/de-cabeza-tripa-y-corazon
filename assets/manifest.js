/* ===========================================================================
   manifest.js — el mapa del sitio.
   Cada nodo: { id, title, section, navLabel?, overline?, children? }
   - id        → ruta hash (#/<id>) y archivo en content/<id>.md
   - section   → a qué parte pertenece (evidencia|desarrollo|disciplinas|plantillas|home)
   - portada   → true: no lleva menú lateral y su texto vive en content/<id>.html
   - menu      → parte del menú de arriba a la que pertenece ("sistema" | "recursos").
                 El menú lateral muestra solo las páginas de esa parte
   - estado    → "probado" | "validar" | "nuevo" | "revision" | "inactivo". Nota interna: no se ve
                 en el sitio, salvo "inactivo", que invita a escribir la página. Los hijos
                 lo heredan; con estado: null, no aplica. "hijos"
                 fija el estado de las páginas de adentro sin marcar al padre.
   - color     → "azul" | "rosa": el color de la pared cuando la página abre con una escena,
                 para que la pared y el dibujo sean uno solo. Sin él, el de su pieza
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
    { title: "El sistema", va: "sistema", menu: "sistema" },
    { title: "Recursos", va: "recursos", menu: "recursos" },
    { title: "Acerca",   va: "acerca" },
  ],
  // Páginas que cambiaron de dirección: la de antes -> la de ahora. Un enlace viejo sigue llegando
  mudanzas: { "disciplinas/diseno/agentic-design-system": "sistema-de-diseno" },
  secciones: { "que-tan-firme-es-lo-que-sabemos": "que-tan-confiable-es-lo-que-sabemos" },      // secciones que cambiaron de nombre: un enlace de antes sigue llegando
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
    { id: "sistema", title: "Panorama del sistema", navLabel: "Panorama", section: "home", menu: "sistema" },
    { id: "lo-que-no-cambia", title: "Lo que no cambia", section: "home", menu: "sistema", estado: "nuevo" },
    {
      id: "evidencia",
      title: "Motor de Evidencia",
      section: "evidencia",
      navLabel: "Evidencia",
      menu: "sistema",
      estado: "validar",
      children: [
        { id: "evidencia/fundamentos",                       title: "Fundamentos",                          section: "evidencia" },
        { id: "evidencia/tipos-de-research", estado: "probado",                 title: "Tipos de investigación",                    section: "evidencia" },
        { id: "evidencia/anatomia-del-plan-de-investigacion", title: "Anatomía del Plan de Investigación",  section: "evidencia" },
        { id: "evidencia/metodos-disponibles", estado: "probado",               title: "Métodos disponibles",                  section: "evidencia" },
        { id: "evidencia/ejecucion",                         title: "Ejecución",                            section: "evidencia" },
        { id: "evidencia/analisis",                          title: "Análisis",                             section: "evidencia" },
        { id: "evidencia/comunicacion",                      title: "Comunicación",                         section: "evidencia" },
        { id: "evidencia/estandares-de-calidad",             title: "Estándares de calidad",                section: "evidencia" },
        { id: "evidencia/anti-patrones-y-red-flags",         title: "Anti-patrones y señales de alerta",            section: "evidencia" },
        { id: "evidencia/stack-de-herramientas", estado: "probado",             title: "Herramientas",               section: "evidencia" },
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
      menu: "sistema",
      estado: "validar",
      children: [
        { id: "desarrollo/el-mindset-dual-track-agile",                 title: "La mentalidad: dos carriles a la vez",                     section: "desarrollo" },
        { id: "desarrollo/la-jerarquia-de-metricas", estado: "probado",                    title: "La jerarquía de métricas", section: "desarrollo" },
        { id: "desarrollo/iniciativas", estado: "nuevo",                    title: "Iniciativas", section: "desarrollo" },
        { id: "desarrollo/la-cadencia-sprint-cooldown",                 title: "La cadencia: Sprint y semana de cierre",                  section: "desarrollo" },
        { id: "desarrollo/el-ciclo-de-las-5ds",                         title: "El Ciclo de las 5Ds",                            section: "desarrollo" },
        { id: "desarrollo/la-bifurcacion-discovery-vs-delivery",        title: "La bifurcación: exploración y construcción",         section: "desarrollo" },
        { id: "desarrollo/el-initiative-spec",                          title: "La Especificación de Iniciativa", section: "desarrollo" },
        { id: "desarrollo/tipos-de-requerimientos-y-separacion-de-dominios", title: "Tipos de requerimientos y separación de dominios", section: "desarrollo" },
        { id: "desarrollo/matriz-de-responsabilidades-raci-por-fase",   title: "Matriz de Responsabilidades (RACI) por Fase",    section: "desarrollo" },
        { id: "desarrollo/mecanismos-de-validacion-y-control",          title: "Mecanismos de Validación y Control",             section: "desarrollo" },
        { id: "desarrollo/responsabilidad",                             title: "Responsabilidad",                                section: "desarrollo" },
        { id: "desarrollo/protocolos-de-memoria-tecnica",               title: "Protocolos de Memoria Técnica",                 section: "desarrollo" },
        { id: "desarrollo/red-flags",                                   title: "Señales de alerta", section: "desarrollo" },
        { id: "desarrollo/protocolo-de-urgencias",                      title: "Protocolo de Urgencias",                        section: "desarrollo" },
        { id: "desarrollo/glosario-operativo",                          title: "Glosario Operativo", section: "desarrollo" },
      ],
    },
    {
      id: "disciplinas",
      title: "Manuales de Oficio",
      section: "disciplinas",
      navLabel: "Disciplinas",
      menu: "sistema",
      children: [
        { id: "disciplinas/diseno", estado: "validar", title: "Manual de Diseño de Producto", navLabel: "Diseño de Producto", section: "disciplinas", children: [
          { id: "disciplinas/diseno/filosofia-y-principios",                title: "Filosofía y principios",                  section: "disciplinas" },
          { id: "disciplinas/diseno/el-metodo-de-diseno-de-producto",       title: "El método de Diseño de Producto",         section: "disciplinas" },
          { id: "disciplinas/diseno/stack-de-herramientas", estado: "validar",                 title: "Herramientas",                   section: "disciplinas" },
          { id: "disciplinas/diseno/papel-en-el-sistema-de-diseno", estado: "nuevo", title: "El papel de Diseño en el sistema de diseño", navLabel: "Papel en el sistema de diseño", section: "disciplinas" },
          { id: "disciplinas/diseno/escalera-de-carrera-y-rubricas",        title: "Escalera de carrera y rúbricas",          section: "disciplinas" },
          { id: "disciplinas/diseno/reclutamiento",                         title: "Reclutamiento",                           section: "disciplinas" },
          { id: "disciplinas/diseno/cultura-y-liderazgo",                   title: "Cultura y liderazgo",                     section: "disciplinas" },
          { id: "disciplinas/diseno/metricas",                              title: "Métricas",                                section: "disciplinas" },
          { id: "disciplinas/diseno/roadmap-de-implementacion-del-playbook", title: "Plan de implementación del manual", section: "disciplinas" },
          { id: "disciplinas/diseno/plantillas-guias-y-anexos", estado: null,             title: "Plantillas, guías y anexos",              section: "disciplinas" },
          { id: "disciplinas/diseno/glosario", estado: null,                              title: "Glosario",                               section: "disciplinas" },
        ] },
        { id: "disciplinas/ingenieria", estado: "inactivo", title: "Manual de Ingeniería", navLabel: "Ingeniería", section: "disciplinas" },
        { id: "disciplinas/producto", estado: "inactivo", title: "Manual de Producto", navLabel: "Producto", section: "disciplinas" },
        { id: "disciplinas/growth-data", estado: "inactivo", title: "Manual de Growth y Data", navLabel: "Growth y Data", section: "disciplinas" },
        { id: "disciplinas/soporte", estado: "inactivo", title: "Manual de Customer Success", navLabel: "Customer Success", section: "disciplinas" },
      ],
    },
    {
      id: "base-compartida",
      title: "Base compartida",
      section: "home",
      menu: "sistema",
      children: [
        { id: "personas-y-agentes", title: "Personas y agentes", section: "home", estado: "nuevo" },
        { id: "plantillas/la-mesa", estado: "nuevo",         title: "La mesa: quién decide qué", navLabel: "La mesa", section: "plantillas" },
        { id: "sistema-de-diseno", estado: "nuevo", title: "Sistema de diseño", section: "home", children: [
          { id: "sistema-de-diseno/como-se-escribe-una-decision", title: "Cómo se escribe una decisión", navLabel: "Escribir una decisión", section: "home" },
          { id: "sistema-de-diseno/las-cuatro-capas", title: "Las cuatro capas", section: "home" },
          { id: "sistema-de-diseno/empezar-de-cero", title: "Si no tienes: empezar de cero", navLabel: "Si no tienes", section: "home" },
          { id: "sistema-de-diseno/ponerlo-al-dia", title: "Si se quedó corto: ponerlo al día", navLabel: "Si se quedó corto", section: "home" },
          { id: "sistema-de-diseno/volverlo-agentico", title: "Si ya es robusto: volverlo agéntico", navLabel: "Si ya es robusto", section: "home" },
          { id: "sistema-de-diseno/revisar-y-corregir", title: "Revisar y corregir", section: "home" },
          { id: "sistema-de-diseno/quien-hace-que", title: "Quién hace qué", section: "home" },
          { id: "sistema-de-diseno/que-tan-probado-esta", estado: null, title: "Qué tan probado está y de dónde sale", navLabel: "Qué tan probado está", section: "home" },
        ] },
      ],
    },
    { id: "recursos", title: "Recursos", navLabel: "Panorama", section: "plantillas", menu: "recursos", color: "rosa" },
    { id: "agentes", title: "Llévate el sistema a tus agentes", navLabel: "Para tus agentes", section: "plantillas", menu: "recursos", estado: "nuevo" },
    {
      id: "plantillas",
      title: "Plantillas",
      section: "plantillas",
      navLabel: "Plantillas",
      hijos: "probado",
      menu: "recursos",
      children: [
        { id: "plantillas/mesa", title: "La mesa: quién decide qué", navLabel: "La mesa", va: ["plantillas/la-mesa", ""], section: "plantillas" },
        { id: "plantillas/initiative-spec", estado: "validar",          title: "Especificación de Iniciativa",                    section: "plantillas" },
        { id: "plantillas/opportunity-solution-tree", estado: "validar",title: "Árbol de Oportunidades",            section: "plantillas" },
        { id: "plantillas/prd", estado: "validar",                      title: "PRD",                                section: "plantillas" },
        { id: "plantillas/product-design-brief", estado: "validar",     title: "Resumen de Diseño",                 section: "plantillas" },
        { id: "plantillas/plan-de-investigacion", estado: "validar",    title: "Plan de Investigación",                section: "plantillas" },
        { id: "plantillas/research-brief",           title: "Ficha de Prueba",                       section: "plantillas" },
        { id: "plantillas/notas-de-sesion",          title: "Notas de Sesión",                      section: "plantillas" },
        { id: "plantillas/debrief-sintesis", estado: "validar",         title: "Repaso y síntesis rápida",            section: "plantillas" },
        { id: "plantillas/estrategia-de-analisis", estado: "validar",   title: "Estrategia de Análisis",               section: "plantillas" },
        { id: "plantillas/reporte-de-hallazgos", estado: "validar",     title: "Reporte de Hallazgos",                 section: "plantillas" },
        { id: "plantillas/product-design-spec", estado: "validar",      title: "Especificación de Diseño",                  section: "plantillas" },
        { id: "plantillas/rfc", estado: "validar",                      title: "RFC",                                section: "plantillas" },
        { id: "plantillas/spec-ingenieria", estado: "revision",          title: "Especificación de Ingeniería",                   section: "plantillas" },
        { id: "plantillas/adr", estado: "validar",                      title: "ADR",                                section: "plantillas" },
        { id: "plantillas/pull-request", estado: "revision",             title: "Pull Request",                         section: "plantillas" },
        { id: "plantillas/diario-de-trabajo", estado: "revision",        title: "Diario de Trabajo",                    section: "plantillas" },
        { id: "plantillas/design-review-deck",       title: "Presentación de Revisión de Diseño",                   section: "plantillas" },
        { id: "plantillas/release-checklist", estado: "validar",        title: "Lista de Lanzamiento",                    section: "plantillas" },
        { id: "plantillas/impact-report", estado: "validar",            title: "Reporte de Impacto",                        section: "plantillas" },
        { id: "plantillas/post-mortem", estado: null,              title: "Post Mortem",                        section: "plantillas" },
        { id: "plantillas/bitacora-del-equipo", estado: "nuevo", title: "Bitácora del equipo",            section: "plantillas" },
        { id: "plantillas/cierre-de-ciclo", estado: "nuevo", title: "Cierre de ciclo",                    section: "plantillas" },
        { id: "plantillas/probing-questions",        title: "Preguntas para Profundizar",                    section: "plantillas" },
        { id: "plantillas/guia-de-discusion",        title: "Guía de Discusión para Entrevista",    section: "plantillas" },
        { id: "plantillas/script-usabilidad",        title: "Guion para Prueba de Usabilidad",     section: "plantillas" },
        { id: "plantillas/preguntas-dashboard",      title: "Preguntas para investigar un tablero", section: "plantillas" },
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
        { id: "guias/explicar-una-decision", estado: "nuevo", title: "Cómo presentarle una decisión a quien la toma", section: "plantillas" },
        { id: "guias/design-review", estado: "validar",        title: "Cómo llevar una revisión de diseño",          section: "plantillas" },
        { id: "guias/design-debt-review", estado: "validar",   title: "Cómo llevar una Revisión de Deuda de Diseño",     section: "plantillas" },
        { id: "guias/design-critique",      title: "Cómo llevar una crítica de diseño informal", section: "plantillas" },
        { id: "guias/ost-paso-a-paso",      title: "Construir el árbol paso a paso", va: ["plantillas/opportunity-solution-tree", "Cómo se construye el árbol"],          section: "plantillas" },
        { id: "guias/rice",                 title: "Priorizar con RICE", va: ["plantillas/opportunity-solution-tree", "¿Cómo se usa el puntaje RICE"],                    section: "plantillas" },
        { id: "guias/cadena-release",       title: "Cadena de aprobación del lanzamiento", va: ["plantillas/release-checklist", "Cadena de Aprobación"],      section: "plantillas" },
        { id: "guias/git-pr-changelog", estado: "revision",     title: "Git · Pull Requests · CHANGELOG · SemVer", section: "plantillas" },
        { id: "guias/sesion-research",      title: "Revisión previa, conducción y moderación", va: ["evidencia/ejecucion", ""],   section: "plantillas" },
        { id: "guias/anti-bias",            title: "Lista de revisión contra sesgos", va: ["evidencia/estandares-de-calidad", "Lista de revisión contra sesgos"],                   section: "plantillas" },
        { id: "guias/analisis-ciegas",      title: "Análisis a ciegas (procedimiento)", va: ["evidencia/analisis", "Análisis a ciegas"],     section: "plantillas" },
        { id: "guias/matriz-metodo",        title: "Matriz para elegir método", va: ["evidencia/metodos-disponibles", "Matriz de decisión: cómo elegir método"], section: "plantillas" },
      ],
    },
    {
      id: "craft",
      title: "Especialidad",
      section: "plantillas",
      navLabel: "Especialidad",
      menu: "recursos",
      hijos: "probado",
      children: [
        { id: "craft/catalogo-metodos",     title: "Catálogo de métodos", va: ["evidencia/metodos-disponibles", "Catálogo de métodos"],  section: "plantillas" },
        { id: "craft/tecnicas-analisis",    title: "Técnicas de análisis", va: ["evidencia/analisis", "Técnicas de análisis disponibles"],             section: "plantillas" },
        { id: "craft/workflows-de-diseno", estado: null,  title: "Flujos de trabajo de diseño con IA",       section: "plantillas" },
        { id: "craft/ui-motion-microcopy", estado: "inactivo",  title: "Oficio de UI, movimiento y textos de interfaz", section: "plantillas" },
        { id: "craft/biblioteca-recursos", estado: null,  title: "Biblioteca de recursos",           section: "plantillas" },
      ],
    },
    { id: "acerca", title: "Acerca de este sistema", navLabel: "Acerca", section: "home", color: "azul" },
  ],
};
