# Las cuatro capas

Para trabajar con tu sistema, un agente necesita contestar cuatro preguntas. Cada una se contesta en una capa.

![A la izquierda, las cuatro capas que lee la IA: valores, intención, mapa e instrucciones. A la derecha, tres escalones de lo que hace: auditar, reportar y componer. El último es un contorno, porque todavía es futuro.](assets/graficos/sistema-agentico.svg)

| Capa | Pregunta que contesta | Qué guarda | De dónde sale |
| --- | --- | --- | --- |
| Valores | ¿Qué valor va aquí? | Colores, espacios y letra, con nombre | Los decide PD |
| Intención | ¿Este es el correcto? | Para qué es cada componente, cuándo usarlo y cuándo no | La redacta un agente con lo que ya existe, y PD la corrige y le pone el porqué |
| Mapa | ¿Qué más se mueve si cambio esto? | Qué componente usa a cuál, y qué valores usa cada uno | Lo genera un script |
| Instrucciones | ¿Por dónde empiezo y qué reviso? | Qué leer, qué correr y qué lleva voto | Las escriben PD y EM |

Cada capa se apoya en la de arriba. Si los valores están desordenados, lo demás hereda el desorden.

## Valores

Un valor con nombre se llama *token*. El nombre dice para qué es: `peligro` aguanta un cambio de marca, y `rojo` no.

Conviene tenerlos en dos pisos:

- **La paleta.** Todos los colores que existen, con su tono: `azul-500`.
- **Los papeles.** Para qué se usa cada uno: `accion-principal`, `texto-secundario`, `peligro`. Cada papel apunta a un color de la paleta.

Los componentes usan solo papeles. Así, el día que cambie el azul de la marca, se cambia en un lugar.

Para guardarlos hay un formato público, el del [grupo de Design Tokens del W3C](https://www.designtokens.org/). Si lo usas, cualquier herramienta compatible los puede leer, y no dependes de una sola.

## Intención

Cada componente lleva una ficha junto a su código. Los mismos campos en todas:

- **Para qué es.** En una frase.
- **Cuándo sí y cuándo no.** Cada "no" dice por qué y qué usar en su lugar.
- **Con qué se combina.** Qué puede llevar adentro y al lado de qué va.
- **Sus variantes.** Cuál es la normal y cuándo cambia.
- **Sus estados.** Vacío, cargando, con error, apagado.
- **Accesibilidad.** Teclado, lector de pantalla y contraste.

De esa ficha también sale la página de documentación que lee la gente. Se escribe una vez y sirve para los dos.

Como los campos son fijos, un script puede decir a qué ficha le falta algo. Si un día cambian los campos, cambia también el número de versión del formato, para saber cuáles fichas son de las viejas.

## Mapa

Es una lista de qué usa a qué, y la hace un script. Sirve para que el agente consulte en vez de buscar archivo por archivo.

Un caso que cuenta Morales: un agente sin mapa recomendó borrar un componente que nadie parecía usar. Estaba tres niveles adentro de otros, y quitarlo habría roto el botón de copiar en todo su sitio.

Se vuelve a generar cada vez que entra, sale o cambia un componente. Si depende de que alguien se acuerde, se hace viejo, y un mapa viejo confunde más que no tenerlo.

## Instrucciones

Dicen cómo trabajar dentro del sistema. Van en tres partes:

- **Lo de siempre.** Una página corta que el agente lee al empezar: dónde está cada cosa, qué correr antes y después, qué lleva voto.
- **Lo de cada tema.** Reglas que se cargan solo cuando toca esos archivos: las de color, si está tocando colores.
- **Las tareas con pasos.** Crear un componente, revisar un cambio, actualizar el mapa. Se escriben una vez como [skill](#/agentes) y salen igual cada vez.

**Más contexto no siempre ayuda.** En una entrevista, Morales cuenta que en algunas de sus pruebas los agentes trabajaron mejor con menos instrucciones. Dale lo que necesita para la tarea y deja lo demás a la mano.

## Un solo vocabulario

Diseño dice "contorno", el código dice `outlined` y otra pantalla dice `bordered`. Una persona entiende que es lo mismo. Un agente hace tres.

En una revisión de 88 componentes, Morales encontró más de 200 propiedades distintas y 10 desvíos graves entre sus nombres. Para que no pase, el equipo lleva una tabla:

| Se dice | En el código | En Figma | Ya no se usa |
| --- | --- | --- | --- |
| Peligro | `danger` | Peligro | rojo, error, destructivo |
| Contorno | `outline` | Contorno | `outlined`, `bordered` |
| Chico | `sm` | sm | `small`, `s`, mini |

*Es un ejemplo. La tuya sale de lo que ya usan.*

Un script saca la lista de palabras que ya están en el código. Escoger cuál se queda es una decisión, y lleva voto. Lo que sobra se marca y se cambia con calma: si se corrige en silencio, alguien va a seguir usando la palabra vieja.

## Qué hace un script, qué hace un agente y qué hace una persona

| | Le toca | Por ejemplo |
| --- | --- | --- |
| Un script | Lo que tiene una sola respuesta correcta | Contar usos, encontrar colores escritos a mano, generar el mapa, ver si a una ficha le falta un campo |
| Un agente | Lo que pide leer y juzgar | Decidir cuándo correr el script, notar que dos componentes hacen lo mismo, proponer el arreglo |
| Una persona | Lo que alguien tiene que responder | Escoger la regla, aprobar una excepción, retirar un componente |

Morales reporta que con el mapa hecho por un script los resultados del agente casi no cambiaron de una corrida a otra. Si cada vez te contesta distinto, revisa si le estás pidiendo que cuente.

## ¿Manda el código o manda Figma?

Los dos no pueden mandar: el día que no coincidan, nadie va a saber cuál es el bueno. Morales escogió el código. Aquí depende de cómo trabajan ustedes.

| | Manda el código | Manda Figma |
| --- | --- | --- |
| Conviene si | El producto ya existe, o ya diseñan y prototipan en código | El producto apenas se está definiendo, o lo construye otra empresa |
| Qué pasa del otro lado | Los componentes y las variables de Figma se actualizan desde el código | Los valores se exportan de Figma y el código los recibe |
| Con qué hay que tener cuidado | Quien diseña tiene que poder cambiar el código, o pedirle a un agente que lo haga | Lo que Figma no guarda, como el comportamiento o los casos raros, se escribe aparte |

La decisión la votan una vez y se anota en [La mesa](#/plantillas/la-mesa).
