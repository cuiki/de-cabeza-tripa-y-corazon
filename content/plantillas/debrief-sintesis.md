# Repaso y síntesis rápida

*Plantilla de investigación (práctica del [Motor de Evidencia](#/evidencia)) · post-sesión*

## Cuándo se usa

El repaso es como sacar el pollo del horno. Si lo dejas adentro "para después", se seca. Lo que viste fresco se vuelve un recuerdo borroso, revuelto con las siguientes 4 sesiones.

| Campo | Valor |
| --- | --- |
| Fase del [Marco de Desarrollo](#/desarrollo) | D1 (después de cada entrevista exploratoria), D2 (después de cada prueba de usabilidad), D5 (después de cada entrevista después del lanzamiento). |
| Quién facilita | PD + tomador de notas (Data y Analítica o Customer Success). El repaso se hace juntos y en caliente. |
| Cuándo se llena | (1) Inmediatamente después de cada sesión, sin saltarlo. (2) Una vez completadas todas las sesiones, en una sesión de síntesis grupal. |
| Entregable esperado | Documento con hallazgos ya filtrados que alimenta: el resumen interno de investigación, la sub-página D1 de la [Especificación de Iniciativa](#/desarrollo/el-initiative-spec) (PRD), o el [Reporte de Impacto](#/plantillas/impact-report) (D5). |
| Regla | Si no haces el repaso en los primeros 30 minutos después de la sesión, las primeras impresiones se pierden y la síntesis se tarda mucho más. |

<!-- plantilla -->

## Paso 1 · Repaso (post-sesión)

_Llénalo en los 30 minutos después de cerrar con el participante, de preferencia en vivo con quien tomó notas. Si están en el mismo lugar, usen notas adhesivas._

| Campo | Valor |
| --- | --- |
| Iniciativa | [Nombre · ej. Validación de prototipo · Reserva de espacios comunes] |
| Versión | 1.0 (DD/MM/AAAA) |
| Participante | [Nombre · perfil · ej. Administrador con 8 meses en el producto, mercado de 35 puestos en Coyoacán, CDMX] |
| Facilita | [Nombre · rol] |
| Toma notas | [Nombre · rol] |
| Duración estimada | 45 a 60 min |
| Grabación | [enlace] |

### Tabla de impresiones rápidas

| Seguir haciendo esto | Hay preguntas | Arreglar esto |
| --- | --- | --- |
| ej. El bloqueo automático de fechas por mantenimiento. La administradora lo notó en 2 segundos y lo entendió sin explicación. | ej. ¿Por qué la administradora asume que "Apartar" es un botón del comerciante y no de ella? ¿Es problema de texto o de jerarquía visual? | ej. La fecha del calendario se muestra en formato US (mm/dd). La administradora se confundió dos veces. Cambiar a dd/mm. |
| ej. La sección de "Próximos apartados" en el tablero fue lo primero que miró. Hipótesis: el feed cronológico cumple su trabajo. | ej. La administradora tardó 40 segundos en encontrar dónde asignar el apartado a un comerciante específico. ¿Es problema del flujo o de la etiqueta? | ej. El estado "Pre-aprobado" no se entiende. Probar "Pendiente de pago" o "Apartado". |
| ... | ... | ... |
| ... | ... | ... |

### Lo más destacado

- **Frase textual memorable:** ej. _"Yo lo que necesito es ver de un jalón qué hay vencido y qué no, no andar buscándole."_
- **Reacción emocional clave:** [ej. La administradora frunció el ceño al ver el campo "Saldo del comerciante"; preguntó _"¿esto es lo que él me debe a mí o al mercado completo?"_]
- **Sorpresa del facilitador:** [algo que no esperabas y te hace replantear una hipótesis]

### Acciones inmediatas

- [ ] [Cosa concreta a ajustar antes de la siguiente sesión, si aplica]
- [ ] [Decisión de no seguir indagando un tema X porque ya está saturado]

## Paso 2 · Síntesis Rápida (después de todas las sesiones)

_Cuando terminen todas las sesiones, júntate con quien tomó notas y trabajen las cuatro secciones de abajo. No tarden más de 90 minutos. Más vale una síntesis a tiempo que una perfecta._

### Iniciativa cubierta

- **Nombre:** ej. Validación de Reserva de espacios comunes v2
- **Sesiones cubiertas:** [n] sesiones · [perfiles] · [DD/MM a DD/MM]

### Los 5 aprendizajes principales

_Algo que se repitió en al menos 3 sesiones. Lo que salió en una o dos se anota aparte, como observación aislada._

1. ej. Los administradores **no distinguen claramente entre "Espacios comunes" y "Zonas"**; usan los términos indistintamente. Riesgo: la futura unificación con el módulo de Actividades se va a romper conceptualmente si no resolvemos el etiquetado primero.
2. ej. El personal de mantenimiento **no abre apps en su celular durante el día**; usa WhatsApp. Cualquier flujo nuevo que dependa de que el personal entre a la app arranca en contra.
3. ej. La mesa directiva presiona al administrador **principalmente alrededor de tres temas:** cobro de cuotas, mantenimiento de instalaciones, y limpieza de pasillos. Cualquier función de visibilidad debe priorizar estos antes que otros.
4. ej. Cuando el administrador no encuentra algo en la app, no lo reporta: abre WhatsApp. La fricción se disfraza de "uso bajo del módulo X".
5. ej. La métrica que más mueve a los administradores emocionalmente es **cuántos comerciantes pagaron este mes**, incluso por encima de cuánto se recaudó en pesos.

### Frutos al alcance de la mano (cambios de corto plazo)

_Ajustes que se pueden hacer en el siguiente Sprint sin abrir una iniciativa nueva._

- ej. Cambiar la etiqueta "Pre-aprobada" → "Pendiente de pago" en el módulo de reservas.
- ej. Forzar el formato de fecha a dd/mm/aaaa en todo el producto.
- ej. Agregar globo de ayuda al campo "Saldo del comerciante" aclarando si es deuda al mercado o al administrador.

### Oportunidades de alto impacto

_Hallazgos que no se resuelven con un cambio cosmético y deberían ser una oportunidad en el próximo Mapeo de Oportunidades. Cada una lleva su hipótesis causal._

- ej. **Oportunidad: visibilidad operativa hacia la mesa directiva.** Los administradores están perdiendo credibilidad ante la mesa directiva por falta de evidencia trazable. **Hipótesis causal:** si damos a la mesa directiva una vista de actividades cumplidas (solo lectura) → reduce el cuestionamiento al administrador → reduce abandono de administradores frustrados → mueve la NSM de cuentas activas.
- ej. **Oportunidad: puente con WhatsApp para personal.** El personal no va a entrar a la app por convicción. Si no encontramos un puente desde WhatsApp (bot, número compartido), toda función dirigida al personal va a tener adopción baja. **Hipótesis causal:** si el personal puede operar sin abrir la app → adopción del módulo de Actividades sube → trazabilidad sube → confianza del administrador sube → retención sube.

### Los 5 próximos pasos

1. ej. PD: ajustar prototipo con los cambios de "fruto al alcance" antes del arranque del Sprint 2.
2. ej. PD + Data y Analítica: redactar la oportunidad de "visibilidad a la mesa directiva" como oportunidad candidata para el siguiente Mapeo de Oportunidades (semana de cierre 2 del Q2).
3. ej. Customer Success: revisar tickets de los últimos 90 días para ver si hay señal cuantitativa que respalde el aprendizaje #4.
4. ej. PD: programar 2 sesiones extra con miembros de la mesa directiva para validar el aprendizaje #3.
5. ej. EM: evaluar técnicamente la viabilidad del puente con WhatsApp para personal (aprendizaje #2). Es pregunta para un RFC futuro.

<!-- /plantilla -->

## Anexo · Consejos para hacer una buena síntesis

- **Cuenta cuántas veces se repitió.** En 1 sesión es anécdota y en 2 es una señal que hay que seguir. Con 3 o más ya es un hallazgo, y se vuelve aprendizaje cuando le agregas la interpretación y qué implica.
- **Escribe primero tus impresiones y después lee las del agente.** Si tienes una IA tomando notas, su resumen llega antes de que cierres la videollamada. Lo que se te quedó a ti se pierde si lo lees primero.
- **Separa lo que la persona dijo de lo que tú interpretas.** Cita textual ↔ tu lectura.
- **No mezcles las ganas de validar tu hipótesis con el dato.** Si la sesión la contradijo, escríbelo igual.
- **Cierra con acciones.** El involucrado lee dos cosas: los aprendizajes y los próximos pasos. No lo hagas buscar el "¿y entonces qué?".

Los entregables se entregan como resumen interno de investigación o se anexan a la sub-página D1 de la Especificación de Iniciativa. Las Oportunidades pasan a Data y Analítica antes del siguiente Mapeo de Oportunidades.
