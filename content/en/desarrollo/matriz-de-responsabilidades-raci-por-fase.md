# Responsibility matrix (RACI) by phase

*Section of [Development Framework](#/desarrollo)*

- **R, responsible:** does the task.
- **A, accountable:** has the last word. It's the call, and it always belongs to a person with a name.
- **C, consulted:** gives feedback.
- **I, informed:** gets notified when it closes.

| Phase | PM | Data and Analytics | EM | Customer Success | PD |
| --- | --- | --- | --- | --- | --- |
| D1: Discover | A: Filters and approves initiatives that line up with the strategy. Makes sure they make sense for the quarter's outcome | R: Provides retention and friction data from the funnel and triangulates it with the qualitative evidence<br>Helps write the PRD | C: Reports any existing technical limitations | C: Brings ongoing qualitative feedback as the voice-of-the-customer channel. Hands its evidence to Data and Analytics before Opportunity Mapping and presents it in the session | R: Facilitates the [Evidence Engine](#/evidencia). Runs the research, organizes the evidence from every area and turns it into insights before the Opportunity Mapping session |
| D2: Design | R/A: Approves the Brief and the Spec. Signs as the final authority. Watches for scope creep in both | R: Validates that the Brief's bets and the Spec's solution meet the JTBD. Defines the PLG measurement plan and activation KPIs | C on the Brief (early technical feasibility through the Async Cross-Review) · R on the Spec (co-author of the RFC and the technical part of the Spec) | C: Validates that the proposal makes sense to the user without help | R: Author of the Design Brief and the Design Spec. Runs the research that validates the bets. Makes sure it's usable and the flow is centered on the user |
| D3: Develop | A for scope: accepts or rejects each change. Gets progress reports and deviations | I: Gets ready to implement metrics and guides | R/A: Builds with their team and their agents. Authority on code quality, performance and ADRs | I: Starts preparing materials for the help center | R: Runs the design reviews, in the Product Jam and at the end of D3. A for whatever the design didn't foresee |
| D4: Deploy | A: Approves opening the release to everyone, with confirmation from EM and from Data and Analytics | R: Runs the guidance flows that lead to the aha moment.<br>A: Reviews and approves manuals and help guides. | A for the deployment: makes sure it's safe, stable and doesn't degrade anything. Opens it to the first small group | R: Publishes manuals and guides so the user can manage on their own (with explicit approval from Data and Analytics) | R: Checks that the final implementation respects the design standard |
| D5: Demonstrate | A: With the Impact Report in front of them, decides if the solution stays, gets adjusted or gets retired. Evaluates if the impact justifies the resources invested | R: Measures adoption KPIs and validates whether the hypothesis held | A for the technical post-launch analysis, and for the Post Mortem if there are failures. Monitors the systems and makes sure refactoring during the Sprint stays within the agreed limits | C: Gathers qualitative feedback and user satisfaction and brings it in with evidence. | R: Sums up what was learned from real use (data, interviews) and recommends whether the solution needs more iterations |

When a phase has several A's, each one is for a different topic. If it isn't clear whose something is, you settle it in [The table](#/plantillas/la-mesa), where each topic has a single name.

## Where an agent fits in

| Letter | Can an agent take it? | On what condition |
| --- | --- | --- |
| R | Yes | It works for a person on the team, and that person answers for the result |
| A | No | The call has a person's name on it |
| C | Yes | What it brings goes all the way to its data. Consulting someone's agent doesn't count as having consulted that person |
| I | Yes | It's a good idea. That's how it finds out what changed |

The full rules are in [People and agents](#/personas-y-agentes). If you work on your own, every A is yours and the matrix works as a checklist: before you move on, make sure no seat was left without an answer.
