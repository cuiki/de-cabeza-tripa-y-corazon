# 4 · Stack de herramientas

*Sección de [Playbook: Diseño de Producto](#/disciplinas/diseno)*

Con la IA, las herramientas cambian casi cada semana. Una lista de marcas se vence antes de que el equipo termine de aprendérsela. Por eso esta sección empieza por el trabajo que tu stack tiene que resolver, y los nombres van al final, con su fecha.

## 4.1 · Lo que tu stack tiene que resolver

Cambia de herramienta las veces que quieras. Solo revisa que ninguno de estos trabajos se quede sin resolver:

| Trabajo | Cómo sabes que está resuelto |
| --- | --- |
| **Explorar.** Ver hacia dónde puede ir una idea | Abres varias versiones en una tarde y te cuesta poco tirarlas |
| **Refinar.** Afinar a mano lo que se ve y se siente | Ajustas lo que no alcanzas a explicarle a un agente con palabras |
| **Escribir las reglas.** Que todo se vea y se comporte igual | Un agente las lee y las cumple sin que se las repitas |
| **Construir.** Llevarlo a producción | El agente trabaja con el Design Spec y las reglas, y deja registro |
| **Probar con usuarios.** Saber si le sirve a alguien | Ves a la gente usarlo, y cada hallazgo llega hasta su dato |
| **Recordar.** Encontrar qué se decidió y por qué | Una persona o un agente da con la decisión sin preguntarle a nadie |

## 4.2 · Cómo trabajo yo

Esta es mi forma personal, y la foto es de diciembre de 2026. Toma lo que te sirva.

1. **Empiezo en código.** Hago prototipos en artefactos de Claude y los voy moviendo hasta que la idea llega a un punto suficiente.
2. **En el camino refino algunas pantallas clave en Figma.** Es un ir y venir. Si el producto es nuevo, de esas pantallas le ayudo al agente a sacar las reglas de un sistema de diseño. Si ya está lanzado, uso el sistema que tiene.
3. **Escribo los specs** y me los llevo a Claude Code, que lo construye en forma.

Figma sigue en mi proceso, con un papel bastante más chico que antes. También estoy probando [Dessn](https://www.dessn.com/), que pinta en un canvas el sitio directo de su repositorio. Todavía no sé cómo va a cambiar mi forma de trabajar.

## 4.3 · Cómo entra y cómo sale una herramienta

Cuatro reglas:

1. **Resuelve algo que hoy no puedes.** Aprender una herramienta nueva y mantenerla cuesta tiempo.
2. **Se lleva con tus agentes.** Entre dos opciones que hacen lo mismo, gana la que un agente puede leer y usar.
3. **Sin duplicados.** Si se encima en más de 50% con otra que ya está, una de las dos sale.
4. **Te puedes ir.** Lo que haces adentro sale en un formato que otra herramienta abre, como código o Markdown.

Probar y adoptar se manejan distinto:

- **Probar** no pide permiso, siempre que no le des datos de usuarios ni acceso a producción.
- **Adoptar** una con costo recurrente pide escribir cuatro cosas: qué problema resuelve, cuál de las actuales sale, cuánto cuesta al mes y cuándo termina la prueba. La prueba dura 60 días, y al final se queda o se va.
- **Quién decide:** el equipo de Diseño propone, PM aprueba el costo y el negocio lo financia.
- **Cada trimestre** se revisa el stack con su uso real. Lo que nadie usó, o se usó a menos de 30% de su capacidad, es candidato a salir.

Dos cosas conviene dejarlas fuera desde el principio. Una es Adobe Creative Cloud para casos puntuales de ilustración o de marca, porque Affinity alcanza. La otra es tener varias herramientas de gestión de proyectos al mismo tiempo: el equipo usa una sola, alineada con el [Marco de Desarrollo](#/desarrollo).

## 4.4 · Cuánto cuesta

Los precios cambian y dependen de la región, la moneda y cuánta gente la usa, así que aquí no hay una cotización. Cotiza el día que vayas a decidir y arma tres escenarios:

| Escenario | Qué incluye | Para quién |
| --- | --- | --- |
| Mínimo viable | IA en plan estándar, herramienta de diseño para quien refina, tests async básicos y lo demás en su plan gratuito | Para probar esta forma de trabajar antes de comprometer presupuesto |
| Recomendado | Lo del mínimo y un plan de IA de mayor capacidad para quien más trabaja con agentes | Mejor balance entre costo e impacto |
| Completo | Lo del recomendado, research cualitativo con grabación, y captura y síntesis de pago | Cuando quieres cubrir todos los casos |

Dos decisiones mueven casi toda la cuenta:

- **La capacidad del plan de IA.** Quien construye el [sistema de diseño agéntico](#/disciplinas/diseno/agentic-design-system) choca a cada rato con los límites del plan estándar, y en la práctica no lo termina.
- **Las licencias para inspeccionar diseños.** Hacen falta si Ingeniería todavía construye viendo pantallas. Si recibe prototipos en código y specs, te las ahorras.

La IA y la herramienta de diseño se pagan por persona, así que suben con cada contratación. La de research suele incluir varias licencias y aguanta hasta la primera. Ver y revisar los componentes casi siempre sale gratis.

## 4.5 · Nombres, a diciembre de 2026

Salen de lo que este playbook ha usado y de lo que uso hoy. Antes de escoger una, revisa si sigue siendo buena opción.

| Trabajo | Herramientas |
| --- | --- |
| Explorar | Artefactos de Claude. Gemini como segundo motor. Figma Weave para imágenes |
| Refinar | Figma. Dessn, en prueba. Una herramienta de animación cuando haga falta |
| Escribir las reglas | El repositorio, con Storybook y GitHub Actions para ver y revisar los componentes |
| Construir | Claude Code. Cursor para navegar el código |
| Probar con usuarios | Maze y Userberry. Inflight para la crítica interna |
| Recordar | [Fiel](https://github.com/cuiki/fiel) para las decisiones. Granola y NotebookLM para transcribir y sintetizar |
