# La cadencia: Sprint y semana de cierre

*Sección de [Marco de Desarrollo](#/desarrollo)*

Este es el ritmo que propone el sistema. Si tu equipo trabaja con otro, como Shape Up o Scrum, en [Lo que no cambia](#/lo-que-no-cambia:las-cinco-decisiones-en-su-ritmo) está cómo se acomodan las mismas decisiones.

Cada trimestre se divide en **3 ciclos mensuales**. Cada ciclo tiene dos etapas:

![Un trimestre tiene tres ciclos de tres semanas de Sprint y una de cierre. Exploración y construcción corren en paralelo y todo el equipo tiene junta diaria. El Mapeo de Oportunidades del siguiente trimestre ocurre en la segunda semana de cierre, y el punto de control, al inicio del tercer ciclo.](assets/graficos/cadencia.svg)

| Etapa | Foco | Duración |
| --- | --- | --- |
| Sprint | Diseño, construcción y refinamiento de soluciones de producto | 3 semanas |
| Semana de cierre (*cooldown*) | Retrospectiva, auditoría, mantenimiento, deuda técnica y preparación del siguiente ciclo | 1 semana |

La cadencia es para las personas: cuándo deciden juntas, cuándo se concentran y cuándo revisan. Los agentes trabajan adentro de ella. Uno puede terminar su parte un martes a medianoche, y la decisión de qué sigue espera a que alguien se despierte.

## La junta diaria

La junta diaria (*standup*) es todos los días, a la misma hora, y dura 15 minutos. Va el equipo de producto: PM, PD, EM, Data y Analítica y Customer Success. Si un día ya hay una reunión de toda la empresa, esa reunión ocupa su lugar.

Se ven tres cosas, en este orden:

1. **Votos en espera.** Qué está detenido, quién vota y para cuándo. Si alguien ya llegó a su límite, el equipo le ayuda a vaciarlo antes de abrir algo nuevo.
2. **Cambios de rumbo.** Lo que se aprendió ayer y mueve el plan.
3. **Choques.** Dos personas o dos agentes que están tocando lo mismo.

Lo que hizo cada quien, y cada agente, se lee antes en el registro. Así los 15 minutos alcanzan.

Si trabajas en solitario, son cinco minutos con tu lista de votos en espera.

## Lo que corre todo el ciclo

Hay dos cosas que se hacen cuando aparecen, sin esperar a la semana de cierre:

- **El plan de investigación.** Se escribe cuando aparece la duda, en cualquier semana. Un agente puede tener el borrador ese mismo día; PM y PD lo aprueban antes de reclutar.
- **La deuda chica.** Se paga en el momento si cabe en los límites que EM (la técnica) y PD (la de diseño) dejaron escritos en [La mesa](#/plantillas/la-mesa): qué partes se pueden tocar, de qué tamaño y con qué prueba. Pertenece a la [iniciativa](#/desarrollo/iniciativas:deuda-y-mantenimiento) de Deuda y mantenimiento, que se aprueba una vez por trimestre con esos límites. Lo que se sale de ahí espera a la semana de cierre.

## La semana de cierre tiene dos carriles

En la semana de cierre se trabaja, pero en otra cosa. Cada carril tiene su foco:

- **Carril de construcción (Ingeniería):** la deuda técnica que no cupo en el Sprint, errores no críticos, investigación, mantenimiento de infraestructura y refactorización.
- **Carril de exploración (PD, Data y Analítica, Customer Success):** investigación, aprendizajes, actualización de iniciativas y preparación del siguiente Sprint.

PM y Data y Analítica revisan el estado de las iniciativas activas y, si empieza un trimestre, preparan el Mapeo de Oportunidades.

Por área queda así:

| Área / Rol | Foco |
| --- | --- |
| EM + Ingeniería | Deuda técnica, errores no críticos, investigación, mantenimiento de infraestructura, refactorización y auditoría de lo que los agentes construyeron solos |
| PD | Revisión de deuda de diseño, actualización de componentes y de sus reglas, preparación de insumos visuales para próximas iniciativas, recolección de nueva evidencia y entrega de aprendizajes a Data y Analítica |
| Data y Analítica | Análisis de métricas del Sprint anterior, actualización del OST, preparación de insumos para el Mapeo de Oportunidades |
| Customer Success | Consolidación de comentarios de usuarios del Sprint anterior, entrega de aprendizajes a Data y Analítica y participación en las dos retrospectivas |
| PM | Revisión del estado de iniciativas activas, decisiones de qué sigue, se ajusta o se retira, y preparación del Mapeo de Oportunidades si aplica al inicio de trimestre |

## Lo que se cierra en cada semana de cierre

Con agentes trabajando, hay entregas que nadie vio durante el Sprint. Esta semana es para ponerse al día, y por eso no se abren votos nuevos:

![Un pizarrón con cuatro notas: auditen la muestra, vuélvanlo regla, decidan qué se queda y vacíen los votos. Las cuatro llevan al Cierre de ciclo.](assets/graficos/cierre-del-cooldown.svg)

1. **Auditen la muestra.** Quien tiene el voto de cada tema revisa lo suyo con la [guía de auditoría](#/guias/auditar-a-un-agente).
2. **Vuelvan regla lo que corrigieron dos veces.** Queda escrita donde el agente la lee.
3. **Decidan qué se queda y qué se va.** Todo lo que llegó a su fecha de revisión recibe un voto: sigue, se ajusta o se retira.
4. **Vacíen los votos en espera.** Si uno lleva todo el Sprint ahí, pregunten si todavía hace falta.

El resultado se escribe en el [Cierre de ciclo](#/plantillas/cierre-de-ciclo), que pone lo planeado junto a lo que pasó.

## La Retrospectiva de la semana de cierre

La semana de cierre incluye dos retrospectivas, y las dos son obligatorias. Participa todo el equipo de producto: PM, PD, EM, Data y Analítica y Customer Success.

### Sesión 1: Retrospectiva de Proceso

Dura 60 minutos y la facilita el PM.

Se revisa cómo trabajó el equipo durante el Sprint: qué estorbó, qué funcionó y qué hay que ajustar del proceso.

Preguntas guía:

- ¿Qué funcionó bien en este Sprint que debemos repetir?
- ¿Qué generó fricción o nos frenó?
- ¿Qué trabajo esperó un voto, y cuánto?
- ¿Qué le corregimos a un agente más de una vez?
- ¿Hay algo del sistema que no estamos aplicando bien?
- ¿Qué cambiaríamos para el siguiente Sprint?

> **Regla:** se habla de procesos y sistemas. Aquí no se evalúa a nadie.

### Sesión 2: Retrospectiva de Resultados

Dura 45 minutos y la facilita el PM.

Se revisa el avance de las iniciativas activas y los pendientes (*backlog*) del siguiente Sprint. Todos llegan con el borrador del [Cierre de ciclo](#/plantillas/cierre-de-ciclo) leído.

Agenda:

- Lo planeado y lo que pasó en cada iniciativa activa (¿en qué D está? ¿qué se movió y por qué?)
- ¿Qué entra al siguiente Sprint?
- ¿Hay ajustes al Mapeo de Oportunidades vigente?
