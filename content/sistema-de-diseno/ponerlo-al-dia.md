# Si se quedó corto: ponerlo al día

Hay valores, hay componentes y quizá una librería en Figma. El producto siguió creciendo, y ahora hay tres botones casi iguales, colores escritos a mano y dos palabras para lo mismo.

El sistema que ya tienes guarda decisiones que alguien tomó por algo. Aquí se ve qué se usa de verdad, se decide qué se queda y el producto se cambia poco a poco, sin detenerlo.

## Paso 1 · Cuenta lo que hay

Un script recorre el código y saca cuatro listas:

1. Qué componentes existen y cuántas veces se usa cada uno.
2. Cuáles se parecen tanto que podrían ser el mismo.
3. Qué valores están escritos a mano, y dónde.
4. Qué palabras distintas se usan para lo mismo.

Se lo puedes pedir a un agente. Antes de creerle, comprueba tres resultados a mano: en la primera cuenta de Morales faltaron páginas completas, porque el script confundía archivos con el mismo nombre, y hubo componentes que salieron "sin uso" cuando sí se usaban.

Haz la misma lista en Figma con los componentes que más se usan. Ahí se ve en qué ya no coinciden.

**Quién:** Ingeniería o un agente. No cambia nada, así que va solo.

## Paso 2 · Decide qué se queda

| Qué encontraste | Qué hay que decidir | Vota |
| --- | --- | --- |
| Varios componentes para lo mismo | Cuál se queda, qué le falta y a dónde van los demás | PD |
| Valores escritos a mano | A qué valor con nombre corresponde cada uno. Si a ninguno, si falta un valor o sobra el color | PD |
| Palabras distintas para lo mismo | Cuál se queda, en diseño y en código | PD |
| Componentes que nadie usa | Si se retiran, después de ver en el mapa que otro no los use por dentro | EM |
| Diseño y código que no coinciden | Cuál de los dos [manda](#/sistema-de-diseno/las-cuatro-capas:manda-el-codigo-o-manda-figma) de aquí en adelante | EM, y consulta a PD |

Escribe cada decisión con [su porqué](#/sistema-de-diseno/como-se-escribe-una-decision). Pregunta también por qué existía la versión que se va: a lo mejor resolvía el caso que le falta a la que se queda.

Empieza por lo que más se usa. Con los diez componentes más repetidos ya cambia casi todo lo que la gente ve.

## Paso 3 · Cierra la llave

Antes de arreglar lo viejo, evita que crezca. Desde hoy, lo nuevo sigue las reglas:

- Las instrucciones del agente ya dicen qué componente usar y cuál no.
- Una revisión avisa cuando un cambio trae un valor a mano o un componente retirado. Por ahora solo avisa.
- El componente viejo dice en su ficha que está retirado, desde cuándo y cuál lo reemplaza.

## Paso 4 · Cambia cada pantalla al tocarla

No hace falta parar el producto. Cuando alguien toque una pantalla por otra razón, la deja con el sistema al día.

| Un agente lo hace solo | Lleva voto |
| --- | --- |
| Cambiar un color escrito a mano por su igual con nombre | Juntar dos componentes que se comportan distinto |
| Cambiar la palabra vieja por la que se quedó | Cualquier cambio que el usuario vaya a notar |
| Completar los campos de una ficha que salen del código | Borrar el componente viejo |

Las pantallas que nadie toca se quedan atrás. En la semana de cierre, la [Revisión de Deuda de Diseño](#/guias/design-debt-review) escoge cuáles vale la pena cambiar de una vez.

**Ponle fecha al retiro.** Un componente viejo sin fecha se queda para siempre, y durante ese tiempo hay que mantener los dos.

## Paso 5 · Defiende su lugar en el plan

Este trabajo compite con funciones nuevas, y "hay que ordenar" no convence a nadie. Lleva lo que contaste:

- Cuántas versiones hay de lo mismo.
- Cuántas correcciones de diseño del último ciclo fueron por eso.
- Un cambio reciente que se tuvo que hacer en varios lados, con lo que tardó.

Con esos datos entra al [Mapeo de Oportunidades](#/plantillas/opportunity-solution-tree), y PM decide contra qué compite.

## Cuándo terminaste

Cuando contestes que sí a las tres primeras [preguntas](#/sistema-de-diseno:en-que-caso-estas): los valores salen de un solo lugar, los componentes que más se repiten existen una vez y todos los llaman igual.

Vuelve a correr el script del paso 1 y compara. Si los números bajaron, sigue con [volverlo agéntico](#/sistema-de-diseno/volverlo-agentico).
