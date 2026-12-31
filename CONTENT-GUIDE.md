# Guía de contenido

Cómo se escribe y se edita una página del wiki. Sirve para una persona y para un agente.

## Reglas que no se rompen

1. **No inventes contenido.** Ni datos, ni cifras, ni citas, ni ejemplos presentados como reales. Si falta algo, dilo en la página o pregunta.
2. **Al editar, conserva la información.** Reglas, cifras, plazos, responsables, citas y enlaces se quedan. Lo que cambia es la redacción.
3. **Los ejemplos son de un mercado** (administrador, comerciante, mesa directiva). No uses clientes ni empresas reales.
4. **Nada confidencial.** El repositorio es público: ni nombres de clientes, ni de sus personas, ni sus números.
5. **Un archivo por página**, en `content/`, con la misma ruta que su `id` en `assets/manifest.js`.
6. **El valor está en el juicio.** Producir con IA ya es rápido y barato, así que describe cómo decidir qué merece hacerse. No prometas velocidad.
7. **El voto es de una persona.** Si una página dice que algo se decide o se aprueba, dice quién. Un agente prepara, construye y revisa. Las reglas están en `content/personas-y-agentes.md`, y ninguna página las contradice.

Si transcribes un documento que ya existe, respeta su texto. Pulirlo es otro paso y se hace aparte.

## Cómo se llama cada parte

| Nivel | Nombre completo | En el menú y al vuelo |
| --- | --- | --- |
| Todo | Sistema Cabeza, Tripa y Corazón | El sistema |
| La cabeza | Motor de Evidencia | Evidencia |
| La tripa | Marco de Desarrollo | Desarrollo |
| El corazón | Manuales de Oficio | Disciplinas |
| La tortilla | Base compartida: Personas y agentes, La mesa y Sistema de diseño | Base compartida |
| La barra | Recursos: plantillas, guías, especialidad y skills | Recursos |

Tres reglas para que no se mezclen:

- "Marco" solo se usa con apellido: Marco de Desarrollo. El conjunto nunca es "el marco".
- "Sistema", sin apellido, es el conjunto. "Sistema de diseño" siempre va completo.
- Cabeza, Tripa y Corazón son tres **partes**. "Pieza" se guarda para las tres que cierran la pinza: el sistema, Fiel y Ephemeris.

El nombre se escribe "Cabeza, Tripa y Corazón", completo y con esas mayúsculas. "Producto" no es parte del nombre: es un complemento que puede ir antes, más chico o en otro tono, y algún día cambiarse por otra área. De dónde viene cada parte se cuenta en la portada, en el Panorama y en Acerca, y en ningún otro lado. Las skills (`mesa`, `cabeza`, `tripa`, `corazon`) son la excepción: así se llaman.

## Palabras que se usan siempre igual

| Se dice | Quiere decir |
| --- | --- |
| Voto | Una decisión que alguien toma con su nombre. En la matriz RACI es la A |
| Solo · con voto · tuyo | Las tres formas en que trabaja un agente |
| Ruta | Directo, D2 ligero, Lanzar para aprender o Exploración completa |
| Muestra | Los trabajos que se auditan de lo que un agente hizo solo |
| Cambio de rumbo | Lo que se movió del plan porque alguien lo decidió |
| Deriva | Lo que se movió del plan sin que nadie lo decidiera |
| No consta | No está escrito quién lo decidió. Se pregunta; no cuenta como deriva |
| Bitácora del equipo | Donde queda qué se decidió, quién lo votó y qué se descartó |
| Quien decide, quien toma la decisión | La persona que tiene la última palabra. Un documento se aprueba. "Firmar" se queda para un contrato o un consentimiento |
| Qué tan confiable es | Cuánto te puedes apoyar en un dato: confirmado, respaldado, direccional, supuesto o simulado |
| Sigue, se ajusta o se retira | Los tres resultados del voto de cierre |

## Cómo suena

Como Cuiki explicándole a un colega: directo, en español de México, de tú y con humor cuando sale solo.

- Empieza por lo que la persona necesita saber. Sin calentamiento.
- Una frase, una idea. Palabras comunes.
- En español. Se quedan en inglés solo los nombres que así se usan en todos lados: Growth, Data, Product Manager, Customer Success, Sprint, software, app, prompt, token, skill, A/B test, Pull Request, Post Mortem y las siglas. Cómo se dice cada palabra está en la última parte del [Glosario Operativo](content/desarrollo/glosario-operativo.md).
- Tres palabras llevan su nombre en inglés entre paréntesis y en cursivas, la primera vez que salen en una página: junta diaria (*standup*), pendientes (*backlog*) y plan (*roadmap*), cuando es el plan del producto. Las demás, solo en la página donde se definen. En títulos y en el menú, nunca.
- Explica el porqué de una regla cuando ayude a cumplirla.
- Las comillas son "estas". Si es algo que dijo alguien, va además en *cursivas*.
- Primero di qué es algo y luego cómo se llama. Un término del sistema (La mesa, La Bifurcación, D1) no abre una explicación.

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

Prueba rápida: si la frase le quedaría igual a cualquier otro sistema de producto, sobra o le falta algo concreto.

## Cómo se arma una página

```markdown
# Título

*Línea de contexto, solo si dice algo que la ruta no dice*

Uno o dos párrafos: qué es y para qué sirve.

## Primera sección
```

- Un solo `#` por página. Los títulos van sin número, en el menú y en el texto: las secciones se nombran, no se numeran. Los pasos sí llevan número ("Paso 1"), porque el orden importa.
- No pongas versión, estado ni audiencia. El estado es una nota interna y va en el manifest.
- No pongas migas de pan ni índice: la app los arma.
- Los rangos van con "a": 6 a 8 sesiones.
- Antes de una lista deja una línea en blanco si el texto anterior es un párrafo.

## Enlaces

- A otra página: `[Marco de Desarrollo](#/desarrollo)`. El `id` tiene que existir en `assets/manifest.js`.
- A una sección, el título en minúsculas, sin acentos y con guiones, después de dos puntos: `[análisis a ciegas](#/evidencia/analisis:analisis-a-ciegas)`. Si cambias ese título, cambia los enlaces: `node herramientas/enlaces.js` dice cuáles quedaron rotos.
- Un recurso que es una sección de otra página no lleva archivo propio. Se declara en el manifest con `va: ["id", "inicio del encabezado"]` y el menú lleva ahí. Si cambias ese encabezado, cambia también el `va`.
- Si un archivo cambia de nombre, anota el de antes en `mudanzas`, en el manifest. Así un enlace viejo sigue llegando.

## La dirección y la frase de cada página

Ya publicada, cada página tiene su propia dirección en cada idioma: la de `#/evidencia/analisis` es `/evidencia/analisis/` y, en inglés, `/en/evidence/analysis/`. Están en `assets/rutas.js`.

- Se escribe como se busca: las palabras del título, en minúsculas, sin acentos y con guiones.
- **Una dirección publicada no se cambia**, aunque cambie el título. Alguien ya la guardó o la compartió, y Google también.
- En las páginas, los enlaces se siguen escribiendo `#/evidencia/analisis`. El sitio los cambia solo.
- Fuera de las páginas (el README, una skill, un correo) va la dirección completa, sin `#`. Un agente que abre una con `#` solo recibe la portada.

Google y quien recibe un enlace ven tres cosas: el título, una frase y una imagen. La frase es el primer párrafo de la página. Si ese párrafo no alcanza para saber de qué va, escríbela en `herramientas/frases.js`, en los dos idiomas y con 160 caracteres o menos. Dice qué se encuentra ahí, sin prometer nada.

## Plantillas que se copian

El botón "Copiar plantilla" copia lo que está entre `<!-- plantilla -->` y `<!-- /plantilla -->`. Sin la segunda marca, copia hasta el final. Si la plantilla es un bloque `markdown`, copia ese bloque y no hacen falta marcas.

Esa misma zona se ve dentro de una hoja blanca. Lo que explica la plantilla (para qué sirve, quién la llena, cuándo) va afuera, antes de la primera marca.

Lo que se llena va entre corchetes: `[Nombre · rol]`. Las instrucciones para quien llena van en cursiva o entre corchetes, cortas.

Un mensaje para que alguien lo mande va entre `<!-- mensaje -->` y `<!-- /mensaje -->`. Sale en su hoja, con el botón "Copiar mensaje", y se copia como texto. Va uno por página. Lo que cada quien llena va entre corchetes, y la dirección del sitio va escrita completa.

## Tarjetas de herramientas

Una tabla de tres columnas con la marca `<!-- herramientas -->` arriba se ve como tarjetas que se filtran por la última columna:

```markdown
<!-- herramientas -->

| Herramienta | Qué hace | Sirve para |
| --- | --- | --- |
| [Nombre](https://su-sitio.com) | Qué hace, en una o dos frases | Explorar · Refinar |
```

- Los usos van separados con " · " y se llaman igual que los trabajos de "Lo que tus herramientas tienen que resolver", en [Herramientas](content/disciplinas/diseno/stack-de-herramientas.md). Cada nombre distinto crea un filtro.
- El logo se une por el nombre, en `logos`, dentro de `assets/manifest.js`. El archivo va en `assets/logos/` tal como lo publica la marca, sin redibujarlo, y se anota de dónde salió en `assets/logos/LEEME.md`. Sin logo, la tarjeta lleva la inicial.
- Una herramienta entra con su sitio oficial y algo reciente que muestre que gente de diseño o de producto la usa. La página dice cuándo se revisó la lista.

## Catálogos: Plantillas, Guías y Especialidad

En `content/plantillas.md`, las dos tablas que van después de `<!-- catalogo -->` se ven como tarjetas. La primera lleva una plantilla por fila y dice su fase, su nombre y para qué sirve. La segunda dice de qué disciplina es cada una.

Para agregar una plantilla, ponla en las dos tablas. La tarjeta enseña la hoja de verdad: se actualiza sola cuando cambia la plantilla. Lo que va después de "Por escribirse:" sale al filtrar por esa disciplina.

En `content/guias.md` y `content/craft.md` es una sola tabla, con nombre, fase, disciplina y para qué sirve. En la fase va `D1`, `D3 y D4` o `Transversal`, que quiere decir todas. Su tarjeta lleva una portada dibujada, `assets/portadas/<última parte del id>.svg`, que enseña de qué trata el recurso. Se dibuja en `herramientas/portadas.py`; si falta, la tarjeta sale con la pared sola.

## Tarjetas que se abren en una ventana

Cuando una página lleva una lista de cosas del mismo tipo y cada una trae mucho texto (métodos, técnicas, rúbricas), va entre `<!-- tarjetas -->` y `<!-- /tarjetas -->`. Cada título abre una tarjeta y se lee completa en una ventana, así la página no se hace larga.

```markdown
<!-- tarjetas -->

### Nombre del método

![](assets/portadas/metodo-nombre.svg)

*Cualitativa · Generativa*

Qué es, en una o dos frases.

Lo demás: la tabla, los pasos, los ejemplos.

<!-- /tarjetas -->
```

- En la tarjeta se ven la portada, el título, el renglón en cursivas (si hay) y el primer párrafo. Lo demás sale en la ventana. El primer párrafo tiene que alcanzar para saber de qué se trata.
- La portada se dibuja en `herramientas/portadas.py`. No lleva texto alternativo, porque el título ya dice lo mismo.
- Con el editor prendido, la tarjeta se abre en su lugar para poder escribir.
- Si todo cabe en el primer párrafo, la tarjeta no se abre: se lee completa ahí mismo, como los siete principios de Diseño.
- Sirve para comparar y escoger. Si las partes se leen en orden, si son textos cortos o si es una plantilla para copiar, van normales.

## Flujos de trabajo de diseño con IA

En `content/craft/workflows-de-diseno.md` cada entrada lleva el nombre de la persona, qué hace, el mes y el año, un enlace a donde ella lo contó, los pasos que sigue y todas las herramientas que nombra. Van de quien trabaja por su cuenta a quien está en un equipo grande.

Las entradas van entre `<!-- personas -->` y `<!-- /personas -->`, y cada una se ve como tarjeta. Su título es "Nombre · Qué hace". Justo abajo lleva una cita (`>`) de una línea con lo más propio de su forma de trabajar: es lo único que se lee antes de abrirla. Al abrirla, sale en una ventana; con el editor prendido se abre ahí mismo, para poder escribir. Los logos salen solos de la línea "**Herramientas:**".

Para poner una foto, guárdala cuadrada en `assets/personas/` y agrega `![Foto de Nombre](assets/personas/nombre.jpg)` debajo de la cita. Usa solo fotos que la persona te dio o te dejó usar. Sin foto, van sus iniciales.

En cualquier otra página, una foto de `assets/personas/` se ve prendida con una tachuela junto al texto. Va vertical (4 a 5), sola en su renglón, y si le sigue algo en cursivas sale abajo, escrito a mano: `![Qué se ve en la foto](assets/personas/nombre.webp) *Nombre*`.

Lee la fuente completa antes de escribir: el artículo o la transcripción. La descripción de un episodio no alcanza, y sin pasos la entrada no entra. Resume con tus palabras. Si la fuente no dice algo, no lo supongas.

## El sitio en inglés

En inglés se llama **Head, Guts & Heart**. Cada página traducida es un archivo aparte, con la misma ruta dentro de `content/en/`: la de `content/sistema.md` es `content/en/sistema.md`. Su dirección lleva `en/`: `#/en/sistema` en tu computadora y `/en/system/` ya publicada.

Todas las páginas están en los dos idiomas. **Si cambias una, cambia las dos.** El inglés no cambia solo; si se te olvida, `node herramientas/enlaces.js` te dice cuáles quedaron atrás. Una página nueva que todavía no se traduce se lee en español dentro del sitio en inglés, con un aviso.

Para traducir una página nueva:

1. Copia el archivo a `content/en/` y tradúcelo completo. Deja los mismos títulos, en el mismo orden: el botón de idioma lleva a la misma sección.
2. Los enlaces se quedan igual, sin `en/`: `[Evidence Engine](#/evidencia)`. La app les pone el idioma. Si llevan a una sección, usa su título en inglés.
3. Si trae gráficos, pon sus textos en `EN`, en `herramientas/graficos_en.py`, córrelo y enlaza el de `assets/graficos/en/`. Si una palabra se dice distinto en un solo gráfico, va en `SOLO`. Si una portada lleva letras en español, como FODA, dibuja la suya en `herramientas/portadas.py`.
4. En `assets/en.js`, agrega su `id` a `paginas` y su nombre a `titulos`. Si es un atajo a una sección (`va`, en el manifest), agrega a `secciones` cómo empieza ese título en inglés. Su dirección en inglés va en `assets/rutas.js`.
5. Si la usa una skill, corre `node herramientas/skills.js`.
6. Corre `node herramientas/enlaces.js --al-dia`. Revisa los enlaces y anota que el inglés ya dice lo mismo que el español.

En los catálogos, la app lee unas palabras de las tablas. En inglés van así, tal cual: "All" y "Across phases" para "Todas" y "Transversal", "Any" para "Cualquiera", "D3 to D5" para "D3 a D5", "Still to be written:" para "Por escribirse:", y "Research" y "The whole team" para "Investigación" y "Todo el equipo".

**Las skills también van en los dos idiomas.** Son dos plugins: `plugin/`, con `mesa`, `cabeza`, `tripa` y `corazon`, y `plugin-en/`, con `the-table`, `head`, `guts` y `heart`. Los cuatro `SKILL.md` de cada uno se escriben a mano; si cambias una regla en uno, cámbiala en el otro. Llevan el mismo número de versión.

| En español | En inglés |
| --- | --- |
| El sistema · Motor de Evidencia · Marco de Desarrollo · Manuales de Oficio | The system · Evidence Engine · Development Framework · Craft Playbooks |
| Base compartida, la tortilla · La barra · Especialidad | Shared foundation, the tortilla · The salsa bar · Specialties |
| La mesa: quién decide qué | The table: who decides what |
| Voto, votar · con voto · visto bueno | A call, to make the call · needs a call · go-ahead, or sign-off if it's a document |
| Solo · tuyo · muestra | Solo · yours · sample |
| Cambio de rumbo · deriva · "No consta" | Change of course · drift · "Not on record" |
| Bitácora del equipo · renglón | Team log · line |
| Sigue, se ajusta o se retira | Stays, gets adjusted or gets retired |
| Descubrir, Diseñar, Desarrollar, Desplegar, Demostrar | Discover, Design, Develop, Deploy, Demonstrate |
| La Bifurcación · Exploración · resultado · apuesta · umbral | The Fork · Discovery · outcome · bet · threshold |
| Arranque · Taller de Producto · semana de cierre · junta diaria | Kick-off · Product Jam · cooldown week · standup |
| Resumen de Diseño · Especificación de Diseño · Especificación de Iniciativa · Ficha de Prueba | Design Brief · Design Spec · Initiative Spec · Research Brief |
| Construir, cambiar o descartar | Build, pivot or no build |
| Directo · D2 ligero · Lanzar para aprender · Exploración completa | Direct · Light D2 · Ship to learn · Full discovery |
| Control D1 → D2 · punto de control · voto de cierre · votos pendientes | D1 → D2 gate · checkpoint · closing call · pending calls |
| Dato, hallazgo, aprendizaje · regla del salto · análisis a ciegas | Data, finding, insight · no-skip rule · blind analysis |
| Repaso · valencia · observables · guion con escenarios · no moderada | Debrief · valence · observables · scripted scenarios · unmoderated |
| Qué tan confiable es: confirmado, respaldado, direccional, supuesto, simulado | How solid it is: confirmed, supported, directional, assumed, simulated |
| Quien decide · aprobar un documento | Whoever decides · to approve a document |
| PASA / AMBIGUO / NO PASA · Verde / Ámbar / Rojo | PASS / AMBIGUOUS / FAIL · Green / Amber / Red |
| Revisión previa · observador silente · señal de alerta · urgencia | Pre-check · silent observer · red flag · emergency |
| Célula · gremio · trío · sub-página | Cell · guild · trio · subpage |
| Retrospectiva de proceso · de resultados | Process Retrospective · Results Retrospective |
| Agéntico · listo para agentes · valores, intención, mapa, instrucciones | Agentic · agent-ready · values, intent, map, instructions |
| Niveles, de PD I a Lead PD · Plan de Desarrollo Personal (PDP) · diario de diseño | Levels, from PD I to Lead PD · Personal Development Plan (PDP) · design journal |
| Pensamiento de Producto · Oficio y Ejecución · Investigación y Evidencia | Product Thinking · Craft and Execution · Research and Evidence |
| Colaboración e Influencia · IA y Pensamiento de Sistemas · Empuje y Autoconocimiento | Collaboration and Influence · AI and Systems Thinking · Drive and Self-Knowledge |
| Administrador · comerciante · puesto · cuota · adeudo | Manager · vendor · stall · fee · overdue payment |
| Mesa directiva · personal del mercado · espacio común | Vendors' board · market staff · shared space |

Suena igual que en español: directo, con contracciones, en inglés de Estados Unidos. Las reglas de "Cómo suena" también aplican, incluidas las rayas y el "no es X, es Y". Se traduce la idea, y un chiste que no pasa se cambia por otro.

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

- Los gráficos grandes son SVG en `assets/graficos/`. No se editan a mano: se cambian en `herramientas/graficos.py`, que explica cómo generarlos. Los de cada página de Evidencia, Desarrollo y Disciplinas están en `herramientas/graficos_marco.py`, y se generan con el mismo comando.
- Se insertan con un texto alternativo que cuente lo que se ve: `![Qué muestra](assets/graficos/cascada.svg)`. En pantallas angostas la app pone sola la versión vertical.
- Todos los dibujos llevan el mismo trazo: una sola línea gruesa, color plano con una sombra y un brillo, y formas redondas. Las reglas están en `herramientas/trazo.py`.
- Antes de dibujar algo nuevo, busca en `assets/dibujos/`. Hay más de cien piezas sueltas y `indice.json` dice para qué sirve cada una.
- La gente sale de `assets/dibujos/gente/`. Son ocho personas distintas, para que en un mismo dibujo no salga siempre la misma cara.
- Un color significa lo mismo en todos: azul, exploración; ámbar, construcción; rosa, el resultado y las oportunidades; línea rosa punteada, lo que regresa; caja punteada, lo descartado o lo que queda fuera.
- Los diagramas chicos también son letreros. Un bloque `mermaid` se ve, pero en el estilo anterior: sirve de borrador mientras se dibuja.

## Antes de guardar

1. `node herramientas/enlaces.js` no reporta errores.
2. Abre la página en claro, en oscuro y en celular.
3. Si es una plantilla, cópiala y pégala en un documento.
4. `node herramientas/estilo.js` marca contrastes, rayas, emojis y relleno. Son candidatos: revisa uno por uno.
5. Si cambiaste algo que usan las skills, corre `node herramientas/skills.js`.
6. Busca nombres de clientes.
