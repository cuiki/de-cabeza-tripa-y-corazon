# Conexión con el Marco de Desarrollo

*Sección de [Motor de Evidencia](#/evidencia)*

## Mapeo a las 5Ds

Cada fase del [Marco de Desarrollo](#/desarrollo) pide una investigación distinta. El método y la profundidad del Plan dependen de la fase:

| Fase | Sub-página de la Especificación de Iniciativa | Investigación que alimenta | Cuándo se ejecuta |
| --- | --- | --- | --- |
| D1 · Descubrir | PRD | Entrevistas generativas · análisis de comentarios de Customer Success · analítica · puertas falsas | Antes del Mapeo de Oportunidades (continuo, durante la semana de cierre del carril de exploración). |
| D2 · Diseñar | Especificación de Diseño / RFC | Pruebas de concepto · pruebas de preferencia · clasificación de tarjetas · una versión chica con un grupo chico, en la ruta [Lanzar para aprender](#/desarrollo/la-bifurcacion-discovery-vs-delivery) | Sprint de exploración (3 semanas). |
| D3 · Desarrollar | ADR / diseño detallado | Pruebas de usabilidad asíncronas (validación de UI a detalle) | Sprint de construcción, con la primera versión que funcione y antes del punto de control 2. |
| D4 · Desplegar | [Lista de Lanzamiento](#/plantillas/release-checklist) | Validación con usuarios beta · lanzamiento discreto | Antes del lanzamiento general. |
| D5 · Demostrar | [Reporte de Impacto](#/plantillas/impact-report) | Análisis de cohortes después del lanzamiento · encuesta de satisfacción · A/B test | 30 días después del lanzamiento (continuo) o mes 1 + mes 3 (periódico). |

![El Motor de Evidencia hace investigación continua y alimenta tres fases: D1 · Descubrir, D2 · Diseñar y D5 · Demostrar.](assets/graficos/evidencia-y-fases.svg)

## Cadencia: Sprint vs semana de cierre

El [Marco de Desarrollo](#/desarrollo) organiza el trabajo en ciclos de **3 semanas de Sprint + 1 semana de cierre**. La investigación se asigna distinto a cada uno:

| Etapa | Foco del carril de exploración | Tipo de investigación típico |
| --- | --- | --- |
| Sprint (3 sem) | Iniciativas activas en D1/D2. Evaluaciones de concepto con prototipo, sesiones moderadas, análisis. | Evaluativo descriptivo (evaluaciones de concepto). Análisis de estudios concluidos. |
| Semana de cierre (1 sem) | Preparación del siguiente ciclo. Revisión de comentarios acumulados. Repaso de los Planes abiertos y auditoría de lo que analizaron los agentes. | Generativo (entrevistas exploratorias). Triangulación de tickets de Customer Success con métricas de Data y Analítica. Consolidación de aprendizajes. |

**Regla operativa:** el Plan de Investigación se escribe cuando aparece la duda, en cualquier semana, y se aprueba antes de reclutar. Esperar a la semana de cierre tenía sentido cuando redactarlo tomaba días.

Lo que sí delata una investigación que empieza por la solución ([anti-patrón de planeación](#/evidencia/anti-patrones-y-red-flags:anti-patrones-en-la-planeacion)) es que el Plan describa la solución antes que la pregunta. Eso puede pasar en cualquier semana, y es lo primero que se revisa al aprobarlo.

## RACI: quién hace qué en cada estudio

El [Marco de Desarrollo](#/desarrollo) define la RACI por fase. En investigación queda así:

| Rol | Responsabilidad en investigación |
| --- | --- |
| PD (Diseño de Producto) | Facilita el Motor de Evidencia. R en D1 y D2. Es dueño del proceso de investigación: redacta Planes, Fichas de Prueba, Estrategias y Reportes, conduce sesiones moderadas y saca los aprendizajes a partir de lo que aportan las demás áreas. |
| Data y Analítica (Growth) | R en D1 (capa cuantitativa). Aporta datos de comportamiento y triangula lo cualitativo con lo cuantitativo para el facilitador. Lleva los aprendizajes consolidados al Mapeo de Oportunidades. Bajo Product-Led Growth, conecta el comportamiento medido con la evidencia cualitativa. |
| Customer Success | C en investigación formal. Es el canal de voz del cliente: recopila comentarios cualitativos continuos, categoriza tickets con dimensiones etnográficas y recluta a los participantes. Presenta en el Mapeo de Oportunidades las fricciones de los clientes. |
| EM / Ingeniería | C en D1, R en D3 a D4. Aporta evaluación temprana de viabilidad técnica vía Revisión Cruzada Asincrónica (ver la [RACI por fase](#/desarrollo/matriz-de-responsabilidades-raci-por-fase)). |
| PM (Product Manager) | A en D1. Visto bueno del alcance del Plan cuando alimenta el OST. Defiende el rigor de evidencia bajo presión. Toma la decisión en la sesión de presentación, después de discutirla con el equipo. |

Un agente puede ayudar en cualquiera de estas filas, siempre de parte de alguien. Qué le toca en cada etapa está en la [portada del Motor de Evidencia](#/evidencia).

Roles operativos por sesión (propios del Motor de Evidencia):

- **Facilitador:** conduce. Por defecto: PD.
- **Observador silente:** codifica en paralelo. Puede ser Data y Analítica, otro PD, o alguien de Customer Success entrenado.
- **Quien recluta:** convoca participantes. Por defecto: Customer Success.

## Qué entra a la Especificación de Iniciativa, dónde y cuándo

Cada entregable de la investigación tiene su lugar en la Especificación de Iniciativa:

| Entregable | Va a | Cuándo |
| --- | --- | --- |
| Hallazgos generativos (entrevistas, análisis de tickets) | Sub-página D1 (PRD) | Antes del Mapeo de Oportunidades. |
| [Plan de Investigación](#/plantillas/plan-de-investigacion) | Anexo D1 o D2 (según fase) | Al inicio del estudio. |
| [Reporte de Hallazgos](#/plantillas/reporte-de-hallazgos) (evaluación de concepto) | Sub-página D2 (Especificación de Diseño) | Al cierre del estudio, antes del arranque. |
| [Reporte de Hallazgos](#/plantillas/reporte-de-hallazgos) (usabilidad) | Sub-página D3 (ADR) | Al cierre, antes del punto de control 2. |
| Análisis después del lanzamiento | Sub-página D5 ([Reporte de Impacto](#/plantillas/impact-report)) | 30 días después del lanzamiento. |

## Quién consume cada entregable

| Entregable | Audiencia primaria |
| --- | --- |
| [Plan de Investigación](#/plantillas/plan-de-investigacion) | PM (visto bueno de alcance) · Data y Analítica (validación de hipótesis a probar) · PD (ejecutor) |
| [Ficha de Prueba](#/plantillas/research-brief) | PD (ejecutor) · observador de la sesión · quien recluta |
| [Reporte de Hallazgos](#/plantillas/reporte-de-hallazgos) | Equipo completo. Anexo en Especificación de Iniciativa D2 o D5. |
| Repositorio de evidencia | Disponible al equipo. Consultable cuando aparezcan dudas en construcción o en Reporte de Impacto. |

## Mecanismos del Marco de Desarrollo que el Motor de Evidencia consume

El Motor de Evidencia se apoya en mecanismos que el [Marco de Desarrollo](#/desarrollo) ya tiene:

- **Mapeo de Oportunidades (D1):** Data y Analítica junta los aprendizajes de investigación y los lleva a la decisión trimestral.
- **Revisión Cruzada Asincrónica:** EM y PD validan mutuamente sus propuestas. Así Ingeniería entra a la exploración sin bloquearla.
- **Arranque (compuerta D2→D3):** para que la Especificación de Diseño pase, el Reporte de Hallazgos de la evaluación de concepto ya tiene que estar publicado. Si no hay reporte, no hay arranque.
- **Retrospectiva de Proceso (semana de cierre):** ahí se levantan las [señales de alerta de la investigación](#/evidencia/anti-patrones-y-red-flags:senales-de-alerta-estructurales).
- **Protocolo de Urgencias:** permite brincarse la investigación formal cuando se cumplen los criterios estrictos del Marco de Desarrollo. Es una excepción y pide Post Mortem obligatorio.

## Ciclo completo: de la exploración al Reporte de Impacto

El ciclo se cierra cuando los hallazgos de la investigación se contrastan con los resultados reales:

![La investigación de cada fase, en orden: aprendizajes en D1, evaluación de concepto con su veredicto en D2, usabilidad en D3, usuarios beta o lanzamiento discreto en D4 y Reporte de Impacto en D5. Al final, una pregunta: ¿se cumplió lo que predijo la investigación? Si sí, se guarda como conocimiento en el repositorio. Si no, es una señal de alerta, se revisa en la semana de cierre y el ciclo vuelve a empezar.](assets/graficos/ciclo-de-la-evidencia.svg)

Aquí se ve si la investigación predice o adivina. Es también la mejor auditoría para un agente que analiza: compara lo que concluyó con lo que terminó pasando. Si los Reportes de Impacto contradicen las predicciones una y otra vez, el motor está roto y lo que hay que arreglar es la práctica, porque cambiar la documentación no alcanza.
