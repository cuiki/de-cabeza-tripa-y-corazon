# Validation and control

*Section of [Development Framework](#/desarrollo)*

Between one D and the next there's a gate: the moment when someone puts their name on it. If it isn't met, the initiative doesn't move forward.

The gate holds back commitments: taking up the team's time, promising something to a user, opening it to everyone. Exploring, prototyping to understand and getting ahead on drafts can happen at any time, and with agents it's cheap.

![A road from D1 to D5 with a barrier between phases. From D1 to D2, you need the approved PRD. From D2 to D3, the kick-off. From D3 to D4, two design reviews. From D4 to D5, usage data. At the end, PM's closing call. Below, how the short routes get through: Light D2, Ship to learn and Direct.](assets/graficos/en/controles.svg)

- **D1 → D2 gate:** you don't commit to a solution without evidence. Intuition alone isn't enough to spend design and engineering resources. A prototype to understand the problem is fine before this gate, as long as nobody treats it as the approved design.
- **D2 → D3 gate:** you don't build for production without going through the kick-off, which requires D2's four artifacts to be published: Design Brief (with signed bets), Findings Report (from the research that validated the bets), RFC and Design Spec. The drafts can be written at the same time. The signatures go in order: the signed Brief sets off the research, the published Report sets off the final Spec, and the Spec and the RFC get approved in the kick-off.
    - **Light D2:** the kick-off only requires two artifacts, the RFC and the Design Spec. There's no Brief or Findings Report, because there are no bets to validate.
    - **Ship to learn:** the gate is PM's signature on the experiment plan, with its group, its threshold and its end date.
    - **Direct:** it doesn't go through this gate. It's checked against its rule, and you audit a sample. The four routes are in [The Fork](#/desarrollo/la-bifurcacion-discovery-vs-delivery).
- **D3 → D4 gate (a double design review):**
    - **Checkpoint 1, in the Product Jam:** with the first version people can use, PD and the team see what no rule manages to check. Deviations get fixed before moving on.
    - **Checkpoint 2, at the end of D3:** this is the way out. If the design isn't respected, the feature doesn't go into deployment.
    - **Between the two, continuous review:** an agent compares each change against the Design Spec and the design system's written rules, and leaves a list of deviations. PD gets to the checkpoints with that list in hand.
- **D4 → D5 gate:** launching doesn't close the project. It's "Done" when the JTBD is solved and the data confirms it in Demonstrate.
- **Closing call, in D5:** with the [Impact Report](#/plantillas/impact-report) in front of them, PM decides if what was launched **stays, gets adjusted or gets retired**, and sets the next review date.

## Cross-review (async)

Before you formalize a solution, EM and PD review each other's proposals asynchronously. The design has to be technically feasible, and the technical solution has to respect usability standards.

An agent can do the first pass: what the Spec promises that the RFC doesn't cover, which screen state has no data behind it, where they contradict each other. EM and PD answer that list, and only what they couldn't solve makes it to the meeting.

## Kick-off (D2 → D3)

It's a session for deciding. Set aside 90 minutes, with everything read beforehand and the contradictions from the cross-review already answered. If the initiative is big and needs the full day, that's fine.

PM presents the context from the PRD, PD presents the Brief's bets and the verdict from the Findings Report, EM presents the RFC with the technical proposal, and PD closes with the Design Spec: the final solution and the user flows. Engineering estimates the effort and defines the development plan. In a light D2, PD goes straight to the Design Spec.

Before you finish, the team writes down what an agent will need to work without them: what it can do solo, what needs a call and whose.

**Deliverable:** updated Initiative Spec + Engineering board with every action defined.

*Example: The team gets together for the budgets module kick-off. PM goes back over the problem in the PRD. PD presents the Design Brief's bets and the Report's verdict: three bets passed, one changed. EM presents the RFC with the data model. PD shows the Design Spec with the final solution. The team estimates 2 Sprints and creates the tasks in the project management tool. The initiative is ready to go into D3.*

## Product Jam (D3 checkpoint 1)

It's the session where the team uses the first version that works. You do it as soon as there's something you can open, preferably in the first week of the Sprint and halfway through at the latest. PD, PM and EM go, along with the people building it, and Customer Success if they can.

Each person tries to complete the main task as if they were the user, with data that looks like the real thing. PD runs it: they write down where people get stuck, what feels off and what wasn't in the Spec. It's still cheap to change things, and that's why you do it early.

**Deliverable:** launch plan confirmed and any scope adjustment documented before carrying on with the *development cycle*.

*Example: In the first week of the Sprint there's already a budgets module that opens and saves. The team enters the budget for a test market. When they edit it, they realize there's a piece of data missing that the RFC didn't account for. PM accepts the change in scope, EM adjusts the RFC and PD fixes the flow. It gets written down the same day and development carries on.*

## Opening in steps (D4)

You open a release little by little. Each step reaches more people, and that's why it asks for more:

![Three circles that grow. First the team, in staging, opened by EM or an agent. Then a small group that agreed to try it, opened by EM. At the end everyone, opened by PM with confirmation from EM and from Data and Analytics.](assets/graficos/en/abrir-por-pasos.svg)

| Step | Who it reaches | Who opens it | Before moving on |
| --- | --- | --- | --- |
| 1 | The team, in staging | EM, or an agent | The technical section of the [Release Checklist](#/plantillas/release-checklist) is complete |
| 2 | A small group that agreed to try it | EM. An agent, if it can be undone today and doesn't touch money, personal data or anything legal | People really used it, there are no serious errors and going back was tested |
| 3 | Everyone | PM, with confirmation from EM and from Data and Analytics | It has an owner and a review date |

How long you wait at each step depends on what can go wrong. The reference times are in the Release Checklist.
