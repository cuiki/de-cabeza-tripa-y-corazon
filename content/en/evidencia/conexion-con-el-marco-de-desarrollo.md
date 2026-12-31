# How it connects to the Development Framework

*Section of [Evidence Engine](#/evidencia)*

## Mapping to the 5Ds

Each phase of the [Development Framework](#/desarrollo) asks for a different kind of research. The method and the depth of the Plan depend on the phase:

| Phase | Subpage of the Initiative Spec | Research that feeds it | When it happens |
| --- | --- | --- | --- |
| D1 · Discover | PRD | Generative interviews · analysis of Customer Success feedback · analytics · fake doors | Before Opportunity Mapping (ongoing, during the discovery track's cooldown week). |
| D2 · Design | Design Spec / RFC | Concept tests · preference tests · card sorting · a small version with a small group, on the [Ship to learn](#/desarrollo/la-bifurcacion-discovery-vs-delivery) route | Discovery Sprint (3 weeks). |
| D3 · Develop | ADR / detailed design | Unmoderated usability tests (detailed UI validation) | Delivery Sprint, with the first version that works and before checkpoint 2. |
| D4 · Deploy | [Release Checklist](#/plantillas/release-checklist) | Validation with beta users · soft launch | Before the general release. |
| D5 · Demonstrate | [Impact Report](#/plantillas/impact-report) | Post-launch cohort analysis · satisfaction survey · A/B test | 30 days after launch (ongoing) or month 1 + month 3 (periodic). |

![The Evidence Engine does continuous research and feeds three phases: D1 · Discover, D2 · Design and D5 · Demonstrate.](assets/graficos/en/evidencia-y-fases.svg)

## Cadence: Sprint vs. cooldown week

The [Development Framework](#/desarrollo) organizes work in cycles of **3 weeks of Sprint + 1 cooldown week**. Research is assigned differently to each one:

| Stage | Focus of the discovery track | Typical research |
| --- | --- | --- |
| Sprint (3 weeks) | Active initiatives in D1/D2. Concept tests with a prototype, moderated sessions, analysis. | Evaluative and descriptive (concept tests). Analysis of finished studies. |
| Cooldown week (1 week) | Getting the next cycle ready. Going through the feedback that's piled up. A review of the open Plans and an audit of what the agents analyzed. | Generative (exploratory interviews). Triangulating Customer Success tickets with metrics from Data and Analytics. Consolidating insights. |

**Working rule:** the Research Plan gets written when the question comes up, in any week, and it's approved before you recruit. Waiting for the cooldown week made sense when writing it took days.

What does give away research that starts with the solution (a [planning anti-pattern](#/evidencia/anti-patrones-y-red-flags:planning-anti-patterns)) is a Plan that describes the solution before the question. That can happen in any week, and it's the first thing you check when you approve it.

## RACI: who does what in each study

The [Development Framework](#/desarrollo) defines the RACI by phase. For research, it looks like this:

| Role | Responsibility in research |
| --- | --- |
| PD (Product Design) | Facilitates the Evidence Engine. R in D1 and D2. Owns the research process: writes Plans, Research Briefs, Strategies and Reports, runs moderated sessions and draws the insights from what the other areas bring. |
| Data and Analytics (Growth) | R in D1 (quantitative layer). Brings behavioral data and triangulates the qualitative with the quantitative for the facilitator. Takes the consolidated insights to Opportunity Mapping. Under Product-Led Growth, connects measured behavior with qualitative evidence. |
| Customer Success | C in formal research. It's the channel for the voice of the customer: gathers ongoing qualitative feedback, sorts tickets along ethnographic dimensions and recruits the participants. Presents customers' friction in Opportunity Mapping. |
| EM / Engineering | C in D1, R in D3 to D4. Brings an early read on technical feasibility through the Async Cross-Review (see the [RACI by phase](#/desarrollo/matriz-de-responsabilidades-raci-por-fase)). |
| PM (Product Manager) | A in D1. Approves the scope of the Plan when it feeds the OST. Stands up for rigorous evidence under pressure. Makes the decision in the presentation, after discussing it with the team. |

An agent can help in any of these rows, always on someone's behalf. What it does at each stage is on the [Evidence Engine's main page](#/evidencia).

Roles in each session (specific to the Evidence Engine):

- **Facilitator:** runs it. By default: PD.
- **Silent observer:** codes in parallel. It can be Data and Analytics, another PD, or someone from Customer Success who's been trained.
- **Recruiter:** brings in participants. By default: Customer Success.

## What goes into the Initiative Spec, where and when

Every research deliverable has its place in the Initiative Spec:

| Deliverable | Goes to | When |
| --- | --- | --- |
| Generative findings (interviews, ticket analysis) | Subpage D1 (PRD) | Before Opportunity Mapping. |
| [Research Plan](#/plantillas/plan-de-investigacion) | Attached to D1 or D2 (depending on the phase) | At the start of the study. |
| [Findings Report](#/plantillas/reporte-de-hallazgos) (concept test) | Subpage D2 (Design Spec) | When the study closes, before the kick-off. |
| [Findings Report](#/plantillas/reporte-de-hallazgos) (usability) | Subpage D3 (ADR) | When it closes, before checkpoint 2. |
| Post-launch analysis | Subpage D5 ([Impact Report](#/plantillas/impact-report)) | 30 days after launch. |

## Who uses each deliverable

| Deliverable | Main audience |
| --- | --- |
| [Research Plan](#/plantillas/plan-de-investigacion) | PM (approves the scope) · Data and Analytics (validates the hypotheses to test) · PD (runs it) |
| [Research Brief](#/plantillas/research-brief) | PD (runs it) · session observer · recruiter |
| [Findings Report](#/plantillas/reporte-de-hallazgos) | The whole team. Attached to D2 or D5 of the Initiative Spec. |
| Evidence repository | Available to the team, for when questions come up in delivery or in the Impact Report. |

## Development Framework mechanisms the Evidence Engine relies on

The Evidence Engine leans on mechanisms the [Development Framework](#/desarrollo) already has:

- **Opportunity Mapping (D1):** Data and Analytics gathers the research insights and takes them to the quarterly decision.
- **Async Cross-Review:** EM and PD validate each other's proposals. That's how Engineering gets into discovery without blocking it.
- **Kick-off (D2→D3 gate):** for the Design Spec to pass, the Findings Report from the concept test has to be published already. No report, no kick-off.
- **Process Retrospective (cooldown week):** that's where you raise the [research red flags](#/evidencia/anti-patrones-y-red-flags:structural-red-flags).
- **Emergency protocol:** it lets you skip formal research when the Development Framework's strict criteria are met. It's an exception, and it requires a Post Mortem.

## The full cycle: from discovery to the Impact Report

The cycle closes when you compare the research findings with the real results:

![The research in each phase, in order: insights in D1, a concept test with its verdict in D2, usability in D3, beta users or a soft launch in D4 and the Impact Report in D5. At the end, a question: did what the research predicted come true? If it did, it's kept as knowledge in the repository. If it didn't, it's a red flag, it gets reviewed in the cooldown week and the cycle starts again.](assets/graficos/en/ciclo-de-la-evidencia.svg)

This is where you see if the research predicts or guesses. It's also the best audit for an agent that analyzes: compare what it concluded with what ended up happening. If the Impact Reports contradict the predictions again and again, the engine is broken, and the practice is what you have to fix, because changing the documentation won't be enough.
