<!-- Copia de content/guias/design-review.md. Se genera con herramientas/skills.js: los cambios van en el wiki. -->

# Cómo llevar una revisión de diseño

*Guía de Diseño · fases D3 y D4*

## Cuándo

- **Punto de control 1 (Taller de Producto):** en cuanto hay una versión que se puede usar, y a más tardar a mitad del Sprint de D3. Es **correctivo**: las desviaciones se detectan a tiempo para arreglarlas.
- **Punto de control 2 (Cierre D3):** al final del Sprint de D3. Es una **compuerta formal**: si no se respetó el diseño, la función no entra a despliegue.

## Qué se revisa antes de la sesión

Durante todo el Sprint, un agente compara cada cambio contra las reglas escritas: las de revisión de la [Especificación de Diseño](https://cuiki.github.io/de-cabeza-tripa-y-corazon/plantillas/especificacion-de-diseno/) y las del [sistema de diseño](https://cuiki.github.io/de-cabeza-tripa-y-corazon/sistema-de-diseno/). Deja una lista con lo que se desvió, dónde y contra qué regla.

PD llega con esa lista vista y con cada punto ya marcado: se corrige, se acepta como deuda o se discute. En la sesión se habla de lo que ninguna regla alcanza: si se entiende, si se siente bien, si resuelve el problema.

## Quién

| Rol | Asistencia |
| --- | --- |
| PD (presenta) | Obligatoria |
| EM | Obligatoria |
| PM / Liderazgo | Obligatoria |
| Data y Analítica | Recomendada |
| Ingeniería (quienes lo implementan) | Obligatoria |

## Agenda (60 min)

| Bloque | Tiempo | Actividad |
| --- | --- | --- |
| Apertura | 5 min | PD recuerda el problema, las hipótesis, la Especificación de Diseño aprobada en el arranque. |
| Uso | 15 min | En el punto de control 1, cada quien intenta la tarea principal con la versión que ya funciona. En el punto de control 2, PD muestra la implementación actual contra la Especificación de Diseño. |
| Hallazgos de PD | 10 min | PD nombra lo que vio y los puntos de la lista que hay que discutir, sin culpar a Ingeniería. |
| Discusión | 20 min | EM explica por qué hubo desviaciones (técnicas, de alcance, de tiempo). Decisiones acordadas: aceptar / corregir / parquear. |
| Cierre | 10 min | Lista de acciones con responsable y fecha límite. |

## Criterios de aprobación

**Punto de control 1 (correctivo):**
- Aprobación condicional. Lista de correcciones acordadas.
- Si las desviaciones son de fondo y comprometen la hipótesis, escalar a Liderazgo y considerar volver a D2.

**Punto de control 2 (compuerta formal):**
- **Aprobado:** la función pasa a D4 (despliegue). PD completa la revisión de diseño de la [Lista de Lanzamiento](https://cuiki.github.io/de-cabeza-tripa-y-corazon/plantillas/lista-de-lanzamiento/).
- **No aprobado:** la función **no entra a despliegue** hasta resolver. Otra revisión de diseño en [N] días.

## Entregable de la revisión de diseño

- Notas de sesión publicadas en la sub-página D3 de la [Especificación de Iniciativa](https://cuiki.github.io/de-cabeza-tripa-y-corazon/desarrollo/la-especificacion-de-iniciativa/).
- Lista de acciones acordadas con responsable + fecha límite.
- Decisión formal del punto de control (aprobado / aprobado condicional / no aprobado).

## Anti-patrones a evitar

- **Quedarse callados cuando no cabe todo.** Si Ingeniería no alcanza a implementar todo, se decide en voz alta qué se corta.
- **Revisión de diseño como reunión de quejas.** Se va a decidir. Las quejas sueltas se quedan fuera.
- **Dejarle la revisión al agente.** Encuentra el color equivocado y no nota que nadie entendió la pantalla.
- **Repasar la lista punto por punto en la junta.** Lo que ya se decidió antes no se vuelve a leer en voz alta.
- **Saltarse el punto de control 1.** Corregir a tiempo evita el pleito del punto de control 2. Si te lo brincas, es casi seguro que la compuerta falle.
