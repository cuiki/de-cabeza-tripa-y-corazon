# Glosario Operativo

*Sección de [Marco de Desarrollo](#/desarrollo)*

Al equipo de producto le llega de todo: errores, ideas, solicitudes, iniciativas. Clasificarlo bien es la primera defensa contra el alcance que crece solo y las prioridades falsas.

## Métrica Norte (NSM)

El indicador principal del negocio. Mide el valor que el producto entrega al mercado de forma sostenida. Es un **indicador rezagado**: confirma el resultado acumulado de todo el embudo a lo largo del tiempo. Producto no puede atribuirse su movimiento, porque depende de muchos factores del embudo.

La definen Liderazgo y PM al inicio de cada año, y ningún área puede redefinirla. En los ejemplos de este sistema, la NSM es el **número de cuentas activas**.

## Resultado

El comportamiento específico y medible del usuario que el equipo de Producto se compromete a cambiar durante un trimestre. Es un **indicador adelantado**: si se mueve en la dirección correcta, predice que la NSM mejorará.

Un resultado válido cumple los tres criterios siguientes:

1. El producto puede causarlo directamente, sin requerir que Customer Success o Marketing intervengan para que el comportamiento ocurra;
2. Tiene una hipótesis causal documentada que conecta el resultado con la NSM;
3. Tiene una línea base real y una meta concreta con fecha.

Es fácil confundirlo con lo que el equipo construye (eso es un entregable) o con la NSM.

**Fórmula de referencia:** *"Aumentar / Reducir [comportamiento observable del administrador] de [línea base actual] a [meta] para [fecha]."* Úsala como guía.

Los ejemplos y la prueba diagnóstica completa están en el [Árbol de Oportunidades](#/plantillas/opportunity-solution-tree).

## Entregable

Lo que el equipo construye o entrega: una función, un flujo, una pantalla, una campaña. Construir algo no garantiza que cambie el comportamiento del usuario.

> **Señal de alerta:** Si el equipo define su éxito por haber lanzado algo ("lanzamos el módulo de pagos"), está midiendo entregables. El éxito real se mide por el cambio de comportamiento que ese entregable produjo.

## Indicador adelantado

Métrica que predice un resultado futuro. Cambia antes de que el resultado ocurra, lo que permite al equipo ajustar el rumbo a tiempo. El resultado del trimestre siempre debe ser un indicador adelantado.

## Indicador rezagado

Métrica que confirma un resultado que ya ocurrió. Sirve para validar, pero llega tarde para decidir. La NSM es un indicador rezagado.

## Hipótesis causal

El argumento que conecta una Oportunidad con el resultado y el resultado con la NSM. Sigue el formato:

*"Creemos que [problema del usuario] impide [comportamiento que el resultado busca mover] porque [evidencia concreta]. Si resolvemos este problema, [comportamiento] mejorará, lo que moverá el resultado del trimestre."*

Toda Oportunidad en el OST debe tener su hipótesis causal documentada. Sin ella, la Oportunidad no puede entrar al árbol del trimestre.

## Momento ajá

El momento específico en el que un usuario experimenta por primera vez el valor real de la plataforma. Ejemplo: un administrador de mercado que completa su configuración inicial y genera su primer reporte de cobro de cuotas. Se relaciona con mayor retención a 90 días.

## Error

Comportamiento del sistema que difiere de lo que el PRD o el RFC especificaron como correcto. 

- **Quién lo reporta:** Cualquier persona del equipo o usuario
- **Quién lo valida:** EM confirma si es un error real o comportamiento esperado
- **Cómo entra al proceso:** Directo a los pendientes técnicos (*backlog*) de Ingeniería, dentro de la iniciativa en curso o de la de Deuda y mantenimiento. No espera al Mapeo de Oportunidades.

*Ejemplo: "Al generar el reporte de cobro de cuotas, los totales no coinciden con la suma de los adeudos individuales." El RFC especificó que los totales deben ser la suma exacta de los registros. Esto es un error.*

*Contraejemplo: "El botón de exportar debería estar más visible." El diseño aprobado no especificó la posición del botón como criterio de aceptación. Esto es una solicitud.*

## Iniciativa

Trabajo al que alguien con voto le dijo que sí, y del que después van a querer saber si valió la pena. Todo lo que hace el equipo pertenece a una. Hay cuatro tipos: Producto, Infraestructura, Deuda y mantenimiento, y Apoyo a otras áreas.

- **Quién la propone:** Cualquier persona del equipo, o un agente
- **Quién la aprueba:** Quien vota el resultado, la prioridad y el alcance en [La mesa](#/plantillas/la-mesa). Casi siempre es PM
- **Cómo entra al proceso:** Cuando esa persona dice que sí, en el Mapeo de Oportunidades o a medio camino

Qué es cada tipo, sus subtipos y qué trae ese sí está en [Iniciativas](#/desarrollo/iniciativas).

*Ejemplo: "Customer Success ha recibido cinco solicitudes distintas de administradores que quieren exportar el reporte de cobro de cuotas a PDF para presentarlo a su mesa directiva. Tenemos los tickets que lo respaldan." Hay evidencia, hay un JTBD claro. Esto puede ser una iniciativa de Producto. Sin evidencia ni conexión con el resultado del trimestre, sería una solicitud.*

## Solicitud

Una solicitud de usuario o de cualquier área que todavía no tiene evidencia suficiente para ser una iniciativa. Se toma como señal.

- **Quién la recibe:** Cualquier área o canal público de comentarios (ej. un portal donde los usuarios ven el plan del producto)
- **Dónde va:** A los pendientes de exploración, disponible para el siguiente Mapeo de Oportunidades
- **Cómo entra al proceso:** Solo entra al plan si quien vota la prioridad decide atenderla con base en evidencia acumulada, casi siempre en el Mapeo de Oportunidades

*Ejemplo: "Un administrador pidió que el menú lateral tenga un color diferente." No hay evidencia de que esto afecte a más usuarios ni mueva la Métrica Norte. Va a los pendientes de exploración.*

**Regla de clasificación:** Si no se puede responder *"¿qué problema del administrador resuelve esto, cuántos usuarios lo tienen, y cómo conecta con el resultado del trimestre?"* con evidencia concreta, es una solicitud.

> **Señal de alerta:** Cuando alguien lleva una solicitud directamente a Diseño de Producto o Ingeniería sin pasar por este proceso de clasificación, es la [señal de alerta 12](#/desarrollo/red-flags).

## Voto

La decisión que toma una persona con su nombre. En la matriz RACI es la A. Un voto completo dice en qué se apoya, a qué compromete y a quién afecta. Se explica en [Personas y agentes](#/personas-y-agentes).

## Agente

Una IA que recibe un objetivo, hace varios pasos por su cuenta y entrega un resultado. Trabaja para una persona del equipo, que responde por lo que hace. Puede trabajar **solo**, **con voto** o ayudando en algo que le toca a una persona.

## Ruta

El camino que toma un trabajo según lo que sabemos y lo que cuesta equivocarse. Una iniciativa puede tener partes que van por rutas distintas. Son cuatro: Directo y D2 ligero (carril de construcción), Lanzar para aprender y Exploración completa (carril de exploración). Están en [La Bifurcación](#/desarrollo/la-bifurcacion-discovery-vs-delivery).

## Cambio de rumbo

Lo que se movió del plan porque alguien lo decidió. Trae su voto: quién, en qué se apoyó y desde cuándo. Se registra en el [Cierre de ciclo](#/plantillas/cierre-de-ciclo).

## Deriva

Lo que se movió del plan sin que nadie lo decidiera. Se registra en el [Cierre de ciclo](#/plantillas/cierre-de-ciclo) para preguntar qué pasó. Nadie sale calificado por ella. Si no está escrito quién lo decidió, se pone "No consta" y se pregunta: puede ser un cambio de rumbo que nadie anotó.

## Bitácora del equipo

Donde queda qué se decidió, quién lo votó, en qué se apoyó y qué se descartó. La propone un agente y la corrige una persona. Tiene su [plantilla](#/plantillas/bitacora-del-equipo).

## Retirar

Quitar del producto algo que ya no se usa, no resuelve el problema o cuesta más de lo que da. Es uno de los tres resultados posibles del voto de cierre: sigue, se ajusta o se retira.

## Alcance que crece solo

Es la expansión sin control de los requisitos de una iniciativa que ya empezó, sin ajustar presupuesto, tiempo ni recursos. Pasa cuando se agregan tareas o características sin aprobación, y termina en retrasos, sobrecostos y un equipo cansado.

## Cómo se dice en inglés

Aquí casi todo tiene su nombre en español. En muchos equipos se usa el nombre en inglés, y es lo mismo:

| Aquí | En inglés |
| --- | --- |
| Descubrir, Diseñar, Desarrollar, Desplegar, Demostrar | *Discover, Design, Develop, Deploy, Demonstrate* |
| Exploración y construcción | *Discovery, delivery* |
| Carril | *Track* |
| Resultado y entregable | *Outcome, output* |
| Métrica Norte | *North Star Metric (NSM)* |
| Indicador adelantado e indicador rezagado | *Leading indicator, lagging indicator* |
| Aprendizaje | *Insight* |
| Función y solicitud | *Feature, feature request* |
| Pendientes | *Backlog* |
| Plan del producto | *Roadmap* |
| Alcance que crece solo | *Scope creep* |
| Junta diaria | *Standup* |
| Semana de cierre | *Cooldown* |
| Arranque | *Kick-off* |
| Taller de Producto | *Product Jam* |
| Comentarios | *Feedback* |
| Punto de control | *Checkpoint* |
| Construir, cambiar, descartar | *Build, pivot, no build* |
| Lanzamiento | *Release* |
| Ambiente de pruebas | *Staging* |
| Interruptor y marcha atrás | *Feature flag, rollback* |
| Señal de alerta | *Red flag* |

Y los documentos:

| Aquí | En inglés |
| --- | --- |
| [Especificación de Iniciativa](#/plantillas/initiative-spec) | *Initiative Spec* |
| Mapeo de Oportunidades y [Árbol de Oportunidades](#/plantillas/opportunity-solution-tree) | *Opportunity Mapping, Opportunity Solution Tree (OST)* |
| [Resumen de Diseño](#/plantillas/product-design-brief) | *Design Brief* |
| [Ficha de Prueba](#/plantillas/research-brief) | *Research Brief* |
| [Repaso y síntesis rápida](#/plantillas/debrief-sintesis) | *Debrief* |
| [Especificación de Diseño](#/plantillas/product-design-spec) | *Design Spec* |
| [Especificación de Ingeniería](#/plantillas/spec-ingenieria) | *Engineering Spec* |
| [Revisión de diseño](#/guias/design-review) | *Design Review* |
| [Crítica de diseño](#/guias/design-critique) | *Design Critique* |
| [Revisión de Deuda de Diseño](#/guias/design-debt-review) | *Design Debt Review* |
| [Lista de Lanzamiento](#/plantillas/release-checklist) | *Release Checklist* |
| [Reporte de Impacto](#/plantillas/impact-report) | *Impact Report* |
