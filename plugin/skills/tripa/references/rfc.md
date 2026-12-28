<!-- Copia de content/plantillas/rfc.md. Se genera con herramientas/skills.js: los cambios van en el wiki. -->

# RFC

*Plantilla de Ingeniería · fase D2*

El RFC (Request for Comments, o petición de comentarios) es la **propuesta técnica** de la iniciativa. Traduce los requerimientos de producto y de diseño a una solución que se puede construir. Lo escribe EM, va en la sub-página D2 de la [Especificación de Iniciativa](initiative-spec.md) y se aprueba en el arranque. Un agente puede preparar el borrador y también probar si la idea funciona antes de proponerla.

> **Regla:** el RFC no redefine el alcance. Si aparece una capacidad que no está en el [PRD](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/plantillas/prd), EM informa y PM decide.

| Campo | Valor |
| --- | --- |
| Responsable (EM) | [Nombre] |
| Preparó el borrador | [Persona o agente] |
| Estado | [Borrador / En revisión / Aprobado en el arranque] |
| Basado en | [PRD] · [Especificación de Diseño] |

## Alcance

**Objetivo:** [qué se va a construir, en una oración.]

| ID del PRD | Requerimiento | Implicación técnica |
| --- | --- | --- |
| [RF1] | [Copiado del PRD] | [Qué exige del sistema] |
| [RN1] | [...] | [...] |
| [UX1] | [...] | [...] |

## Arquitectura

| Servicio | Nuevo o modificado | Cambio |
| --- | --- | --- |
| [Servicio] | [Nuevo / Modificado] | [Qué cambia] |

## Modelo de datos

[Tablas, campos, migraciones e índices. Si no hay cambios, dilo.]

## Endpoints y servicios

| Endpoint o servicio | Acción | Descripción |
| --- | --- | --- |
| [Ruta] | [Crear / Modificar / Retirar] | [Qué expone o consume] |

**Dependencias externas:** [lista o "Ninguna".]

## Frontend

| Vista o componente | Acción | Descripción |
| --- | --- | --- |
| [Vista] | [Crear / Modificar / Reutilizar] | [Qué cambia] |

## Requerimientos no funcionales

| Aspecto | Requerimiento |
| --- | --- |
| Desempeño | [Umbral medible] |
| Escalabilidad | [Carga esperada] |
| Seguridad | [Datos sensibles, permisos] |
| Observabilidad | [Registros, métricas, alertas y eventos] |

## Riesgos técnicos y mitigaciones

| # | Riesgo | Severidad | Mitigación |
| --- | --- | --- | --- |
| R1 | [Riesgo] | [Alta / Media / Baja] | [Mitigación] |

## Estrategia de despliegue

| Etapa | Acción | Criterio para avanzar |
| --- | --- | --- |
| [Etapa] | [Qué se despliega y a quién] | [Qué debe cumplirse] |

**Marcha atrás:** [cómo se revierte, quién lo hace y en cuánto tiempo.]

**Lo que no se puede deshacer:** [migraciones, borrados, mensajes enviados, cobros. Si hay algo aquí, el lanzamiento es de Datos Críticos.]

## Estimación de esfuerzo

_En días de personas. Lo que trabaja un agente no se cuenta; revisarlo, sí._

| Pieza | Decidir y construir | Revisar y probar | Total |
| --- | --- | --- | --- |
| [Pieza] | [Días] | [Días] | [Días] |

**Sostenerlo después:** [horas de personas al mes en mantenimiento y soporte.]

**Qué puede construir un agente solo:** [piezas que se pueden deshacer, con la prueba contra la que se revisan.]

## Pendientes

| # | Pendiente | Estado | Responsable |
| --- | --- | --- | --- |
| P1 | [Qué falta decidir] | [Abierto / Resuelto] | [Nombre] |

_Los pendientes que cambien la solución se cierran antes del arranque._
