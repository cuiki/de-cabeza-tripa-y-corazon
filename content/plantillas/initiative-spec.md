# Initiative Spec

*Plantilla de todo el equipo · fases D1 a D5*

El Initiative Spec es **un solo documento por iniciativa**. Nace cuando la iniciativa se aprueba en el Opportunity Mapping y se llena por partes: cada sub-página se activa cuando arranca su fase. Por qué funciona así está en [El Initiative Spec](#/desarrollo/el-initiative-spec).

Esta plantilla trae la página raíz y los registros que no tienen documento propio. Lo demás tiene su propia plantilla y aquí solo se enlaza.

| Sub-página | Qué contiene | Quién la llena | Cuándo se activa |
| --- | --- | --- | --- |
| Raíz | Resumen, metadatos, anclaje, RICE, bitácora y estado | PM | Aprobación en Opportunity Mapping |
| D1 · Discover | [PRD](#/plantillas/prd) | PM, con Data & Analytics y PD | Aprobación en Opportunity Mapping |
| D2 · Design | [Product Design Brief](#/plantillas/product-design-brief), [Plan de Investigación](#/plantillas/plan-de-investigacion), [Reporte de Hallazgos](#/plantillas/reporte-de-hallazgos), [RFC](#/plantillas/rfc), [Product Design Spec](#/plantillas/product-design-spec) y los registros de D2 | PD y EM | Gate D1 → D2 |
| D3 · Develop | Registros de D3 y [ADR](#/plantillas/adr) si aplica | EM | Gate D2 → D3 |
| D4 · Deploy | [Release Checklist](#/plantillas/release-checklist) | EM, Data & Analytics, Customer Success y PD | Gate D3 → D4 |
| D5 · Deliver | [Impact Report](#/plantillas/impact-report) y [Post Mortem](#/plantillas/post-mortem) si aplica | Data & Analytics y PM | Gate D4 → D5 |

> **Regla:** una sub-página que no aplica se marca «No aplica» y se dice por qué. Si solo se deja vacía o no aparece, se confunde con un olvido.

<!-- plantilla -->

## Página raíz

### Resumen ejecutivo

[2 o 3 párrafos: qué pasa hoy, por qué importa y qué propone esta iniciativa. Quien no estuvo en ninguna reunión debe entenderla con esto.]

### 1 · Metadatos

| Campo | Valor |
| --- | --- |
| Responsable de producto (PM) | [Nombre] |
| Responsable técnico (EM) | [Nombre] |
| Responsable de diseño (PD) | [Nombre] |
| Responsable de medición (Data & Analytics) | [Nombre] |
| Iniciativa anterior | [Link o «Ninguna»] |
| Carril | [Discovery · alta incertidumbre / Delivery · baja incertidumbre] |
| Fecha de inicio | [AAAA-MM-DD] |
| Fecha estimada de release | [AAAA-MM-DD o por etapas] |
| Tipo de release | [Se define en el Kick-off de D4: nivel de lanzamiento + clasificación de riesgo] |

### 2 · Anclaje estratégico

- **NSM:** [métrica]
- **Outcome del trimestre:** [de línea base a meta, con fecha]
- **Oportunidad que resuelve:** [el problema, en palabras del usuario]
- **Hipótesis causal resumida:** [una oración; la versión completa va en el PRD]

### 3 · RICE Score

| Reach (1 a 10) | Impact (1 a 10) | Confidence (0.5 / 1.0 / 2.0) | Effort (1 a 5) | Score |
| --- | --- | --- | --- | --- |
| [ ] | [ ] | [ ] | [ ] | [(R × I × C) ÷ E] |

**Justificación breve:** [una línea por variable. Di qué dato la sostiene.]

_Las escalas de cada variable están en el [Opportunity Solution Tree](#/plantillas/opportunity-solution-tree), en la parte del RICE Score._

### 4 · Bitácora y decisiones tomadas

_Registro cronológico, lo más reciente arriba. Aquí van las decisiones, los cambios de alcance aprobados y los hechos que después expliquen un resultado._

- **[AAAA-MM-DD] · [Qué pasó o qué se decidió].** [Por qué y quién lo aprobó.]

### 5 · Estado actual y próximos pasos

- **Fase:** [D1 / D2 / D3 / D4 / D5]
- **Estado:** [qué está listo y qué falta]
- **Siguiente paso:** [acción, responsable y fecha]

## D1 · Discover

El contenido es el [PRD](#/plantillas/prd), que incluye el gate D1 → D2.

## D2 · Design

**Responsables:** PD (Brief, research y Design Spec) y EM (RFC).

**Objetivo:** definir la solución técnica y la de diseño, y fundirlas en un solo plan aprobado en el Kick-off.

### 1 · Documentos de la fase

| Documento | Alta incertidumbre · Discovery | Baja incertidumbre · D2 ligero |
| --- | --- | --- |
| [Product Design Brief](#/plantillas/product-design-brief) | Obligatorio | No aplica |
| [Plan de Investigación](#/plantillas/plan-de-investigacion) | Obligatorio | No aplica |
| [Reporte de Hallazgos](#/plantillas/reporte-de-hallazgos) | Obligatorio | No aplica |
| [RFC](#/plantillas/rfc) | Obligatorio | Obligatorio |
| [Product Design Spec](#/plantillas/product-design-spec) | Obligatorio | Obligatorio |

> Si durante el D2 ligero aparece incertidumbre significativa, la iniciativa vuelve a Discovery.

### 2 · Revisión cruzada asíncrona (EM ↔ PD)

| Quién revisa | Observación | Respuesta o cambio | Estado |
| --- | --- | --- | --- |
| EM revisa el Design Spec | [¿Es viable técnicamente?] | [ ] | [Abierta / Resuelta] |
| PD revisa el RFC | [¿Respeta los estándares de usabilidad?] | [ ] | [Abierta / Resuelta] |

### 3 · Pre-mortem

_Imaginen que la iniciativa ya salió y fracasó. ¿Qué la hizo fallar?_

| Razón potencial de fallo | Severidad | Mitigación |
| --- | --- | --- |
| [Razón] | [Alta / Media / Baja] | [Mitigación] |

### 4 · Registro del Kick-off

- **Fecha:** [AAAA-MM-DD]
- **Asistentes:** [nombres y roles]
- **Decisiones:** [lista]
- **Esfuerzo estimado:** [Sprints]

### 5 · Definition of Ready · gate D2 → D3

- [ ] PRD, RFC y Design Spec aprobados en el Kick-off
- [ ] En carril Discovery: Brief firmado y Reporte de Hallazgos publicado
- [ ] Revisión cruzada EM ↔ PD documentada y resuelta
- [ ] Pre-mortem completado y mitigaciones acordadas
- [ ] Eventos de analytics listados y validados contra el PRD
- [ ] Plan de rollback esbozado

## D3 · Develop

**Responsable:** EM.

**Objetivo:** construir la solución minimizando costo y riesgo técnico, y entregar en staging algo que pase los dos Design Reviews.

### 1 · Registro del Product Jam

- **Fecha:** [AAAA-MM-DD]
- **Asistentes:** [nombres y roles]
- **Plan de release confirmado:** [fecha objetivo]
- **Ajustes de alcance detectados:** [lista o «Ninguno»]

### 2 · ADR

- [ ] Sí aplica: [link al ADR](#/plantillas/adr)
- [ ] No aplica: [por qué]

### 3 · Scope Creep Log

_Cada cambio de alcance se documenta aquí **antes** de ejecutarse. Solo PM lo aprueba o lo rechaza._

| Fecha | Cambio propuesto | Propuesto por | Justificación | Decisión de PM | Impacto en esfuerzo |
| --- | --- | --- | --- | --- | --- |
| [AAAA-MM-DD] | [Qué cambia] | [Nombre y rol] | [Contra el Outcome y la evidencia] | [Aprobado / Rechazado] | [Sprints o días] |

### 4 · Design Review · Checkpoint 1 (mitad del Sprint)

- **Fecha:** [AAAA-MM-DD]
- **Revisa (PD):** [Nombre]
- **Desviaciones y corrección acordada:** [lista]
- **Resultado:** [Continúa / Corregir antes de seguir]

### 5 · Design Review · Checkpoint 2 (cierre de D3)

- **Fecha:** [AAAA-MM-DD]
- **Revisa (PD):** [Nombre]
- **Resultado:** [Aprobado / Requiere iteración]
- **Observaciones finales:** [lista o «Ninguna»]

_Cómo se conducen: [Cómo llevar un Design Review](#/guias/design-review)._

### 6 · Definition of Ready · gate D3 → D4

- [ ] Checkpoints 1 y 2 completados y aprobados
- [ ] Tests automatizados pasando
- [ ] Eventos de analytics instrumentados en el código
- [ ] Plan de rollback implementado (feature flag u otro mecanismo)
- [ ] Sin bugs críticos abiertos
- [ ] ADR documentado, si aplica
- [ ] Scope Creep Log al día

## D4 · Deploy

El contenido es el [Release Checklist](#/plantillas/release-checklist). Si la iniciativa sale por etapas, se llena uno por etapa.

## D5 · Deliver

El contenido es el [Impact Report](#/plantillas/impact-report). Su fecha se agenda desde el Kick-off de D4.

### ¿Aplica Post Mortem?

- [ ] Sí aplica: [link al Post Mortem](#/plantillas/post-mortem)
- [ ] No aplica: se revisaron los criterios y ninguno se cumple
