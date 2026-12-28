# Guía de contenido

Cómo se escribe y se edita una página del wiki. Sirve para una persona y para un agente.

## Reglas que no se rompen

1. **No inventes contenido.** Ni datos, ni cifras, ni citas, ni ejemplos presentados como reales. Si falta algo, dilo en la página o pregunta.
2. **Al editar, conserva la información.** Reglas, cifras, plazos, responsables, citas y enlaces se quedan. Lo que cambia es la redacción.
3. **Los ejemplos son del tianguis** (administrador, marchante, mesa directiva). No uses clientes ni empresas reales.
4. **Nada confidencial.** El repositorio es público: ni nombres de clientes, ni de sus personas, ni sus números.
5. **Un archivo por página**, en `content/`, con la misma ruta que su `id` en `assets/manifest.js`.
6. **El valor está en el juicio.** Producir con IA ya es rápido y barato, así que describe cómo decidir qué merece hacerse. No prometas velocidad.
7. **El voto es de una persona.** Si una página dice que algo se decide, se aprueba o se firma, dice quién. Un agente prepara, construye y revisa. Las reglas están en `content/personas-y-agentes.md`, y ninguna página las contradice.

Si transcribes un documento que ya existe, respeta su texto. Pulirlo es otro paso y se hace aparte.

## Cómo se llaman las tres piezas

| En el menú y al vuelo | Nombre completo | De dónde viene |
| --- | --- | --- |
| Evidencia | Motor de Evidencia | La cabeza |
| Desarrollo | Marco de Desarrollo | La tripa |
| Disciplinas | Playbooks de Disciplina | El corazón |

El marco se llama «Cabeza, Tripa y Corazón», completo y con esas mayúsculas. «Producto» no es parte del nombre: es un complemento que puede ir antes, más chico o en otro tono, y algún día cambiarse por otra área. La relación con las tres piezas se cuenta en la portada, en El sistema y en Acerca, y en ningún otro lado. Las skills (`mesa`, `cabeza`, `tripa`, `corazon`) son la excepción: así se llaman.

## Palabras que se usan siempre igual

| Se dice | Quiere decir |
| --- | --- |
| Voto | Una decisión que alguien toma con su nombre. En la matriz RACI es la A |
| Solo · con voto · tuyo | Las tres formas en que trabaja un agente |
| Ruta | Directo, D2 ligero, Lanzar para aprender o Discovery completo |
| Muestra | Los trabajos que se auditan de lo que un agente hizo solo |
| Deriva | La diferencia entre lo planeado y lo que pasó |
| Sigue, se ajusta o se retira | Los tres resultados del voto de cierre |

## Cómo suena

Como Cuiki explicándole a un colega: directo, en español de México, de tú y con humor cuando sale solo.

- Empieza por lo que la persona necesita saber. Sin calentamiento.
- Una frase, una idea. Palabras comunes.
- Los términos del oficio se quedan en inglés cuando así se usan en los equipos (research, discovery, scope).
- Explica el porqué de una regla cuando ayude a cumplirla.

Lo que delata un texto hecho con IA, y aquí no va:

| Evita | Haz |
| --- | --- |
| Rayas para meter incisos | Punto, coma, dos puntos o paréntesis |
| "No es X, es Y". También "X, no Y", "X y no Y", "más que X, Y", "en lugar de X, Y" y "no solo X" | Di Y. Si X hace falta para entender, va en su propia oración |
| Frases de remate y aforismos | Termina en el último dato útil |
| Fragmentos para dar drama ("Y punto. Siempre.") | Una oración completa |
| Tres adjetivos o tres ejemplos por costumbre | Los que hagan falta |
| "Vive en", "es dueño de", "potencia" en cada párrafo | Está, se encarga, ayuda |
| Negritas a media frase para enfatizar | Negritas solo para nombrar algo o iniciar un punto de una lista |
| Emojis | Nada |
| Un resumen al final de lo que se acaba de leer | Quítalo |

Las instrucciones se quedan aunque lleven un "no": *"critica la idea, no a la persona"* le dice a alguien qué hacer.

Prueba rápida: si la frase le quedaría igual a cualquier otro marco de producto, sobra o le falta algo concreto.

## Cómo se arma una página

```markdown
# Título

*Línea de contexto, solo si dice algo que la ruta no dice*

Uno o dos párrafos: qué es y para qué sirve.

## Primera sección
```

- Un solo `#` por página. Las secciones numeradas llevan punto medio: `## 6.4 · Nombre`.
- No pongas versión, estado ni audiencia. El estado es una nota interna y va en el manifest.
- No pongas migas de pan ni índice: la app los arma.
- Los rangos van con "a": 6 a 8 sesiones.
- Antes de una lista deja una línea en blanco si el texto anterior es un párrafo.

## Enlaces

- A otra página: `[Marco de Desarrollo](#/desarrollo)`. El `id` tiene que existir en `assets/manifest.js`.
- A una sección de la misma página o de otra, escribe el número como texto: "§7.3". No hay anclas.
- Un recurso que es una sección de otra página no lleva archivo propio. Se declara en el manifest con `va: ["id", "inicio del encabezado"]` y el menú lleva ahí. Si cambias ese encabezado, cambia también el `va`.

## Plantillas que se copian

El botón "Copiar plantilla" copia lo que está entre `<!-- plantilla -->` y `<!-- /plantilla -->`. Sin la segunda marca, copia hasta el final. Si la plantilla es un bloque `markdown`, copia ese bloque y no hacen falta marcas.

Esa misma zona se ve dentro de una hoja blanca. Lo que explica la plantilla (para qué sirve, quién la llena, cuándo) va afuera, antes de la primera marca.

Lo que se llena va entre corchetes: `[Nombre · rol]`. Las instrucciones para quien llena van en cursiva o entre corchetes, cortas.

## Tarjetas de herramientas

Una tabla de tres columnas con la marca `<!-- herramientas -->` arriba se ve como tarjetas que se filtran por la última columna:

```markdown
<!-- herramientas -->

| Herramienta | Qué hace | Sirve para |
| --- | --- | --- |
| [Nombre](https://su-sitio.com) | Qué hace, en una o dos frases | Explorar · Refinar |
```

- Los usos van separados con « · » y se llaman igual que los trabajos de §4.1 en [Stack de herramientas](content/disciplinas/diseno/stack-de-herramientas.md). Cada nombre distinto crea un filtro.
- Una herramienta entra con su sitio oficial y algo reciente que muestre que gente de diseño o de producto la usa. La página dice cuándo se revisó la lista.

## Catálogos: Plantillas, Guías y Craft

En `content/plantillas.md`, las dos tablas que van después de `<!-- catalogo -->` se ven como tarjetas. La primera lleva una plantilla por fila y dice su fase, su nombre y para qué sirve. La segunda dice de qué disciplina es cada una.

Para agregar una plantilla, ponla en las dos tablas. La tarjeta enseña la hoja de verdad: se actualiza sola cuando cambia la plantilla. Lo que va después de «Por escribirse:» sale al filtrar por esa disciplina.

En `content/guias.md` y `content/craft.md` es una sola tabla, con nombre, fase, disciplina y para qué sirve. En la fase va `D1`, `D3 y D4` o `Transversal`, que quiere decir todas. Su tarjeta lleva una portada dibujada, `assets/portadas/<última parte del id>.svg`, que enseña de qué trata el recurso. Se dibuja en `herramientas/portadas.py`; si falta, la tarjeta sale con la pared sola.

## Workflows de diseño

En `content/craft/workflows-de-diseno.md` cada entrada lleva el nombre de la persona, qué hace, el mes y el año, un enlace a donde ella lo contó, los pasos que sigue y todas las herramientas que nombra. Van de quien trabaja por su cuenta a quien está en un equipo grande.

Lee la fuente completa antes de escribir: el artículo o la transcripción. La descripción de un episodio no alcanza, y sin pasos la entrada no entra. Resume con tus palabras. Si la fuente no dice algo, no lo supongas.

## Estado de una página

Va en `estado`, en `assets/manifest.js`, y las páginas de adentro lo heredan. Es una nota para quien mantiene el sitio: quien lee no ve ninguna etiqueta.

| Valor | Cuándo |
| --- | --- |
| `"probado"` | Un equipo real ya trabajó con eso |
| `"validar"` | La base se usó con equipos reales y se le agregó algo que todavía no |
| `"nuevo"` | Nadie lo ha usado todavía |
| `"revision"` | Está escrito y falta que lo revise su autor |
| `"inactivo"` | Falta quien lo complete. Es el único que cambia la página: le pone una invitación a escribir |
| `null` | No aplica, como un glosario |

Marca como probado solo lo que de verdad se usó con un equipo. Si a una página probada le cambias una regla, pásala a `"validar"`.

## Gráficos y diagramas

- Los gráficos grandes son SVG en `assets/graficos/`. No se editan a mano: se cambian en `herramientas/graficos.py`, que explica cómo generarlos.
- Se insertan con un texto alternativo que cuente lo que se ve: `![Qué muestra](assets/graficos/cascada.svg)`. En pantallas angostas la app pone sola la versión vertical.
- Son letreros pintados a mano, con dirección de rotulismo popular mexicano. Los dibujos sueltos están en `herramientas/ilustraciones/`.
- Un color significa lo mismo en todos: azul, Discovery; ámbar, Delivery; rosa, el Outcome y las oportunidades; línea rosa punteada, lo que regresa; caja punteada, lo descartado o lo que queda fuera.
- Los diagramas chicos también son letreros. Un bloque `mermaid` se ve, pero en el estilo anterior: sirve de borrador mientras se dibuja.

## Antes de guardar

1. `node herramientas/enlaces.js` no reporta errores.
2. Abre la página en claro, en oscuro y en celular.
3. Si es una plantilla, cópiala y pégala en un documento.
4. `node herramientas/estilo.js` marca contrastes, rayas, emojis y relleno. Son candidatos: revisa uno por uno.
5. Si cambiaste algo que usan las skills, corre `node herramientas/skills.js`.
6. Busca nombres de clientes.
