<!-- Copia de content/plantillas/opportunity-solution-tree.md. Se genera con herramientas/skills.js: los cambios van en el wiki. -->

# Árbol de Oportunidades

*Plantilla de Producto y equipo · fase D1*

## ¿Qué es el Mapeo de Oportunidades?

Es la sesión con la que abre cada trimestre. El equipo de producto se junta a decidir qué iniciativas vale la pena perseguir en los próximos 3 meses, con evidencia de negocio, comportamiento de usuarios y capacidad del equipo en la mesa.

Sin esta sesión, cada área jala para su lado. Con ella, todos saben por qué están construyendo lo que están construyendo.

El Mapeo de Oportunidades es la sesión; el Árbol de Oportunidades es la herramienta que se usa ahí para ordenar las decisiones.

## ¿Qué es el Árbol de Oportunidades?

El Árbol de Oportunidades (OST) es un diagrama que conecta cuatro cosas: resultados, oportunidades, soluciones y experimentos.

Cualquier iniciativa del trimestre debe poder seguirse con el dedo, desde el experimento que vamos a correr hasta el resultado de negocio que queremos mover. Si no puedes trazar esa línea, la iniciativa no debería estar en el plan.

Se dibuja porque así el equipo entiende un problema complejo sin explicaciones largas y todos ven cómo se conecta cada solución con su oportunidad y con el resultado.

## Estructura del árbol · los 4 niveles

*Gráfico: El árbol de arriba abajo: la Métrica Norte como contexto, un resultado, sus oportunidades con hipótesis causal, mínimo dos soluciones por oportunidad y un experimento para cada solución que va a exploración.*

### Nivel 1: Resultado

El resultado de negocio que el equipo de Producto se compromete a mover este trimestre. **Hay un solo resultado por trimestre.** Con dos o tres, el árbol se convierte en la lista de deseos de cada área.

Un resultado es un cambio de comportamiento medible en el administrador. El equipo puede influir en él directamente desde el producto, y ese cambio contribuye a la Métrica Norte (NSM). Una función o una tarea no son resultados, y la NSM tampoco.

Un resultado válido cumple tres criterios:

- **El producto puede causarlo directamente:** sin requerir que Customer Success o Marketing intervengan para que el comportamiento ocurra. Pueden ampliar el efecto, pero no ser condición para que ocurra.
- **Tiene una hipótesis causal documentada:** podemos articular por qué, si este comportamiento mejora, la NSM mejorará en consecuencia.
- **Tiene una línea base real y una meta con fecha:** un número de hoy y un número objetivo.

**Fórmula de referencia:** _"Aumentar / Reducir [comportamiento observable del administrador] de [línea base actual] a [meta] para [fecha]."_ Es una guía. Si el comportamiento cumple los tres criterios, el resultado es válido aunque no siga la fórmula al pie de la letra.

**Ejemplos de resultados bien formulados:**

| Resultado | ¿Por qué es correcto? |
| --- | --- |
| Aumentar el porcentaje de administradores nuevos que completan la configuración inicial y generan su primer reporte de cobranza dentro de los primeros 14 días de activación, del 40% al 60%, al cierre de Q2 2026. | Describe un comportamiento del administrador. Producto puede moverlo directamente (UX de incorporación, globos de ayuda, lista de revisión). Tiene línea base y meta. Conecta causalmente con la NSM: más administradores que completan la activación → más cuentas activas. |
| Reducir la tasa de abandono de administradores en el paso de configuración inicial de estructura de mercados, del 45% al 25%, al cierre de Q2 2026. | Comportamiento específico, medible, atribuible a Producto. Tiene línea base y meta concretas. |
| Aumentar el porcentaje de administradores activos con más de 6 meses que usan al menos 3 módulos del producto, del 30% al 50%, al cierre de Q3 2026. | Mide qué tan a fondo se adopta el producto, y Producto puede influir directamente con exploración y mejoras de UX. |

**Ejemplos de lo que no es un resultado:**

| Formulación incorrecta | Por qué está mal |
| --- | --- |
| "Aumentar las cuentas activas de 1,000 a 1,200." | Esto es la NSM. Depende de múltiples factores del embudo. Producto no puede atribuirle su impacto directamente. |
| "Lanzar el módulo de pagos." | Describe un entregable (lo que se construye), no un resultado (el comportamiento que cambia). Lanzar el módulo no garantiza que los usuarios lo adopten. |
| "Mejorar la experiencia del usuario." | No es medible. No tiene línea base ni meta. |
| "Aumentar la retención de cuentas activas del 75% al 80%." | Válido solo si existe evidencia de que el equipo de Producto puede moverla directamente en ese trimestre. Si depende también de otras áreas, no es un resultado de Producto. |
| "Hacer todo lo que pidió el cliente este trimestre." | No mide nada ni se conecta con ninguna métrica. |

**Prueba diagnóstica: ¿está bien escrito mi resultado?**

Antes de presentarlo en la sesión, PM revisa que pase todas estas preguntas:

- ¿Describe un comportamiento observable y medible del usuario (no lo que el equipo construye o entrega)?
- ¿El equipo de Producto puede moverlo directamente a través del producto, sin requerir que Customer Success o Marketing intervengan para que ocurra?
- ¿Tiene una línea base numérica real (no estimado) y una meta específica?
- ¿Podemos articular la hipótesis causal: "Si logramos este resultado, la NSM mejorará porque [razón]"?
- ¿Evita describir qué se va a construir, lanzar o entregar?

> **Regla:** PM define el resultado del trimestre **antes** de la sesión, en coordinación con Liderazgo. En la reunión no se debate; todos llegan con él como punto de partida.

### Nivel 2: Oportunidades

Las oportunidades son los **problemas, necesidades o fricciones reales de los usuarios** que, si se resuelven, mueven el resultado. Aquí todavía no se habla de soluciones.

#### El reencuadre: dolor → oportunidad

Cada punto de dolor es una oportunidad. En el árbol, "los usuarios se quejan de X" se reescribe como "los usuarios necesitan poder hacer X sin fricción porque Y". Al escribirlo así, el equipo tiene que pensar en el problema desde el usuario.

_Ejemplos de oportunidades bien formuladas:_

- "El administrador no entiende qué significa cada número en su reporte de cobranza..."
- "El administrador tarda demasiado en identificar qué comerciantes tienen adeudos vencidos..."
- "El administrador no sabe cómo comunicarle a su mesa directiva el estado financiero del mercado de forma profesional..."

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

Toda Oportunidad que entre al árbol debe ir acompañada de su **hipótesis causal**. Sin ella no hay cómo verificar que la Oportunidad mueve el resultado del trimestre, así que no entra.

**Formato de hipótesis causal para una Oportunidad:**

_"Creemos que [problema del usuario] impide [comportamiento que el resultado busca mover] porque [evidencia concreta]. Si resolvemos este problema, [comportamiento] mejorará, lo que moverá el resultado del trimestre."_

_Ejemplo aplicado:_

Oportunidad: "El administrador nuevo no entiende qué pasos debe completar para tener la plataforma lista."

Hipótesis causal: "Creemos que la falta de claridad sobre los pasos de configuración impide que el administrador nuevo complete la activación inicial porque el flujo actual no le indica qué debe hacer ni por qué es importante completarlo (evidencia: 45% de abandono en el paso de configuración de estructura, Q1 2026). Si resolvemos este problema, el porcentaje de administradores que completan la activación aumentará, lo que moverá el resultado del trimestre."

#### Una solicitud no es una oportunidad

Es el error más común. "Necesitamos agregar un botón para X" o "el cliente pidió que la pantalla haga Y" son **solicitudes de función**.

Sirven como señal, pero no van directo al árbol. Primero hay que entender el problema que las generó y preguntar: _¿qué problema del administrador resuelve esto?_ Si no hay una respuesta clara, la solicitud no entra.

*Gráfico: Si en el árbol se ponen solicitudes de función no hay forma de definir un experimento que las valide. Si se ponen problemas del usuario, cada uno abre soluciones y se puede probar.*

> Llevar solicitudes de funciones directamente a Diseño / Ingeniería sin pasar por este proceso es una **señal de alerta**.

### Nivel 3: Soluciones

Son las posibles formas de resolver cada oportunidad. Aquí aparecen las funciones, los cambios de flujo y las mejoras de UX.

**Reglas para este nivel:**

1. **Cada oportunidad debe tener mínimo 2 soluciones propuestas** antes de elegir una. Así el equipo no se casa con la primera idea.
2. **Las ideas pueden venir de cualquier persona:** Data y Analítica, Customer Success, Ingeniería y hasta los propios usuarios pueden proponer. Cualquiera propone, pero no todo se construye.
3. **Una solución que no mapea a ninguna oportunidad no entra al árbol.** Si no puede conectarse con un problema real del usuario que a su vez conecte con el resultado, es una solicitud disfrazada.

_Ejemplo de soluciones para la oportunidad "El administrador no puede identificar rápidamente a los morosos más críticos":_

- _Agregar una vista de "Los 10 adeudos más altos" ordenada por monto en el reporte de cobranza._
- _Enviar una notificación automática semanal con el resumen de morosos críticos._
- _Agregar un filtro de "vencimiento mayor a 30/60/90 días" en la lista de comerciantes._

### Nivel 4: Experimentos

Son las pruebas mínimas para saber si una solución resuelve la oportunidad antes de construirla completa.

**Reglas para este nivel:**

1. **Un experimento por solución a la vez.** Si se prueban dos soluciones simultáneamente con el mismo grupo de usuarios, es imposible saber cuál de las dos causó el resultado. Se prueba una, se evalúa, y si falla se refina o se pasa a la siguiente solución del árbol.
2. **Si el experimento falla, hay dos caminos:** refinar la solución y volver a probar, o descartarla y probar la siguiente solución del árbol.
3. Los experimentos pueden ser: prototipos, entrevistas con usuarios, pruebas A/B, un lanzamiento acotado a un segmento, o una prueba manual antes de automatizar.

## El árbol cambia durante el trimestre

La sesión arranca con el resultado que definió PM, mapea las primeras oportunidades y propone soluciones candidatas. Después, el árbol se actualiza conforme llega nueva evidencia:

- Una entrevista con un usuario puede añadir una sub-oportunidad que no habíamos visto.
- Un experimento fallido puede hacer que una solución desaparezca del árbol.
- Un cambio de contexto de negocio puede requerir añadir una nueva oportunidad.

Está en la tarea de Mapeo de Oportunidades del trimestre, en la herramienta de gestión. Todo el equipo puede verlo y solo PM lo modifica.

## ¿Quién participa en la sesión?

| Rol | Participación | Qué aporta |
| --- | --- | --- |
| PM | Decisor final, facilita la sesión | Lleva el resultado definido, filtra oportunidades, decide la bifurcación de cada iniciativa |
| Liderazgo | Co-decisor (mientras PM consolida autonomía total) | Visión de empresa, prioridades de negocio de alto nivel |
| Data y Analítica | Participante activa en oportunidades y soluciones | Datos de retención, embudo, métricas de activación |
| PD | Participante activo en oportunidades y soluciones | Problemas de experiencia detectados en uso real, deuda de diseño pendiente |
| Customer Success | Participante activo en oportunidades | Fricciones de clientes con evidencia directa: casos, volumen y cuentas afectadas |
| EM | Participante activo en soluciones | Capacidad técnica del trimestre, deuda técnica crítica, viabilidad de soluciones |

> **Nota sobre Customer Success:** Customer Success presenta en la sesión las fricciones de los clientes. Data y Analítica consolida antes esos insumos. Lo que aporta entra al árbol como todo lo demás, con hipótesis causal y evidencia: la solicitud de un cliente no es por sí misma una oportunidad.

## ¿Cuándo se hace?

- **Sesión principal:** Durante la segunda semana de cierre del trimestre anterior, de 1 a 2 días de trabajo.
- **Punto de control:** Una revisión rápida de 1 a 2 horas al inicio del tercer ciclo mensual para verificar que las apuestas siguen siendo válidas o ajustar si el contexto cambió.

## ¿Qué información se lleva a la sesión?

Cada participante prepara su insumo antes de la sesión:

| Rol | Qué prepara |
| --- | --- |
| PM | Resultado propuesto del trimestre, estado de la Métrica Norte, OKRs, contexto de mercado relevante y la lista de lo que llegó a su fecha de revisión |
| Data y Analítica | Datos de embudo y retención, métricas de activación de funciones del trimestre anterior |
| Customer Success | Las 5 fricciones principales de los clientes con evidencia (casos, volumen, cuentas afectadas), preparado junto con Data y Analítica |
| PD | Problemas de experiencia detectados en uso real, deuda de diseño pendiente con impacto en usuarios |
| EM | Capacidad de ingeniería disponible en el trimestre, cuánto de ella se va en sostener lo que ya existe, deuda técnica crítica, limitaciones técnicas conocidas |

Un agente puede juntar casi todo esto: agrupar los tickets del trimestre, traer los datos y señalar dónde se contradicen. Cada quien revisa lo suyo antes de llevarlo, porque en la sesión lo va a defender con su nombre.

## Cómo se construye el árbol · paso a paso

*Gráfico: Antes, PM define el resultado con Liderazgo y cada rol prepara sus oportunidades con evidencia. En la sesión, PM presenta el resultado, el equipo mapea oportunidades, PM las prioriza, el equipo propone soluciones y PM define la bifurcación. Salen el árbol, la lista de iniciativas y un resumen para todo el equipo.*

### Antes de sumar, qué se retira

La sesión empieza con lo que ya está en producción y llegó a su fecha de revisión. PM dice qué sigue, qué se ajusta y qué se retira. Lo que se retira libera capacidad para lo que viene.

### Paso 1: PM presenta el resultado

PM presenta el resultado del trimestre ya formulado. El equipo puede preguntar lo que no le quede claro, pero la decisión ya la tomó PM con Liderazgo antes de la sesión.

### Paso 2: El equipo mapea oportunidades (de abajo hacia arriba)

Cada participante comparte las fricciones y necesidades de usuario que trae preparadas. Se ponen en el árbol sin filtrar; ya habrá tiempo de cerrar. Si un problema es demasiado amplio, aquí se parte en sub-oportunidades.

**Criterio de entrada para una oportunidad:** debe tener al menos una fuente de evidencia que la respalde (ticket de soporte, dato de analítica, entrevista con usuario, observación documentada). La respuesta de una IA no es una de ellas. Las intuiciones sin evidencia van a los pendientes (*backlog*) de exploración, no al árbol del trimestre.

### Paso 3: PM prioriza las oportunidades

No todas entran al trimestre. PM las prioriza según cuánto pueden mover el resultado y cuánta evidencia tienen. Las que no entran se quedan en el árbol como nodos sin solución asignada. No son trabajo comprometido: se vuelven a evaluar en el siguiente Mapeo de Oportunidades, donde pueden subir de prioridad, seguir en espera o descartarse según el nuevo resultado.

### Paso 4: El equipo propone soluciones

Por cada oportunidad priorizada, el equipo propone mínimo 2 soluciones candidatas. Las ideas pueden venir de cualquier persona en la sala. Las soluciones que no conectan con ninguna oportunidad del árbol se descartan, independientemente de quién las proponga.

### Paso 5: PM define la bifurcación

Por cada solución candidata, PM define el carril y la ruta con dos preguntas: qué tanto sabemos y qué pasa si nos equivocamos.

*Gráfico: Una matriz de dos ejes: qué tanto sabemos y cuánto cuesta equivocarse. Con alta incertidumbre, si es fácil de arreglar se lanza para aprender, y si cuesta caro va a exploración completa. Con baja incertidumbre, si es fácil de arreglar va directo, y si cuesta caro lleva un D2 ligero. Lo que no dice para qué es o no tiene evidencia no entra.*

| Nivel de incertidumbre | Carril | Si es fácil de arreglar | Si equivocarse cuesta caro |
| --- | --- | --- | --- |
| Alta: no sabemos bien si la solución resolverá la oportunidad | Carril de exploración | Lanzar para aprender: una versión chica, un grupo chico, umbral y fecha de cierre | Exploración completa: experimentos antes de construir para producción |
| Baja: hay evidencia suficiente de que la solución funciona | Carril de construcción | Directo: no espera a esta sesión | D2 ligero: RFC y Especificación de Diseño aprobadas en el arranque |

Cada ruta se explica en [La Bifurcación](rutas.md).

Esta decisión se registra en la [Especificación de Iniciativa](https://cuiki.github.io/de-cabeza-tripa-y-corazon/desarrollo/la-especificacion-de-iniciativa/) de cada iniciativa y se puede cambiar. Si durante construcción aparece incertidumbre importante, la iniciativa puede volver a exploración.

## Entregable de la sesión

Al cierre del Mapeo de Oportunidades, el equipo tiene:

1. **Árbol de Oportunidades del trimestre:** con el resultado definido, las oportunidades priorizadas, las soluciones candidatas y la bifurcación de cada una.
2. **Lista de iniciativas del trimestre:** nombre, oportunidad que resuelve, carril de entrada y fase de inicio.
3. **Comunicación al equipo completo:** todos los involucrados, incluso quienes no participaron en la sesión, reciben un resumen de las apuestas del trimestre y el porqué de cada una. Si el equipo no entiende el rumbo, el sistema no funciona.

## Reglas del proceso

- El resultado del trimestre lo define PM antes de la sesión. No se debate en la reunión.
- Cambiar el resultado o una apuesta a mitad del trimestre requiere justificación explícita y aprobación de PM.
- Una iniciativa también puede entrar a mitad del trimestre, si quien vota la prioridad dice que sí. Ese sí dice qué se detiene mientras, y la iniciativa se agrega al árbol.
- El árbol se construye de abajo hacia arriba en la sesión: todos traen fricciones, PM ordena hacia el resultado.
- Una idea sin evidencia no es una oportunidad. Va a los pendientes de exploración.

### ¿Qué pasa con iniciativas no terminadas del trimestre anterior?

Depende de la fase en la que vayan:

| Fase al cierre del trimestre | ¿Qué sucede? |
| --- | --- |
| D1 o D2 (aún en exploración) | Se re-evalúa en el Mapeo de Oportunidades del nuevo trimestre. Puede continuar, pausarse o descartarse según el nuevo resultado. No continúa automáticamente. |
| D3 o D4 (ya en construcción) | Continúa automáticamente en el nuevo Sprint. Tiene PRD, RFC, y Especificación de Diseño aprobadas, así que no hace falta re-evaluarla. |
| D5 (midiendo) | Continúa el proceso de medición. No se interrumpe por el cambio de trimestre. |
| Un experimento abierto (Lanzar para aprender) | Se cierra en la fecha que se escribió al abrirlo. No se renueva solo. |

> **Regla general:** Solo las iniciativas en exploración se re-evalúan en el Mapeo de Oportunidades. Las que ya están en construcción siguen su curso.

### ¿Cómo se usa el puntaje RICE para priorizar?

Sirve cuando varias iniciativas compiten por el mismo carril. El árbol dice qué debería existir y el RICE ayuda a decidir qué va primero.

**Fórmula:** `Score = (Reach × Impact × Confidence) ÷ Effort`

| Variable | Qué mide | Escala |
| --- | --- | --- |
| Alcance | ¿A cuántas cuentas activas impacta directamente? | 1 a 10 (1 = menos de 50 cuentas; 10 = más de 1,000 cuentas) |
| Impacto | ¿Qué tanto mueve la Métrica Norte? | 1 a 10 (1 = mejora interna sin impacto en NSM; 10 = genera o retiene cuentas directamente) |
| Confianza | ¿Qué tan seguros estamos de esa estimación? | 0.5 = corazonada sin evidencia; 1.0 = algunos datos o comentarios; 2.0 = experimento o datos cuantitativos |
| Esfuerzo | ¿Cuánto tiempo de tu gente pide, desde la primera decisión hasta sostenerlo un trimestre? | 1 = hasta un día · 2 = una semana · 3 = dos semanas · 4 = un mes · 5 = más de un mes |

**Esfuerzo cuenta horas de personas.** Con agentes, construir puede tomar una tarde, y la iniciativa todavía pide decidir, revisar, explicarle a la gente, dar soporte y arreglar lo que falle. Eso es lo que se te acaba. Las horas que trabaja un agente no entran en la cuenta.

**Ejemplo aplicado:**

| Iniciativa | Alcance | Impacto | Confianza | Esfuerzo | Puntaje | Conexión al resultado |
| --- | --- | --- | --- | --- | --- | --- |
| Vista de morosos críticos en reporte de cobranza | 8 | 6 | 1.0 | 1 | 48 | Alta: apoya directamente la confianza del administrador en sus datos de cobranza |
| Cambio de paleta de colores del tablero | 10 | 1 | 0.5 | 2 | 2.5 | Ninguna: no entra al plan |
| Notificación automática de adeudos vencidos | 7 | 5 | 1.0 | 2 | 17.5 | Media: puede apoyar la adopción del módulo de cobranza |

Aquí la vista de morosos va primero: impacta a muchas cuentas, le pide poco tiempo al equipo y se conecta directamente con el resultado.

> **Regla:** el puntaje RICE ayuda, pero no decide. PM lo lee con el contexto estratégico del trimestre y toma la decisión final. Una iniciativa con Impacto = 1 debería cuestionarse antes de incluirse en el plan.

## Referencias

- Árbol de Oportunidades (Teresa Torres)
- Método RICE (Intercom)

## Ejemplo · Q2 2026

Así se vería el árbol de un equipo en un trimestre hipotético.

*Gráfico: Ejemplo de árbol para el Q2 2026: un resultado de activación, tres oportunidades, sus sub-oportunidades, seis soluciones repartidas entre exploración y construcción, y tres experimentos con su meta.*

**Resultado:**
_Aumentar el porcentaje de administradores nuevos que completan la configuración inicial y generan su primer reporte de cobro de cuotas dentro de los primeros 14 días de activación, del 40% al 60%, al cierre de Q2 2026._

> **Hipótesis causal del resultado:** Creemos que los administradores que completan la activación temprana y alcanzan su primer momento ajá tienen mayor retención a 90 días. Si aumentamos el porcentaje de administradores que completan este ciclo, aumentará el número de cuentas que permanecen activas. Eso contribuye a la NSM y se le puede atribuir directamente al trabajo de Producto.

---

**Oportunidad · Activación incompleta:**
El administrador nuevo no logra completar su configuración inicial sin ayuda externa y abandona antes de llegar a su primer momento ajá.

> **Hipótesis causal:** El 45% de los administradores nuevos abandona en el paso de configuración de estructura (analítica, Q1 2026). Este abandono impide que alcancen el momento ajá, lo que reduce directamente el resultado del trimestre.

- Sub-oportunidad "pasos poco claros": No entiende qué pasos debe completar para tener la plataforma lista.
- Sub-oportunidad "se bloquea en la estructura": Se bloquea al intentar configurar la estructura de su mercado (zonas, pasillos, puestos) por primera vez.

Soluciones candidatas para Sub-oportunidad "pasos poco claros":

- A) Lista de primeros pasos, visible en el tablero con progreso por paso. → **Construcción** (baja incertidumbre, ya tenemos evidencia de que esto funciona en otras plataformas SaaS)
- B) Guía interactiva paso a paso activada automáticamente al crear la cuenta. → **Exploración.** Hipótesis del experimento: "Creemos que el administrador nuevo abandona el paso de configuración de estructura **porque el flujo actual no le indica qué debe hacer ni por qué es importante completarlo** (evidencia: 45% de abandono en ese paso, Q1 2026). Si activamos una guía interactiva en el primer inicio de sesión que lo oriente paso a paso, el porcentaje que completa ese paso aumentará, y eso moverá directamente el resultado del trimestre. Sabremos que funciona cuando al menos el 70% de los administradores que ven la guía completen ese paso en su primera sesión (vs. 55% actual)."

---

**Oportunidad · Desconfianza en los datos:**
El administrador activo no confía en los datos de su reporte de cobro de cuotas porque no entiende cómo se calculan.

> **Hipótesis causal:** Desconfianza en los datos → el administrador no usa el reporte como herramienta de gestión → reduce la percepción de valor → aumenta el riesgo de abandono → amenaza la retención de cuentas activas en la NSM.

- Sub-oportunidad "pendiente vs vencido": No entiende la diferencia entre saldo pendiente y saldo vencido.
- Sub-oportunidad "la gráfica engaña": La gráfica de historial muestra datos que visualmente parecen correctos pero no lo son.

Soluciones candidatas para Sub-oportunidad "pendiente vs vencido":

- A) Globos de ayuda en cada campo del reporte. → **Construcción** (solución clara, bajo esfuerzo)
- B) Sección de "¿Cómo se calcula esto?" expandible en el reporte. → **Construcción** (solución clara, bajo esfuerzo)

---

**Oportunidad · Baja adopción de módulos:**
El administrador con más de 6 meses en la plataforma no usa módulos que podrían ahorrarle tiempo, porque no sabe que existen o no sabe cómo usarlos.

> **Hipótesis causal:** Baja adopción de módulos → el administrador no experimenta el valor completo de la plataforma → mayor riesgo de abandono en cuentas maduras → impacto negativo en la retención de cuentas activas.

Soluciones candidatas:

- A) Campaña de reactivación segmentada por módulos no usados. → **Exploración.** Hipótesis del experimento: "Creemos que notificar a los administradores sobre los módulos más relevantes para su perfil aumentará la exploración. Sabremos que funciona cuando al menos el 30% de los administradores contactados abran el módulo comunicado en la semana siguiente."
- B) Avisos de funciones en el tablero para usuarios con baja adopción de módulos clave. → **Exploración.** Hipótesis del experimento: "Creemos que destacar visualmente los módulos no usados en el tablero para administradores con más de 6 meses aumentará la exploración. Sabremos que funciona cuando al menos el 25% de los administradores que ven el aviso hagan clic en los primeros 7 días."

---

_Es un ejemplo inventado. El árbol de tu trimestre se construye en la sesión, con datos de tu equipo._
