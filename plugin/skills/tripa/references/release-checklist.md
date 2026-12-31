<!-- Copia de content/plantillas/release-checklist.md. Se genera con herramientas/skills.js: los cambios van en el wiki. -->

# Lista de Lanzamiento

*Plantilla de todo el equipo · fase D4*

## ¿Qué es la Lista de Lanzamiento?

Es la lista de lo que tiene que estar hecho antes de un lanzamiento a producción. Qué es la función ya está explicado en la [Especificación de Iniciativa](https://cuiki.github.io/de-cabeza-tripa-y-corazon/desarrollo/la-especificacion-de-iniciativa/).

Un agente puede correr las revisiones, juntar la evidencia y dejar listos los borradores de las guías. Las confirmaciones las da una persona.

**Lo que va por la ruta [Directo](https://cuiki.github.io/de-cabeza-tripa-y-corazon/desarrollo/la-bifurcacion/) no usa esta lista.** Le basta su línea en la [bitácora del equipo](https://cuiki.github.io/de-cabeza-tripa-y-corazon/plantillas/bitacora-del-equipo/) y su muestra de auditoría.

## Cómo se clasifica el lanzamiento

Cada lanzamiento se define por dos dimensiones independientes, que Data y Analítica y PM acuerdan durante el arranque de D4. Ambas deben quedar registradas en la Especificación de Iniciativa desde ese momento.

### Dimensión 1 · Nivel de Lanzamiento

Define qué materiales de comunicación se producen. No tiene que ver con el riesgo técnico.

| Nivel | Nombre | Cuándo aplica | Qué incluye |
| --- | --- | --- | --- |
| 1 | Lanzamiento completo | Función nueva o mejora significativa visible para el usuario | Guías de ayuda, recorrido guiado, GIFs o capturas, archivos visuales, campaña de comunicación si aplica |
| 2 | Lanzamiento discreto | Mejora menor visible para el usuario | Notificación en la app o changelog, guía básica si aplica. Sin campaña activa |
| 3 | Lanzamiento silencioso | Cambio técnico sin experiencia nueva visible: correcciones, refactorizaciones, mejoras de desempeño | Sin materiales de comunicación. Customer Success solo comunica si el error afectó a usuarios activos |

### Dimensión 2 · Clasificación de Riesgo

Define qué validaciones técnicas adicionales aplican. No tiene que ver con los materiales.

| Clasificación | Cuándo aplica |
| --- | --- |
| Estándar | La mayoría de lanzamientos. Solo aplica la sección técnica base |
| Datos Críticos | El lanzamiento toca pagos, cobro de cuotas, facturación o cualquier dato financiero del administrador, datos personales o algo legal. También si no se puede deshacer |

> **Ejemplo de combinación:** Una corrección en el cálculo de recargos por cuota vencida es **lanzamiento silencioso + Datos Críticos**: no lleva materiales de comunicación, pero sí validaciones adicionales de integridad de datos.

> **Quién decide:** Data y Analítica y PM definen ambas dimensiones durante el arranque de D4. La decisión se registra en el campo "Tipo de lanzamiento" de la Especificación de Iniciativa. Sin este campo completado, el lanzamiento no puede avanzar.

## Cómo se abre

Todo lanzamiento se abre por pasos: primero al equipo, luego a un grupo chico y al final a todos. Entre un paso y otro se espera a que haya algo que ver.

| | Estándar | Datos Críticos |
| --- | --- | --- |
| **Paso 1 · Al equipo, en el ambiente de pruebas** | Lo abre EM o un agente | Lo abre EM |
| **Paso 2 · A un grupo chico que aceptó probar** | Lo abre EM, o un agente si se puede deshacer hoy | Lo aprueban PM y EM |
| **Qué se espera antes del paso 3** | Que el grupo haya completado la tarea y no haya errores graves | Lo mismo, más un ciclo de cobro completo con los números revisados |
| **Paso 3 · A todos** | Lo aprueba PM. En lanzamiento silencioso basta EM | Lo aprueba PM, con las confirmaciones de EM y Data y Analítica |

Cuánta gente es un grupo chico está en [La mesa](https://cuiki.github.io/de-cabeza-tripa-y-corazon/la-mesa/).

## Información General del lanzamiento

Estos campos se completan al inicio de D4 y no cambian:

- **Nombre de la iniciativa:**
- **Enlace a la Especificación de Iniciativa:**
- **Nivel de Lanzamiento:** Lanzamiento completo / lanzamiento discreto / lanzamiento silencioso
- **Clasificación de Riesgo:** Estándar / Datos Críticos
- **Responsable del lanzamiento:**
- **Quién lo sostiene después:**
- **Fecha para decidir si sigue, se ajusta o se retira:**
- **Grupo chico del paso 2:** _(quiénes son, cuántos, y que ya saben que están probando)_
- **Fecha de despliegue al ambiente de pruebas:** _(registrada en la herramienta de gestión por EM al hacer el despliegue)_
- **URL del ambiente de pruebas:** _(la registra EM en la herramienta de gestión; ahí Customer Success, Data y Analítica y PD prueban la función)_
- **Fecha límite de materiales Customer Success / Data y Analítica / PD:**
- **Fecha de lanzamiento a producción:**

> **Regla:** La fecha de producción y la fecha del ambiente de pruebas se comunican siempre al mismo tiempo. EM registra la URL del ambiente de pruebas en la herramienta de gestión al hacer el despliegue; un mensaje de chat no cuenta.

> **¿Qué es el ambiente de pruebas?** Es una copia del sistema idéntica a producción pero que solo el equipo puede ver. Cuando EM hace el despliegue al ambiente de pruebas, Customer Success, Data y Analítica y PD pueden acceder a esa versión para probar la función, preparar materiales y verificar flujos, tal como lo verá el involucrado en producción.

## Técnica Base _(siempre aplica)_

**Responsable: EM**

- [ ] Función desplegada en el ambiente de pruebas y estable
- [ ] QA funcional completado, sin errores críticos abiertos
- [ ] QA de datos completado: los datos calculados son correctos, además de verse bien
- [ ] Eventos de analítica instrumentados según lo definido en el PRD
- [ ] Data y Analítica validó los eventos de analítica en el ambiente de pruebas
- [ ] Plan para dar marcha atrás documentado en la herramienta de gestión, y alguien ya lo probó en el ambiente de pruebas
- [ ] Sin degradación de desempeño en módulos existentes

## Datos Críticos _(solo si la Clasificación de Riesgo es "Datos Críticos")_

**Responsable: EM**

- [ ] Validación de integridad de datos en el ambiente de pruebas con cuentas de prueba reales
- [ ] Revisión de casos borde: cuentas con muchos registros, cuentas con cero movimientos
- [ ] Confirmación de que los cálculos son correctos, además de "verse bien"
- [ ] ADR redactado si hubo cambios en el modelo de datos
- [ ] Customer Success probó casos de uso críticos con datos reales en el ambiente de pruebas (usando la URL registrada en la herramienta de gestión)
- [ ] Ningún agente puede mover dinero, borrar datos ni avisarles a los usuarios sin una persona

## Revisión de diseño _(siempre aplica)_

**Responsable: PD**

- [ ] Punto de control 1 completado (en el Taller de Producto): desviaciones detectadas y corregidas
- [ ] Lista de la revisión continua sin pendientes, o con los pendientes aceptados como deuda
- [ ] Punto de control 2 completado (cierre de D3): implementación final aprobada contra el diseño aprobado

## Materiales Customer Success _(aplica en lanzamiento completo y lanzamiento discreto)_

**Responsable: Customer Success. Consolida y aprueba Data y Analítica**

- [ ] Guías de ayuda revisadas y listas (con sus preguntas frecuentes)
- [ ] Flujo completo probado desde la perspectiva del involucrado en el ambiente de pruebas _(usando la URL registrada en la herramienta de gestión)_
- [ ] Equipo de Customer Success informado sobre la función, sus casos de uso y los mensajes clave

> En lanzamiento silencioso, Customer Success solo produce materiales si el error o cambio afectó directamente a usuarios activos. En ese caso comunica la resolución de forma breve.

## Materiales Data y Analítica _(solo en lanzamiento completo)_

**Responsable: Data y Analítica**

- [ ] Recorrido guiado configurado en la herramienta de guías dentro de la app y aprobado por PM
- [ ] GIFs o capturas de pantalla del flujo completos y aprobados por PM
- [ ] Archivos visuales de comunicación listos (PD los produce, Data y Analítica los gestiona)
- [ ] Campaña de comunicación lista si aplica al alcance del lanzamiento

## Plan de Comunicación a involucrados

**Responsable: PM**

_Quién necesita enterarse, de qué y cuándo. En lanzamiento silencioso basta con quienes se vean afectados por el cambio._

| Persona o área | Qué necesita saber | Cuándo | Canal |
| --- | --- | --- | --- |
| [Área] | [Qué cambia para ellos] | [Fecha o hito] | [Canal] |

## Resumen del lanzamiento

_Una página para quien va a probar la función en el ambiente de pruebas sin haber estado en el proceso. Se entrega junto con la URL del ambiente de pruebas._

- **Qué es:** [una o dos oraciones, sin lenguaje técnico]
- **Para qué sirve:** [el JTBD del PRD: cuando…, quiero…, así puedo…]
- **Qué esperar al probarlo:** [qué debe pasar, paso por paso]
- **Cómo saber que los datos son correctos:** [qué comparar y contra qué]
- **Qué no incluye todavía:** [lo que quedó fuera de alcance]

## Cadena de Aprobación

Abrir a todos requiere tres confirmaciones documentadas en la herramienta de gestión. **Las dos primeras se pueden dar al mismo tiempo. La de PM va al final**, con las otras dos enfrente. En un lanzamiento silencioso de riesgo Estándar basta la primera.

### EM confirma las casillas técnicas

EM confirma en la herramienta de gestión que todos los ítems de la Sección Técnica Base están completados, y los de Datos Críticos si aplica. La confirmación debe incluir evidencia: capturas del ambiente de pruebas, resultado de pruebas, registro del plan para dar marcha atrás.

> Sin evidencia adjunta, la confirmación no es válida. Un agente la puede juntar. EM la abre y la aprueba.

### Data y Analítica confirma los materiales

Data y Analítica confirma en la herramienta de gestión que los materiales de Customer Success y los de Data y Analítica (si aplica lanzamiento completo) están listos. La confirmación debe incluir evidencia: enlaces a las guías publicadas, capturas del recorrido guiado, enlaces a los archivos.

> Todo lo que viene de Customer Success pasa primero por Data y Analítica antes de llegar a PM. Data y Analítica es responsable de consolidar y validar los materiales de ambas áreas. Sin evidencia adjunta, la confirmación no es válida.

### PM aprueba el lanzamiento

Solo después de recibir las confirmaciones documentadas de EM y Data y Analítica en la herramienta de gestión, PM puede aprobar el lanzamiento. PM no revisa cada ítem; valida que ambos responsables hayan confirmado sus secciones con evidencia.

> Si PM no está disponible, Liderazgo puede autorizar. Nadie más tiene esta autoridad.

### Registro de aprobación

| Paso | Responsable | Evidencia | Fecha | Estado |
| --- | --- | --- | --- | --- |
| Técnica | EM | [Capturas, pruebas, plan para dar marcha atrás] | [AAAA-MM-DD] | [ ] |
| Materiales | Data y Analítica | [Enlaces a guías, recorrido y archivos] | [AAAA-MM-DD] | [ ] |
| Lanzamiento | PM | [Confirmaciones de EM y de Data y Analítica] | [AAAA-MM-DD] | [ ] |

## Calendario de lanzamiento · tiempos de referencia

| Hito | Tiempo sugerido |
| --- | --- |
| Definición de Nivel de Lanzamiento y Clasificación de Riesgo | Arranque de D4, antes de producir materiales |
| Punto de control 1 [revisión de diseño](https://cuiki.github.io/de-cabeza-tripa-y-corazon/guias/revision-de-diseno/) (PD) | En el Taller de Producto, a más tardar a la mitad del Sprint |
| Punto de control 2 revisión de diseño (PD) | Semana 3 del Sprint (antes de entrar a D4) |
| Despliegue al ambiente de pruebas + URL registrada en la herramienta de gestión por EM | En cuanto pasa el punto de control 2 |
| Confirmaciones de EM y de Data y Analítica, con evidencia | Al mismo tiempo, cuando el paso 2 terminó bien |
| Aprobación de PM | Al menos 1 día hábil antes de abrir a todos |
| Lanzamiento a todos | Fecha fija; no se mueve sin aprobación de PM |

Cuánto tiempo pasa entre el ambiente de pruebas y abrir a todos depende de a quién le llega. Son puntos de partida:

| Tipo de lanzamiento | Desde el ambiente de pruebas hasta abrir a todos | Materiales listos |
| --- | --- | --- |
| Lanzamiento silencioso · Estándar | El mismo día, si la sección técnica está completa | No aplica |
| Lanzamiento discreto · Estándar | 3 días hábiles, con el grupo chico usándolo | 1 día hábil antes |
| Lanzamiento completo · Estándar | 2 semanas: una con el grupo chico y otra para que la gente se entere | 5 días hábiles antes |
| Cualquiera con Datos Críticos | Lo que toque arriba, más un ciclo de cobro completo en el grupo chico | 5 días hábiles antes |

Si Customer Success necesita más para prepararse, manda lo que diga Customer Success. Que un agente ya tenga escrita la guía no quiere decir que el equipo de soporte ya la sepa explicar.
