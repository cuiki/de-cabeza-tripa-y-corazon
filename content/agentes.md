# Llévate el sistema a tus agentes

Todo este wiki también está empacado para que lo lean tus agentes. Son cuatro **skills**: carpetas con instrucciones que un agente abre cuando las necesita. Traen las mismas reglas y plantillas que lees aquí, así que tú y él trabajan con lo mismo.

## Las cuatro skills

| Skill | Para qué | Prueba con |
| --- | --- | --- |
| **mesa** | Quién decide cada tema, qué puede hacer un agente solo y cómo te pide un voto | *"Arma la mesa de mi equipo"* |
| **cabeza** | Qué vale la pena construir y con qué evidencia | *"Un cliente pidió exportar a Excel. ¿Vale la pena?"* |
| **tripa** | Llevar una iniciativa hasta el final, del arranque al cierre | *"¿Qué le falta a esto para poder lanzarse?"* |
| **corazon** | Auditar lo que hizo un agente, escribir reglas y crecer con las rúbricas | *"Audita este reporte antes de que lo apruebe"* |

Empieza por **mesa**. Las otras tres funcionan sin ella y trabajan mejor cuando ya existe.

También están en inglés, con sus nombres en inglés. Cómo se instalan esas está en [esta misma página, en inglés](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/for-your-agents/).

## Cómo se instalan

### En Claude, en la web o en la computadora

1. En Claude, abre **Plugins** en el menú de la izquierda. Según tu cuenta, puede estar dentro de **Explore** o llamarse **Customize**. En la web puedes entrar directo a [Plugins](https://claude.ai/customize/plugins).
2. Pulsa **Add** y escoge **Add marketplace**.
3. Escoge **Add from a repository** y pega `cuiki/de-cabeza-tripa-y-corazon`.
4. Aparecen dos plugins: `cabeza-tripa-corazon`, en español, y `head-guts-heart`, en inglés. Abre el tuyo y pulsa **Add**. Quedan instaladas las cuatro.
5. En un chat nuevo escribe `/` y busca `mesa`, o pídeselo con tus palabras.

Para traer una versión nueva, regresa a **Plugins**, busca `de-cabeza-tripa-y-corazon` entre tus marketplaces y pulsa **Check for updates**.

Si la cuenta es de tu empresa, puede que esa opción la tenga que activar quien la administra. Si no te sale, [descarga el ZIP](https://github.com/cuiki/de-cabeza-tripa-y-corazon/raw/main/dist/cabeza-tripa-corazon.zip), no lo descomprimas y súbelo con **Add** y **Upload plugin**. Esa copia se queda en la versión que subiste: para cambiarla, sube el ZIP otra vez.

### En Claude Code

```
/plugin marketplace add cuiki/de-cabeza-tripa-y-corazon
/plugin install cabeza-tripa-corazon@de-cabeza-tripa-y-corazon
```

Para traer una versión nueva, pega esto en tu Terminal y vuelve a abrir Claude Code:

```
claude plugin update cabeza-tripa-corazon@de-cabeza-tripa-y-corazon
```

También puede hacerlo solo. Escribe `/plugin`, entra a **Marketplaces**, abre `de-cabeza-tripa-y-corazon` y enciende **auto-update**.

### En Codex, Grok Build (antes Cursor) y otros agentes

Con [skills.sh](https://skills.sh). Te pregunta en qué agentes las quieres:

```
npx skills@latest add cuiki/de-cabeza-tripa-y-corazon -g --skill mesa cabeza tripa corazon
```

Para traer una versión nueva:

```
npx skills@latest update mesa cabeza tripa corazon -g
```

### Sin instalar nada

Pega esto en las instrucciones de tu agente, sea cual sea. Es lo mínimo para que respete la mesa:

```
Trabajamos con el sistema Cabeza, Tripa y Corazón.

1. El voto es de una persona con nombre. Tú preparas, construyes y revisas.
2. Haz algo sin preguntarme solo si se puede deshacer hoy, un error
   afectaría a poca gente y hay una regla escrita para revisarlo. Las tres.
3. El dinero, los datos personales y lo legal siempre llevan mi voto.
4. Para pedirme un voto dime en qué se apoya, a qué compromete, a quién
   afecta y qué recomiendas. Júntalos en un solo mensaje.
5. Lo que tú generas no cuenta como evidencia. Cada conclusión lleva el
   enlace a su fuente.
6. Al terminar, anota qué hiciste, qué decidiste sin preguntar, qué dejaste
   fuera y cómo se deshace.
```

Las [plantillas](#/plantillas) también se copian con un botón, y cada página tiene la salida para abrirla en Claude o en ChatGPT.

## Lo que una skill no hace

**No le pone candado al agente.** Le explica cómo trabajar, y se lo puede saltar. Si de verdad no quieres que mueva dinero, borre datos o le escriba a tus usuarios, quítale el permiso en la herramienta donde trabaja.

**No sustituye la auditoría.** Un agente con buenas instrucciones también se equivoca. Revisa todo al principio y luego una muestra, con la [guía](#/guias/auditar-a-un-agente).

**No aprueba nada.** Si un día un agente te dice que algo ya quedó aprobado, pregúntale quién lo votó.

Son archivos de texto. Ábrelos antes de instalarlos, estos y los de cualquiera.

## Si usas Fiel

[Fiel](https://github.com/cuiki/fiel) guarda las decisiones y el contexto de un proyecto para que los lea cualquier sesión. Si ya lo tienes, estas skills lo reconocen: los votos se anotan en su registro de decisiones y no se abre otra bitácora. Si decides tú solo, tampoco te piden armar la mesa. Lo interno que ya les pediste lo hacen y tú lo confirmas después. Cómo se acompañan está en el [Panorama](#/sistema).

## Qué tan probado está

Es la versión 0.3. El contenido está completo y le falta lo más importante, que un equipo lo use y cuente qué pasó. Si lo instalas, [escríbeme](#/acerca) qué te sirvió, qué te estorbó y en qué momento lo desinstalaste.
