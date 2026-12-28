# El Initiative Spec

*Sección de [Marco de Desarrollo](#/desarrollo)*

Cada iniciativa tiene **un solo documento**. Nace cuando se aprueba y se llena por partes: cada sección se aprueba cuando toca su fase.

Con agentes pesa todavía más que sea uno solo. Es lo que lee un agente que no estuvo en la junta, y si hay dos versiones, dos agentes van a construir dos cosas distintas.

La plantilla [Initiative Spec](#/plantillas/initiative-spec) trae la página raíz y los registros de cada fase, listos para llenarse.

## Estructura

![Un expediente con una página raíz y cinco pestañas. En D1, el PRD. En D2, el Product Design Brief, el Plan de Investigación, el Reporte de Hallazgos, el RFC y el Product Design Spec. En D3, el ADR si aplica. En D4, el Release Checklist. En D5, el Impact Report y el Post Mortem si aplica.](assets/graficos/initiative-spec.svg)

Vive adentro de la tarea de la iniciativa, en la herramienta de gestión. La tarea lleva el estado, el responsable, las fechas y las subtareas.

| Parte | Qué lleva |
| --- | --- |
| Página raíz | Resumen ejecutivo, bitácora y estado actual de la iniciativa |
| D1 | PRD: contexto, evidencia, JTBD, requerimientos de producto, hipótesis e hipótesis causal, de la Oportunidad al Outcome y a la NSM |
| D2 | Product Design Brief (estrategia, apuestas y riesgos UX), Plan de Investigación, Reporte de Hallazgos, RFC (solución técnica) y Product Design Spec (solución final y handoff a Ingeniería) |
| D3 | ADR, si aplica |
| D4 | Release Checklist |
| D5 | Impact Report, y Post Mortem si aplica |

## Quién prepara y quién aprueba

Un agente puede escribir el borrador de cualquier sección, y varias se pueden escribir al mismo tiempo. Cada sección dice arriba dos cosas: quién la preparó, sea persona o agente, y quién la aprobó, que es siempre una persona. Mientras no tenga lo segundo es un borrador y nadie construye sobre ella para producción.

## Cuándo se aprueba cada sección

| Fase | Responsable | Qué la aprueba o la dispara |
| --- | --- | --- |
| D1: Discover | PM / Data & Analytics / PD | Aprobación en Opportunity Mapping |
| D2: Design (apertura) | PD escribe el Design Brief · consultor de método revisa · PM firma · PD escribe el Plan de Investigación y ejecuta el research | Gate D1 → D2 (Brief firmado dispara el research) |
| D2: Design (cierre) | PD (Design Spec, parte diseño) + EM (RFC, parte técnica) | Reporte de Hallazgos publicado dispara el Spec · Kick-off cierra D2 |
| D3: Develop | EM | Gate D2 → D3, que es el Kick-off |
| D4: Deploy | EM + Customer Success + PD + Data & Analytics | Gate D3 → D4 + Kick-off de D4 |
| D5: Deliver | Data & Analytics + PM | Gate D4 → D5 · el voto de cierre dice si sigue, se ajusta o se retira |

> **D2 ligero:** en las iniciativas de baja incertidumbre, D2 no tiene apertura. Se escriben el RFC y el Design Spec, y se aprueban en el Kick-off. Lo que va por la ruta Directo no lleva Initiative Spec, solo su línea en la bitácora. Ver [La Bifurcación](#/desarrollo/la-bifurcacion-discovery-vs-delivery).
