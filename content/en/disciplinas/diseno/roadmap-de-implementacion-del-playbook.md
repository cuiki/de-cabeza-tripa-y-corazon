# Rolling out the playbook

*Section of the [Product Design Playbook](#/disciplinas/diseno)*

## The first quarter

![A line with three cycles: kick-off, rhythm and calibration. Each one says what happens in the Sprint and what happens in the cooldown week. Before starting, everyone reads the playbook, and principles, levels, rubrics and budget get validated.](assets/graficos/en/primer-trimestre.svg)

### Before you start · last cooldown week of the previous quarter

- PM, leadership and the external mentor, if there is one, **read the whole playbook**.
- **A 90-minute session** among the three: validate principles, levels, rubrics and tool budget, and choose a scenario (Minimum, Recommended or Complete).
- The playbook gets adjusted with that feedback. You end up with a version that's ready to go.
- Each designer's PDP gets decided, in separate, confidential documents.
- The first step of the [design system](#/sistema-de-diseno:which-case-are-you-in), depending on the case you're in, goes into Opportunity Mapping as a candidate initiative. The PM decides if it gets priority over the others in the OST.

### Cycle 1 · Kick-off

#### Sprint (3 weeks)

- **A 60-minute session** to present the playbook to the whole team (PM, PD, Data and Analytics, EM, Customer Success): principles, rubrics, expectations and how it relates to the Development Framework.
- **PD's baseline against the rubrics** for their target level: self-evaluation, PM's review and calibration with the mentor.
- **The quarter's PDP** with 2 to 3 concrete focus areas.
- If PD works with agents, the team **fills in [The table](#/plantillas/la-mesa)** and chooses a single design task for an agent to do solo.
- **Setting up the tools** for the approved scenario (Figma Pro, Maze, Claude, Grok Build, etc.).
- **The internal rituals start** (1:1 PD ↔ PM, design journal, support every two weeks), next to the ceremonies you already have (standup, design reviews in D3, kick-off, Product Jam).
- If the design system went into the OST, PD and EM **start its Initiative Spec** (D1 → D2).

#### Cooldown week (1 week)

- First **Process Retrospective** with the playbook up and running. PD brings what worked and what got in the way.
- First **[Design Debt Review](#/guias/design-debt-review)**.
- First **[audit](#/guias/auditar-a-un-agente)** of what the agent did. All of it, no sample: you're just getting to know each other.
- **Early qualitative evaluation** of PD against the rubrics (green, amber or red on each dimension).

### Cycle 2 · Rhythm

#### Sprint (3 weeks)

- PD completes their first Sprint inside the model: a Design Spec for initiatives in D2, design reviews in D3.
- If the design system is in the OST, it goes on with its D1→D5 cycle.
- The internal rituals are already established.

#### Cooldown week (1 week)

- The Development Framework's two retrospectives.
- If a ritual isn't working, it gets changed or dropped.
- If it's time for **the next quarter's Opportunity Mapping**, PD prepares evidence and hands it to Data and Analytics before the session.

### Cycle 3 · Calibration

#### Sprint (3 weeks)

- The work goes on as usual.
- Ideally, the design system initiative **closes D4 and D5 with its Impact Report**.

#### Cooldown week (1 week), the last one of the quarter

- **Formal evaluation against the rubrics** (60 min): PD's self-evaluation, PM's review and calibration with the mentor.
- **Review of the function's [metrics](#/disciplinas/diseno/metricas)** (45 min), levels 1 and 2.
- PM, leadership and mentor talk about the early signals: *Is the playbook working? Are the PDPs paying off? Is there something deeper to change?*
- If there are deeper changes, a **new version of the playbook** comes out.
- The **next quarter's PDP** gets prepared.

## Triggers for growing

The playbook grows when something happens that calls for it.

### The current PD's development

| Trigger | Action |
| --- | --- |
| PD shows the behaviors of their target level 2 quarters in a row | Formal promotion to the next level |
| PD makes no progress on >50% of the focus areas in their PDP during a quarter | A deeper conversation: adjust the PDP, give more support or step in |
| PD consistently shows PD II level on the Research and Evidence dimension | Hand them, from Data and Analytics, unmoderated usability tests without supervision |
| PD consistently shows Senior PD level on the Research and Evidence dimension | Hand them, from Data and Analytics, the lead on complete qualitative studies (interviews, synthesis, insights) |

### The team's growth

| Trigger | Action |
| --- | --- |
| The 2nd designer arrives | Activate team rituals: a weekly design critique with peer review |
| The 3rd designer arrives | Activate the leadership track or hire an external Design Manager |
| The PM spends >30% of their time managing Design | Consider a dedicated Design Manager or an internal promotion |
| The business approves growing to 2+ products | Rewrite the playbook for several products |

### Technical infrastructure

| Trigger | Action |
| --- | --- |
| The design system goes past 15 components in production | Turn on Chromatic (visual regression testing) in the tools |
| The first visual deviation appears that the semantic auditor didn't catch | Turn on Chromatic even if there aren't 15 components |

### Research and separating roles

| Trigger | Action |
| --- | --- |
| Internal research is no longer enough for the OST's decisions | Evaluate a dedicated UX researcher |
| One person was covering both PM and PD, and the Design function is now independent | Make the separation formal: hire a dedicated PM, or have that person let go of the PM part |

## The general rule

**We only grow when there's a real sign of need.** That avoids two mistakes:

- **Overbuilding.** Hiring a Design Manager before the 3rd designer costs money and creates meetings without producing value.
- **Standing still.** If the triggers have already been met and nobody moves, you get burnout, bottlenecks and resignations.

Every quarter, in the last cooldown week, the PM goes over these tables with leadership and the mentor. If a trigger was met, the action gets scheduled with no further discussion. If not, the playbook stays the way it is.
