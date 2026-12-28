<!-- Copia de content/guias/design-review.md. Se genera con herramientas/skills.js: los cambios van en el wiki. -->

# Cómo llevar un Design Review

*Guía de proceso del repositorio [Plantillas, Guías y Craft](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/plantillas) · disciplina Diseño · fases D3 y D4*

## Cuándo

- **Checkpoint 1 (Product Jam):** en cuanto hay una versión que se puede usar, y a más tardar a mitad del Sprint de D3. Es **correctivo**: las desviaciones se detectan a tiempo para arreglarlas.
- **Checkpoint 2 (Cierre D3):** al final del Sprint de D3. Es un **gate formal**: si no se respetó el diseño, el feature no entra a Deploy.

## Qué se revisa antes de la sesión

Durante todo el Sprint, un agente compara cada cambio contra las reglas escritas: las de revisión del [Design Spec](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/plantillas/product-design-spec) y las del [design system](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/disciplinas/diseno/agentic-design-system). Deja una lista con lo que se desvió, dónde y contra qué regla.

PD llega con esa lista vista y con cada punto ya marcado: se corrige, se acepta como deuda o se discute. En la sesión se habla de lo que ninguna regla alcanza: si se entiende, si se siente bien, si resuelve el problema.

## Quién

| Rol | Asistencia |
| --- | --- |
| PD (presenta) | Obligatoria |
| EM | Obligatoria |
| PM / Liderazgo | Obligatoria |
| Data & Analytics | Recomendada |
| Tech (devs implementadores) | Obligatoria |

## Agenda (60 min)

| Bloque | Tiempo | Actividad |
| --- | --- | --- |
| Apertura | 5 min | PD recuerda el problema, las hipótesis, el Design Spec aprobado en Kick-off. |
| Uso | 15 min | En el Checkpoint 1, cada quien intenta la tarea principal con la versión que ya funciona. En el Checkpoint 2, PD muestra la implementación actual contra el Design Spec. |
| Hallazgos de PD | 10 min | PD nombra lo que vio y los puntos de la lista que hay que discutir, sin culpar a Eng. |
| Discusión | 20 min | EM explica por qué hubo desviaciones (técnicas, de scope, de tiempo). Decisiones acordadas: aceptar / corregir / parquear. |
| Cierre | 10 min | Lista de acciones con owner y deadline. |

## Criterios de aprobación

**Checkpoint 1 (correctivo):**
- Aprobación condicional. Lista de correcciones acordadas.
- Si las desviaciones son de fondo y comprometen la hipótesis, escalar a Liderazgo y considerar volver a D2.

**Checkpoint 2 (gate formal):**
- **Aprobado:** el feature pasa a D4 (Deploy). PD completa el Design Review del [Release Checklist](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/plantillas/release-checklist).
- **No aprobado:** el feature **no entra a Deploy** hasta resolver. Re-Design Review en [N] días.

## Output del Design Review

- Notas de sesión publicadas en la sub-página D3 del [Initiative Spec](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/desarrollo/el-initiative-spec).
- Lista de acciones acordadas con owner + deadline.
- Decisión formal del checkpoint (aprobado / aprobado condicional / no aprobado).

## Anti-patrones a evitar

- **Quedarse callados cuando no cabe todo.** Si Ingeniería no alcanza a implementar todo, se decide en voz alta qué se corta.
- **Design Review como reunión de quejas.** Se va a decidir. Las quejas sueltas se quedan fuera.
- **Dejarle el review al agente.** Encuentra el color equivocado y no nota que nadie entendió la pantalla.
- **Repasar la lista punto por punto en la junta.** Lo que ya se decidió antes no se vuelve a leer en voz alta.
- **Saltarse el checkpoint 1.** Corregir a tiempo evita el pleito del checkpoint 2. Si te lo brincas, es casi seguro que el gate falle.
