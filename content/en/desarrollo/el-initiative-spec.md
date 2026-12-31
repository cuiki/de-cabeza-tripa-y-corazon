# The Initiative Spec

*Section of [Development Framework](#/desarrollo)*

Each initiative has **a single document**. It's born when the initiative gets approved, and you fill it in by parts: each section gets approved when its phase comes around.

With agents, keeping it to one matters even more. It's what an agent that wasn't in the meeting reads, and if there are two versions, two agents will build two different things.

The [Initiative Spec](#/plantillas/initiative-spec) template has the root page and the records for each phase, ready to fill in.

## Structure

![A file folder with a root page and five tabs. In D1, the PRD. In D2, the Design Brief, the Research Plan, the Findings Report, the RFC and the Design Spec. In D3, the ADR if it applies. In D4, the Release Checklist. In D5, the Impact Report, and the Post Mortem if it applies.](assets/graficos/en/initiative-spec.svg)

It lives inside the initiative's task, in your project management tool. The task holds the status, the owner, the dates and the subtasks.

| Part | What goes in it |
| --- | --- |
| Root page | Executive summary, log and current status of the initiative |
| D1 | PRD: context, evidence, JTBD, product requirements, hypothesis and causal hypothesis, from the Opportunity to the outcome and the NSM |
| D2 | Design Brief (strategy, bets and UX risks), Research Plan, Findings Report, RFC (technical solution) and Design Spec (final solution and handoff to Engineering) |
| D3 | ADR, if it applies |
| D4 | Release Checklist |
| D5 | Impact Report, and Post Mortem if it applies |

## Who prepares and who approves

An agent can write the draft of any section, and several can be written at the same time. Each section says two things at the top: who prepared it, a person or an agent, and who approved it, which is always a person. Until it has the second one, it's a draft and nobody builds on it for production.

## When each section gets approved

| Phase | Responsible | What approves it or sets it off |
| --- | --- | --- |
| D1: Discover | PM / Data and Analytics / PD | Approval of the initiative, in Opportunity Mapping or midway |
| D2: Design (opening) | PD writes the Design Brief · a method consultant reviews it · PM approves · PD writes the Research Plan and does the research | D1 → D2 gate (the approved Brief sets off the research) |
| D2: Design (closing) | PD (Design Spec, the design part) + EM (RFC, the technical part) | The published Findings Report sets off the Spec · The kick-off closes D2 |
| D3: Develop | EM | D2 → D3 gate, which is the kick-off |
| D4: Deploy | EM + Customer Success + PD + Data and Analytics | D3 → D4 gate + D4 start |
| D5: Demonstrate | Data and Analytics + PM | D4 → D5 gate · the closing call says if it stays, gets adjusted or gets retired |

> **Light D2:** in low-uncertainty initiatives, D2 has no opening. You write the RFC and the Design Spec, and they get approved in the kick-off. Whatever takes the Direct route doesn't have an Initiative Spec, just its line in the [team log](#/plantillas/bitacora-del-equipo). See [The Fork](#/desarrollo/la-bifurcacion-discovery-vs-delivery).
