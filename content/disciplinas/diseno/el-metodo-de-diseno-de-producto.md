# 2 · El método de Diseño de Producto

*Sección de [Playbook: Diseño de Producto](#/disciplinas/diseno)*

Cómo se trabaja una pieza de diseño de principio a fin. Está organizado con la misma estructura que X-Workflow, el método de Ingeniería, que sirvió de inspiración. Los principios están en la [sección 1](#/disciplinas/diseno/filosofia-y-principios).

## El ciclo: cómo se recorre el diseño

La [RACI](#/desarrollo/matriz-de-responsabilidades-raci-por-fase) del Marco de Desarrollo dice qué hace cada rol en cada fase. Este es el resumen de lo que hace PD. Si algo no coincide, manda la RACI.

| Fase | Qué hace PD | RACI |
| --- | --- | --- |
| D1 · Discover | Aporta evidencia directa e insights de usuarios, y se los entrega a Data & Analytics antes del Opportunity Mapping. No decide qué se construye. | R |
| D2 · Design | Escribe el [Product Design Brief](#/plantillas/product-design-brief) al abrir la fase: define cómo abordar el problema, declara las apuestas de diseño y dispara el research. Conduce el research que las valida. Cuando el Reporte de Hallazgos cierra, escribe el [Product Design Spec](#/plantillas/product-design-spec) junto con EM, que escribe el RFC. Colabora con PM en el Kick-off. | R |
| D3 · Develop | Conduce los dos Design Reviews obligatorios: el primero en el Product Jam, con la primera versión que funciona, y el segundo al cierre. Si ahí no se respetó el diseño, el feature no entra a Deploy. Decide lo que el diseño no tenía previsto. | R |
| D4 · Deploy | Verifica que la implementación final respete el estándar de diseño antes del release. Completa la sección 3 (Design Review) del Release Checklist. | R |
| D5 · Deliver | Analiza con datos y entrevistas si la solución necesita iteraciones. Aporta la lectura cualitativa al Impact Report. | R |

En D2 hay tres R, cada uno en lo suyo. PD es autor único del Brief y del Design Spec. PM y Data & Analytics cuidan que las apuestas y la solución cumplan con el JTBD sin scope creep. Los dos documentos se aprueban en el Kick-off, con el Reporte de Hallazgos como evidencia de que las apuestas se validaron.

### Los controles que le tocan a PD

- **D1→D2:** *"No se compromete una solución sin evidencia."* Sin PRD aprobado no tiene caso firmar el Product Design Brief. Prototipar para entender el problema sí se puede.
- **D2→D3:** Kick-off. Los borradores se pueden escribir al mismo tiempo y las firmas van en orden: el Brief firmado dispara el research, el Reporte de Hallazgos publicado dispara el Spec, y el Spec y el RFC se aprueban en el Kick-off. Los cuatro tienen que estar publicados en la sub-página D2 antes del Kick-off. Con baja incertidumbre aplica el [D2 ligero](#/desarrollo/la-bifurcacion-discovery-vs-delivery): solo RFC y Spec.
- **D3→D4:** Design Review doble. Entre uno y otro, un agente compara cada cambio contra las reglas escritas. PD cuida lo que esas reglas no alcanzan a ver.
- **D4→D5:** está "Done" cuando los datos confirman el JTBD. PD lo declara cuando la evidencia valida la hipótesis. Entregar el diseño todavía no cuenta.

## El artefacto central: el Brief y el Design Spec

Casi todo lo que PD documenta va dentro del [Initiative Spec](#/desarrollo/el-initiative-spec). Hay tres grupos: lo que está en el Initiative Spec, los documentos de research del Motor de Evidencia y las herramientas internas de Diseño.

### (a) Dentro del Initiative Spec

**1. PRD (D1).** PD aporta evidencia, pero no es autor. Sus hallazgos se entregan a Data & Analytics antes del Opportunity Mapping.

**2. [Product Design Brief](#/plantillas/product-design-brief) (abre D2).** Es el documento estratégico del diseño y se escribe antes que cualquier otro de la fase. Define cómo abordar el problema del PRD, traduce sus aristas a lenguaje de diseño, declara las apuestas que el research debe validar y captura principios, tensiones y riesgos UX. Cuando aparezca una decisión difícil, se vuelve a él. PD es autor único. Sin Brief firmado no se escribe el Plan de Investigación.

**3. [Product Design Spec](#/plantillas/product-design-spec) (cierra D2).** Es el handoff a Ingeniería y se escribe después del Reporte de Hallazgos. Recoge como decisiones firmes solo las apuestas que pasaron el research; las que no pasaron reabren el Brief. Define entidades, máquina de estados, flujos finales, reglas, edge cases, accesibilidad, componentes y copy.

**4. Sección 3 (Design Review) del [Release Checklist](#/plantillas/release-checklist) (D4).** PD documenta los dos Design Reviews y verifica que la implementación final respete el estándar.

**5. Input al [Impact Report](#/plantillas/impact-report) (D5).** PD aporta la lectura cualitativa al reporte que consolida Data & Analytics.

### (b) Documentos de research

El research que PD conduce produce cuatro documentos, y todos pertenecen al [Motor de Evidencia](#/evidencia):

| Documento | Para qué sirve | Cuándo se usa |
| --- | --- | --- |
| [Plan de Investigación](#/plantillas/plan-de-investigacion) | Documento padre: objetivo, metodología, reclutamiento, logística y criterios de éxito. | Se redacta cuando aparece la duda. Sin Plan firmado no hay estudio. |
| [Research Brief](#/plantillas/research-brief) | Anexo del Plan para cada sesión: guion, escenarios scripted, prompts y plantilla de notas. | Antes de cada test del Plan. |
| [Estrategia de Análisis](#/plantillas/estrategia-de-analisis) | Cómo se procesa el dato en 4 pasos: revisar, codificar, encontrar temáticas, insights. | En cuanto se cierra la ejecución. |
| [Reporte de Hallazgos](#/plantillas/reporte-de-hallazgos) | Veredicto por apuesta (PASA / AMBIGUO / NO PASA) y global (Verde / Ámbar / Rojo). | Se anexa a D2 antes del Kick-off, o a D3 antes del Checkpoint 2. |

Si PD facilitó las sesiones de algo que también diseñó, el [análisis a ciegas](#/guias/analisis-ciegas) es obligatorio.

### (c) Herramientas internas de Diseño

**[Design Review Deck](#/plantillas/design-review-deck) (5 slides).** Para los dos Design Reviews de D3 y los critiques internos. Lleva siempre lo mismo: (1) el problema, (2) los principios aplicados, (3) la solución propuesta, (4) las decisiones difíciles y por qué, y (5) lo que necesito del equipo. Máximo 10 min de presentación y 30 de discusión.

### Lo que no es un artefacto formal

- **Wireframes.** Son herramienta interna.
- **Moodboards.** Consumen tiempo y rara vez ayudan a decidir.
- **Librerías de inspiración.** Van en Figma o en una nota personal.
- **"One-pagers de decisión" aparte.** Las decisiones de diseño van en el Design Spec.
- **"Handoff Checklists" aparte.** El handoff ya está en los Design Reviews y en la sección 3 del Release Checklist.
- **Briefs de research por fuera del Motor de Evidencia.** Ahí van todos los documentos de research.

## La capa operativa

El día a día del Diseño: sus rituales, su Definition of Done y su deuda. El [Design System](#/disciplinas/diseno/agentic-design-system) y el [stack](#/disciplinas/diseno/stack-de-herramientas) también son parte de esta capa.

### Los rituales de diseño

El Marco de Desarrollo marca el ritmo (3 ciclos mensuales por trimestre, cada uno con Sprint de 3 semanas y Cooldown de 1) y las ceremonias de todo el equipo: Opportunity Mapping, Kick-off, Product Jam, Design Review doble y las dos retrospectivas del Cooldown. Los rituales de Diseño corren en paralelo y no las repiten.

> **La regla:** si después de tres ciclos un ritual no produjo decisiones, aprendizajes o cambios de comportamiento, se elimina. Ninguno es sagrado.

**Durante el Sprint (3 semanas)**

- **Standup diario (15 min).** Es el del equipo de producto. PD va como cualquier otro rol. Si Diseño tuviera el suyo, acabaría aislado.
- **1:1 PD ↔ PM (45 min, cada 3 semanas).** La mitad es sobre el trabajo del Sprint, con prioridades y blockers. La otra mitad, sobre el crecimiento de PD contra las [rúbricas](#/disciplinas/diseno/escalera-de-carrera-y-rubricas).
- **Design Journal (30 min semanales, PD solo).** Un espacio bloqueado en el calendario para documentar decisiones, registrar aprendizajes y preparar la semana. Sin él, las decisiones se evaporan y no queda material para las evaluaciones trimestrales.
- **Coaching externo (60 min, quincenal), si lo hay.** Se trabaja el progreso contra las rúbricas, se identifican gaps y se acuerdan los siguientes pasos. Si no hay coach, puede ser mentoría con un diseñador de la red, o nada.
- **Auditoría de agentes (30 min semanales), si trabajas con ellos.** PD abre la muestra de lo que sus agentes hicieron solos y la revisa con la [guía](#/guias/auditar-a-un-agente). Lo que corrige por segunda vez se vuelve regla del design system.
- **Design Reviews de D3 (checkpoints 1 y 2).** Son parte de los controles del Marco de Desarrollo. Aparecen aquí para recordar que PD ya presenta su trabajo dos veces por Sprint ante todo el equipo.

**Durante el Cooldown (1 semana)**

El [Marco de Desarrollo](#/desarrollo/la-cadencia-sprint-cooldown) ya le asigna a PD la deuda de diseño, los componentes, los insumos visuales de lo que viene y la evidencia nueva. En ese tiempo entran:

- **[Design Critique informal](#/guias/design-critique) (30 a 45 min, opcional).** PD trae trabajo en borrador y recibe reacciones tempranas de devs, Data & Analytics o el coach. PD da contexto, los demás preguntan antes de opinar y al final cada quien deja una observación concreta. Si no hay borrador que enseñar, se cancela.
- **[Design Debt Review](#/guias/design-debt-review) (60 a 90 min).** PD prioriza el backlog de deuda y acuerda qué entra al siguiente Cooldown.
- **Preparación del Opportunity Mapping.** En el Cooldown previo a un trimestre, PD junta su evidencia (observaciones directas, tickets, problemas detectados en uso real) y se la entrega a Data & Analytics.

**Una vez por trimestre, en el último Cooldown**

- **Evaluación contra rúbricas (60 min).** El progreso de PD contra las rúbricas de su nivel target. De aquí sale el PDP del siguiente trimestre.
- **Review de [métricas](#/disciplinas/diseno/metricas) de la función (45 min).** PD, PM y el coach externo, si lo hay.

En total, los rituales le toman a PD entre 4 y 5 horas por semana, contando el standup y el 1:1, más la media hora de auditoría si trabaja con agentes. Es entre el 10 y el 12% del tiempo. Con menos de 10%, PD se desconecta. Con más de 20%, deja de producir. Vale la pena monitorearlo.

### Definition of Done del diseño

Un diseño está listo para handoff cuando:

- [ ] Resuelve un problema documentado en un PRD aprobado (D1 del Initiative Spec).
- [ ] Existe un Product Design Brief firmado (D2) que define las apuestas que se validaron.
- [ ] Existe un Reporte de Hallazgos publicado, con veredicto por apuesta.
- [ ] Existe un Product Design Spec (D2) que recoge como decisiones firmes solo las apuestas que pasaron.
- [ ] Pasa el filtro de los siete principios. Si alguno no se cumplió, está justificado por escrito.
- [ ] Usa solo componentes del Design System, o tiene sus excepciones documentadas como deuda.
- [ ] Tiene definidos los estados loading, empty, error y success.
- [ ] Considera responsive (mobile, tablet, desktop) según el contexto del producto.
- [ ] Tiene validada la accesibilidad mínima (contraste, navegación por teclado, jerarquía semántica).
- [ ] Tiene un prototipo navegable que los devs pueden tocar.
- [ ] Tiene escritas las reglas para la revisión continua (sección 15 del Spec).
- [ ] Pasó el Kick-off (D2→D3).

Si falta uno, todavía no está listo. En un D2 ligero no aplican el Brief ni el Reporte. Esta lista protege la calidad y a los devs que van a implementar.

### Deuda de diseño

Es lo que se acumula: inconsistencias visuales, patrones que se contradicen, fricciones conocidas sin resolver y sub-componentes desfasados del Design System. La deuda técnica está en el backlog de Engineering, a la vista. La de diseño nadie la ve si PD no la nombra.

**Cómo se gestiona.** PD mantiene un backlog en la herramienta de gestión, con tickets etiquetados `design-debt`. Cualquiera puede abrir uno. Lleva descripción concreta, dónde aparece (pantalla o flujo), impacto (alto, medio o bajo) y esfuerzo estimado.

**Cuándo se atiende.** La chica, en el momento, si cabe en los límites que PD dejó escritos en [La mesa](#/plantillas/la-mesa); la puede pagar un agente solo. El resto, cada mes, en el Design Debt Review del Cooldown. PD prioriza de 3 a 5 ítems; más que eso no cabe. Si la deuda de alto impacto crece durante varios Cooldowns, PD la levanta como [red flag 5](#/desarrollo/red-flags) en la Retrospectiva de Proceso. Al cierre del trimestre presenta una página con cuántos tickets se pagaron, cuántos se acumularon y la tendencia.

**Quién decide.** Si el esfuerzo es bajo o medio, PD decide y ejecuta. Si es alto o toca otras áreas (Eng, copy, branding), va al Opportunity Mapping con su evidencia de impacto, como cualquier iniciativa.

**Qué cambia con el Design System.** Conforme el [Agentic Design System](#/disciplinas/diseno/agentic-design-system) madure y sus auditores entren en CI, mucha de la deuda que hoy se detecta a ojo se va a detectar en el momento en que se produce. A mediano plazo, el sistema debería prevenirla.

## Cómo se conecta con Desarrollo y Evidencia

### Cómo entra el research

El research valida o invalida las apuestas que hace el diseño. Su práctica completa está en el [Motor de Evidencia](#/evidencia); aquí va solo lo que le toca a PD.

**PD facilita el motor** y es dueño del proceso de investigación:

- Aplica métodos cualitativos (concept tests, entrevistas, pruebas de usabilidad async).
- Redacta el Plan, el Brief, la Estrategia y el Reporte de cada estudio.
- Conduce las sesiones moderadas.
- Organiza la evidencia de todas las áreas y la convierte en insights antes del Opportunity Mapping.

Las demás áreas aportan evidencia: Customer Success la voz continua del cliente, Data & Analytics los datos cuantitativos y la triangulación, Ingeniería la viabilidad técnica y el PM la defensa del rigor.

**Cómo crece esta competencia.** Es la dimensión 3 (Research & Evidence) de las [rúbricas](#/disciplinas/diseno/escalera-de-carrera-y-rubricas):

- **PD I:** asiste a sesiones que otros conducen y aplica reportes previos.
- **PD II:** conduce entrevistas y tests con guía mínima, y detecta su propio sesgo cuando alguien se lo señala.
- **Senior PD:** diseña estudios completos, y sus reportes cambian decisiones del equipo.
- **Lead PD:** define la estrategia de research del producto y construye el músculo en otros equipos.

Cuando el equipo madura, PD puede diseñar Planes para otros equipos y enseñarles técnicas a Customer Success y a Data & Analytics.

**Qué research entra en cada fase**

| Fase | Research que PD facilita o conduce | Documento que produce |
| --- | --- | --- |
| D1 · Discover | Evidencia cualitativa (entrevistas, análisis de tickets, observaciones directas), consolidada antes del Opportunity Mapping. | Hallazgos en D1 (PRD). |
| D2 · Design | Concept test del prototipo, o una versión chica con un grupo chico, según la [ruta](#/desarrollo/la-bifurcacion-discovery-vs-delivery). | Reporte de Hallazgos anexo a D2 antes del Kick-off. |
| D3 · Develop | Prueba de usabilidad async cuando aplique, con la primera versión que funcione y antes del Checkpoint 2. | Reporte de Hallazgos en D3. |
| D4 · Deploy | Validación con beta users, si la iniciativa lo requiere. | Notas de validación en el Release Checklist. |
| D5 · Deliver | Lectura cualitativa del uso real. | Sección cualitativa del Impact Report. |

No todas las iniciativas piden research formal en cada fase. Aplica el principio del Motor de Evidencia: *"justo la investigación necesaria"*.

**Cuándo se hace.** El Plan se escribe cuando aparece la duda y se firma antes de reclutar. En el Sprint PD ejecuta los estudios, y en el Cooldown revisa hallazgos acumulados y consolida insights con Data & Analytics. Si el Plan describe la solución antes que la pregunta, es research solution-first ([anti-patrón §9.1](#/evidencia/anti-patrones-y-red-flags)) y se devuelve.

**Cuando PD facilita algo que él diseñó** hay sesgo de confirmación. Tres medidas obligatorias lo mitigan ([§5.3](#/evidencia/ejecucion)):

1. **Observador silente** en cada sesión moderada.
2. **Análisis a ciegas** entre facilitador y observador, después de las sesiones.
3. **Revisión cruzada** del Reporte por un par, antes de presentarlo al equipo.

**Dónde está el detalle:** [métodos](#/evidencia/metodos-disponibles), [anti-patrones](#/evidencia/anti-patrones-y-red-flags), [herramientas](#/evidencia/stack-de-herramientas) y [conexión con el Marco de Desarrollo](#/evidencia/conexion-con-el-marco-de-desarrollo).

**Si este playbook y el Motor de Evidencia no coinciden,** en metodología de research manda el Motor de Evidencia. En todo lo demás manda el Marco de Desarrollo.

> En el equipo nos importa el valor y la relevancia del producto que construimos. Por eso nos importa la validez y la utilidad de los insights que le metemos.

*Inspirado en [una publicación de Dr. Nick Fine](https://www.linkedin.com/posts/drnickfine_youre-building-something-right-now-that-activity-7448301467825942528-szi2).*

### Red Flags y Protocolo de Urgencias

De las 21 [Red Flags](#/desarrollo/red-flags) del Marco de Desarrollo, cuatro le tocan directo a Diseño:

- **Red Flag 5:** *"La deuda técnica y de diseño están siempre fuera de scope."* El Design Debt Review mensual le da a la deuda de diseño su propia ventana, para que no compita con los features.
- **Red Flag 12:** *"Alguien va directo a otra área a solicitar cambios sin pasar por el proceso."* PD manda esas solicitudes al Opportunity Mapping: *"Está interesante, llévala al próximo OST."* No se acepta trabajo de diseño fuera de un Initiative Spec, salvo lo que cabe en la ruta Directo.
- **Red Flag 18:** *"Nadie del equipo ha oído a un usuario en lo que va del trimestre."* PD facilita el research, así que le toca notarlo primero y agendar la siguiente sesión.
- **Red Flag 21:** *"La misma corrección se le ha hecho a un agente tres veces."* Si es de diseño, la regla que falta la escribe PD.

El [Protocolo de Urgencias](#/desarrollo/protocolo-de-urgencias) tiene criterios estrictos. Cuando aplica, PD puede brincarse partes de la Definition of Done (por ejemplo, el concept test) si el resto del equipo está de acuerdo. En el siguiente Cooldown hay post-mortem obligatorio, para ver si la urgencia era real o si falló un proceso interno.
