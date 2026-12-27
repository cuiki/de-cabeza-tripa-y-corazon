<!-- Copia de content/plantillas/product-design-spec.md. Se genera con herramientas/skills.js: los cambios van en el wiki. -->

# Product Design Spec

*Plantilla de Diseño · fase D2*

Cierra la fase D2 y es lo que recibe Ingeniería, sean personas o agentes. Se escribe después del [Reporte de Hallazgos](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/plantillas/reporte-de-hallazgos), solo con las apuestas que pasaron. Lo escribe PD; EM aporta el [RFC](rfc.md).

## [Nombre y versión de la iniciativa]

| Campo | Valor |
| --- | --- |
| Autor (diseño) | [PD · Nombre] |
| Preparó el borrador | [Persona o agente] |
| Autor (técnico, RFC) | [EM · Nombre] |
| Sign-off | PM (R/A) · Data & Analytics (R) · EM (R) |
| Fecha | [Mes Año] |
| Versión | [1.0] |
| Estado | [Draft · Aprobado en Kick-off] |
| Basado en | PRD · sub-página D1 · Brief · sub-página D2 · [Reporte de Hallazgos](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/plantillas/reporte-de-hallazgos) |
| Audiencia | Ingeniería, QA, Diseño |
| Sub-página | [Initiative Spec](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/desarrollo/el-initiative-spec) · D2 (cierre) |

### 1 · Resumen ejecutivo

[1 párrafo. Qué se construye, para qué problema, qué apuestas del Brief quedaron validadas y entran como decisiones firmes aquí.]

### 2 · Apuestas validadas

[Tabla compacta. Cada apuesta del Brief con su veredicto del Reporte y cómo se manifiesta en esta solución. Aquí solo se citan; la justificación está en el Brief.]

| Apuesta del Brief | Veredicto | Cómo se manifiesta aquí |
| --- | --- | --- |
| A1 · [nombre corto] | [Pasa · Pasa con ajuste · Pivot] | [Manifestación concreta en la solución] |
| A2 · [...] | [...] | [...] |
| A3 · [...] | [...] | [...] |

> Las apuestas con veredicto "No pasa" no aparecen aquí, porque reabrieron el Brief.

### 3 · Modelo de entidades

[Entidades, atributos, relaciones. Diagrama si ayuda.]

#### Entidad 1: [Nombre]

[Descripción. Atributos clave.]

| Atributo | Tipo | Descripción |
| --- | --- | --- |
| [atributo 1] | string/enum/boolean | [descripción] |
| [atributo 2] | [...] | [...] |

#### Entidad 2: [Nombre]

[...]

#### Relaciones entre entidades

[Diagrama o descripción narrativa.]

### 4 · Máquina de estados

[Si la entidad principal tiene estados que cambian a lo largo de su vida, modelarlos aquí. Si no aplica, eliminar la sección.]

#### Estados posibles

| Estado | Descripción | Quién puede transicionar |
| --- | --- | --- |
| [Estado 1] | [...] | [Actor] |
| [Estado 2] | [...] | [Actor] |

#### Transiciones permitidas

[Diagrama o lista narrativa. Ej: "Borrador → Programada (administrador). Programada → En ejecución (staff)."]

### 5 · Flujos por actor

[Flujos finales por cada actor. Wireframes o enlace a Figma.]

#### Actor 1: [Nombre]

[Pasos del flujo principal.]

1. [Paso 1]
2. [Paso 2]
3. [Paso 3]

[Enlace a Figma · Frame específico]

#### Actor 2: [Nombre]

[...]

### 6 · Reglas de comportamiento

[Reglas de validación, precondiciones, postcondiciones, casos de borde.]

- [Regla 1]
- [Regla 2]
- [Regla 3]

### 7 · Estados de UI obligatorios

[Loading, empty, error, success por cada pantalla principal.]

| Pantalla | Loading | Empty | Error | Success |
| --- | --- | --- | --- | --- |
| [Pantalla 1] | [Descripción] | [Descripción] | [Descripción] | [Descripción] |
| [Pantalla 2] | [...] | [...] | [...] | [...] |

### 8 · Responsive y accesibilidad

| Aspecto | Especificación |
| --- | --- |
| Breakpoints | [Mobile · Tablet · Desktop · cuáles aplican] |
| Navegación por teclado | [Validada · sí/no · qué se valida] |
| Contraste | [WCAG AA · AAA · cuál cumple] |
| Jerarquía semántica | [Heading levels, landmarks] |

### 9 · Motion y microinteracciones

[Solo si la solución depende de motion para funcionar. Si no aplica, eliminar.]

### 10 · Anatomía de componentes

[Componentes nuevos o modificados del Design System. Tokens. Si todo es componentes existentes, sección corta diciéndolo.]

| Componente | Estado | Tokens involucrados |
| --- | --- | --- |
| [Componente 1] | [Existente · Modificado · Nuevo] | [Tokens] |
| [Componente 2] | [...] | [...] |

### 11 · Copy final

[Strings de UI, mensajes de error, mensajes vacíos, confirmaciones.]

| Contexto | String |
| --- | --- |
| [Botón principal] | "[Texto]" |
| [Error de validación] | "[Texto]" |
| [Empty state] | "[Texto]" |

### 12 · Edge cases

[Qué pasa cuando algo falla, condiciones no esperadas, acciones no previstas del usuario.]

| Caso | Comportamiento esperado |
| --- | --- |
| [Edge case 1] | [Acción] |
| [Edge case 2] | [Acción] |

### 13 · Métricas de instrumentación

[Qué eventos se trackean para validar en D5 que el diseño funciona. Se conectan con las métricas del PRD. Hazlo con ayuda de Data & Analytics.]

| Evento | Cuándo dispara | Métrica que alimenta |
| --- | --- | --- |
| `[event_name]` | [Trigger] | [Métrica del PRD] |
| `[event_name]` | [...] | [...] |

### 14 · Decisiones técnicas (RFC · EM)

[Endpoints, modelo de datos, dependencias, riesgos de implementación. Esta sección la escribe EM.]

### 15 · Reglas para la revisión continua

[Lo que un agente va a comparar contra cada cambio mientras se construye. Escribe solo lo que se puede contestar con sí o no. Lo demás se ve en los Design Reviews.]

| Regla | Qué es correcto | Qué cuenta como excepción |
| --- | --- | --- |
| [Botón principal] | [Uno por pantalla] | [En el cobro del día se repite al final] |
| [Texto de error] | [Dice qué pasó y qué hacer] | [Ninguna] |
| [...] | [...] | [...] |

**Lo que ninguna regla alcanza a revisar y PD quiere ver en persona:** [lista]

### 16 · Definition of Done de este Spec

[Se marca al cierre, antes del Kick-off.]

- [ ] Apuestas validadas referenciadas con veredicto del Reporte
- [ ] Modelo de entidades documentado
- [ ] Máquina de estados (si aplica) modelada
- [ ] Flujos por actor descritos con enlace a Figma
- [ ] Reglas de comportamiento y edge cases listados
- [ ] Estados de UI obligatorios definidos por pantalla
- [ ] Responsive y accesibilidad especificados
- [ ] Componentes y tokens listados (DS o deuda documentada)
- [ ] Copy final escrito
- [ ] Métricas de instrumentación definidas y conectadas al PRD
- [ ] Reglas para la revisión continua escritas
- [ ] RFC (sección técnica) escrito por EM
- [ ] Sign-off: PM (R/A) · Data & Analytics (R) · EM (R)

### Changelog

- v1.0 · [Fecha] · Versión inicial.

### Notas de uso del Spec

Estas cosas no van en el Spec, porque ya están en otro documento:

- Por qué se eligió esta solución: Brief (apuestas) y Reporte de Hallazgos.
- Hipótesis de valor, principios de diseño y tensiones abiertas: Brief.
- Problema, JTBD y contexto de negocio: PRD.
- Metodología de research: [Plan de Investigación](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/plantillas/plan-de-investigacion) ([Motor de Evidencia](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/evidencia)).

En el Spec todas las decisiones están cerradas. Lo que siga abierto al cierre de D2 es deuda del Brief.
