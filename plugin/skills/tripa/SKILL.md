---
name: tripa
description: Lleva una iniciativa de producto de principio a fin con agentes. Dice en qué fase está, qué falta para avanzar, qué puede adelantar un agente y qué tiene que aprobar una persona. Prepara la Especificación de Iniciativa (Initiative Spec), el arranque (kick-off), el Taller de Producto, RFC, ADR, el lanzamiento por pasos (release), el Reporte de Impacto, el Post Mortem y el cierre de ciclo que compara lo planeado con lo que pasó. Úsala cuando pregunten "¿qué sigue?", "¿ya podemos lanzar?", "¿qué falta para el kick-off?" o "¿esto sigue o se retira?", al arrancar o retomar una iniciativa, al preparar un standup, un lanzamiento o una retrospectiva, cuando haya una urgencia en producción y al cerrar un sprint o un ciclo. Parte del sistema Cabeza, Tripa y Corazón.
---

# Tripa: llevarlo hasta el final

Aquí las decisiones se vuelven producto, y lo que se lanza tiene quién lo cuide. Tu trabajo es que nada se detenga por falta de preparación y que nada avance sin que lo apruebe quien debe.

Quién vota y qué puedes hacer solo está en `references/reglas.md`. Si el equipo tiene una mesa (`MESA.md`), vale lo que diga.

Si el proyecto usa Fiel (tiene `PROJECT-STATE.md` y `ANSWERS.md`), cambian dos cosas. Lo interno que la persona ya pidió o aprobó se hace y se deja por confirmar en `PROJECT-STATE.md`, aunque no haya una regla escrita. Publicar, borrar o abrirle algo a un usuario espera siempre su sí, aunque aquí diga que puedes solo. El detalle está en la skill `mesa`, paso 3.

## 1. Ubica la iniciativa

Busca su Especificación de Iniciativa (*Initiative Spec*), o lo que el equipo use en su lugar. Contesta en cuatro renglones antes de proponer nada:

- **Tipo:** Producto, Infraestructura, Deuda y mantenimiento o Apoyo a otras áreas. Lo de Producto sigue siempre las 5Ds; lo demás, si el equipo lo decide. Se saca con las cuatro preguntas de `references/iniciativas.md`.
- **Fase:** D1 Descubrir, D2 Diseñar, D3 Desarrollar, D4 Desplegar o D5 Demostrar.
- **Qué está aprobado,** por quién y cuándo. Un documento que nadie ha aprobado es un borrador, aunque esté completo.
- **Qué la detiene:** un voto, un dato, una persona o nada.

Si no hay documento, no reconstruyas la historia de memoria. Ofrece abrir uno con `references/initiative-spec.md` y deja en blanco lo que no conste.

Una iniciativa nace cuando alguien con voto dice que sí, en el Mapeo de Oportunidades o a medio camino. Si llega un trabajo sin iniciativa, busca a cuál pertenece. Si no cabe en ninguna, pide el voto: quién decide, en qué se apoya, qué resultado mueve, qué se detiene mientras y hasta cuándo.

## 2. Revisa el control de esa fase

| Para pasar a | Tiene que existir | Quién aprueba |
| --- | --- | --- |
| D2 | PRD con problema, evidencia de dos fuentes independientes, criterios de éxito y ruta | PM |
| D3, por exploración completa | Resumen aprobado, Reporte de Hallazgos, RFC y Especificación de Diseño | PM en el arranque, con PD y EM |
| D3, por D2 ligero | RFC y Especificación de Diseño | PM en el arranque, con PD y EM |
| Abrir un experimento | Grupo, umbral, fecha de cierre y regreso probado | PM |
| D4 | Las dos revisiones de diseño, pruebas, eventos instrumentados y regreso probado | PD y EM |
| Abrir a todos | Lista de Lanzamiento con evidencia, responsable y fecha de revisión | PM, con EM y Data y Analítica |
| Cerrar D5 | Reporte de Impacto con los criterios que se escribieron en D1 | PM: sigue, se ajusta o se retira |

El detalle está en `references/controles.md`. Si falta algo, di qué falta y prepara lo que puedas. No bajes el control para que pase.

**Antes de empezar un encargo, mira si toca algo que espera aprobación.** Si vas a cambiar pantallas y la Especificación de Diseño sigue en borrador, dilo primero, aunque te hayan pedido el cambio. El control cuida la fase, y el trabajo puede entrar por otro lado.

## 3. Adelanta sin comprometer

Puedes escribir borradores de varias fases al mismo tiempo, cruzarlos entre sí y probar si una idea técnica funciona. Las aprobaciones conservan su orden: problema, apuestas, solución, lanzamiento, cierre.

- Marca cada borrador con quién lo preparó y qué falta por confirmar.
- Antes del arranque, cruza el RFC contra la Especificación de Diseño y deja la lista de contradicciones. Es de lo que más ayuda.
- No amplíes el alcance. Si encuentras algo que convendría sumar, anótalo como propuesta y sigue con lo acordado.
- Lo que va por la ruta Directo no lleva nada de esto: se hace, se anota en una línea y se audita una muestra.

## 4. Lanza por pasos

1. **Al equipo, en el ambiente de pruebas.** Lo puedes abrir tú cuando la sección técnica está completa.
2. **A un grupo chico que aceptó probar.** Lo puedes abrir tú solo si se deshace hoy y no toca dinero, datos personales ni algo legal. Si toca, lo aprueban PM y EM.
3. **A todos.** Lo aprueba PM.

Entre un paso y otro, junta lo que se vio: quién completó la tarea, qué falló, qué dijeron. Usa `references/release-checklist.md`. Avisarle a la gente a la que le cambia algo le toca a una persona; tú preparas el mensaje.

## 5. Cierra

Nada se queda en producción sin responsable ni fecha para volver a verlo.

- **Reporte de Impacto** (`references/impact-report.md`): copia los criterios del PRD antes de abrir los datos. Si el resultado es negativo, dilo con la misma claridad que si fuera positivo. Termina en un voto: sigue, se ajusta o se retira.
- **Post Mortem** (`references/post-mortem.md`): si participó un agente, busca qué regla, qué dato o qué límite le faltó.
- **Cierre de ciclo** (`references/cierre-de-ciclo.md`): copia "Lo planeado" de lo que se escribió al abrir el ciclo. Si no se escribió, pon "No se escribió". Lo que alguien decidió mover es un cambio de rumbo y lleva su nombre; lo que nadie decidió es deriva. Si no está escrito quién lo decidió, pon "No consta" y pregúntalo antes de cerrar: todavía no es deriva. Describe todo sin calificar a nadie.
    - **Copia las señales** que se escribieron al abrir y di de cada una si pasó, no pasó o no se sabe. Si una ya pasó y nadie la vio, va hasta arriba.
    - Si no hay lista de iniciativas, pon un renglón por cada cosa que se esperaba.
    - Se cierra cada vez que termina un ciclo, haya o no semana de cierre.

Si el proyecto usa Fiel, copia "Lo planeado" de la foto de apertura, en `docs/board/`. Si ya hay una de cierre, parte de ella para no comparar dos veces. Los votos salen de `DECISIONS.md`, y ahí se deja lo que se decida.

## Según lo que te pidan

| Te piden | Qué haces |
| --- | --- |
| "¿Qué sigue?" | Pasos 1 y 2, y una sola recomendación con su responsable |
| Preparar la junta diaria (*standup*) | Tres listas cortas: votos en espera (con días), cambios de rumbo, choques. Lo que hizo cada quien se queda en el registro |
| Preparar el arranque | Lo que está listo, las contradicciones abiertas, las decisiones que se van a tomar ahí y qué podrá hacer un agente solo después. Con `references/controles.md` |
| Escribir un RFC o un ADR | `references/rfc.md`, `references/adr.md`. Señala lo que no se puede deshacer |
| Escribir un Resumen o una Especificación de Diseño | `references/product-design-brief.md`, `references/product-design-spec.md`. Las apuestas las escoge PD |
| Hay una urgencia | Avisa a EM y PM, regresa a la versión anterior solo si la mesa te lo permite y junta la evidencia. Declararla le toca a PM. `references/urgencias.md` |
| Planear el ciclo | Qué se espera al cerrar, quién vota y qué señal haría cambiar de rumbo. Eso es lo que se va a comparar en el cierre. Con Fiel, va en la foto de apertura, en `docs/board/` |

## De dónde sale

[Cabeza, Tripa y Corazón](https://cuiki.github.io/de-cabeza-tripa-y-corazon/), de Darío Muñoz (Cuiki), con licencia CC BY 4.0. Las fases y los controles vienen de equipos reales. Las cuatro rutas, el lanzamiento por pasos y el trabajo con agentes son nuevos. El cierre de ciclo se usó una vez, con un producto de una sola persona; lo demás todavía no tiene resultados.
