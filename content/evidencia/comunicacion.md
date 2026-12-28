# Comunicación

*Sección de [Motor de Evidencia](#/evidencia)*

La plantilla de esta etapa es el [Reporte de Hallazgos](#/plantillas/reporte-de-hallazgos).

## Documentación final

Cada estudio produce dos documentos al cierre:

- **Reporte de hallazgos:** es el que lee el equipo. Tiene la narrativa, los aprendizajes y las recomendaciones, y se anexa a la Especificación de Iniciativa D2 de la iniciativa.
- **Repositorio de evidencia:** carpeta con grabaciones, transcripciones, notas y datos crudos. Con ella, cualquiera del equipo puede volver a verificar un hallazgo o reusar los datos en otro estudio.

## Estructura del reporte

| Sección | Qué contiene |
| --- | --- |
| Contexto del estudio | Pregunta de investigación, apuestas evaluadas, método, calendario, participantes, y quién preparó el análisis: persona o agente. |
| Validez del estudio | Limitaciones de muestra, sesgos identificados, qué tan generalizable es la información. |
| Hallazgos por apuesta | Cada apuesta con su veredicto explícito y la evidencia que lo sostiene. |
| Aprendizajes | Hallazgo · Interpretación · Implicación para los hallazgos centrales. |
| Recomendación | Veredicto global y propuesta de siguiente paso. |
| Anexos | Citas textuales, capturas, tabla completa de etiquetado. |

## Veredicto explícito

![Cada apuesta pasa, queda ambigua o no pasa. Se cuenta cuántas pasan y se prende un semáforo: rojo con dos o menos, ámbar con tres o cuatro, verde con cinco o más.](assets/graficos/veredicto.svg)

El reporte clasifica cada apuesta:

| Veredicto por apuesta | Significado |
| --- | --- |
| PASA | La evidencia respalda la apuesta. Procede a construir. |
| AMBIGUO | La evidencia es mixta o insuficiente. Requiere rediseño y otra prueba, o investigación complementaria. |
| NO PASA | La evidencia contradice la apuesta. Requiere cambio o descarte. |

Y le pone un veredicto al conjunto:

| Veredicto global | Criterio | Decisión sugerida |
| --- | --- | --- |
| Verde | ≥5 apuestas pasan. | Construir. |
| Ámbar | 3 a 4 apuestas pasan. | Cambio acotado. |
| Rojo | ≤2 apuestas pasan. | Descartar, regresar al espacio del problema. |

Los umbrales se ajustan a cada estudio; los de la tabla son los del Plan de Actividades. Se definen siempre antes de ver los datos.

## Presentación en vivo

El reporte se le presenta al equipo en vivo. Si se manda por Slack, nadie lo lee y se vuelve un PDF que muere en una carpeta.

Estructura sugerida (~30 min):

| Bloque | Tiempo | Contenido |
| --- | --- | --- |
| Apertura | 3 min | Recordar la pregunta de investigación y las apuestas. |
| Validez | 3 min | Limitaciones del estudio. Qué se puede y no se puede afirmar. |
| Hallazgos por apuesta | 12 min | Veredicto + evidencia + cita representativa por cada apuesta. |
| Aprendizajes y recomendación | 7 min | Los 3 a 5 aprendizajes centrales. Recomendación global. |
| Discusión y decisión | 5 min | El equipo discute y PM firma la decisión. El facilitador modera. |

## Quién decide

El reporte recomienda. La decisión construir / cambiar / descartar se discute con el equipo en la sesión de presentación y la firma PM, con su nombre. Si la toma el investigador por su cuenta, la investigación ya no se distingue de su opinión.

Un reporte que preparó un agente se presenta igual, y lo presenta una persona. Si nadie del equipo lo puede defender sin leerlo, todavía no está listo.
