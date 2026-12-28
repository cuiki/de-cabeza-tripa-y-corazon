# Opportunity Solution Tree

*Plantilla de Producto y equipo · fase D1*

## ¿Qué es el Opportunity Mapping?

Es la sesión con la que abre cada trimestre. El equipo de producto se junta a decidir qué iniciativas vale la pena perseguir en los próximos 3 meses, con evidencia de negocio, comportamiento de usuarios y capacidad del equipo en la mesa.

Sin esta sesión, cada área jala para su lado. Con ella, todos saben por qué están construyendo lo que están construyendo.

El Opportunity Mapping es la sesión; el Opportunity Solution Tree es la herramienta que se usa ahí para ordenar las decisiones.

## ¿Qué es el Opportunity Solution Tree?

El Opportunity Solution Tree (OST) es un diagrama que conecta cuatro cosas: outcomes, oportunidades, soluciones y experimentos.

Cualquier iniciativa del trimestre debe poder seguirse con el dedo, desde el experimento que vamos a correr hasta el resultado de negocio que queremos mover. Si no puedes trazar esa línea, la iniciativa no debería estar en el plan.

Se dibuja porque así el equipo entiende un problema complejo sin explicaciones largas y todos ven cómo se conecta cada solución con su oportunidad y con el Outcome.


## Estructura del árbol · los 4 niveles

![El árbol de arriba abajo: la North Star Metric como contexto, un Outcome, sus oportunidades con hipótesis causal, mínimo dos soluciones por oportunidad y un experimento para cada solución que va a Discovery.](assets/graficos/anatomia-del-arbol.svg)

### Nivel 1: Outcome

El resultado de negocio que el equipo de Producto se compromete a mover este trimestre. **Hay un solo Outcome por trimestre.** Con dos o tres, el árbol se convierte en la lista de deseos de cada área.

Un Outcome es un cambio de comportamiento medible en el administrador. El equipo puede influir en él directamente desde el producto, y ese cambio contribuye a la North Star Metric (NSM). Un feature o una tarea no son Outcomes, y la NSM tampoco.

Un Outcome válido cumple tres criterios:

- **El producto puede causarlo directamente:** sin requerir que Customer Success o Marketing intervengan para que el comportamiento ocurra. Pueden ampliar el efecto, pero no ser condición para que ocurra.
- **Tiene una hipótesis causal documentada:** podemos articular por qué, si este comportamiento mejora, la NSM mejorará en consecuencia.
- **Tiene un baseline real y una meta con fecha:** un número de hoy y un número objetivo.

**Fórmula de referencia:** _"Aumentar / Reducir [comportamiento observable del administrador] de [baseline actual] a [meta] para [fecha]."_ Es una guía. Si el comportamiento cumple los tres criterios, el Outcome es válido aunque no siga la fórmula al pie de la letra.

**Ejemplos de Outcomes bien formulados:**

| Outcome | ¿Por qué es correcto? |
| --- | --- |
| Aumentar el porcentaje de administradores nuevos que completan la configuración inicial y generan su primer reporte de cobranza dentro de los primeros 14 días de activación, del 40% al 60%, al cierre de Q2 2026. | Describe un comportamiento del administrador. Producto puede moverlo directamente (UX de onboarding, tooltips, checklist). Tiene baseline y meta. Conecta causalmente con la NSM: más administradores que completan la activación → más cuentas activas. |
| Reducir la tasa de abandono de administradores en el paso de configuración inicial de estructura de tianguis, del 45% al 25%, al cierre de Q2 2026. | Comportamiento específico, medible, atribuible a Producto. Tiene baseline y meta concretos. |
| Aumentar el porcentaje de administradores activos con más de 6 meses que usan al menos 3 módulos del producto, del 30% al 50%, al cierre de Q3 2026. | Mide qué tan a fondo se adopta el producto, y Producto puede influir directamente con discovery y mejoras de UX. |

**Ejemplos de lo que no es un Outcome:**

| Formulación incorrecta | Por qué está mal |
| --- | --- |
| "Aumentar las cuentas activas de 1,000 a 1,200." | Esto es la NSM. Depende de múltiples factores del funnel. Producto no puede atribuirle su impacto directamente. |
| "Lanzar el módulo de pagos." | Describe un Output (lo que se construye), no un Outcome (el comportamiento que cambia). Lanzar el módulo no garantiza que los usuarios lo adopten. |
| "Mejorar la experiencia del usuario." | No es medible. No tiene baseline ni meta. |
| "Aumentar la retención de cuentas activas del 75% al 80%." | Válido solo si existe evidencia de que el equipo de Producto puede moverla directamente en ese trimestre. Si depende también de otras áreas, no es un Outcome de Producto. |
| "Hacer todo lo que pidió el cliente este trimestre." | No mide nada ni se conecta con ninguna métrica. |

**Test diagnóstico: ¿está bien escrito mi Outcome?**

Antes de presentarlo en la sesión, PM revisa que pase todas estas preguntas:

- ¿Describe un comportamiento observable y medible del usuario (no lo que el equipo construye o entrega)?
- ¿El equipo de Producto puede moverlo directamente a través del producto, sin requerir que Customer Success o Marketing intervengan para que ocurra?
- ¿Tiene un baseline numérico real (no estimado) y una meta específica?
- ¿Podemos articular la hipótesis causal: "Si logramos este Outcome, la NSM mejorará porque [razón]"?
- ¿Evita describir qué se va a construir, lanzar o entregar?

> **Regla:** PM define el Outcome del trimestre **antes** de la sesión, en coordinación con Liderazgo. En la reunión no se debate; todos llegan con él como punto de partida.

### Nivel 2: Opportunities

Las oportunidades son los **problemas, necesidades o fricciones reales de los usuarios** que, si se resuelven, mueven el Outcome. Aquí todavía no se habla de soluciones.

#### El reencuadre: dolor → oportunidad

Cada punto de dolor (pain point) es una oportunidad. En el árbol, "los usuarios se quejan de X" se reescribe como "los usuarios necesitan poder hacer X sin fricción porque Y". Al escribirlo así, el equipo tiene que pensar en el problema desde el usuario.

_Ejemplos de Opportunities bien formuladas:_

- "El administrador no entiende qué significa cada número en su reporte de cobranza..."
- "El administrador tarda demasiado en identificar qué comerciantes tienen adeudos vencidos..."
- "El administrador no sabe cómo comunicarle a su mesa directiva el estado financiero del tianguis de forma profesional..."

#### Sub-oportunidades

Una oportunidad puede ser demasiado grande para resolverse de una vez. Entonces se parte en **sub-oportunidades**, nodos hijos con aspectos más específicos del mismo problema. Así no se descarta por "demasiado compleja" una oportunidad que tiene partes que sí se pueden atender por separado.

_Ejemplo:_

```yaml
Oportunidad: El administrador no entiende su reporte de cobranza
    Sub-oportunidad: No entiende la diferencia entre saldo pendiente y saldo vencido
    Sub-oportunidad: No sabe cómo interpretar la gráfica de historial
    Sub-oportunidad: No puede identificar rápidamente a los morosos más críticos
```

#### Requisito: la hipótesis causal

Toda Oportunidad que entre al árbol debe ir acompañada de su **hipótesis causal**. Sin ella no hay cómo verificar que la Oportunidad mueve el Outcome del trimestre, así que no entra.

**Formato de hipótesis causal para una Oportunidad:**

_"Creemos que [problema del usuario] impide [comportamiento que el Outcome busca mover] porque [evidencia concreta]. Si resolvemos este problema, [comportamiento] mejorará, lo que moverá el Outcome del trimestre."_

_Ejemplo aplicado:_

Oportunidad: "El administrador nuevo no entiende qué pasos debe completar para tener la plataforma lista."

Hipótesis causal: "Creemos que la falta de claridad sobre los pasos de configuración impide que el administrador nuevo complete la activación inicial porque el flujo actual no le indica qué debe hacer ni por qué es importante completarlo (evidencia: 45% de abandono en el paso de configuración de estructura, Q1 2026). Si resolvemos este problema, el porcentaje de administradores que completan la activación aumentará, lo que moverá el Outcome del trimestre."

#### Un feature request no es una oportunidad

Es el error más común. "Necesitamos agregar un botón para X" o "el cliente pidió que la pantalla haga Y" son **solicitudes de feature**.

Sirven como señal, pero no van directo al árbol. Primero hay que entender el problema que las generó y preguntar: _¿qué problema del administrador resuelve esto?_ Si no hay una respuesta clara, la solicitud no entra.

![Si en el árbol se ponen solicitudes de feature no hay forma de definir un experimento que las valide. Si se ponen problemas del usuario, cada uno abre soluciones y se puede probar.](assets/graficos/solicitud-o-problema.svg)

> Llevar solicitudes de features directamente a Diseño / Engineering sin pasar por este proceso es un **Red Flag**.

### Nivel 3: Solutions

Son las posibles formas de resolver cada oportunidad. Aquí aparecen los features, los cambios de flujo y las mejoras de UX.

**Reglas para este nivel:**

1. **Cada oportunidad debe tener mínimo 2 soluciones propuestas** antes de elegir una. Así el equipo no se casa con la primera idea.
2. **Las ideas pueden venir de cualquier persona:** Data & Analytics, Customer Success, Engineering y hasta los propios usuarios pueden proponer. Cualquiera propone, pero no todo se construye.
3. **Una solución que no mapea a ninguna oportunidad no entra al árbol.** Si no puede conectarse con un problema real del usuario que a su vez conecte con el Outcome, es un feature request disfrazado.

_Ejemplo de soluciones para la oportunidad "El administrador no puede identificar rápidamente a los morosos más críticos":_

- _Agregar una vista de "Top 10 adeudos" ordenada por monto en el reporte de cobranza._
- _Enviar una notificación automática semanal con el resumen de morosos críticos._
- _Agregar un filtro de "vencimiento mayor a 30/60/90 días" en la lista de comerciantes._

### Nivel 4: Experiments

Son las pruebas mínimas para saber si una solución resuelve la oportunidad antes de construirla completa.

**Reglas para este nivel:**

1. **Un experimento por solución a la vez.** Si se prueban dos soluciones simultáneamente con el mismo grupo de usuarios, es imposible saber cuál de las dos causó el resultado. Se prueba una, se evalúa, y si falla se refina o se pasa a la siguiente solución del árbol.
2. **Si el experimento falla, hay dos caminos:** refinar la solución y volver a probar, o descartarla y probar la siguiente solución del árbol.
3. Los experimentos pueden ser: prototipos, entrevistas con usuarios, tests A/B, un release acotado a un segmento, o una prueba manual antes de automatizar.

## El árbol cambia durante el trimestre

La sesión arranca con el Outcome que definió PM, mapea las primeras oportunidades y propone soluciones candidatas. Después, el árbol se actualiza conforme llega nueva evidencia:

- Una entrevista con un usuario puede añadir una sub-oportunidad que no habíamos visto.
- Un experimento fallido puede hacer que una solución desaparezca del árbol.
- Un cambio de contexto de negocio puede requerir añadir una nueva oportunidad.

Está en la tarea de Opportunity Mapping del trimestre, en la herramienta de gestión. Todo el equipo puede verlo y solo PM lo modifica.

## ¿Quién participa en la sesión?

| Rol | Participación | Qué aporta |
| --- | --- | --- |
| PM | Decisor final, facilita la sesión | Lleva el Outcome definido, filtra oportunidades, decide la bifurcación de cada iniciativa |
| Liderazgo | Co-decisor (mientras PM consolida autonomía total) | Visión de empresa, prioridades de negocio de alto nivel |
| Data & Analytics | Participante activa en oportunidades y soluciones | Datos de retención, funnel, métricas de activación |
| PD | Participante activo en oportunidades y soluciones | Problemas de experiencia detectados en uso real, deuda de diseño pendiente |
| Customer Success | Participante activo en oportunidades | Fricciones de clientes con evidencia directa: casos, volumen y cuentas afectadas |
| EM | Participante activo en soluciones | Capacidad técnica del trimestre, deuda técnica crítica, viabilidad de soluciones |

> **Nota sobre Customer Success:** Customer Success presenta en la sesión las fricciones de los clientes. Data & Analytics consolida antes esos insumos. Lo que aporta entra al árbol como todo lo demás, con hipótesis causal y evidencia: la solicitud de un cliente no es por sí misma una oportunidad.

## ¿Cuándo se hace?

- **Sesión principal:** Durante el segundo Cooldown del trimestre anterior, de 1 a 2 días de trabajo.
- **Checkpoint:** Una revisión rápida de 1 a 2 horas al inicio del tercer ciclo mensual para verificar que las apuestas siguen siendo válidas o ajustar si el contexto cambió.

## ¿Qué información se lleva a la sesión?

Cada participante prepara su insumo antes de la sesión:

| Rol | Qué prepara |
| --- | --- |
| PM | Outcome propuesto del trimestre, estado de la North Star Metric, OKRs, contexto de mercado relevante y la lista de lo que llegó a su fecha de revisión |
| Data & Analytics | Datos de funnel y retención, métricas de activación de features del trimestre anterior |
| Customer Success | Top 5 de fricciones de clientes con evidencia (casos, volumen, cuentas afectadas), preparado junto con Data & Analytics |
| PD | Problemas de experiencia detectados en uso real, deuda de diseño pendiente con impacto en usuarios |
| EM | Capacidad de ingeniería disponible en el trimestre, cuánto de ella se va en sostener lo que ya existe, deuda técnica crítica, limitaciones técnicas conocidas |

Un agente puede juntar casi todo esto: agrupar los tickets del trimestre, traer los datos y señalar dónde se contradicen. Cada quien revisa lo suyo antes de llevarlo, porque en la sesión lo va a defender con su nombre.

## Cómo se construye el árbol · paso a paso

![Antes, PM define el Outcome con Liderazgo y cada rol prepara sus oportunidades con evidencia. En la sesión, PM presenta el Outcome, el equipo mapea oportunidades, PM las prioriza, el equipo propone soluciones y PM define la bifurcación. Salen el árbol, la lista de iniciativas y un resumen para todo el equipo.](assets/graficos/pasos-de-la-sesion.svg)

### Antes de sumar, qué se retira

La sesión empieza con lo que ya está en producción y llegó a su fecha de revisión. PM dice qué sigue, qué se ajusta y qué se retira. Lo que se retira libera capacidad para lo que viene.

### Paso 1: PM presenta el Outcome

PM presenta el Outcome del trimestre ya formulado. El equipo puede preguntar lo que no le quede claro, pero la decisión ya la tomó PM con Liderazgo antes de la sesión.

### Paso 2: El equipo mapea oportunidades (bottom-up)

Cada participante comparte las fricciones y necesidades de usuario que trae preparadas. Se ponen en el árbol sin filtrar; ya habrá tiempo de cerrar. Si un problema es demasiado amplio, aquí se parte en sub-oportunidades.

**Criterio de entrada para una oportunidad:** debe tener al menos una fuente de evidencia que la respalde (ticket de soporte, dato de analytics, entrevista con usuario, observación documentada). La respuesta de una IA no es una de ellas. Las intuiciones sin evidencia van al backlog de exploración, no al árbol del trimestre.

### Paso 3: PM prioriza las oportunidades

No todas entran al trimestre. PM las prioriza según cuánto pueden mover el Outcome y cuánta evidencia tienen. Las que no entran se quedan en el árbol como nodos sin solución asignada. No son trabajo comprometido: se vuelven a evaluar en el siguiente Opportunity Mapping, donde pueden subir de prioridad, seguir en espera o descartarse según el nuevo Outcome.

### Paso 4: El equipo propone soluciones

Por cada oportunidad priorizada, el equipo propone mínimo 2 soluciones candidatas. Las ideas pueden venir de cualquier persona en la sala. Las soluciones que no conectan con ninguna oportunidad del árbol se descartan, independientemente de quién las proponga.

### Paso 5: PM define la bifurcación

Por cada solución candidata, PM define el carril y la ruta con dos preguntas: qué tanto sabemos y qué pasa si nos equivocamos.

![Una matriz de dos ejes: qué tanto sabemos y cuánto cuesta equivocarse. Con alta incertidumbre, si es fácil de arreglar se lanza para aprender, y si cuesta caro va a Discovery completo. Con baja incertidumbre, si es fácil de arreglar va directo, y si cuesta caro lleva un D2 ligero. Lo que no mueve el Outcome o no tiene evidencia no entra.](assets/graficos/rutas.svg)

| Nivel de incertidumbre | Carril | Si es fácil de arreglar | Si equivocarse cuesta caro |
| --- | --- | --- | --- |
| Alta: no sabemos bien si la solución resolverá la oportunidad | Discovery Track | Lanzar para aprender: una versión chica, un grupo chico, umbral y fecha de cierre | Discovery completo: experimentos antes de construir para producción |
| Baja: hay evidencia suficiente de que la solución funciona | Delivery Track | Directo: no espera a esta sesión | D2 ligero: RFC y Design Spec aprobados en el Kick-off |

Cada ruta se explica en [La Bifurcación](#/desarrollo/la-bifurcacion-discovery-vs-delivery).

Esta decisión se registra en el [Initiative Spec](#/desarrollo/el-initiative-spec) de cada iniciativa y se puede cambiar. Si durante Delivery aparece incertidumbre importante, la iniciativa puede volver a Discovery.

## Entregable de la sesión

Al cierre del Opportunity Mapping, el equipo tiene:

1. **Opportunity Solution Tree del trimestre:** con el Outcome definido, las oportunidades priorizadas, las soluciones candidatas y la bifurcación de cada una.
2. **Lista de iniciativas del trimestre:** nombre, oportunidad que resuelve, carril de entrada y fase de inicio.
3. **Comunicación al equipo completo:** todos los involucrados, incluso quienes no participaron en la sesión, reciben un resumen de las apuestas del trimestre y el porqué de cada una. Si el equipo no entiende el rumbo, el marco no funciona.

## Reglas del proceso

- El Outcome del trimestre lo define PM antes de la sesión. No se debate en la reunión.
- Cambiar el Outcome o una apuesta a mitad del trimestre requiere justificación explícita y aprobación de PM.
- El árbol se construye de abajo hacia arriba en la sesión: todos traen fricciones, PM ordena hacia el Outcome.
- Una idea sin evidencia no es una oportunidad. Va al backlog de exploración.

### ¿Qué pasa con iniciativas no terminadas del trimestre anterior?

Depende de la fase en la que vayan:

| Fase al cierre del trimestre | ¿Qué sucede? |
| --- | --- |
| D1 o D2 (aún en Discovery) | Se re-evalúa en el Opportunity Mapping del nuevo trimestre. Puede continuar, pausarse o descartarse según el nuevo Outcome. No continúa automáticamente. |
| D3 o D4 (ya en Delivery) | Continúa automáticamente en el nuevo Sprint. Tiene PRD, RFC, y Design Spec aprobados, así que no hace falta re-evaluarla. |
| D5 (midiendo) | Continúa el proceso de medición. No se interrumpe por el cambio de trimestre. |
| Un experimento abierto (Lanzar para aprender) | Se cierra en la fecha que se escribió al abrirlo. No se renueva solo. |

> **Regla general:** Solo las iniciativas en Discovery se re-evalúan en el Opportunity Mapping. Las que ya están en Delivery siguen su curso.

### ¿Cómo se usa el RICE Score para priorizar?

Sirve cuando varias iniciativas compiten por el mismo carril. El árbol dice qué debería existir y el RICE ayuda a decidir qué va primero.

**Fórmula:** `Score = (Reach × Impact × Confidence) ÷ Effort`

| Variable | Qué mide | Escala |
| --- | --- | --- |
| Reach | ¿A cuántas cuentas activas impacta directamente? | 1 a 10 (1 = menos de 50 cuentas y 10 = más de 1,000 cuentas) |
| Impact | ¿Qué tanto mueve la North Star Metric? | 1 a 10 (1 = mejora interna sin impacto en NSM y 10 = genera o retiene cuentas directamente) |
| Confidence | ¿Qué tan seguros estamos de esa estimación? | 0.5 = corazonada sin evidencia y 1.0 = algunos datos o feedback y 2.0 = experimento o datos cuantitativos |
| Effort | ¿Cuánto tiempo de tu gente pide, desde la primera decisión hasta sostenerlo un trimestre? | 1 = hasta un día<br>2 = una semana<br>3 = dos semanas<br>4 = un mes<br>5 = más de un mes |

**Effort cuenta horas de personas.** Con agentes, construir puede tomar una tarde, y la iniciativa todavía pide decidir, revisar, explicarle a la gente, dar soporte y arreglar lo que falle. Eso es lo que se te acaba. Las horas que trabaja un agente no entran en la cuenta.

**Ejemplo aplicado:**

| Iniciativa | Reach | Impact | Confidence | Effort | Score | Conexión al Outcome |
| --- | --- | --- | --- | --- | --- | --- |
| Vista de morosos críticos en reporte de cobranza | 8 | 6 | 1.0 | 1 | 48 | Alta: apoya directamente la confianza del administrador en sus datos de cobranza |
| Cambio de paleta de colores del dashboard | 10 | 1 | 0.5 | 2 | 2.5 | Ninguna: no entra al plan |
| Notificación automática de adeudos vencidos | 7 | 5 | 1.0 | 2 | 17.5 | Media: puede apoyar la adopción del módulo de cobranza |

Aquí la vista de morosos va primero: impacta a muchas cuentas, le pide poco tiempo al equipo y se conecta directamente con el Outcome.

> **Regla:** el RICE Score ayuda, pero no decide. PM lo lee con el contexto estratégico del trimestre y toma la decisión final. Una iniciativa con Impact = 1 debería cuestionarse antes de incluirse en el plan.

## Referencias

- Opportunity Solution Tree (Teresa Torres)
- RICE Scoring Method (Intercom)

## Ejemplo · Q2 2026

Así se vería el árbol de un equipo en un trimestre hipotético.

![Ejemplo de árbol para el Q2 2026: un Outcome de activación, tres oportunidades, sus sub-oportunidades, seis soluciones repartidas entre Discovery y Delivery, y tres experimentos con su meta.](assets/graficos/ejemplo-del-arbol.svg)

**Outcome:**
_Aumentar el porcentaje de administradores nuevos que completan la configuración inicial y generan su primer reporte de cobro de cuotas dentro de los primeros 14 días de activación, del 40% al 60%, al cierre de Q2 2026._

> **Hipótesis causal del Outcome:** Creemos que los administradores que completan la activación temprana y alcanzan su primer AHA Moment tienen mayor retención a 90 días. Si aumentamos el porcentaje de administradores que completan este ciclo, aumentará el número de cuentas que permanecen activas. Eso contribuye a la NSM y se le puede atribuir directamente al trabajo de Producto.

---

**Oportunidad · Activación incompleta:**
El administrador nuevo no logra completar su configuración inicial sin ayuda externa y abandona antes de llegar a su primer AHA Moment.

> **Hipótesis causal:** El 45% de los administradores nuevos abandona en el paso de configuración de estructura (analytics, Q1 2026). Este abandono impide que alcancen el AHA Moment, lo que reduce directamente el Outcome del trimestre.

- Sub-oportunidad "pasos poco claros": No entiende qué pasos debe completar para tener la plataforma lista.
- Sub-oportunidad "se bloquea en la estructura": Se bloquea al intentar configurar la estructura de su tianguis (zonas, pasillos, puestos) por primera vez.

Soluciones candidatas para Sub-oportunidad "pasos poco claros":

- A) Checklist de onboarding visible en el dashboard con progreso por paso. → **Delivery** (baja incertidumbre, ya tenemos evidencia de que esto funciona en otras plataformas SaaS)
- B) Guía interactiva paso a paso activada automáticamente al crear la cuenta. → **Discovery.** Hipótesis del experimento: "Creemos que el administrador nuevo abandona el paso de configuración de estructura **porque el flujo actual no le indica qué debe hacer ni por qué es importante completarlo** (evidencia: 45% de abandono en ese paso, Q1 2026). Si activamos una guía interactiva en el primer login que lo oriente paso a paso, el porcentaje que completa ese paso aumentará, y eso moverá directamente el Outcome del trimestre. Sabremos que funciona cuando al menos el 70% de los administradores que ven la guía completen ese paso en su primera sesión (vs. 55% actual)."

---

**Oportunidad · Desconfianza en los datos:**
El administrador activo no confía en los datos de su reporte de cobro de cuotas porque no entiende cómo se calculan.

> **Hipótesis causal:** Desconfianza en los datos → el administrador no usa el reporte como herramienta de gestión → reduce la percepción de valor → aumenta el riesgo de churn → amenaza la retención de cuentas activas en la NSM.

- Sub-oportunidad "pendiente vs vencido": No entiende la diferencia entre saldo pendiente y saldo vencido.
- Sub-oportunidad "la gráfica engaña": La gráfica de historial muestra datos que visualmente parecen correctos pero no lo son.

Soluciones candidatas para Sub-oportunidad "pendiente vs vencido":

- A) Tooltips explicativos en cada campo del reporte. → **Delivery** (solución clara, bajo esfuerzo)
- B) Sección de "¿Cómo se calcula esto?" expandible en el reporte. → **Delivery** (solución clara, bajo esfuerzo)

---

**Oportunidad · Baja adopción de módulos:**
El administrador con más de 6 meses en la plataforma no usa módulos que podrían ahorrarle tiempo, porque no sabe que existen o no sabe cómo usarlos.

> **Hipótesis causal:** Baja adopción de módulos → el administrador no experimenta el valor completo de la plataforma → mayor riesgo de churn en cuentas maduras → impacto negativo en la retención de cuentas activas.

Soluciones candidatas:

- A) Campaña de re-engagement segmentada por módulos no usados. → **Discovery.** Hipótesis del experimento: "Creemos que notificar a los administradores sobre los módulos más relevantes para su perfil aumentará la exploración. Sabremos que funciona cuando al menos el 30% de los administradores contactados abran el módulo comunicado en la semana siguiente."
- B) Feature highlights en el dashboard para usuarios con baja adopción de módulos clave. → **Discovery.** Hipótesis del experimento: "Creemos que destacar visualmente los módulos no usados en el dashboard para administradores con más de 6 meses aumentará la exploración. Sabremos que funciona cuando al menos el 25% de los administradores que ven el highlight hagan clic en los primeros 7 días."

---

_Es un ejemplo inventado. El árbol de tu trimestre se construye en la sesión, con datos de tu equipo._
