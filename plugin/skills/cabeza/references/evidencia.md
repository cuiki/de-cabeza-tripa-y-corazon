<!-- Copia de content/evidencia/fundamentos.md, content/evidencia/analisis.md, content/evidencia/estandares-de-calidad.md, content/evidencia/anti-patrones-y-red-flags.md. Se genera con herramientas/skills.js: los cambios van en el wiki. -->

# Evidencia: qué cuenta y qué tan confiable es

## Principio rector: justo la investigación necesaria

El motor busca **suficiente información para decidir, sin falso sentido de seguridad ni falsa expectativa de certidumbre**. En la práctica:

- Cuando hay prisa (sprints de dos semanas, decisiones que no esperan), la investigación evaluativa gana casi siempre. Hago un prototipo, lo pongo en manos del usuario y mido. Es más rápido y más barato que una exploración profunda, y en la mayoría de las iniciativas alcanza para validar.
- La investigación generativa se guarda para apuestas grandes con mucha incertidumbre: nuevas funciones, nuevos abordajes al producto, mercados adyacentes. Para optimizar o mejorar algo no hace falta.
- Un prototipo ya cuesta poco. Antes de hacerlo, escribe qué quieres aprender con él.
- Si un error es fácil de arreglar, abrirle una versión chica a un grupo chico también es investigación. Es la ruta [Lanzar para aprender](rutas.md), y lleva umbral y fecha de cierre como cualquier estudio.
- Antes de preguntar cuánta investigación hacer, pregunta cuál alimenta esta decisión.

Por este principio la investigación se asigna por iniciativa, y el motor es una capa del sistema que cruza todos los departamentos.

## Lo que genera una IA no es evidencia

Un agente te ayuda a encontrar evidencia, a ordenarla y a cruzarla. Cuando le preguntas qué opina tu usuario, te contesta con lo que ya traía de otros lados. Tu usuario no estuvo ahí.

| Sí se vale | No cuenta como fuente |
| --- | --- |
| Transcribir y etiquetar lo que dijo la gente | Preguntarle a la IA qué diría un administrador |
| Encontrar tickets parecidos y contarlos | Una encuesta contestada por usuarios inventados |
| Buscar qué hallazgo contradice a otro | Un reporte de mercado sin fuentes que puedas abrir |
| Señalar qué apuesta se quedó sin datos | Dos respuestas del mismo modelo que coinciden |

**Los usuarios sintéticos** (una IA que actúa como tu usuario) sirven para ensayar un guion o encontrar preguntas mal hechas antes de la primera sesión. Nunca entran a la regla del N≥3. En un estudio de 2026 con 12 pruebas de primer clic y 3,431 personas, los clics del modelo fueron significativamente distintos a los de la gente en 53% de las tareas ([Kuric, Demcak y Krajcovic](https://arxiv.org/abs/2605.18302), preprint).

**Las entrevistas que conduce una IA** se reportan como lo que son: una encuesta con preguntas abiertas. Dan volumen, y no sustituyen las sesiones en las que alguien del equipo estuvo escuchando.

## La pirámide Datos → Hallazgos → Aprendizajes

*Gráfico: Una pirámide de tres pisos. Abajo, los datos: observaciones crudas, como citas y métricas. En medio, los hallazgos: patrones con N mayor o igual a 3. Arriba, los aprendizajes: la implicación que permite decidir.*

- **Datos:** información cruda sin procesar. Citas textuales, observaciones literales, métricas en bruto. *"En el minuto 12, P3 dijo: 'no entiendo qué significa este preset'."*
- **Hallazgos:** patrones que aparecen en los datos y se categorizan. *Aún no son conclusiones.* Se construyen con N≥3. *"5 de 6 administradores eligen un preset a la primera configuración en vez de empezar en blanco."*
- **Aprendizajes:** interpretación de los hallazgos en el contexto del problema. Con esto se decide. *"La estrategia de presets como aceleradores de configuración funciona. Implicación: invertir en cobertura del catálogo tiene retorno claro."*

**La regla del salto:** cada aprendizaje se tiene que poder reconstruir hacia abajo, hasta los datos crudos que lo sostienen. Si no se puede, es una opinión.

La regla vale igual para lo que escribe un agente, y ahí hace más falta: redacta con la misma seguridad cuando acierta y cuando inventa. Pídele que cada hallazgo lleve el código del participante y el minuto, y abre tres al azar.

## Anatomía de un aprendizaje bien formado

Un aprendizaje lleva tres partes, y las tres hacen falta:

> **[Hallazgo] · [Interpretación] · [Implicación]**

Sin hallazgo, es una opinión. Sin interpretación, se queda en hallazgo. Sin implicación, no ayuda a decidir.

**Ejemplo:**

> *Hallazgo:* Los administradores (5 de 6) eligen presets a la primera configuración por reducción de trabajo. *Interpretación:* Esto valida que el patrón "incorporación guiada" funciona para esta audiencia y que los administradores están dispuestos a confiar en sugerencias del sistema cuando son específicas a su contexto. *Implicación:* Invertir en cobertura del catálogo de presets tiene un retorno alto, y se puede aplicar el mismo patrón a otras configuraciones iniciales.

## Análisis a ciegas

*Gráfico: El facilitador y un observador etiquetan las mismas transcripciones sin verse. Luego se comparan. Donde coinciden, el código es confiable y pasa al hallazgo. Donde difieren, la observación es ambigua y se reporta así o sale del veredicto.*

Procedimiento:

1. Facilitador y observador (o tercero) codifican las mismas transcripciones de manera independiente, sin ver el etiquetado del otro.
2. Se comparan las etiquetas.
3. **Coincidencias** → código confiable. Pasa al hallazgo.
4. **Diferencias** → observación ambigua. Se reporta como tal o se descarta del veredicto.

Es la mejor defensa contra el sesgo de confirmación cuando el investigador también diseñó la solución.

**Si el segundo codificador es un agente**, cuida tres cosas. Si falta una, su coincidencia no prueba nada:

- No le digas quién diseñó la solución ni qué resultado esperan.
- Dale las definiciones de los códigos y las transcripciones. Tus etiquetas, no.
- Que marque también lo que no cabe en ningún código.

Si coinciden, revisa además una parte tú: los dos pueden estar equivocados igual. Con una apuesta grande, que el segundo codificador sea una persona.

## Qué tan confiable es lo que sabemos

*Gráfico: Cinco muros, del más alto al más bajo: confirmado, respaldado, direccional, supuesto y simulado. Mientras más tabiques, más confiable es el dato y a más alcanza. El simulado es solo un contorno: sirve para ensayar.*

Cada dato que entra a un PRD, a un reporte o a un voto lleva una de estas cinco etiquetas. Así, quien decide sabe sobre qué está parado, y un agente no trata igual una medición que una corazonada.

| Etiqueta | Qué quiere decir | Para qué alcanza |
| --- | --- | --- |
| Confirmado | Se revisó en la fuente original, o lo confirmó quien puede hacerlo | Comprometerse |
| Respaldado | Dos fuentes independientes o más apuntan a lo mismo, sin verificación directa | Comprometerse con algo que se puede deshacer |
| Direccional | Una señal útil y todavía chica | Decidir qué investigar |
| Supuesto | Lo damos por cierto y nadie lo ha revisado | Avanzar con la duda escrita |
| Simulado | Se inventó a propósito: datos de un prototipo, respuestas de un usuario sintético | Ensayar. Nunca se presenta como real |

Lo que notas al usar tu propio producto también cuenta, como una sola fuente. Ponle la etiqueta de direccional, anota que es uso propio y qué vas a revisar cuando lo use alguien de fuera. Si quien lo nota es quien decide, dilo también.

Cuando no hay dato, también se dice cuál de estas es: no se midió, no se sabe, no aplica o es cero. Son cuatro cosas distintas y un espacio en blanco las confunde.

*Los nombres de las etiquetas vienen de Adrián Solca, [Arquitectura de Contexto](https://doi.org/10.5281/zenodo.23547546) (2026). Las definiciones están adaptadas al trabajo de producto.*

## Estándares de planeación

Antes de ejecutar el Plan, revisa:

- **Decisión nombrada.** ¿La pregunta de investigación nombra una decisión específica que el estudio desbloquea? (*"Para entender mejor a los usuarios"* no califica.)
- **Apuestas explícitas.** ¿Cada apuesta tiene observable + umbral de decisión definidos antes de ver datos?
- **Método justificado.** ¿La metodología explica por qué se eligió ese método y por qué se descartaron las alternativas?
- **Reclutamiento balanceado.** ¿Las cuotas reservan ≥30% del cupo a perfiles de uso medio o bajo?
- **Riesgos documentados.** ¿Los principales riesgos del estudio están listados con mitigación concreta?
- **Visto bueno real.** ¿Hay aprobación escrita de los involucrados antes del primer participante?

## Estándares de análisis

Antes de declarar hallazgos, revisa:

- **Análisis a ciegas ejecutado.** Si el facilitador también diseñó la solución, ¿se hizo [análisis a ciegas](https://cuiki.github.io/de-cabeza-tripa-y-corazon/evidencia/analisis/#analisis-a-ciegas) con observador o tercero?
- **Regla del N≥3 respetada.** ¿Todos los hallazgos reportados aparecen en ≥3 fuentes independientes? Las observaciones aisladas se reportan como tal.
- **Triangulación documentada.** ¿Cada hallazgo principal tiene al menos una fuente alternativa que lo confirme (Customer Success, analítica, demos previas)?
- **Regla del salto respetada.** ¿Cada aprendizaje se puede reconstruir hacia abajo hasta el dato crudo? Si no se puede, es una opinión.
- **Hallazgos contradictorios incluidos.** ¿El análisis incluye hallazgos que contradicen las hipótesis iniciales, o solo los que las confirman?
- **Fuentes de verdad.** ¿Cada fuente es una persona, un registro o una medición? Lo que genera una IA [no cuenta](https://cuiki.github.io/de-cabeza-tripa-y-corazon/evidencia/fundamentos/#lo-que-genera-una-ia-no-es-evidencia).
- **Muestra abierta.** Si un agente hizo el análisis, ¿alguien siguió tres hallazgos al azar hasta la cita original?

## Tamaños de muestra

| Método | Mínimo | Recomendado | Saturación |
| --- | --- | --- | --- |
| Entrevistas en profundidad | 5 | 6 a 8 | 8 a 12 |
| Prueba de concepto moderada | 5 | 6 a 8 | 8 a 10 |
| Prueba de usabilidad moderada | 5 | 6 a 8 | 8 a 10 |
| Prueba de usabilidad asíncrona | 15 | 20 a 25 | 30+ |
| Prueba de preferencia asíncrona | 15 | 20 a 30 | 50+ |
| Encuesta cuantitativa | 50 | 100 a 200 | 300+ |
| Clasificación de tarjetas / prueba de árbol | 8 | 15 a 25 | 30+ |

Con menos del mínimo, el estudio no se hace. El recomendado es el rango con mejor costo-beneficio. En la saturación, sumar participantes ya no da hallazgos nuevos; sirve saberlo para no reclutar de más.

## Anti-patrones en la planeación

| Anti-patrón | Síntoma | Mitigación |
| --- | --- | --- |
| Investigación que empieza por la solución | El plan describe la solución antes que la pregunta. La investigación "valida" lo ya decidido. | Forzar que la pregunta de investigación se escriba antes de mencionar cualquier diseño. |
| Objetivo vago | "Queremos saber qué piensan los usuarios." Eso es un deseo. | Aplicar la prueba del objetivo: "…y según lo que descubramos, vamos a decidir si X o Y." |
| Reclutamiento sesgado | Los participantes son los amigos del equipo o los usuarios expertos que siempre contestan. | Definir cuotas por nivel de uso y antigüedad como cliente. Reservar ≥30% del cupo a perfiles de uso medio o bajo. |
| Método antes del objetivo | "Vamos a hacer entrevistas" antes de saber qué se quiere averiguar. | El método se elige al final de la planeación, después de las [cuatro preguntas de planeación](https://cuiki.github.io/de-cabeza-tripa-y-corazon/evidencia/anatomia-del-plan-de-investigacion/#las-cuatro-preguntas-de-planeacion). |
| Saltarse el Plan | Estudio que arranca sin documento aprobado. | Regla de oro: ninguna prueba sin Plan aprobado. |
| El Plan que nadie pensó | Un agente lo escribió completo y se aprobó tal cual. Se oye muy bien y no nombra ninguna decisión. | Una persona contesta la cuarta [pregunta de planeación](https://cuiki.github.io/de-cabeza-tripa-y-corazon/evidencia/anatomia-del-plan-de-investigacion/#las-cuatro-preguntas-de-planeacion) con sus palabras antes de aprobarlo. |

## Anti-patrones en el análisis y reporte

| Anti-patrón | Síntoma | Mitigación |
| --- | --- | --- |
| Escoger citas a modo | Reportar solo las citas que confirman lo que se quería confirmar. | Reportar también los hallazgos que contradicen las hipótesis iniciales. El [análisis a ciegas](https://cuiki.github.io/de-cabeza-tripa-y-corazon/evidencia/analisis/#analisis-a-ciegas) lo previene. |
| Generalizar desde N=1 | "Los usuarios piensan que…" cuando solo un participante lo dijo. | Nunca usar plurales sin ≥3 confirmaciones. Si es observación aislada relevante: "Un participante mencionó…" |
| Saltarse el hallazgo | Reportar la interpretación como si fuera el dato. | La [regla del salto](https://cuiki.github.io/de-cabeza-tripa-y-corazon/evidencia/analisis/#la-piramide-datos-hallazgos-aprendizajes): cada aprendizaje se tiene que poder reconstruir hacia abajo hasta el dato crudo. |
| Mandar el reporte sin presentarlo | Mandar el Reporte por Slack y esperar que el equipo lo lea. Nadie lo lee. | [Presentación en vivo](https://cuiki.github.io/de-cabeza-tripa-y-corazon/evidencia/comunicacion/#presentacion-en-vivo) de 30 min, con discusión y registro de decisiones. |
| Citar a la IA | La fuente de un hallazgo es la respuesta de un modelo, o un usuario sintético. | Solo cuentan personas, registros y mediciones. Lo demás [se etiqueta como simulado](https://cuiki.github.io/de-cabeza-tripa-y-corazon/evidencia/analisis/#que-tan-confiable-es-lo-que-sabemos). |
| El resumen del resumen | Un agente resumió las sesiones, otro resumió ese resumen, y el matiz que importaba se perdió en el camino. | Todo análisis parte de las transcripciones. Un resumen nunca es la fuente de otro. |
| No conectar con la decisión | Reporte que describe lo que pasó pero no recomienda qué hacer. | Cada hallazgo termina en "Recomendación: …" explícita. [Veredicto](https://cuiki.github.io/de-cabeza-tripa-y-corazon/evidencia/comunicacion/#veredicto-explicito) por apuesta. |
| Decidir desde la silla del investigador | El investigador concluye construir / cambiar / descartar y lo presenta como decisión tomada. | El reporte recomienda, el equipo discute y [PM decide](https://cuiki.github.io/de-cabeza-tripa-y-corazon/evidencia/comunicacion/#quien-decide). |
