# Types of requirements and separation of domains

*Section of [Development Framework](#/desarrollo)*

An initiative has a single problem, but it produces three types of requirements, each with its owner. When any role raises any requirement, the team ends up building something pretty and wrong.

## The three types and who owns them

![Three market stalls, one per type of requirement. Product says what it should do, and PM decides. Design says how people use it, and PD decides. Technical says how it's built, and EM decides. Each one guides the next, and the next one reports back.](assets/graficos/en/tres-ventanillas.svg)

| Type of requirement | What it defines | Owner with authority | Document |
| --- | --- | --- | --- |
| Product | What the system has to do to solve the problem | PM | [PRD](#/plantillas/prd) (D1) |
| Design / UX | How the user interacts with that capability | PD | Design Brief + Spec (D2) |
| Technical / non-functional | How the system implements that capability | EM | [RFC](#/plantillas/rfc) (D2) |

The hierarchy is **Product → Design → Technical**. Technical requirements serve design ones, and design ones serve product ones. If you flip it and the EM decides what gets built, or PD decides which problems to solve, the team builds, with great quality, something that shouldn't have been built. That's [red flag 12](#/desarrollo/red-flags): someone goes straight to another area to ask for changes without going through the process.

> **Rule.** Nobody is anybody's subordinate. Each owner has the last word in their domain: PD on the design, EM on the implementation, PM on the product. Everyone else gives input to make the decision better, and respects whose it is.

## Product requirements: what the PM raises

There are six categories. They all come out of the problem and the JTBD, never the solution, and they have their own section in the PRD (D1).

1. **Functional:** which capabilities the system should have. *Example:* "The manager should be able to cancel the service without losing the transaction history."
2. **Business rules:** the specific commercial logic. *Example:* "Billing starts at the beginning of the next billing period after activation."
3. **User experience goals (UX goals):** what the user should achieve, *without specifying how*. *Example:* "On their first visit to the section, the manager should understand which documents are missing and what to do next." What that looks like is up to PD.
4. **Data:** which information gets captured, stored and shown. How the tables are modeled goes in the RFC. *Example:* "The exact date of each status change in the sign-up process should be recorded for auditing."
5. **Compliance:** the legal or regulatory frameworks that apply, and any legal restrictions identified during discovery. *Example:* "The service operates under the applicable regulatory framework; the payment provider's notice uses the wording agreed on with legal counsel."
6. **Integration:** which external systems are involved and what gets exchanged. The specific endpoints go in the RFC. *Example:* "Integration with external provider X for opening accounts; integration with service Y for electronic signatures."

> **Rule.** If the PM catches themselves writing "the cancellation should have a red button with a confirmation modal" or "use React with Tailwind," they're stepping into PD's or EM's domain. Their part is what the system should do; how it looks and how it's built belong to others.

## Design requirements

PD translates D1's product requirements into an experience specification. They go in the Design Spec (D2):

- Navigation flows (which screen leads to which, what steps the user takes)
- Interaction criteria (maximum clicks, confirmations, undo)
- Visual states (empty, loading, error, success, disabled)
- Accessibility (AA contrast, keyboard navigation, screen readers)
- Behavior by device (phone, tablet, computer)
- UX edge cases (what's shown if the endpoint fails, if there's no data, if the network goes down)

## Technical requirements

EM translates the product requirements (D1) and the design ones (D2) into a technical specification. They go in the RFC (D2):

- Architecture (which services get touched, what's created new)
- Data model (tables, fields, migrations, indexes)
- Endpoints / services (what's exposed, what it consumes)
- Non-functional requirements (performance, scalability, security, observability)
- Deployment strategy (feature flags, rollback, phases)
- Technical risks and mitigations

## Input vs. authority: how the roles work together

The other roles do contribute, and what they contribute is **input**. The decision belongs to the owner.

- When PD finds out that, for the user to reach a goal, another capability is needed that wasn't in the product requirements, they **inform** the PM. The PM decides whether to add the requirement, based on the JTBD and the scope.
- When EM finds out that a product requirement isn't technically feasible, or costs far too much, they **inform** the PM. The PM decides whether to adjust the requirement or keep it.
- When the PM has an idea of what the UI should look like, they **inform** PD. PD decides how it's designed.
- When the PM has an idea of how to implement something technically, they **inform** EM. EM decides how it's built.
- When an agent finds something outside the domain of the person it works for, it **informs** just like they would: it leaves it in writing and the topic goes up to whoever decides. Meanwhile, it carries on with the rest.

With information flowing both ways and clear authority, a small team moves fast without giving up the quality of each discipline.

## Scope creep

Scope creep can come from anyone: PD adding details nobody agreed on, EM slipping in refactors, the customer asking for changes during D3, the PM piling on ideas halfway through an initiative. It can also come from a helpful agent that, since it was already in there, added something nobody asked for.

**Only the PM has the authority to stop it or accept it.** They're the guardian of the scope, even if the requirements come from everyone. When someone proposes adding something:

1. The PM evaluates if the addition is justified against the outcome and the evidence.
2. If it is, the scope gets formally updated (the explicit Scope section in D1) and the decision is recorded in the Decisions made subsection of the Executive Summary.
3. If it isn't, it stays as a request for the next Opportunity Mapping (see the Working glossary).

## A complementary RACI by type of requirement

The [RACI by phase](#/desarrollo/matriz-de-responsabilidades-raci-por-fase) says who does what in each D. This one complements it: it says who does what by type of requirement, in any D.

- **R, responsible:** writes the requirement.
- **A, accountable:** approves it and decides if there's a conflict.
- **C, consulted:** gives input that the A has to listen to.
- **I, informed:** receives the finished requirement to line up their own work.

| Type of requirement | PM | Data and Analytics | EM | Customer Success | PD |
| --- | --- | --- | --- | --- | --- |
| Product | A + R | C | C | C | C |
| Design / UX | C | C | C | C | A + R |
| Technical / non-functional | C | I | A + R | I | C |

Each type of requirement has a single A and a single R, and they can be the same person. The C's input doesn't bind the A. Customer Success is C on product requirements because they know the user, and I on technical ones because they need to know the restrictions to give support after launch.

## Anti-patterns

These symptoms tell you the separation of domains isn't being respected. They add to the [red flags](#/desarrollo/red-flags):

1. **The PRD describes the solution instead of the problem.** If D1 mentions UI components, technologies or screen structure, it's stepping into PD's and EM's domains.
2. **The Design Spec or the RFC redefines the scope.** If new capabilities show up in D2 that weren't in D1's product requirements, without a formal decision from the PM, the scope is moving and nobody is saying so.
3. **The PM prescribes the design solution.** "I want a dropdown with three options" instead of "the manager should be able to choose between these three modes of operation." The first one takes away PD's autonomy. The second one is clear and stays in its lane.
4. **EM makes product decisions.** "We decided not to implement X because it was complex," without the PM having accepted the decision. EM reports the complexity; the PM decides if it stays or gets adjusted.
5. **One role jumps straight to another without going through the PM.** PD asking EM for changes nobody agreed on, or EM moving ahead with UX changes they didn't check with PD. It's the red flag about skipping the process.
6. **A role's "ideas" outside its domain get treated as decisions.** If the PM has an opinion on UX, it's input for PD. If PD has an opinion on scope, it's input for the PM.
7. **Two agents settle things between themselves.** Design's agent and Engineering's agent solve a scope clash without PM finding out. The agreement can be a good one, and it's still missing the call.
