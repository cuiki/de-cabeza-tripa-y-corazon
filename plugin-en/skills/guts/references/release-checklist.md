<!-- Copy of content/en/plantillas/release-checklist.md. It's generated with herramientas/skills.js: changes go in the wiki. -->

# Release Checklist

*A template for the whole team · phase D4*

## What is the Release Checklist?

It's the list of what has to be done before something is released to production. What the feature is has already been explained in the [Initiative Spec](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/development/the-initiative-spec/).

An agent can run the checks, gather the evidence and get the drafts of the guides ready. The confirmations come from a person.

**Whatever takes the [Direct](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/development/the-fork/) route doesn't use this checklist.** Its line in the [team log](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/templates/team-log/) and its audit sample are enough.

## How a release gets classified

Two independent dimensions define each release, and Data and Analytics and PM agree on them at the start of D4. Both have to be recorded in the Initiative Spec from that moment.

### Dimension 1 · Release level

It defines which communication materials get made. It has nothing to do with technical risk.

| Level | Name | When it applies | What it includes |
| --- | --- | --- | --- |
| 1 | Full release | A new feature, or a significant improvement users can see | Help guides, guided tour, GIFs or screenshots, visual assets, a communication campaign if it applies |
| 2 | Quiet release | A minor improvement users can see | In-app notice or changelog, a basic guide if it applies. No active campaign |
| 3 | Silent release | A technical change with no new visible experience: fixes, refactoring, performance improvements | No communication materials. Customer Success only communicates if the bug affected active users |

### Dimension 2 · Risk classification

It defines which additional technical validations apply. It has nothing to do with the materials.

| Classification | When it applies |
| --- | --- |
| Standard | Most releases. Only the base technical section applies |
| Critical Data | The release touches payments, fee collection, invoicing or any of the manager's financial data, personal data or something legal. Also if it can't be undone |

> **An example of how they combine:** A fix to how late fees are calculated is a **silent release + Critical Data**: it doesn't need communication materials, but it does need extra validation of data integrity.

> **Who decides:** Data and Analytics and PM define both dimensions at the start of D4. The decision is recorded in the "Type of release" field of the Initiative Spec. Without that field filled in, the release can't move forward.

## How it opens up

Every release opens in steps: first to the team, then to a small group and finally to everyone. Between one step and the next, you wait until there's something to see.

| | Standard | Critical Data |
| --- | --- | --- |
| **Step 1 · To the team, in staging** | EM or an agent opens it | EM opens it |
| **Step 2 · To a small group that agreed to try it** | EM opens it, or an agent if it can be undone today | PM and EM approve it |
| **What you wait for before step 3** | The group completed the task and there are no serious errors | The same, plus a full billing cycle with the numbers checked |
| **Step 3 · To everyone** | PM approves it. In a silent release, EM is enough | PM approves it, with confirmation from EM and from Data and Analytics |

How many people make a small group is in [The table](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/the-table/).

## General information about the release

These fields get filled in at the start of D4 and don't change:

- **Initiative name:**
- **Link to the Initiative Spec:**
- **Release level:** Full release / quiet release / silent release
- **Risk classification:** Standard / Critical Data
- **Release owner:**
- **Who maintains it afterwards:**
- **Date to decide if it stays, gets adjusted or gets retired:**
- **Small group for step 2:** _(who they are, how many, and that they already know they're testing)_
- **Date it was deployed to staging:** _(EM records it in the project management tool when deploying)_
- **Staging URL:** _(EM records it in the project management tool; that's where Customer Success, Data and Analytics and PD test the feature)_
- **Due date for Customer Success / Data and Analytics / PD materials:**
- **Production release date:**

> **Rule:** The production date and the staging date are always communicated at the same time. EM records the staging URL in the project management tool when deploying; a chat message doesn't count.

> **What is staging?** It's a copy of the system that's identical to production but that only the team can see. When EM deploys to staging, Customer Success, Data and Analytics and PD can open that version to test the feature, prepare materials and check flows, exactly as the person using it will see it in production.

## Base technical _(always applies)_

**Owner: EM**

- [ ] Feature deployed to staging and stable
- [ ] Functional QA completed, with no critical bugs open
- [ ] Data QA completed: the calculated data is correct, as well as looking right
- [ ] Analytics events instrumented as defined in the PRD
- [ ] Data and Analytics validated the analytics events in staging
- [ ] Rollback plan documented in the project management tool, and someone already tested it in staging
- [ ] No performance degradation in existing modules

## Critical Data _(only if the risk classification is "Critical Data")_

**Owner: EM**

- [ ] Data integrity validated in staging with real test accounts
- [ ] Edge cases reviewed: accounts with many records, accounts with zero activity
- [ ] Confirmation that the calculations are correct, as well as "looking right"
- [ ] ADR written if the data model changed
- [ ] Customer Success tested critical use cases with real data in staging (using the URL recorded in the project management tool)
- [ ] No agent can move money, delete data or notify users without a person

## Design review _(always applies)_

**Owner: PD**

- [ ] Checkpoint 1 completed (in the Product Jam): deviations spotted and fixed
- [ ] Continuous review list with nothing pending, or with the pending items accepted as debt
- [ ] Checkpoint 2 completed (end of D3): final implementation approved against the approved design

## Customer Success materials _(applies to full releases and quiet releases)_

**Owner: Customer Success. Data and Analytics consolidates and approves**

- [ ] Help guides reviewed and ready (with their frequently asked questions)
- [ ] Full flow tested in staging from the point of view of the person who'll use it _(using the URL recorded in the project management tool)_
- [ ] Customer Success team informed about the feature, its use cases and the key messages

> In a silent release, Customer Success only makes materials if the bug or change directly affected active users. In that case, they briefly communicate that it's resolved.

## Data and Analytics materials _(full releases only)_

**Owner: Data and Analytics**

- [ ] Guided tour set up in the in-app guidance tool and approved by PM
- [ ] GIFs or screenshots of the flow completed and approved by PM
- [ ] Visual communication assets ready (PD makes them, Data and Analytics manages them)
- [ ] Communication campaign ready, if it applies to the scope of the release

## Stakeholder communication plan

**Owner: PM**

_Who needs to know, about what and when. In a silent release, the people affected by the change are enough._

| Person or area | What they need to know | When | Channel |
| --- | --- | --- | --- |
| [Area] | [What changes for them] | [Date or milestone] | [Channel] |

## Release summary

_One page for whoever is going to test the feature in staging without having been part of the process. It's handed over along with the staging URL._

- **What it is:** [one or two sentences, without technical language]
- **What it's for:** [the PRD's JTBD: when…, I want to…, so I can…]
- **What to expect when testing it:** [what should happen, step by step]
- **How to tell if the data is correct:** [what to compare and against what]
- **What it doesn't include yet:** [what was left out of scope]

## Approval chain

Opening to everyone takes three confirmations documented in the project management tool. **The first two can come at the same time. PM's goes last**, with the other two in front of them. In a silent release with Standard risk, the first one is enough.

### EM confirms the technical items

EM confirms in the project management tool that every item in the Base technical section is complete, and the Critical Data ones if they apply. The confirmation has to include evidence: screenshots from staging, test results, the record of the rollback plan.

> Without evidence attached, the confirmation isn't valid. An agent can gather it. EM opens it and approves it.

### Data and Analytics confirms the materials

Data and Analytics confirms in the project management tool that Customer Success's materials and Data and Analytics's own (if it's a full release) are ready. The confirmation has to include evidence: links to the published guides, screenshots of the guided tour, links to the assets.

> Everything that comes from Customer Success goes through Data and Analytics before it reaches PM. Data and Analytics is responsible for consolidating and validating the materials from both areas. Without evidence attached, the confirmation isn't valid.

### PM approves the release

PM can approve the release only after getting the documented confirmations from EM and from Data and Analytics in the project management tool. PM doesn't review every item; they validate that both owners confirmed their sections with evidence.

> If PM isn't available, Leadership can authorize it. Nobody else has that authority.

### Approval record

| Step | Owner | Evidence | Date | Status |
| --- | --- | --- | --- | --- |
| Technical | EM | [Screenshots, tests, rollback plan] | [YYYY-MM-DD] | [ ] |
| Materials | Data and Analytics | [Links to guides, tour and assets] | [YYYY-MM-DD] | [ ] |
| Release | PM | [Confirmations from EM and from Data and Analytics] | [YYYY-MM-DD] | [ ] |

## Release calendar · reference times

| Milestone | Suggested time |
| --- | --- |
| Defining the release level and the risk classification | Start of D4, before making any materials |
| Checkpoint 1 [design review](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/guides/design-review/) (PD) | In the Product Jam, halfway through the Sprint at the latest |
| Checkpoint 2 design review (PD) | Week 3 of the Sprint (before going into D4) |
| Deployment to staging + URL recorded in the project management tool by EM | As soon as checkpoint 2 passes |
| Confirmations from EM and from Data and Analytics, with evidence | At the same time, when step 2 ended well |
| PM's approval | At least 1 business day before opening to everyone |
| Release to everyone | A fixed date; it doesn't move without PM's approval |

How much time goes by between staging and opening to everyone depends on who it reaches. These are starting points:

| Type of release | From staging to opening to everyone | Materials ready |
| --- | --- | --- |
| Silent release · Standard | The same day, if the technical section is complete | Not applicable |
| Quiet release · Standard | 3 business days, with the small group using it | 1 business day before |
| Full release · Standard | 2 weeks: one with the small group and another so people find out | 5 business days before |
| Any of them with Critical Data | Whatever applies above, plus a full billing cycle with the small group | 5 business days before |

If Customer Success needs more time to get ready, what Customer Success says goes. An agent having the guide written already doesn't mean the support team knows how to explain it.
