<!-- Copia de content/plantillas/impact-report.md. Se genera con herramientas/skills.js: los cambios van en el wiki. -->

# Impact Report

*Plantilla de Growth / Data · fase D5*

## ¿Qué es el Impact Report?

Es el documento que cierra el ciclo de una iniciativa. Lanzar no es terminar: en el [Marco de Desarrollo](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/desarrollo), una iniciativa está "Done" cuando podemos responder con datos si resolvió el problema que la originó y si el Outcome del trimestre se movió hacia donde esperábamos.

Va en la sub-página D5 del [Initiative Spec](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/desarrollo/el-initiative-spec) de cada iniciativa y termina con un voto: lo que lanzamos **sigue, se ajusta o se retira**.

## ¿Quién lo produce?

| Rol | Responsabilidad |
| --- | --- |
| Data & Analytics | Coordina el proceso, extrae métricas cuantitativas y produce el documento |
| PM | Evalúa si el impacto justifica la inversión y vota si la solución sigue, se ajusta o se retira |
| PD | Apoya el análisis si hay datos de experiencia o usabilidad que interpretar |
| EM | Apoya si hay datos técnicos o de performance relevantes |
| Customer Success | Aporta feedback cualitativo y satisfacción del administrador |

Un agente puede traer los números, llenar las tablas y escribir el borrador. El análisis de la sección 5 lo revisa Data & Analytics, siguiendo tres conclusiones hasta su dato.

## ¿Cuándo se hace?

El enfoque de medición **se define en el Opportunity Mapping (D1)** para cada iniciativa y queda registrado en el Initiative Spec desde el inicio, mucho antes del release.

| Enfoque | Cuándo aplica | Frecuencia de medición | Cuándo produce Data & Analytics el primer reporte |
| --- | --- | --- | --- |
| Continuo | Features con adopción que se puede medir semana a semana | Semanal durante el primer mes, luego mensual | 7 días después del release |
| Periódico | Features cuyo impacto tarda más en manifestarse | Medición al mes 1 y al mes 3 post-release | 30 días después del release |

> **Regla para Data & Analytics:** no esperes a que alguien pida el Impact Report. Agenda su fecha desde el Kick-off de D4, al registrar el enfoque de medición en el Initiative Spec.

## Estructura del Impact Report

### Metadatos

- Iniciativa:
- Link al Initiative Spec:
- Fecha de release:
- Fecha del reporte:
- Responsable (Data & Analytics):
- Enfoque de medición: Continuo / Periódico
- Preparó el borrador: [persona o agente]

### Resumen

_Se escribe al final y va al principio: 2 o 3 oraciones con el resultado, qué lo explica y qué sigue._

### 1 · Criterios de éxito comprometidos

_Copiar desde el PRD: los criterios de aceptación y los eventos de analytics que se comprometieron medir desde D1. El análisis parte de lo que se prometió, aunque después sea más cómodo medir otra cosa._

| Criterio comprometido en el PRD | Métrica asociada | Evento de analytics | Meta | Estado |
| --- | --- | --- | --- | --- |
|  |  |  |  | [Cumplido / Parcial / No cumplido] |

> Llénala al inicio, antes de ver los datos. Solo la columna Estado se completa al final.

### 2 · Hipótesis original

_Copiar la hipótesis de valor del PRD e incluir la hipótesis causal documentada en D1: ¿qué esperábamos que pasara como resultado de este feature, y cómo conectaba con el Outcome del trimestre?_

### 3 · Métrica principal

_La métrica definida en el PRD como indicador de éxito._

| Métrica | Valor antes del release | Valor actual | Variación |
| --- | --- | --- | --- |
| [Nombre de la métrica] |  |  |  |

### 4 · Métricas complementarias

_Métricas secundarias que dan contexto al resultado principal._

| Métrica | Valor antes | Valor actual | Variación |
| --- | --- | --- | --- |
|  |  |  |  |

### 5 · Análisis del resultado

_Responde estas preguntas con los datos disponibles. Solo las que apliquen a esta iniciativa._

- ¿Los datos confirman, refutan o son ambiguos respecto a la hipótesis causal documentada en D1?
- ¿Hay diferencia entre el comportamiento esperado y el observado? ¿A qué podría atribuirse?
- ¿Hay segmentos de usuarios que respondieron diferente al promedio? (por antigüedad, tamaño del tianguis, región, etc.)
- ¿Los datos muestran adopción sostenida o un pico inicial seguido de abandono?
- Si los datos son insuficientes para concluir, ¿qué información adicional se necesitaría y cómo se obtendría?

### 6 · Feedback cualitativo

_Insights de Customer Success: qué dicen los administradores sobre el feature en sus propias palabras. Busca patrones; un resumen de tickets no alcanza._

- ¿Qué preguntas o confusiones siguen llegando a soporte después del lanzamiento?
- ¿Hay alguna fricción específica que los administradores mencionen repetidamente?
- ¿El feature generó comentarios positivos espontáneos? ¿En qué contextos?
- ¿Hay algo que los administradores esperaban que el feature hiciera y no hace?

### 7 · Conclusiones y recomendaciones

- **¿Se cumplió la hipótesis?** Sí / Parcialmente / No
- **¿Qué recomienda este reporte?** Que siga / que se ajuste (en qué y cuándo) / que se retire
- **¿Qué cuesta sostenerlo?** Horas de personas al mes en soporte, arreglos y mantenimiento
- **¿Genera nuevas oportunidades en el OST?** Si el análisis revela un problema no anticipado o una oportunidad nueva, se agrega como nodo en el [Opportunity Solution Tree](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/plantillas/opportunity-solution-tree) del trimestre. PM decide si entra al siguiente Opportunity Mapping.
- **Aprendizaje clave para futuros PRDs:**
- **¿Aplica [Post Mortem](post-mortem.md)?** Sí / No. Aplica si una iniciativa de impacto no movió la métrica de éxito del PRD.

### 8 · Aprendizajes sobre el proceso

_Aquí no se habla del feature. Se habla de cómo trabajamos para lanzarlo._

- **Qué funcionó y conviene repetir:**
- **Qué no funcionó y qué cambiaríamos:**
- **En qué se equivocó un agente, y qué regla salió de ahí:**

### 9 · Voto de cierre

| Campo | Valor |
| --- | --- |
| Decisión | [Sigue / Se ajusta / Se retira] |
| Se apoya en | [Los datos de arriba que más pesaron] |
| Compromete a | [Qué se hace, quién lo sostiene y qué se deja de hacer] |
| Afecta a | [Quién lo va a notar y cómo se le avisa] |
| Votó (PM) | [Nombre] · [AAAA-MM-DD] |
| Siguiente revisión | [AAAA-MM-DD, o «No aplica» si se retira] |

## Estándar de calidad

Para que un Impact Report se considere completo:

- **Basado en datos:** cada conclusión tiene una métrica que la respalda.
- **Anclado en el PRD:** la sección 1 (Criterios comprometidos) se llenó antes de ver los datos, y el criterio de éxito no se ajusta después.
- **Honesto:** si la hipótesis no se cumplió, se dice con la misma claridad que si se hubiera cumplido.
- **Accionable:** cada conclusión lleva a una recomendación concreta: que siga, que se ajuste o que se retire.
- **Compartido:** se distribuye como se explica más abajo.

## ¿Qué hacer si los eventos de analytics no están instrumentados?

El [Release Checklist](release-checklist.md) requiere que los eventos de analytics estén instrumentados y validados antes del release. Si esto no sucedió, hay dos escenarios:

**Si se detecta antes del release:**
El Release Checklist bloquea el deploy hasta que estén instrumentados. EM es responsable de instrumentarlos; Data & Analytics es responsable de validarlos en staging antes de dar el visto bueno.

**Si se detecta después del release:**
Data & Analytics documenta qué datos no están disponibles y usa proxies cualitativos (tickets de soporte, feedback de Customer Success) para completar el Impact Report en la medida posible. El reporte se marca como **"Incompleto, sin datos cuantitativos"**. Se abre una tarea en la herramienta de gestión para instrumentar los eventos faltantes en el siguiente Sprint.

> Si falta instrumentación, algo falló en el proceso además del release. Anótalo como aprendizaje para el siguiente Opportunity Mapping.

## ¿Cómo se comparte el Impact Report?

### Resumen · todo el equipo

Data & Analytics publica un resumen en el canal de producto dentro de los 3 días hábiles posteriores a completar la medición. El formato es:

_"Lanzamos [nombre del feature] el [fecha]. [Se cumplió / No se cumplió / Se cumplió parcialmente] la hipótesis. [Una oración con el aprendizaje principal]. [Link al Impact Report completo]."_

### Análisis completo · (PM + PD)

Si el resultado fue negativo, si se va a retirar algo o si hay ajustes que requieren alineación, PM convoca una reunión de revisión. Si el resultado fue positivo y no hay decisiones pendientes, la entrega es asincrónica.

### Cierre del loop · Opportunity Mapping

Data & Analytics lleva estos aprendizajes a la siguiente sesión de Opportunity Mapping, como evidencia. Si el análisis reveló nuevas oportunidades, ya estarán registradas en el OST. Si refutó hipótesis que afectan iniciativas en curso, PM evalúa si hay ajustes al plan del trimestre.

## Ejemplo · Vista de marchantes con adeudo crítico en el reporte de cobro

_Es un ejemplo inventado, con el reporte completo de una iniciativa hipotética._

---

### Metadatos

- Iniciativa: Vista de marchantes con adeudo crítico en el reporte de cobro
- Fecha de release: 2026-04-15
- Fecha del reporte: 2026-04-22 (7 días post-release, enfoque continuo)
- Responsable: Data & Analytics
- Enfoque de medición: Continuo

---

### 1 · Criterios de éxito comprometidos (del PRD)

| Criterio comprometido | Métrica asociada | Evento de analytics | Meta | Estado |
| --- | --- | --- | --- | --- |
| 40% de administradores que usan el reporte acceden a la vista de adeudos en su primera semana | % de usuarios únicos que abren la vista / total que abren el reporte | `delinquent_view_opened` | 40% | Parcial (38%) |
| Reducción de tickets de "cómo identifico a los marchantes con adeudo" en un 30% | Volumen de tickets con esa categoría en Customer Success | Reporte manual de Customer Success | -30% | Cumplido (-33%), preliminar |

---

### 2 · Hipótesis original

_Si el administrador puede identificar rápidamente a sus marchantes con adeudo más crítico en una vista dedicada, reducirá el tiempo que dedica a conciliar manualmente y aumentará la probabilidad de que tome acción de cobro, lo que mejora la percepción de valor de la plataforma y reduce el riesgo de churn. Hipótesis causal documentada en D1: este feature contribuye al Outcome del trimestre porque la confianza en los datos de cobro es condición necesaria para que el administrador use la plataforma como herramienta de gestión._

---

### 3 · Métrica principal

| Métrica | Valor antes | Valor actual (7 días) | Variación |
| --- | --- | --- | --- |
| % de administradores que abren la vista de adeudos / total que abren el reporte | 0% (no existía) | 38% | +38 pp |

---

### 4 · Métricas complementarias

| Métrica | Valor antes | Valor actual | Variación |
| --- | --- | --- | --- |
| Tickets "cómo identifico a los marchantes con adeudo" | 3 por semana (12 en las últimas 4 semanas) | 2 en los primeros 7 días post-release | -33% (tendencia positiva, necesita más tiempo) |
| Tiempo promedio en el reporte de cobro | 4.2 min | 3.1 min | -26% |

---

### 5 · Análisis del resultado

La adopción de la vista (38%) está cerca del 40% comprometido. Con solo 7 días es una buena señal, pero hay que volver a medir a los 30 para confirmar retención. El tiempo en el reporte bajó 26%, lo que sugiere que los administradores encuentran lo que buscan más rápido.

El segmento que más adoptó la vista son los tianguis con más de 50 puestos: la abrió el 61% de esos administradores, contra 22% en los tianguis con menos de 20 puestos. Parece que la vista le sirve más a quien maneja más adeudos. Era de esperarse, y ahora hay datos.

---

### 6 · Feedback cualitativo

Customer Success reporta que los tickets sobre "cómo identificar a los marchantes con adeudo" bajaron, pero aparecieron preguntas nuevas sobre cómo exportar la lista de adeudos a Excel. Esto no era parte del feature inicial. Tres administradores comentaron espontáneamente que "por fin pueden preparar el reporte para la asamblea más rápido".

---

### 7 · Conclusiones y recomendaciones

- **¿Se cumplió la hipótesis?** Parcialmente. La adopción quedó cerca del objetivo, los tickets bajaron aunque es pronto para confirmarlo, y el tiempo en el reporte sí se redujo.
- **¿Qué recomienda este reporte?** Que se ajuste: agregar la exportación a Excel de la lista de adeudos, que ya están pidiendo.
- **¿Qué cuesta sostenerlo?** Cerca de 2 horas al mes, casi todas en responder dudas de soporte.
- **¿Genera nuevas oportunidades en el OST?** Sí. "El administrador necesita presentar el estado de cobro a su asamblea de forma profesional" se agrega como sub-oportunidad en el árbol del Q3.

---

### 9 · Voto de cierre

| Campo | Valor |
| --- | --- |
| Decisión | Se ajusta |
| Se apoya en | 38% de adopción en 7 días y menos tickets del tema. Es direccional: falta medir a 30 días |
| Compromete a | Agregar la exportación en el siguiente Sprint. La sostiene Ingeniería. Se pospone el filtro por pasillo |
| Afecta a | Administradores que ya usan la vista. Customer Success les avisa |
| Votó (PM) | Laura · 2026-04-24 |
| Siguiente revisión | 2026-05-22 |
