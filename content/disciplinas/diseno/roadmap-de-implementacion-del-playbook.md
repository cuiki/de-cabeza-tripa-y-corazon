# Roadmap de implementación del playbook

*Sección de [Playbook: Diseño de Producto](#/disciplinas/diseno)*

## El primer trimestre

![Una línea con tres ciclos: arranque, ritmo y calibración. Cada uno dice qué pasa en el Sprint y qué en el Cooldown. Antes de empezar, todos leen el playbook y se validan principios, niveles, rúbricas y presupuesto.](assets/graficos/primer-trimestre.svg)

### Antes de empezar · último Cooldown del trimestre anterior

- PM, liderazgo y el coach externo, si lo hay, **leen el playbook completo**.
- **Sesión de 90 minutos** entre los tres: validar principios, niveles, rúbricas y presupuesto de tools, y elegir escenario (Mínimo, Recomendado o Completo).
- Se ajusta el playbook con esa retroalimentación. Queda una versión lista para arrancar.
- Se decide el PDP de cada diseñador, en documentos separados y confidenciales.
- El primer paso del [design system](#/disciplinas/diseno/agentic-design-system) entra como candidata al Opportunity Mapping. El PM decide si se prioriza frente a las demás del OST.

### Ciclo 1 · Arranque

#### Sprint (3 semanas)

- **Sesión de 60 minutos** para presentarle el playbook a todo el equipo (PM, PD, Data & Analytics, EM, Customer Success): principios, rúbricas, expectativas y relación con el Marco de Desarrollo.
- **Baseline de PD contra las rúbricas** de su nivel target: self-assessment, revisión del PM y calibración con el coach.
- **PDP del trimestre** con 2 a 3 focos concretos.
- Si PD trabaja con agentes, el equipo **llena [La mesa](#/plantillas/la-mesa)** y escoge una sola tarea de diseño para que un agente la haga solo.
- **Setup de las tools** del escenario aprobado (Figma Pro, Maze, Claude, Grok Build, etc.).
- **Arrancan los rituales internos** (1:1 PD ↔ PM, Design Journal, coaching quincenal), junto a las ceremonias que ya existen (standup, Design Reviews en D3, Kick-off, Product Jam).
- Si el design system entró al OST, PD y EM **arrancan su Initiative Spec** (D1 → D2).

#### Cooldown (1 semana)

- Primera **Retrospectiva de Proceso** con el playbook en marcha. PD lleva qué funcionó y qué estorbó.
- Primer **[Design Debt Review](#/guias/design-debt-review)**.
- Primera **[auditoría](#/guias/auditar-a-un-agente)** de lo que hizo el agente. Todo, sin muestra: apenas se están conociendo.
- **Evaluación cualitativa temprana** de PD contra las rúbricas (verde, amarillo o rojo en cada dimensión).

### Ciclo 2 · Ritmo

#### Sprint (3 semanas)

- PD completa su primer Sprint dentro del modelo: Design Spec para iniciativas en D2, Design Reviews en D3.
- Si el design system está en el OST, sigue su ciclo D1→D5.
- Los rituales internos ya están establecidos.

#### Cooldown (1 semana)

- Las dos retrospectivas del Marco de Desarrollo.
- Si un ritual no está funcionando, se modifica o se elimina.
- Si toca el **Opportunity Mapping del siguiente trimestre**, PD prepara evidencia y se la entrega a Data & Analytics antes de la sesión.

### Ciclo 3 · Calibración

#### Sprint (3 semanas)

- El trabajo sigue igual.
- Idealmente, la iniciativa del design system **cierra D4 y D5 con su Impact Report**.

#### Cooldown (1 semana), el último del trimestre

- **Evaluación formal contra rúbricas** (60 min): self-assessment de PD, revisión del PM y calibración con el coach.
- **Review de [métricas](#/disciplinas/diseno/metricas) de la función** (45 min), niveles 1 y 2.
- PM, liderazgo y coach hablan de las señales tempranas: *¿el playbook está funcionando? ¿los PDPs están dando frutos? ¿hay que cambiar algo de fondo?*
- Si hay cambios de fondo, sale una **nueva versión del playbook**.
- Se prepara el **PDP del siguiente trimestre**.

## Disparadores para crecer

El playbook crece cuando pasa algo que lo pide.

### Desarrollo del PD actual

| Disparador | Acción |
| --- | --- |
| PD muestra los comportamientos de su nivel target 2 trimestres seguidos | Promoción formal al siguiente nivel |
| PD no progresa en >50% de los focos de su PDP durante un trimestre | Conversación de fondo: ajustar el PDP, dar más soporte o intervenir |
| PD muestra nivel PD II de forma consistente en la dimensión Research & Evidence | Pasarle, de Data & Analytics, los tests de usabilidad async sin supervisión |
| PD muestra nivel Senior PD de forma consistente en la dimensión Research & Evidence | Pasarle, de Data & Analytics, el liderazgo de estudios cualitativos completos (entrevistas, síntesis, insights) |

### Crecimiento del equipo

| Disparador | Acción |
| --- | --- |
| Llega el 2º diseñador | Activar rituales de equipo: design critique semanal con peer review |
| Llega el 3er diseñador | Activar track manager o contratar un Design Manager externo |
| El PM gasta >30% de su tiempo en gestión de Diseño | Considerar un Design Manager dedicado o una promoción interna |
| El negocio aprueba crecer a 2+ productos | Reescribir el playbook para multi-producto |

### Infraestructura técnica

| Disparador | Acción |
| --- | --- |
| El DS supera 15 componentes en producción | Activar Chromatic (visual regression testing) en el stack |
| Aparece el primer drift visual que el auditor semántico no detectó | Activar Chromatic aunque no haya 15 componentes |

### Research y separación de roles

| Disparador | Acción |
| --- | --- |
| El research interno ya no alcanza para las decisiones del OST | Evaluar un UX Researcher dedicado |
| Una misma persona cubría PM y PD, y la función de Diseño ya es autónoma | Formalizar la separación: contratar un PM dedicado, o que esa persona suelte la parte de PM |

## La regla general

**Solo crecemos cuando hay una señal real de necesidad.** Así se evitan dos errores:

- **Construir de más.** Contratar un Design Manager antes del 3er diseñador cuesta dinero y genera reuniones sin producir valor.
- **Quedarse quietos.** Si los disparadores ya se cumplieron y nadie se mueve, llegan el burnout, los cuellos de botella y las renuncias.

Cada trimestre, en el último Cooldown, el PM revisa estas tablas con liderazgo y el coach. Si se cumplió un disparador, la acción se agenda sin más discusión. Si no, el playbook sigue como está.
