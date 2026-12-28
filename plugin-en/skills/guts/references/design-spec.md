<!-- Copy of content/en/plantillas/product-design-spec.md. It's generated with herramientas/skills.js: changes go in the wiki. -->

# Design Spec

*A Design template · phase D2*

It closes phase D2 and it's what Engineering receives, whether that's people or agents. You write it after the [Findings Report](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/en/plantillas/reporte-de-hallazgos), only with the bets that passed. PD writes it; EM contributes the [RFC](rfc.md).

## [Initiative name and version]

| Field | Value |
| --- | --- |
| Author (design) | [PD · Name] |
| Draft prepared by | [Person or agent] |
| Author (technical, RFC) | [EM · Name] |
| Sign-off | PM (R/A) · Data and Analytics (R) · EM (R) |
| Date | [Month Year] |
| Version | [1.0] |
| Status | [Draft · Approved in the kick-off] |
| Based on | PRD · D1 subpage · Design Brief · D2 subpage · [Findings Report](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/en/plantillas/reporte-de-hallazgos) |
| Audience | Engineering, QA, Design |
| Subpage | [Initiative Spec](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/en/desarrollo/el-initiative-spec) · D2 (closing) |

### Executive summary

[1 paragraph. What gets built, for which problem, and which bets from the Brief were validated and come in here as firm decisions.]

### Validated bets

[A compact table. Each bet from the Brief with its verdict from the Report and how it shows up in this solution. They're only cited here; the justification is in the Brief.]

| Bet from the Brief | Verdict | How it shows up here |
| --- | --- | --- |
| A1 · [short name] | [Pass · Pass with a fix · Pivot] | [How it shows up concretely in the solution] |
| A2 · [...] | [...] | [...] |
| A3 · [...] | [...] | [...] |

> Bets with a "Fail" verdict don't appear here, because they reopened the Brief.

### Entity model

[Entities, attributes, relationships. A diagram if it helps.]

#### Entity 1: [Name]

[Description. Key attributes.]

| Attribute | Type | Description |
| --- | --- | --- |
| [attribute 1] | text / list / yes or no | [description] |
| [attribute 2] | [...] | [...] |

#### Entity 2: [Name]

[...]

#### Relationships between entities

[A diagram or a written description.]

### State machine

[If the main entity has states that change over its life, model them here. If it doesn't apply, delete the section.]

#### Possible states

| State | Description | Who can change it |
| --- | --- | --- |
| [State 1] | [...] | [Actor] |
| [State 2] | [...] | [Actor] |

#### Allowed transitions

[A diagram or a written list. E.g., "Draft → Scheduled (manager). Scheduled → In progress (staff)."]

### Flows by actor

[Final flows for each actor. Sketches or a link to Figma.]

#### Actor 1: [Name]

[Steps of the main flow.]

1. [Step 1]
2. [Step 2]
3. [Step 3]

[Link to Figma · Specific screen]

#### Actor 2: [Name]

[...]

### Behavior rules

[Validation rules, preconditions, postconditions, edge cases.]

- [Rule 1]
- [Rule 2]
- [Rule 3]

### Required UI states

[Loading, empty, error and success for each main screen.]

| Screen | Loading | Empty | Error | Success |
| --- | --- | --- | --- | --- |
| [Screen 1] | [Description] | [Description] | [Description] | [Description] |
| [Screen 2] | [...] | [...] | [...] | [...] |

### Screens and accessibility

| Aspect | Specification |
| --- | --- |
| Screens | [Phone · Tablet · Computer · which ones apply] |
| Keyboard navigation | [Validated · yes/no · what gets validated] |
| Contrast | [WCAG AA · AAA · which one it meets] |
| Semantic structure | [Heading levels, page regions] |

### Motion and microinteractions

[Only if the solution depends on motion to work. If it doesn't apply, delete it.]

### Component anatomy

[New or modified design system components. Tokens. If it's all existing components, a short section that says so.]

| Component | Status | Tokens involved |
| --- | --- | --- |
| [Component 1] | [Existing · Modified · New] | [Tokens] |
| [Component 2] | [...] | [...] |

### Final copy

[Interface copy, error messages, empty states, confirmations.]

| Context | Copy |
| --- | --- |
| [Main button] | "[Copy]" |
| [Validation error] | "[Copy]" |
| [Empty states] | "[Copy]" |

### Edge cases

[What happens when something fails, unexpected conditions, things the user does that nobody planned for.]

| Case | Expected behavior |
| --- | --- |
| [Edge case 1] | [Action] |
| [Edge case 2] | [Action] |

### Instrumentation metrics

[Which events get tracked to validate in D5 that the design works. They connect with the metrics in the PRD. Do this with help from Data and Analytics.]

| Event | When it fires | Metric it feeds |
| --- | --- | --- |
| `[event_name]` | [What sets it off] | [Metric from the PRD] |
| `[event_name]` | [...] | [...] |

### Technical decisions (RFC · EM)

[Endpoints, data model, dependencies, implementation risks. EM writes this section.]

### Rules for the continuous review

[What an agent is going to compare against every change while it's being built. Write only what can be answered with yes or no. The rest gets looked at in the design reviews.]

| Rule | What's correct | What counts as an exception |
| --- | --- | --- |
| [Main button] | [One per screen] | [In the day's collection, it repeats at the end] |
| [Error message] | [Says what happened and what to do] | [None] |
| [...] | [...] | [...] |

**What no rule can review and PD wants to see in person:** [list]

### Definition of done for this Spec

[You check it off at the end, before the kick-off.]

- [ ] Validated bets referenced with their verdict from the Report
- [ ] Entity model documented
- [ ] State machine modeled (if it applies)
- [ ] Flows by actor described, with a link to Figma
- [ ] Behavior rules and edge cases listed
- [ ] Required UI states defined for each screen
- [ ] Screens and accessibility specified
- [ ] Components and tokens listed (from the DS, or documented as debt)
- [ ] Final copy written
- [ ] Instrumentation metrics defined and connected to the PRD
- [ ] Rules for the continuous review written
- [ ] RFC (technical section) written by EM
- [ ] Sign-off: PM (R/A) · Data and Analytics (R) · EM (R)

### Changelog

- v1.0 · [Date] · First version.

### Notes on using the Spec

These things don't go in the Spec, because they're already in another document:

- Why this solution was chosen: Design Brief (bets) and Findings Report.
- Value hypothesis, design principles and open tensions: Design Brief.
- Problem, JTBD and business context: PRD.
- Research method: [Research Plan](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/en/plantillas/plan-de-investigacion) ([Evidence Engine](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/en/evidencia)).

In the Spec, every decision is closed. Whatever is still open at the end of D2 is debt from the Brief.
