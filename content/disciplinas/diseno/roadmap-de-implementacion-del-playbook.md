# Plan de implementación del manual

*Sección del [manual de Diseño de Producto](#/disciplinas/diseno)*

## El primer trimestre

![Una línea con tres ciclos: arranque, ritmo y calibración. Cada uno dice qué pasa en el Sprint y qué en la semana de cierre. Antes de empezar, todos leen el manual y se validan principios, niveles, rúbricas y presupuesto.](assets/graficos/primer-trimestre.svg)

### Antes de empezar · última semana de cierre del trimestre anterior

- PM, liderazgo y el mentor externo, si lo hay, **leen el manual completo**.
- **Sesión de 90 minutos** entre los tres: validar principios, niveles, rúbricas y presupuesto de herramientas, y elegir escenario (Mínimo, Recomendado o Completo).
- Se ajusta el manual con esa retroalimentación. Queda una versión lista para arrancar.
- Se decide el PDP de cada diseñador, en documentos separados y confidenciales.
- El primer paso del [sistema de diseño](#/sistema-de-diseno:en-que-caso-estas), según el caso en que estén, entra como iniciativa candidata al Mapeo de Oportunidades. El PM decide si se prioriza frente a las demás del OST.

### Ciclo 1 · Arranque

#### Sprint (3 semanas)

- **Sesión de 60 minutos** para presentarle el manual a todo el equipo (PM, PD, Data y Analítica, EM, Customer Success): principios, rúbricas, expectativas y relación con el Marco de Desarrollo.
- **Línea base de PD contra las rúbricas** de su nivel meta: autoevaluación, revisión del PM y calibración con el mentor.
- **PDP del trimestre** con 2 a 3 focos concretos.
- Si PD trabaja con agentes, el equipo **llena [La mesa](#/plantillas/la-mesa)** y escoge una sola tarea de diseño para que un agente la haga solo.
- **Configuración de las herramientas** del escenario aprobado (Figma Pro, Maze, Claude, Grok Build, etc.).
- **Arrancan los rituales internos** (1:1 PD ↔ PM, diario de diseño, acompañamiento quincenal), junto a las ceremonias que ya existen (junta diaria, revisiones de diseño en D3, arranque, Taller de Producto).
- Si el sistema de diseño entró al OST, PD y EM **arrancan su Especificación de Iniciativa** (D1 → D2).

#### Semana de cierre (1 semana)

- Primera **Retrospectiva de Proceso** con el manual en marcha. PD lleva qué funcionó y qué estorbó.
- Primera **[Revisión de Deuda de Diseño](#/guias/design-debt-review)**.
- Primera **[auditoría](#/guias/auditar-a-un-agente)** de lo que hizo el agente. Todo, sin muestra: apenas se están conociendo.
- **Evaluación cualitativa temprana** de PD contra las rúbricas (verde, amarillo o rojo en cada dimensión).

### Ciclo 2 · Ritmo

#### Sprint (3 semanas)

- PD completa su primer Sprint dentro del modelo: Especificación de Diseño para iniciativas en D2, revisiones de diseño en D3.
- Si el sistema de diseño está en el OST, sigue su ciclo D1→D5.
- Los rituales internos ya están establecidos.

#### Semana de cierre (1 semana)

- Las dos retrospectivas del Marco de Desarrollo.
- Si un ritual no está funcionando, se modifica o se elimina.
- Si toca el **Mapeo de Oportunidades del siguiente trimestre**, PD prepara evidencia y se la entrega a Data y Analítica antes de la sesión.

### Ciclo 3 · Calibración

#### Sprint (3 semanas)

- El trabajo sigue igual.
- Idealmente, la iniciativa del sistema de diseño **cierra D4 y D5 con su Reporte de Impacto**.

#### Semana de cierre (1 semana), la última del trimestre

- **Evaluación formal contra rúbricas** (60 min): autoevaluación de PD, revisión del PM y calibración con el mentor.
- **Revisión de [métricas](#/disciplinas/diseno/metricas) de la función** (45 min), niveles 1 y 2.
- PM, liderazgo y mentor hablan de las señales tempranas: *¿el manual está funcionando? ¿los PDP están dando frutos? ¿hay que cambiar algo de fondo?*
- Si hay cambios de fondo, sale una **nueva versión del manual**.
- Se prepara el **PDP del siguiente trimestre**.

## Disparadores para crecer

El manual crece cuando pasa algo que lo pide.

### Desarrollo del PD actual

| Disparador | Acción |
| --- | --- |
| PD muestra los comportamientos de su nivel meta 2 trimestres seguidos | Promoción formal al siguiente nivel |
| PD no progresa en >50% de los focos de su PDP durante un trimestre | Conversación de fondo: ajustar el PDP, dar más soporte o intervenir |
| PD muestra nivel PD II de forma consistente en la dimensión Investigación y Evidencia | Pasarle, de Data y Analítica, las pruebas de usabilidad asíncronas sin supervisión |
| PD muestra nivel Senior PD de forma consistente en la dimensión Investigación y Evidencia | Pasarle, de Data y Analítica, el liderazgo de estudios cualitativos completos (entrevistas, síntesis, aprendizajes) |

### Crecimiento del equipo

| Disparador | Acción |
| --- | --- |
| Llega el 2º diseñador | Activar rituales de equipo: crítica de diseño semanal con revisión entre colegas |
| Llega el 3er diseñador | Activar carril de liderazgo o contratar un Design Manager externo |
| El PM gasta >30% de su tiempo en gestión de Diseño | Considerar un Design Manager dedicado o una promoción interna |
| El negocio aprueba crecer a 2+ productos | Reescribir el manual para varios productos |

### Infraestructura técnica

| Disparador | Acción |
| --- | --- |
| El sistema de diseño supera 15 componentes en producción | Activar Chromatic (pruebas de regresión visual) en las herramientas |
| Aparece el primer desvío visual que el auditor semántico no detectó | Activar Chromatic aunque no haya 15 componentes |

### Investigación y separación de roles

| Disparador | Acción |
| --- | --- |
| La investigación interna ya no alcanza para las decisiones del OST | Evaluar un investigador de UX dedicado |
| Una misma persona cubría PM y PD, y la función de Diseño ya es autónoma | Formalizar la separación: contratar un PM dedicado, o que esa persona suelte la parte de PM |

## La regla general

**Solo crecemos cuando hay una señal real de necesidad.** Así se evitan dos errores:

- **Construir de más.** Contratar un Design Manager antes del 3er diseñador cuesta dinero y genera reuniones sin producir valor.
- **Quedarse quietos.** Si los disparadores ya se cumplieron y nadie se mueve, llegan el agotamiento, los cuellos de botella y las renuncias.

Cada trimestre, en la última semana de cierre, el PM revisa estas tablas con liderazgo y el mentor. Si se cumplió un disparador, la acción se agenda sin más discusión. Si no, el manual sigue como está.
