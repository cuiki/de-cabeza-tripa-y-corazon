<!-- Copy of content/en/plantillas/prd.md. It's generated with herramientas/skills.js: changes go in the wiki. -->

# PRD

*A Product template · phase D1*

The PRD (Product Requirements Document) defines **the problem and what the solution has to achieve**. It's the D1 subpage of the [Initiative Spec](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/templates/initiative-spec/). Without an approved PRD, nobody commits to a design.

| | |
| --- | --- |
| Who approves it | PM, who is also its main author |
| Who contributes | Data and Analytics helps write it · PD and Customer Success bring evidence · EM reports technical limits · an agent can prepare the draft |
| When it's written | When the initiative gets approved, in [Opportunity Mapping](opportunity-solution-tree.md) or midway |
| What it sets off | The [Design Brief](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/templates/design-brief/), or the [RFC](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/templates/rfc/) and the [Design Spec](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/templates/design-spec/) if uncertainty is low |

> **Rule:** the PRD describes the problem, and the solution stays out. If it mentions UI components, screens or technologies, it's stepping into PD's or EM's domain. Check it more carefully if an agent wrote it, because they tend to get to the solution by the second paragraph.

| Field | Value |
| --- | --- |
| Draft prepared by | [Person or agent] |
| Approved by (PM) | [Name] · [YYYY-MM-DD] |

## Context

[1 or 2 paragraphs: what's happening, since when, who it happens to and why it's worth addressing now.]

## Why now

_For someone who decides without having been in the research. How to prepare it is in the [guide to presenting a decision](explain-a-decision.md)._

- **Why it matters to whoever decides:** [what changes in what that person has to achieve this quarter]
- **What it costs to do nothing:** [how often it happens × what it costs each time] · **how solid it is:** [Confirmed / Supported / Directional / Assumed / Unknown]
- **The first step with what we already have:** [something you can start this week, with today's people and tools]

## JTBD

_The job the user is trying to get done, in Alan Klement's format._

**When** [situation], **I want to** [motivation], **so I can** [outcome].

## Evidence

_Every source is a person, a record or a measurement. What an AI generates doesn't go in this table. The labels for how solid something is are in [Analysis](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/evidence/analysis/#how-solid-is-what-we-know)._

| Source | Type | Specific data | Date | How solid |
| --- | --- | --- | --- | --- |
| [Where it comes from, with a link] | [Quantitative / Qualitative] | [The data, without conclusions] | [YYYY-MM-DD] | [Confirmed / Supported / Directional / Assumed] |

**Who we listened to:** [who on the team talked with someone who lives this problem, and when.]

**What this data doesn't prove:** [the limits of the evidence: sample, method, what's still an assumption.]

## Value hypothesis

If [the user can do something they can't do today], then [what changes for them], resulting in [what we'll observe].

## Causal hypothesis

_It connects the problem with the outcome for the quarter. Without it, the initiative doesn't go into the tree._

"We believe that [user problem] prevents [the behavior the outcome wants to move] because [concrete evidence]. If we solve this problem, [behavior] will improve, which will move the outcome for the quarter."

## Product requirements

_What the system has to do, never how it looks or how it's built. The six categories, with examples, are in [Types of requirements](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/development/types-of-requirements/). If one doesn't apply, mark it "Not applicable."_

| ID | Category | Requirement |
| --- | --- | --- |
| FR1 | Functional | [Which capability the system should have] |
| BR1 | Business rule | [The specific commercial logic] |
| UX1 | User experience goal | [What the user should achieve, without saying how] |
| DR1 | Data | [Which information gets captured, stored and shown] |
| CR1 | Compliance | [The legal or regulatory framework that applies] |
| IR1 | Integration | [Which external system is involved and what gets exchanged] |

## Scope

**In:** [what this initiative commits to solving.]

**Out:** [what someone might expect and won't be done, with the reason.]

_After the kick-off, every scope change goes through the Scope change log in the [Initiative Spec](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/templates/initiative-spec/)._

## Critical assumptions

_What we take as true without having checked it. It's critical if, being false, it brings the initiative down._

| Assumption or missing data | Critical? | Who has it | How we validate it |
| --- | --- | --- | --- |
| [Assumption] | [Yes / No] | [Name, area or "unknown"] | [Method and moment] |

## Success criteria we commit to

| Criterion | Related metric | Analytics event | Baseline | Goal |
| --- | --- | --- | --- | --- |
| [What has to happen] | [How it's measured] | `[event_name]` | [Value and date] | [Value and date] |

> **Rule:** these criteria get copied word for word into the [Impact Report](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/templates/impact-report/). They aren't redefined after seeing the data.

### Counter-metric

_What shouldn't get worse while everything else improves._

- **Metric:** [what we're watching and its value today]
- **Analytics event:** `[event_name]`
- **Alert threshold:** [the value at which we stop and look into it]

### When we stop

_You write it before starting. Later on there's always a reason to go a little further._

- **Signal:** [what we'd have to see, with a number]
- **Date to check it:** [YYYY-MM-DD]
- **Who decides to stop:** [Name]

### Measurement approach

- [ ] **Continuous:** adoption can be measured week by week
- [ ] **Periodic:** the impact takes longer; it's measured at month 1 and month 3

**Justification:** [why this approach.]

## Definition of ready · D1 → D2 gate

- [ ] Causal hypothesis written and tied to the outcome for the quarter
- [ ] Evidence confirmed with at least two independent sources, and none of them is an AI's answer
- [ ] Whoever approves it has already listened to someone who lives the problem
- [ ] JTBD written
- [ ] Product requirements and scope defined
- [ ] Critical assumptions identified, with how they'll be validated
- [ ] Success criteria with a baseline, a goal and an analytics event
- [ ] Counter-metric, stopping rule and measurement approach defined
- [ ] Written down what it costs to do nothing, or that it's unknown
- [ ] RICE score calculated on the Initiative Spec's root page
- [ ] PM defines the track and the route, and approves moving to D2

---

**Sources:** [list of documents, dashboards and sessions, with dates.]
