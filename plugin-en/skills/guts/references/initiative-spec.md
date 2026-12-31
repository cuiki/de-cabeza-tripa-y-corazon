<!-- Copy of content/en/plantillas/initiative-spec.md. It's generated with herramientas/skills.js: changes go in the wiki. -->

# Initiative Spec

*A template for the whole team · phases D1 to D5*

The Initiative Spec is **a single document per initiative**. It's born when the initiative gets approved, in Opportunity Mapping or midway, and it's filled in by parts. An agent can get ahead on drafts; each subpage counts once whoever has the call approves it. Why it works this way is in [The Initiative Spec](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/development/the-initiative-spec/).

This template has the root page and the records that don't have a document of their own. Everything else has its own template and is only linked here.

| Subpage | What it holds | Who fills it in | When it opens |
| --- | --- | --- | --- |
| Root | Summary, metadata, strategic anchor, RICE, log and status | PM | Approval of the initiative |
| D1 · Discover | [PRD](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/templates/prd/) | PM, with Data and Analytics and PD | Approval of the initiative |
| D2 · Design | [Design Brief](design-brief.md), [Research Plan](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/templates/research-plan/), [Findings Report](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/templates/findings-report/), [RFC](rfc.md), [Design Spec](design-spec.md) and the D2 records | PD and EM | D1 → D2 gate |
| D3 · Develop | D3 records and [ADR](adr.md) if it applies | EM | D2 → D3 gate |
| D4 · Deploy | [Release Checklist](release-checklist.md) | EM, Data and Analytics, Customer Success and PD | D3 → D4 gate |
| D5 · Demonstrate | [Impact Report](impact-report.md), and [Post Mortem](post-mortem.md) if it applies | Data and Analytics and PM | D4 → D5 gate |

> **Rule:** a subpage that doesn't apply gets marked "Not applicable," and you say why. If you just leave it blank or it isn't there, it looks like someone forgot.

> **Whatever takes the Direct route doesn't have an Initiative Spec.** One line in the [team log](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/templates/team-log/) is enough. The routes are in [The Fork](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/development/the-fork/).

## Root page

### Executive summary

[2 or 3 paragraphs: what happens today, why it matters and what this initiative proposes. Someone who wasn't in any of the meetings should understand it from this.]

### Metadata

| Field | Value |
| --- | --- |
| Type of initiative | [[Product / Infrastructure / Debt and maintenance / Support for other areas](initiatives.md)] |
| Product owner (PM) | [Name] |
| Technical owner (EM) | [Name] |
| Design owner (PD) | [Name] |
| Measurement owner (Data and Analytics) | [Name] |
| Previous initiative | [Link or "None"] |
| Track | [Discovery · Ship to learn / Discovery · Full discovery / Delivery · Light D2] |
| Why that track | [How much we know · what happens if we're wrong] |
| Start date | [YYYY-MM-DD] |
| Estimated launch date | [YYYY-MM-DD, or in stages] |
| Type of release | [Defined at the start of D4: release level + risk classification] |
| Owner after launch | [Name of the person who maintains it] |
| Date to decide if it stays, gets adjusted or gets retired | [YYYY-MM-DD, set at the start of D4] |

### Strategic anchor

- **NSM:** [metric]
- **Outcome for the quarter:** [from baseline to goal, with a date]
- **Opportunity it solves:** [the problem, in the user's words]
- **Causal hypothesis in short:** [one sentence; the full version goes in the PRD]

### RICE score

| Reach (1 to 10) | Impact (1 to 10) | Confidence (0.5 / 1.0 / 2.0) | Effort (1 to 5) | Score |
| --- | --- | --- | --- | --- |
| [ ] | [ ] | [ ] | [ ] | [(R × I × C) ÷ E] |

**Brief justification:** [one line per variable. Say which piece of data backs it up.]

_The scale for each variable is in the [Opportunity Solution Tree](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/templates/opportunity-solution-tree/), in the part about the RICE score._

### Log and decisions made

_A chronological record, most recent on top. This is where you put decisions, approved scope changes and facts that will help explain a result later._

- **[YYYY-MM-DD] · [What was decided].** Based on: [evidence, and how solid it is]. Ruled out: [what, and why]. Commits us to: [what gets done, what stops getting done, how to go back]. Affects: [who's going to notice, and who talked with them]. **Made the call:** [Name]. Prepared by: [person or agent].
- **[YYYY-MM-DD] · [What happened].** [A fact that will help make sense of a result later.]

### Current status and next steps

- **Phase:** [D1 / D2 / D3 / D4 / D5]
- **Status:** [what's ready and what's missing]
- **Next step:** [action, owner and date]
- **Pending calls:** [what, whose call it is and since when, or "None"]

### For the agent who gets here today

_What someone who wasn't in any meeting needs to know._

- **It can do solo:** [tasks, with the rule they're checked against]
- **Needs a call:** [what, and whose]
- **Already ruled out:** [what, and why]
- **If two sources disagree, this one wins:** [which one, with a link]
- **Left out on purpose:** [what it might think is missing, and why it isn't there]
- **Not known:** [what, and who has it]
- **It leaves a record in:** [where it writes down what it did, what it decided without asking and what it left out]

## D1 · Discover

The content is the [PRD](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/templates/prd/), which includes the D1 → D2 gate.

## D2 · Design

**Owners:** PD (Design Brief, research and Design Spec) and EM (RFC).

**Goal:** define the technical solution and the design solution, and merge them into a single plan approved in the kick-off.

_The drafts can be written at the same time. The approvals go in order: Design Brief, Findings Report, and then the RFC and the Design Spec._

### Documents for this phase

| Document | Full discovery | Ship to learn | Light D2 |
| --- | --- | --- | --- |
| [Design Brief](design-brief.md) | Required | Not applicable | Not applicable |
| [Research Plan](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/templates/research-plan/) | Required | Short: group, threshold and end date | Not applicable |
| [Findings Report](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/templates/findings-report/) | Required | Short: verdict and decision | Not applicable |
| [RFC](rfc.md) | Required | Only what gets touched and how to go back | Required |
| [Design Spec](design-spec.md) | Required | Not applicable until it passes | Required |

> If significant uncertainty shows up during a light D2, the initiative goes back to discovery.

### Async cross-review (EM ↔ PD)

_An agent can do the first pass and fill in the observations. EM and PD answer them._

| Who reviews | Observation | Answer or change | Status |
| --- | --- | --- | --- |
| RFC and Design Spec, checked against each other | [What one promises that the other doesn't cover] | [ ] | [Open / Resolved] |
| EM reviews the Design Spec | [Is it technically feasible?] | [ ] | [Open / Resolved] |
| PD reviews the RFC | [Does it respect the usability standards?] | [ ] | [Open / Resolved] |

### Pre-mortem

_Imagine the initiative already launched and failed. What made it fail?_

| Possible reason for failure | Severity | Mitigation |
| --- | --- | --- |
| [Reason] | [High / Medium / Low] | [Mitigation] |

### Kick-off record

- **Date:** [YYYY-MM-DD]
- **Who was there:** [names and roles]
- **Decisions:** [list]
- **Estimated effort:** [Sprints]

### Definition of ready · D2 → D3 gate

- [ ] PRD, RFC and Design Spec approved in the kick-off
- [ ] In full discovery: Design Brief approved and Findings Report published
- [ ] EM ↔ PD cross-review documented and resolved
- [ ] Pre-mortem completed and mitigations agreed
- [ ] Analytics events listed and validated against the PRD
- [ ] Rollback plan sketched out
- [ ] It's written what an agent can do solo and what needs a call (in "For the agent who gets here today," on the root page)

## D3 · Develop

**Owner:** EM.

**Goal:** build the solution keeping cost and technical risk down, and deliver to staging something that passes both design reviews.

### Product Jam record

- **Date:** [YYYY-MM-DD]
- **Who was there:** [names and roles]
- **Version used:** [link]
- **Where people got stuck:** [list]
- **Launch plan confirmed:** [target date]
- **Scope adjustments spotted:** [list or "None"]

### ADR

- [ ] It applies: [link to the ADR](adr.md)
- [ ] It doesn't apply: [why]

### Scope change log

_Every scope change is documented here **before** it's carried out. Only PM approves or rejects it._

| Date | Proposed change | Proposed by | Justification | PM's decision | Impact on effort |
| --- | --- | --- | --- | --- | --- |
| [YYYY-MM-DD] | [What changes] | [Name and role] | [Against the outcome and the evidence] | [Approved / Rejected] | [Sprints or days] |

### Design review · Checkpoint 1 (in the Product Jam)

- **Date:** [YYYY-MM-DD]
- **Reviewed by (PD):** [Name]
- **Deviations and agreed fix:** [list]
- **Result:** [Continue / Fix before moving on]

### Design review · Checkpoint 2 (end of D3)

- **Date:** [YYYY-MM-DD]
- **Reviewed by (PD):** [Name]
- **Deviations from the continuous review:** [found] · [fixed] · [accepted as debt]
- **Result:** [Approved / Needs another iteration]
- **Final observations:** [list or "None"]

_How to run them: [How to run a design review](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/guides/design-review/)._

### Definition of ready · D3 → D4 gate

- [ ] Checkpoints 1 and 2 completed and approved
- [ ] Automated tests passing
- [ ] Analytics events instrumented in the code
- [ ] Rollback plan implemented (a feature flag or another mechanism) and tested
- [ ] No critical bugs open
- [ ] ADR documented, if it applies
- [ ] Scope change log up to date

## D4 · Deploy

The content is the [Release Checklist](release-checklist.md). If the initiative goes out in stages, you fill in one per stage.

## D5 · Demonstrate

The content is the [Impact Report](impact-report.md). Its date gets scheduled at the start of D4.

### Closing call

- **Decision:** [Stays / Gets adjusted / Gets retired]
- **Made the call (PM):** [Name] · [YYYY-MM-DD]
- **Next review date:** [YYYY-MM-DD, or "Not applicable" if it's retired]

### Does a Post Mortem apply?

- [ ] It applies: [link to the Post Mortem](post-mortem.md)
- [ ] It doesn't apply: the criteria were checked and none is met
