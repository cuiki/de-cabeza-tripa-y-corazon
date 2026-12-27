<!-- Copia de content/plantillas/post-mortem.md. Se genera con herramientas/skills.js: los cambios van en el wiki. -->

# Post Mortem

*Plantilla de todo el equipo · fase D5*

El Post Mortem busca la causa raíz de algo que salió mal, para que no se repita. Aquí no se buscan culpables. Lo lidera EM, aporta todo el equipo y va en la sub-página D5 del [Initiative Spec](initiative-spec.md).

## ¿Aplica?

Es obligatorio si se cumple al menos uno:

- [ ] Incidente de seguridad
- [ ] Incidente financiero: cobros duplicados, cálculos incorrectos o errores en transacciones
- [ ] Caída del sistema de más de 10 minutos
- [ ] Iniciativa de impacto que no movió la métrica de éxito definida en el [PRD](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/plantillas/prd)
- [ ] Un agente hizo algo que llevaba voto y no lo pidió
- [ ] Se ejecutó una urgencia: basta la versión breve

Si ninguno se cumple, se marca «No aplica» en el Initiative Spec.

> **Versión breve (30 min).** Después de una urgencia bastan las secciones 1, 4 y 6. Cuándo algo es una urgencia está en el [Protocolo de Urgencias](urgencias.md).

## Antes de empezar

- Se habla de procesos y sistemas, no de personas.
- La cronología se arma con registros (logs, mensajes, tickets). La memoria engaña. Un agente la puede armar; las personas que estuvieron ahí la corrigen.
- Si la causa todavía no se conoce, se escribe así. Una causa inventada es peor que una pendiente.

## 1 · Resumen

| Campo | Valor |
| --- | --- |
| Qué pasó | [Una oración] |
| Criterio que lo activó | [De la lista de arriba] |
| Fecha y duración | [Inicio, fin y tiempo total] |
| Lidera (EM) | [Nombre] |
| Participan | [Nombres y roles] |
| Estado | [En análisis / Acciones en curso / Cerrado] |

## 2 · Impacto

- **A quién afectó:** [usuarios o cuentas, con número]
- **Cómo lo vivieron:** [qué no pudieron hacer]
- **Efecto en negocio o datos:** [dinero, datos o confianza]
- **Qué falta por reparar:** [lista o «Nada»]

## 3 · Cronología

| Fecha y hora | Qué pasó | Quién lo notó o actuó | Fuente |
| --- | --- | --- | --- |
| [AAAA-MM-DD hh:mm] | [Empieza el problema] | [Rol] | [Log, ticket o mensaje] |
| [...] | [Se detecta] | [...] | [...] |
| [...] | [Se resuelve] | [...] | [...] |

## 4 · Causa raíz

[Pregunten «¿por qué?» hasta llegar a algo del sistema o del proceso que el equipo pueda cambiar. Si la respuesta es el nombre de una persona, falta otro «¿por qué?».]

- **Causa raíz:** [...]
- **Qué la hizo más probable o más grave:** [...]
- **Evidencia que la sostiene:** [...]

### Si participó un agente

_Si la respuesta es «el agente se equivocó», falta otro «¿por qué?». Busca qué le hacía falta._

| Pregunta | Respuesta |
| --- | --- |
| ¿Había una regla escrita para esto? | [Sí, y dónde / No] |
| ¿La podía leer? | [...] |
| ¿Tenía permiso para hacer algo que llevaba voto? | [...] |
| ¿Quedó registro de lo que decidió sin preguntar? | [...] |
| ¿La muestra de auditoría lo habría encontrado? | [...] |

### Si la iniciativa no movió la métrica

_Usa los datos del [Impact Report](impact-report.md) y ubica dónde se rompió la cadena._

| ¿Dónde se rompió? | Pregunta | Respuesta |
| --- | --- | --- |
| Problema | ¿El problema existía y le importaba a suficientes usuarios? | [...] |
| Hipótesis causal | ¿Resolverlo mueve el Outcome? | [...] |
| Solución | ¿Lo que construimos resuelve el problema? | [...] |
| Adopción | ¿Los usuarios la encontraron y la usaron? | [...] |
| Medición | ¿Medimos bien y durante suficiente tiempo? | [...] |

## 5 · Qué funcionó y qué no

- **Funcionó:** [lo que evitó que fuera peor y conviene repetir]
- **No funcionó:** [lo que retrasó la detección o la solución]
- **Tuvimos suerte en:** [lo que salió bien sin que lo hubiéramos previsto]

## 6 · Acciones

| Acción | Para qué sirve | Responsable | Fecha | Estado |
| --- | --- | --- | --- | --- |
| [Acción concreta y verificable] | [Prevenir / Detectar antes / Reducir el daño] | [Nombre] | [AAAA-MM-DD] | [ ] |

_Cada acción entra al backlog con su responsable. Un Post Mortem sin acciones asignadas no está terminado._

## 7 · Cierre

- [ ] Todo el equipo leyó el documento y pudo corregirlo
- [ ] Las acciones están en el backlog, con responsable y fecha
- [ ] Lo aprendido llegó a donde sirve: árbol de oportunidades, [Red Flags](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/desarrollo/red-flags), plantillas, monitoreo o las reglas de [La mesa](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/plantillas/la-mesa)
- [ ] Se agendó la fecha para revisar que las acciones se cumplieron
