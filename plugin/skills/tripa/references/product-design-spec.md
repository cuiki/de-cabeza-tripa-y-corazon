<!-- Copia de content/plantillas/product-design-spec.md. Se genera con herramientas/skills.js: los cambios van en el wiki. -->

# Especificación de Diseño

*Plantilla de Diseño · fase D2*

Cierra la fase D2 y es lo que recibe Ingeniería, sean personas o agentes. Se escribe después del [Reporte de Hallazgos](https://cuiki.github.io/de-cabeza-tripa-y-corazon/plantillas/reporte-de-hallazgos/), solo con las apuestas que pasaron. La escribe PD; EM aporta el [RFC](rfc.md).

## [Nombre y versión de la iniciativa]

| Campo | Valor |
| --- | --- |
| Autor (diseño) | [PD · Nombre] |
| Preparó el borrador | [Persona o agente] |
| Autor (técnico, RFC) | [EM · Nombre] |
| Visto bueno | PM (R/A) · Data y Analítica (R) · EM (R) |
| Fecha | [Mes Año] |
| Versión | [1.0] |
| Estado | [Borrador · Aprobado en el arranque] |
| Basado en | PRD · sub-página D1 · Resumen · sub-página D2 · [Reporte de Hallazgos](https://cuiki.github.io/de-cabeza-tripa-y-corazon/plantillas/reporte-de-hallazgos/) |
| Audiencia | Ingeniería, QA, Diseño |
| Sub-página | [Especificación de Iniciativa](https://cuiki.github.io/de-cabeza-tripa-y-corazon/desarrollo/la-especificacion-de-iniciativa/) · D2 (cierre) |

### Resumen ejecutivo

[1 párrafo. Qué se construye, para qué problema, qué apuestas del Resumen quedaron validadas y entran aquí como decisiones ya tomadas.]

### Apuestas validadas

[Tabla compacta. Cada apuesta del Resumen con su veredicto del Reporte y cómo se manifiesta en esta solución. Aquí solo se citan; la justificación está en el Resumen.]

| Apuesta del Resumen | Veredicto | Cómo se manifiesta aquí |
| --- | --- | --- |
| A1 · [nombre corto] | [Pasa · Pasa con ajuste · Cambiar] | [Manifestación concreta en la solución] |
| A2 · [...] | [...] | [...] |
| A3 · [...] | [...] | [...] |

> Las apuestas con veredicto "No pasa" no aparecen aquí, porque reabrieron el Resumen.

### Modelo de entidades

[Entidades, atributos, relaciones. Diagrama si ayuda.]

#### Entidad 1: [Nombre]

[Descripción. Atributos clave.]

| Atributo | Tipo | Descripción |
| --- | --- | --- |
| [atributo 1] | texto / lista / sí o no | [descripción] |
| [atributo 2] | [...] | [...] |

#### Entidad 2: [Nombre]

[...]

#### Relaciones entre entidades

[Diagrama o descripción narrativa.]

### Máquina de estados

[Si la entidad principal tiene estados que cambian a lo largo de su vida, modelarlos aquí. Si no aplica, eliminar la sección.]

#### Estados posibles

| Estado | Descripción | Quién puede cambiarlo |
| --- | --- | --- |
| [Estado 1] | [...] | [Actor] |
| [Estado 2] | [...] | [Actor] |

#### Transiciones permitidas

[Diagrama o lista narrativa. Ej: "Borrador → Programada (administrador). Programada → En ejecución (personal)."]

### Flujos por actor

[Flujos finales por cada actor. Bocetos o enlace a Figma.]

#### Actor 1: [Nombre]

[Pasos del flujo principal.]

1. [Paso 1]
2. [Paso 2]
3. [Paso 3]

[Enlace a Figma · Pantalla específica]

#### Actor 2: [Nombre]

[...]

### Reglas de comportamiento

[Reglas de validación, precondiciones, postcondiciones, casos de borde.]

- [Regla 1]
- [Regla 2]
- [Regla 3]

### Estados de UI obligatorios

[Carga, vacío, error, éxito por cada pantalla principal.]

| Pantalla | Carga | Vacío | Error | Éxito |
| --- | --- | --- | --- | --- |
| [Pantalla 1] | [Descripción] | [Descripción] | [Descripción] | [Descripción] |
| [Pantalla 2] | [...] | [...] | [...] | [...] |

### Pantallas y accesibilidad

| Aspecto | Especificación |
| --- | --- |
| Pantallas | [Celular · Tableta · Computadora · cuáles aplican] |
| Navegación por teclado | [Validada · sí/no · qué se valida] |
| Contraste | [WCAG AA · AAA · cuál cumple] |
| Jerarquía semántica | [Niveles de título, regiones de la página] |

### Movimiento y microinteracciones

[Solo si la solución depende de movimiento para funcionar. Si no aplica, eliminar.]

### Anatomía de componentes

[Componentes nuevos o modificados del sistema de diseño. Tokens. Si todo es componentes existentes, sección corta diciéndolo.]

| Componente | Estado | Tokens involucrados |
| --- | --- | --- |
| [Componente 1] | [Existente · Modificado · Nuevo] | [Tokens] |
| [Componente 2] | [...] | [...] |

### Textos finales

[Textos de la interfaz, mensajes de error, mensajes vacíos, confirmaciones.]

| Contexto | Texto |
| --- | --- |
| [Botón principal] | "[Texto]" |
| [Error de validación] | "[Texto]" |
| [Estados vacíos] | "[Texto]" |

### Casos límite

[Qué pasa cuando algo falla, condiciones no esperadas, acciones no previstas del usuario.]

| Caso | Comportamiento esperado |
| --- | --- |
| [Caso límite 1] | [Acción] |
| [Caso límite 2] | [Acción] |

### Métricas de instrumentación

[Qué eventos se registran para validar en D5 que el diseño funciona. Se conectan con las métricas del PRD. Hazlo con ayuda de Data y Analítica.]

| Evento | Cuándo dispara | Métrica que alimenta |
| --- | --- | --- |
| `[event_name]` | [Qué lo dispara] | [Métrica del PRD] |
| `[event_name]` | [...] | [...] |

### Decisiones técnicas (RFC · EM)

[Endpoints, modelo de datos, dependencias, riesgos de implementación. Esta sección la escribe EM.]

### Reglas para la revisión continua

[Lo que un agente va a comparar contra cada cambio mientras se construye. Escribe solo lo que se puede contestar con sí o no. Lo demás se ve en las revisiones de diseño.]

| Regla | Qué es correcto | Qué cuenta como excepción |
| --- | --- | --- |
| [Botón principal] | [Uno por pantalla] | [En el cobro del día se repite al final] |
| [Texto de error] | [Dice qué pasó y qué hacer] | [Ninguna] |
| [...] | [...] | [...] |

**Lo que ninguna regla alcanza a revisar y PD quiere ver en persona:** [lista]

### Definición de terminado de esta Especificación

[Se marca al cierre, antes del arranque.]

- [ ] Apuestas validadas referenciadas con veredicto del Reporte
- [ ] Modelo de entidades documentado
- [ ] Máquina de estados (si aplica) modelada
- [ ] Flujos por actor descritos con enlace a Figma
- [ ] Reglas de comportamiento y casos límite listados
- [ ] Estados de UI obligatorios definidos por pantalla
- [ ] Pantallas y accesibilidad especificadas
- [ ] Componentes y tokens listados (DS o deuda documentada)
- [ ] Textos finales escritos
- [ ] Métricas de instrumentación definidas y conectadas al PRD
- [ ] Reglas para la revisión continua escritas
- [ ] RFC (sección técnica) escrito por EM
- [ ] Visto bueno: PM (R/A) · Data y Analítica (R) · EM (R)

### Changelog

- v1.0 · [Fecha] · Versión inicial.

### Notas de uso de la Especificación

Estas cosas no van en la Especificación, porque ya están en otro documento:

- Por qué se eligió esta solución: Resumen (apuestas) y Reporte de Hallazgos.
- Hipótesis de valor, principios de diseño y tensiones abiertas: Resumen.
- Problema, JTBD y contexto de negocio: PRD.
- Metodología de investigación: [Plan de Investigación](https://cuiki.github.io/de-cabeza-tripa-y-corazon/plantillas/plan-de-investigacion/) ([Motor de Evidencia](https://cuiki.github.io/de-cabeza-tripa-y-corazon/evidencia/)).

En la Especificación todas las decisiones están cerradas. Lo que siga abierto al cierre de D2 es deuda del Resumen.
