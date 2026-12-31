# Working glossary

*Section of [Development Framework](#/desarrollo)*

The product team gets a bit of everything: bugs, ideas, requests, initiatives. Sorting it well is the first defense against scope creep and false priorities.

## North Star Metric (NSM)

The business's main indicator. It measures the value the product delivers to the market over time. It's a **lagging indicator**: it confirms the accumulated result of the whole funnel. Product can't take credit for moving it, because it depends on many factors in the funnel.

Leadership and PM define it at the start of each year, and no area can redefine it. In this system's examples, the NSM is the **number of active accounts**.

## Outcome

The specific, measurable user behavior that the Product team commits to changing during a quarter. It's a **leading indicator**: if it moves in the right direction, it predicts that the NSM will improve.

A valid outcome meets these three criteria:

1. The product can cause it directly, without needing Customer Success or Marketing to step in for the behavior to happen;
2. It has a documented causal hypothesis that connects the outcome with the NSM;
3. It has a real baseline and a concrete goal with a date.

It's easy to confuse it with what the team builds (that's an output) or with the NSM.

**Reference formula:** *"Increase / Reduce [observable manager behavior] from [current baseline] to [goal] by [date]."* Use it as a guide.

The examples and the full diagnostic test are in the [Opportunity Solution Tree](#/plantillas/opportunity-solution-tree).

## Output

What the team builds or delivers: a feature, a flow, a screen, a campaign. Building something doesn't guarantee that user behavior changes.

> **Red flag:** If the team defines success as having launched something ("we launched the payments module"), it's measuring outputs. Real success is measured by the change in behavior that the output produced.

## Leading indicator

A metric that predicts a future result. It changes before the result happens, which lets the team correct course in time. The outcome for the quarter should always be a leading indicator.

## Lagging indicator

A metric that confirms a result that already happened. It's good for validating, but it comes too late to decide with. The NSM is a lagging indicator.

## Causal hypothesis

The argument that connects an Opportunity with the outcome, and the outcome with the NSM. It follows this format:

*"We believe that [user problem] prevents [the behavior the outcome wants to move] because [concrete evidence]. If we solve this problem, [behavior] will improve, which will move the outcome for the quarter."*

Every Opportunity in the OST should have its causal hypothesis documented. Without it, the Opportunity can't go into the quarter's tree.

## Aha moment

The specific moment when a user experiences the platform's real value for the first time. Example: a market manager who completes their initial setup and generates their first fee collection report. It's associated with higher 90-day retention.

## Bug

System behavior that differs from what the PRD or the RFC specified as correct.

- **Who reports it:** Anyone on the team, or a user
- **Who validates it:** EM confirms if it's a real bug or expected behavior
- **How it enters the process:** Straight into Engineering's technical backlog, inside the initiative under way or the one for Debt and maintenance. It doesn't wait for Opportunity Mapping.

*Example: "When I generate the fee collection report, the totals don't match the sum of the individual debts." The RFC specified that the totals should be the exact sum of the records. This is a bug.*

*Counterexample: "The export button should be more visible." The approved design didn't specify the button's position as an acceptance criterion. This is a request.*

## Initiative

Work that someone with the call said yes to, and that you'll want to look back on to see if it was worth it. Everything the team does belongs to one. There are four types: Product, Infrastructure, Debt and maintenance, and Support for other areas.

- **Who proposes it:** Anyone on the team, or an agent
- **Who approves it:** Whoever makes the call on outcome, priority and scope in [The table](#/plantillas/la-mesa). It's almost always the PM
- **How it enters the process:** When that person says yes, in Opportunity Mapping or midway

What each type is, its subtypes and what that yes includes is in [Initiatives](#/desarrollo/iniciativas).

*Example: "Customer Success has received five separate requests from managers who want to export the fee collection report to PDF so they can present it to their board. We have the tickets to back it up." There's evidence, and there's a clear JTBD. This can be a Product initiative. Without evidence or a connection to the outcome for the quarter, it would be a request.*

## Request

Something a user or any area asks for that doesn't have enough evidence to be an initiative yet. You take it as a signal.

- **Who receives it:** Any area, or a public feedback channel (e.g., a portal where users see the product roadmap)
- **Where it goes:** To the discovery backlog, available for the next Opportunity Mapping
- **How it enters the process:** It only gets into the plan if whoever makes the call on priority decides to take it on, based on the evidence that's built up, almost always in Opportunity Mapping

*Example: "A manager asked for the side menu to be a different color." There's no evidence that this affects more users or moves the North Star Metric. It goes to the discovery backlog.*

**Sorting rule:** If you can't answer *"which manager problem does this solve, how many users have it, and how does it connect with the outcome for the quarter?"* with concrete evidence, it's a request.

> **Red flag:** When someone takes a request straight to Product Design or Engineering without going through this sorting process, that's [red flag 12](#/desarrollo/red-flags).

## Call

The decision a person makes, with their name on it. In the RACI matrix, it's the A. A complete call says what it's based on, what it commits you to and who it affects. It's explained in [People and agents](#/personas-y-agentes).

## Agent

An AI that gets a goal, takes several steps on its own and delivers a result. It works for a person on the team, who answers for what it does. It can work **solo**, **with a call** or by helping with something that's up to a person.

## Route

The path a piece of work takes depending on what we know and what it costs to be wrong. An initiative can have parts that take different routes. There are four: Direct and Light D2 (delivery track), Ship to learn and Full discovery (discovery track). They're in [The Fork](#/desarrollo/la-bifurcacion-discovery-vs-delivery).

## Change of course

What moved from the plan because someone decided it. It comes with its call: who, what they based it on and since when. You record it in the [Cycle Close](#/plantillas/cierre-de-ciclo).

## Drift

What moved from the plan without anyone deciding it. You record it in the [Cycle Close](#/plantillas/cierre-de-ciclo) so you can ask what happened. Nobody gets graded on it. If it isn't written down who decided it, you put "Not on record" and ask: it could be a change of course that nobody wrote down.

## Team log

Where you keep what was decided, who made the call, what it was based on and what was ruled out. An agent suggests it and a person corrects it. It has its own [template](#/plantillas/bitacora-del-equipo).

## Retire

Taking something out of the product that's no longer used, doesn't solve the problem or costs more than it gives back. It's one of the three possible results of the closing call: it stays, gets adjusted or gets retired.

## Scope creep

The uncontrolled growth of an initiative's requirements once it's already started, without adjusting budget, time or resources. It happens when tasks or features get added without approval, and it ends in delays, extra costs and a tired team.

## What it's called in Spanish

This system was written in Spanish first, and the whole site is also in that language. If you work with a team in Spanish, this is what everything is called there:

| Here | In Spanish |
| --- | --- |
| Discover, Design, Develop, Deploy, Demonstrate | *Descubrir, Diseñar, Desarrollar, Desplegar, Demostrar* |
| Discovery and delivery | *Exploración y construcción* |
| Track | *Carril* |
| Outcome and output | *Resultado y entregable* |
| North Star Metric (NSM) | *Métrica Norte* |
| Leading indicator and lagging indicator | *Indicador adelantado e indicador rezagado* |
| Insight | *Aprendizaje* |
| Feature and request | *Función y solicitud* |
| Backlog | *Pendientes* |
| Roadmap | *Plan del producto* |
| Scope creep | *Alcance que crece solo* |
| Standup | *Junta diaria* |
| Cooldown week | *Semana de cierre* |
| Kick-off | *Arranque* |
| Product Jam | *Taller de Producto* |
| Feedback | *Comentarios* |
| Checkpoint | *Punto de control* |
| Build, pivot, no build | *Construir, cambiar, descartar* |
| Release | *Lanzamiento* |
| Staging | *Ambiente de pruebas* |
| Feature flag and rollback | *Interruptor y marcha atrás* |
| Red flag | *Señal de alerta* |

And the documents:

| Here | In Spanish |
| --- | --- |
| [Initiative Spec](#/plantillas/initiative-spec) | *Especificación de Iniciativa* |
| Opportunity Mapping and [Opportunity Solution Tree (OST)](#/plantillas/opportunity-solution-tree) | *Mapeo de Oportunidades y Árbol de Oportunidades* |
| [Design Brief](#/plantillas/product-design-brief) | *Resumen de Diseño* |
| [Research Brief](#/plantillas/research-brief) | *Ficha de Prueba* |
| [Debrief](#/plantillas/debrief-sintesis) | *Repaso y síntesis rápida* |
| [Design Spec](#/plantillas/product-design-spec) | *Especificación de Diseño* |
| [Engineering Spec](#/plantillas/spec-ingenieria) | *Especificación de Ingeniería* |
| [Design Review](#/guias/design-review) | *Revisión de diseño* |
| [Design Critique](#/guias/design-critique) | *Crítica de diseño* |
| [Design Debt Review](#/guias/design-debt-review) | *Revisión de Deuda de Diseño* |
| [Release Checklist](#/plantillas/release-checklist) | *Lista de Lanzamiento* |
| [Impact Report](#/plantillas/impact-report) | *Reporte de Impacto* |
