# Mecanismos de Validación y Control

*Sección de [Marco de Desarrollo](#/desarrollo)*

Entre una D y la siguiente hay un control: el momento en que alguien pone su nombre. Si no se cumple, la iniciativa no avanza.

El control detiene los compromisos: ocupar al equipo, prometerle algo a un usuario, abrirlo a todos. Explorar, prototipar para entender y adelantar borradores se puede hacer en cualquier momento, y con agentes sale barato.

![Un camino de D1 a D5 con una pluma entre fase y fase. De D1 a D2 se pide el PRD aprobado. De D2 a D3, el arranque. De D3 a D4, dos revisiones de diseño. De D4 a D5, datos de uso. Al final, el voto de cierre de PM. Abajo, cómo pasan las rutas cortas: D2 ligero, Lanzar para aprender y Directo.](assets/graficos/controles.svg)

- **Control D1 → D2:** no se compromete una solución sin evidencia. La intuición sola no alcanza para gastar recursos de diseño e ingeniería. Un prototipo para entender el problema sí se vale antes de este control, si nadie lo trata como el diseño aprobado.
- **Control D2 → D3:** no se construye para producción sin haber pasado el arranque, que requiere que los cuatro artefactos de D2 estén publicados: Resumen de Diseño (con apuestas aprobadas), Reporte de Hallazgos (de la investigación que validó las apuestas), RFC y Especificación de Diseño. Los borradores se pueden escribir al mismo tiempo. Las aprobaciones van en orden: el Resumen aprobado dispara la investigación, el Reporte publicado dispara la Especificación definitiva, y la Especificación y el RFC se aprueban en el arranque.
    - **D2 ligero:** el arranque requiere solo dos artefactos, el RFC y la Especificación de Diseño. No hay Resumen ni Reporte de Hallazgos porque no hay apuestas que validar.
    - **Lanzar para aprender:** el control es que PM apruebe el plan del experimento, con su grupo, su umbral y su fecha de cierre.
    - **Directo:** no pasa por este control. Se revisa contra su regla y se audita una muestra. Las cuatro rutas están en [La Bifurcación](#/desarrollo/la-bifurcacion-discovery-vs-delivery).
- **Control D3 → D4 (revisión de diseño doble):**
    - **Punto de control 1, en el Taller de Producto:** con la primera versión que se puede usar, PD y el equipo ven lo que ninguna regla alcanza a revisar. Las desviaciones se corrigen antes de continuar.
    - **Punto de control 2, al cierre de D3:** es la compuerta de salida. Si el diseño no está respetado, la función no entra a despliegue.
    - **Entre los dos, revisión continua:** un agente compara cada cambio contra la Especificación de Diseño y las reglas escritas del sistema de diseño, y deja la lista de desviaciones. PD llega a los puntos de control con esa lista.
- **Control D4 → D5:** lanzar no cierra el proyecto. Está "Terminada" cuando se resuelve el JTBD y los datos lo confirman en Demostrar.
- **Voto de cierre, en D5:** con el [Reporte de Impacto](#/plantillas/impact-report) enfrente, PM decide si lo que se lanzó **sigue, se ajusta o se retira**, y pone la siguiente fecha de revisión.

## Revisión Cruzada (Asincrónica)

Antes de formalizar una solución, EM y PD revisan la propuesta del otro de forma asincrónica. El diseño tiene que ser viable técnicamente, y la solución técnica tiene que respetar los estándares de usabilidad.

Un agente puede hacer la primera pasada: qué promete la Especificación que el RFC no contempla, qué estado de pantalla no tiene dato que lo alimente, dónde se contradicen. EM y PD contestan esa lista, y a la junta llega solo lo que no pudieron resolver.

## Arranque (D2 → D3)

Es una sesión para decidir. Apártenle 90 minutos, con todo leído de antes y las contradicciones de la revisión cruzada ya contestadas. Si la iniciativa es grande y pide el día completo, se vale.

PM presenta el contexto del PRD, PD las apuestas del Resumen y el veredicto del Reporte de Hallazgos, EM el RFC con la propuesta técnica, y PD cierra con la Especificación de Diseño: la solución final y los flujos de usuario. Ingeniería calcula el esfuerzo y define el plan de desarrollo. En un D2 ligero, PD presenta directo la Especificación de Diseño.

Antes de terminar, el equipo escribe lo que un agente va a necesitar para trabajar sin ellos: qué puede hacer solo, qué lleva voto y de quién.

**Entregable:** Especificación de Iniciativa actualizada + tablero de Ingeniería con todas las acciones definidas.

*Ejemplo: El equipo se reúne para el arranque del módulo de presupuestos. PM recuerda el problema del PRD. PD presenta las apuestas del Resumen de Diseño y el veredicto del Reporte: tres apuestas pasaron, una cambió. EM presenta el RFC con el modelo de datos. PD muestra la Especificación de Diseño con la solución final. El equipo estima 2 Sprints y crea las tareas en la herramienta de gestión. La iniciativa queda lista para entrar a D3.*

## Taller de Producto (punto de control 1 de D3)

Es la sesión donde el equipo usa la primera versión que funciona. Se hace en cuanto hay algo que se pueda abrir, de preferencia en la primera semana del Sprint y a más tardar a la mitad. Van PD, PM y EM con quienes construyen, y Customer Success si puede.

Cada quien intenta completar la tarea principal como si fuera el usuario, con datos parecidos a los reales. PD conduce: anota dónde se atoran, qué se siente raro y qué no estaba en la Especificación. Todavía es barato cambiar, y por eso se hace temprano.

**Entregable:** Plan de lanzamiento confirmado y cualquier ajuste de alcance documentado antes de seguir con el *ciclo de desarrollo*.

*Ejemplo: En la primera semana del Sprint ya hay un módulo de presupuestos que abre y guarda. El equipo captura el presupuesto de un mercado de prueba. Al editarlo se dan cuenta de que falta un dato que el RFC no contemplaba. PM acepta el cambio de alcance, EM ajusta el RFC y PD corrige el flujo. Queda anotado el mismo día y el desarrollo sigue.*

## Abrir por pasos (D4)

Un lanzamiento se abre poco a poco. Cada paso le llega a más gente, y por eso pide más:

![Tres círculos que crecen. Primero el equipo, en el ambiente de pruebas, y lo abre EM o un agente. Luego un grupo chico que aceptó probar, y lo abre EM. Al final todos, y lo abre PM con las confirmaciones de EM y Data y Analítica.](assets/graficos/abrir-por-pasos.svg)

| Paso | A quién le llega | Quién lo abre | Antes de seguir |
| --- | --- | --- | --- |
| 1 | Al equipo, en el ambiente de pruebas | EM, o un agente | La sección técnica de la [Lista de Lanzamiento](#/plantillas/release-checklist) está completa |
| 2 | A un grupo chico que aceptó probar | EM. Un agente, si se puede deshacer hoy y no toca dinero, datos personales ni algo legal | Lo usaron de verdad, no hay errores graves y el regreso se probó |
| 3 | A todos | PM, con las confirmaciones de EM y Data y Analítica | Tiene responsable y fecha de revisión |

Cuánto se espera en cada paso depende de lo que puede salir mal. Los tiempos de referencia están en la Lista de Lanzamiento.
