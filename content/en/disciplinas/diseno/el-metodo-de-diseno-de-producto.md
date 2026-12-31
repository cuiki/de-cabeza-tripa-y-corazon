# The Product Design method

*Section of the [Product Design Playbook](#/disciplinas/diseno)*

How a piece of design gets worked on from start to finish. It's organized with the same structure as X-Workflow, Engineering's method, which inspired it. The principles are in [Philosophy and principles](#/disciplinas/diseno/filosofia-y-principios).

## The cycle: how design moves through it

The Development Framework's [RACI](#/desarrollo/matriz-de-responsabilidades-raci-por-fase) says what each role does in each phase. This is the summary of what PD does. If something doesn't match, the RACI wins.

| Phase | What PD does | RACI |
| --- | --- | --- |
| D1 · Discover | Brings direct evidence and insights from users, and hands them to Data and Analytics before Opportunity Mapping. Doesn't decide what gets built. | R |
| D2 · Design | Writes the [Design Brief](#/plantillas/product-design-brief) when the phase opens: defines how to approach the problem, states the design bets and sets off the research. Runs the research that validates them. When the Findings Report closes, writes the [Design Spec](#/plantillas/product-design-spec) together with EM, who writes the RFC. Works with PM on the kick-off. | R |
| D3 · Develop | Runs the two required design reviews: the first in the Product Jam, with the first version that works, and the second at the end. If the design wasn't respected by then, the feature doesn't go into deployment. Decides what the design hadn't planned for. | R |
| D4 · Deploy | Verifies that the final implementation respects the design standard before the release. Completes the design review in the Release Checklist. | R |
| D5 · Demonstrate | Analyzes, with data and interviews, whether the solution needs iterations. Brings the qualitative reading to the Impact Report. | R |

In D2 there are three Rs, each on their own part. PD is the only author of the Brief and of the Design Spec. PM and Data and Analytics make sure the bets and the solution serve the JTBD without the scope growing on its own. Both documents get approved in the kick-off, with the Findings Report as evidence that the bets were validated.

### The controls that are PD's

- **D1→D2:** *"You don't commit to a solution without evidence."* Without an approved PRD there's no point in approving the Design Brief. Prototyping to understand the problem is fine.
- **D2→D3:** Kick-off. The drafts can be written at the same time and the approvals go in order: the approved Brief sets off the research, the published Findings Report sets off the Spec, and the Spec and the RFC get approved in the kick-off. All four have to be published in the D2 subpage before the kick-off. With low uncertainty, the [light D2](#/desarrollo/la-bifurcacion-discovery-vs-delivery) applies: only the RFC and the Spec.
- **D3→D4:** Double design review. Between one and the other, an agent compares every change against the written rules. PD looks after what those rules can't see.
- **D4→D5:** it's "Done" when the data confirms the JTBD. PD declares it when the evidence validates the hypothesis. Handing over the design doesn't count yet.

### Before you ask AI for options

With ten well-made screens in front of you, it's easy to keep the one you like best and find the reason afterwards. That's why, before asking for the first one, PD writes three conditions:

1. **What the person has to get done, and in what moment.** _Example: the collector records a payment standing up, with one hand and a weak signal._
2. **Which rule doesn't get broken.** A business, design system or accessibility rule. _Example: the late fee shows before charging._
3. **What rules it out from the start.** _Example: if the amount has to be typed twice, it's out._

They're kept with the exploration, with their date, and every option gets checked against all three. If none of them meets the conditions, change what you asked for. If you're drawn to one that doesn't, check whether the condition was wrong: fix it in writing, say why and look at all the options again with it.

## The central artifact: the Design Brief and the Design Spec

Almost everything PD documents goes inside the [Initiative Spec](#/desarrollo/el-initiative-spec). There are three groups: what's in the Initiative Spec, the Evidence Engine's research documents and Design's internal tools.

### Inside the Initiative Spec

**PRD (D1).** PD brings evidence, but isn't the author. Their findings go to Data and Analytics before Opportunity Mapping.

**[Design Brief](#/plantillas/product-design-brief) (opens D2).** It's design's strategic document, and it's written before any other in the phase. It defines how to approach the PRD's problem, translates its edges into design language, states the bets the research has to validate and captures principles, tensions and UX risks. When a hard decision comes up, you go back to it. PD is the only author. Without an approved Brief, the Research Plan doesn't get written.

**[Design Spec](#/plantillas/product-design-spec) (closes D2).** It's the handoff to Engineering, and it's written after the Findings Report. It takes in, as decisions already made, only the bets that passed the research; the ones that didn't reopen the Brief. It defines entities, state machine, final flows, rules, edge cases, accessibility, components and copy.

**Design review in the [Release Checklist](#/plantillas/release-checklist) (D4).** PD documents the two design reviews and verifies that the final implementation respects the standard.

**Input to the [Impact Report](#/plantillas/impact-report) (D5).** PD brings the qualitative reading to the report that Data and Analytics consolidates.

### Research documents

The research PD runs produces four documents, and they all belong to the [Evidence Engine](#/evidencia):

| Document | What it's for | When it's used |
| --- | --- | --- |
| [Research Plan](#/plantillas/plan-de-investigacion) | The parent document: objective, methodology, recruiting, logistics and success criteria. | You write it when the question comes up. Without an approved Plan there's no study. |
| [Research Brief](#/plantillas/research-brief) | An attachment to the Plan for each session: script, scripted scenarios, prompts and notes template. | Before each test in the Plan. |
| [Analysis Strategy](#/plantillas/estrategia-de-analisis) | How the data gets processed in 4 steps: review, code, find themes, insights. | As soon as the sessions are done. |
| [Findings Report](#/plantillas/reporte-de-hallazgos) | Verdict per bet (PASS / AMBIGUOUS / FAIL) and overall (Green / Amber / Red). | It's attached to D2 before the kick-off, or to D3 before checkpoint 2. |

If PD facilitated the sessions for something they also designed, [blind analysis](#/guias/analisis-ciegas) is required.

### Design's internal tools

**[Design Review Deck](#/plantillas/design-review-deck) (5 slides).** For the two D3 design reviews and internal critiques. It always has the same thing: (1) the problem, (2) the principles applied, (3) the proposed solution, (4) the hard decisions and why, and (5) what I need from the team. 10 min of presentation at most, and 30 of discussion.

### What isn't a formal artifact

- **Sketches.** They're an internal tool.
- **Moodboards.** They take time and rarely help you decide.
- **Inspiration libraries.** They go in Figma or in a personal note.
- **Loose decision sheets.** Design decisions go in the Design Spec.
- **Separate handoff checklists.** The handoff is already in the design reviews and in the Release Checklist.
- **Research sheets outside the Evidence Engine.** All the research documents go there.

## The operational layer

Design's day-to-day: its rituals, its definition of done and its debt. The [tools](#/disciplinas/diseno/stack-de-herramientas) and [Design's part](#/disciplinas/diseno/papel-en-el-sistema-de-diseno) in the design system also belong to this layer.

### The design rituals

The Development Framework sets the rhythm (3 monthly cycles per quarter, each with a 3-week Sprint and a 1-week cooldown) and the ceremonies for the whole team: Opportunity Mapping, kick-off, Product Jam, double design review and the two cooldown week retrospectives. Design's rituals run in parallel and don't repeat them.

> **The rule:** if after three cycles a ritual hasn't produced decisions, insights or changes in behavior, you drop it. None of them is sacred.

**During the Sprint (3 weeks)**

- **Standup (15 min).** It's the product team's. PD goes like any other role. If Design had its own, it would end up isolated.
- **1:1 PD ↔ PM (45 min, every 3 weeks).** Half is about the Sprint's work, with priorities and blockers. The other half is about PD's growth against the [rubrics](#/disciplinas/diseno/escalera-de-carrera-y-rubricas).
- **Design journal (30 min a week, PD alone).** A block on the calendar to document decisions, record what they learned and prepare the week. Without it, decisions evaporate and there's no material left for the quarterly evaluations.
- **External support (60 min, every two weeks), if there is any.** You work on progress against the rubrics, identify gaps and agree on the next steps. If there's no mentor, it can be mentoring with a designer from the network, or nothing.
- **Agent audit (30 min a week), if you work with them.** PD opens the sample of what their agents did solo and reviews it with the [guide](#/guias/auditar-a-un-agente). Whatever they correct for the second time becomes a design system rule.
- **D3 design reviews (checkpoints 1 and 2).** They're part of the Development Framework's controls. They're here as a reminder that PD already presents their work twice per Sprint to the whole team.

**During the cooldown week (1 week)**

The [Development Framework](#/desarrollo/la-cadencia-sprint-cooldown) already assigns PD the design debt, the components, the visual input for what's coming and the new evidence. These fit into that time:

- **[Informal design critique](#/guias/design-critique) (30 to 45 min, optional).** PD brings work in draft and gets early reactions from developers, Data and Analytics or the mentor. PD gives context, the others ask before they give an opinion, and at the end each one leaves one concrete observation. If there's no draft to show, you cancel it.
- **[Design Debt Review](#/guias/design-debt-review) (60 to 90 min).** PD prioritizes the debt backlog and agrees on what goes into the next cooldown week.
- **Preparing Opportunity Mapping.** In the cooldown week before a quarter starts, PD gathers their evidence (direct observations, tickets, problems spotted in real use) and hands it to Data and Analytics.

**Once a quarter, in the last cooldown week**

- **Evaluation against the rubrics (60 min).** PD's progress against the rubrics for their target level. The next quarter's PDP comes out of this.
- **Review of the function's [metrics](#/disciplinas/diseno/metricas) (45 min).** PD, PM and the external mentor, if there is one.

In total, the rituals take PD between 4 and 5 hours a week, counting the standup and the 1:1, plus the half hour of auditing if they work with agents. That's between 10 and 12% of their time. Under 10%, PD loses touch. Over 20%, they stop producing. It's worth keeping an eye on.

### Definition of done for design

A design is ready to hand off when:

- [ ] It solves a problem documented in an approved PRD (D1 of the Initiative Spec).
- [ ] There's an approved Design Brief (D2) that defines the bets that were validated.
- [ ] There's a published Findings Report, with a verdict per bet.
- [ ] There's a Design Spec (D2) that takes in, as decisions already made, only the bets that passed.
- [ ] It passes the filter of the seven principles. If one wasn't met, the reason is in writing.
- [ ] It uses only design system components, or has its exceptions documented as debt.
- [ ] It has its loading, empty, error and success states defined.
- [ ] It adapts to each screen (phone, tablet, computer) depending on the product's context.
- [ ] It has minimum accessibility validated (contrast, keyboard navigation, semantic hierarchy).
- [ ] It has a clickable prototype that developers can play with.
- [ ] It has the rules for the continuous review written in the Spec.
- [ ] It went through the kick-off (D2→D3).

If one is missing, it isn't ready yet. In a light D2, the Brief and the Report don't apply. This list protects the quality and the developers who are going to implement it.

### Design debt

It's what piles up: visual inconsistencies, patterns that contradict each other, known frictions nobody has solved and sub-components that are out of step with the design system. Technical debt sits in Engineering's backlog, in plain sight. Nobody sees design debt if PD doesn't name it.

**How it's managed.** PD keeps a backlog in the project management tool, with tickets tagged `design-debt`. Anyone can open one. It has a concrete description, where it shows up (screen or flow), impact (high, medium or low) and estimated effort.

**When it's taken care of.** The small stuff, on the spot, if it fits within the limits PD left written on [The table](#/plantillas/la-mesa); an agent can pay it off solo. The rest, every month, in the cooldown week's Design Debt Review. PD prioritizes 3 to 5 items; there's no room for more. If high-impact debt keeps growing over several cooldown weeks, PD raises it as [red flag 5](#/desarrollo/red-flags) in the Process Retrospective. At the end of the quarter they present one page with how many tickets got paid off, how many piled up and the trend.

**Who decides.** If the effort is low or medium, PD decides and does it. If it's high or touches other areas (Engineering, copy, brand), it goes to Opportunity Mapping with its evidence of impact, like any initiative.

**What changes with the design system.** With a [review on every change](#/sistema-de-diseno/revisar-y-corregir), a good part of the debt you spot by eye today gets spotted when it's produced. In the medium term, the system should prevent it.

## How it connects to Development and Evidence

### How research comes in

Research validates or invalidates the bets that design makes. The full practice is in the [Evidence Engine](#/evidencia); here's only PD's part.

**PD facilitates the engine** and owns the research process:

- Applies qualitative methods (concept tests, interviews, unmoderated usability tests).
- Writes the Plan, the Brief, the Strategy and the Report for each study.
- Runs the moderated sessions.
- Organizes the evidence from every area and turns it into insights before Opportunity Mapping.

The other areas bring evidence: Customer Success the customer's continuous voice, Data and Analytics the quantitative data and the triangulation, Engineering the technical feasibility and the PM the defense of rigor.

**How this competency grows.** It's the Research and Evidence dimension in the [rubrics](#/disciplinas/diseno/escalera-de-carrera-y-rubricas):

- **PD I:** attends sessions others run and applies previous reports.
- **PD II:** runs interviews and tests with minimal guidance, and spots their own bias when someone points it out.
- **Senior PD:** designs complete studies, and their reports change the team's decisions.
- **Lead PD:** defines the product's research strategy and builds the muscle in other teams.

When the team matures, PD can design Plans for other teams and teach techniques to Customer Success and to Data and Analytics.

**Which research goes into each phase**

| Phase | Research PD facilitates or runs | Document it produces |
| --- | --- | --- |
| D1 · Discover | Qualitative evidence (interviews, ticket analysis, direct observations), consolidated before Opportunity Mapping. | Findings in D1 (PRD). |
| D2 · Design | Concept test of the prototype, or a small version with a small group, depending on the [route](#/desarrollo/la-bifurcacion-discovery-vs-delivery). | Findings Report attached to D2 before the kick-off. |
| D3 · Develop | Unmoderated usability test when it applies, with the first version that works and before checkpoint 2. | Findings Report in D3. |
| D4 · Deploy | Validation with beta users, if the initiative needs it. | Validation notes in the Release Checklist. |
| D5 · Demonstrate | Qualitative reading of real use. | Qualitative section of the Impact Report. |

Not every initiative calls for formal research in every phase. Apply the Evidence Engine's principle: *"just enough research."*

**When it's done.** You write the Plan when the question comes up and get it approved before you recruit. During the Sprint PD runs the studies, and in the cooldown week they go over the findings that have piled up and consolidate insights with Data and Analytics. If the Plan describes the solution before the question, it's research that starts with the solution ([planning anti-pattern](#/evidencia/anti-patrones-y-red-flags:planning-anti-patterns)) and it gets sent back.

**When PD facilitates something they designed**, there's confirmation bias. Three required measures [reduce it](#/evidencia/ejecucion:reducing-the-facilitator-s-bias):

1. **A silent observer** in each moderated session.
2. **Blind analysis** between facilitator and observer, after the sessions.
3. **Cross-review** of the Report by a peer, before it's presented to the team.

**Where the details are:** [methods](#/evidencia/metodos-disponibles), [anti-patterns](#/evidencia/anti-patrones-y-red-flags), [tools](#/evidencia/stack-de-herramientas) and [connection with the Development Framework](#/evidencia/conexion-con-el-marco-de-desarrollo).

**If this playbook and the Evidence Engine don't match,** the Evidence Engine wins on research methodology. On everything else, the Development Framework wins.

> On the team we care about the value and the relevance of the product we build. That's why we care about how valid and useful the insights we put into it are.

*Inspired by [a post by Dr. Nick Fine](https://www.linkedin.com/posts/drnickfine_youre-building-something-right-now-that-activity-7448301467825942528-szi2).*

### Red flags and the Emergency protocol

Of the 21 [red flags](#/desarrollo/red-flags) in the Development Framework, four fall directly on Design:

- **Red flag 5:** *"Technical and design debt are always out of scope."* The monthly Design Debt Review gives design debt its own window, so it doesn't compete with features.
- **Red flag 12:** *"Someone goes straight to another area to ask for changes without going through the process."* PD sends those requests to Opportunity Mapping: *"That's interesting, bring it to the next OST."* You don't accept design work that doesn't belong to an approved [initiative](#/desarrollo/iniciativas).
- **Red flag 18:** *"Nobody on the team has listened to a user so far this quarter."* PD facilitates the research, so it's their job to notice it first and schedule the next session.
- **Red flag 21:** *"An agent has been corrected on the same thing three times."* If it's a design matter, PD writes the missing rule.

The [Emergency protocol](#/desarrollo/protocolo-de-urgencias) has strict criteria. When it applies, PD can skip parts of the definition of done (for example, the concept test) if the rest of the team agrees. In the next cooldown week there's a required Post Mortem, to see if the emergency was real or if an internal process failed.
