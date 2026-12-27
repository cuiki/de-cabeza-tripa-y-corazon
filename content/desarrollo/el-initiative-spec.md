# 5 · El Initiative Spec

*Sección de [Marco de Desarrollo](#/desarrollo)*

Cada iniciativa tiene **un solo documento**. Nace cuando se aprueba y se llena por partes: cada sección se aprueba cuando toca su fase.

Con agentes pesa todavía más que sea uno solo. Es lo que lee un agente que no estuvo en la junta, y si hay dos versiones, dos agentes van a construir dos cosas distintas.

La plantilla [Initiative Spec](#/plantillas/initiative-spec) trae la página raíz y los registros de cada fase, listos para llenarse.

## Estructura

```yaml
TASK en la herramienta de gestión: [Nombre de la iniciativa]
  Status, assignee, fechas, subtareas de trabajo
  DOC: Initiative Spec
    Pagina raiz: Resumen ejecutivo + Bitacora + estado actual de la iniciativa
    Sub-pagina D1: PRD (Contexto, evidencia, JTBD, requerimientos de producto, hipotesis, hipotesis causal Oportunidad hacia Outcome hacia NSM)
    Sub-pagina D2:
      - Product Design Brief (estrategia de diseno, apuestas, riesgos UX)
      - Plan de Investigacion + Reporte de Hallazgos (Motor de Evidencia)
      - RFC (solucion tecnica)
      - Product Design Spec (solucion final, handoff a ingenieria)
    Sub-pagina D3: ADR (si aplica)
    Sub-pagina D4: Release Checklist
    Sub-pagina D5: Impact Report + Post Mortem (si aplica)
```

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
