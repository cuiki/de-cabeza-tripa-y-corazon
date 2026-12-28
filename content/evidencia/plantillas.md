# Plantillas

*Sección de [Motor de Evidencia](#/evidencia)*

Hay dos tipos de plantillas. Aquí se dice qué es cada una, cuándo se usa y quién la llena. Las plantillas completas están en [Plantillas, Guías y Craft](#/plantillas).

- **Operativas.** El Plan, el Brief y todo lo que cuelga de ellos. Sin ellas no hay estudio.
- **De soporte y método.** Aceleran tareas puntuales. Se puede hacer una sesión sin ellas, pero ahorran tiempo y errores. Complementan al Brief.

## Plantillas operativas

El flujo estándar usa 5 plantillas.

**Cómo se relacionan**

![El Plan de Investigación es el documento padre de la iniciativa. De él cuelgan el Research Brief, uno por test, con sus Notas de Sesión; la Estrategia de Análisis, que dice cómo se procesa el dato, y el Reporte de Hallazgos, que se anexa al Initiative Spec.](assets/graficos/plantillas-de-research.svg)

**Regla de oro:** ningún test sin Brief firmado · ningún reporte sin Estrategia · ningún hallazgo al Initiative Spec sin presentación al equipo.

<!-- tarjetas -->

### Plan de Investigación

![](assets/portadas/doc-plan.svg)

Documento padre por iniciativa. Cubre objetivo, metodología, reclutamiento, logística, criterios de éxito, riesgos.

| Campo | Detalle |
| --- | --- |
| Cuándo se usa | En Planeación · al inicio de cada iniciativa de Discovery, antes de reclutar. Se redacta cuando aparece la duda y se firma antes de buscar participantes. |
| Fase | D1 (research generativo) · D2 (concept tests) · D3 (usabilidad async). Vive en la sub-página correspondiente del Initiative Spec. |
| Quién la usa | Owner: PD (redacta y conduce). Sign-off: PM + PD. Observador: Data & Analytics. Recruiter: Customer Success. |
| Cómo se relaciona | Es el padre. Adentro vive el Research Brief (uno o varios), la Estrategia de Análisis, y referencia al Reporte de Hallazgos como output. |

[Abrir la plantilla](#/plantillas/plan-de-investigacion)

### Research Brief

![](assets/portadas/doc-brief.svg)

Anexo operativo del Plan. Una página de hipótesis, observables, guion en 4 bloques, escenarios scripted, prompts de respaldo, plantilla de notas. Pieza que el facilitador tiene en pantalla durante cada sesión.

| Campo | Detalle |
| --- | --- |
| Cuándo se usa | En Planeación (redacción) y Ejecución (durante cada sesión). Antes de cada test individual dentro del Plan. |
| Fase | Misma que el Plan que lo contiene (D1, D2, D3). |
| Quién la usa | Owner: PD (redacta y ejecuta). Sign-off: junto con el Plan. Audiencia operativa: facilitador + observador. |
| Cómo se relaciona | Anexo del Plan. Si una iniciativa tiene varios tests (ej: piloto + concept test), tiene un Brief por cada uno. |

[Abrir la plantilla](#/plantillas/research-brief)

### Notas de Sesión

![](assets/portadas/doc-notas.svg)

Plantilla simple por sesión moderada: pre-flight check, captura cronológica por bloque (Cita / Observación / Inferencia), tagging por apuesta y valencia, debrief facilitador-observador.

| Campo | Detalle |
| --- | --- |
| Cuándo se usa | En Ejecución · durante y después de cada sesión moderada. |
| Fase | Misma que el Brief que las activa. |
| Quién la usa | Owner: observador (captura en vivo) + facilitador (debrief). |
| Cómo se relaciona | Una hoja por sesión. Al cerrar el estudio, todas se consolidan al sheet maestro para el análisis. |
| Recurso paralelo | Hay una versión en hoja de cálculo, aparte, con fórmulas para el análisis cuantitativo (tagging por apuesta, conteos de valencia, veredicto preliminar automático). Úsala para tagging. Para notas conceptuales alcanza con la versión en texto. |

[Abrir la plantilla](#/plantillas/notas-de-sesion)

### Estrategia de Análisis

![](assets/portadas/doc-estrategia.svg)

Anexo del Plan. Define cómo se ejecutan los 4 pasos del análisis (Revisar → Codificar → Temáticas → Insights), con análisis a ciegas, triangulación, regla del N≥3, y los 5 outputs del análisis.

| Campo | Detalle |
| --- | --- |
| Cuándo se usa | En Comunicación (preparación) · apenas se cierra la ejecución, antes de tagear. |
| Fase | Misma que el Plan. |
| Quién la usa | Owner: PD (redacta y ejecuta). Co-facilita: observador (análisis a ciegas). Revisor: par (revisión cruzada del reporte). |
| Cómo se relaciona | Anexo del Plan. Su output alimenta el Reporte de Hallazgos. |

[Abrir la plantilla](#/plantillas/estrategia-de-analisis)

### Reporte de Hallazgos

![](assets/portadas/doc-reporte.svg)

Output final del estudio. Resumen ejecutivo con veredicto (Verde / Ámbar / Rojo), contexto, validez, hallazgos por apuesta con insights (Hallazgo · Interpretación · Implicación), recomendación.

| Campo | Detalle |
| --- | --- |
| Cuándo se usa | En Comunicación · al cierre del análisis. Se presenta en vivo al equipo en una sesión de 30 min, sin mandarlo por Slack. |
| Fase | Se anexa a la sub-página del Initiative Spec según fase: D2 (concept test, antes del Kick-off), D3 (usabilidad post-UI, antes del Checkpoint 2), D5 (post-release, en el Impact Report). |
| Quién la usa | Owner: PD (redacta y presenta). Audiencia: equipo completo (decide en sesión). |
| Cómo se relaciona | Output final. Cierra el estudio. La decisión Build / Pivot / No build se discute con el equipo en la presentación en vivo y la firma PM, con el reporte como input. |

[Abrir la plantilla](#/plantillas/reporte-de-hallazgos)



<!-- /tarjetas -->

**Resumen de las plantillas operativas**

| Plantilla | Etapa | Fase | Owner | Padre / Anexo |
| --- | --- | --- | --- | --- |
| [Plan de Investigación](#/plantillas/plan-de-investigacion) | Planeación | D1 / D2 / D3 | PD | Padre |
| [Research Brief](#/plantillas/research-brief) | Planeación / Ejecución | D1 / D2 / D3 | PD | Anexo del Plan |
| [Notas de Sesión](#/plantillas/notas-de-sesion) | Ejecución | D1 / D2 / D3 | Observador | Anexo del Brief |
| [Estrategia de Análisis](#/plantillas/estrategia-de-analisis) | Comunicación | D1 / D2 / D3 | PD | Anexo del Plan |
| [Reporte de Hallazgos](#/plantillas/reporte-de-hallazgos) | Comunicación | D2 / D3 / D5 | PD | Output final |

## Plantillas de soporte y método

Ninguna es obligatoria. Usa la que le sirva a tu estudio:

| Plantilla | Cuándo aplica | Relación con el Brief |
| --- | --- | --- |
| [Probing Questions](#/plantillas/probing-questions) | Toda sesión moderada | Banco de preguntas para insertar en el guion del Brief |
| [Guía de Discusión para Entrevista](#/plantillas/guia-de-discusion) | Estudios generativos (entrevistas) | Sustituye o complementa el guion del Brief |
| [Script para Prueba de Usabilidad Moderada](#/plantillas/script-usabilidad) | Estudios evaluativos con UI | Sustituye o complementa el guion del Brief |
| [Preguntas para Investigación de Dashboard](#/plantillas/preguntas-dashboard) | Iniciativas con dashboards/data-viz | Complementa el guion con preguntas del dominio |
| [Debrief y Síntesis Rápida](#/plantillas/debrief-sintesis) | Post-sesión, día mismo | Acelera el debrief facilitador-observador entre el cierre de sesión y el análisis formal |
