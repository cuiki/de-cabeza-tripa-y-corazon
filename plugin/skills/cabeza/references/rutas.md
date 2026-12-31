<!-- Copia de content/desarrollo/la-bifurcacion-discovery-vs-delivery.md. Se genera con herramientas/skills.js: los cambios van en el wiki. -->

# La bifurcación: exploración y construcción

El camino de un trabajo depende de dos preguntas:

1. **¿Qué tanto sabemos?** Hay **baja incertidumbre** si ya tenemos evidencia suficiente (tickets, datos, solicitudes validadas), y **alta incertidumbre** si todavía no entendemos bien el problema o la solución.
2. **¿Qué pasa si nos equivocamos?** Es **fácil de arreglar** si se deshace el mismo día y el error afecta a poca gente. **Cuesta caro** si les pega a muchos, no tiene regreso, o toca dinero, datos personales o algo legal.

Antes bastaba con la primera, porque construir casi siempre salía caro. Hoy hay cosas que puedes probar con diez personas en lo que organizas la junta para discutirlas, y otras en las que un error cuesta lo mismo que siempre. La segunda pregunta las separa.

*Gráfico: Una matriz de dos ejes: qué tanto sabemos y cuánto cuesta equivocarse. Con alta incertidumbre, si es fácil de arreglar se lanza para aprender, y si cuesta caro va a exploración completa. Con baja incertidumbre, si es fácil de arreglar va directo, y si cuesta caro lleva un D2 ligero. Lo que no dice para qué es o no tiene evidencia no entra.*

| | Fácil de arreglar | Cuesta caro |
| --- | --- | --- |
| **Alta incertidumbre** · carril de exploración (*discovery*) | Lanzar para aprender | Exploración completa |
| **Baja incertidumbre** · carril de construcción (*delivery*) | Directo | D2 ligero |

Los carriles siguen siendo dos. Cada uno tiene ahora una ruta corta y una completa.

Que algo se pueda construir en una tarde no te dice nada del problema. Si sabes poco, sigues sabiendo poco, y lo que cambió es que puedes averiguarlo de otra manera.

## Directo

Ya sabemos qué es correcto y, si sale mal, se regresa el mismo día sin que casi nadie lo resienta.

- **Qué entra:** errores contra una regla clara, textos, ajustes que respetan el sistema de diseño, deuda chica.
- **Qué pide:** una línea en la [bitácora del equipo](https://cuiki.github.io/de-cabeza-tripa-y-corazon/plantillas/bitacora-del-equipo/) con qué cambió, contra qué regla se revisó y cómo se regresa.
- **Quién lo hace:** quien lo vea primero, o un agente solo.

No lleva Especificación de Iniciativa ni arranque, y tampoco espera un voto aparte. Pertenece a la iniciativa que esté en curso o, si arregla algo que ya está en uso, a la de [Deuda y mantenimiento](https://cuiki.github.io/de-cabeza-tripa-y-corazon/desarrollo/iniciativas/#deuda-y-mantenimiento). Después se [audita una muestra](https://cuiki.github.io/de-cabeza-tripa-y-corazon/guias/auditar-a-un-agente/).

## D2 ligero

Ya sabemos qué hacer, y un error costaría caro. Como no hay apuestas que validar, no se escribe Resumen de Diseño ni se hace investigación. Sí hacen falta el [RFC](https://cuiki.github.io/de-cabeza-tripa-y-corazon/plantillas/rfc/) y la [Especificación de Diseño](https://cuiki.github.io/de-cabeza-tripa-y-corazon/plantillas/especificacion-de-diseno/), aprobados en el arranque. Se omite la investigación, pero la solución sí se define.

## Lanzar para aprender

A veces la manera más honesta de salir de la duda es que la gente use algo de verdad. Se construye una versión chica y se abre a un grupo chico para aprender. Eso es investigación, y lleva sus reglas:

1. **El grupo es chico y sabe que está probando algo.**
2. **El umbral y la fecha de cierre se escriben antes.** Qué tendríamos que ver para seguir, y qué día se apaga.
3. **El regreso está listo y ya se probó.**
4. **Alguien platica con esas personas.** Los datos de uso te dicen qué hicieron. Para saber por qué, habla con al menos tres.
5. **Nunca con dinero, datos personales o algo legal.** Eso va por exploración completa. Hay una sola excepción, y va aquí abajo.

**La excepción: una app donde se entra con cuenta.** Siempre guarda datos personales, aunque sea un correo. Puede ir por esta ruta si se cumple todo esto:

- El acceso y los permisos ya se probaron: nadie ve ni cambia algo que no le toca.
- Cada persona aceptó probar.
- Alguien del equipo da el sí para cada grupo que entra, con su nombre.
- El aviso de privacidad ya está listo y se puede leer antes de entrar.

Lleva un [Plan de Investigación](plan-de-investigacion.md) corto, con el objetivo, el grupo, el umbral y la fecha. Lo aprueba PM.

El día del cierre, el equipo discute construir, cambiar o descartar y PM decide. Si es construir, la iniciativa pasa a construcción con un D2 ligero para abrirse a todos. Si no, se apaga y se anota lo que enseñó. Dejarlo encendido "mientras vemos" es lanzarlo sin que nadie lo haya decidido.

*Ejemplo: no sabemos si a los administradores les sirve ver los puestos en un mapa. Se arma un mapa sencillo y se abre a ocho mercados que aceptaron probarlo, durante tres semanas. Umbral: que al menos cinco lo abran en tres días de mercado distintos. A la segunda semana, PD platica con cuatro de ellos.*

## Exploración completa

Sabemos poco y equivocarse cuesta caro. Es el camino largo: [Resumen de Diseño](https://cuiki.github.io/de-cabeza-tripa-y-corazon/plantillas/resumen-de-diseno/) con sus apuestas, [investigación](https://cuiki.github.io/de-cabeza-tripa-y-corazon/evidencia/) y Especificación de Diseño, antes de construir para producción. En este recorrido los agentes ayudan a preparar, ordenar y cruzar. Hablar con los usuarios y escoger las apuestas le toca a una persona.

## Quién decide la ruta

El PM decide la ruta de cada iniciativa al aprobarla, en el Mapeo de Oportunidades o a medio camino, y la anota en el campo "Carril" de su Especificación de Iniciativa. Una iniciativa puede tener partes que van por rutas distintas. Un agente puede proponerla, con las dos respuestas y el dato que las sostiene.

La decisión puede cambiar. Si durante construcción aparece mucha incertidumbre nueva, la iniciativa regresa a exploración. Si algo que iba Directo resulta que toca dinero o que no se puede deshacer, se detiene y pide voto.

En la herramienta de gestión conviene tener un tablero para exploración y otro para construcción, los dos dentro de una carpeta "Product".
