# Cómo llevar un Design Debt Review

*Guía de proceso del repositorio [Plantillas, Guías y Craft](#/plantillas) · disciplina Diseño · transversal*

## Cuándo

- **Frecuencia:** mensual, en la última semana del ciclo (Cooldown).
- **Duración:** 60 a 90 min.
- **Quién convoca:** PD (Lead).

## Qué llega aquí

Lo que no se pagó en el momento. La deuda chica se arregla durante el Sprint, si cabe en los límites que PD dejó escritos en [La mesa](#/plantillas/la-mesa): por ejemplo, cambiar un color escrito a mano por el del sistema. Un agente puede hacerlo solo y dejar su línea en la bitácora.

A esta sesión llega lo que toca varias pantallas, lo que cambia cómo se usa algo y lo que nadie sabe todavía cómo resolver.

## Quién

- PD (todos, si hay equipo de diseño)
- EM (un representante; la deuda de diseño suele tocar tech debt)
- PM / Liderazgo (no asisten; se les manda el output)

## Procedimiento

| Bloque | Tiempo | Actividad |
| --- | --- | --- |
| 1. Inventario actualizado | 15 min | Revisar el backlog de Design Debt en la herramienta de gestión. PD lleva ítems nuevos detectados durante el ciclo y lo que la revisión continua encontró más de una vez. |
| 2. Clasificación | 20 min | Cada ítem se clasifica por impacto (alto/medio/bajo) y esfuerzo (alto/medio/bajo). Matriz simple en Sheets o Miro. |
| 3. Priorización | 15 min | Top 3 a 5 ítems para el siguiente Cooldown según matriz: alto impacto + bajo esfuerzo primero (quick wins). Alto impacto + alto esfuerzo solo si PM lo aprueba. |
| 4. Asignación | 10 min | Cada ítem priorizado tiene owner y deadline (siguiente Cooldown). |
| 5. Reglas | 5 min | Lo que apareció dos veces se escribe como regla del design system, para que se revise solo. |
| 6. Cierre | 5 min | Output: lista de Design Debt acordada para el siguiente Cooldown, publicada en wiki de Diseño. |

## Criterios de priorización

| Criterio | Peso |
| --- | --- |
| Frecuencia: cuántos usuarios se topan con la deuda al día o a la semana | Alto |
| Severidad: ¿bloquea?, ¿confunde?, ¿solo desagrada? | Alto |
| Cascada: ¿otras decisiones de diseño heredan el problema? | Medio |
| Visibilidad externa: ¿lo ven prospects en demos?, ¿clientes en producción? | Medio |
| Esfuerzo: costo del fix en horas de PD y Eng | Se toma en cuenta |

## Anti-patrones a evitar

- **Acumular sin priorizar.** El backlog crece solo. Sin review mensual, nadie lo ve.
- **Atender solo lo nuevo.** La deuda vieja es la que más arrastra. No se descarta por antigua.
- **Atacar todo el backlog en un Cooldown.** La capacidad es limitada. De 3 a 5 ítems es realista.

## Output

- Lista priorizada para el siguiente Cooldown (3 a 5 ítems con owner y deadline).
- Backlog actualizado de Design Debt en la herramienta de gestión.
- Resumen al equipo (mensaje en canal de Diseño).
