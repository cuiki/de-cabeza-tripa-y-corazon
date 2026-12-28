# La Cadencia: Sprint + Cooldown

*Sección de [Marco de Desarrollo](#/desarrollo)*

Cada trimestre se divide en **3 ciclos mensuales**. Cada ciclo tiene dos etapas:

![Un trimestre tiene tres ciclos de tres semanas de Sprint y una de Cooldown. Discovery y Delivery corren en paralelo y todo el equipo tiene standup diario. El Opportunity Mapping del siguiente trimestre ocurre en el segundo Cooldown, y el checkpoint, al inicio del tercer ciclo.](assets/graficos/cadencia.svg)

| Etapa | Foco | Duración |
| --- | --- | --- |
| Sprint | Diseño, construcción y refinamiento de soluciones de producto | 3 semanas |
| Cooldown | Retrospectiva, auditoría, mantenimiento, deuda técnica y preparación del siguiente ciclo | 1 semana |

Este es el ritmo de las personas: cuándo deciden juntas, cuándo se concentran y cuándo revisan. Los agentes trabajan adentro de él. Uno puede terminar su parte un martes a medianoche, y la decisión de qué sigue espera a que alguien se despierte.

## El standup diario

Todos los días, a la misma hora y durante 15 minutos, se reúne el equipo de producto: PM, PD, EM, Data & Analytics y Customer Success. Si un día ya hay una reunión de toda la empresa, esa reunión ocupa su lugar.

Se ven tres cosas, en este orden:

1. **Votos en espera.** Qué está detenido, quién vota y para cuándo. Si alguien ya llegó a su límite, el equipo le ayuda a vaciarlo antes de abrir algo nuevo.
2. **Cambios de rumbo.** Lo que se aprendió ayer y mueve el plan.
3. **Choques.** Dos personas o dos agentes que están tocando lo mismo.

Lo que hizo cada quien, y cada agente, se lee antes en el registro. Así los 15 minutos alcanzan.

Si trabajas en solitario, son cinco minutos con tu lista de votos en espera.

## Lo que corre todo el ciclo

Hay dos cosas que se hacen cuando aparecen, sin esperar al Cooldown:

- **El plan de investigación.** Se escribe cuando aparece la duda, en cualquier semana. Un agente puede tener el borrador ese mismo día; PM y PD lo firman antes de reclutar.
- **La deuda chica.** Se paga en el momento si cabe en los límites que EM (la técnica) y PD (la de diseño) dejaron escritos en [La mesa](#/plantillas/la-mesa): qué partes se pueden tocar, de qué tamaño y con qué prueba. Lo que se sale de ahí espera al Cooldown.

## El Cooldown tiene dos carriles

En el Cooldown se trabaja, pero en otra cosa. Cada track tiene su foco:

- **Delivery Track (Engineering):** la deuda técnica que no cupo en el Sprint, bugs no críticos, investigación, mantenimiento de infraestructura y refactorización.
- **Discovery Track (PD, Data & Analytics, Customer Success):** investigación, insights, actualización de iniciativas y preparación del siguiente Sprint.

PM y Data & Analytics revisan el estado de las iniciativas activas y, si empieza un trimestre, preparan el Opportunity Mapping.

Por área queda así:

| Área / Rol | Foco |
| --- | --- |
| EM + Engineering | Deuda técnica, bugs no críticos, investigación, mantenimiento de infraestructura, refactorización y auditoría de lo que los agentes construyeron solos |
| PD | Revisión de deuda de diseño, actualización de componentes y de sus reglas, preparación de insumos visuales para próximas iniciativas, recolección de nueva evidencia y entrega de insights a Data & Analytics |
| Data & Analytics | Análisis de métricas del Sprint anterior, actualización del OST, preparación de insumos para el Opportunity Mapping |
| Customer Success | Consolidación de feedback de usuarios del Sprint anterior, entrega de insights a Data & Analytics y participación en las dos retrospectivas |
| PM | Revisión del estado de iniciativas activas, decisiones de qué sigue, se ajusta o se retira, y preparación del Opportunity Mapping si aplica al inicio de trimestre |

## Lo que se cierra en cada Cooldown

Con agentes trabajando, hay entregas que nadie vio durante el Sprint. Esta semana es para ponerse al día, y por eso no se abren votos nuevos:

![Un pizarrón con cuatro notas: auditen la muestra, vuélvanlo regla, decidan qué se queda y vacíen los votos. Las cuatro llevan al Cierre de ciclo.](assets/graficos/cierre-del-cooldown.svg)

1. **Auditen la muestra.** Quien tiene el voto de cada tema revisa lo suyo con la [guía de auditoría](#/guias/auditar-a-un-agente).
2. **Vuelvan regla lo que corrigieron dos veces.** Queda escrita donde el agente la lee.
3. **Decidan qué se queda y qué se va.** Todo lo que llegó a su fecha de revisión recibe un voto: sigue, se ajusta o se retira.
4. **Vacíen los votos en espera.** Si uno lleva todo el Sprint ahí, pregunten si todavía hace falta.

El resultado se escribe en el [Cierre de ciclo](#/plantillas/cierre-de-ciclo), que pone lo planeado junto a lo que pasó.

## La Retrospectiva del Cooldown

El Cooldown incluye dos retrospectivas, y las dos son obligatorias. Participa todo el equipo de producto: PM, PD, EM, Data & Analytics y Customer Success.

### Sesión 1: Retrospectiva de Proceso

Dura 60 minutos y la facilita el PM.

Se revisa cómo trabajó el equipo durante el Sprint: qué estorbó, qué funcionó y qué hay que ajustar del proceso.

Preguntas guía:

- ¿Qué funcionó bien en este Sprint que debemos repetir?
- ¿Qué generó fricción o nos frenó?
- ¿Qué trabajo esperó un voto, y cuánto?
- ¿Qué le corregimos a un agente más de una vez?
- ¿Hay algo del framework que no estamos aplicando bien?
- ¿Qué cambiaríamos para el siguiente Sprint?

> **Regla:** se habla de procesos y sistemas. Aquí no se evalúa a nadie.

### Sesión 2: Retrospectiva de Resultados

Dura 45 minutos y la facilita el PM.

Se revisa el avance de las iniciativas activas y el backlog del siguiente Sprint. Todos llegan con el borrador del [Cierre de ciclo](#/plantillas/cierre-de-ciclo) leído.

Agenda:

- Lo planeado y lo que pasó en cada iniciativa activa (¿en qué D está? ¿qué se movió y por qué?)
- ¿Qué entra al siguiente Sprint?
- ¿Hay ajustes al Opportunity Mapping vigente?
