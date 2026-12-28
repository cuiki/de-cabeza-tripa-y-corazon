# Glosario Operativo

*Sección de [Marco de Desarrollo](#/desarrollo)*

Al equipo de producto le llega de todo: bugs, ideas, solicitudes, iniciativas. Clasificarlo bien es la primera defensa contra el scope creep y las prioridades falsas.

## North Star Metric (NSM)

El indicador principal del negocio. Mide el valor que el producto entrega al mercado de forma sostenida. Es un indicador **rezagado (lagging)**: confirma el resultado acumulado de todo el funnel a lo largo del tiempo. Producto no puede atribuirse su movimiento, porque depende de muchos factores del funnel.

La definen Liderazgo y PM al inicio de cada año, y ningún área puede redefinirla. En los ejemplos de este marco, la NSM es el **número de cuentas activas**.

## Outcome

El comportamiento específico y medible del usuario que el equipo de Producto se compromete a cambiar durante un trimestre. Es un **indicador adelantado (leading)**: si se mueve en la dirección correcta, predice que la NSM mejorará.

Un Outcome válido cumple los tres criterios siguientes:

1. El producto puede causarlo directamente, sin requerir que Customer Success o Marketing intervengan para que el comportamiento ocurra;
2. Tiene una hipótesis causal documentada que conecta el Outcome con la NSM;
3. Tiene un baseline real y una meta concreta con fecha.

Es fácil confundirlo con lo que el equipo construye (eso es un Output) o con la NSM.

**Fórmula de referencia:** *"Aumentar / Reducir [comportamiento observable del administrador] de [baseline actual] a [meta] para [fecha]."* Úsala como guía.

Los ejemplos y el test diagnóstico completo están en el [Opportunity Solution Tree](#/plantillas/opportunity-solution-tree).

## Output

Lo que el equipo construye o entrega: un feature, un flujo, una pantalla, una campaña. Construir algo no garantiza que cambie el comportamiento del usuario.

> **Señal de alerta:** Si el equipo define su éxito por haber lanzado algo ("lanzamos el módulo de pagos"), está midiendo Outputs. El éxito real se mide por el cambio de comportamiento que ese Output produjo.

## Leading indicator (indicador adelantado)

Métrica que predice un resultado futuro. Cambia antes de que el resultado ocurra, lo que permite al equipo ajustar el rumbo a tiempo. El Outcome del trimestre siempre debe ser un indicador adelantado.

## Lagging indicator (indicador rezagado)

Métrica que confirma un resultado que ya ocurrió. Sirve para validar, pero llega tarde para decidir. La NSM es un indicador rezagado.

## Hipótesis causal

El argumento que conecta una Oportunidad con el Outcome y el Outcome con la NSM. Sigue el formato:

*"Creemos que [problema del usuario] impide [comportamiento que el Outcome busca mover] porque [evidencia concreta]. Si resolvemos este problema, [comportamiento] mejorará, lo que moverá el Outcome del trimestre."*

Toda Oportunidad en el OST debe tener su hipótesis causal documentada. Sin ella, la Oportunidad no puede entrar al árbol del trimestre.

## AHA Moment

El momento específico en el que un usuario experimenta por primera vez el valor real de la plataforma. Ejemplo: un administrador de tianguis que completa su configuración inicial y genera su primer reporte de cobro de cuotas. Se relaciona con mayor retención a 90 días.

## Bug

Comportamiento del sistema que difiere de lo que el PRD o el RFC especificaron como correcto. 

- **Quién lo reporta:** Cualquier persona del equipo o usuario
- **Quién lo valida:** EM confirma si es un bug real o comportamiento esperado
- **Cómo entra al proceso:** Directo al backlog técnico de Engineering. No pasa por Opportunity Mapping.

*Ejemplo: "Al generar el reporte de cobro de cuotas, los totales no coinciden con la suma de los adeudos individuales." El RFC especificó que los totales deben ser la suma exacta de los registros. Esto es un bug.*

*Contraejemplo: "El botón de exportar debería estar más visible." El diseño aprobado no especificó la posición del botón como criterio de aceptación. Esto es un feature request.*

## Nueva Iniciativa

Una oportunidad de mejora o funcionalidad nueva que requiere PRD y pasa por el proceso completo de las 5Ds. Debe tener evidencia que la respalde y conectarse con el Outcome del trimestre.

- **Quién la propone:** Cualquier persona del equipo
- **Quién la aprueba:** PM en el Opportunity Mapping
- **Cómo entra al proceso:** Por el Opportunity Mapping. Sin evidencia ni conexión al Outcome del trimestre, es un feature request.

*Ejemplo: "Customer Success ha recibido cinco solicitudes distintas de administradores que quieren exportar el reporte de cobro de cuotas a PDF para presentarlo a su mesa directiva. Tenemos los tickets que lo respaldan." Hay evidencia, hay un JTBD claro. Esto es una iniciativa.*

## Feature Request

Una solicitud de usuario o de cualquier área que todavía no tiene evidencia suficiente para ser una iniciativa. Se toma como señal.

- **Quién la recibe:** Cualquier área o canal público de feedback (ej. un portal de roadmap abierto a usuarios)
- **Dónde va:** Al backlog de exploración, disponible para el siguiente Opportunity Mapping
- **Cómo entra al proceso:** Solo entra al plan si en el Opportunity Mapping se decide priorizarla con base en evidencia acumulada

*Ejemplo: "Un administrador pidió que el menú lateral tenga un color diferente." No hay evidencia de que esto afecte a más usuarios ni mueva la North Star Metric. Va al backlog de exploración.*

**Regla de clasificación:** Si no se puede responder *"¿qué problema del administrador resuelve esto, cuántos usuarios lo tienen, y cómo conecta con el Outcome del trimestre?"* con evidencia concreta, es un feature request.

> **Señal de alerta:** Cuando alguien lleva una solicitud directamente a Product Design o Engineering sin pasar por este proceso de clasificación, es la [red flag 12](#/desarrollo/red-flags).

## Voto

La decisión que toma una persona con su nombre. En la matriz RACI es la A. Un voto completo dice en qué se apoya, a qué compromete y a quién afecta. Se explica en [Personas y agentes](#/personas-y-agentes).

## Agente

Una IA que recibe un objetivo, hace varios pasos por su cuenta y entrega un resultado. Trabaja para una persona del equipo, que responde por lo que hace. Puede trabajar **solo**, **con voto** o ayudando en algo que le toca a una persona.

## Ruta

El camino que toma una iniciativa según lo que sabemos y lo que cuesta equivocarse. Son cuatro: Directo y D2 ligero (carril Delivery), Lanzar para aprender y Discovery completo (carril Discovery). Están en [La Bifurcación](#/desarrollo/la-bifurcacion-discovery-vs-delivery).

## Cambio de rumbo

Lo que se movió del plan porque alguien lo decidió. Trae su voto: quién, en qué se apoyó y desde cuándo. Se registra en el [Cierre de ciclo](#/plantillas/cierre-de-ciclo).

## Deriva

Lo que se movió del plan sin que nadie lo decidiera. Se registra en el [Cierre de ciclo](#/plantillas/cierre-de-ciclo) para preguntar qué pasó. Nadie sale calificado por ella.

## Retirar

Quitar del producto algo que ya no se usa, no resuelve el problema o cuesta más de lo que da. Es uno de los tres resultados posibles del voto de cierre: sigue, se ajusta o se retira.

## Scope Creep

Es la expansión sin control de los requisitos de una iniciativa que ya empezó, sin ajustar presupuesto, tiempo ni recursos. Pasa cuando se agregan tareas o características sin aprobación, y termina en retrasos, sobrecostos y un equipo cansado.
