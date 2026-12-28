# Tipos de research

*Sección de [Motor de Evidencia](#/evidencia)*

## Generativo vs Evaluativo

| Generativo | Evaluativo |
| --- | --- |
| Produce información nueva. | Confirma o rechaza información existente. |
| Vive en el espacio del problema. | Vive en el espacio de la solución. |
| Pregunta qué problema vale la pena resolver. | Pregunta si esta solución resuelve el problema. |
| Métodos típicos: entrevistas, etnografía, análisis de tickets. | Métodos típicos: prueba de concepto, prueba de usabilidad, A/B test, encuesta. |

![La pregunta "¿Qué necesito saber?" abre dos caminos. El generativo vive en el espacio del problema y pregunta qué vale la pena resolver. El evaluativo vive en el espacio de la solución y pregunta si esta solución resuelve.](assets/graficos/tipos-de-research.svg)

En un producto que evoluciona todo el tiempo, el research evaluativo carga con la mayor parte del trabajo. Las apuestas se validan con prototipos o con cambios incrementales en producción. El generativo se usa cuando hay una apuesta grande con mucha incertidumbre: un módulo nuevo, una expansión de scope o una hipótesis de mercado adyacente.

## Descriptivo vs Analítico

| Descriptivo | Analítico |
| --- | --- |
| Cómo alguien hace algo. | Cuántos lo hacen. |
| Cualitativo. | Cuantitativo. |
| No es estadísticamente representativo. | Sí lo es (con muestra suficiente). |
| Da contexto, mental models, vocabulario. | Da distribuciones, proporciones, magnitudes. |
| Métodos: entrevistas, etnografía, concept tests moderados, card sorting cualitativo. | Métodos: encuestas, A/B tests, analytics, fake doors, tree testing async. |

![Una matriz con los dos ejes. Generativo y descriptivo: entrevista exploratoria. Evaluativo y descriptivo: concept test moderado. Generativo y analítico: encuesta abierta a base masiva. Evaluativo y analítico: A/B test.](assets/graficos/ejes-de-research.svg)

Los dos ejes se cruzan. Un método puede ser **generativo descriptivo** (entrevista exploratoria), **generativo analítico** (encuesta abierta a base masiva para detectar patrones nuevos), **evaluativo descriptivo** (concept test moderado) o **evaluativo analítico** (A/B test).

## La matriz de información

Otra forma de ordenar los métodos es por el tipo de dato que dan:

| | Lo que la gente dice (actitudinal) | Lo que la gente hace (comportamiento) |
| --- | --- | --- |
| Escuchar opinión | Entrevistas, focus groups, formularios, pruebas de concepto | No aplica |
| Observar acciones | No aplica | Pruebas de usabilidad, etnografía, tracking visual |
| Medir actitudes | Encuestas, NPS, CSAT | No aplica |
| Medir acciones | No aplica | Analytics, A/B tests, tree testing |

Es fácil caer en tratar lo que la gente dice como evidencia de lo que hace. Para saber si alguien va a usar un feature, ponlo enfrente y observa qué hace. Preguntarle si lo usaría no sirve.

## Fuentes de información: jerarquía de calidad

![Una regla que mide qué tan lejos está cada fuente de la persona que usa el producto. Primaria: la oyes y la ves tú. Secundaria: te la cuenta quien trata con ella. Terciaria: la lees en un reporte. La calidad baja con la distancia.](assets/graficos/que-tan-cerca.svg)

| Tipo de fuente | Calidad | Cuándo usar |
| --- | --- | --- |
| Investigación primaria: el usuario en su contexto o en sesión moderada. | Máxima. | Default para validación de hipótesis. |
| Investigación secundaria: gente que interactúa con el usuario (Customer Success) o que se imagina al usuario (Gerentes, Legal). | Media. Trae sesgos corporativos. | Como complemento, nunca como sustituto. |
| Investigación terciaria: reportes de la industria, benchmarks públicos. | Baja para decisiones de producto, alta para contexto de mercado. | Background, no validación. |

## Cómo elegir el tipo correcto

Cuatro preguntas en orden:

1. **¿Estoy en espacio del problema o en espacio de la solución?** → Define si es generativo o evaluativo.
2. **¿Necesito entender cómo o cuánto?** → Define si es descriptivo o analítico.
3. **¿Lo que necesito saber es lo que dicen o lo que hacen?** → Define la matriz de información.
4. **¿Tengo acceso al usuario primario, o solo a fuentes secundarias?** → Define la jerarquía de calidad.

El método se elige al final, después de contestar las cuatro. Decir *"vamos a hacer entrevistas"* antes de saber qué se quiere averiguar es uno de los anti-patrones más comunes.
