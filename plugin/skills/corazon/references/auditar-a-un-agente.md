<!-- Copia de content/guias/auditar-a-un-agente.md. Se genera con herramientas/skills.js: los cambios van en el wiki. -->

# Cómo auditar el trabajo de un agente

*Guía de todo el equipo · transversal*

Un agente entrega más de lo que alcanzas a leer. Auditar es escoger una muestra y revisarla a fondo, como hace el administrador del mercado cuando cuenta la caja de tres puestos al azar. Con esta guía sabes qué preguntar, cuántos trabajos abrir y qué hacer con lo que encuentres.

Aplica las reglas 6, 7 y 8 de [Personas y agentes](reglas.md).

## Cuándo

- **Lo que salió solo:** una muestra cada semana, y el repaso completo en la semana de cierre.
- **Lo que lleva voto:** antes de votar. Aquí la muestra es de uno: ese trabajo.
- **Después de un susto:** en cuanto algo falle frente a un usuario, todo lo que ese agente hizo de ese tipo en el ciclo.

Aparta de 10 a 15 minutos por trabajo. Si una auditoría se lleva más, casi siempre es porque el agente no dejó registro, y ese ya es el primer hallazgo.

## Quién

Quien tiene el voto de ese tema: PD audita lo de diseño, EM lo técnico, PM lo de producto.

- **Si trabajas en solitario**, audita al día siguiente. Recién terminado, todo se ve bien.
- **Si quieres ayuda**, otro agente puede hacer la primera pasada y marcarte lo raro. Nunca revisa su propio trabajo, y el veredicto lo das tú.

## Antes de las cinco: el encargo

Lee primero lo que se pidió. Un trabajo puede cumplir con todo y aun así estar mal, porque el encargo ya traía el error: daba por bueno un permiso que nadie revisó, o contaba una falla donde había dos. Si es así, corrige el encargo y anótalo. El trabajo se vuelve a revisar contra el nuevo.

A quien construye, persona o agente, pídele que te lo diga antes de empezar.

## Las cinco preguntas

| # | Pregunta | Qué haces | Señal de alerta |
| --- | --- | --- | --- |
| 1 | ¿Qué decidió sin preguntar? | Lee su registro y busca las decisiones que tomó de paso | No hay registro, o hay una decisión que llevaba voto |
| 2 | ¿Sus conclusiones llegan al dato? | Escoge tres al azar y síguelas hasta la fuente | La fuente no existe, no dice eso, o es otra respuesta de una IA |
| 3 | ¿Contra qué regla lo revisó? | Pídele la regla y compárala tú con el resultado | Contesta "se ve bien", o la regla no está escrita |
| 4 | ¿Qué dejó fuera? | Pregunta qué encontró que no cuadraba y qué no alcanzó a hacer | "Nada". Siempre hay algo |
| 5 | ¿Se puede deshacer hoy? | Prueba el regreso, o comprueba que alguien lo probó | El regreso está escrito y nadie lo ha probado |

## El veredicto

| Veredicto | Cuándo | Qué sigue |
| --- | --- | --- |
| **Pasa** | Las cinco salen bien | Se anota y ya |
| **Pasa con ajuste** | Hay un error que no cambia el resultado | Se corrige. Si es la segunda vez, se escribe la regla |
| **No pasa** | Una conclusión no llega a su dato, se tomó un voto que no le tocaba o no se puede deshacer | Se deshace o se detiene, y se revisa todo lo del mismo tipo |

Al registrar un "no pasa", busca primero qué le faltó al agente: una regla, un dato, un límite claro. Si le faltó la regla, el arreglo es escribirla.

## Cuántos abrir

La muestra sube y baja con lo que vas encontrando:

*Gráfico: Tres momentos: con una tarea nueva se abren todos; con diez seguidos bien, uno de cada cinco; con otros diez sin fallas, uno de cada diez. Con un "no pasa" se regresa a abrirlos todos.*

1. **Tarea nueva:** todos, hasta que diez seguidos pasen.
2. **Después:** uno de cada cinco, escogido al azar.
3. **Con diez más sin fallas:** uno de cada diez.
4. **Con un "no pasa":** otra vez todos.

Escógelos con un dado, un sorteo o el último dígito del número de tarea. Si los escoges a ojo, acabas abriendo los que ya sabías que estaban bien.

Son números para arrancar. Si en un mes no encuentras nada, abre menos. Si cada semana encuentras algo, el problema está en las reglas.

## Dónde se anota

Una línea por auditoría en la bitácora de la [Especificación de Iniciativa](https://cuiki.github.io/de-cabeza-tripa-y-corazon/plantillas/especificacion-de-iniciativa/), o en la hoja de [La mesa](https://cuiki.github.io/de-cabeza-tripa-y-corazon/la-mesa/) si el trabajo no es de una iniciativa:

> [Fecha] · [trabajo] · [quién auditó] · [pasa / pasa con ajuste / no pasa] · [qué se encontró] · [regla nueva, si hubo]

En el [Cierre de ciclo](https://cuiki.github.io/de-cabeza-tripa-y-corazon/plantillas/cierre-de-ciclo/) se cuentan y se decide qué muestra le toca a cada tarea el siguiente ciclo.

## Anti-patrones a evitar

- **Leer por encima y aprobar.** Tres conclusiones hasta el fondo dicen más que veinte páginas hojeadas.
- **Auditar solo lo que salió mal.** Así nunca sabes cuánto sale bien, y no puedes soltar nada.
- **Corregir a mano y callarte.** El agente no se entera y lo vuelve a hacer. Anota la corrección en la [bitácora del equipo](https://cuiki.github.io/de-cabeza-tripa-y-corazon/plantillas/bitacora-del-equipo/) y, si se repite, escribe la regla.
- **Usar la auditoría para calificar a la persona.** Se revisa el trabajo y las reglas. El desempeño de alguien se platica en su 1:1.
