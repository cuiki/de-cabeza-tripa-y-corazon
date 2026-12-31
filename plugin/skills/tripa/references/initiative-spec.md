<!-- Copia de content/plantillas/initiative-spec.md. Se genera con herramientas/skills.js: los cambios van en el wiki. -->

# Especificación de Iniciativa

*Plantilla de todo el equipo · fases D1 a D5*

La Especificación de Iniciativa es **un solo documento por iniciativa**. Nace cuando la iniciativa se aprueba, en el Mapeo de Oportunidades o a medio camino, y se llena por partes. Un agente puede adelantar borradores; cada sub-página vale cuando la aprueba quien tiene el voto. Por qué funciona así está en [La Especificación de Iniciativa](https://cuiki.github.io/de-cabeza-tripa-y-corazon/desarrollo/la-especificacion-de-iniciativa/).

Esta plantilla trae la página raíz y los registros que no tienen documento propio. Lo demás tiene su propia plantilla y aquí solo se enlaza.

| Sub-página | Qué contiene | Quién la llena | Cuándo se activa |
| --- | --- | --- | --- |
| Raíz | Resumen, metadatos, anclaje, RICE, bitácora y estado | PM | Aprobación de la iniciativa |
| D1 · Descubrir | [PRD](https://cuiki.github.io/de-cabeza-tripa-y-corazon/plantillas/prd/) | PM, con Data y Analítica y PD | Aprobación de la iniciativa |
| D2 · Diseñar | [Resumen de Diseño](product-design-brief.md), [Plan de Investigación](https://cuiki.github.io/de-cabeza-tripa-y-corazon/plantillas/plan-de-investigacion/), [Reporte de Hallazgos](https://cuiki.github.io/de-cabeza-tripa-y-corazon/plantillas/reporte-de-hallazgos/), [RFC](rfc.md), [Especificación de Diseño](product-design-spec.md) y los registros de D2 | PD y EM | Compuerta D1 → D2 |
| D3 · Desarrollar | Registros de D3 y [ADR](adr.md) si aplica | EM | Compuerta D2 → D3 |
| D4 · Desplegar | [Lista de Lanzamiento](release-checklist.md) | EM, Data y Analítica, Customer Success y PD | Compuerta D3 → D4 |
| D5 · Demostrar | [Reporte de Impacto](impact-report.md) y [Post Mortem](post-mortem.md) si aplica | Data y Analítica y PM | Compuerta D4 → D5 |

> **Regla:** una sub-página que no aplica se marca "No aplica" y se dice por qué. Si solo se deja vacía o no aparece, se confunde con un olvido.

> **Lo que va por la ruta Directo no lleva Especificación de Iniciativa.** Le basta una línea en la [bitácora del equipo](https://cuiki.github.io/de-cabeza-tripa-y-corazon/plantillas/bitacora-del-equipo/). Las rutas están en [La Bifurcación](https://cuiki.github.io/de-cabeza-tripa-y-corazon/desarrollo/la-bifurcacion/).

## Página raíz

### Resumen ejecutivo

[2 o 3 párrafos: qué pasa hoy, por qué importa y qué propone esta iniciativa. Quien no estuvo en ninguna reunión debe entenderla con esto.]

### Metadatos

| Campo | Valor |
| --- | --- |
| Tipo de iniciativa | [[Producto / Infraestructura / Deuda y mantenimiento / Apoyo a otras áreas](iniciativas.md)] |
| Responsable de producto (PM) | [Nombre] |
| Responsable técnico (EM) | [Nombre] |
| Responsable de diseño (PD) | [Nombre] |
| Responsable de medición (Data y Analítica) | [Nombre] |
| Iniciativa anterior | [Enlace o "Ninguna"] |
| Carril | [Exploración · Lanzar para aprender / exploración · Completo / construcción · D2 ligero] |
| Por qué ese carril | [Qué tanto sabemos · qué pasa si nos equivocamos] |
| Fecha de inicio | [AAAA-MM-DD] |
| Fecha estimada de lanzamiento | [AAAA-MM-DD o por etapas] |
| Tipo de lanzamiento | [Se define en el arranque de D4: nivel de lanzamiento + clasificación de riesgo] |
| Responsable después del lanzamiento | [Nombre de quien lo sostiene] |
| Fecha para decidir si sigue, se ajusta o se retira | [AAAA-MM-DD, desde el arranque de D4] |

### Anclaje estratégico

- **NSM:** [métrica]
- **Resultado del trimestre:** [de línea base a meta, con fecha]
- **Oportunidad que resuelve:** [el problema, en palabras del usuario]
- **Hipótesis causal resumida:** [una oración; la versión completa va en el PRD]

### Puntaje RICE

| Alcance (1 a 10) | Impacto (1 a 10) | Confianza (0.5 / 1.0 / 2.0) | Esfuerzo (1 a 5) | Puntaje |
| --- | --- | --- | --- | --- |
| [ ] | [ ] | [ ] | [ ] | [(R × I × C) ÷ E] |

**Justificación breve:** [una línea por variable. Di qué dato la sostiene.]

_Las escalas de cada variable están en el [Árbol de Oportunidades](https://cuiki.github.io/de-cabeza-tripa-y-corazon/plantillas/arbol-de-oportunidades/), en la parte del puntaje RICE._

### Bitácora y decisiones tomadas

_Registro cronológico, lo más reciente arriba. Aquí van las decisiones, los cambios de alcance aprobados y los hechos que después expliquen un resultado._

- **[AAAA-MM-DD] · [Qué se decidió].** Se apoya en: [evidencia y qué tan confiable es]. Se descartó: [qué, y por qué]. Compromete a: [qué se hace, qué se deja de hacer, cómo se regresa]. Afecta a: [quién lo va a notar y quién habló con ellos]. **Votó:** [Nombre]. Preparó: [persona o agente].
- **[AAAA-MM-DD] · [Qué pasó].** [Un hecho que sirva para entender un resultado después.]

### Estado actual y próximos pasos

- **Fase:** [D1 / D2 / D3 / D4 / D5]
- **Estado:** [qué está listo y qué falta]
- **Siguiente paso:** [acción, responsable y fecha]
- **Votos en espera:** [qué, quién vota y desde cuándo, o "Ninguno"]

### Para el agente que llega hoy

_Lo que necesita saber alguien que no estuvo en ninguna junta._

- **Puede hacer solo:** [tareas, con la regla contra la que se revisan]
- **Lleva voto:** [qué, y de quién]
- **Ya se descartó:** [qué, y por qué]
- **Si dos fuentes no coinciden, manda:** [cuál, con enlace]
- **Se queda fuera a propósito:** [qué podría creer que falta, y por qué no va]
- **No se sabe:** [qué, y quién lo tiene]
- **Deja registro en:** [dónde anota qué hizo, qué decidió sin preguntar y qué dejó fuera]

## D1 · Descubrir

El contenido es el [PRD](https://cuiki.github.io/de-cabeza-tripa-y-corazon/plantillas/prd/), que incluye la compuerta D1 → D2.

## D2 · Diseñar

**Responsables:** PD (Resumen, investigación y Especificación de Diseño) y EM (RFC).

**Objetivo:** definir la solución técnica y la de diseño, y fundirlas en un solo plan aprobado en el arranque.

_Los borradores se pueden escribir al mismo tiempo. Las aprobaciones van en orden: Resumen, Reporte de Hallazgos, y después RFC y Especificación de Diseño._

### Documentos de la fase

| Documento | Exploración completa | Lanzar para aprender | D2 ligero |
| --- | --- | --- | --- |
| [Resumen de Diseño](product-design-brief.md) | Obligatorio | No aplica | No aplica |
| [Plan de Investigación](https://cuiki.github.io/de-cabeza-tripa-y-corazon/plantillas/plan-de-investigacion/) | Obligatorio | Corto: grupo, umbral y fecha de cierre | No aplica |
| [Reporte de Hallazgos](https://cuiki.github.io/de-cabeza-tripa-y-corazon/plantillas/reporte-de-hallazgos/) | Obligatorio | Corto: veredicto y decisión | No aplica |
| [RFC](rfc.md) | Obligatorio | Solo qué se toca y cómo se regresa | Obligatorio |
| [Especificación de Diseño](product-design-spec.md) | Obligatorio | No aplica hasta que pase | Obligatorio |

> Si durante el D2 ligero aparece incertidumbre significativa, la iniciativa vuelve a exploración.

### Revisión cruzada asíncrona (EM ↔ PD)

_Un agente puede hacer la primera pasada y llenar las observaciones. EM y PD las contestan._

| Quién revisa | Observación | Respuesta o cambio | Estado |
| --- | --- | --- | --- |
| Cruce entre RFC y Especificación de Diseño | [Qué promete uno que el otro no contempla] | [ ] | [Abierta / Resuelta] |
| EM revisa la Especificación de Diseño | [¿Es viable técnicamente?] | [ ] | [Abierta / Resuelta] |
| PD revisa el RFC | [¿Respeta los estándares de usabilidad?] | [ ] | [Abierta / Resuelta] |

### Pre-mortem

_Imaginen que la iniciativa ya salió y fracasó. ¿Qué la hizo fallar?_

| Razón potencial de fallo | Severidad | Mitigación |
| --- | --- | --- |
| [Razón] | [Alta / Media / Baja] | [Mitigación] |

### Registro del arranque

- **Fecha:** [AAAA-MM-DD]
- **Asistentes:** [nombres y roles]
- **Decisiones:** [lista]
- **Esfuerzo estimado:** [Sprints]

### Definición de listo · compuerta D2 → D3

- [ ] PRD, RFC y Especificación de Diseño aprobados en el arranque
- [ ] En exploración completa: Resumen aprobado y Reporte de Hallazgos publicado
- [ ] Revisión cruzada EM ↔ PD documentada y resuelta
- [ ] Pre-mortem completado y mitigaciones acordadas
- [ ] Eventos de analítica listados y validados contra el PRD
- [ ] Plan para dar marcha atrás esbozado
- [ ] Escrito qué puede hacer un agente solo y qué lleva voto (en "Para el agente que llega hoy", en la página raíz)

## D3 · Desarrollar

**Responsable:** EM.

**Objetivo:** construir la solución minimizando costo y riesgo técnico, y entregar en el ambiente de pruebas algo que pase las dos revisiones de diseño.

### Registro del Taller de Producto

- **Fecha:** [AAAA-MM-DD]
- **Asistentes:** [nombres y roles]
- **Versión que se usó:** [enlace]
- **Dónde se atoró la gente:** [lista]
- **Plan de lanzamiento confirmado:** [fecha objetivo]
- **Ajustes de alcance detectados:** [lista o "Ninguno"]

### ADR

- [ ] Sí aplica: [enlace al ADR](adr.md)
- [ ] No aplica: [por qué]

### Registro de cambios de alcance

_Cada cambio de alcance se documenta aquí **antes** de ejecutarse. Solo PM lo aprueba o lo rechaza._

| Fecha | Cambio propuesto | Propuesto por | Justificación | Decisión de PM | Impacto en esfuerzo |
| --- | --- | --- | --- | --- | --- |
| [AAAA-MM-DD] | [Qué cambia] | [Nombre y rol] | [Contra el resultado y la evidencia] | [Aprobado / Rechazado] | [Sprints o días] |

### Revisión de diseño · Punto de control 1 (en el Taller de Producto)

- **Fecha:** [AAAA-MM-DD]
- **Revisa (PD):** [Nombre]
- **Desviaciones y corrección acordada:** [lista]
- **Resultado:** [Continúa / Corregir antes de seguir]

### Revisión de diseño · Punto de control 2 (cierre de D3)

- **Fecha:** [AAAA-MM-DD]
- **Revisa (PD):** [Nombre]
- **Desviaciones de la revisión continua:** [encontradas] · [corregidas] · [aceptadas como deuda]
- **Resultado:** [Aprobado / Requiere iteración]
- **Observaciones finales:** [lista o "Ninguna"]

_Cómo se conducen: [Cómo llevar una revisión de diseño](https://cuiki.github.io/de-cabeza-tripa-y-corazon/guias/revision-de-diseno/)._

### Definición de listo · compuerta D3 → D4

- [ ] Puntos de control 1 y 2 completados y aprobados
- [ ] Pruebas automatizadas pasando
- [ ] Eventos de analítica instrumentados en el código
- [ ] Plan para dar marcha atrás implementado (un interruptor u otro mecanismo) y probado
- [ ] Sin errores críticos abiertos
- [ ] ADR documentado, si aplica
- [ ] Registro de cambios de alcance al día

## D4 · Desplegar

El contenido es la [Lista de Lanzamiento](release-checklist.md). Si la iniciativa sale por etapas, se llena una por etapa.

## D5 · Demostrar

El contenido es el [Reporte de Impacto](impact-report.md). Su fecha se agenda desde el arranque de D4.

### Voto de cierre

- **Decisión:** [Sigue / Se ajusta / Se retira]
- **Votó (PM):** [Nombre] · [AAAA-MM-DD]
- **Siguiente fecha de revisión:** [AAAA-MM-DD, o "No aplica" si se retira]

### ¿Aplica Post Mortem?

- [ ] Sí aplica: [enlace al Post Mortem](post-mortem.md)
- [ ] No aplica: se revisaron los criterios y ninguno se cumple
