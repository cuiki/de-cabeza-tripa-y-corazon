<!-- Copia de content/plantillas/release-checklist.md. Se genera con herramientas/skills.js: los cambios van en el wiki. -->

# Release Checklist

*Plantilla de todo el equipo · fase D4*

## ¿Qué es el Release Checklist?

Es la lista de lo que tiene que estar hecho antes de un release a producción. Qué es el feature ya está explicado en el [Initiative Spec](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/desarrollo/el-initiative-spec).

Un agente puede correr las revisiones, juntar la evidencia y dejar listos los borradores de las guías. Las confirmaciones las da una persona.

**Lo que va por la ruta [Directo](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/desarrollo/la-bifurcacion-discovery-vs-delivery) no usa esta lista.** Le basta su línea en la bitácora y su muestra de auditoría.

## Cómo se clasifica el release

Cada release se define por dos dimensiones independientes, que Data & Analytics y PM acuerdan durante el Kick-off de D4. Ambas deben quedar registradas en el Initiative Spec desde ese momento.

### Dimensión 1 · Nivel de Lanzamiento

Define qué materiales de comunicación se producen. No tiene que ver con el riesgo técnico.

| Nivel | Nombre | Cuándo aplica | Qué incluye |
| --- | --- | --- | --- |
| 1 | Full Launch | Feature nuevo o mejora significativa visible para el usuario | Guías de ayuda, Feature Tour, GIFs o capturas, assets visuales, campaña de comunicación si aplica |
| 2 | Soft Launch | Mejora menor visible para el usuario | Notificación in-app o changelog, guía básica si aplica. Sin campaña activa |
| 3 | Silent Release | Cambio técnico sin experiencia nueva visible: bugfixes, refactorizaciones, mejoras de performance | Sin materiales de comunicación. Customer Success solo comunica si el bug afectó a usuarios activos |

### Dimensión 2 · Clasificación de Riesgo

Define qué validaciones técnicas adicionales aplican. No tiene que ver con los materiales.

| Clasificación | Cuándo aplica |
| --- | --- |
| Estándar | La mayoría de releases. Solo aplica la sección técnica base |
| Datos Críticos | El release toca pagos, cobro de cuotas, facturación o cualquier dato financiero del administrador, datos personales o algo legal. También si no se puede deshacer |

> **Ejemplo de combinación:** Un bugfix que corrige un error en el cálculo de recargos por cuota vencida es **Silent Release + Datos Críticos**: no lleva materiales de comunicación, pero sí validaciones adicionales de integridad de datos.

> **Quién decide:** Data & Analytics y PM definen ambas dimensiones durante el Kick-off de D4. La decisión se registra en el campo "Tipo de release" del Initiative Spec. Sin este campo completado, el release no puede avanzar.

## Cómo se abre

Todo release se abre por pasos: primero al equipo, luego a un grupo chico y al final a todos. Entre un paso y otro se espera a que haya algo que ver.

| | Estándar | Datos Críticos |
| --- | --- | --- |
| **Paso 1 · Al equipo, en staging** | Lo abre EM o un agente | Lo abre EM |
| **Paso 2 · A un grupo chico que aceptó probar** | Lo abre EM, o un agente si se puede deshacer hoy | Lo aprueban PM y EM |
| **Qué se espera antes del paso 3** | Que el grupo haya completado la tarea y no haya errores graves | Lo mismo, más un ciclo de cobro completo con los números revisados |
| **Paso 3 · A todos** | Lo aprueba PM. En Silent Release basta EM | Lo aprueba PM, con las confirmaciones de EM y Data & Analytics |

Cuánta gente es un grupo chico está en [La mesa](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/plantillas/la-mesa).

## Información General del Release

Estos campos se completan al inicio de D4 y no cambian:

- **Nombre de la iniciativa:**
- **Link al Initiative Spec:**
- **Nivel de Lanzamiento:** Full Launch / Soft Launch / Silent Release
- **Clasificación de Riesgo:** Estándar / Datos Críticos
- **Responsable del release:**
- **Quién lo sostiene después:**
- **Fecha para decidir si sigue, se ajusta o se retira:**
- **Grupo chico del paso 2:** _(quiénes son, cuántos, y que ya saben que están probando)_
- **Fecha de deploy a staging:** _(registrada en la herramienta de gestión por EM al hacer el deploy)_
- **URL de staging:** _(la registra EM en la herramienta de gestión; ahí Customer Success, Data & Analytics y PD prueban el feature)_
- **Fecha límite de materiales Customer Success / Data & Analytics / PD:**
- **Fecha de release a producción:**

> **Regla:** La fecha de producción y la fecha de staging se comunican siempre al mismo tiempo. EM registra la URL de staging en la herramienta de gestión al hacer el deploy; un mensaje de chat no cuenta.

> **¿Qué es staging?** Es una copia del sistema idéntica a producción pero que solo el equipo puede ver. Cuando EM hace el deploy a staging, Customer Success, Data & Analytics y PD pueden acceder a esa versión para probar el feature, preparar materiales y verificar flujos, tal como lo verá el stakeholder en producción.

## Sección 1 · Técnica Base _(siempre aplica)_

**Responsable: EM**

- [ ] Feature desplegado en staging y estable
- [ ] QA funcional completado, sin bugs críticos abiertos
- [ ] QA de datos completado: los datos calculados son correctos, además de verse bien
- [ ] Eventos de analytics instrumentados según lo definido en el PRD
- [ ] Data & Analytics validó los eventos de analytics en staging
- [ ] Plan de rollback documentado en la herramienta de gestión, y alguien ya lo probó en staging
- [ ] Sin degradación de performance en módulos existentes

## Sección 2 · Datos Críticos _(solo si la Clasificación de Riesgo es "Datos Críticos")_

**Responsable: EM**

- [ ] Validación de integridad de datos en staging con cuentas de prueba reales
- [ ] Revisión de casos borde: cuentas con muchos registros, cuentas con cero movimientos
- [ ] Confirmación de que los cálculos son correctos, además de "verse bien"
- [ ] ADR redactado si hubo cambios en el modelo de datos
- [ ] Customer Success probó casos de uso críticos con datos reales en staging (usando la URL registrada en la herramienta de gestión)
- [ ] Ningún agente puede mover dinero, borrar datos ni avisarles a los usuarios sin una persona

## Sección 3 · Design Review _(siempre aplica)_

**Responsable: PD**

- [ ] Checkpoint 1 completado (en el Product Jam): desviaciones detectadas y corregidas
- [ ] Lista de la revisión continua sin pendientes, o con los pendientes aceptados como deuda
- [ ] Checkpoint 2 completado (cierre de D3): implementación final aprobada contra el diseño aprobado

## Sección 4 · Materiales Customer Success _(aplica en Full Launch y Soft Launch)_

**Responsable: Customer Success. Consolida y aprueba Data & Analytics**

- [ ] Guías de ayuda revisadas y listas (FAQs incluidas)
- [ ] Flujo completo probado desde la perspectiva del stakeholder en staging _(usando la URL registrada en la herramienta de gestión)_
- [ ] Equipo de Customer Success informado sobre el feature, sus casos de uso y los mensajes clave

> En Silent Release, Customer Success solo produce materiales si el bug o cambio afectó directamente a usuarios activos. En ese caso comunica la resolución de forma breve.

## Sección 5 · Materiales Data & Analytics _(solo en Full Launch)_

**Responsable: Data & Analytics**

- [ ] Feature Tour configurado en la herramienta de guías in-app y aprobado por PM
- [ ] GIFs o capturas de pantalla del flujo completos y aprobados por PM
- [ ] Assets visuales de comunicación listos (PD los produce, Data & Analytics los gestiona)
- [ ] Campaña de comunicación lista si aplica al alcance del lanzamiento

## Plan de Comunicación a Stakeholders

**Responsable: PM**

_Quién necesita enterarse, de qué y cuándo. En Silent Release basta con quienes se vean afectados por el cambio._

| Persona o área | Qué necesita saber | Cuándo | Canal |
| --- | --- | --- | --- |
| [Área] | [Qué cambia para ellos] | [Fecha o hito] | [Canal] |

## Release Brief

_Una página para quien va a probar el feature en staging sin haber estado en el proceso. Se entrega junto con la URL de staging._

- **Qué es:** [una o dos oraciones, sin lenguaje técnico]
- **Para qué sirve:** [el JTBD del PRD: cuando…, quiero…, así puedo…]
- **Qué esperar al probarlo:** [qué debe pasar, paso por paso]
- **Cómo saber que los datos son correctos:** [qué comparar y contra qué]
- **Qué no incluye todavía:** [lo que quedó fuera de alcance]

## Cadena de Aprobación

Abrir a todos requiere tres confirmaciones documentadas en la herramienta de gestión. **Las dos primeras se pueden dar al mismo tiempo. La de PM va al final**, con las otras dos enfrente. En un Silent Release de riesgo Estándar basta la primera.

### 1 · EM confirma los checkboxes técnicos

EM confirma en la herramienta de gestión que todos los ítems de la Sección Técnica Base están completados, y los de Datos Críticos si aplica. La confirmación debe incluir evidencia: capturas de staging, resultado de tests, registro del plan de rollback.

> Sin evidencia adjunta, la confirmación no es válida. Un agente la puede juntar. EM la abre y la firma.

### 2 · Data & Analytics confirma los materiales

Data & Analytics confirma en la herramienta de gestión que los materiales de Customer Success (Sección 4) y los de Data & Analytics (Sección 5, si aplica Full Launch) están listos. La confirmación debe incluir evidencia: links a las guías publicadas, capturas del Feature Tour, links a los assets.

> Todo lo que viene de Customer Success pasa primero por Data & Analytics antes de llegar a PM. Data & Analytics es responsable de consolidar y validar los materiales de ambas áreas. Sin evidencia adjunta, la confirmación no es válida.

### 3 · PM aprueba el release

Solo después de recibir las confirmaciones documentadas de EM y Data & Analytics en la herramienta de gestión, PM puede aprobar el release. PM no revisa cada ítem; valida que ambos responsables hayan confirmado sus secciones con evidencia.

> Si PM no está disponible, Liderazgo puede autorizar. Nadie más tiene esta autoridad.

### Registro de aprobación

| Paso | Responsable | Evidencia | Fecha | Estado |
| --- | --- | --- | --- | --- |
| 1 · Técnica | EM | [Capturas, tests, plan de rollback] | [AAAA-MM-DD] | [ ] |
| 2 · Materiales | Data & Analytics | [Links a guías, tour y assets] | [AAAA-MM-DD] | [ ] |
| 3 · Release | PM | [Confirmaciones 1 y 2] | [AAAA-MM-DD] | [ ] |

## Calendario de Release · Timings de Referencia

| Hito | Timing sugerido |
| --- | --- |
| Definición de Nivel de Lanzamiento y Clasificación de Riesgo | Kick-off de D4, antes de producir materiales |
| Checkpoint 1 [Design Review](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/guias/design-review) (PD) | En el Product Jam, a más tardar a la mitad del Sprint |
| Checkpoint 2 Design Review (PD) | Semana 3 del Sprint (antes de entrar a D4) |
| Deploy a staging + URL registrada en la herramienta de gestión por EM | En cuanto pasa el Checkpoint 2 |
| Confirmaciones de EM y de Data & Analytics, con evidencia | Al mismo tiempo, cuando el paso 2 terminó bien |
| Aprobación de PM | Al menos 1 día hábil antes de abrir a todos |
| Release a todos | Fecha fija; no se mueve sin aprobación de PM |

Cuánto tiempo pasa entre staging y abrir a todos depende de a quién le llega. Son puntos de partida:

| Tipo de release | Desde staging hasta abrir a todos | Materiales listos |
| --- | --- | --- |
| Silent Release · Estándar | El mismo día, si la sección técnica está completa | No aplica |
| Soft Launch · Estándar | 3 días hábiles, con el grupo chico usándolo | 1 día hábil antes |
| Full Launch · Estándar | 2 semanas: una con el grupo chico y otra para que la gente se entere | 5 días hábiles antes |
| Cualquiera con Datos Críticos | Lo que toque arriba, más un ciclo de cobro completo en el grupo chico | 5 días hábiles antes |

Si Customer Success necesita más para prepararse, manda lo que diga Customer Success. Que un agente ya tenga escrita la guía no quiere decir que el equipo de soporte ya la sepa explicar.
