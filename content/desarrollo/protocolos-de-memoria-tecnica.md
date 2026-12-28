# Protocolos de Memoria Técnica

*Sección de [Marco de Desarrollo](#/desarrollo)*

Hay dos documentos técnicos que se vuelven obligatorios en ciertos casos:

- **[ADR](#/plantillas/adr) (Architecture Decision Record, o registro de decisión de arquitectura):** cuando cambia el esquema de datos central, se adopta una tecnología nueva o cambia la arquitectura de comunicación entre servicios.
- **[Post Mortem](#/plantillas/post-mortem):** cuando hay un incidente de seguridad o financiero, una caída del sistema, una iniciativa de impacto que no movió la métrica de éxito definida en el PRD, o un agente que hizo algo que llevaba voto y no lo pidió.

Los dos van como sub-páginas de la [Especificación de Iniciativa](#/desarrollo/el-initiative-spec) de su iniciativa.

## Para quién se escriben ahora

Antes se escribían para la persona que iba a llegar en seis meses. Hoy también los lee un agente que llega mañana en la mañana y que no sabe nada de ustedes. Si la decisión no está escrita, va a proponer otra vez lo que ya descartaron, y con muy buenos argumentos.

Por eso cada registro lleva tres cosas que solían quedarse en la plática:

- **Lo que se descartó y por qué.**
- **Hasta cuándo vale.** Una fecha de revisión, o la condición que lo haría cambiar.
- **Quién lo decidió.** Para saber a quién preguntarle si algo ya no cuadra.

Un agente puede escribir el borrador de los dos documentos. El ADR lo aprueba EM, y el Post Mortem lo cierra EM con las personas que estuvieron ahí.
