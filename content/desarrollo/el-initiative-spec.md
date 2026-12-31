# La Especificación de Iniciativa

*Sección de [Marco de Desarrollo](#/desarrollo)*

Cada iniciativa tiene **un solo documento**. Nace cuando se aprueba y se llena por partes: cada sección se aprueba cuando toca su fase.

Con agentes pesa todavía más que sea uno solo. Es lo que lee un agente que no estuvo en la junta, y si hay dos versiones, dos agentes van a construir dos cosas distintas.

La plantilla [Especificación de Iniciativa](#/plantillas/initiative-spec) trae la página raíz y los registros de cada fase, listos para llenarse.

## Estructura

![Un expediente con una página raíz y cinco pestañas. En D1, el PRD. En D2, el Resumen de Diseño, el Plan de Investigación, el Reporte de Hallazgos, el RFC y la Especificación de Diseño. En D3, el ADR si aplica. En D4, la Lista de Lanzamiento. En D5, el Reporte de Impacto y el Post Mortem si aplica.](assets/graficos/initiative-spec.svg)

Vive adentro de la tarea de la iniciativa, en la herramienta de gestión. La tarea lleva el estado, el responsable, las fechas y las subtareas.

| Parte | Qué lleva |
| --- | --- |
| Página raíz | Resumen ejecutivo, bitácora y estado actual de la iniciativa |
| D1 | PRD: contexto, evidencia, JTBD, requerimientos de producto, hipótesis e hipótesis causal, de la Oportunidad al resultado y a la NSM |
| D2 | Resumen de Diseño (estrategia, apuestas y riesgos UX), Plan de Investigación, Reporte de Hallazgos, RFC (solución técnica) y Especificación de Diseño (solución final y entrega a Ingeniería) |
| D3 | ADR, si aplica |
| D4 | Lista de Lanzamiento |
| D5 | Reporte de Impacto, y Post Mortem si aplica |

## Quién prepara y quién aprueba

Un agente puede escribir el borrador de cualquier sección, y varias se pueden escribir al mismo tiempo. Cada sección dice arriba dos cosas: quién la preparó, sea persona o agente, y quién la aprobó, que es siempre una persona. Mientras no tenga lo segundo es un borrador y nadie construye sobre ella para producción.

## Cuándo se aprueba cada sección

| Fase | Responsable | Qué la aprueba o la dispara |
| --- | --- | --- |
| D1: Descubrir | PM / Data y Analítica / PD | Aprobación de la iniciativa, en el Mapeo de Oportunidades o a medio camino |
| D2: Diseñar (apertura) | PD escribe el Resumen de Diseño · consultor de método revisa · PM aprueba · PD escribe el Plan de Investigación y ejecuta la investigación | Compuerta D1 → D2 (Resumen aprobado dispara la investigación) |
| D2: Diseñar (cierre) | PD (Especificación de Diseño, parte diseño) + EM (RFC, parte técnica) | Reporte de Hallazgos publicado dispara la Especificación · Arranque cierra D2 |
| D3: Desarrollar | EM | Compuerta D2 → D3, que es el arranque |
| D4: Desplegar | EM + Customer Success + PD + Data y Analítica | Compuerta D3 → D4 + arranque de D4 |
| D5: Demostrar | Data y Analítica + PM | Compuerta D4 → D5 · el voto de cierre dice si sigue, se ajusta o se retira |

> **D2 ligero:** en las iniciativas de baja incertidumbre, D2 no tiene apertura. Se escriben el RFC y la Especificación de Diseño, y se aprueban en el arranque. Lo que va por la ruta Directo no lleva Especificación de Iniciativa, solo su línea en la [bitácora del equipo](#/plantillas/bitacora-del-equipo). Ver [La Bifurcación](#/desarrollo/la-bifurcacion-discovery-vs-delivery).
