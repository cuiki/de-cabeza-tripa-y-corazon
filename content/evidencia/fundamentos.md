# Fundamentos

*Sección de [Motor de Evidencia](#/evidencia)*

## Qué es User Research

User Research es entender cómo un usuario específico usa una solución específica en un contexto específico. Es investigación aplicada: se hace para una decisión concreta.

Esa decisión vive en el **Initiative Spec** del [Marco de Desarrollo](#/desarrollo). Cada estudio existe para reducir el riesgo de algo que el equipo ya tiene en la mesa: entrar a Discovery, pasar a Design, comprometer Sprints de Delivery o regresar al espacio del problema.

Las plantillas que se usan están en [Plantillas, Guías y Craft](#/plantillas): [Plan de Investigación](#/plantillas/plan-de-investigacion), [Research Brief](#/plantillas/research-brief), [Estrategia de Análisis](#/plantillas/estrategia-de-analisis) y [Reporte de Hallazgos](#/plantillas/reporte-de-hallazgos).

El research bien hecho produce tres cosas, en este orden:

- **Datos:** citas, observaciones, tickets, métricas. Todavía no son información.
- **Hallazgos:** patrones que se repiten en N≥3 fuentes independientes.
- **Insights:** interpretación que permite decidir Build / Pivot / No build.

La regla más importante del Motor de Evidencia es la **regla del salto**: cada insight se tiene que poder reconstruir hacia abajo, hasta los datos crudos que lo sostienen. Brincarse un nivel es el error más común y el más caro.

## Por qué importa para el Marco de Desarrollo

El [Marco de Desarrollo](#/desarrollo) asume que las decisiones se toman con evidencia. Alguien tiene que producirla, procesarla y comunicarla a tiempo para que entre a la decisión.

En muchos equipos esa responsabilidad está repartida y nadie la nombra. Customer Success la toca con tickets, Data & Analytics con métricas, Producto y Diseño con pruebas, y el liderazgo con decisiones. Sin un marco común, cada área genera evidencia que las otras no usan, y al final se decide por intuición o por la voz más fuerte de la sala. El Motor de Evidencia junta ese trabajo y le pone nombre.

## Marco mental: doble diamante y capas

![Dos diamantes. El del problema busca construir la cosa correcta, con métodos generativos. El de la solución busca construirla correctamente, con métodos evaluativos. Abajo, las cinco capas del diseño: estrategia, alcance, estructura, contenido y visual.](assets/graficos/doble-diamante.svg)

El research vive en dos espacios:

- **Espacio del problema:** *construir la cosa correcta.* Aquí van los métodos generativos: entrevistas, etnografía, análisis de tickets. Dan información nueva sobre quién es el usuario, qué intenta hacer y qué fricciones encuentra.
- **Espacio de la solución:** *construirla correctamente.* Aquí van los métodos evaluativos: pruebas de concepto, pruebas de usabilidad, A/B tests. Confirman o rechazan si una solución específica resuelve el problema.

Las decisiones de diseño se construyen en capas (modelo JJ Garrett): Estrategia → Alcance → Estructura → Contenido → Visual. Las de abajo sostienen a las de arriba, y el research las alimenta a todas.

## Vocabulario base

El Motor de Evidencia usa el vocabulario del Cuaderno de Adrián Solca. Estos términos aparecen en las secciones que siguen:

- **Planeación · Ejecución · Comunicación:** las tres etapas de cualquier investigación. Toda iniciativa de Discovery sigue este orden.
- **Datos · Hallazgos · Insights:** la pirámide de análisis.
- **Generativo vs Evaluativo:** si el estudio produce información nueva o valida la que ya existe.
- **Descriptivo vs Analítico:** si el dato es cualitativo y no representativo, o cuantitativo y representativo.
- **Metodología vs Método:** la metodología es el razonamiento de cada estudio, flexible y único. Los métodos son recetas rígidas (entrevista, concept test, A/B test).

## Principio rector: justo la investigación necesaria

El motor busca **suficiente información para decidir, sin falso sentido de seguridad ni falsa expectativa de certidumbre**. En la práctica:

- Cuando hay prisa (sprints de dos semanas, decisiones que no esperan), el research evaluativo gana casi siempre. Hago un prototipo, lo pongo en manos del usuario y mido. Es más rápido y más barato que un discovery profundo, y en la mayoría de las iniciativas alcanza para validar.
- El research generativo se guarda para apuestas grandes con mucha incertidumbre: nuevos features, nuevos abordajes al producto, mercados adyacentes. Para optimizar o mejorar algo no hace falta.
- Un prototipo ya cuesta poco. Antes de hacerlo, escribe qué quieres aprender con él.
- Si un error es fácil de arreglar, abrirle una versión chica a un grupo chico también es research. Es la ruta [Lanzar para aprender](#/desarrollo/la-bifurcacion-discovery-vs-delivery), y lleva umbral y fecha de cierre como cualquier estudio.
- Antes de preguntar cuánto research hacer, pregunta cuál alimenta esta decisión.

Por este principio la investigación se asigna por iniciativa, y el motor es una capa del sistema que cruza todos los departamentos.

## Qué no es el Motor de Evidencia

- **No agrega un proceso encima del [Marco de Desarrollo](#/desarrollo).** Hace explícito lo que el Marco de Desarrollo ya da por hecho.
- **No es propiedad de una sola área.** Product Design lo facilita: conduce los estudios cualitativos, organiza la información y convierte los datos en insights. Las demás áreas aportan evidencia.
- **No decide.** El research le pone a cada apuesta un veredicto (PASA / AMBIGUO / NO PASA) y al conjunto un color (Verde / Ámbar / Rojo). La decisión Build / Pivot / No build la discute el equipo cuando se le presenta el reporte, y la firma PM.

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
