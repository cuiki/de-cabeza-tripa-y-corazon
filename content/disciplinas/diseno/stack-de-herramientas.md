# 4 · Stack de herramientas

*Sección de [Playbook: Diseño de Producto](#/disciplinas/diseno)*

## 4.1 · Filosofía de tooling

Cualquier herramienta que entre al stack cumple tres reglas:

1. **Mínimo viable.** Entra solo si resuelve un problema concreto que las actuales no pueden resolver. Aprender una tool nueva y mantenerla cuesta tiempo.
2. **AI-first.** Entre dos opciones que hacen lo mismo, gana la que tiene mejor IA o se integra mejor con el flujo de IA.
3. **Sin duplicados.** Si una tool nueva se encima en más de 50% con otra que ya está, una de las dos sale.

## 4.2 · Stack por categoría

### Modelos de IA

- **Claude Pro / Claude Max.** El motor principal de razonamiento. **Pro** para uso diario del equipo de Diseño; **Max** para quien lidere la construcción del Agentic DS (volumen de skills y context loading lo requiere).
- **Gemini Pro.** Gratis con cuenta Google Workspace. Motor complementario.
- **NotebookLM.** Gratis con Google Workspace. Para sintetizar grandes volúmenes de transcripciones, reportes previos, conversaciones con clientes.
- **Granola AI (opcional).** Captura y transcripción de entrevistas con usuarios, stakeholders y reuniones internas. Así puedes escuchar sin tomar notas.

### Research de usuarios

- **Maze.** Herramienta principal de research evaluativo: tests de usabilidad async, surveys, card sorting.
- **Inflight.** Design critique interno asíncrono (en beta y gratis durante 2026).
- **Userberry (opcional).** Tests cualitativos async con grabación de pantalla y video del usuario. Sirve para ver lo que la gente hace sin tener que moderar.

### Sistemas de diseño, UI, prototipado y desarrollo asistido por IA

- **Figma Professional.** Pantallas, especificaciones y handoff.
- **Figma Dev Seats.** Para que el equipo de ingeniería inspeccione diseños correctamente.
- **Cursor Pro.** IDE asistido por IA. PD lo usa para mantener la metadata del Sistema de Diseño, navegar el codebase con asistencia, prototipar en código cuando el método lo amerite.
- **Figma Weave (opcional).** Generación visual asistida con IA: imágenes para marketing, exploraciones de dirección de arte, mockups con contenido realista. No es para el día a día. El plan Professional acumula los credits que no uses.
- **Storybook + GitHub Actions.** Gratis. Para visualización de componentes y CI/CD del DS.
- **Herramienta de animación (free tier).** Animaciones ligeras. Upgrade a plan de pago cuando: varios editores activos, volumen alto de animaciones críticas en producción, o necesidad de features avanzadas.

### Lo que no entra al stack

- **Adobe Creative Cloud.** Para casos puntuales de ilustración o branding alcanza con Affinity.
- **Múltiples herramientas de project management.** Linear, Jira, Asana, etc. al mismo tiempo. El equipo consolida en una sola herramienta de gestión, alineada con el Marco de Desarrollo.

## 4.3 · Cómo dimensionar el costo del stack

Los precios cambian y dependen de la región, la moneda y el número de seats, así que aquí no hay una cotización. Cotiza cada categoría en tu moneda y arma tres escenarios según tu presupuesto y tu madurez.

### Categorías de gasto

| Categoría | Qué cubre | Nota de costo |
| --- | --- | --- |
| Diseño y handoff | Herramienta de diseño (full seats para diseño + dev seats para ingeniería) | Crece por seat con cada hire |
| Modelos de IA | Motor de razonamiento principal (plan estándar para el equipo; plan de mayor capacidad para quien construye el Agentic DS) | Sin el plan de mayor capacidad, construir el Agentic DS choca con los rate limits |
| IDE asistido por IA | Para mantener metadata del sistema y prototipar en código | Crece por seat |
| Research | Herramienta de tests async y, opcionalmente, herramienta de tests cualitativos con grabación | La opción async básica suele incluir varios seats |
| Captura / síntesis | Transcripción de entrevistas y síntesis de grandes volúmenes de texto | Hay opciones gratuitas razonables |
| Componentes y CI | Visualización de componentes + CI/CD del DS | Típicamente gratis en el rango relevante |

### Tres escenarios

| Escenario | Qué incluye | Para quién |
| --- | --- | --- |
| Mínimo viable | Diseño (seats de diseño), modelo de IA en plan estándar, IDE asistido, research async básico, captura/síntesis en tier gratuito, componentes/CI gratis | Para validar el modelo antes de comprometer presupuesto |
| Recomendado | Lo del mínimo + dev seats de la herramienta de diseño + upgrade del modelo de IA al plan de mayor capacidad para quien construye el Agentic DS | Mejor balance impacto/costo |
| Completo | Lo del recomendado + research cualitativo con grabación + captura/síntesis de pago | Cuando se quiere cubrir todos los casos |

### Por qué conviene el Recomendado

Del Mínimo al Recomendado hay dos diferencias:

1. **Dev seats de la herramienta de diseño.** Sin ellos, ingeniería no puede inspeccionar bien los diseños y se rompe el handoff. Un día perdido de un dev cuesta más que el dev seat de todo un año.
2. **Plan de IA de mayor capacidad.** Sin él, construir el Agentic DS choca con los rate limits a cada rato, y en la práctica no se construye.

### Cómo escala

Diseño, IDE e IA se pagan por seat, así que suben con cada hire. La herramienta de research suele incluir varios seats y aguanta hasta el primer hire. Componentes y CI no cambian.

Las herramientas concretas de cada categoría las elige y las cotiza cada equipo.

## 4.4 · Política de adopción y reemplazo de herramientas

Para no acumular SaaS:

- **Aprobación de nueva tool:** cualquier herramienta nueva con costo recurrente requiere documentar (1) qué problema resuelve, (2) qué tool actual queda obsoleta, (3) costo total mensual, (4) periodo de prueba.
- **Periodo de prueba:** 60 días. Al final, se queda o se va.
- **Review trimestral del stack:** al cierre se listan las tools con su uso real. Las que no se usaron, o se usaron a <30% de su capacidad, son candidatas a salir.
- **Quién decide:** el equipo de Diseño propone, el PM aprueba el costo, el negocio lo financia.

---
