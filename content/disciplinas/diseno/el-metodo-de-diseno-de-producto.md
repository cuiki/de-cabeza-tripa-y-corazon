# El método de Diseño de Producto

*Sección del [manual de Diseño de Producto](#/disciplinas/diseno)*

Cómo se trabaja una pieza de diseño de principio a fin. Está organizado con la misma estructura que X-Workflow, el método de Ingeniería, que sirvió de inspiración. Los principios están en [Filosofía y principios](#/disciplinas/diseno/filosofia-y-principios).

## El ciclo: cómo se recorre el diseño

La [RACI](#/desarrollo/matriz-de-responsabilidades-raci-por-fase) del Marco de Desarrollo dice qué hace cada rol en cada fase. Este es el resumen de lo que hace PD. Si algo no coincide, manda la RACI.

| Fase | Qué hace PD | RACI |
| --- | --- | --- |
| D1 · Descubrir | Aporta evidencia directa y aprendizajes de usuarios, y se los entrega a Data y Analítica antes del Mapeo de Oportunidades. No decide qué se construye. | R |
| D2 · Diseñar | Escribe el [Resumen de Diseño](#/plantillas/product-design-brief) al abrir la fase: define cómo abordar el problema, declara las apuestas de diseño y dispara la investigación. Conduce la investigación que las valida. Cuando el Reporte de Hallazgos cierra, escribe la [Especificación de Diseño](#/plantillas/product-design-spec) junto con EM, que escribe el RFC. Colabora con PM en el arranque. | R |
| D3 · Desarrollar | Conduce las dos revisiones de diseño obligatorias: la primera en el Taller de Producto, con la primera versión que funciona, y la segunda al cierre. Si ahí no se respetó el diseño, la función no entra a despliegue. Decide lo que el diseño no tenía previsto. | R |
| D4 · Desplegar | Verifica que la implementación final respete el estándar de diseño antes del lanzamiento. Completa la revisión de diseño de la Lista de Lanzamiento. | R |
| D5 · Demostrar | Analiza con datos y entrevistas si la solución necesita iteraciones. Aporta la lectura cualitativa al Reporte de Impacto. | R |

En D2 hay tres R, cada una en lo suyo. PD es autor único del Resumen y de la Especificación de Diseño. PM y Data y Analítica cuidan que las apuestas y la solución cumplan con el JTBD sin que el alcance crezca solo. Los dos documentos se aprueban en el arranque, con el Reporte de Hallazgos como evidencia de que las apuestas se validaron.

### Los controles que le tocan a PD

- **D1→D2:** *"No se compromete una solución sin evidencia."* Sin PRD aprobado no tiene caso aprobar el Resumen de Diseño. Prototipar para entender el problema sí se puede.
- **D2→D3:** Arranque. Los borradores se pueden escribir al mismo tiempo y las aprobaciones van en orden: el Resumen aprobado dispara la investigación, el Reporte de Hallazgos publicado dispara la Especificación, y la Especificación y el RFC se aprueban en el arranque. Los cuatro tienen que estar publicados en la sub-página D2 antes del arranque. Con baja incertidumbre aplica el [D2 ligero](#/desarrollo/la-bifurcacion-discovery-vs-delivery): solo RFC y Especificación.
- **D3→D4:** Revisión de diseño doble. Entre una y otra, un agente compara cada cambio contra las reglas escritas. PD cuida lo que esas reglas no alcanzan a ver.
- **D4→D5:** está "Terminada" cuando los datos confirman el JTBD. PD lo declara cuando la evidencia valida la hipótesis. Entregar el diseño todavía no cuenta.

### Antes de pedirle opciones a la IA

Con diez pantallas bien hechas enfrente es fácil quedarse con la que más gusta y buscarle la razón después. Por eso, antes de pedir la primera, PD escribe tres condiciones:

1. **Qué tiene que lograr la persona, y en qué momento.** _Ejemplo: el cobrador registra un pago de pie, con una mano y con poca señal._
2. **Qué regla no se rompe.** Del negocio, del sistema de diseño o de accesibilidad. _Ejemplo: el recargo se ve antes de cobrar._
3. **Qué la descarta de entrada.** _Ejemplo: si hay que escribir el monto dos veces, queda fuera._

Se guardan junto con la exploración, con su fecha, y cada opción se revisa contra las tres. Si ninguna las cumple, cambia lo que pediste. Si te convence una que no las cumple, revisa si la condición estaba mal: corrígela por escrito, di por qué y vuelve a ver todas las opciones con ella.

## El artefacto central: el Resumen y la Especificación de Diseño

Casi todo lo que PD documenta va dentro de la [Especificación de Iniciativa](#/desarrollo/el-initiative-spec). Hay tres grupos: lo que está en la Especificación de Iniciativa, los documentos de investigación del Motor de Evidencia y las herramientas internas de Diseño.

### Dentro de la Especificación de Iniciativa

**PRD (D1).** PD aporta evidencia, pero no es autor. Sus hallazgos se entregan a Data y Analítica antes del Mapeo de Oportunidades.

**[Resumen de Diseño](#/plantillas/product-design-brief) (abre D2).** Es el documento estratégico del diseño y se escribe antes que cualquier otro de la fase. Define cómo abordar el problema del PRD, traduce sus aristas a lenguaje de diseño, declara las apuestas que la investigación debe validar y captura principios, tensiones y riesgos UX. Cuando aparezca una decisión difícil, se vuelve a él. PD es autor único. Sin Resumen aprobado no se escribe el Plan de Investigación.

**[Especificación de Diseño](#/plantillas/product-design-spec) (cierra D2).** Es la entrega a Ingeniería y se escribe después del Reporte de Hallazgos. Recoge como decisiones ya tomadas solo las apuestas que pasaron la investigación; las que no pasaron reabren el Resumen. Define entidades, máquina de estados, flujos finales, reglas, casos límite, accesibilidad, componentes y textos.

**Revisión de diseño de la [Lista de Lanzamiento](#/plantillas/release-checklist) (D4).** PD documenta las dos revisiones de diseño y verifica que la implementación final respete el estándar.

**Insumo al [Reporte de Impacto](#/plantillas/impact-report) (D5).** PD aporta la lectura cualitativa al reporte que consolida Data y Analítica.

### Documentos de investigación

La investigación que PD conduce produce cuatro documentos, y todos pertenecen al [Motor de Evidencia](#/evidencia):

| Documento | Para qué sirve | Cuándo se usa |
| --- | --- | --- |
| [Plan de Investigación](#/plantillas/plan-de-investigacion) | Documento padre: objetivo, metodología, reclutamiento, logística y criterios de éxito. | Se redacta cuando aparece la duda. Sin Plan aprobado no hay estudio. |
| [Ficha de Prueba](#/plantillas/research-brief) | Anexo del Plan para cada sesión: guion, escenarios con guion, prompts y plantilla de notas. | Antes de cada prueba del Plan. |
| [Estrategia de Análisis](#/plantillas/estrategia-de-analisis) | Cómo se procesa el dato en 4 pasos: revisar, codificar, encontrar temáticas, aprendizajes. | En cuanto se cierra la ejecución. |
| [Reporte de Hallazgos](#/plantillas/reporte-de-hallazgos) | Veredicto por apuesta (PASA / AMBIGUO / NO PASA) y global (Verde / Ámbar / Rojo). | Se anexa a D2 antes del arranque, o a D3 antes del punto de control 2. |

Si PD facilitó las sesiones de algo que también diseñó, el [análisis a ciegas](#/guias/analisis-ciegas) es obligatorio.

### Herramientas internas de Diseño

**[Presentación de Revisión de Diseño](#/plantillas/design-review-deck) (5 láminas).** Para las dos revisiones de diseño de D3 y las críticas internas. Lleva siempre lo mismo: (1) el problema, (2) los principios aplicados, (3) la solución propuesta, (4) las decisiones difíciles y por qué, y (5) lo que necesito del equipo. Máximo 10 min de presentación y 30 de discusión.

### Lo que no es un artefacto formal

- **Bocetos.** Son herramienta interna.
- **Tableros de inspiración (*moodboards*).** Consumen tiempo y rara vez ayudan a decidir.
- **Librerías de inspiración.** Van en Figma o en una nota personal.
- **Hojas sueltas de decisión.** Las decisiones de diseño van en la Especificación de Diseño.
- **Listas de entrega aparte.** La entrega ya está en las revisiones de diseño y en la Lista de Lanzamiento.
- **Fichas de investigación por fuera del Motor de Evidencia.** Ahí van todos los documentos de investigación.

## La capa operativa

El día a día del Diseño: sus rituales, su definición de terminado y su deuda. También son parte de esta capa las [herramientas](#/disciplinas/diseno/stack-de-herramientas) y lo que [a Diseño le toca](#/disciplinas/diseno/papel-en-el-sistema-de-diseno) del sistema de diseño.

### Los rituales de diseño

El Marco de Desarrollo marca el ritmo (3 ciclos mensuales por trimestre, cada uno con Sprint de 3 semanas y semana de cierre de 1) y las ceremonias de todo el equipo: Mapeo de Oportunidades, arranque, Taller de Producto, revisión de diseño doble y las dos retrospectivas de la semana de cierre. Los rituales de Diseño corren en paralelo y no las repiten.

> **La regla:** si después de tres ciclos un ritual no produjo decisiones, aprendizajes o cambios de comportamiento, se elimina. Ninguno es sagrado.

**Durante el Sprint (3 semanas)**

- **Junta diaria (15 min).** Es la del equipo de producto. PD va como cualquier otro rol. Si Diseño tuviera la suya, acabaría aislado.
- **1:1 PD ↔ PM (45 min, cada 3 semanas).** La mitad es sobre el trabajo del Sprint, con prioridades y bloqueos. La otra mitad, sobre el crecimiento de PD contra las [rúbricas](#/disciplinas/diseno/escalera-de-carrera-y-rubricas).
- **Diario de diseño (30 min semanales, PD solo).** Un espacio bloqueado en el calendario para documentar decisiones, registrar aprendizajes y preparar la semana. Sin él, las decisiones se evaporan y no queda material para las evaluaciones trimestrales.
- **Acompañamiento externo (60 min, quincenal), si lo hay.** Se trabaja el progreso contra las rúbricas, se identifican huecos y se acuerdan los siguientes pasos. Si no hay mentor, puede ser mentoría con un diseñador de la red, o nada.
- **Auditoría de agentes (30 min semanales), si trabajas con ellos.** PD abre la muestra de lo que sus agentes hicieron solos y la revisa con la [guía](#/guias/auditar-a-un-agente). Lo que corrige por segunda vez se vuelve regla del sistema de diseño.
- **Revisiones de diseño de D3 (puntos de control 1 y 2).** Son parte de los controles del Marco de Desarrollo. Aparecen aquí para recordar que PD ya presenta su trabajo dos veces por Sprint ante todo el equipo.

**Durante la semana de cierre (1 semana)**

El [Marco de Desarrollo](#/desarrollo/la-cadencia-sprint-cooldown) ya le asigna a PD la deuda de diseño, los componentes, los insumos visuales de lo que viene y la evidencia nueva. En ese tiempo entran:

- **[Crítica de diseño informal](#/guias/design-critique) (30 a 45 min, opcional).** PD trae trabajo en borrador y recibe reacciones tempranas de desarrolladores, Data y Analítica o el mentor. PD da contexto, los demás preguntan antes de opinar y al final cada quien deja una observación concreta. Si no hay borrador que enseñar, se cancela.
- **[Revisión de Deuda de Diseño](#/guias/design-debt-review) (60 a 90 min).** PD prioriza los pendientes (*backlog*) de deuda y acuerda qué entra a la siguiente semana de cierre.
- **Preparación del Mapeo de Oportunidades.** En la semana de cierre previa a un trimestre, PD junta su evidencia (observaciones directas, tickets, problemas detectados en uso real) y se la entrega a Data y Analítica.

**Una vez por trimestre, en la última semana de cierre**

- **Evaluación contra rúbricas (60 min).** El progreso de PD contra las rúbricas de su nivel meta. De aquí sale el PDP del siguiente trimestre.
- **Revisión de [métricas](#/disciplinas/diseno/metricas) de la función (45 min).** PD, PM y el mentor externo, si lo hay.

En total, los rituales le toman a PD entre 4 y 5 horas por semana, contando la junta diaria (*standup*) y el 1:1, más la media hora de auditoría si trabaja con agentes. Es entre el 10 y el 12% del tiempo. Con menos de 10%, PD se desconecta. Con más de 20%, deja de producir. Vale la pena monitorearlo.

### Definición de terminado del diseño

Un diseño está listo para entrega cuando:

- [ ] Resuelve un problema documentado en un PRD aprobado (D1 de la Especificación de Iniciativa).
- [ ] Existe un Resumen de Diseño aprobado (D2) que define las apuestas que se validaron.
- [ ] Existe un Reporte de Hallazgos publicado, con veredicto por apuesta.
- [ ] Existe una Especificación de Diseño (D2) que recoge como decisiones ya tomadas solo las apuestas que pasaron.
- [ ] Pasa el filtro de los siete principios. Si alguno no se cumplió, está justificado por escrito.
- [ ] Usa solo componentes del sistema de diseño, o tiene sus excepciones documentadas como deuda.
- [ ] Tiene definidos los estados de carga, vacío, error y éxito.
- [ ] Se adapta a cada pantalla (celular, tableta, computadora) según el contexto del producto.
- [ ] Tiene validada la accesibilidad mínima (contraste, navegación por teclado, jerarquía semántica).
- [ ] Tiene un prototipo navegable que los desarrolladores pueden tocar.
- [ ] Tiene escritas las reglas para la revisión continua, en la Especificación.
- [ ] Pasó el arranque (D2→D3).

Si falta uno, todavía no está listo. En un D2 ligero no aplican el Resumen ni el Reporte. Esta lista protege la calidad y a los desarrolladores que van a implementar.

### Deuda de diseño

Es lo que se acumula: inconsistencias visuales, patrones que se contradicen, fricciones conocidas sin resolver y sub-componentes desfasados del sistema de diseño. La deuda técnica está en los pendientes de Ingeniería, a la vista. La de diseño nadie la ve si PD no la nombra.

**Cómo se gestiona.** PD mantiene una lista de pendientes en la herramienta de gestión, con tickets etiquetados `design-debt`. Cualquiera puede abrir uno. Lleva descripción concreta, dónde aparece (pantalla o flujo), impacto (alto, medio o bajo) y esfuerzo estimado.

**Cuándo se atiende.** La chica, en el momento, si cabe en los límites que PD dejó escritos en [La mesa](#/plantillas/la-mesa); la puede pagar un agente solo. El resto, cada mes, en la Revisión de Deuda de Diseño de la semana de cierre. PD prioriza de 3 a 5 ítems; más que eso no cabe. Si la deuda de alto impacto crece durante varias semanas de cierre, PD la levanta como [señal de alerta 5](#/desarrollo/red-flags) en la Retrospectiva de Proceso. Al cierre del trimestre presenta una página con cuántos tickets se pagaron, cuántos se acumularon y la tendencia.

**Quién decide.** Si el esfuerzo es bajo o medio, PD decide y ejecuta. Si es alto o toca otras áreas (Ingeniería, textos, marca), va al Mapeo de Oportunidades con su evidencia de impacto, como cualquier iniciativa.

**Qué cambia con el sistema de diseño.** Con una [revisión en cada cambio](#/sistema-de-diseno/revisar-y-corregir), buena parte de la deuda que hoy se detecta a ojo se detecta cuando se produce. A mediano plazo, el sistema debería prevenirla.

## Cómo se conecta con Desarrollo y Evidencia

### Cómo entra la investigación

La investigación valida o invalida las apuestas que hace el diseño. Su práctica completa está en el [Motor de Evidencia](#/evidencia); aquí va solo lo que le toca a PD.

**PD facilita el motor** y es dueño del proceso de investigación:

- Aplica métodos cualitativos (evaluaciones de concepto, entrevistas, pruebas de usabilidad asíncronas).
- Redacta el Plan, la Ficha, la Estrategia y el Reporte de cada estudio.
- Conduce las sesiones moderadas.
- Organiza la evidencia de todas las áreas y la convierte en aprendizajes antes del Mapeo de Oportunidades.

Las demás áreas aportan evidencia: Customer Success la voz continua del cliente, Data y Analítica los datos cuantitativos y la triangulación, Ingeniería la viabilidad técnica y el PM la defensa del rigor.

**Cómo crece esta competencia.** Es la dimensión Investigación y Evidencia de las [rúbricas](#/disciplinas/diseno/escalera-de-carrera-y-rubricas):

- **PD I:** asiste a sesiones que otros conducen y aplica reportes previos.
- **PD II:** conduce entrevistas y pruebas con guía mínima, y detecta su propio sesgo cuando alguien se lo señala.
- **Senior PD:** diseña estudios completos, y sus reportes cambian decisiones del equipo.
- **Lead PD:** define la estrategia de investigación del producto y construye el músculo en otros equipos.

Cuando el equipo madura, PD puede diseñar Planes para otros equipos y enseñarles técnicas a Customer Success y a Data y Analítica.

**Qué investigación entra en cada fase**

| Fase | Investigación que PD facilita o conduce | Documento que produce |
| --- | --- | --- |
| D1 · Descubrir | Evidencia cualitativa (entrevistas, análisis de tickets, observaciones directas), consolidada antes del Mapeo de Oportunidades. | Hallazgos en D1 (PRD). |
| D2 · Diseñar | Evaluación de concepto del prototipo, o una versión chica con un grupo chico, según la [ruta](#/desarrollo/la-bifurcacion-discovery-vs-delivery). | Reporte de Hallazgos anexo a D2 antes del arranque. |
| D3 · Desarrollar | Prueba de usabilidad asíncrona cuando aplique, con la primera versión que funcione y antes del punto de control 2. | Reporte de Hallazgos en D3. |
| D4 · Desplegar | Validación con usuarios beta, si la iniciativa lo requiere. | Notas de validación en la Lista de Lanzamiento. |
| D5 · Demostrar | Lectura cualitativa del uso real. | Sección cualitativa del Reporte de Impacto. |

No todas las iniciativas piden investigación formal en cada fase. Aplica el principio del Motor de Evidencia: *"justo la investigación necesaria"*.

**Cuándo se hace.** El Plan se escribe cuando aparece la duda y se aprueba antes de reclutar. En el Sprint PD ejecuta los estudios, y en la semana de cierre revisa hallazgos acumulados y consolida aprendizajes con Data y Analítica. Si el Plan describe la solución antes que la pregunta, es investigación que empieza por la solución ([anti-patrón de planeación](#/evidencia/anti-patrones-y-red-flags:anti-patrones-en-la-planeacion)) y se devuelve.

**Cuando PD facilita algo que él diseñó** hay sesgo de confirmación. Tres medidas obligatorias [lo mitigan](#/evidencia/ejecucion:mitigacion-de-sesgo-del-facilitador):

1. **Observador silente** en cada sesión moderada.
2. **Análisis a ciegas** entre facilitador y observador, después de las sesiones.
3. **Revisión cruzada** del Reporte por un par, antes de presentarlo al equipo.

**Dónde está el detalle:** [métodos](#/evidencia/metodos-disponibles), [anti-patrones](#/evidencia/anti-patrones-y-red-flags), [herramientas](#/evidencia/stack-de-herramientas) y [conexión con el Marco de Desarrollo](#/evidencia/conexion-con-el-marco-de-desarrollo).

**Si este manual y el Motor de Evidencia no coinciden,** en metodología de investigación manda el Motor de Evidencia. En todo lo demás manda el Marco de Desarrollo.

> En el equipo nos importa el valor y la relevancia del producto que construimos. Por eso nos importa la validez y la utilidad de los aprendizajes que le metemos.

*Inspirado en [una publicación de Dr. Nick Fine](https://www.linkedin.com/posts/drnickfine_youre-building-something-right-now-that-activity-7448301467825942528-szi2).*

### Señales de alerta y Protocolo de Urgencias

De las 21 [señales de alerta](#/desarrollo/red-flags) del Marco de Desarrollo, cuatro le tocan directo a Diseño:

- **Señal de alerta 5:** *"La deuda técnica y de diseño están siempre fuera de alcance."* La Revisión de Deuda de Diseño mensual le da a la deuda de diseño su propia ventana, para que no compita con las funciones.
- **Señal de alerta 12:** *"Alguien va directo a otra área a solicitar cambios sin pasar por el proceso."* PD manda esas solicitudes al Mapeo de Oportunidades: *"Está interesante, llévala al próximo OST."* No se acepta trabajo de diseño que no pertenezca a una [iniciativa](#/desarrollo/iniciativas) aprobada.
- **Señal de alerta 18:** *"Nadie del equipo ha oído a un usuario en lo que va del trimestre."* PD facilita la investigación, así que le toca notarlo primero y agendar la siguiente sesión.
- **Señal de alerta 21:** *"La misma corrección se le ha hecho a un agente tres veces."* Si es de diseño, la regla que falta la escribe PD.

El [Protocolo de Urgencias](#/desarrollo/protocolo-de-urgencias) tiene criterios estrictos. Cuando aplica, PD puede brincarse partes de la definición de terminado (por ejemplo, la evaluación de concepto) si el resto del equipo está de acuerdo. En la siguiente semana de cierre hay Post Mortem obligatorio, para ver si la urgencia era real o si falló un proceso interno.
