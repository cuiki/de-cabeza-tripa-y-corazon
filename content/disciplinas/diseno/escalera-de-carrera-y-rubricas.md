# Escalera de carrera y rúbricas

*Sección de [Playbook: Diseño de Producto](#/disciplinas/diseno)*

## Los cuatro niveles IC

Hay **cuatro niveles en el track de Individual Contributor (IC)**. El track de Manager se activa cuando haya 3+ ICs en el equipo.

![Cuatro escalones, cada uno más alto que el anterior. PD I alcanza su feature; PD II, su área del producto; Senior PD, el producto completo, y Lead PD, el negocio completo.](assets/graficos/cuatro-niveles.svg)

| Nivel | Foco principal | Impacto |
| --- | --- | --- |
| PD I | Aprende el oficio. Ejecuta bajo supervisión. Construye craft. | En su feature |
| PD II | Ejecuta autónomo. Toma decisiones de diseño con criterio. | En su área del producto |
| Senior PD | Influye sin autoridad. Sus decisiones cambian decisiones del equipo. | En el producto completo |
| Lead PD | Define estrategia de la función. Construye músculo en otros. | En el negocio completo |

### Por qué 4 niveles

- Con más, parece que subes más rápido, pero se inflan los títulos y se discute sin fin si alguien es "Lead PD o Staff". Con 1 a 4 diseñadores, tanto detalle cuesta más de lo que aporta.
- Con menos (2 o 3), el salto entre niveles es tan grande que la gente pasa años sin sentir que avanza.
- 4 es lo que Designer Fund recomienda para startups en growth-stage temprana.

### Niveles que se activan después

- **Staff Product Designer (nivel IC futuro):** se activa cuando exista al menos un Lead PD maduro y haga falta un IC con scope multi-producto.
- **Design Manager (track manager):** se activa cuando haya 3+ ICs reportando. Si llegan los 3 diseñadores y todavía no hay un Lead PD listo para promover, se contrata un M1 externo o un Lead.

### Un Lead puede pasar a manager

Un Lead con interés y aptitud para gestionar personas puede pasar al track de manager sin un título nuevo. Ya da mentoría, ya influye en decisiones de la organización y ya conoce el negocio. El cambio lo decide la persona.

## Las seis dimensiones de competencia

Las rúbricas evalúan cada nivel en estas seis dimensiones. Una persona puede ser fuerte en unas y débil en otras.

| Dimensión | Qué mide |
| --- | --- |
| Product Thinking | User understanding · business understanding · product strategy |
| Craft & Execution | Interaction design · visual design · prototyping · design systems |
| Research & Evidence | Capacidad de aplicar el Motor de Evidencia: hacer las preguntas correctas, escoger método, conducir con rigor, traducir hallazgos en decisiones. Especial atención a remoción de sesgos. |
| Collaboration & Influence | Cross-functional collaboration · communication · influence without authority · feedback culture |
| AI Fluency & Systems Thinking | AI tooling fluency · systems thinking · design system contribution · encoding decisions |
| Drive & Self-Awareness | Ownership · learning velocity · self-awareness · resilience |

> **Por qué Research va aparte.** Donde el research todavía no es una práctica establecida, esconderlo dentro de "product thinking" hace que se siga relegando. Como dimensión propia, se puede evaluar.

## Rúbricas detalladas

Cada celda describe lo que se espera *observar* en un diseñador de ese nivel. Si un diseñador en PD II no demuestra el comportamiento de la celda PD II en Product Thinking, hay un gap concreto que entra a su PDP.

### Cómo leerlas

- Cada nivel asume que se cumplen todas las celdas del nivel anterior.
- Si una persona cumple algunas celdas de un nivel superior pero no todas, está "in transit". Eso sirve para el PDP, pero no alcanza para una promoción.
- Promoción a un nivel requiere demostrar consistentemente todas las celdas de ese nivel durante al menos 2 trimestres consecutivos.

<!-- tarjetas -->

### Product Thinking

![](assets/portadas/dimension-product-thinking.svg)

Entender el problema de negocio y de usuario, convertirlo en estrategia de producto y conectar las decisiones de diseño con métricas del negocio. Subcategorías: *user understanding*, *business understanding*, *product strategy*.

| Nivel | Comportamientos esperados |
| --- | --- |
| PD I | Entiende a los usuarios de su feature en términos básicos: quiénes son, qué tareas realizan, qué problemas tienen. Conoce las metas del producto a alto nivel. Hace decisiones de diseño que respetan esas metas pero no las cuestiona. Pregunta "por qué" cuando algo no encaja y no inventa la respuesta. |
| PD II | Entiende sólidamente a los usuarios de su área del producto y puede explicar sus necesidades sin recurrir a estereotipos. Conoce las métricas clave del producto y puede conectar el trabajo de diseño con al menos una métrica de negocio. Contribuye al roadmap táctico con propuestas basadas en lo que ve en el producto. |
| Senior PD | Es la persona del equipo que mejor entiende a los usuarios del módulo del que es responsable. Identifica oportunidades que el resto del equipo no ve. Influye en el roadmap estratégico con propuestas respaldadas por evidencia. Puede defender una decisión de producto frente a stakeholders senior con lenguaje de negocio (retención, conversión, costo, ingreso). |
| Lead PD | Identifica oportunidades en todo el negocio, más allá del producto. Influye en la estrategia de la compañía además del roadmap del trimestre. Puede sentarse en una conversación con liderazgo ejecutivo o con el board y articular cómo el diseño contribuye al crecimiento. Identifica gaps de producto que ni el PM había visto. |

### Craft & Execution

![](assets/portadas/dimension-craft.svg)

Habilidad técnica para diseñar interfaces que resuelven el problema de forma usable, accesible y visualmente coherente. Incluye dominio del Design System y capacidad de prototipado. Subcategorías: *interaction design*, *visual design*, *prototyping*, *design systems*.

| Nivel | Comportamientos esperados |
| --- | --- |
| PD I | Aplica correctamente patrones básicos de UX (jerarquía visual, navegación, formularios, feedback al usuario). Usa los componentes del Design System tal cual existen. Produce wireframes y mockups limpios, con o sin IA. Sus prototipos son estáticos o de click-through básico. Reconoce cuando algo "no se ve bien" pero no siempre puede articular por qué. Antes de delegar un tipo de pieza, ya la hizo al menos una vez a mano. |
| PD II | Domina los patrones comunes de UX para web/mobile. Sabe cuándo divergir del Design System y lo justifica con razonamiento sólido. Sus prototipos son navegables y permiten test de usabilidad. Su craft visual es consistentemente sólido: tipografía, color, espaciado, microinteracciones. Sus diseños incluyen estados (loading, empty, error) sin necesidad de que se le pidan. Revisa lo que produce un agente y encuentra lo que la regla no marca: que se ve correcto y nadie lo va a entender. |
| Senior PD | Es el referente de craft del equipo. Diseña interacciones complejas (multi-step, condicionales, async) con elegancia. Contribuye componentes nuevos al Design System con metadata completa. Sus prototipos son funcionales con datos reales. Identifica deuda visual que nadie más ve y la prioriza. Escribe las reglas contra las que se revisa el trabajo de personas y agentes. Su trabajo eleva el estándar del equipo. |
| Lead PD | Define la dirección visual y de interacción del producto completo. Innova en patrones que nadie más en la categoría ha resuelto. Es citado por otros como referencia de craft. Su trabajo tiene "huella" reconocible. Construye prototipos con código cuando hace falta. Forma a otros diseñadores en craft a través de critique y mentoría directa. Cuida que el producto siga teniendo carácter cuando casi todo se puede generar. |

### Research & Evidence

![](assets/portadas/dimension-research.svg)

Hacer las preguntas correctas, escoger el método adecuado, conducir la investigación con rigor y convertir los hallazgos en decisiones que cambien el producto, con mucho cuidado de quitar sesgos. Subcategorías: *research methods*, *insights synthesis*, *bias removal*, *evidence-based decision making*.

| Nivel | Comportamientos esperados |
| --- | --- |
| PD I | Asiste a sesiones de research que otros conducen. Toma notas útiles. Lee reportes de research previos y los aplica a su trabajo. Pregunta por evidencia cuando va a tomar una decisión importante. Reconoce cuando una decisión se está tomando por opinión, y distingue una fuente de algo que contestó una IA. |
| PD II | Conduce entrevistas de usuarios y tests de usabilidad bajo guía mínima. Sabe diseñar un test de Maze que produce señal útil. Sintetiza hallazgos en 3 a 5 insights accionables. Distingue entre "el usuario dijo X" y "el usuario necesita Y". Detecta su propio sesgo de confirmación cuando alguien se lo señala. Usa agentes para ordenar y etiquetar, y sigue al menos tres hallazgos hasta la cita original antes de presentarlos. |
| Senior PD | Diseña estudios completos: define la pregunta, escoge el método, recluta participantes, conduce, sintetiza. Usa al menos tres métodos distintos con criterio (cuándo entrevista, cuándo test no moderado, cuándo análisis de comportamiento en producto). Detecta sesgos en su propia investigación antes de presentarla. Sabe usar un agente como segundo codificador sin contarle qué espera encontrar. Sus reportes de research cambian decisiones del equipo de forma trazable. |
| Lead PD | Define la estrategia de research del producto: qué se investiga, cuándo, cómo y quién participa. Construye el músculo de research del equipo, incluyendo el de personas no-diseñadoras (Data & Analytics, Customer Success). Identifica cuando la organización está tomando decisiones sin evidencia y la confronta constructivamente. Conecta hallazgos de research con decisiones de negocio que mueven métricas. Define qué tan firme tiene que ser la evidencia para cada tipo de decisión. |

Qué método usar, cómo mitigar el sesgo y cómo analizar a ciegas está en el Motor de Evidencia: [métodos](#/evidencia/metodos-disponibles), [mitigación de sesgo](#/evidencia/ejecucion) y [análisis a ciegas](#/guias/analisis-ciegas).

### Collaboration & Influence

![](assets/portadas/dimension-collaboration.svg)

Cómo se trabaja con el resto del equipo: dar y recibir feedback, manejar desacuerdos, construir relaciones, comunicar trade-offs, manejar stakeholders sin pasarse de los límites del rol. Subcategorías: *cross-functional collaboration*, *communication*, *influence without authority*, *feedback culture*.

| Nivel | Comportamientos esperados |
| --- | --- |
| PD I | Trabaja bien con su equipo inmediato. Pide feedback regularmente. Es fácil de gestionar. No se brinca autoridad: si tiene una idea que afecta a otro equipo, la lleva primero a su líder. Reconoce cuando no entiende algo y pregunta sin pena. |
| PD II | Colabora efectivamente con devs y PMs cross-feature. Comunica decisiones de diseño con claridad y razonamiento. Recibe feedback difícil sin defensividad y lo procesa. Maneja desacuerdos sin escalarlos prematuramente. Da feedback útil a juniors sin imponerse. |
| Senior PD | Es la persona del equipo con la que todos quieren trabajar. Maneja stakeholders senior sin perder su criterio profesional. Influye en decisiones del producto sin tener autoridad formal. Construye relaciones de confianza con ingeniería: los devs confían en que sus diseños son implementables y bien pensados. Modera tensiones del equipo de forma constructiva. |
| Lead PD | Influye en la cultura de toda la organización, más allá de su propio equipo. Modela la conversación de feedback que el resto adopta. Representa la función de diseño en conversaciones de leadership sin perder autoridad técnica. Resuelve conflictos cross-funcionales que escalaron porque otros no pudieron. Construye trust suficiente para tener "high-judgement conversations" con fundadores. |

### AI Fluency & Systems Thinking

![](assets/portadas/dimension-ai-fluency.svg)

Es lo que distingue a este playbook. Incluye usar con fluidez herramientas de IA para diseño, dirigir y auditar agentes, codificar decisiones como reglas, contribuir al Agentic Design System y pensar en sistemas. Subcategorías: *AI tooling fluency*, *systems thinking*, *design system contribution*, *encoding decisions*.

| Nivel | Comportamientos esperados |
| --- | --- |
| PD I | Usa al menos una herramienta de IA en su workflow diario (Claude, ChatGPT, Grok Build, Figma Make). Sabe escribir prompts básicos que producen resultados útiles. Entiende la diferencia entre "preguntarle a una IA" y "darle contexto a una IA". Consume el Design System como usuario, no lo cuestiona. Revisa lo que le entrega un agente antes de compartirlo y puede explicar cada decisión como suya. |
| PD II | Tiene un workflow con IA integrado: usa IA para investigación previa, exploración de ideas, generación de variantes, redacción de copy, síntesis de notas. Sabe identificar cuándo IA es la herramienta correcta y cuándo no. Construye prototipos con asistencia de IA (Figma Make, Lovable, v0) cuando acelera el aprendizaje. Le da a un agente tareas completas, con su límite y su regla, y audita una muestra. Contribuye al Design System reportando drift y proponiendo componentes nuevos. |
| Senior PD | Codifica decisiones de diseño en sistemas, además de archivos. Usa Grok Build (antes Cursor) o equivalente para navegar y modificar codebase con asistencia de IA. Entiende cómo funciona el Agentic Design System y puede mantener la metadata de componentes. Dirige a varios agentes a la vez sin que se le acumulen los votos en espera. Lo que corrige dos veces lo vuelve regla. Identifica oportunidades de automatización en el workflow del equipo. Piensa en sistemas: ve patrones donde otros ven instancias aisladas. |
| Lead PD | Define la estrategia de IA del equipo de diseño: qué herramientas, cómo se evalúan, cómo se integran al workflow. Es el dueño técnico del Agentic Design System: la metadata, las skills, los auditors, los reportes. Construye infraestructura que otros consumen. Decide, con PM y EM, qué puede hacer un agente solo en diseño y cuándo esa lista crece o se encoge. Su pensamiento sistémico cruza el límite entre DesignOps y DevOps de forma fluida. Está al día con la frontera de la disciplina. |

### Drive & Self-Awareness

![](assets/portadas/dimension-drive.svg)

Cómo el diseñador opera consigo mismo: ownership, capacidad de aprender, manejo de la incertidumbre, conocimiento de sus fortalezas y debilidades, disposición a recibir feedback difícil. Se evalúan comportamientos observables, no la personalidad. Subcategorías: *ownership*, *learning velocity*, *self-awareness*, *resilience*.

| Nivel | Comportamientos esperados |
| --- | --- |
| PD I | Toma ownership de su trabajo: si algo se rompe, lo arregla. Es curioso, hace preguntas, lee lo que se le recomienda. Conoce sus áreas de mayor debilidad y trabaja activamente en ellas. Recibe feedback sin tomarlo personalmente. Cumple los compromisos que asume. |
| PD II | Toma ownership más allá de su tarea: si ve un problema en otro feature, lo levanta. Aprende continuamente: lee, sigue a referentes, prueba herramientas nuevas. Sabe cuándo pedir ayuda y cuándo resolver solo. Es honesto sobre lo que no sabe. Recupera bien de proyectos que no salieron como esperaba. |
| Senior PD | Es donde los problemas van a morir: cuando algo está atorado, otros recurren a esta persona. Aprende rápido en territorio nuevo. Su autoconocimiento es alto: puede articular sus fortalezas y debilidades sin defensividad ni falsa modestia. Pide feedback proactivamente y actúa sobre él. Mantiene calidad de juicio bajo presión. |
| Lead PD | Modela el comportamiento que quiere ver en el equipo. Su autoconocimiento le permite ajustar su estilo según la situación y la persona. Toma decisiones difíciles que protegen al equipo aunque cuesten políticamente. Su drive se contagia sin ser agresivo. No se quema porque entiende la diferencia entre urgencia real y urgencia percibida. |

<!-- /tarjetas -->

## Cómo se evalúa el progreso

Se combinan dos modelos: las [rúbricas detalladas](#/disciplinas/diseno/escalera-de-carrera-y-rubricas:rubricas-detalladas) (qué se observa) y los **cuatro pilares de Mike Davidson** (cómo se pondera).

### Los cuatro pilares

![Un templo con cuatro columnas del mismo ancho, 25% cada una: Getting Things Done, Creating Strong Relationships, Improving the Team y Technical Skills, Empathy & Vision. Cada una dice qué dimensiones entran.](assets/graficos/cuatro-pilares.svg)

Cada pilar pesa 25%, sin importar el nivel. Es a propósito: ninguno alcanza solo para promover, y la técnica pesa lo mismo que construir relaciones o mejorar al equipo.

**Pilar 1 · Getting Things Done (25%).** ¿Hace lo que dice que va a hacer? ¿Va la milla extra para completar trabajo que necesita completarse? ¿Es donde los problemas van a morir? Mide qué tan confiable es y cuánto produce. Aquí entran las rúbricas de Drive & Self-Awareness y la parte de ejecución de Craft & Execution.

**Pilar 2 · Creating Strong Relationships (25%).** ¿Los devs quieren trabajar con esta persona? ¿Los stakeholders cross-funcionales la buscan o la evitan? Aquí entran las rúbricas de Collaboration & Influence y partes de Drive & Self-Awareness.

**Pilar 3 · Improving the Team (25%).** ¿Hace mejor a las personas a su alrededor? ¿Comparte conocimiento? ¿Mentoriza? ¿Contribuye al DS o a los rituales? ¿Recluta? Aquí entran partes de Collaboration & Influence, AI Fluency & Systems Thinking cuando construye herramientas que otros usan, y en general lo que hace un Lead.

**Pilar 4 · Technical Skills, Empathy & Vision (25%).** Las habilidades individuales del oficio. Aquí entran las rúbricas de Product Thinking, Craft & Execution, Research & Evidence y AI Fluency & Systems Thinking como usuario.

### Por qué se dividen así

Si no se pondera, el pilar 4 acaba pesando como 70%, porque la técnica es lo que más se ve. Eso premia al lobo solitario brillante y castiga a quien conecta. Aquí se premia también a quien construye relaciones, mejora al equipo y entrega, además de a quien dibuja bonito. En un equipo pequeño, una sola persona aislada puede atorar a toda la organización.

## Cadencia de evaluación

| Frecuencia | Quién | Qué se hace |
| --- | --- | --- |
| Trimestral | Self-assessment del diseñador | El diseñador llena una versión simple de la rúbrica de su nivel target, en formato semáforo (cumplo / en progreso / no aún), con ejemplos concretos. |
| Trimestral | Evaluación 1:1 con manager | Manager revisa el self-assessment, contrasta con su observación, conversa con el diseñador sobre gaps y acuerdan focos del siguiente trimestre. |
| Semestral | Manager review formal | Evaluación más estructurada: rúbricas completas, los 4 pilares ponderados, decisiones sobre PDP del semestre. |
| Anual | Calibración de niveles | Conversación entre PM, coach externo (si lo hay) y liderazgo ejecutivo para confirmar el nivel asignado a cada diseñador y discutir promociones. |

## Documentación de la evaluación

Cada ciclo de evaluación produce dos documentos:

**Evaluation Snapshot.** Una página con el estado de cada dimensión (verde/amarillo/rojo), los 4 pilares en escala 1 a 5, y un párrafo de comentario integrado.

**PDP del siguiente periodo.** Los 2 a 3 focos de desarrollo acordados, las acciones concretas para cada uno, los resultados esperados y cómo se va a medir.

Qué lleva cada uno está en [Plantillas, guías y anexos](#/disciplinas/diseno/plantillas-guias-y-anexos).

## Planes de Desarrollo Individual (PDPs)

Con las rúbricas y las evaluaciones se arma el **Plan de Desarrollo Individual (PDP)** de cada diseñador. Va aparte de este playbook: es un documento privado entre el diseñador y su manager.

### Qué contiene un PDP

- El nivel actual del diseñador y el nivel target.
- Baseline contra las 6 dimensiones de competencia, en formato semáforo.
- 2 a 3 focos de desarrollo para el trimestre, alineados con las dimensiones donde existen los gaps más relevantes.
- Acciones concretas para cada foco ("mejorar comunicación" es vago; "presentar 2 design reviews al equipo de growth en el trimestre con el formato del playbook" es una acción).
- Resultados esperados y cómo se van a observar.
- Soporte que el diseñador necesita del manager o de la organización para lograrlo.

### Cadencia

- Un PDP nuevo cada trimestre, en la primera semana del trimestre, basado en la evaluación del trimestre anterior.
- Revisión informal mensual durante las 1:1s con el manager.
- Cierre formal y nuevo PDP al inicio del siguiente trimestre.

### Quién facilita el primer PDP

- Para diseñadores que llevan tiempo en la organización, el manager directo facilita el PDP usando este playbook como referencia.
- Para nuevos hires, el primer PDP se construye en las primeras 2 semanas, basado en lo observado en el proceso de entrevistas y los primeros días en el equipo.
- Si hay un coach externo, ayuda a que los PDPs sean consistentes con las rúbricas y los principios, y apoya al manager en la calibración.

Para una evaluación más completa que la trimestral, mira [cómo se arma un scorecard formal](#/disciplinas/diseno/cultura-y-liderazgo:como-se-arma-un-scorecard-formal).

## Reclutamiento

Este es el plan para que el primer hire de diseño no se haga al vapor.

### Definir el perfil con un mes de anticipación

Antes de abrir la posición, el PM y el equipo de diseño actual responden:

1. ¿Qué dimensión de la rúbrica es la más débil del equipo hoy? (Esa es la dimensión donde el hire debe ser fuerte.)
2. ¿En qué nivel queremos que entre? (Generalmente PD II o Senior PD en las primeras contrataciones de la función; evitar PD I hasta que haya un Senior PD+ que pueda mentorizarlo, evitar Lead PD hasta que el equipo pueda darle scope real.)
3. ¿Es generalista o especialista? (Las primeras contrataciones casi siempre generalistas; especialistas después.)
4. ¿Hay restricciones de ubicación, idioma, zona horaria, modalidad?

### Pipeline de sourcing

No esperes a que lleguen las candidaturas.

- **Red personal del equipo** (warm intros, mejor señal/ruido).
- **Comunidades locales de diseño** (capítulos de Friends of Figma, Interaction Design Foundation, meetups regionales): buena señal y warm intros.
- **Búsqueda activa en LinkedIn:** identificar de 20 a 30 perfiles que cumplan y escribirles de forma personal.
- **Referidos del equipo** con bono explícito.
- **Bootcamps locales** para roles PD I, cuando llegue el momento.

### Panel de entrevistas estructurado (4 etapas)

Adaptado de los interview panels documentados en la biblioteca de Open Design Docs (Junior, PD II, Senior, Lead, Staff y Principal interview panels).

<!-- tarjetas -->

#### Screening

![](assets/portadas/etapa-screening.svg)

*Etapa 1 · 45 min, con manager o líder de diseño*

**Objetivo:** validar fit cultural básico, motivación, claridad de carrera, experiencia general.

**Preguntas tipo:**

- *¿Por qué quieres trabajar en este equipo?*
- *Cuéntame del proyecto del que estás más orgulloso.*
- *¿Qué hiciste tú específicamente?*
- *¿Cómo describes tu relación con la IA en tu trabajo de diseño actual?*
- *¿Qué te frustra del estado actual de la industria del diseño?*
- *Filtros: salario, ubicación, fecha de disponibilidad.*

#### Portfolio Deep Dive

![](assets/portadas/etapa-portafolio.svg)

*Etapa 2 · 60 min, con líder de diseño + 1 dev*

**Objetivo:** evaluar craft, product thinking, capacidad de articular decisiones.

El candidato presenta 1 a 2 proyectos en profundidad. Las preguntas van a:

- *¿Cuál era el problema real de negocio?*
- *¿Qué decisiones difíciles tomaste? ¿Qué descartaste?*
- *¿Cómo medías el éxito? ¿Lo lograste?*
- *Si lo volvieras a hacer, ¿qué cambiarías?*
- *¿Qué hizo el equipo que no fueras tú?*

#### Design Challenge

![](assets/portadas/etapa-reto.svg)

*Etapa 3, opcional · 90 min, asíncrono o en vivo, con líder de diseño*

**Objetivo:** ver al candidato pensar en tiempo real con un problema parecido al que va a enfrentar en el equipo.

**Formato:** un problema acotado relacionado con gestión de tianguis o un dominio análogo (que no sea el producto del equipo, para no terminar pidiendo una solución gratis). El candidato presenta su proceso, su razonamiento y un esbozo de solución. Se evalúa el cómo: qué preguntas hizo, qué asunciones declaró, cómo manejó la ambigüedad. Puede usar IA. Si la usa, se le pide que enseñe qué descartó de lo que le propuso y por qué.

#### Values & Collaboration

![](assets/portadas/etapa-valores.svg)

*Etapa 4 · 45 min, con PM + 1 dev + 1 persona de growth*

**Objetivo:** validar fit con los [principios y los no-negociables](#/disciplinas/diseno/filosofia-y-principios), y ver cómo se comporta en un grupo cross-funcional.

**Preguntas tipo:**

- *Cuéntanos de un desacuerdo con un product manager o un dev. ¿Cómo se resolvió?*
- *¿Cómo das feedback difícil? Dame un ejemplo concreto.*
- *¿Qué piensas de los principios que compartimos contigo?*
- *¿Hay alguno con el que no estés de acuerdo?*
- *¿Qué necesitarías de nosotros para tener éxito en esta posición?*

<!-- /tarjetas -->

### Scorecard del panel

Después de cada etapa, cada entrevistador llena un scorecard corto:

| Dimensión | Score 1 a 5 | Evidencia observada |
| --- | --- | --- |
| Product Thinking |  |  |
| Craft & Execution |  |  |
| Research & Evidence |  |  |
| Collaboration & Influence |  |  |
| AI Fluency & Systems Thinking |  |  |
| Drive & Self-Awareness |  |  |

Al final marca si lo contratarías: Strong yes, Yes, No o Strong no.

Después de la etapa 4, panel debrief de 30 min para integrar los scorecards. Se decide por consenso. Un "strong no" de cualquier entrevistador es bandera roja y hay que explicarlo.

### Lo que no se hace

- **Tareas de diseño largas no remuneradas.** Si el ejercicio toma más de 90 minutos, se paga.
- **"Test" técnicos de Figma.** Se da por hecho que lo sabe usar.
- **Whiteboarding hostil.** El ejercicio es para trabajar juntos, no para poner a nadie en aprietos.
- **Más de 4 etapas.** Si después de 4 horas no tenemos suficiente señal, lo que está mal diseñado es el proceso.

## Crecer cuando un agente puede hacer la tarea

Quien empieza aprendía haciendo el trabajo sencillo: las variantes, los estados vacíos, las notas de una sesión. Hoy ese trabajo lo hace un agente en minutos, y lo que se aprendía haciéndolo se pierde con él.

Hay una señal de que importa cómo se usa. En un experimento con desarrolladores que aprendían una herramienta nueva, quienes le delegaron todo el código a la IA entendieron menos de lo que estaban usando. Otros que también la usaron, pero metiéndose en el problema, sí aprendieron ([Shen y Tamkin, 2026](https://arxiv.org/abs/2601.20245), preprint).

### Primero a mano, luego con agente

Cada vez que alguien aprende a hacer algo nuevo:

1. Lo hace una vez sin agente, aunque quede feo.
2. Se lo pide a un agente y compara: qué hizo mejor, qué hizo peor y por qué.
3. Escribe la regla con la que lo revisaría.
4. A partir de ahí lo delega y audita una muestra.

| Nivel | Lo que conviene hacer sin agente |
| --- | --- |
| PD I | Una pantalla completa con todos sus estados. Una entrevista transcrita y etiquetada a mano. Una crítica por escrito del trabajo de alguien más. |
| PD II | Un estudio completo, de la pregunta al reporte. Una negociación de alcance con Ingeniería. |
| Senior PD | La definición de un problema que nadie ha escrito. Las primeras reglas del design system de su módulo. |
| Lead PD | Las conversaciones difíciles: con liderazgo, con un cliente, con alguien de su equipo. |

### Un agente que acompaña tu crecimiento

Con estas rúbricas a la mano, un agente te puede ayudar a preparar tu self-assessment. Te pide ejemplos concretos, te hace notar que llevas dos meses sin tocar una dimensión y te recuerda el foco que escogiste en tu PDP. Tiene tres límites:

- **Pregunta y junta ejemplos.** En qué nivel estás lo platican tú y tu manager.
- **Es tuyo.** Tenlo en un espacio que solo veas tú, y comparte lo que quieras compartir.
- **No sirve para vigilar.** Nadie lo usa para medir a la gente ni para comparar a una persona con otra.
