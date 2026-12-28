# Conexión con el Marco de Desarrollo

*Sección de [Motor de Evidencia](#/evidencia)*

## Mapeo a las 5Ds

Cada fase del [Marco de Desarrollo](#/desarrollo) pide un research distinto. El método y la profundidad del Plan dependen de la fase:

| Fase | Sub-página del Initiative Spec | Research que alimenta | Cuándo se ejecuta |
| --- | --- | --- | --- |
| D1 · Discover | PRD | Entrevistas generativas · análisis de feedback Customer Success · analytics · fake doors | Antes del Opportunity Mapping (continuo, durante Cooldown del Discovery Track). |
| D2 · Design | Design Spec / RFC | Pruebas de concepto · tests de preferencia · card sorting · una versión chica con un grupo chico, en la ruta [Lanzar para aprender](#/desarrollo/la-bifurcacion-discovery-vs-delivery) | Discovery Sprint (3 semanas). |
| D3 · Develop | ADR / diseño detallado | Pruebas de usabilidad async (validación de UI a detalle) | Delivery Sprint, con la primera versión que funcione y antes del Checkpoint 2. |
| D4 · Deploy | [Release Checklist](#/plantillas/release-checklist) | Validación con beta users · soft launch | Antes del release general. |
| D5 · Deliver | [Impact Report](#/plantillas/impact-report) | Análisis de cohort post-release · encuesta de satisfacción · A/B test | 30 días post-release (continuo) o mes 1 + mes 3 (periódico). |

![El Motor de Evidencia hace research continuo y alimenta tres fases: D1 · Discover, D2 · Design y D5 · Deliver.](assets/graficos/evidencia-y-fases.svg)

## Cadencia: Sprint vs Cooldown

El [Marco de Desarrollo](#/desarrollo) organiza el trabajo en ciclos de **3 semanas de Sprint + 1 semana de Cooldown**. El research se asigna distinto a cada uno:

| Etapa | Foco del Discovery Track | Tipo de research típico |
| --- | --- | --- |
| Sprint (3 sem) | Iniciativas activas en D1/D2. Concept tests con prototipo, sesiones moderadas, análisis. | Evaluativo descriptivo (concept tests). Análisis de estudios concluidos. |
| Cooldown (1 sem) | Preparación del siguiente ciclo. Revisión de feedback acumulado. Repaso de los Planes abiertos y auditoría de lo que analizaron los agentes. | Generativo (entrevistas exploratorias). Triangulación de tickets de Customer Success con métricas de Data & Analytics. Consolidación de insights. |

**Regla operativa:** el Plan de Investigación se escribe cuando aparece la duda, en cualquier semana, y se firma antes de reclutar. Esperar al Cooldown tenía sentido cuando redactarlo tomaba días.

Lo que sí delata un research solution-first ([anti-patrón de planeación](#/evidencia/anti-patrones-y-red-flags:anti-patrones-en-la-planeacion)) es que el Plan describa la solución antes que la pregunta. Eso puede pasar en cualquier semana, y es lo primero que se revisa al firmar.

## RACI: quién hace qué en cada estudio

El [Marco de Desarrollo](#/desarrollo) define la RACI por fase. En research queda así:

| Rol | Responsabilidad en research |
| --- | --- |
| PD (Product Design) | Facilita el Motor de Evidencia. R en D1 y D2. Es dueño del proceso de investigación: redacta Planes, Briefs, Estrategias y Reportes, conduce sesiones moderadas y saca los insights a partir de lo que aportan las demás áreas. |
| Data & Analytics (Growth) | R en D1 (capa cuantitativa). Aporta datos de comportamiento y triangula lo cualitativo con lo cuantitativo para el facilitador. Lleva los insights consolidados al Opportunity Mapping. Bajo Product-Led Growth, conecta el comportamiento medido con la evidencia cualitativa. |
| Customer Success | C en research formal. Es el canal de voz del cliente: recopila feedback cualitativo continuo, categoriza tickets con dimensiones etnográficas y sirve como recruiter. Presenta en el Opportunity Mapping las fricciones de los clientes. |
| EM / Engineering | C en D1, R en D3 a D4. Aporta evaluación temprana de viabilidad técnica vía Revisión Cruzada Asincrónica (ver la [RACI por fase](#/desarrollo/matriz-de-responsabilidades-raci-por-fase)). |
| PM (Product Manager) | A en D1. Sign-off del scope del Plan cuando alimenta el OST. Defiende el rigor de evidencia bajo presión. Firma la decisión en la sesión de presentación, después de discutirla con el equipo. |

Un agente puede ayudar en cualquiera de estas filas, siempre de parte de alguien. Qué le toca en cada etapa está en la [portada del Motor de Evidencia](#/evidencia).

Roles operativos por sesión (propios del Motor de Evidencia):

- **Facilitador:** conduce. Default: PD.
- **Observador silente:** codifica en paralelo. Puede ser Data & Analytics, otro PD, o alguien de Customer Success entrenado.
- **Recruiter:** convoca participantes. Default: Customer Success.

## Qué entra al Initiative Spec, dónde y cuándo

Cada output del research tiene su lugar en el Initiative Spec:

| Output | Va a | Cuándo |
| --- | --- | --- |
| Hallazgos generativos (entrevistas, análisis de tickets) | Sub-página D1 (PRD) | Antes del Opportunity Mapping. |
| [Plan de Investigación](#/plantillas/plan-de-investigacion) | Anexo D1 o D2 (según fase) | Al inicio del estudio. |
| [Reporte de Hallazgos](#/plantillas/reporte-de-hallazgos) (concept test) | Sub-página D2 (Design Spec) | Al cierre del estudio, antes del Kick-off. |
| [Reporte de Hallazgos](#/plantillas/reporte-de-hallazgos) (usabilidad) | Sub-página D3 (ADR) | Al cierre, antes del Checkpoint 2. |
| Análisis post-release | Sub-página D5 ([Impact Report](#/plantillas/impact-report)) | 30 días post-release. |

## Quién consume cada output

| Output | Audiencia primaria |
| --- | --- |
| [Plan de Investigación](#/plantillas/plan-de-investigacion) | PM (sign-off de scope) · Data & Analytics (validación de hipótesis a probar) · PD (ejecutor) |
| [Research Brief](#/plantillas/research-brief) | PD (ejecutor) · observador de la sesión · recruiter |
| [Reporte de Hallazgos](#/plantillas/reporte-de-hallazgos) | Equipo completo. Anexo en Initiative Spec D2 o D5. |
| Repositorio de evidencia | Disponible al equipo. Consultable cuando aparezcan dudas en Delivery o en Impact Report. |

## Mecanismos del Marco de Desarrollo que el Motor de Evidencia consume

El Motor de Evidencia se apoya en mecanismos que el [Marco de Desarrollo](#/desarrollo) ya tiene:

- **Opportunity Mapping (D1):** Data & Analytics junta los insights de research y los lleva a la decisión trimestral.
- **Revisión Cruzada Asincrónica:** EM y PD validan mutuamente sus propuestas. Así Engineering entra al Discovery sin bloquearlo.
- **Kick-off (gate D2→D3):** para que el Design Spec pase, el Reporte de Hallazgos del concept test ya tiene que estar publicado. Si no hay reporte, no hay Kick-off.
- **Retrospectiva de Proceso (Cooldown):** ahí se levantan las [red flags del research](#/evidencia/anti-patrones-y-red-flags:red-flags-estructurales).
- **Protocolo de Urgencias:** permite brincarse el research formal cuando se cumplen los criterios estrictos del Marco de Desarrollo. Es una excepción y pide post-mortem obligatorio.

## Ciclo completo: del Discovery al Impact Report

El ciclo se cierra cuando los hallazgos del research se contrastan con los resultados reales:

![El research de cada fase, en orden: insights en D1, concept test con su veredicto en D2, usabilidad en D3, beta users o soft launch en D4 e Impact Report en D5. Al final, una pregunta: ¿se cumplió lo que predijo el research? Si sí, se guarda como conocimiento en el repositorio. Si no, es una red flag, se revisa en el Cooldown y el ciclo vuelve a empezar.](assets/graficos/ciclo-de-la-evidencia.svg)

Aquí se ve si el research predice o adivina. Es también la mejor auditoría para un agente que analiza: compara lo que concluyó con lo que terminó pasando. Si los Impact Reports contradicen las predicciones una y otra vez, el motor está roto y lo que hay que arreglar es la práctica, porque cambiar la documentación no alcanza.
