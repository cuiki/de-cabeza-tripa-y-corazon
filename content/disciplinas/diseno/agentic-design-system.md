# Agentic Design System

*Sección de [Playbook: Diseño de Producto](#/disciplinas/diseno)*

Un design system agéntico guarda las decisiones de diseño en un formato que una IA puede leer, revisar y ayudar a cuidar. Las ideas de esta página vienen de la serie *Towards an agentic design system*, de Cristian Morales Achiardi. Aquí están resumidas y conectadas con el marco.

La librería de componentes la escoge cada empresa, y también cómo la construye. Lo que sigue aplica con cualquiera.

## La idea: primero la decisión, después el componente

Una decisión de diseño casi siempre vive en la cabeza de alguien: *"este rojo es solo para acciones que no se pueden deshacer"*. Si esa persona no está en la sala, el equipo adivina. Con IA pasa lo mismo y más rápido, porque la IA repite a gran velocidad lo que encuentra, incluidos los errores.

Morales propone escribir cada decisión como un contrato: una regla concreta que se puede leer y comprobar. De ahí salen el componente, el archivo de diseño y la documentación. Cuando algo sale mal, se corrige la regla y el arreglo llega a todos los lugares que la usan.

En un tianguis se vería así:

| En la cabeza de alguien | Escrita como regla |
| --- | --- |
| "El rojo es para cosas delicadas" | El color de peligro se usa solo en acciones que no se pueden deshacer, como cancelar un puesto |
| "Ese botón no va ahí" | Una pantalla lleva un solo botón principal. Si hay dos acciones importantes, la segunda es secundaria |
| "Depende" | Excepción: en el cobro del día el botón principal se repite al final, porque la lista es larga. La aprobó Diseño |

Para cada regla el equipo escribe tres cosas: qué es correcto, qué es incorrecto y qué cuenta como excepción.

## Dos niveles

**Listo para IA.** La IA *usa* mejor el sistema. Encuentra el componente que ya existe, entiende para qué sirve y no inventa otro.

**Agéntico.** La IA además ayuda a *mantenerlo*. Revisa si lo construido respeta las reglas, reporta lo que se desvió y propone el arreglo.

El primero ya sirve por sí mismo. Un equipo se puede quedar ahí el tiempo que quiera.

## Qué necesita la IA para entender el sistema

![A la izquierda, las cuatro capas que lee la IA: valores, intención, mapa e instrucciones. A la derecha, tres escalones de lo que hace: auditar, reportar y componer. El último es un contorno, porque todavía es futuro.](assets/graficos/sistema-agentico.svg)

| Capa | Qué guarda | Pregunta que contesta |
| --- | --- | --- |
| Valores | Colores, espacios y tipografía con nombre y significado (tokens) | ¿Qué valor va aquí? |
| Intención | Para qué es cada componente, cuándo usarlo y cuándo no | ¿Este es el correcto? |
| Mapa | Qué componente usa a cuál | ¿Qué más se mueve si cambio esto? |
| Instrucciones | Cómo debe trabajar la IA dentro del sistema | ¿Por dónde empiezo y qué reviso? |

Cada capa se apoya en la de arriba. Si los valores están desordenados, lo demás hereda el desorden.

**Más contexto no siempre ayuda.** En una entrevista, Morales cuenta que en algunas de sus pruebas los agentes trabajaron mejor con menos instrucciones. Dale a la IA lo que necesita para la tarea y guarda el resto para cuando lo pida.

## Auditar, reportar, componer

Morales ordena la madurez en tres pasos, que llama ARC. Cada uno necesita el anterior.

| Paso | Qué hace la IA | Qué tan probado está, según el autor |
| --- | --- | --- |
| Auditar (*Audit*) | Consulta el sistema y contesta qué hay y cómo se usa | Probado en su proyecto |
| Reportar (*Report*) | Analiza patrones, encuentra deuda y dice qué se está desviando | Validado en su proyecto |
| Componer (*Compose*) | Detecta la desviación y la corrige | Futuro |

En los términos del marco, auditar y reportar los puede hacer un agente [solo](#/personas-y-agentes): se deshacen, nadie de afuera los ve y hay reglas escritas. Corregir también, cuando el arreglo es chico y cabe en los límites que PD dejó en [La mesa](#/plantillas/la-mesa). Cambiar la regla lleva el voto de PD.

### Dos preguntas distintas al revisar

- **¿Existe?** Revisa que el valor usado esté en el sistema. Un color escrito a mano no pasa.
- **¿Significa lo correcto?** Revisa la intención. Un gris pensado para notas al pie, usado en el texto principal, existe y aun así está mal puesto.

Con la primera pregunta, el auditor de Morales encontró 43 problemas. Cuando le agregó la segunda, encontró 64.

## El papel de Diseño

Si el sistema produce algo incorrecto, lo primero es revisar la decisión que se codificó. Por eso el cambio más grande es de responsabilidad: PD responde por las reglas y por lo que sale de ellas.

El ciclo funciona con personas:

1. Alguien de Ingeniería ve algo raro en una pantalla.
2. Corre la revisión para saber si se siguieron las reglas.
3. Si se siguieron, el error está en la regla y le toca a PD.
4. PD la corrige en su origen, y el arreglo llega a todo el producto.

Sin ese ciclo, el sistema repite el mismo error con mucha consistencia.

## Cómo se conecta con el marco

**Con [Evidencia](#/evidencia).** Una regla de diseño es una hipótesis sobre lo que le funciona a la gente. Anota de dónde salió: un estudio, una prueba o el criterio de alguien. Cuando la evidencia cambia, la regla también.

**Con [Desarrollo](#/desarrollo).** Construir el sistema es una iniciativa y compite por capacidad como cualquier otra: pasa por el [Opportunity Mapping](#/plantillas/opportunity-solution-tree), tiene su [Initiative Spec](#/plantillas/initiative-spec) y cierra con su [Impact Report](#/plantillas/impact-report). Lo que sigue (componentes nuevos, ajustes, retiros) se atiende en los Cooldowns, junto al [Design Debt Review](#/guias/design-debt-review). Las desviaciones chicas se corrigen cuando aparecen.

**Con [Disciplinas](#/disciplinas).** Vive en la costura entre Diseño e Ingeniería. Diseño decide las reglas, e Ingeniería decide dónde viven y cómo se revisan en cada cambio.

## Por dónde empezar

Este orden toma el de Morales y lo ajusta a un equipo chico:

1. **Escribe diez reglas.** Las que más repites en los Design Reviews, cada una con lo correcto, lo incorrecto y la excepción.
2. **Ordena los valores.** Nombres por significado ("texto secundario") y un solo lugar donde cambiarlos.
3. **Documenta seis componentes.** Los más usados, con cuándo sí y cuándo no.
4. **Revisa que las reglas se cumplan.** Primero si los valores existen y después si significan lo correcto.
5. **Decide si seguir.** Con lo que encontró la revisión, el equipo sabe si vale la pena el siguiente paso.

Si trabajas en solitario, los tres primeros ya te ahorran explicarle lo mismo a la IA en cada conversación.

**Señales de que está funcionando:** baja el número de desviaciones por ciclo, Ingeniería avanza sin preguntarte por consistencia visual y el sistema cubre más pantallas. En [Métricas](#/disciplinas/diseno/metricas) está cómo se miden.

## Qué tan sólido es esto

Morales mide y publica sus resultados, y por eso su serie es la base de esta página. También hay que leerlos con su tamaño real:

- Vienen de una sola persona: el único diseñador de una empresa chica, con acceso directo al código. Él mismo dice que no tiene la receta para equipos grandes.
- En sus pruebas, 11 corridas en 4 días, la IA encontró los componentes en menos de la mitad del tiempo cuando el sistema estaba preparado, y dejó de pasar algunos por alto. Es una señal que orienta. Falta que otros equipos la repitan.
- El tercer paso, que el sistema se corrija solo, sigue siendo una meta.

Prueba con una parte chica de tu producto y mide antes de invertir más.

## Fuentes

Los textos están en inglés.

1. [Building an AI-ready design system](https://www.designsystemscollective.com/building-an-ai-ready-design-system-35e709f54edf)
2. [Towards an agentic design system](https://www.designsystemscollective.com/towards-an-agentic-design-system-c7e0a6469bb1): los dos niveles, ARC y las pruebas
3. [Design system documentation as structured metadata](https://www.designsystemscollective.com/design-system-documentation-as-structured-metadata-315f62c6eab1): la intención de cada componente
4. [Codebase indexing for design systems agents](https://www.designsystemscollective.com/codebase-indexing-for-design-systems-agents-c0f6b563a39e): el mapa
5. [Agent orchestration for design systems](https://www.designsystemscollective.com/agent-orchestration-for-design-systems-da0f6a5f24fb): las instrucciones
6. [Encoding governance on agentic design systems](https://www.designsystemscollective.com/encoding-governance-on-agentic-design-systems-1a8c70420fec): existir y significar
7. [The human layer in agentic design systems](https://www.designsystemscollective.com/the-human-layer-in-agentic-design-systems-d8f54d1bb2e5): la responsabilidad de quien diseña
8. [What building agentic systems taught me](https://www.designsystemscollective.com/what-building-agentic-systems-taught-me-f09519c21067): lo que cambia en los equipos

También: [la entrevista de Shane P. Williams a Morales](https://www.designsystemscollective.com/you-dont-fix-the-output-you-fix-the-system-cristian-morales-achiardi-on-agentic-design-3892531d7d31), sobre los contratos y el exceso de contexto.
