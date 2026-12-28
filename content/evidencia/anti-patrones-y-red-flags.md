# Anti-patrones y red flags

*Sección de [Motor de Evidencia](#/evidencia)*

## Anti-patrones en la planeación

| Anti-patrón | Síntoma | Mitigación |
| --- | --- | --- |
| Research solution-first | El plan describe la solución antes que la pregunta. El research "valida" lo ya decidido. | Forzar que la pregunta de investigación se escriba antes de mencionar cualquier diseño. |
| Objetivo vago | "Queremos saber qué piensan los usuarios." Eso es un deseo. | Aplicar la prueba del objetivo: "…y según lo que descubramos, vamos a decidir si X o Y." |
| Reclutamiento sesgado | Los participantes son los amigos del equipo o los power users que siempre contestan. | Definir cuotas por nivel de uso y antigüedad como cliente. Reservar ≥30% del cupo a perfiles de uso medio o bajo. |
| Método antes del objetivo | "Vamos a hacer entrevistas" antes de saber qué se quiere averiguar. | El método se elige al final de la planeación, después de las [cuatro preguntas de planeación](#/evidencia/anatomia-del-plan-de-investigacion:las-cuatro-preguntas-de-planeacion). |
| Saltarse el Plan | Estudio que arranca sin documento aprobado. | Regla de oro: ningún test sin Plan firmado. |
| El Plan que nadie pensó | Un agente lo escribió completo y se firmó tal cual. Se oye muy bien y no nombra ninguna decisión. | Una persona contesta la cuarta [pregunta de planeación](#/evidencia/anatomia-del-plan-de-investigacion:las-cuatro-preguntas-de-planeacion) con sus palabras antes de firmar. |

## Anti-patrones en la ejecución

| Anti-patrón | Síntoma | Mitigación |
| --- | --- | --- |
| Liderar al testigo | "¿No te parece útil que…?" / "¿Verdad que sería más fácil así?" | Revisar el guion del Brief en busca de preguntas dirigidas y reformularlas a neutrales. |
| Enseñar el producto | El facilitador explica cómo funciona el prototipo y se pierde el dato. | Practicar el reflejo de "contestar con preguntas" antes de la primera sesión. Si el participante no entiende, ese es el hallazgo. |
| No tener observador | Una sola persona facilita y toma notas, y pierde 30% de la sesión. | Siempre dos personas en moderada: facilitador y observador silente. |
| Sesión muy larga | Pasada la hora, el usuario se cansa y la calidad del dato baja. | 60 min máximo, idealmente 45. |
| Mandar a un bot a escuchar | La IA hizo las entrevistas y el equipo leyó el resumen. Nadie oyó a nadie. | Alguien del equipo está en las sesiones. Lo que contestó la gente a un bot se reporta [como encuesta](#/evidencia/fundamentos:lo-que-genera-una-ia-no-es-evidencia). |
| Saltar el pre-flight | Herramienta no probada, prototipo roto, grabación que no arranca. | [Pre-flight check](#/evidencia/ejecucion:pre-flight-check) obligatorio antes de cada sesión. |

## Anti-patrones en el análisis y reporte

| Anti-patrón | Síntoma | Mitigación |
| --- | --- | --- |
| Cherry-picking de citas | Reportar solo las citas que confirman lo que se quería confirmar. | Reportar también los hallazgos que contradicen las hipótesis iniciales. El [análisis a ciegas](#/evidencia/analisis:analisis-a-ciegas) lo previene. |
| Generalizar desde N=1 | "Los usuarios piensan que…" cuando solo un participante lo dijo. | Nunca usar plurales sin ≥3 confirmaciones. Si es observación aislada relevante: "Un participante mencionó…" |
| Saltarse el hallazgo | Reportar la interpretación como si fuera el dato. | La [regla del salto](#/evidencia/analisis:la-piramide-datos-hallazgos-insights): cada insight se tiene que poder reconstruir hacia abajo hasta el dato crudo. |
| Mandar el reporte sin presentarlo | Mandar el Reporte por Slack y esperar que el equipo lo lea. Nadie lo lee. | [Presentación en vivo](#/evidencia/comunicacion:presentacion-en-vivo) de 30 min, con discusión y registro de decisiones. |
| Citar a la IA | La fuente de un hallazgo es la respuesta de un modelo, o un usuario sintético. | Solo cuentan personas, registros y mediciones. Lo demás [se etiqueta como simulado](#/evidencia/analisis:que-tan-firme-es-lo-que-sabemos). |
| El resumen del resumen | Un agente resumió las sesiones, otro resumió ese resumen, y el matiz que importaba se perdió en el camino. | Todo análisis parte de las transcripciones. Un resumen nunca es la fuente de otro. |
| No conectar con la decisión | Reporte que describe lo que pasó pero no recomienda qué hacer. | Cada hallazgo termina en "Recomendación: …" explícita. [Veredicto](#/evidencia/comunicacion:veredicto-explicito) por apuesta. |
| Decidir desde la silla del investigador | El investigador concluye Build/Pivot/No build y lo presenta como decisión tomada. | El reporte recomienda, el equipo discute y [PM firma](#/evidencia/comunicacion:quien-decide). |

## Red flags estructurales

Si ves alguna de estas señales, hay que revisar la práctica completa:

- **Más del 30% de las iniciativas que entran a Delivery vuelven a Discovery** por incertidumbre que apareció en construcción. → El Discovery se está cortando muy temprano.
- **Los Impact Reports no concuerdan con las predicciones del research.** → El research está produciendo conjeturas.
- **Más de la mitad del equipo no consume los reportes.** → No está funcionando el formato o la cadencia con que se comunican.
- **La misma pregunta aparece en estudios consecutivos.** → Los hallazgos no se están guardando donde el equipo los encuentre.
- **El Plan se redacta después de empezar las sesiones.** → El proceso se está usando para justificar lo que ya se hizo.

Las red flags se levantan en la **[Retrospectiva de Proceso del Cooldown](#/desarrollo/la-cadencia-sprint-cooldown:sesion-1-retrospectiva-de-proceso)**, para ajustar el sistema. El estudio en curso sigue.

## Conexión con las Red Flags del Marco de Desarrollo

Cinco de las 21 [Red Flags](#/desarrollo/red-flags) del [Marco de Desarrollo](#/desarrollo) también tocan al research:

- **Red Flag #5:** *"La deuda técnica y de diseño están siempre fuera de scope."* La deuda de research también: si los hallazgos pendientes nunca entran al Cooldown, se acumulan y el motor pierde memoria.
- **Red Flag #12:** *"Alguien va directo a otra área a solicitar cambios sin pasar por el proceso."* En research pasa igual: un pedido de "una entrevistita rápida" sin Plan ni Brief no se acepta y se manda al Discovery Track.
- **Red Flag #15:** *"Las iniciativas se desarrollan porque 'el cliente dijo'."* La solicitud de un cliente puede apuntar a una Oportunidad válida, pero primero se triangula con Customer Success y Data & Analytics, antes de tocar un Plan.
- **Red Flag #17:** *"La fuente de una conclusión es la respuesta de una IA."* Se quita del conteo y el hallazgo vuelve a ser hipótesis hasta que alguien lo confirme con gente.
- **Red Flag #18:** *"Nadie del equipo ha oído a un usuario en lo que va del trimestre."* Aunque haya reportes nuevos cada semana, el motor está apagado. Se agenda una sesión antes del siguiente voto.
