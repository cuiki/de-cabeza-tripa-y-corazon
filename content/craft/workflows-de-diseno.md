# Flujos de trabajo de diseño con IA

Así trabajan personas que diseñan o hacen producto con IA, desde quien lo hace por su cuenta hasta quien está en un equipo grande. Cada una lleva su fecha, porque estas formas de trabajar cambian en semanas. Toma lo que te sirva. Las herramientas que nombran, y otras, están en [su propia página](#/disciplinas/diseno/stack-de-herramientas).

<!-- personas -->

## Darío Muñoz · Diseñador de producto

> Empieza en código y refina en Figma solo las pantallas clave.

![Darío Muñoz](assets/personas/dario-munoz.webp)

*Diciembre de 2026. Soy el autor de este wiki.*

1. **Empiezo en código.** Hago prototipos en artefactos de Claude y los voy moviendo hasta que la idea llega a un punto suficiente.
2. **En el camino refino algunas pantallas clave en Figma.** Es un ir y venir. Si el producto es nuevo, de esas pantallas le ayudo al agente a sacar las reglas de un sistema de diseño. Si ya está lanzado, uso el sistema que tiene.
3. **Escribo las especificaciones** y me las llevo a Claude Code, que lo construye en forma.

Figma sigue en mi proceso, con un papel bastante más chico que antes. También estoy probando [Dessn](https://www.dessn.com), que pinta en un lienzo el sitio directo de su repositorio. Todavía no sé cómo va a cambiar mi forma de trabajar.

**Herramientas:** Claude, Figma, Claude Code y Dessn.

## James McDonald · Diseñador visual independiente

> Se fabrica herramientas chicas para explorar formas.

*Octubre de 2026. Lo contó en [Dive Club](https://www.youtube.com/watch?v=IStiszvY5h8), en inglés.*

Siempre le entregó sus diseños a ingeniería. Este es el primer sitio de un cliente que también construye él, y lo hace con Claude.

1. **Se fabrica herramientas chicas.** Con una dibuja variaciones de las formas en L del logo, y un botón las cambia al azar. Con otra hace caras de puntos. Lo que le gusta se lo lleva a Figma.
2. **Diseña en Figma, directo en alta fidelidad.** Ahí compara caminos, porque le es más fácil verlos.
3. **Le pasa una pantalla a Claude** con el MCP de Figma y le describe cómo se tiene que mover. De ahí lo ajusta platicando. Antes dibujaba un guion gráfico para explicarle la animación a alguien más.
4. **Le pregunta a Claude qué le falta.** En su app para ver cámaras salieron casos raros, como una que funciona con batería o una sin conexión. Esos los diseñó en Figma.
5. **Guarda lo que descarta.** Una animación que quitó de una sección le sirvió en otra, unas dos semanas después.

**Herramientas:** Claude, Figma y su MCP, Midjourney para imágenes y Cosmos para referencias.

## Teisanu Tudor · La única persona de UX en su empresa

> Prototipa casi a diario, y volvió a analizar las entrevistas a mano.

*Noviembre de 2026. Lo escribió en [UX Collective](https://uxdesign.cc/how-do-i-use-ai-as-a-solo-designer-956a3954614e), en inglés.*

Está en una empresa de comercio electrónico para negocios. Cuenta qué le ha funcionado y qué no.

- **Prototipa casi a diario con Claude Code.** Empieza con un boceto en papel, acomoda las pantallas en Figma y el recorrido en FigJam. El prototipo sale en un archivo HTML, y lo publica en un espacio privado hecho con Figma Make.
- **Con eso hace pruebas de usabilidad.** El prototipo funciona de principio a fin, así que la gente lo recorre a su modo. Antes de una sesión le cambia el contenido, por ejemplo de ropa a electrónica.
- **Volvió a analizar las entrevistas a mano.** Gemini le resumía las sesiones, y dos semanas después se acordaba de muy poco. Ahora saca las citas y los temas por su cuenta, y usa la IA para revisar el texto.
- **Hizo una skill que da comentarios de UX.** Revisa una pantalla contra los lineamientos del equipo. La están probando producto y front-end, y aclara que no reemplaza la investigación con usuarios.
- **Para buscar un estilo visual nuevo, la IA no le sirvió.** Probó Claude Design y Google Stitch, y se alejaron mucho de lo que pidió.

**Herramientas:** Claude Code, Figma, FigJam, Figma Make, Gemini, Google Meet y Atlassian Rovo.

## Katerina Bulkina · Diseñadora de producto en UITOP

> Primero resuelve la lógica. Luego unos agentes revisan la pantalla.

*Diciembre de 2026. Lo escribió en [su boletín](https://katerinabulkina.substack.com/p/half-a-year-of-designing-in-claude), en inglés.*

Desde hace medio año arma las pantallas en código. En Figma se quedaron el sistema de diseño y su documentación.

1. **Primero resuelve la lógica.** Define qué opción se apaga, qué criterios no se pueden combinar y qué aviso aparece. Lo que deja abierto, el modelo lo inventa.
2. **Claude Code construye la pantalla.** En un proyecto igualaron la librería de Figma con los componentes del código, y conectaron Figma a Claude Code con su MCP.
3. **Unos agentes la revisan.** En un prototipo usó tres, uno por cada rol del producto, y encontraron cerca de 45 problemas. El principal fue que cada dato aparecía de dos a cuatro veces. También había números que nadie había contado.
4. **Lo que tiene que repetir se vuelve skill.** Claude la lee antes de armar una pantalla.
5. **Las decisiones son de ella.** Qué hace el producto y qué se queda fuera de una pantalla son preguntas que ya no le deja al modelo.

**Herramientas:** Claude Code, Figma y su MCP, shadcn, y FeelReal, un revisor gratuito que hizo su equipo.

## Belén Beneyto · Líder de diseño de producto en Shakers

> En el lienzo discuten solo las pantallas clave. Lo demás va en código.

*Noviembre de 2026. Lo contó en una plática que está en el [blog de Shakers](https://blog.shakersworks.com/de-figma-a-codigo-diseno-con-ia), en español.*

En el verano pasaron a todo el equipo de Figma al código de un jalón, y salió mal. Perdieron el lugar donde todos comentaban, nadie veía los avances y acabaron con más reuniones. Después de corregirlo, trabajan así:

1. **En el lienzo discuten solo las pantallas clave.** En un registro son cuatro. Los casos raros, los errores, los textos y la accesibilidad los resuelven en código, con IA.
2. **El prototipo sale de una rama del código real** con datos de prueba, y toda la empresa lo puede abrir.
3. **Trae un selector con todos los casos.** Quien revisa brinca al que quiere ver sin recorrer el flujo completo.
4. **El criterio de diseño está escrito para los agentes,** en un archivo `design.md`. Si alguien de otra área pide "una etiqueta", su agente sabe qué componente usar.
5. **Diseño sube su prototipo y el equipo técnico lo revisa** antes de construir. Ya en producción, siguen las métricas con Claude conectado a Looker y Amplitude.

Antes de producir algo, ella usa una skill que la llena de preguntas para aclarar qué quiere lograr. También cuenta que diseño ahora tarda más, porque le toca una parte más grande del trabajo.

**Herramientas:** Claude, Figma y Code Connect, Looker y Amplitude.

## Alex Cornell · Director de Diseño en Meta

> Prototipa en código nativo y usa su propia versión de la app.

*Diciembre de 2026. Lo contó en [Dive Club](https://www.youtube.com/watch?v=2SXW5PuvoiU), en inglés.*

Muse, el agente de Meta, empezó con un prototipo suyo que nadie le había pedido. Aunque no es ingeniero, armó la app en dos o tres semanas, con Cursor y Xcode, y la presentó funcionando al consejo directivo.

1. **Le da vueltas en la cabeza y lo pone una vez en Figma.** Casi no itera ahí.
2. **Prototipa en Xcode, con agentes.** Antes hacía uno en Figma y otro en Origami, y ya dejó los dos. Como es código nativo, sabe que lo que diseñó se puede construir.
3. **Comprueba primero y afina después.** Quería que cada persona acomodara su barra de pestañas. Una sesión corta de prototipo le mostró que era posible, y entonces cuidó los detalles.
4. **Usa su propia versión de la app.** Es código que no pondría en producción, y ahí puede probar una idea completa.
5. **Enseña distinto según quién lo ve.** Al consejo le contó la historia de una persona. El detalle del sistema se lo mandó a diseño y a ingeniería.
6. **Prueba con usuarios el primer uso,** porque ahí nadie tiene que imaginarse que ya conoce la app.

**Herramientas:** Figma, Xcode, agentes de código y Cursor, que ahora se llama Grok Build.

## Derek Briggs · Principal designer en Shopify

> Un agente vigila lo que lanza, y sus pláticas se vuelven reglas.

*Noviembre de 2026. Lo contó en [Dive Club](https://www.youtube.com/watch?v=r4IW73e6tE4), en inglés.*

Entra unos meses a un proyecto, lo mejora y deja las reglas para que siga bien sin él.

- **Mide lo que lanza, con un agente.** Le dice qué quiere vigilar y el agente lo revisa a diario. En la mañana lee qué pasó y si urge cambiar algo. Casi siempre decide esperar.
- **Reparte el trabajo entre agentes.** Usa más Codex para analizar datos y más Claude para escribir código. Le dejan listos los cambios y él los revisa.
- **Convierte sus pláticas en reglas.** Al terminar una larga, pide un resumen con las preguntas que cambiaron el resultado. Otro agente lo pasa a un perfil de cómo trabaja, para no tener que repetirlas.
- **Anota lo que le corrige al código** en el archivo de instrucciones del agente. También lo va podando, porque los modelos nuevos necesitan menos indicaciones.
- **Comparte esas reglas como skills,** para que a diseño y a ingeniería les salga bien aunque él no esté.
- **Recomienda volver al lienzo.** Dice que un agente repite lo que ya existe, y que lo nuevo todavía sale de ajustar con las manos.

**Herramientas:** Codex, Claude Code y archivos Markdown con sus reglas.

## Noah Levin · VP de Diseño en Figma

> Cada noche unos agentes ponen al día una copia del producto.

*Diciembre de 2026. Lo contó en [Dive Club](https://www.youtube.com/watch?v=qXQ1WzNxicE), en inglés.*

Son cerca de 70 personas en diseño, y así hacen Figma:

1. **Parten de una copia ligera del producto.** Cada noche varios agentes la comparan con la versión real y la ponen al día. En la mañana la arrastran al lienzo y trabajan encima.
2. **Una pregunta decide dónde prototipar:** ¿la idea necesita datos reales o el código completo? Si los necesita, un agente en Slack les arma una versión con su propia dirección web. Si no, basta con la copia, que es lo más común.
3. **Primero hacen el prototipo y luego escogen dónde platicarlo.** Puede ser en FigJam, en una presentación o en una especificación. Casi no se detienen en bocetos.
4. **A la crítica llevan prototipos que todos pueden usar.** Una diseñadora pone arriba qué tan avanzada va la idea y qué comentarios necesita. Una skill junta los comentarios en tres grupos: hacer, probar y considerar.
5. **Combinan prompts con ajustes a mano.** Calcula que escribir prompts es cerca del 40% del trabajo. También sacan un estado del prototipo como capas y lo mueven ellos.
6. **El archivo de entrega lleva todo.** Arriba va el prototipo, abajo cada estado, y una especificación donde también escriben producto e ingeniería. Los agentes de quien programa lo leen con el MCP.

Dice que lo que ahora tarda es decidir qué hacer, porque prototipa mucha más gente.

**Herramientas:** Figma con code layers y Specs, FigJam, Figma Slides, Slack, GitHub y Zoom.

## Ezra Mechaber · PM de growth en Figma

> Entre 60 y 70 PMs trabajan con las mismas 31 skills.

*Noviembre de 2026. Lo contó en [How I AI](https://www.lennysnewsletter.com/p/how-i-ai-grok-vs-dot-vs-muse-vs-duet), en inglés.*

- **Todo el equipo usa las mismas reglas.** Entre 60 y 70 PMs comparten 31 skills en un repositorio, y una revisión automática cuida que nadie trabaje con una versión vieja.
- **Un agente busca los errores.** Entra al producto con una cuenta de prueba, sigue los escenarios de un tablero de FigJam y anota lo que falla.
- **Una persona revisa antes de lanzar.** Tres agentes encuentran dónde se cae la gente, proponen textos nuevos y dejan listo el cambio. Alguien lo revisa una vez y de ahí sale el experimento.

**Herramientas:** Codex, Claude Code y FigJam.

<!-- /personas -->

## Con números

[The Design Report 2026](https://designbetter.com/design-report), de Design Better, salió en noviembre con las respuestas de 604 personas. La contestó quien quiso, así que toma los porcentajes como una pista. De las herramientas que lista este wiki, las que más gente usa seguido son Figma (73%), Claude (68%), ChatGPT (43%) y Claude Code (37%).

Si quieres que tu flujo de trabajo esté aquí, [escríbeme](#/acerca).
