# Tipos de requerimientos y separación de dominios

*Sección de [Marco de Desarrollo](#/desarrollo)*

Una iniciativa tiene un solo problema, pero produce tres tipos de requerimientos, cada uno con su dueño. Cuando cualquier rol levanta cualquier requerimiento, el equipo termina implementando bonito pero equivocado.

## Los tres tipos y sus responsables

![Tres puestos de mercados, uno por tipo de requerimiento. Producto dice qué debe hacer y decide PM. Diseño dice cómo lo usa la gente y decide PD. Técnico dice cómo se construye y decide EM. Cada uno guía al que sigue, y el que sigue le informa de regreso.](assets/graficos/tres-ventanillas.svg)

| Tipo de requerimiento | Qué define | Dueño con autoridad | Documento |
| --- | --- | --- | --- |
| De producto | Qué debe hacer el sistema para resolver el problema | PM | [PRD](#/plantillas/prd) (D1) |
| De diseño / UX | Cómo el usuario interactúa con esa capacidad | PD | Resumen de Diseño + Especificación (D2) |
| Técnicos / no funcionales | Cómo el sistema implementa esa capacidad | EM | [RFC](#/plantillas/rfc) (D2) |

La jerarquía es **Producto → Diseño → Técnico**. Los técnicos sirven a los de diseño, y los de diseño sirven a los de producto. Si se invierte y el EM decide qué se construye, o PD decide qué problemas resolver, el equipo construye con calidad algo que no debió construirse. Es la [señal de alerta 12](#/desarrollo/red-flags): alguien va directo a otra área a pedir cambios sin pasar por el proceso.

> **Regla.** Nadie está subordinado a nadie. Cada dueño tiene la última palabra en su dominio: PD en el diseño, EM en la implementación, PM en el producto. Los demás aportan insumo para mejorar la decisión, y respetan de quién es.

## Requerimientos de producto: qué levanta el PM

Son seis categorías. Todas salen del problema y del JTBD, nunca de la solución, y tienen su propia sección en el PRD (D1).

1. **Funcionales:** qué capacidades debe tener el sistema. *Ejemplo:* "El administrador debe poder cancelar el servicio sin perder el historial de transacciones."
2. **Reglas de negocio:** la lógica comercial específica. *Ejemplo:* "El cobro se inicia al inicio del próximo periodo de facturación tras la activación."
3. **Objetivos de experiencia de usuario (metas de UX):** qué debe lograr el usuario, *sin especificar cómo*. *Ejemplo:* "El administrador debe entender en su primera visita a la sección qué documentos faltan y qué hacer a continuación." Cómo se ve eso le toca a PD.
4. **De datos:** qué información se captura, persiste y muestra. Cómo se modelan las tablas va en el RFC. *Ejemplo:* "Se debe registrar la fecha exacta de cada cambio de estado en el proceso de alta para auditoría."
5. **De cumplimiento:** marcos legales o regulatorios aplicables, y restricciones legales identificadas durante exploración. *Ejemplo:* "El servicio opera bajo el marco regulatorio aplicable; la cédula del proveedor de pagos usa la leyenda acordada con asesoría legal."
6. **De integración:** qué sistemas externos están en juego y qué se intercambia. Los endpoints específicos van en el RFC. *Ejemplo:* "Integración con proveedor externo X para alta de cuentas; integración con servicio Y para firma electrónica."

> **Regla.** Si el PM se encuentra escribiendo "la cancelación debe tener un botón rojo con confirmación modal" o "usar React con Tailwind", está invadiendo el dominio de PD o de EM. Su parte es qué debe hacer el sistema; cómo se ve y cómo se construye son de otros.

## Requerimientos de diseño

PD traduce los requerimientos de producto del D1 a una especificación de experiencia. Van en la Especificación de Diseño (D2):

- Flujos de navegación (qué pantalla lleva a cuál, qué pasos hace el usuario)
- Criterios de interacción (clics máximos, confirmaciones, deshacer)
- Estados visuales (vacío, carga, error, éxito, deshabilitado)
- Accesibilidad (contraste AA, navegación por teclado, lectores de pantalla)
- Comportamiento por dispositivo (celular, tableta, computadora)
- Casos límite de UX (qué se muestra si el endpoint falla, si no hay datos, si la red se cae)

## Requerimientos técnicos

EM traduce los requerimientos de producto (D1) y de diseño (D2) a una especificación técnica. Van en el RFC (D2):

- Arquitectura (qué servicios se tocan, qué se crea nuevo)
- Modelo de datos (tablas, campos, migraciones, índices)
- Endpoints / servicios (qué se expone, qué consume)
- Requerimientos no funcionales (desempeño, escalabilidad, seguridad, observabilidad)
- Estrategia de despliegue (interruptores, marcha atrás, fases)
- Riesgos técnicos y mitigaciones

## Insumo vs autoridad: la dinámica entre roles

Los demás roles sí aportan, pero su aporte es **insumo**. La decisión es del dueño.

- Cuando PD descubre que para que el usuario logre un objetivo necesita además otra capacidad no contemplada en los requerimientos de producto, **informa** al PM. El PM decide si agrega el requerimiento o no de acuerdo al JTBD y al alcance.
- Cuando EM descubre que un requerimiento de producto es técnicamente inviable o desproporcionadamente costoso, **informa** al PM. El PM decide si ajusta el requerimiento o lo mantiene.
- Cuando el PM tiene una idea de cómo debería verse la UI, **informa** a PD. PD decide cómo se diseña.
- Cuando el PM tiene una idea de cómo implementar técnicamente algo, **informa** a EM. EM decide cómo se construye.
- Cuando un agente encuentra algo que cae fuera del dominio de la persona para la que trabaja, **informa** igual que ella: lo deja escrito y el tema sube a quien decide. Mientras tanto sigue con lo demás.

Con la información corriendo en las dos direcciones y la autoridad clara, un equipo pequeño avanza rápido sin sacrificar la calidad de cada disciplina.

## Alcance que crece solo

El alcance que crece solo puede venir de cualquiera: PD que agrega detalles que nadie acordó, EM que mete refactors, el cliente que pide cambios durante D3, el PM que suma ideas a media iniciativa. También de un agente servicial que, ya que andaba por ahí, agregó algo que nadie pidió.

**Solo el PM tiene autoridad para frenarlo o aceptarlo.** Es el guardián del alcance, aunque los requerimientos vengan de todos. Cuando alguien propone agregar algo:

1. El PM evalúa si el agregado se justifica contra el resultado y la evidencia.
2. Si se justifica, el alcance se actualiza formalmente (sección de Alcance explícito del D1) y la decisión se registra en la sub-sección de Decisiones tomadas del Resumen Ejecutivo.
3. Si no se justifica, queda como solicitud para el siguiente Mapeo de Oportunidades (ver Glosario Operativo).

## RACI complementario por tipo de requerimiento

El [RACI por fase](#/desarrollo/matriz-de-responsabilidades-raci-por-fase) dice quién hace qué en cada D. Este lo complementa: dice quién hace qué según el tipo de requerimiento, en cualquier D.

- **R, responsable:** redacta el requerimiento.
- **A, autoridad:** aprueba y decide si hay conflicto.
- **C, consultado:** aporta insumo que el A debe escuchar.
- **I, informado:** recibe el requerimiento terminado para alinear su trabajo.

| Tipo de requerimiento | PM | Data y Analítica | EM | Customer Success | PD |
| --- | --- | --- | --- | --- | --- |
| De producto | A + R | C | C | C | C |
| De diseño / UX | C | C | C | C | A + R |
| Técnicos / no funcionales | C | I | A + R | I | C |

Cada tipo de requerimiento tiene un solo A y un solo R, que pueden ser la misma persona. El insumo de los C no obliga al A. Customer Success es C en los de producto porque conoce al usuario, e I en los técnicos porque necesita saber las restricciones para dar soporte después del lanzamiento.

## Anti-patrones

Estos síntomas dicen que no se está respetando la separación de dominios. Se suman a las [señales de alerta](#/desarrollo/red-flags):

1. **El PRD describe la solución en vez del problema.** Si el D1 menciona componentes de UI, tecnologías o estructura de pantallas, está invadiendo dominios de PD y EM.
2. **La Especificación de Diseño o el RFC redefine el alcance.** Si en D2 aparecen capacidades nuevas que no estaban en los Requerimientos de producto del D1, sin haber pasado por una decisión formal del PM, el alcance se está moviendo sin que nadie lo diga.
3. **El PM prescribe la solución de diseño.** "Quiero un menú desplegable con tres opciones" en vez de "el administrador debe poder elegir entre estos tres modos de operación". La primera le quita autonomía a PD. La segunda es clara y no invade.
4. **EM toma decisiones de producto.** "Decidimos no implementar X porque era complejo" sin que el PM haya aceptado la decisión. EM informa la complejidad; el PM decide si se mantiene o se ajusta.
5. **Un rol salta directamente a otro sin pasar por el PM.** PD pidiéndole a EM cambios no acordados, o EM avanzando con cambios de UX que no consultó con PD. Es la señal de alerta de brincarse el proceso.
6. **Las "ideas" de un rol fuera de su dominio se tratan como decisiones.** Si el PM opina sobre UX, es insumo para PD. Si PD opina sobre alcance, es insumo para el PM.
7. **Dos agentes se ponen de acuerdo entre ellos.** El de Diseño y el de Ingeniería resuelven un choque de alcance sin que PM se entere. El acuerdo puede ser bueno y aun así le falta el voto.
