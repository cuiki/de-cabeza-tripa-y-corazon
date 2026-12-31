<!-- Copia de content/desarrollo/iniciativas.md. Se genera con herramientas/skills.js: los cambios van en el wiki. -->

# Iniciativas

Una iniciativa es un trabajo al que alguien con voto le dijo que sí, y del que después van a querer saber si valió la pena. Todo lo que hace el equipo pertenece a una.

Cuando cada quien sabe a cuál pertenece lo suyo, se ve en qué se va el tiempo y quién lo decidió. Hay cuatro tipos, y cada uno contesta una pregunta distinta.

*Gráfico: Cuatro tableros, uno por tipo de iniciativa, con la pregunta que contesta. Producto: qué problema de quién resolvemos y qué resultado se mueve. Infraestructura: qué nos va a costar menos hacer. Deuda y mantenimiento: qué deja de fallar o de costar. Apoyo a otras áreas: a quién le sirve y para qué.*

## ¿De qué tipo es?

Contesta estas preguntas en orden y quédate con el primer sí:

1. **¿Lo que se entrega queda fuera del producto?** Es Apoyo a otras áreas.
2. **¿Arregla algo que ya está en uso, sin cambiar para qué sirve?** Es Deuda y mantenimiento.
3. **¿Lo usa solo el equipo, para trabajar?** Es Infraestructura.
4. **¿Termina cambiando lo que usa el cliente?** Es Producto.

Si dos personas contestan distinto, decide quien vota el resultado, la prioridad y el alcance en [La mesa](https://cuiki.github.io/de-cabeza-tripa-y-corazon/la-mesa/).

## Producto

Cambia lo que usa el cliente. Sirve para resolver un problema que ya tiene evidencia y mover con eso el [resultado del trimestre](https://cuiki.github.io/de-cabeza-tripa-y-corazon/desarrollo/la-jerarquia-de-metricas/#el-resultado-del-trimestre).

- **Qué pregunta contesta:** ¿Qué problema de quién resolvemos, y qué resultado debería moverse?
- **Qué trabajo se hace:** Investigar, diseñar, construir, lanzar y medir. Sigue siempre las [5Ds](https://cuiki.github.io/de-cabeza-tripa-y-corazon/desarrollo/el-ciclo-de-las-5ds/), con [PRD](https://cuiki.github.io/de-cabeza-tripa-y-corazon/plantillas/prd/) y [Especificación de Iniciativa](https://cuiki.github.io/de-cabeza-tripa-y-corazon/desarrollo/la-especificacion-de-iniciativa/).
- **Qué la daría por buena:** El resultado se movió lo que escribieron, en la fecha que escribieron.

| Subtipo | Qué es | Ejemplo |
| --- | --- | --- |
| Una funcionalidad | Algo que el cliente hoy no puede hacer | Exportar a PDF el reporte de cobro de cuotas |
| Un área del producto | Varias pantallas que juntas resuelven un problema | La cobranza completa, desde que se genera la cuota hasta que llega el recibo |
| Un retiro | Quitar algo que ya no se usa, no resuelve el problema o cuesta más de lo que da | Apagar el tablero de avisos que nadie abre |

## Infraestructura

Mejora cómo trabaja el equipo. Sirve para que las iniciativas que siguen cuesten menos.

- **Qué pregunta contesta:** ¿Qué nos va a costar menos hacer?
- **Qué trabajo se hace:** Construir y documentar lo que comparten varias iniciativas, y pasar el trabajo de hoy a la forma nueva.
- **Qué la daría por buena:** El equipo ya la usa y lo que costaba trabajo cuesta menos. Para poder decirlo, anota antes cuánto cuesta hoy, en horas, en vueltas o en errores.

| Subtipo | Qué es | Ejemplo |
| --- | --- | --- |
| [Sistema de diseño](https://cuiki.github.io/de-cabeza-tripa-y-corazon/sistema-de-diseno/) | Los componentes, los valores y sus reglas | Que todos los formularios de cobro usen los mismos componentes |
| Agentes y forma de trabajar | Las skills, las reglas y los permisos con que trabajan personas y agentes | Escribir la guía de tono contra la que un agente corrige los textos |
| Medición | Los eventos y los tableros que dicen qué pasó | Saber en qué paso se queda el administrador nuevo |
| Plataforma técnica | Los ambientes, las pruebas y la forma de publicar | Poder regresar a la versión anterior el mismo día |

## Deuda y mantenimiento

Arregla algo que ya está en uso, sin cambiar para qué sirve. Cuida lo que el cliente ya tiene.

- **Qué pregunta contesta:** ¿Qué deja de fallar o de costar?
- **Qué trabajo se hace:** Corregir, actualizar y ordenar. Lo chico va por la [ruta Directo](https://cuiki.github.io/de-cabeza-tripa-y-corazon/desarrollo/la-bifurcacion/#directo) y se audita una muestra.
- **Qué la daría por buena:** Lo que fallaba dejó de fallar, o cuesta menos tenerlo. Se contesta una vez por la iniciativa completa.
- **Cómo se aprueba:** Una vez por trimestre, con sus límites: qué partes se pueden tocar, de qué tamaño y con qué prueba.

| Subtipo | Qué es | Ejemplo |
| --- | --- | --- |
| Errores y ajustes | Lo que no hace lo que se especificó, y los cambios chicos | El total del reporte no coincide con la suma de los adeudos |
| Deuda técnica | Código que funciona y cada vez cuesta más cambiar. Sus límites los pone EM | El cálculo de recargos está escrito en tres lugares |
| [Deuda de diseño](https://cuiki.github.io/de-cabeza-tripa-y-corazon/guias/revision-de-deuda-de-diseno/) | Pantallas que se quedaron con reglas viejas. Sus límites los pone PD | Tres pantallas usan el botón anterior |
| Un cambio de proveedor o de versión | Lo mismo, sobre otra base | Mandar los avisos con otro proveedor |

## Apoyo a otras áreas

Lo que se entrega queda fuera del producto y lo usa otra área. Sirve para que esa área haga su parte.

- **Qué pregunta contesta:** ¿A quién le sirve y para qué?
- **Qué trabajo se hace:** Lo que el área necesite: una página, una guía, un análisis. Quien lo pide dice para qué lo va a usar y para cuándo.
- **Qué la daría por buena:** El área lo usó para lo que lo pidió.

| Subtipo | Qué es | Ejemplo |
| --- | --- | --- |
| Ventas y marketing | Lo que ayuda a que alguien conozca o escoja el producto | Una calculadora de precios para la página pública |
| Customer Success | Lo que ayuda a quien ya es cliente, fuera del producto | La guía que recibe un mercado cuando empieza |
| Dirección | Lo que hace falta para una decisión de la empresa | Los datos para decidir si sube el precio del plan básico |

Si la misma petición regresa cada mes, revisa si ahí hay una iniciativa de Producto o de Infraestructura.

## Qué trae el sí

Las cuatro llevan voto y dicen antes qué las daría por buenas. Las de Producto siguen siempre las 5Ds. Las otras tres las siguen si el equipo lo decide.

| | |
| --- | --- |
| Quién la propone | Cualquier persona del equipo, o un agente |
| Quién la aprueba | Quien vota el resultado, la prioridad y el alcance en [La mesa](https://cuiki.github.io/de-cabeza-tripa-y-corazon/la-mesa/). Casi siempre es PM |
| Cuándo nace | Cuando esa persona dice que sí, en el [Mapeo de Oportunidades](https://cuiki.github.io/de-cabeza-tripa-y-corazon/plantillas/arbol-de-oportunidades/) o a medio camino |
| Qué dice ese sí | Quién lo decide, en qué se apoya, qué resultado mueve, qué se detiene mientras y hasta cuándo |
| Qué abre | La primera decisión, qué problema se atiende. Las que siguen conservan su [orden](https://cuiki.github.io/de-cabeza-tripa-y-corazon/desarrollo/el-ciclo-de-las-5ds/#las-5ds-son-el-orden-de-las-decisiones) |

## Los ajustes chicos y las urgencias

**Un ajuste** va dentro de la iniciativa que esté en curso. Si arregla algo que ya está en uso, va en la de Deuda y mantenimiento. Cuando necesita su propio voto, o hay que detener algo para hacerlo, es una iniciativa aparte.

**Una urgencia** se atiende de inmediato, con su [protocolo](urgencias.md). Al terminar se anota en la de Deuda y mantenimiento, porque arregla algo que ya está en uso.

## Reacomoda el trabajo que ya tienes

Sirve igual si trabajas por tu cuenta. Los sí los das tú, y conviene escribirlos.

1. **Junta todo lo que está en curso.** Proyectos, pendientes y favores, de todas las listas.
2. **Ponle tipo a cada cosa,** con las cuatro preguntas.
3. **Agrupa.** Lo que busca lo mismo es una sola iniciativa, aunque lo hagan tres personas.
4. **Escribe quién dijo que sí y qué la daría por buena.** Si nadie lo dijo, llévasela a quien vota.
5. **Separa lo que se quedó sin iniciativa.** A eso le falta ubicarse, o le falta que alguien lo decida.
6. **Mira cuánto tiempo se va a cada tipo.** El sistema no propone un porcentaje. Pregúntense si alguien decidió ese reparto.

## Pon tus propios subtipos

Los de esta página son ejemplos. Un subtipo ayuda cuando las iniciativas que lo llevan se aprueban o se miden de la misma manera. Empieza con los que ya tienes en curso y agrega otro cuando lo necesites.

## Casos dudosos

| Caso | Dónde va |
| --- | --- |
| Un componente nuevo del sistema de diseño | Infraestructura. Si además cambia lo que el cliente puede hacer, esa parte es de Producto |
| Cambiar de proveedor de pagos | Deuda y mantenimiento si el comerciante sigue pagando igual. Producto si ahora puede pagar de otra forma |
| Un tablero con datos de cobranza | Apoyo si Dirección lo pidió para una decisión. Infraestructura si el equipo lo va a usar cada semana. Producto si lo va a ver el administrador |
| Algo que pidió un solo cliente | Es una [solicitud](https://cuiki.github.io/de-cabeza-tripa-y-corazon/desarrollo/glosario/#solicitud) hasta que alguien con voto diga que sí |
| Un trabajo que cabe en dos tipos | Va en el que explica por qué se aprobó. Si la otra parte necesita su propio voto, es otra iniciativa |
