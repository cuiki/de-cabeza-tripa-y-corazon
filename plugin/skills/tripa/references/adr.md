<!-- Copia de content/plantillas/adr.md. Se genera con herramientas/skills.js: los cambios van en el wiki. -->

# ADR

*Plantilla de Ingeniería · fase D3*

El ADR (Architecture Decision Record, o registro de decisión de arquitectura) guarda una decisión de arquitectura y su porqué, para que quien llegue después no tenga que adivinarlo. Eso incluye al agente que mañana va a proponer lo que hoy descartaste. Lo escribe EM y va en la sub-página D3 de la [Especificación de Iniciativa](initiative-spec.md).

## ¿Aplica?

Es obligatorio si se cumple al menos uno:

- [ ] Cambia el esquema de datos central
- [ ] Se adopta una tecnología nueva
- [ ] Cambia la arquitectura de comunicación entre servicios

Si ninguno se cumple, se marca "No aplica" en la Especificación de Iniciativa. El criterio completo está en [Protocolos de Memoria Técnica](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/desarrollo/protocolos-de-memoria-tecnica).

## [Título de la decisión]

| Campo | Valor |
| --- | --- |
| Fecha | [AAAA-MM-DD] |
| Decide (EM) | [Nombre] |
| Preparó el borrador | [Persona o agente] |
| Estado | [Propuesta / Aceptada / Reemplazada por otro ADR] |
| Vale hasta | [Fecha de revisión, o la condición que la haría cambiar] |

### Contexto

[Qué había que decidir y por qué era necesario decidirlo ahora.]

### Opciones consideradas

| Opción | A favor | En contra |
| --- | --- | --- |
| [Opción A] | [...] | [...] |
| [Opción B] | [...] | [...] |

### Decisión

[Qué se eligió y por qué. Di también qué se descartó y qué tendría que pasar para volver a considerarlo.]

### Consecuencias

[Qué facilita, qué dificulta y qué habrá que revisar más adelante.]
