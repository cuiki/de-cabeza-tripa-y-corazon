# Manual de Diseño de Producto

El Diseño de Producto convierte las necesidades reales del usuario en una solución usable, entendible y deseable, en equilibrio con los objetivos del negocio. Existe para que la gente pueda y quiera usar el producto, además de que funcione.

Este manual describe el oficio: en qué cree, cómo opera y cómo crece. Es el primero de la familia que está completo.

En el sistema, Diseño hace tres cosas:

- Facilita el [Motor de Evidencia](#/evidencia).
- Define la función y la forma de la solución en el [Marco de Desarrollo](#/desarrollo).
- Cuida el oficio, con este manual.

## Qué encuentras aquí

Lo mínimo para que una función de Diseño de Producto opere bien y pueda crecer, sin montarle demasiada estructura a un equipo chico (por ejemplo, un diseñador con un puñado de desarrolladores):

- [Filosofía y principios](#/disciplinas/diseno/filosofia-y-principios). Qué es Diseño de Producto y por qué dominar herramientas de IA es parte del nivel.
- [El método de Diseño de Producto](#/disciplinas/diseno/el-metodo-de-diseno-de-producto). Una operación ligera, alineada a la cadencia Sprint + semana de cierre, con rituales internos que complementan los del Marco de Desarrollo y una auditoría semanal si trabajas con agentes.
- [Herramientas](#/disciplinas/diseno/stack-de-herramientas). Qué trabajos tiene que resolver, qué herramientas sirven hoy para cada uno, cómo entra y cómo sale una, y tres escenarios de costo (mínimo, recomendado, completo).
- [El papel de Diseño en el sistema de diseño](#/disciplinas/diseno/papel-en-el-sistema-de-diseno). Qué decide, qué mantiene y cuándo. El sistema de diseño es de todo el equipo y tiene [su propio documento](#/sistema-de-diseno).
- [Escalera de carrera y rúbricas](#/disciplinas/diseno/escalera-de-carrera-y-rubricas). Cuatro niveles IC (Designer I → Designer II → Senior → Lead), con rúbricas en 6 dimensiones de competencia, incluida IA y Pensamiento de Sistemas, y qué conviene aprender sin agente.
- [Reclutamiento](#/disciplinas/diseno/reclutamiento). Cómo se define el perfil, dónde se busca, las cuatro etapas de entrevista y lo que no se le pide a un candidato.
- [Cultura y liderazgo](#/disciplinas/diseno/cultura-y-liderazgo). Cómo se dan comentarios, cómo se desarrolla a la gente y cuándo se contrata.
- [Métricas](#/disciplinas/diseno/metricas). Cómo contribuye Diseño al resultado del trimestre y cómo se mide la salud de la función.
- [Plan de implementación](#/disciplinas/diseno/roadmap-de-implementacion-del-playbook). El primer trimestre (90 días) y los disparadores para hacer crecer el equipo.
- [Plantillas, guías y anexos](#/disciplinas/diseno/plantillas-guias-y-anexos).
- [Glosario](#/disciplinas/diseno/glosario).

Si vienes de [otro manual](#/disciplinas), estas son sus seis secciones comunes:

| Sección común | En este manual |
| --- | --- |
| Filosofía y principios | [Filosofía y principios](#/disciplinas/diseno/filosofia-y-principios) |
| Operación día a día | [El método de Diseño de Producto](#/disciplinas/diseno/el-metodo-de-diseno-de-producto) |
| Método que aporta a Evidencia y a Desarrollo | [Cómo se conecta con Desarrollo y Evidencia](#/disciplinas/diseno/el-metodo-de-diseno-de-producto:como-se-conecta-con-desarrollo-y-evidencia) |
| Herramientas | [Herramientas](#/disciplinas/diseno/stack-de-herramientas) y [el papel de Diseño en el sistema de diseño](#/disciplinas/diseno/papel-en-el-sistema-de-diseno) |
| Crecimiento profesional | [Escalera de carrera y rúbricas](#/disciplinas/diseno/escalera-de-carrera-y-rubricas) |
| Reclutamiento | [Reclutamiento](#/disciplinas/diseno/reclutamiento) |

## Cómo se lleva con el Marco de Desarrollo

El [Marco de Desarrollo](#/desarrollo) define qué se construye, cuándo y cómo: Dual-Track Agile, jerarquía NSM → Resultado → Oportunidad, ciclos de Sprint (3 semanas) y semana de cierre (1 semana), las 5Ds, la RACI por fase y los controles entre fases.

Este manual dice cómo opera Diseño dentro de él. Si los dos hablan de lo mismo, manda el Marco de Desarrollo. Aquí se cubre lo que ese documento no toca, como el desarrollo de cada diseñador, su papel en el sistema de diseño o la salud de la función.

Está pensado para una organización que ya tiene un producto sólido, con clientes recurrentes, y que se mueve hacia **Product-Led Growth (PLG)**. En ese momento Diseño necesita trabajar con rigor, incorporar gente con claridad y ser confiable de principio a fin.

## Diseño es una función

Este manual trata al Diseño de Producto como una **función** de la organización. Eso cambia las preguntas.

Cuando se ve como puesto, la pregunta es *"¿el diseñador está haciendo bien su trabajo?"*. Es personal, viene cargada y cuesta contestarla con objetividad. Cuando se ve como función, las preguntas son otras:

- ¿Está produciendo el impacto que el negocio necesita?
- ¿Tiene estructura para operar con claridad dentro del Marco de Desarrollo?
- ¿Tiene los procesos, las herramientas y los rituales para trabajar con rigor?
- ¿Quién la ejecuta hoy, y qué necesita esa persona o ese equipo para crecer en ella?

Así se puede evaluar la función aunque cambie la gente, hablar del desarrollo de cada quien con un marco claro y planear contrataciones con criterio.

## Para qué sirve y para qué no

Sirve como:

- Una operación ligera que hoy puede llevar una sola persona, y que crece cuando llegan más diseñadores.
- Una herramienta de liderazgo. Quien lidera producto puede gestionar Diseño con criterio, y los diseñadores ven hacia dónde crecer.
- Un documento que se corrige cuando la realidad desmiente una decisión.

No es:

- Un manifiesto. No defiende una escuela ni una metodología.
- Una copia de Airbnb, Shopify o Spotify. Esos modelos asumen más de 30 diseñadores, y este es para equipos pequeños.
- Una excusa para llenarse de procesos. Cada ritual, herramienta y artefacto pasó por dos preguntas: *"¿esto se justifica en un equipo pequeño?"* y *"¿duplica algo que ya está en el Marco de Desarrollo?"*. Lo que no pasó, no entró.

## Por dónde empezar

| Si eres… | Lee | Si tienes poco tiempo |
| --- | --- | --- |
| PM | Todo, en orden | Esta página, los principios, el método y las rúbricas |
| PD (actual o futuro) | Todo, sobre todo los principios, el método, las rúbricas y cultura. Aparte, el [sistema de diseño](#/sistema-de-diseno) | La rúbrica de tu nivel y los principios |
| Data y Analítica, EM, Customer Success | Esta página, el método y las métricas | El método: cómo opera Diseño dentro del Marco de Desarrollo |

Para que funcione hacen falta tres cosas: validar los [niveles y las rúbricas](#/disciplinas/diseno/escalera-de-carrera-y-rubricas), aprobar el [presupuesto de herramientas](#/disciplinas/diseno/stack-de-herramientas:cuanto-cuesta) y un compromiso visible con los [rituales mínimos](#/disciplinas/diseno/el-metodo-de-diseno-de-producto:los-rituales-de-diseno). Sin ellas, este manual es un documento más.
