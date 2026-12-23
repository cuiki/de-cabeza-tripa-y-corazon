# Release Checklist

*Plantilla de todo el equipo · fase D4*

## ¿Qué es el Release Checklist?

Es la lista de lo que tiene que estar hecho antes de un release a producción. Qué es el feature ya está explicado en el [Initiative Spec](#/desarrollo/el-initiative-spec).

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
| Datos Críticos | El release toca pagos, cobro de cuotas, facturación o cualquier dato financiero del administrador |

> **Ejemplo de combinación:** Un bugfix que corrige un error en el cálculo de recargos por cuota vencida es **Silent Release + Datos Críticos**: no lleva materiales de comunicación, pero sí validaciones adicionales de integridad de datos.

> **Quién decide:** Data & Analytics y PM definen ambas dimensiones durante el Kick-off de D4. La decisión se registra en el campo "Tipo de release" del Initiative Spec. Sin este campo completado, el release no puede avanzar.

<!-- plantilla -->

## Información General del Release

Estos campos se completan al inicio de D4 y no cambian:

- **Nombre de la iniciativa:**
- **Link al Initiative Spec:**
- **Nivel de Lanzamiento:** Full Launch / Soft Launch / Silent Release
- **Clasificación de Riesgo:** Estándar / Datos Críticos
- **Responsable del release:**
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
- [ ] Plan de rollback definido y documentado en la herramienta de gestión
- [ ] Sin degradación de performance en módulos existentes

## Sección 2 · Datos Críticos _(solo si la Clasificación de Riesgo es "Datos Críticos")_

**Responsable: EM**

- [ ] Validación de integridad de datos en staging con cuentas de prueba reales
- [ ] Revisión de casos borde: cuentas con muchos registros, cuentas con cero movimientos
- [ ] Confirmación de que los cálculos son correctos, además de "verse bien"
- [ ] ADR redactado si hubo cambios en el modelo de datos
- [ ] Customer Success probó casos de uso críticos con datos reales en staging (usando la URL registrada en la herramienta de gestión)

## Sección 3 · Design Review _(siempre aplica)_

**Responsable: PD**

- [ ] Checkpoint 1 completado (mitad del Sprint): desviaciones detectadas y corregidas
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

La aprobación del release requiere tres confirmaciones documentadas en la herramienta de gestión, **en este orden**. Sin la confirmación anterior, la siguiente no puede ocurrir.

### 1 · EM confirma los checkboxes técnicos

EM confirma en la herramienta de gestión que todos los ítems de la Sección Técnica Base están completados, y los de Datos Críticos si aplica. La confirmación debe incluir evidencia: capturas de staging, resultado de tests, registro del plan de rollback.

> Sin evidencia adjunta, la confirmación no es válida.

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

<!-- /plantilla -->

## Calendario de Release · Timings de Referencia

| Hito | Timing sugerido |
| --- | --- |
| Definición de Nivel de Lanzamiento y Clasificación de Riesgo | Kick-off de D4, antes de producir materiales |
| Deploy a staging + URL registrada en la herramienta de gestión por EM | Al menos 3 semanas antes del release a producción |
| Checkpoint 1 [Design Review](#/guias/design-review) (PD) | Semana 2 del Sprint (mitad) |
| Checkpoint 2 Design Review (PD) | Semana 3 del Sprint (antes de entrar a D4) |
| Fecha límite de materiales Customer Success / Data & Analytics / PD | Al menos 5 días hábiles antes del release a producción |
| Confirmación de EM con evidencia | Al menos 3 días hábiles antes del release |
| Confirmación de Data & Analytics con evidencia | Al menos 2 días hábiles antes del release |
| Aprobación de PM | Al menos 1 día hábil antes del release |
| Release a producción | Fecha fija; no se mueve sin aprobación de PM |
