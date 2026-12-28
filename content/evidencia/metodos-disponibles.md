# Métodos disponibles

*Sección de [Motor de Evidencia](#/evidencia)*

## Matriz de decisión: cómo elegir método

Esta matriz parte del tipo de incertidumbre que tiene el estudio. Cada fila da un método primario y otros para triangular.

| Tipo de incertidumbre | Pregunta que contesta | Método primario | Método de triangulación | Entregable esperado |
| --- | --- | --- | --- | --- |
| Problema (espacio del problema) | ¿Existe el problema? ¿Cómo se manifiesta? | Entrevistas en profundidad · Etnografía · Análisis de tickets Customer Success | Encuestas a base · Analítica de embudo | Modelos mentales · puntos de fricción · trabajos por hacer (JTBD) |
| Deseabilidad (espacio de la solución) | ¿La solución resuelve el problema? ¿Resuena? | Prueba de concepto moderada con prototipo | Prueba de preferencia asíncrona · Encuesta a base | Veredicto por apuesta · valencia emocional · vocabulario |
| Usabilidad (espacio de la solución) | ¿La gente puede operar la solución? | Prueba de usabilidad asíncrona · Moderada con pensar en voz alta | Prueba de árbol · A/B test sobre flujo | Tasa de éxito · tiempo en la tarea · errores |
| Adopción / intención | ¿La gente realmente lo va a usar? | Puerta falsa / prueba rápida | Encuesta de intención de uso · seguimiento de cohortes | Tasa de activación · señal de demanda |
| Arquitectura de información | ¿La estructura coincide con el modelo mental? | Clasificación de tarjetas · prueba de árbol | Entrevistas exploratorias | Taxonomía validada · vocabulario espontáneo |
| Optimización (construcción) | ¿Cuál variante convierte más? | A/B test en producción | Analítica de cohortes · encuesta post-uso | Variante ganadora con magnitud y significancia |

Si la iniciativa toca más de una fila, empieza por la dominante. Para apuestas grandes con mucha incertidumbre, combina dos (por ejemplo, Problema y Deseabilidad).

## Catálogo de métodos

Los métodos van de generativo a evaluativo. De cada uno se dice cuándo aplica, qué información da y cuál no, el tamaño de muestra y la modalidad.

<!-- tarjetas -->

### Entrevista en profundidad

![](assets/portadas/metodo-entrevista.svg)

*Cualitativa · Generativa · Descriptiva*

Conversación con estructura, pero abierta, para entender comportamientos, motivaciones, contexto de uso y modelos mentales. Es el método más versátil y el más fácil de hacer mal.

| Campo | Detalle |
| --- | --- |
| Cuándo aplica | Cuando no sabemos lo suficiente del problema, del contexto o del usuario. Casi siempre la primera pieza de investigación que se ejecuta en una iniciativa nueva. |
| Qué da | Modelos mentales, trabajos por hacer (JTBD), puntos de fricción, vocabulario que usa el usuario, alternativas actuales, contexto de uso. |
| Qué NO da | Lo que la gente hace, que puede ser distinto de lo que dice que hace. Para eso, etnografía o pruebas. Tampoco da datos cuantitativos. |
| Muestra | 5 a 8 por segmento. Saturación entre el sexto y el octavo. |
| Modalidad | Moderada por definición. Zoom funciona; presencial es mejor cuando el contexto es relevante. |

### Etnografía

![](assets/portadas/metodo-etnografia.svg)

*Cualitativa · Generativa · Descriptiva*

Observar al usuario en su contexto real. El investigador acompaña sin intervenir.

| Campo | Detalle |
| --- | --- |
| Cuándo aplica | Cuando el contexto físico o social del uso importa y no se puede reconstruir en sesión moderada. |
| Qué da | Comportamiento real sin sesgo de ambiente controlado. Información descriptiva del contexto. |
| Qué NO da | No permite cuantificar. No revela motivaciones internas (para eso, entrevista en paralelo). |
| Muestra | 4 a 6 sesiones suelen ser suficientes para detectar patrones contextuales. |
| Modalidad | Presencial preferentemente. Remoto con grabación de pantalla solo captura el contexto digital. |

### Prueba de concepto

![](assets/portadas/metodo-concepto.svg)

*Cualitativa · Evaluativa · Descriptiva*

Se le presenta al usuario un prototipo o artefacto que comunica una idea, y se mide deseabilidad y comprensión antes de construir. Es el método principal del carril de exploración.

| Campo | Detalle |
| --- | --- |
| Cuándo aplica | Antes de comprometer Sprints de construcción a una solución. Cuando hay apuestas de diseño que requieren validación antes de pasar a la Especificación de Diseño. |
| Qué da | Deseabilidad de la idea, modelo mental con que la interpreta el usuario, barreras potenciales, vocabulario espontáneo, valencia emocional (positiva/negativa/neutra) por cada apuesta. |
| Qué NO da | Usabilidad ni desempeño: para eso está la prueba de usabilidad con la UI lista. Tampoco intención de uso real: para eso, puerta falsa. |
| Muestra | 5 a 8 participantes con la mezcla cliente/prospecto del Plan. |
| Modalidad | Moderada en Zoom. Prototipo cargado en la herramienta correcta. Observador silente obligatorio. |

La estructura de la sesión (guion, escenarios con guion, prompts) está en la [Ficha de Prueba](#/plantillas/research-brief).

### Prueba de usabilidad

![](assets/portadas/metodo-usabilidad.svg)

*Cuantitativa · Evaluativa · Analítica o descriptiva (según modalidad)*

El usuario usa una solución ya construida, o muy avanzada, y se observa qué hace.

| Campo | Detalle |
| --- | --- |
| Cuándo aplica | Después de que el concepto pasó. Antes de comprometer lanzamiento a producción. Típicamente con UI definitiva. |
| Qué da | Métricas: tiempo en tarea, tasa de éxito, errores, clics, abandono. Lo que el usuario hace cuando intenta completar un flujo. |
| Qué NO da | No revela por qué falla (para eso, sesión moderada con pensar en voz alta). No mide deseabilidad: alguien puede completar la tarea sin querer usar el producto. |
| Muestra | Moderada: 5 a 8. Asíncrona: 15 a 30 mínimo. |
| Modalidad | Asíncrona es el caso típico. Moderada cuando el flujo es complejo o nuevo. |

### Prueba de preferencia

![](assets/portadas/metodo-preferencia.svg)

*Cualitativa o cuantitativa · Evaluativa · Descriptiva*

Se le presentan al usuario dos o más alternativas de diseño y se mide cuál prefiere y por qué. Sirve cuando el equipo está dividido entre dos enfoques y los dos lados tienen razones válidas.

| Campo | Detalle |
| --- | --- |
| Cuándo aplica | Cuando hay 2 a 3 enfoques de diseño candidatos y la decisión interna está estancada. Con 5 variantes el usuario se paraliza. |
| Qué da | Preferencia (cuál) y razón (por qué). Asíncrona con N≥30 da señal cuantitativa de proporción. |
| Qué NO da | No reemplaza una prueba de usabilidad. Una opción puede ser preferida estéticamente pero ser menos usable. Preferir algo no es lo mismo que usarlo bien. |
| Muestra | Asíncrona: 15 a 30. Moderada: 5 a 8. |
| Modalidad | Asíncrona (elección forzada + razón abierta) es el caso típico. |

### Clasificación de tarjetas y prueba de árbol

![](assets/portadas/metodo-card-sorting.svg)

*Cualitativa o cuantitativa · Generativa o evaluativa · Analítica*

Clasificación de tarjetas: el usuario agrupa tarjetas (típicamente nombres de funcionalidades) en categorías. Prueba de árbol: el usuario navega una estructura para encontrar algo. Ambos prueban si la arquitectura de información coincide con el modelo mental.

| Campo | Detalle |
| --- | --- |
| Cuándo aplica | Cuando se está rediseñando navegación, taxonomía o arquitectura de información. Antes de invertir en UI. |
| Qué da | Cómo agrupa el usuario los conceptos, qué nombres usa, dónde busca cosas, qué espera encontrar dónde. |
| Qué NO da | Solo prueba la estructura. No dice si el diseño visual funciona. |
| Muestra | Clasificación de tarjetas cualitativa: 6 a 10. Prueba de árbol: 30+ idealmente, 15+ aceptable. |
| Modalidad | Asíncrona o moderada para clasificación de tarjetas cualitativa. |

### Encuestas

![](assets/portadas/metodo-encuestas.svg)

*Cuantitativa · Generativa o evaluativa · Analítica*

Cuestionarios estructurados para una muestra grande. Sirven para medir intención de uso, satisfacción y frecuencia de comportamientos, y para triangular hallazgos cualitativos.

| Campo | Detalle |
| --- | --- |
| Cuándo aplica | Cuando ya hay hipótesis específicas que se quieren cuantificar. Para explorar, entrevistas. |
| Qué da | Distribuciones, proporciones, correlaciones simples, NPS / CSAT, intención de uso. |
| Qué NO da | El porqué. Las encuestas miden el qué. |
| Muestra | Mínimo 50 para señal débil; 100+ para confianza razonable; 300+ para representatividad. |
| Modalidad | Asíncrona (herramienta de encuestas). |

### A/B test

![](assets/portadas/metodo-ab.svg)

*Cuantitativo · Evaluativo · Analítico*

Dos versiones de una misma cosa (botón, texto, acomodo) se publican en paralelo y se mide cuál convierte más.

| Campo | Detalle |
| --- | --- |
| Cuándo aplica | Cuando hay un cambio acotado con métrica clara de conversión y se necesita decidir entre dos opciones. Para validar ideas grandes, evaluación de concepto. |
| Qué da | Cuál variante gana en la métrica medida, con magnitud y significancia. |
| Qué NO da | No revela por qué gana. No funciona para flujos completos o vistas enteras (no se mide el ejercicio integral). |
| Muestra | Suficiente tráfico para alcanzar significancia; depende de la línea base. |
| Modalidad | Asíncrona, en producción, sin moderación. El usuario nunca sabe que está en una prueba. |

### Puerta falsa / prueba rápida

![](assets/portadas/metodo-fake-door.svg)

*Cuantitativo · Evaluativo · Analítico*

Se publica una entrada (botón, página, anuncio) que comunica una funcionalidad que aún no existe. Se mide cuántos usuarios la activan.

| Campo | Detalle |
| --- | --- |
| Cuándo aplica | Para medir intención de uso real (vs declarada) antes de construir. Es la única forma honesta de medir si la gente va a usar algo. |
| Qué da | Tasa de clics o de activación. Señal de demanda. |
| Qué NO da | Por qué dieron clic ni qué esperaban encontrar. Para eso, encuesta de seguimiento o entrevista. |
| Muestra | Suficiente tráfico para alcanzar señal interpretable. |
| Modalidad | Asíncrona, en producción. Requiere protocolo claro de qué ven los usuarios al dar clic (página de "próximamente" + opción de mantenerse informados). |

<!-- /tarjetas -->
