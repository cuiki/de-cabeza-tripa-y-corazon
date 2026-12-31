# Análisis

*Sección de [Motor de Evidencia](#/evidencia)*

La plantilla para planear este trabajo es la [Estrategia de Análisis](#/plantillas/estrategia-de-analisis).

## Los cuatro pasos

| Paso | Qué se hace | Cuándo |
| --- | --- | --- |
| 1. Revisar | Leer transcripciones sin analizar. Validar que las notas concuerden con la transcripción. | Día siguiente al cierre de sesiones. |
| 2. Codificar | Etiquetar observaciones por apuesta y por valencia (positiva/negativa/neutra/ambigua). Análisis a ciegas con observador. | Día 1 del análisis, tarde. |
| 3. Encontrar temáticas | Identificar patrones que aparecen en N≥3 sesiones independientes. Triangular con otras fuentes (Customer Success, analítica). | Día 2, mañana. |
| 4. Aprendizajes y veredicto | Aplicar la fórmula Hallazgo · Interpretación · Implicación. Veredicto preliminar por apuesta. | Día 2, tarde. |

Un agente puede adelantar los pasos 1 a 3. Antes de ver su análisis, lee tú al menos dos transcripciones completas. Si lees primero el resumen, vas a encontrar en las sesiones lo que el resumen ya te dijo.

## La pirámide Datos → Hallazgos → Aprendizajes

![Una pirámide de tres pisos. Abajo, los datos: observaciones crudas, como citas y métricas. En medio, los hallazgos: patrones con N mayor o igual a 3. Arriba, los aprendizajes: la implicación que permite decidir.](assets/graficos/datos-a-insights.svg)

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

![El facilitador y un observador etiquetan las mismas transcripciones sin verse. Luego se comparan. Donde coinciden, el código es confiable y pasa al hallazgo. Donde difieren, la observación es ambigua y se reporta así o sale del veredicto.](assets/graficos/analisis-a-ciegas.svg)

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

## Técnicas de análisis disponibles

Estas técnicas se aplican durante los cuatro pasos, sobre todo al encontrar temáticas y al escribir los aprendizajes. El analista elige según el tipo de dato y la pregunta del estudio.

<!-- tarjetas -->

### Análisis temático (Braun & Clarke)

![](assets/portadas/tecnica-tematico.svg)

**Qué es.** Encontrar temas que se repiten en datos cualitativos por medio de codificación inductiva. Es la técnica por defecto cuando no hay un marco previo y el dato es abierto (entrevistas, transcripciones).

**Cuándo aplica.** Estudios generativos descriptivos donde no sabes qué patrones van a salir. Análisis de tickets Customer Success cuando no hay taxonomía previa.

**Cómo se aplica.**
1. Familiarización (lectura completa sin codificar).
2. Generación de códigos iniciales (etiquetas a fragmentos).
3. Búsqueda de temas (agrupar códigos relacionados).
4. Revisión de temas (refinar, fusionar, descartar).
5. Definición de cada tema con una frase declarativa.

**Ejemplos.**
- *Análisis de 47 tickets de Customer Success sobre "cuotas de plaza vencidas":* salieron 3 temas que nadie esperaba (la pena del comerciante frente a sus vecinos de pasillo, el miedo a perder el lugar histórico en el corredor, la presión de la mesa directiva de comerciantes) que cambiaron el PRD original.
- *Entrevistas exploratorias para Comunicados:* análisis temático sobre 8 transcripciones mostró que el "canal informal" son las conversaciones en el pasillo, y no WhatsApp como se asumía.

### Diagramas de modelo mental (Indi Young)

![](assets/portadas/tecnica-mental-model.svg)

**Qué es.** Diagrama jerárquico de cómo piensa el usuario una tarea o un dominio, que puede no coincidir con cómo está organizado el sistema. Arriba van sus comportamientos y motivos; abajo, las funciones que los soportan, o el hueco si no hay ninguno.

**Cuándo aplica.** Cuando el equipo está rediseñando arquitectura de información o cuando hay desconexión entre el modelo mental del usuario y la organización del producto. También ayuda a detectar huecos funcionales.

**Cómo se aplica.**
1. Entrevistas cualitativas (5 a 10) con foco en una tarea específica.
2. Extracción de "acciones atómicas" (verbos + objetos: *"recordar al personal que limpie", "evidenciar que limpió"*).
3. Agrupación en espacios mentales (grupos de comportamientos relacionados).
4. Mapeo del producto actual al modelo mental, para ver los huecos.

**Ejemplos.**
- *Modelo mental del administrador para "operación diaria":* el administrador piensa en "zonas del mercado" (pasillo de comida, pasillo de ropa, entrada) antes que en "tareas". De ahí salió el rediseño del modelo de Zonas en Actividades.
- *Modelo mental para "comunicación con comerciantes":* el administrador agrupa los mensajes por urgencia social y no por canal, así que hubo que repensar la prioridad de las notificaciones.

### Mapa del recorrido

![](assets/portadas/tecnica-journey.svg)

**Qué es.** El recorrido del usuario por una experiencia con varios puntos de contacto, paso a paso: qué hace, qué piensa, qué siente y qué se puede mejorar.

**Cuándo aplica.** Cuando una experiencia abarca múltiples sesiones, canales o estados (no una sola pantalla). Ayuda a que todas las áreas vean la misma experiencia completa.

**Cómo se aplica.**
1. Definir alcance del recorrido (entrada → salida).
2. Identificar fases (5 a 7 típicamente).
3. Para cada fase: acciones · puntos de contacto · pensamientos · emociones (curva) · oportunidades.
4. Sintetizar puntos de dolor y momentos de la verdad.

**Ejemplos.**
- *Recorrido de incorporación del administrador:* desde la firma del contrato hasta el momento ajá. Identificó 3 puntos donde el administrador tira la toalla antes de generar su primer reporte.
- *Recorrido de "cuotas vencidas mes a mes":* siguió el ciclo emocional del administrador del día 1 al día 30. Lo que más le duele es la conversación con la mesa directiva de comerciantes, por encima de la falta de pago.

### Diagrama de afinidad

![](assets/portadas/tecnica-afinidad.svg)

**Qué es.** Agrupar observaciones sueltas por afinidad, sin categorías previas. Es la técnica más simple para encontrar estructura en datos dispersos.

**Cuándo aplica.** Cuando tienes muchas observaciones (50+) y no sabes cómo organizarlas. Funciona bien en sesiones con el equipo.

**Cómo se aplica.**
1. Cada observación en una nota (nota adhesiva física o digital).
2. Agrupar en silencio: notas similares juntas, sin pre-etiquetar grupos.
3. Después de la agrupación, nombrar cada grupo con la frase que mejor lo captura.
4. Identificar relaciones entre grupos.

**Ejemplos.**
- *Sesión de afinidad con Customer Success sobre tickets de Q1:* 120 tickets en 12 grupos, 4 patrones que no estaban en la taxonomía oficial.
- *Repaso después de la evaluación de concepto:* observaciones del observador silente agrupadas por afinidad antes del análisis estructurado, para detectar señales que no caben en las apuestas predefinidas.

### Triangulación cualitativa-cuantitativa

![](assets/portadas/tecnica-triangulacion.svg)

**Qué es.** Confirmar (o desafiar) un hallazgo cualitativo con un dato cuantitativo, o viceversa. Se aplica en el paso 3 del análisis, con cualquiera de las otras técnicas.

**Cuándo aplica.** Siempre que un hallazgo principal vaya a entrar al reporte. Sin triangulación, el hallazgo es hipótesis.

**Cómo se aplica.**
1. Para cada hallazgo principal, identificar al menos una fuente alternativa que lo pueda confirmar.
2. Cruzar contra esa fuente: ¿el patrón aparece también ahí?
3. Clasificar: confirmado · parcial · no soportado · contradicho.
4. Reportar la confianza del hallazgo según el resultado.

**Ejemplos.**
- *Hallazgo cualitativo:* "los administradores evitan funciones de Comunicados en horario nocturno." *Triangulación:* analítica confirma 73% del uso del módulo entre 9am a 6pm. **Confirmado.**
- *Hallazgo cualitativo:* "los administradores no usan el tablero porque está sobrecargado." *Triangulación:* analítica muestra que 4 de las 5 tarjetas más usadas están en el tablero. **Contradicho.** El hallazgo se reformula: el administrador usa el tablero, pero no recuerda que lo hace.

### Análisis de planeación estratégica (FODA / mapeo de OKR)

![](assets/portadas/tecnica-foda-okr.svg)

**Qué es.** Cruzar los hallazgos con el OST trimestral o con un FODA de la iniciativa, para ver si tienen sentido estratégico. Traduce aprendizajes a decisiones de portafolio.

**Cuándo aplica.** Al cierre del estudio, antes de la sesión de presentación, cuando la decisión construir / cambiar / descartar implica costos y beneficios estratégicos (capacidad de Ingeniería, alcance del trimestre, prioridades entre equipos).

**Cómo se aplica.**
1. Listar los hallazgos principales (3 a 5).
2. Mapearlos contra el resultado del trimestre: ¿cuáles aceleran el resultado? ¿Cuáles lo desaceleran o son neutros?
3. Mapear contra capacidad de Ingeniería: ¿qué cuesta atender cada hallazgo?
4. Entregable: lista priorizada de acciones, justificada con evidencia y con estrategia.

**Ejemplos.**
- *Reporte de Actividades Fase 1:* la triangulación con OST mostró que A4 (rastro) acelera retención (resultado del Q3) más que A5 (reagendar), lo que reordenó la prioridad de implementación.
- *Reporte después del lanzamiento de Comunicados:* cruzar los hallazgos con el FODA mostró que convenía cancelar el módulo y mandar esa capacidad al Cobro de cuotas.

<!-- /tarjetas -->

## Diferencia entre hallazgo y aprendizaje

Dos equipos pueden leer el mismo hallazgo y sacar aprendizajes distintos según su contexto y sus prioridades. Eso se vale. Lo que no se vale es brincarse el hallazgo y publicar la interpretación como si fuera el dato.

| Hallazgo (descriptivo) | Aprendizaje (interpretativo) |
| --- | --- |
| 4 de 6 administradores expresan preocupación de que su personal de plaza no pueda escanear un QR. | La entrega vía QR asume un nivel de digitalización del personal que no existe en la mayoría de los mercados. Implicación: el QR no puede ser la ruta principal y hay que diseñar otra. |
| 3 de 6 administradores de mercados pequeños mencionan que el rastro "sería raro" para su personal de confianza. | La narrativa del rastro como protección legal no resuena en mercados pequeños. Implicación: el texto debe contextualizar el rastro según el tamaño del mercado. |

## Qué tan confiable es lo que sabemos

![Cinco muros, del más alto al más bajo: confirmado, respaldado, direccional, supuesto y simulado. Mientras más tabiques, más confiable es el dato y a más alcanza. El simulado es solo un contorno: sirve para ensayar.](assets/graficos/que-tan-firme.svg)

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
