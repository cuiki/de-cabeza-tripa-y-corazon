<!-- Copy of content/en/plantillas/rfc.md. It's generated with herramientas/skills.js: changes go in the wiki. -->

# RFC

*An Engineering template · phase D2*

The RFC (Request for Comments) is the initiative's **technical proposal**. It turns product and design requirements into a solution you can build. EM writes it, it goes in the D2 subpage of the [Initiative Spec](initiative-spec.md) and it's approved in the kick-off. An agent can prepare the draft, and it can also test if the idea works before you propose it.

> **Rule:** the RFC doesn't redefine the scope. If a capability shows up that isn't in the [PRD](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/en/plantillas/prd), EM informs and PM decides.

| Field | Value |
| --- | --- |
| Owner (EM) | [Name] |
| Draft prepared by | [Person or agent] |
| Status | [Draft / In review / Approved in the kick-off] |
| Based on | [PRD] · [Design Spec] |

## Scope

**Goal:** [what's going to be built, in one sentence.]

| PRD ID | Requirement | Technical implication |
| --- | --- | --- |
| [FR1] | [Copied from the PRD] | [What it asks of the system] |
| [BR1] | [...] | [...] |
| [UX1] | [...] | [...] |

## Architecture

| Service | New or modified | Change |
| --- | --- | --- |
| [Service] | [New / Modified] | [What changes] |

## Data model

[Tables, fields, migrations and indexes. If nothing changes, say so.]

## Endpoints and services

| Endpoint or service | Action | Description |
| --- | --- | --- |
| [Path] | [Create / Modify / Retire] | [What it exposes or consumes] |

**External dependencies:** [list or "None."]

## Frontend

| View or component | Action | Description |
| --- | --- | --- |
| [View] | [Create / Modify / Reuse] | [What changes] |

## Non-functional requirements

| Aspect | Requirement |
| --- | --- |
| Performance | [Measurable threshold] |
| Scalability | [Expected load] |
| Security | [Sensitive data, permissions] |
| Observability | [Logs, metrics, alerts and events] |

## Technical risks and mitigations

| # | Risk | Severity | Mitigation |
| --- | --- | --- | --- |
| R1 | [Risk] | [High / Medium / Low] | [Mitigation] |

## Deployment strategy

| Stage | Action | Criterion for moving on |
| --- | --- | --- |
| [Stage] | [What gets deployed and to whom] | [What has to be true] |

**Rollback:** [how it's reverted, who does it and how long it takes.]

**What can't be undone:** [migrations, deletions, messages sent, charges. If there's anything here, the release is Critical Data.]

## Effort estimate

_In people's days. The hours an agent works don't count; reviewing them does._

| Piece | Deciding and building | Reviewing and testing | Total |
| --- | --- | --- | --- |
| [Piece] | [Days] | [Days] | [Days] |

**Maintaining it afterwards:** [people's hours per month in maintenance and support.]

**What an agent can build solo:** [pieces that can be undone, with the test they're checked against.]

## Open items

| # | Open item | Status | Owner |
| --- | --- | --- | --- |
| P1 | [What's left to decide] | [Open / Resolved] | [Name] |

_Open items that change the solution get closed before the kick-off._
