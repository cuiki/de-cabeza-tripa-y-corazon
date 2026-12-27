<!-- Copia de content/plantillas/initiative-spec.md. Se genera con herramientas/skills.js: los cambios van en el wiki. -->

# Initiative Spec

*Plantilla de todo el equipo · fases D1 a D5*

El Initiative Spec es **un solo documento por iniciativa**. Nace cuando la iniciativa se aprueba en el Opportunity Mapping y se llena por partes. Un agente puede adelantar borradores; cada sub-página vale cuando la firma quien tiene el voto. Por qué funciona así está en [El Initiative Spec](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/desarrollo/el-initiative-spec).

Esta plantilla trae la página raíz y los registros que no tienen documento propio. Lo demás tiene su propia plantilla y aquí solo se enlaza.

| Sub-página | Qué contiene | Quién la llena | Cuándo se activa |
| --- | --- | --- | --- |
| Raíz | Resumen, metadatos, anclaje, RICE, bitácora y estado | PM | Aprobación en Opportunity Mapping |
| D1 · Discover | [PRD](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/plantillas/prd) | PM, con Data & Analytics y PD | Aprobación en Opportunity Mapping |
| D2 · Design | [Product Design Brief](product-design-brief.md), [Plan de Investigación](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/plantillas/plan-de-investigacion), [Reporte de Hallazgos](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/plantillas/reporte-de-hallazgos), [RFC](rfc.md), [Product Design Spec](product-design-spec.md) y los registros de D2 | PD y EM | Gate D1 → D2 |
| D3 · Develop | Registros de D3 y [ADR](adr.md) si aplica | EM | Gate D2 → D3 |
| D4 · Deploy | [Release Checklist](release-checklist.md) | EM, Data & Analytics, Customer Success y PD | Gate D3 → D4 |
| D5 · Deliver | [Impact Report](impact-report.md) y [Post Mortem](post-mortem.md) si aplica | Data & Analytics y PM | Gate D4 → D5 |

> **Regla:** una sub-página que no aplica se marca «No aplica» y se dice por qué. Si solo se deja vacía o no aparece, se confunde con un olvido.

> **Lo que va por la ruta Directo no lleva Initiative Spec.** Le basta una línea en la bitácora del equipo. Las rutas están en [La Bifurcación](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/desarrollo/la-bifurcacion-discovery-vs-delivery).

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
| Carril | [Discovery · Lanzar para aprender / Discovery · Completo / Delivery · D2 ligero] |
| Por qué ese carril | [Qué tanto sabemos · qué pasa si nos equivocamos] |
| Fecha de inicio | [AAAA-MM-DD] |
| Fecha estimada de release | [AAAA-MM-DD o por etapas] |
| Tipo de release | [Se define en el Kick-off de D4: nivel de lanzamiento + clasificación de riesgo] |
| Responsable después del release | [Nombre de quien lo sostiene] |
| Fecha para decidir si sigue, se ajusta o se retira | [AAAA-MM-DD, desde el Kick-off de D4] |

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

_Las escalas de cada variable están en el [Opportunity Solution Tree](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/plantillas/opportunity-solution-tree), en la parte del RICE Score._

### 4 · Bitácora y decisiones tomadas

_Registro cronológico, lo más reciente arriba. Aquí van las decisiones, los cambios de alcance aprobados y los hechos que después expliquen un resultado._

- **[AAAA-MM-DD] · [Qué se decidió].** Se apoya en: [evidencia y qué tan firme es]. Compromete a: [qué se hace, qué se deja de hacer, cómo se regresa]. Afecta a: [quién lo va a notar y quién habló con ellos]. **Votó:** [Nombre]. Preparó: [persona o agente].
- **[AAAA-MM-DD] · [Qué pasó].** [Un hecho que sirva para entender un resultado después.]

### 5 · Estado actual y próximos pasos

- **Fase:** [D1 / D2 / D3 / D4 / D5]
- **Estado:** [qué está listo y qué falta]
- **Siguiente paso:** [acción, responsable y fecha]
- **Votos en espera:** [qué, quién vota y desde cuándo, o «Ninguno»]

### 6 · Para el agente que llega hoy

_Lo que necesita saber alguien que no estuvo en ninguna junta._

- **Puede hacer solo:** [tareas, con la regla contra la que se revisan]
- **Lleva voto:** [qué, y de quién]
- **Ya se descartó:** [qué, y por qué]
- **Deja registro en:** [dónde anota qué hizo, qué decidió sin preguntar y qué dejó fuera]

## D1 · Discover

El contenido es el [PRD](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/plantillas/prd), que incluye el gate D1 → D2.

## D2 · Design

**Responsables:** PD (Brief, research y Design Spec) y EM (RFC).

**Objetivo:** definir la solución técnica y la de diseño, y fundirlas en un solo plan aprobado en el Kick-off.

_Los borradores se pueden escribir al mismo tiempo. Las firmas van en orden: Brief, Reporte de Hallazgos, y después RFC y Design Spec._

### 1 · Documentos de la fase

| Documento | Discovery completo | Lanzar para aprender | D2 ligero |
| --- | --- | --- | --- |
| [Product Design Brief](product-design-brief.md) | Obligatorio | No aplica | No aplica |
| [Plan de Investigación](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/plantillas/plan-de-investigacion) | Obligatorio | Corto: grupo, umbral y fecha de cierre | No aplica |
| [Reporte de Hallazgos](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/plantillas/reporte-de-hallazgos) | Obligatorio | Corto: veredicto y decisión | No aplica |
| [RFC](rfc.md) | Obligatorio | Solo qué se toca y cómo se regresa | Obligatorio |
| [Product Design Spec](product-design-spec.md) | Obligatorio | No aplica hasta que pase | Obligatorio |

> Si durante el D2 ligero aparece incertidumbre significativa, la iniciativa vuelve a Discovery.

### 2 · Revisión cruzada asíncrona (EM ↔ PD)

_Un agente puede hacer la primera pasada y llenar las observaciones. EM y PD las contestan._

| Quién revisa | Observación | Respuesta o cambio | Estado |
| --- | --- | --- | --- |
| Cruce entre RFC y Design Spec | [Qué promete uno que el otro no contempla] | [ ] | [Abierta / Resuelta] |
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
- [ ] En Discovery completo: Brief firmado y Reporte de Hallazgos publicado
- [ ] Revisión cruzada EM ↔ PD documentada y resuelta
- [ ] Pre-mortem completado y mitigaciones acordadas
- [ ] Eventos de analytics listados y validados contra el PRD
- [ ] Plan de rollback esbozado
- [ ] Escrito qué puede hacer un agente solo y qué lleva voto (sección 6 de la página raíz)

## D3 · Develop

**Responsable:** EM.

**Objetivo:** construir la solución minimizando costo y riesgo técnico, y entregar en staging algo que pase los dos Design Reviews.

### 1 · Registro del Product Jam

- **Fecha:** [AAAA-MM-DD]
- **Asistentes:** [nombres y roles]
- **Versión que se usó:** [link]
- **Dónde se atoró la gente:** [lista]
- **Plan de release confirmado:** [fecha objetivo]
- **Ajustes de alcance detectados:** [lista o «Ninguno»]

### 2 · ADR

- [ ] Sí aplica: [link al ADR](adr.md)
- [ ] No aplica: [por qué]

### 3 · Scope Creep Log

_Cada cambio de alcance se documenta aquí **antes** de ejecutarse. Solo PM lo aprueba o lo rechaza._

| Fecha | Cambio propuesto | Propuesto por | Justificación | Decisión de PM | Impacto en esfuerzo |
| --- | --- | --- | --- | --- | --- |
| [AAAA-MM-DD] | [Qué cambia] | [Nombre y rol] | [Contra el Outcome y la evidencia] | [Aprobado / Rechazado] | [Sprints o días] |

### 4 · Design Review · Checkpoint 1 (en el Product Jam)

- **Fecha:** [AAAA-MM-DD]
- **Revisa (PD):** [Nombre]
- **Desviaciones y corrección acordada:** [lista]
- **Resultado:** [Continúa / Corregir antes de seguir]

### 5 · Design Review · Checkpoint 2 (cierre de D3)

- **Fecha:** [AAAA-MM-DD]
- **Revisa (PD):** [Nombre]
- **Desviaciones de la revisión continua:** [encontradas] · [corregidas] · [aceptadas como deuda]
- **Resultado:** [Aprobado / Requiere iteración]
- **Observaciones finales:** [lista o «Ninguna»]

_Cómo se conducen: [Cómo llevar un Design Review](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/guias/design-review)._

### 6 · Definition of Ready · gate D3 → D4

- [ ] Checkpoints 1 y 2 completados y aprobados
- [ ] Tests automatizados pasando
- [ ] Eventos de analytics instrumentados en el código
- [ ] Plan de rollback implementado (feature flag u otro mecanismo) y probado
- [ ] Sin bugs críticos abiertos
- [ ] ADR documentado, si aplica
- [ ] Scope Creep Log al día

## D4 · Deploy

El contenido es el [Release Checklist](release-checklist.md). Si la iniciativa sale por etapas, se llena uno por etapa.

## D5 · Deliver

El contenido es el [Impact Report](impact-report.md). Su fecha se agenda desde el Kick-off de D4.

### Voto de cierre

- **Decisión:** [Sigue / Se ajusta / Se retira]
- **Votó (PM):** [Nombre] · [AAAA-MM-DD]
- **Siguiente fecha de revisión:** [AAAA-MM-DD, o «No aplica» si se retira]

### ¿Aplica Post Mortem?

- [ ] Sí aplica: [link al Post Mortem](post-mortem.md)
- [ ] No aplica: se revisaron los criterios y ninguno se cumple
