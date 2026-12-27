# 7 · Matriz de Responsabilidades (RACI) por Fase

*Sección de [Marco de Desarrollo](#/desarrollo)*

- **R, responsable:** ejecuta la tarea.
- **A, autoridad:** tiene la última palabra. Es el voto, y siempre es de una persona con nombre.
- **C, consultado:** aporta feedback.
- **I, informado:** recibe la notificación de cierre.

| Fase | PM | Data & Analytics | EM | Customer Success | PD |
| --- | --- | --- | --- | --- | --- |
| D1: Discover | A: Filtra y aprueba iniciativas con alineación estratégica. Se asegura de que tengan sentido para el Outcome del trimestre | R: Provee datos de retención y fricción desde el funnel y los triangula con la evidencia cualitativa<br>Ayuda a redactar el PRD | C: Informa sobre limitaciones técnicas previas | C: Aporta feedback cualitativo continuo como canal de voz del cliente. Entrega su evidencia a Data & Analytics antes del Opportunity Mapping y la presenta en la sesión | R: Facilita el [Motor de Evidencia](#/evidencia). Conduce la investigación, organiza la evidencia de todas las áreas y la convierte en insights antes de la sesión de Opportunity Mapping |
| D2: Design | R/A: Aprueba el Brief y el Spec. Firma como autoridad final. Garantiza que no haya Scope Creep en ambos artefactos | R: Valida que las apuestas del Brief y la solución del Spec cumplan con el JTBD. Define el plan de medición PLG y KPIs de activación | C en el Brief (viabilidad técnica temprana vía Revisión Cruzada Asincrónica) · R en el Spec (co-autor del RFC y la parte técnica del Spec) | C: Valida que la propuesta sea comprensible para el usuario sin ayuda | R: Autor del Design Brief y del Design Spec. Conduce el research que valida las apuestas. Garantiza usabilidad y flujo centrado en el usuario |
| D3: Develop | A del alcance: acepta o rechaza cada cambio. Recibe reportes de progreso y desviaciones | I: Se prepara para implementación de métricas y guías | R/A: Construye con su equipo y sus agentes. Autoridad en calidad del código, rendimiento y ADRs | I: Comienza preparación de materiales para Help Center | R: Conduce los Design Reviews, en el Product Jam y al cierre de D3. A de lo que el diseño no tenía previsto |
| D4: Deploy | A: Aprueba abrir el release a todos, con las confirmaciones de EM y Data & Analytics | R: Ejecuta flujos de guía para facilitar el AHA Moment.<br>A: Revisa y aprueba manuales y guías de ayuda. | A del despliegue: garantiza que sea seguro, estable y sin degradación. Abre el primer grupo chico | R: Publica manuales y guías para que el usuario sea autónomo (con aprobación explícita de Data & Analytics) | R: Verifica que la implementación final respete el estándar de diseño |
| D5: Deliver | A: Con el Impact Report enfrente, decide si la solución sigue, se ajusta o se retira. Evalúa si el impacto justifica la inversión de recursos | R: Mide KPIs de adopción y valida cumplimiento de la hipótesis | A del análisis técnico post-lanzamiento y del Post-mortem si hay fallos. Monitorea los sistemas y cuida que la refactorización durante el Sprint se quede en los límites acordados | C: Recopila feedback cualitativo y satisfacción del usuario y lo aporta con evidencias. | R: Sintetiza el aprendizaje de uso real (datos, entrevistas) y recomienda si la solución requiere iteraciones |

Cuando una fase tiene varias A, cada una es de un tema distinto. Si no queda claro de quién es algo, se resuelve en [La mesa](#/plantillas/la-mesa), donde cada tema lleva un solo nombre.

## Dónde entra un agente

| Letra | ¿La puede ocupar un agente? | Con qué condición |
| --- | --- | --- |
| R | Sí | Trabaja para una persona del equipo, y esa persona responde por el resultado |
| A | No | El voto lleva el nombre de una persona |
| C | Sí | Lo que aporta llega hasta su dato. Consultar al agente de alguien no cuenta como haber consultado a esa persona |
| I | Sí | Conviene. Es como se entera de lo que cambió |

Las reglas completas están en [Personas y agentes](#/personas-y-agentes). Si trabajas en solitario, todas las A son tuyas y la matriz te sirve de lista: antes de avanzar, revisa que ninguna silla se haya quedado sin contestar.
