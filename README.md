# Cabeza, Tripa y Corazón

Un sistema para que personas y agentes construyan producto en la misma mesa: qué se lanza, qué se investiga antes, qué se queda fuera y quién lo decide. Está publicado como wiki: <https://cuiki.github.io/de-cabeza-tripa-y-corazon/>

*In English it's called [Head, Guts & Heart](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/). The whole site is in both languages, and so are the skills: `the-table`, `head`, `guts` and `heart`. [How to install them](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/for-your-agents/).*

## Llévalo a tus agentes

Son cuatro skills con las mismas reglas y plantillas del wiki: `mesa`, `cabeza`, `tripa` y `corazon`. Qué hace cada una está en [Para tus agentes](https://cuiki.github.io/de-cabeza-tripa-y-corazon/para-tus-agentes/).

- **Claude (web y escritorio):** descarga [cabeza-tripa-corazon.zip](https://github.com/cuiki/de-cabeza-tripa-y-corazon/raw/main/dist/cabeza-tripa-corazon.zip) y súbelo en Plugins › Add › Upload plugin.
- **Claude Code:**

  ```
  /plugin marketplace add cuiki/de-cabeza-tripa-y-corazon
  /plugin install cabeza-tripa-corazon@de-cabeza-tripa-y-corazon
  ```

- **Codex, Grok Build (antes Cursor) y otros:** `npx skills@latest add cuiki/de-cabeza-tripa-y-corazon -g --skill mesa cabeza tripa corazon`

Las mismas cuatro están en inglés en otro plugin, `head-guts-heart`. Instala un solo idioma por agente.

Hace equipo con [Fiel](https://github.com/cuiki/fiel), que guarda las decisiones y el contexto de cada proyecto.

## El sitio

Este repositorio es el sitio. El contenido está en Markdown y el navegador lo convierte en páginas. En tu computadora no hay que compilar nada ni instalar dependencias.

## Verlo en tu computadora

Hay que servirlo por HTTP. Si abres `index.html` con doble clic, el navegador bloquea la carga de los `.md`.

```bash
python3 -m http.server 8000
```

Luego abre <http://localhost:8000>.

## Editarlo en tu computadora

En una Mac, haz doble clic en `Editar el wiki.command`. Se abre el sitio en tu navegador, con todo su diseño y una barra abajo:

- **Cambia un texto:** haz clic en él y escribe. Se guarda al hacer clic afuera, y Esc lo deja como estaba.
- **Agrega, mueve o quita** párrafos, puntos de lista, filas y tarjetas con la barra que sale junto al texto. Enter crea el siguiente y ⌘Z deshace.
- **Markdown** abre la página completa como texto, para cambios grandes.
- **Publicar** enseña qué cambió, revisa enlaces y nombres confidenciales, y lo sube a GitHub solo si tú lo confirmas.

Los cambios se guardan en `content/`. Si un agente cambia la misma página mientras la editas, el editor conserva los dos cambios o te avisa. Las páginas nuevas, el menú y los gráficos se cambian aparte.

Necesita Python 3 y Git, que en una Mac se instalan con `xcode-select --install`. En otros sistemas, o si el doble clic no abre, usa la Terminal en la carpeta del repositorio:

```bash
python3 herramientas/editor/editor.py
```

## Publicarlo

Lo que llega a `main` queda público en uno o dos minutos. GitHub arma el sitio con `herramientas/paginas.js`: cada página del wiki sale con su propia dirección, en los dos idiomas, con su texto adentro para que la lean los buscadores y los agentes, y con la imagen, el título y la frase que se ven al compartirla. Cómo va cada publicación se ve en la pestaña Actions del repositorio.

Hace falta un ajuste, una sola vez: en Settings → Pages → Source, "GitHub Actions".

En tu computadora y en el editor las direcciones llevan `#` (`#/evidencia/analisis`). Ya publicadas, son como cualquiera (`/evidencia/analisis/`), y las que llevan `#` siguen llegando. Para ver el sitio igual que publicado:

```bash
node herramientas/paginas.js _site http://localhost:8000
python3 -m http.server 8000 -d _site
```

## Qué hay en cada carpeta

```
index.html              estructura de la página
Editar el wiki.command  abre el editor con doble clic
assets/
  manifest.js           el mapa del sitio: menú de arriba, menú lateral, estados y contacto
  app.js                navegación, buscador, copiar plantilla, diagramas
  en.js                 qué páginas ya están en inglés, sus nombres y los textos de la interfaz
  rutas.js              la dirección de cada página, en español y en inglés
  styles.css            espacio, estructura y movimiento
  rotulo.css            el estilo rótulo: color, letreros y botones, claro y oscuro
  tipo.css              tipografía exportada de Tipo; no se edita a mano
  marked.min.js         convierte el Markdown en HTML
  iconos.css, fonts/    íconos y fuentes, con sus licencias
  graficos/             los gráficos, en SVG
  dibujos/              los dibujos sueltos, en SVG, con su índice: símbolos, trabajo, gente, cocina, mesa y adornos
  logo.svg              el logo para tamaños chicos; index.html lleva el mismo dibujo en la barra
  logo/                 el logo completo, con el nombre y como sello
  logos/                los logos de las herramientas, y de dónde salió cada uno
  personas/             las fotos, con permiso de quien sale en ellas
  portadas/             los dibujos de las tarjetas de Guías y Especialidad, en SVG
  escenas/              la mesa y la barra vistas desde arriba, en SVG
  brocha/               el color pintado sobre el nombre de la portada
  compartir/            la imagen que sale al compartir un enlace, una por cada parte del sitio
content/                una página por archivo .md; la portada es inicio.html
content/en/             las mismas páginas, en inglés, con la misma ruta
plugin/                 el plugin con las cuatro skills
plugin-en/              el mismo plugin, en inglés
  skills/*/SKILL.md     se escriben a mano
  skills/*/references/  se generan desde content/; no se editan aquí
.claude-plugin/         lo que lee Claude Code para encontrar los dos plugins
dist/                   los ZIP para subir a Claude, en los dos idiomas
.github/workflows/      lo que corre GitHub para publicar el sitio
herramientas/
  paginas.js            arma el sitio que se publica; lo corre GitHub
  direcciones.js        qué dirección le toca a cada página; lo usan paginas.js, skills.js y enlaces.js
  frases.js             la frase de cada página en Google y al compartirla, cuando su texto no alcanza
  compartir.py          genera las imágenes de assets/compartir/ a partir del sitio
  skills.js             arma las referencias de las skills y los ZIP, en los dos idiomas
  trazo.py              el trazo: la línea, los colores, el brillo y la sombra de todos los dibujos
  piezas.py             cada pieza dibujada con ese trazo; de aquí toman todos los que siguen
  logo.py               genera el logo en todas sus versiones
  dibujos.py            saca cada pieza como su propio archivo
  graficos.py           genera los gráficos
  graficos_marco.py     los de cada página; los corre graficos.py
  graficos_en.py        los mismos gráficos, en inglés
  escenas.py            genera las escenas vistas desde arriba
  portadas.py           genera los dibujos de las tarjetas
  iconos.py             genera la fuente de íconos
  ilustraciones/        dibujos de versiones anteriores; ya no se usan
  editor/               el editor del wiki; solo corre en tu computadora
  enlaces.js            revisa enlaces, archivos y direcciones, y avisa qué páginas en inglés quedaron atrás
  ingles.json           cómo estaba el español cuando se tradujo; lo escribe enlaces.js
  estilo.js             marca las muletillas que evita la guía de contenido
```

Mermaid es lo único que viene de fuera (jsDelivr) y solo se carga si una página trae un bloque `mermaid`. Hoy ninguna lo trae.

## Cambiar algo

- **Un texto:** usa el editor o cambia su `.md` en `content/`, y pasa el cambio a la misma página de `content/en/`. La forma de escribir está en [CONTENT-GUIDE.md](CONTENT-GUIDE.md).
- **Una regla o una plantilla que usan las skills:** cámbiala en `content/` y en `content/en/`, y corre `node herramientas/skills.js`. Sube la versión en los dos `plugin.json`, el de `plugin/` y el de `plugin-en/`.
- **La portada:** edita `content/inicio.html`. El texto va entre las etiquetas. Lo que se mueve con el scroll está en `scrollScenes`, en `assets/app.js`. Los testimonios que digan "Testimonio pendiente" solo se ven en tu computadora.
- **El menú de arriba, el botón de GitHub y la palabra junto al nombre:** `menu`, `repo` y `complemento`, en `assets/manifest.js`.
- **Una página en inglés:** los pasos y las palabras están en [CONTENT-GUIDE.md](CONTENT-GUIDE.md), en "El sitio en inglés". Los textos de la interfaz están en `assets/en.js`.
- **Una página nueva:** agrega su nodo en `assets/manifest.js`, crea `content/<id>.md` y dale su dirección en `assets/rutas.js`. El menú y la navegación se actualizan solos.
- **Lo que se ve al compartir un enlace:** la frase sale del primer párrafo de la página o de `herramientas/frases.js`. Si cambia el color o el título de una de las partes, corre `python3 herramientas/compartir.py` para rehacer su imagen.
- **La tipografía:** exporta de nuevo desde Tipo, reemplaza `assets/tipo.css` y quítale la línea `@import`. `app.js` le pone a cada elemento su clase `.style-*`. Si cambian las fuentes, cámbialas también en `herramientas/graficos.py` y vuelve a generar los gráficos.
- **Los colores:** son variables al inicio de `assets/rotulo.css`. Los de los dibujos están en `COLOR`, en `herramientas/trazo.py`.
- **Un dibujo:** cambia la pieza en `herramientas/piezas.py` y corre `logo.py`, `dibujos.py`, `portadas.py`, `graficos.py`, `graficos_en.py` y `escenas.py`. Todos usan las mismas piezas, así que el cambio llega a todos lados.
- **El contacto:** está en `contacto`, en `assets/manifest.js`. Un canal vacío no se muestra.

Antes de guardar, revisa los enlaces y los textos:

```bash
node herramientas/enlaces.js
node herramientas/estilo.js
node herramientas/skills.js --revisa
```

## Licencia

El contenido es de Darío Muñoz y se comparte con [CC BY 4.0](LICENSE). El logo y las ilustraciones quedan fuera, y el archivo `LICENSE` dice qué más.
