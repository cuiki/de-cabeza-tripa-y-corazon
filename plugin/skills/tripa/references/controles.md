<!-- Copia de content/desarrollo/el-ciclo-de-las-5ds.md, content/desarrollo/mecanismos-de-validacion-y-control.md, content/desarrollo/la-cadencia-sprint-cooldown.md. Se genera con herramientas/skills.js: los cambios van en el wiki. -->

# Fases, controles y cadencia

## El Ciclo de las 5Ds

Cada iniciativa de Producto pasa por cinco hitos de validación. Los otros [tipos de iniciativa](iniciativas.md) los siguen si el equipo lo decide. Las 5Ds le dicen al equipo en qué etapa del pensamiento está, y dentro de cada D hay fases operativas que dicen qué hacer.

| D | Fase | Foco operativo | Fases internas | Entregable |
| --- | --- | --- | --- | --- |
| D1 | Descubrir | Identificar el problema con evidencia objetiva | Aprobación de la iniciativa, casi siempre en el Mapeo de Oportunidades → Exploración del negocio | Iniciativa aprobada + sub-página D1 de la Especificación de Iniciativa completada (JTBD, evidencia, hipótesis, hipótesis causal) |
| D2 | Diseñar | Definir cómo abordar el problema, validar apuestas y producir la solución | Resumen de Diseño → Investigación → Especificación de Diseño → Arranque (*kick-off*) | Resumen de Diseño + Reporte de Hallazgos + RFC + Especificación de Diseño aprobados en el arranque (en un D2 ligero, RFC + Especificación de Diseño) |
| D3 | Desarrollar | Construir minimizando costo y riesgo técnico | Planeación de la construcción → Primera versión → Taller de Producto → Ciclo de desarrollo | Software en el ambiente de pruebas que pasa las dos revisiones de diseño |
| D4 | Desplegar | Lanzamiento por pasos, con preparación total | [Lista de Lanzamiento](release-checklist.md) → Grupo chico → Salida al mercado | Función en producción + Lista de Lanzamiento completada + materiales publicados + fecha de revisión |
| D5 | Demostrar | Evaluar el valor real y recolectar aprendizajes | Medir y aprender → Reporte de Impacto → Voto de cierre | [Reporte de Impacto](impact-report.md) y una decisión: sigue, se ajusta o se retira |

*Gráfico: Las cinco fases en orden: Descubrir, Diseñar, Desarrollar, Desplegar y Demostrar. Lo que se aprende al final regresa al principio.*

### Las 5Ds son el orden de las decisiones

El trabajo de dos fases se puede traslapar. Mientras la investigación de D2 está en marcha, un agente puede ir probando si la idea es viable técnicamente, y otro puede preparar los eventos de medición. Si el veredicto sale en contra, esos borradores se tiran y costaron poco.

Las decisiones sí llevan orden: primero qué problema se atiende, luego qué apuestas se prueban, después qué se construye, a quién se le abre y al final si se queda. Cada una tiene su [control](https://cuiki.github.io/de-cabeza-tripa-y-corazon/desarrollo/validacion-y-control/) y alguien que la toma.

Tu equipo puede cambiar cuántas fases hay y cómo se llaman. El orden de esas cinco decisiones es parte de [lo que no cambia](https://cuiki.github.io/de-cabeza-tripa-y-corazon/lo-que-no-cambia/).

Qué hace un agente y qué hace una persona en cada fase está en [Personas y agentes](reglas.md).

## Mecanismos de Validación y Control

*Sección de [Marco de Desarrollo](https://cuiki.github.io/de-cabeza-tripa-y-corazon/desarrollo/)*

Entre una D y la siguiente hay un control: el momento en que alguien pone su nombre. Si no se cumple, la iniciativa no avanza.

El control detiene los compromisos: ocupar al equipo, prometerle algo a un usuario, abrirlo a todos. Explorar, prototipar para entender y adelantar borradores se puede hacer en cualquier momento, y con agentes sale barato.

*Gráfico: Un camino de D1 a D5 con una pluma entre fase y fase. De D1 a D2 se pide el PRD aprobado. De D2 a D3, el arranque. De D3 a D4, dos revisiones de diseño. De D4 a D5, datos de uso. Al final, el voto de cierre de PM. Abajo, cómo pasan las rutas cortas: D2 ligero, Lanzar para aprender y Directo.*

- **Control D1 → D2:** no se compromete una solución sin evidencia. La intuición sola no alcanza para gastar recursos de diseño e ingeniería. Un prototipo para entender el problema sí se vale antes de este control, si nadie lo trata como el diseño aprobado.
- **Control D2 → D3:** no se construye para producción sin haber pasado el arranque, que requiere que los cuatro artefactos de D2 estén publicados: Resumen de Diseño (con apuestas aprobadas), Reporte de Hallazgos (de la investigación que validó las apuestas), RFC y Especificación de Diseño. Los borradores se pueden escribir al mismo tiempo. Las aprobaciones van en orden: el Resumen aprobado dispara la investigación, el Reporte publicado dispara la Especificación definitiva, y la Especificación y el RFC se aprueban en el arranque.
    - **D2 ligero:** el arranque requiere solo dos artefactos, el RFC y la Especificación de Diseño. No hay Resumen ni Reporte de Hallazgos porque no hay apuestas que validar.
    - **Lanzar para aprender:** el control es que PM apruebe el plan del experimento, con su grupo, su umbral y su fecha de cierre.
    - **Directo:** no pasa por este control. Se revisa contra su regla y se audita una muestra. Las cuatro rutas están en [La Bifurcación](https://cuiki.github.io/de-cabeza-tripa-y-corazon/desarrollo/la-bifurcacion/).
- **Control D3 → D4 (revisión de diseño doble):**
    - **Punto de control 1, en el Taller de Producto:** con la primera versión que se puede usar, PD y el equipo ven lo que ninguna regla alcanza a revisar. Las desviaciones se corrigen antes de continuar.
    - **Punto de control 2, al cierre de D3:** es la compuerta de salida. Si el diseño no está respetado, la función no entra a despliegue.
    - **Entre los dos, revisión continua:** un agente compara cada cambio contra la Especificación de Diseño y las reglas escritas del sistema de diseño, y deja la lista de desviaciones. PD llega a los puntos de control con esa lista.
- **Control D4 → D5:** lanzar no cierra el proyecto. Está "Terminada" cuando se resuelve el JTBD y los datos lo confirman en Demostrar.
- **Voto de cierre, en D5:** con el [Reporte de Impacto](impact-report.md) enfrente, PM decide si lo que se lanzó **sigue, se ajusta o se retira**, y pone la siguiente fecha de revisión.

### Revisión Cruzada (Asincrónica)

Antes de formalizar una solución, EM y PD revisan la propuesta del otro de forma asincrónica. El diseño tiene que ser viable técnicamente, y la solución técnica tiene que respetar los estándares de usabilidad.

Un agente puede hacer la primera pasada: qué promete la Especificación que el RFC no contempla, qué estado de pantalla no tiene dato que lo alimente, dónde se contradicen. EM y PD contestan esa lista, y a la junta llega solo lo que no pudieron resolver.

### Arranque (D2 → D3)

Es una sesión para decidir. Apártenle 90 minutos, con todo leído de antes y las contradicciones de la revisión cruzada ya contestadas. Si la iniciativa es grande y pide el día completo, se vale.

PM presenta el contexto del PRD, PD las apuestas del Resumen y el veredicto del Reporte de Hallazgos, EM el RFC con la propuesta técnica, y PD cierra con la Especificación de Diseño: la solución final y los flujos de usuario. Ingeniería calcula el esfuerzo y define el plan de desarrollo. En un D2 ligero, PD presenta directo la Especificación de Diseño.

Antes de terminar, el equipo escribe lo que un agente va a necesitar para trabajar sin ellos: qué puede hacer solo, qué lleva voto y de quién.

**Entregable:** Especificación de Iniciativa actualizada + tablero de Ingeniería con todas las acciones definidas.

*Ejemplo: El equipo se reúne para el arranque del módulo de presupuestos. PM recuerda el problema del PRD. PD presenta las apuestas del Resumen de Diseño y el veredicto del Reporte: tres apuestas pasaron, una cambió. EM presenta el RFC con el modelo de datos. PD muestra la Especificación de Diseño con la solución final. El equipo estima 2 Sprints y crea las tareas en la herramienta de gestión. La iniciativa queda lista para entrar a D3.*

### Taller de Producto (punto de control 1 de D3)

Es la sesión donde el equipo usa la primera versión que funciona. Se hace en cuanto hay algo que se pueda abrir, de preferencia en la primera semana del Sprint y a más tardar a la mitad. Van PD, PM y EM con quienes construyen, y Customer Success si puede.

Cada quien intenta completar la tarea principal como si fuera el usuario, con datos parecidos a los reales. PD conduce: anota dónde se atoran, qué se siente raro y qué no estaba en la Especificación. Todavía es barato cambiar, y por eso se hace temprano.

**Entregable:** Plan de lanzamiento confirmado y cualquier ajuste de alcance documentado antes de seguir con el *ciclo de desarrollo*.

*Ejemplo: En la primera semana del Sprint ya hay un módulo de presupuestos que abre y guarda. El equipo captura el presupuesto de un mercado de prueba. Al editarlo se dan cuenta de que falta un dato que el RFC no contemplaba. PM acepta el cambio de alcance, EM ajusta el RFC y PD corrige el flujo. Queda anotado el mismo día y el desarrollo sigue.*

### Abrir por pasos (D4)

Un lanzamiento se abre poco a poco. Cada paso le llega a más gente, y por eso pide más:

*Gráfico: Tres círculos que crecen. Primero el equipo, en el ambiente de pruebas, y lo abre EM o un agente. Luego un grupo chico que aceptó probar, y lo abre EM. Al final todos, y lo abre PM con las confirmaciones de EM y Data y Analítica.*

| Paso | A quién le llega | Quién lo abre | Antes de seguir |
| --- | --- | --- | --- |
| 1 | Al equipo, en el ambiente de pruebas | EM, o un agente | La sección técnica de la [Lista de Lanzamiento](release-checklist.md) está completa |
| 2 | A un grupo chico que aceptó probar | EM. Un agente, si se puede deshacer hoy y no toca dinero, datos personales ni algo legal | Lo usaron de verdad, no hay errores graves y el regreso se probó |
| 3 | A todos | PM, con las confirmaciones de EM y Data y Analítica | Tiene responsable y fecha de revisión |

Cuánto se espera en cada paso depende de lo que puede salir mal. Los tiempos de referencia están en la Lista de Lanzamiento.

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
- **La deuda chica.** Se paga en el momento si cabe en los límites que EM (la técnica) y PD (la de diseño) dejaron escritos en [La mesa](https://cuiki.github.io/de-cabeza-tripa-y-corazon/la-mesa/): qué partes se pueden tocar, de qué tamaño y con qué prueba. Pertenece a la [iniciativa](iniciativas.md) de Deuda y mantenimiento, que se aprueba una vez por trimestre con esos límites. Lo que se sale de ahí espera a la semana de cierre.

## Lo que se cierra en cada semana de cierre

Con agentes trabajando, hay entregas que nadie vio durante el Sprint. Esta semana es para ponerse al día, y por eso no se abren votos nuevos:

*Gráfico: Un pizarrón con cuatro notas: auditen la muestra, vuélvanlo regla, decidan qué se queda y vacíen los votos. Las cuatro llevan al Cierre de ciclo.*

1. **Auditen la muestra.** Quien tiene el voto de cada tema revisa lo suyo con la [guía de auditoría](https://cuiki.github.io/de-cabeza-tripa-y-corazon/guias/auditar-a-un-agente/).
2. **Vuelvan regla lo que corrigieron dos veces.** Queda escrita donde el agente la lee.
3. **Decidan qué se queda y qué se va.** Todo lo que llegó a su fecha de revisión recibe un voto: sigue, se ajusta o se retira.
4. **Vacíen los votos en espera.** Si uno lleva todo el Sprint ahí, pregunten si todavía hace falta.

El resultado se escribe en el [Cierre de ciclo](cierre-de-ciclo.md), que pone lo planeado junto a lo que pasó.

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

Se revisa el avance de las iniciativas activas y los pendientes (*backlog*) del siguiente Sprint. Todos llegan con el borrador del [Cierre de ciclo](cierre-de-ciclo.md) leído.

Agenda:

- Lo planeado y lo que pasó en cada iniciativa activa (¿en qué D está? ¿qué se movió y por qué?)
- ¿Qué entra al siguiente Sprint?
- ¿Hay ajustes al Mapeo de Oportunidades vigente?
