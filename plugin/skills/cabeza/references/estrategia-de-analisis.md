<!-- Copia de content/plantillas/estrategia-de-analisis.md. Se genera con herramientas/skills.js: los cambios van en el wiki. -->

# Estrategia de Análisis

*Plantilla de investigación (práctica del [Motor de Evidencia](https://cuiki.github.io/de-cabeza-tripa-y-corazon/evidencia/)) · fases D1 a D3*

Define cómo se van a procesar los datos del estudio. Se escribe apenas termina la ejecución, antes de etiquetar nada. Es un anexo del [Plan de Investigación](plan-de-investigacion.md) y la escribe PD.

## [Nombre del estudio]

| Campo | Valor |
| --- | --- |
| Estudio | [Nombre] |
| Responsable análisis | [Nombre] |
| Observador / análisis a ciegas | [Nombre, o agente con las condiciones del análisis a ciegas] |
| Qué hace un agente | [Nada / Ordenar y etiquetar / Segundo codificador / Borrador del reporte] |
| Sesiones a analizar | [N] |
| Ventana de análisis | [Fecha inicio a fecha fin · típicamente 2 días] |
| Entregable esperado | [Reporte de Hallazgos](reporte-de-hallazgos.md) anexado a la [Especificación de Iniciativa](https://cuiki.github.io/de-cabeza-tripa-y-corazon/desarrollo/la-especificacion-de-iniciativa/) D[#] |
| Versión | [v1.0] |

### Modelo base

El análisis sigue el modelo **Datos → Hallazgos → Aprendizajes** (Adrián Solca).

- **Datos:** citas, observaciones, métricas. Crudos.
- **Hallazgos:** patrones que se repiten en N≥3 fuentes independientes.
- **Aprendizajes:** interpretación con la fórmula Hallazgo · Interpretación · Implicación.

> **Regla del salto:** cada aprendizaje se tiene que poder reconstruir hacia abajo hasta el dato crudo. Si no, es una opinión.

Más detalle en [Análisis](https://cuiki.github.io/de-cabeza-tripa-y-corazon/evidencia/analisis/).

### Los cuatro pasos del análisis

| Paso | Qué se hace | Cuándo (estudio típico de [N] sesiones) |
| --- | --- | --- |
| 1. Revisar | Leer transcripciones sin analizar. Validar notas contra transcripción. | Día 1 mañana (~3 hrs) |
| 2. Codificar | Etiquetar observaciones por apuesta y valencia. Análisis a ciegas con observador. | Día 1 tarde (~3 hrs) |
| 3. Encontrar temáticas | Patrones que aparecen en N≥3 sesiones. Triangulación con Customer Success y analítica. | Día 2 mañana (~3 hrs) |
| 4. Aprendizajes y veredicto | Aplicar fórmula Hallazgo · Interpretación · Implicación. Veredicto preliminar por apuesta. | Día 2 tarde (~3 hrs) |

### Paso 1 · Revisar

#### Procedimiento

- Para cada sesión: leer la transcripción completa **sin analizar**, solo para reconectar con la sesión.
- Validar que las notas en vivo concuerden con la transcripción. Marcar discrepancias.
- Si una observación crítica no quedó capturada en notas, agregarla con marca de tiempo.

#### Entregable del Paso 1

- Lista de discrepancias notas vs transcripción (si las hay).
- Observaciones críticas adicionales identificadas durante la lectura.

### Paso 2 · Codificar

#### El sistema de codificación

Cada observación lleva cinco campos: Tipo, Apuesta, Valencia, Descriptor y marca de tiempo. Juntos forman el código.

| Observación literal | Apuesta | Valencia | Descriptor |
| --- | --- | --- | --- |
| [Cita textual del participante] | A[#] | [Positivo/Negativo/Neutral/fricción/Ambiguo] | [modelo mental / facilidad para encontrarlo / hueco funcional / barrera contextual / etc.] |
| [Observación de comportamiento] | A[#] | [...] | [...] |

#### Procedimiento

- Pasada limpia hoja por hoja: para cada observación validar que tiene Apuesta y Valencia asignadas. Etiquetar las vacías.
- Para observaciones que pueden mapear a más de una apuesta, decidir cuál es la dominante. Si dos compiten igual, **duplicar la fila**, una con cada apuesta.
- Refinar descriptores. Usar vocabulario consistente: _modelo mental, fricción, hueco funcional, barrera contextual, validación emocional, resistencia,_ etc.

#### Análisis a ciegas con el observador

- El observador (o un tercero) revisa las mismas hojas **sin ver las etiquetas que ya pusiste**. Etiqueta independientemente.
- En llamada de [60 min], comparar etiquetas:
    - **Coincidencias** → código confiable. Pasa al Paso 3.
    - **Diferencias** → observación ambigua. Discútanla: la discrepancia también dice algo.

> **Por qué se hace:** si el facilitador también diseñó la solución, tiene sesgo de confirmación. El observador no lo tiene.
>
> **Si no hay observador:** haz una auto-revisión a las 24 horas. Codifica todo sin ver las notas que tomaste en la sesión y luego compara.
>
> **Si el segundo codificador es un agente:** dale las transcripciones y las definiciones de los códigos. No le digas quién diseñó la solución, qué esperan encontrar ni cómo etiquetaste tú. Pídele que marque lo que no cabe en ningún código. El porqué está en [análisis a ciegas](https://cuiki.github.io/de-cabeza-tripa-y-corazon/evidencia/analisis/#analisis-a-ciegas).

#### Entregable del Paso 2

- Plantilla de notas con etiquetado completo y validado.
- Lista de discrepancias del análisis a ciegas y cómo se resolvieron.

### Paso 3 · Encontrar temáticas

#### Procedimiento

- Filtrar la plantilla maestra por apuesta. Para cada apuesta, contar:
    - Cuántas observaciones positivas, negativas, ambiguas, fricción.
    - En cuántas sesiones distintas aparece cada patrón.
- Aplicar la **regla del N≥3**: un patrón es hallazgo solo si aparece en ≥3 sesiones independientes. Los patrones con N=1 o N=2 se reportan como observaciones aisladas.
- Formular cada hallazgo con sujeto explícito + verbo accionable + condición precisa + N específico.

#### Cómo se ve un hallazgo bien formulado

- **Mal:** _"A los administradores les gusta la idea de presets."_ El sujeto es vago, el verbo no dice nada y no hay N ni evidencia.
- **Bien:** _"Los administradores (5 de 6) eligen un preset a la primera configuración cuando el catálogo cubre las zonas típicas de su mercado. Razón citada: reducción de trabajo inicial."_

#### Triangulación con fuentes alternativas

Antes de declarar un hallazgo como conclusión, validarlo contra al menos una fuente alternativa.

| Para validar… | Cruzar contra… |
| --- | --- |
| Hallazgos sobre fricción operativa | Tickets de Customer Success de los últimos [N] meses con palabras clave relevantes. |
| Hallazgos sobre frecuencia de uso | Analítica: comportamiento real en producto. |
| Hallazgos sobre disposición a pagar / adoptar | Tickets de solicitudes · tasa histórica de cambios de plan. |
| Hallazgos sobre vocabulario / modelo mental | Texto libre en tickets · transcripciones de demos previas. |

#### Clasificar hallazgos por valencia y apuesta

Al terminar el Paso 3 deberías tener una lista de [12 a 25] hallazgos triangulados. Cada uno se clasifica por (a) qué apuesta toca y (b) si la apoya o la contradice.

#### Entregable del Paso 3

- Cada hallazgo con su etiqueta: confirmado, respaldado o direccional.
- Lista de hallazgos formulados, con N específico y triangulación.
- Hoja de "Análisis por Apuesta" con conteos cuantitativos.

### Paso 4 · Aprendizajes y veredicto

#### La diferencia entre hallazgo y aprendizaje

Un hallazgo describe lo que pasó. Un aprendizaje explica qué significa eso para la decisión que el equipo tiene que tomar.

| Hallazgo (descriptivo) | Aprendizaje (interpretativo) |
| --- | --- |
| [N de N] [perfil] [hace algo concreto] cuando [condición]. | La estrategia de [X] funciona. Implicación: [acción concreta]. |

#### Anatomía de un aprendizaje bien formado

Un aprendizaje lleva tres partes, y las tres hacen falta:

> **[Hallazgo] · [Interpretación] · [Implicación]**

- Sin **hallazgo**, es una opinión.
- Sin **interpretación**, es solo el dato.
- Sin **implicación**, no ayuda a decidir.

#### Procedimiento

- Para cada apuesta A1 a A#: leer todos los hallazgos clasificados bajo esa apuesta. Identificar el **hallazgo central** (mayor N, evidencia más fuerte). Los demás son hallazgos de soporte.
- Para cada hallazgo central, formular el aprendizaje aplicando la fórmula.
- Aplicar umbrales de pasa/no pasa (definidos en el Plan) a cada apuesta.
- Determinar **veredicto preliminar** por apuesta (PASA / AMBIGUO / NO PASA) y **veredicto global** (Verde / Ámbar / Rojo).

#### Entregable del Paso 4

- Lista de aprendizajes por apuesta (con la fórmula Hallazgo · Interpretación · Implicación).
- Veredicto preliminar por apuesta.
- Veredicto global.
- Borrador del Reporte de Hallazgos (siguiendo plantilla).

### Calendario sugerido

| Día | Bloque | Actividad |
| --- | --- | --- |
| D[N] [Día de análisis 1] | AM (3h) | Paso 1: Revisión de transcripciones |
| D[N] | PM (3h) | Paso 2: Codificación + etiquetado |
| D[N] | Tarde-noche | Sesión de análisis a ciegas con observador (60 min) |
| D[N+1] | AM (3h) | Paso 3: Encontrar temáticas + triangulación |
| D[N+1] | PM (3h) | Paso 4: Aprendizajes + veredicto + borrador del reporte |
| D[N+1] | Final | Compartir borrador con [revisores] para revisión silenciosa |

> **Si el análisis se atrasa:** límite de tiempo a los [3] hallazgos principales por apuesta máximo. Vale más un reporte terminado con [N] hallazgos bien formulados que uno exhaustivo a medio editar. El estudio se cierra en la presentación al equipo; el reporte la apoya.

### Entregable del análisis (5 artefactos)

Al cierre del análisis deben existir:

1. **Lista de hallazgos:** todos formulados con la fórmula, con N específico, etiqueta de apuesta y valencia.
2. **Hoja de análisis por apuesta:** conteos cuantitativos + veredicto preliminar.
3. **Lista de aprendizajes:** uno por apuesta principal, con la fórmula completa.
4. **Reporte de Hallazgos** (borrador), con su [plantilla](reporte-de-hallazgos.md).
5. **Repositorio de evidencia consolidado:** grabaciones, transcripciones, plantillas de notas, todo en una carpeta.
