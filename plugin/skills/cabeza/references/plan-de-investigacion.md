<!-- Copia de content/plantillas/plan-de-investigacion.md. Se genera con herramientas/skills.js: los cambios van en el wiki. -->

# Plan de Investigación

*Plantilla de investigación (práctica del [Motor de Evidencia](https://cuiki.github.io/de-cabeza-tripa-y-corazon/evidencia/)) · fases D1 a D3*

El Plan dice qué se va a investigar, con qué apuestas, con qué método y con qué umbrales de decisión, **antes** de ejecutar nada. Va acompañado de la [Ficha de Prueba](https://cuiki.github.io/de-cabeza-tripa-y-corazon/plantillas/ficha-de-prueba/), la [Estrategia de Análisis](estrategia-de-analisis.md) y el [Reporte de Hallazgos](reporte-de-hallazgos.md).

Se escribe cuando aparece la duda y se aprueba antes de reclutar. Un agente puede preparar el borrador. Qué decisión bloquea lo escribe una persona.

> **Versión corta.** Para la ruta [Lanzar para aprender](rutas.md) bastan qué decisión bloquea, la pregunta principal, las apuestas, el perfil, el tamaño de muestra y el calendario, más la fecha en que se apaga y cómo se regresa.

## [Nombre de la iniciativa]

| Campo | Valor |
| --- | --- |
| Iniciativa | [Nombre · descripción de una línea] |
| Responsable | [Nombre · rol] |
| Preparó el borrador | [Persona o agente] |
| Visto bueno requerido | [Nombres · roles] |
| Audiencia del reporte | [Nombres / equipos] |
| Fase del Marco de Desarrollo | [D1 · Descubrir / D2 · Sprint de exploración / D3 · …] |
| Ventana de ejecución | [Fecha inicio a fecha fin] |
| Decisión que habilita | [Decisión específica que el estudio desbloquea] |
| Versión | [v1.0 · Borrador / v1.0 · Aprobado] |

### Referencia rápida

| Campo | Valor |
| --- | --- |
| Pregunta principal | [Una frase] |
| Tipo de incertidumbre | [Problema / Deseabilidad / Viabilidad / Adopción] |
| Método primario | [Evaluación de concepto moderada / Entrevista / Usabilidad asíncrona / etc.] |
| Mezcla de fuentes | [% clientes / % prospectos] |
| Modalidad | [Moderada / asíncrona / Mixta] |
| Herramientas | [Herramientas confirmadas] |
| Incentivo | [Monto · forma de entrega] |
| Presupuesto | [Total y desglose si aplica] |
| Fecha de reporte final | [Fecha] |
| Anexa a | [Especificación de Iniciativa D1 / D2 / D3 / D5] |

### Resumen ejecutivo

[Dos o tres párrafos con:

- Qué busca validar este estudio y por qué entró a carril de exploración.
- Si hay más de una fase, cuál se ejecuta en este Plan y cuál queda para después.
- Método primario en una frase.]

### Contexto

#### Señales que detonaron el estudio

- [Patrones observados en tickets de Customer Success]
- [Caída en activación detectada por Data y Analítica]
- [Hipótesis del PRD que requiere validación]
- [Otra señal específica]

#### Qué se hizo antes

- [Revisión de tickets · fecha · qué se encontró]
- [Análisis de embudo · período · hallazgos]
- [Entrevistas previas · fecha · entregable]
- [Prototipos descartados · razón]

#### Qué decisión bloquea esta investigación

[Una frase declarativa: *"Definir si X entra a los pendientes del Q3 o se descarta"*. Si no se puede formular como decisión específica, el plan no está listo.]

### Objetivos

#### Pregunta principal

> [Pregunta formulada con la fórmula: **[Qué queremos hacer] + [Pregunta clave] + [De quién] + [Para qué]**]

#### Sub-preguntas

1. [Sub-pregunta 1]
2. [Sub-pregunta 2]
3. [Sub-pregunta 3]

#### Criterios de éxito de la investigación

- [Qué información cualitativa y cuantitativa debe producir]
- [Qué documentos o artefactos se entregan]
- [Qué decisiones específicas se desbloquean al cierre]

### Apuestas y observables

Cada apuesta se escribe antes de la prueba, con su observable y su umbral de decisión. Sin los tres, la investigación no puede dar un veredicto.

| Código | Apuesta | Observable principal | Umbral de pasa |
| --- | --- | --- | --- |
| A1 | [Decisión de diseño que asume algo no validado] | [Lo que el facilitador debe poder ver] | [Criterio cuantitativo o cualitativo específico] |
| A2 | [...] | [...] | [...] |
| A3 | [...] | [...] | [...] |

> **Veredicto global:** **Verde** → ≥[N] apuestas pasan → Construir. **Ámbar** → [N rango] apuestas pasan → Cambio acotado. **Rojo** → ≤[N] apuestas pasan → Descartar, regresar al espacio del problema.

Más detalle en [el lenguaje de las hipótesis](https://cuiki.github.io/de-cabeza-tripa-y-corazon/evidencia/anatomia-del-plan-de-investigacion/#el-lenguaje-de-las-hipotesis) y [el veredicto](https://cuiki.github.io/de-cabeza-tripa-y-corazon/evidencia/comunicacion/#veredicto-explicito).

> **Convención.** Cada apuesta se identifica con un **nombre corto** y un **código** (A1, A2, …). El código sirve para marcar notas y agrupar hallazgos. Al mencionarla, usa los dos: *"A1 · [nombre]"*.

### Metodología

#### Método primario

[Descripción del método principal con justificación. Ej: "Evaluación de concepto moderada vía Zoom porque permite pensar en voz alta + escenarios con guion + iteración de guion entre sesiones, y una prueba asíncrona no lo permitiría con N pequeña."]

- [ ] Entrevistas con expertos internos (administrador aliado, ejecutivos de cuenta, soporte senior)
- [ ] Entrevistas con usuarios (administradores, personal de plaza, miembros de la mesa directiva)
- [ ] Observación contextual (ir a un mercado, ver al personal hacer el recorrido de cobro)
- [ ] Pruebas de usabilidad (sobre prototipo o producto vivo)
- [ ] Encuesta post-sesión (validación cuantitativa de hallazgos)
- [ ] Versión chica abierta a un grupo chico (se apaga el [fecha])

#### Métodos complementarios (si aplica)

[Si el estudio combina métodos: cuáles, en qué orden, por qué.]

- [ ] Revisión documental (PRDs previos, Especificaciones de Iniciativa cerradas, Reportes de Impacto anteriores)
- [ ] Evaluación heurística contra principios de usabilidad
- [ ] Revisión de analítica (embudos, retención, eventos clave)
- [ ] Análisis competitivo
- [ ] Revisión de tickets Customer Success por categoría

#### Por qué no [método X descartado]

[Qué métodos se consideraron y por qué se descartaron. Así nadie lo vuelve a preguntar después.]

Para elegir, ver la [matriz](https://cuiki.github.io/de-cabeza-tripa-y-corazon/evidencia/metodos-disponibles/#matriz-de-decision-como-elegir-metodo) y el [catálogo de métodos](https://cuiki.github.io/de-cabeza-tripa-y-corazon/evidencia/metodos-disponibles/#catalogo-de-metodos).

### Perfiles y reclutamiento

#### Perfil de participante

| Dimensión | Criterio |
| --- | --- |
| Rol | [ej. Administrador titular / asistente / Personal de plaza / Comerciante / Mesa directiva] |
| Tamaño de operación | [Rango] |
| Antigüedad como cliente | [Rango. N/A si es prospecto] |
| Nivel de uso | [Activo / Medio / Bajo] |
| Otros criterios | [Específicos del estudio] |

#### Tamaño de muestra

- **N objetivo:** [número]
- **N mínimo viable:** [número]
- **Justificación:** [Razón del rango. Ej: "5 a 8 para llegar a saturación en cualitativo moderado"]

#### Mezcla cliente / prospecto

- [%] clientes existentes ([N]). Validan que encaje con el producto actual.
- [%] prospectos ([N]). Validan adopción y comunicación.

#### Cuotas adicionales

[Si hay cuotas por tamaño, geografía, etc., listarlas aquí. Mínimo 30% del cupo a perfiles de uso medio o bajo ([por qué](https://cuiki.github.io/de-cabeza-tripa-y-corazon/evidencia/anatomia-del-plan-de-investigacion/#reclutamiento)).]

#### Canales de reclutamiento

- [Canal 1 + esfuerzo esperado]
- [Canal 2 + esfuerzo esperado]
- [Plan B si N < umbral]

#### Incentivo

- **Monto:** [MXN/USD]
- **Forma:** [tarjeta de regalo / transferencia / crédito]
- **Condiciones:** [Sesión completada / parcial]

### Tareas y escenarios

[Si el método requiere prototipo o flujos específicos, listar las tareas/escenarios de alto nivel aquí. El guion y los prompts van en la [Ficha de Prueba](https://cuiki.github.io/de-cabeza-tripa-y-corazon/plantillas/ficha-de-prueba/).]

| Escenario | Apuesta(s) que activa | Duración estimada |
| --- | --- | --- |
| E1 [Nombre del escenario] | [A#] | [min] |
| E2 [...] | [...] | [...] |

### Logística

#### Calendario de alto nivel

| Día | Tipo | Hito principal |
| --- | --- | --- |
| D1 [fecha] | Preparación | [Hito] |
| D2 [fecha] | Preparación | [Hito] |
| D3 [fecha] | Preparación | Sesión piloto + guion v1.0 |
| D4 [fecha] | Ejecución | Sesión 1 a 2 |
| D[N] [fecha] | Análisis | Reporte final + entrega a la Especificación de Iniciativa |

#### Herramientas confirmadas

| Herramienta | Función | Costo |
| --- | --- | --- |
| [Zoom] | Sesiones moderadas | [Plan existente] |
| [Otter.ai] | Transcripción | [Gratis / Pro] |
| [Herramienta de documentación] | Wiki + plantillas | [Plan existente] |
| [Sheets] | Notas + análisis | $0 |

#### Roles

- **Facilitador:** [Nombre]
- **Observador silente:** [Nombre · sesiones que cubre]
- **Quien recluta:** [Nombre]
- **Analista:** [Nombre]

#### Consentimiento

[Documento de consentimiento que el participante firma antes de la sesión. Enlace a la plantilla. Si una IA transcribe o analiza, dice cuál y para qué.]

### Análisis y entregables

- **Estrategia de Análisis:** ver [Estrategia de Análisis](estrategia-de-analisis.md) · {nombre iniciativa} (anexo de este Plan).
- **Reporte de Hallazgos:** ver [Reporte de Hallazgos](reporte-de-hallazgos.md). Se anexa a la sub-página [D1 / D2 / D3 / D5] de la Especificación de Iniciativa.
- **Repositorio de evidencia:** [Enlace a carpeta con grabaciones, transcripciones, notas crudas]
- **Sesión de presentación:** [30 min · audiencia · fecha tentativa]

### Riesgos y mitigaciones

| Riesgo | Impacto | Probabilidad | Mitigación |
| --- | --- | --- | --- |
| Visto bueno se atrasa más de [N] días | Alto | [Media/Alta/Baja] | [Acción concreta] |
| Reclutamiento queda en N < [umbral] | Alto | [...] | [Acción concreta] |
| Sesgo del facilitador (si es autor del prototipo) | Medio | Alta | Observador silente en ≥[N] de [N] sesiones. [Análisis a ciegas](https://cuiki.github.io/de-cabeza-tripa-y-corazon/evidencia/analisis/#analisis-a-ciegas) en D[#]. Revisión cruzada con [par]. |
| El análisis lo hace un agente y nadie lo comprueba | Alto | [...] | Seguir tres hallazgos al azar hasta la cita original. Leer completas al menos dos transcripciones. |
| Prototipo falla técnicamente en sesión | Medio | Baja | Probar prototipo en piloto. URL de respaldo. Cambiar a preguntas verbales si falla. |

### Embudo de validación (si aplica)

Si el estudio es parte de una secuencia de fases (ej: evaluación de concepto → usabilidad post-UI), declarar aquí cómo se conectan:

| Fase | Pregunta | Compuerta para avanzar |
| --- | --- | --- |
| Fase 1 [este estudio] | [Pregunta principal] | Verde o Ámbar → avanzar a Fase 2. Rojo → descartar. |
| Fase 2 [siguiente estudio] | [Pregunta complementaria] | [Criterio para avanzar a construir / construcción] |

### Entregables y plazos

| Entregable | Responsable | Fecha | Audiencia |
| --- | --- | --- | --- |
| Plan de Investigación (este doc) | [Nombre] | [D1] | [Visto bueno: nombres] |
| Ficha de Prueba individual | [Nombre] | [D1] | [Visto bueno: nombres] |
| Guion final v1.0 | [Nombre] | [D3] | Equipo de investigación (interno) |
| Plantilla de notas | [Nombre] | [D3] | Observador (uso operativo) |
| Revisión a la mitad | [Nombre + Observador] | [D mitad] | [Involucrado] (información) |
| Repositorio de evidencia | [Nombre] | [D último de ejecución] | Equipo (consulta posterior) |
| Reporte de Hallazgos (anexo a Especificación de Iniciativa) | [Nombre] | [D último] | Equipo completo |
| Sesión de presentación (30 min) | [Nombre] | [Sem siguiente] | [Audiencia] |

### Cierre

Si durante la ejecución hay que ajustar el Plan, el cambio se anota al pie del documento. No se reescribe sin avisar, para que después se pueda auditar la decisión final.
