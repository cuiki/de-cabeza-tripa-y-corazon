<!-- Copy of content/en/plantillas/product-design-brief.md. It's generated with herramientas/skills.js: changes go in the wiki. -->

# Design Brief

*A Design template · phase D2*

It opens phase D2. This is where Design says how it's going to approach the problem in the [PRD](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/en/plantillas/prd) and which bets the research has to validate. PD writes it and PM signs it.

## [Initiative name and version]

| Field | Value |
| --- | --- |
| Author | [PD · Name] |
| Draft prepared by | [Person or agent] |
| Method review | [Method consultant · Name] |
| Sign-off | PM (R/A) |
| Date | [Month Year] |
| Version | [1.0] |
| Status | [Draft · Approved] |
| Based on | [PRD · D1 subpage] (link to the document) |
| Audience | Design, PM, EM, Data and Analytics |

### Context on one page

[2 to 3 paragraphs. What the PRD solves, which edge we're going to take on first, why now. Don't copy and paste the PRD; write your own synthesis.]

### Edges of the problem

[The 3 to 5 central edges of the problem, in design language. Each edge names a specific point of friction for the user. If it names a feature, it isn't an edge.]

| # | Edge | How it shows up for the user |
| --- | --- | --- |
| 1 | [Short name] | [How the user lives it] |
| 2 | [...] | [...] |
| 3 | [...] | [...] |

### UX goals

[Which change in behavior we want to bring about. The OST outcome is about the business; these are about use. 3 at most.]

| # | UX goal | How we observe it |
| --- | --- | --- |
| 1 | [Goal] | [Behavioral observable] |
| 2 | [...] | [...] |
| 3 | [...] | [...] |

### Design hypothesis

If the design [general conceptual stance], then the user [observable change], which translates into [measurable effect].

_It's more specific than the PRD's value hypothesis. It connects with the design bets, which come right after._

### Design bets

[This is the most important section of the Brief. Each bet is a stance on how design can go after one edge of the problem. Describe the mechanism, still without a solution. 3 at least, 7 at most.]

| Code | Bet | Edge it goes after | Testable hypothesis |
| --- | --- | --- | --- |
| A1 | [Conceptual mechanism in 1 line] | [Edge #] | We believe that [stance] solves [edge] because [reasoning]. We'll know if [observable]. |
| A2 | [...] | [...] | [...] |
| A3 | [...] | [...] | [...] |

> **Golden rule.**
> A bet says **what** you want to achieve. **How** it looks on screen comes later. "Delivery without a staff app" is a bet. "A QR code that opens a web view" is a solution.

### Design principles

[Decision rules the designer will apply during D2. Each principle translates into concrete decisions in the Design Spec. 7 at most.]

| # | Principle | How it'll be applied |
| --- | --- | --- |
| P1 | [Name] | [The concrete decision it leads to] |
| P2 | [...] | [...] |

### Known tensions and trade-offs

[Tensions between bets, principles or PRD constraints. Decisions the designer will have to make.]

| Tension | Options | Initial leaning |
| --- | --- | --- |
| [Tension 1] | [A vs. B] | [Leaning + reason] |
| [Tension 2] | [...] | [...] |

### UX risks

[What could go wrong with the approach, before you test it. For each risk, a plan B in case the research confirms it.]

| Risk | Plan B if it happens |
| --- | --- |
| [Risk 1] | [Concrete action] |
| [Risk 2] | [...] |

### Insights from previous research

[What we already know: D1 findings, Customer Success tickets, previous interviews. Without this, the bets are guesses.]

- [Insight 1] · [source] · [confirmed / supported / directional]
- [Insight 2] · [source] · [...]
- [Insight 3] · [source] · [...]

### Design constraints

[The ones the Design Spec will have to respect and that come from design: existing components, minimum accessibility, supported platforms. The PRD's constraints are already in the PRD.]

- [Constraint 1]
- [Constraint 2]

### Success criteria from UX

[How we'll know from the research that the design works. Tied to the bets: thresholds and observables. The details of the method go in the Research Plan.]

| Bet | Success threshold | Observable |
| --- | --- | --- |
| A1 | [Threshold] | [How it's measured] |
| A2 | [...] | [...] |

### Open decisions

[What the Brief leaves undecided. It gets closed in the Design Spec or in the research.]

- [Open decision 1]: it closes when [event]
- [Open decision 2]: it closes when [event]

### Changelog

- v1.0 · [Date] · First version.

### Notes on using the Brief

- **2 pages at most.** If it doesn't fit, the problem isn't well framed or the Brief is eating up the Design Spec.
- **7 bets at most.** If you have more, they're written as features. Go up a level of abstraction.
- **No sketches, mockups or data entities.** All of that goes in the Design Spec.
- **Bets written as testable hypotheses.** In the form "we believe that X because Y. We'll know if Z." Otherwise, research can't test them.
- **In order.** The signed Brief sets off the [Research Plan](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/en/plantillas/plan-de-investigacion), and the [Findings Report](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/en/plantillas/reporte-de-hallazgos) sets off the Design Spec.
- **PD chooses the bets.** An agent can propose twenty in a minute. The work is in keeping the five that, if they go wrong, change the decision.
