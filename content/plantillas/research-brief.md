# Ficha de Prueba

*Plantilla de investigación (práctica del [Motor de Evidencia](#/evidencia)) · fases D1 a D3*

Es el anexo operativo del [Plan de Investigación](#/plantillas/plan-de-investigacion): hipótesis, observables, guion y escenarios. Se hace una por cada prueba y lo escribe PD.

<!-- plantilla -->

## [Nombre de la prueba]

| Campo | Valor |
| --- | --- |
| Prueba | [Tipo · ej: Evaluación de concepto moderada de la funcionalidad X] |
| Pregunta | [Pregunta de la prueba, derivada del Plan] |
| Hipótesis | [Hipótesis específica de la prueba] |
| Participantes | [N · mezcla cliente/prospecto · perfil base] |
| Modalidad | [Moderada · videollamada / asíncrona · herramienta de prueba / etc. · duración] |
| Facilitador | [Nombre] |
| Observador | [Nombre · sesiones que cubre] |
| Apuestas que cubre | [Códigos: A1, A2, ... A#] |
| Entregable | Notas etiquetadas · Repositorio de evidencia · Reporte de hallazgos |
| Anexa a | [Especificación de Iniciativa](#/desarrollo/el-initiative-spec) D[#] · [Sub-página] |
| Versión | [v1.0 · Borrador / v1.0 · Lista] |

> **Cómo se usa.** El facilitador lo imprime o lo tiene en pantalla durante cada sesión. Lo más importante es el guion de la sesión, con sus escenarios; lo demás es contexto. No se lee tal cual: es la red de seguridad para cuando te atoras.

### Contexto rápido

Esta Ficha de Prueba es un anexo del [Plan de Investigación](#/plantillas/plan-de-investigacion) · {iniciativa}. Si ya leíste el Plan, aquí está lo que necesitas a la mano durante la sesión.

#### La hipótesis de la prueba

> **Hipótesis principal:** Si [condición / estímulo de la prueba], entonces [efecto esperado en el participante], resultando en [resultado observable que valida la hipótesis].

La hipótesis se divide en las apuestas del Plan. Cada escenario del guion activa una o más.

#### Lo que no estamos probando

Recuérdale al participante, y a quien facilita, qué queda fuera:

- [Diseño visual / UI a detalle]
- [Desempeño, velocidad, microinteracciones]
- [Funcionalidades de otros roles]
- [Otro elemento explícitamente fuera]

Así nadie extrapola de más los hallazgos.

### Logística de la sesión

| Elemento | Detalle |
| --- | --- |
| Duración | [60 a 75 min / 30 min / etc.] |
| Plataforma | [Videollamada / herramienta de prueba asíncrona] |
| Grabación | [Audio + pantalla] |
| Consentimiento | [Enlace al doc] |
| Prototipo | [URL + URL de respaldo] |
| Plantilla de notas | [Enlace a Sheets / a la plantilla] |

### Reclutamiento de esta prueba

Cuotas específicas de esta prueba (deben ser consistentes con el Plan):

| Tipo | N objetivo | Notas |
| --- | --- | --- |
| Clientes activos | [N] | [Criterios específicos] |
| Prospectos | [N] | [Criterios específicos] |
| Otros perfiles | [N] | [...] |

#### Criterios de exclusión

- [Quién no debe participar y por qué]

#### Manejo de ausencias

[Política: ej. "Pagar incentivo por la disposición. Eliminar de futuros estudios si lo solicita."]

### Observables por apuesta

Son lo que el facilitador y el observador tienen que poder ver en la sesión para validar o invalidar cada apuesta. Una apuesta sin observables no se puede medir.

Estos observables se etiquetan en la plantilla de notas usando los códigos A1 a A#.

| Código | Observables a buscar |
| --- | --- |
| A1 · [Nombre] | · ¿[Acción/comportamiento concreto observable]?<br>· ¿[Verbalización específica esperada o evitable]?<br>· ¿[Otra señal]? |
| A2 · [Nombre] | · [...]<br>· [...] |
| ... |  |

### Guion de la sesión

La sesión tiene cuatro bloques. **Tiempo total: [60 a 75 min].** El facilitador se aprende los prompts y los adapta a cada participante.

#### Bloque 1 · Calentamiento ([5 a 8] min)

**Propósito:** Romper el hielo, consentimiento de grabación, contexto operativo del participante. Sin tocar el prototipo.
**Prompts base:**
- _"Antes de empezar, ¿está bien si grabo esta sesión para tomar notas? La grabación es para uso interno del equipo de producto."_
- _"Cuéntame brevemente: [pregunta de contexto operativo]"_
- _"¿Cómo lo haces hoy?"_

#### Bloque 2 · Exploración abierta ([15 a 18] min)

**Propósito:** Pensar en voz alta sin tareas. Captura modelo mental y reacción inicial al concepto. Sin guiar.
**Aviso al inicio:**
> _"Lo que vas a ver es un prototipo en construcción, hecho rápido para probar la idea. Va a tener inconsistencias visuales y cosas que se ven raras, y está bien. Lo que me interesa es qué piensas del concepto: cómo te imaginas usándolo, qué te serviría que tuviera, qué te confunde. Del diseño visual no te preocupes, ese viene después."_

**Prompts base:**
- _"Navega esto y dime qué crees que es y cómo lo usarías."_
- _"¿Qué esperabas encontrar aquí?"_

#### Bloque 3 · Escenarios con guion ([30 a 35] min)

**Propósito:** [N] situaciones realistas que activan las apuestas A1 a A#. El facilitador observa, contesta con preguntas, deja silencios.

##### Escenario 1: [Nombre]

- **Activa apuestas:** [A#]
- **Configuración:** [Contexto que se presenta al participante]
- **Tarea/pregunta:** _"[Prompt textual]"_
- **Qué observar:** [Comportamientos clave a registrar]

##### Escenario 2: [Nombre]

- **Activa apuestas:** [A#]
- **Configuración:** [...]
- **Tarea/pregunta:** _"[...]"_
- **Qué observar:** [...]

##### Escenario [N]: [...]

#### Bloque 4 · Cierre y deseabilidad ([8 a 10] min)

**Propósito:** Preguntas explícitas. Captura intención de uso cualitativa. Sin sondeo de UI.
**Prompts base:**
- _"¿Lo usarías? ¿Cuándo?"_
- _"¿Qué te gustaría que tuviera?"_
- _"¿A quién más se lo recomendarías?"_
- _"En una escala de 1 a 5, ¿dónde pondrías esto que viste? ¿Por qué ese número y no uno menos o uno más?"_

Con N pequeña el número no dice mucho. Lo que se analiza es el "por qué ese número".

### Reglas de conducción y prompts de respaldo

#### Reglas de moderación

- **Contestar preguntas con preguntas.** _"¿Qué hace este botón?"_ → _"¿Qué te imaginas que hace?"_
- **Crear contextos hipotéticos.** _"Imagina que…"_ hace que el participante deje de revisar la pantalla y se ponga a resolver el problema.
- **Dejar silencios de 3 a 5 segundos** antes de saltar a la siguiente pregunta.
- **Observar lo que no se dice.** Dudas, frases que se repiten, cuándo se quedan congelados.
- **Evitar "¿Te gustó?"** al cierre. Reemplazar con _"¿Lo usarías? ¿Cuándo?"_

Los errores más comunes están en [anti-patrones en la ejecución](#/evidencia/anti-patrones-y-red-flags:anti-patrones-en-la-ejecucion).

#### Cuando el participante se atora

- _"Tómate tu tiempo, no hay prisa."_
- _"Si esto fuera tu sistema, ¿qué harías ahora?"_
- _"¿Qué necesitarías para sentirte seguro de hacer X?"_

#### Cuando el participante divaga

- _"Eso me interesa. Déjame regresarte un momento a [tema previo] y luego volvemos a esto."_

#### Cuando el prototipo falla técnicamente

- _"Parece que el prototipo se atoró. Mientras lo arreglo, cuéntame: si esto que estabas haciendo funcionara perfecto, ¿qué esperarías que pasara después?"_

Si la falla no deja seguir, pasa al Bloque 4 (preguntas verbales) y reagenda la parte interactiva si hace falta.

### Plantilla de notas

El observador (y el facilitador, en repaso post-sesión) llena esta plantilla por sesión. Está en [Sheets / enlace a la plantilla].

#### Estructura de la hoja

| Marca de tiempo | Bloque | Tipo | Observación literal | Etiqueta |
| --- | --- | --- | --- | --- |
| 00:08:34 | B2 | Cita | "[Cita textual]" | A[#] · [descriptor] |
| 00:14:12 | B2 | Observación | [Comportamiento sin interpretar] | A[#] · [descriptor] |
| 00:21:45 | B3 / E2 | Cita | "[...]" | A[#] · [descriptor] |
| 00:31:02 | B3 / E3 | Inferencia | [Lo que se interpreta del lenguaje corporal] | A[#] · [descriptor] |

#### Reglas de captura

- **Tipo "Cita":** transcripción literal entre comillas. Si no se pudo capturar exacta en vivo, marcar como "Parafraseo" y validar contra transcripción.
- **Tipo "Observación":** lo que se ve, sin interpretación. Tiempo en encontrar algo, dónde hace clic, qué pasa por alto.
- **Tipo "Inferencia":** lo que se interpreta del lenguaje corporal o tono. Se marca siempre como inferencia, para tomarla con reserva en el análisis.
- **Etiqueta:** código de apuesta (A1 a A#) + descriptor (positivo, negativo, fricción, hueco, modelo mental, etc.).

#### Flujo de trabajo operativo

- Durante la sesión: el observador toma notas en tiempo real.
- Inmediatamente post-sesión (15 min): repaso facilitador + observador. Validar las observaciones más críticas.
- Mismo día (1 a 2h): el facilitador revisa transcripción, completa entradas faltantes, valida etiquetas.
- Día de análisis: se agregan todas las hojas en una vista única, filtrable por etiqueta.

> **No acumules.** Etiqueta el mismo día de la sesión.

### Cierre

Si ajustas el guion entre sesiones, anótalo al pie de la Ficha de Prueba. No lo reescribas sin avisar.
