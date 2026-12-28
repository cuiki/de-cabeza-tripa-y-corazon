# Cómo se escribe una decisión

Casi todas las decisiones de diseño están en la cabeza de alguien: *"este rojo es solo para lo que no se puede deshacer"*. Si esa persona no está, el equipo adivina, y un agente adivina más rápido.

Aquí está cómo pasarlas al papel para que las pueda seguir alguien que acaba de llegar.

## Primero, el porqué completo

"El botón es redondo porque transmite calidez" da una sola razón, y esa razón es otra forma de decir redondo. Para saber si una decisión tiene de dónde agarrarse, pregunta por qué hasta llegar a algo que esté afuera del diseño:

- **La gente.** Qué le pasa, dónde está y con qué prisa.
- **La marca.** Cómo quiere tratar a esa gente.
- **La técnica.** Qué aguanta la pantalla, el teléfono o la conexión.
- **El negocio o la ley.** Qué se prometió y qué se tiene que cumplir.

*Un ejemplo inventado, en la app con la que se cobran las cuotas de un mercado:*

> **El total por cobrar va en el tamaño más grande de la pantalla.**
>
> - ¿Por qué? Porque es lo primero que busca el administrador.
> - ¿Por qué lo busca primero? Porque cobra de pie, con gente formada y el teléfono a medio brazo.

Ahí termina, porque eso ya pasa en el mercado, afuera del diseño.

Para comprobarla, cambia el último eslabón: si el administrador cobrara sentado en una oficina, ¿el total seguiría así de grande? Si la decisión también cambiaría, la cadena es de verdad.

Cuando la cadena se acaba en la primera pregunta, lo que hay es un gusto. Se vale tenerlo. Escríbelo así, "lo prefiere Memo", para que nadie lo defienda como ley.

## Las cuatro partes de una regla

![Un letrero con las cuatro partes de una regla. Cuándo: una pantalla con más de una acción. Qué se hace: solo una lleva el color principal. Por qué: el administrador cobra con prisa y tiene que encontrarla sin leer. Excepción: el cobro del día la repite al final, porque la lista es larga; la aprobó Memo.](assets/graficos/regla-completa.svg)

| Parte | Qué dice | En el ejemplo |
| --- | --- | --- |
| Cuándo | La situación en la que aplica | Una pantalla con más de una acción |
| Qué se hace | Lo que tiene que pasar, sin dejarlo a interpretación | Solo una lleva el color principal. Las demás van en secundario |
| Por qué | La razón, hasta algo de afuera del diseño | El administrador cobra con prisa y tiene que encontrarla sin leer |
| Excepción | Cuándo no aplica y quién lo aprobó | El cobro del día la repite al final, porque la lista es larga. La aprobó Memo |

El porqué es lo que mantiene viva la regla. Cuando cambie la marca, la tecnología o la pantalla, alguien va a tener que decidir si todavía aplica, y sin la razón solo le queda obedecerla o borrarla.

## De la frase suelta a la regla

| En la cabeza de alguien | Escrita como regla |
| --- | --- |
| "El rojo es para cosas delicadas" | El color de peligro se usa solo en acciones que no se pueden deshacer, como cancelar un puesto |
| "Que respire" | Entre dos tarjetas va siempre el mismo espacio, el que se llama `grande` |
| "Los botones, cortos" | Un botón lleva de una a tres palabras y empieza con verbo: "Registrar pago" |
| "Que se vea que falta algo" | Un campo con error dice qué pasó y cómo se arregla, debajo del campo y sin borrar lo que se escribió |

La prueba: enséñale la regla y dos pantallas a alguien que no estuvo en la junta. Si escoge la correcta sin preguntarte, la regla sirve.

## Cuáles escribir primero

Las que más repites. Abre los comentarios de tus últimas revisiones de diseño y busca lo que corregiste dos veces o más.

Deja fuera lo que un agente o una persona ya hace bien sin que se lo digas. Cada regla se tiene que leer y mantener.

## Para copiar

```markdown
## [Nombre corto de la regla]

- **Cuándo:** [la situación]
- **Qué se hace:** [lo que tiene que pasar]
- **Por qué:** [la razón, hasta algo de afuera del diseño]
- **Correcto:** [un ejemplo]
- **Incorrecto:** [un ejemplo]
- **Excepción:** [cuál y quién la aprobó, o "ninguna"]
- **Cómo se revisa:** [con un script / con un agente / a ojo]
- **De dónde salió:** [estudio, prueba o criterio de alguien]
- **Votó:** [nombre] · [fecha]
```
