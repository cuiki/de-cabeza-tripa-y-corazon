# Herramientas

*Sección del [manual de Diseño de Producto](#/disciplinas/diseno)*

Con la IA, las herramientas cambian casi cada semana. Una lista de marcas se vence antes de que el equipo termine de aprendérsela. Por eso aquí va primero el trabajo que tus herramientas tienen que resolver, y luego qué herramientas sirven hoy para cada uno.

## Lo que tus herramientas tienen que resolver

Cambia de herramienta las veces que quieras. Solo revisa que ninguno de estos trabajos se quede sin resolver:

| Trabajo | Cómo sabes que está resuelto |
| --- | --- |
| **Explorar.** Ver hacia dónde puede ir una idea | Abres varias versiones en una tarde y te cuesta poco tirarlas |
| **Refinar.** Afinar a mano lo que se ve y se siente | Ajustas lo que no alcanzas a explicarle a un agente con palabras |
| **Escribir las reglas.** Que todo se vea y se comporte igual | Un agente las lee y las cumple sin que se las repitas |
| **Construir.** Llevarlo a producción | El agente trabaja con la Especificación de Diseño y las reglas, y deja registro |
| **Probar con usuarios.** Saber si le sirve a alguien | Ves a la gente usarlo, y cada hallazgo llega hasta su dato |
| **Recordar.** Encontrar qué se decidió y por qué | Una persona o un agente da con la decisión sin preguntarle a nadie |

## Herramientas para cada trabajo

Escoge un trabajo y entra a conocerlas. Muchas sirven para más de uno. La lista se revisó en diciembre de 2026: antes de adoptar una, confirma que siga como dice aquí.

<!-- herramientas -->

| Herramienta | Qué hace | Sirve para |
| --- | --- | --- |
| [Figma](https://www.figma.com) | El lienzo para diseñar en equipo. También hace prototipos con IA, y en Specs, que está en beta, escribes la especificación junto al diseño | Explorar · Refinar · Escribir las reglas |
| [Dessn](https://www.dessn.com) | Un lienzo que corre el código real de tu producto. Cambias algo ahí y tu agente recibe el código | Explorar · Refinar · Construir |
| [Paper](https://paper.design) | Un lienzo hecho de HTML y CSS. Tu agente lee y edita lo mismo que tú ves | Explorar · Refinar |
| [Claude Design](https://support.claude.com/en/articles/14604416-get-started-with-claude-design) | Pantallas, prototipos y sistemas de diseño dentro de Claude, y también desde Claude Code | Explorar · Refinar · Escribir las reglas |
| [Inflight](https://inflight.co) | Pones varios prototipos lado a lado, y tu equipo los usa y los comenta. Está en beta, con lista de espera | Explorar · Refinar |
| [Claude](https://claude.ai) | Para pensar una idea, hacer prototipos que funcionan y escribir especificaciones | Explorar · Escribir las reglas |
| [ChatGPT](https://chatgpt.com) | Para pensar una idea, investigar y hacer imágenes | Explorar |
| [Gemini](https://gemini.google.com) | Un segundo motor para comparar respuestas y hacer imágenes | Explorar |
| [Lovable](https://lovable.dev) | Describes una app y te la entrega funcionando. Se conecta con GitHub | Explorar · Construir |
| [Claude Code](https://claude.com/product/claude-code) | Un agente que lee, escribe y prueba código en tu repositorio | Explorar · Construir |
| [Codex](https://openai.com/codex/) | El agente de código de OpenAI. También abre el navegador para revisar lo que hizo | Explorar · Construir |
| [Grok Build](https://cursor.com) | Un editor de código con agentes adentro. Antes se llamaba Cursor | Explorar · Construir |
| [Storybook](https://storybook.js.org) | Enseña cada componente funcionando. Tu agente también lo consulta, con su servidor MCP | Escribir las reglas · Construir |
| [Maze](https://maze.co) | Pruebas de prototipos con usuarios y encuestas, sin que tengas que estar presente | Probar con usuarios |
| [Useberry](https://www.useberry.com) | Pruebas de prototipos, clasificación de tarjetas, prueba de árbol y encuestas | Probar con usuarios |
| [Granola](https://www.granola.ai) | Toma notas de reuniones y entrevistas sin meter un bot a la llamada | Probar con usuarios · Recordar |
| [Gemini Notebook](https://notebook.google.com) | Le subes tus fuentes y contesta con base en ellas. Antes se llamaba NotebookLM | Probar con usuarios · Recordar |
| [Wispr Flow](https://wisprflow.ai) | Dictas en cualquier aplicación, y también toma notas de tus reuniones | Escribir las reglas · Recordar |
| [GitHub](https://github.com) | Guarda el código, las reglas y el porqué de cada cambio | Escribir las reglas · Construir · Recordar |
| [Fiel](https://github.com/cuiki/fiel) | Guarda las decisiones y el contexto del proyecto para que tus agentes los lean. Lo hago yo | Escribir las reglas · Recordar |

[Mira flujos de trabajo de otras personas](#/craft/workflows-de-diseno) para esto.

## Cómo entra y cómo sale una herramienta

Cuatro reglas:

1. **Resuelve algo que hoy no puedes.** Aprender una herramienta nueva y mantenerla cuesta tiempo.
2. **Se lleva con tus agentes.** Entre dos opciones que hacen lo mismo, gana la que un agente puede leer y usar.
3. **Sin duplicados.** Si se encima en más de 50% con otra que ya está, una de las dos sale.
4. **Te puedes ir.** Lo que haces adentro sale en un formato que otra herramienta abre, como código o Markdown.

Probar y adoptar se manejan distinto:

- **Probar** no pide permiso, siempre que no le des datos de usuarios ni acceso a producción.
- **Adoptar** una con costo recurrente pide escribir cuatro cosas: qué problema resuelve, cuál de las actuales sale, cuánto cuesta al mes y cuándo termina la prueba. La prueba dura 60 días, y al final se queda o se va.
- **Quién decide:** el equipo de Diseño propone, PM aprueba el costo y el negocio lo financia.
- **Cada trimestre** se revisan las herramientas según su uso real. Lo que nadie usó, o se usó a menos de 30% de su capacidad, es candidato a salir.

Dos cosas conviene dejarlas fuera desde el principio. Una es Adobe Creative Cloud para casos puntuales de ilustración o de marca, porque Affinity alcanza. La otra es tener varias herramientas de gestión de proyectos al mismo tiempo: el equipo usa una sola, alineada con el [Marco de Desarrollo](#/desarrollo).

## Cuánto cuesta

Los precios cambian y dependen de la región, la moneda y cuánta gente la usa, así que aquí no hay una cotización. Cotiza el día que vayas a decidir y arma tres escenarios:

| Escenario | Qué incluye | Para quién |
| --- | --- | --- |
| Mínimo viable | IA en plan estándar, herramienta de diseño para quien refina, pruebas asíncronas básicas y lo demás en su plan gratuito | Para probar esta forma de trabajar antes de comprometer presupuesto |
| Recomendado | Lo del mínimo y un plan de IA de mayor capacidad para quien más trabaja con agentes | Mejor balance entre costo e impacto |
| Completo | Lo del recomendado, investigación cualitativa con grabación, y captura y síntesis de pago | Cuando quieres cubrir todos los casos |

Dos decisiones mueven casi toda la cuenta:

- **La capacidad del plan de IA.** Quien construye el [sistema de diseño](#/sistema-de-diseno) con agentes choca a cada rato con los límites del plan estándar, y en la práctica no lo termina.
- **Las licencias para inspeccionar diseños.** Hacen falta si Ingeniería todavía construye viendo pantallas. Si recibe prototipos en código y especificaciones, te las ahorras.

La IA y la herramienta de diseño se pagan por persona, así que suben con cada contratación. La de investigación suele incluir varias licencias y aguanta hasta la primera. Ver y revisar los componentes casi siempre sale gratis.
