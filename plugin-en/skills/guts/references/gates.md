<!-- Copy of content/en/desarrollo/el-ciclo-de-las-5ds.md, content/en/desarrollo/mecanismos-de-validacion-y-control.md, content/en/desarrollo/la-cadencia-sprint-cooldown.md. It's generated with herramientas/skills.js: changes go in the wiki. -->

# Phases, gates and cadence

## The 5Ds cycle

Every Product initiative goes through five validation milestones. The other [types of initiative](initiatives.md) follow them if the team decides so. The 5Ds tell the team which stage of the thinking they're in, and inside each D there are working phases that say what to do.

| D | Phase | Working focus | Inner phases | Deliverable |
| --- | --- | --- | --- | --- |
| D1 | Discover | Identify the problem with objective evidence | Approval of the initiative, almost always in Opportunity Mapping → Business exploration | Approved initiative + the D1 subpage of the Initiative Spec filled in (JTBD, evidence, hypothesis, causal hypothesis) |
| D2 | Design | Define how to approach the problem, validate bets and produce the solution | Design Brief → Research → Design Spec → Kick-off | Design Brief + Findings Report + RFC + Design Spec approved in the kick-off (in a light D2, RFC + Design Spec) |
| D3 | Develop | Build while keeping cost and technical risk down | Delivery planning → First version → Product Jam → Development cycle | Software in staging that passes both design reviews |
| D4 | Deploy | Launch in steps, fully prepared | [Release Checklist](release-checklist.md) → Small group → Go to market | Feature in production + Release Checklist completed + materials published + review date |
| D5 | Demonstrate | Evaluate the real value and gather what you learned | Measure and learn → Impact Report → Closing call | [Impact Report](impact-report.md) and a decision: it stays, gets adjusted or gets retired |

*Drawing: The five phases in order: Discover, Design, Develop, Deploy and Demonstrate. What you learn at the end goes back to the beginning.*

### The 5Ds are the order of the decisions

The work of two phases can overlap. While the D2 research is under way, one agent can be testing if the idea is technically feasible, and another can prepare the measurement events. If the verdict goes against it, you throw those drafts away and they cost very little.

The decisions do go in order: first, which problem gets attention; then, which bets get tested; after that, what gets built and who gets it; and at the end, if it stays. Each one has its [gate](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/development/validation-and-control/) and someone who makes it.

Your team can change how many phases there are and what they're called. The order of those five decisions is part of [what doesn't change](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/what-doesnt-change/).

What an agent does and what a person does in each phase is in [People and agents](rules.md).

## Validation and control

*Section of [Development Framework](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/development/)*

Between one D and the next there's a gate: the moment when someone puts their name on it. If it isn't met, the initiative doesn't move forward.

The gate holds back commitments: taking up the team's time, promising something to a user, opening it to everyone. Exploring, prototyping to understand and getting ahead on drafts can happen at any time, and with agents it's cheap.

*Drawing: A road from D1 to D5 with a barrier between phases. From D1 to D2, you need the approved PRD. From D2 to D3, the kick-off. From D3 to D4, two design reviews. From D4 to D5, usage data. At the end, PM's closing call. Below, how the short routes get through: Light D2, Ship to learn and Direct.*

- **D1 → D2 gate:** you don't commit to a solution without evidence. Intuition alone isn't enough to spend design and engineering resources. A prototype to understand the problem is fine before this gate, as long as nobody treats it as the approved design.
- **D2 → D3 gate:** you don't build for production without going through the kick-off, which requires D2's four artifacts to be published: Design Brief (with approved bets), Findings Report (from the research that validated the bets), RFC and Design Spec. The drafts can be written at the same time. The approvals go in order: the approved Brief sets off the research, the published Report sets off the final Spec, and the Spec and the RFC get approved in the kick-off.
    - **Light D2:** the kick-off only requires two artifacts, the RFC and the Design Spec. There's no Brief or Findings Report, because there are no bets to validate.
    - **Ship to learn:** the gate is PM approving the experiment plan, with its group, its threshold and its end date.
    - **Direct:** it doesn't go through this gate. It's checked against its rule, and you audit a sample. The four routes are in [The Fork](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/development/the-fork/).
- **D3 → D4 gate (a double design review):**
    - **Checkpoint 1, in the Product Jam:** with the first version people can use, PD and the team see what no rule manages to check. Deviations get fixed before moving on.
    - **Checkpoint 2, at the end of D3:** this is the way out. If the design isn't respected, the feature doesn't go into deployment.
    - **Between the two, continuous review:** an agent compares each change against the Design Spec and the design system's written rules, and leaves a list of deviations. PD gets to the checkpoints with that list in hand.
- **D4 → D5 gate:** launching doesn't close the project. It's "Done" when the JTBD is solved and the data confirms it in Demonstrate.
- **Closing call, in D5:** with the [Impact Report](impact-report.md) in front of them, PM decides if what was launched **stays, gets adjusted or gets retired**, and sets the next review date.

### Cross-review (async)

Before you formalize a solution, EM and PD review each other's proposals asynchronously. The design has to be technically feasible, and the technical solution has to respect usability standards.

An agent can do the first pass: what the Spec promises that the RFC doesn't cover, which screen state has no data behind it, where they contradict each other. EM and PD answer that list, and only what they couldn't solve makes it to the meeting.

### Kick-off (D2 → D3)

It's a session for deciding. Set aside 90 minutes, with everything read beforehand and the contradictions from the cross-review already answered. If the initiative is big and needs the full day, that's fine.

PM presents the context from the PRD, PD presents the Brief's bets and the verdict from the Findings Report, EM presents the RFC with the technical proposal, and PD closes with the Design Spec: the final solution and the user flows. Engineering estimates the effort and defines the development plan. In a light D2, PD goes straight to the Design Spec.

Before you finish, the team writes down what an agent will need to work without them: what it can do solo, what needs a call and whose.

**Deliverable:** updated Initiative Spec + Engineering board with every action defined.

*Example: The team gets together for the budgets module kick-off. PM goes back over the problem in the PRD. PD presents the Design Brief's bets and the Report's verdict: three bets passed, one changed. EM presents the RFC with the data model. PD shows the Design Spec with the final solution. The team estimates 2 Sprints and creates the tasks in the project management tool. The initiative is ready to go into D3.*

### Product Jam (D3 checkpoint 1)

It's the session where the team uses the first version that works. You do it as soon as there's something you can open, preferably in the first week of the Sprint and halfway through at the latest. PD, PM and EM go, along with the people building it, and Customer Success if they can.

Each person tries to complete the main task as if they were the user, with data that looks like the real thing. PD runs it: they write down where people get stuck, what feels off and what wasn't in the Spec. It's still cheap to change things, and that's why you do it early.

**Deliverable:** launch plan confirmed and any scope adjustment documented before carrying on with the *development cycle*.

*Example: In the first week of the Sprint there's already a budgets module that opens and saves. The team enters the budget for a test market. When they edit it, they realize there's a piece of data missing that the RFC didn't account for. PM accepts the change in scope, EM adjusts the RFC and PD fixes the flow. It gets written down the same day and development carries on.*

### Opening in steps (D4)

You open a release little by little. Each step reaches more people, and that's why it asks for more:

*Drawing: Three circles that grow. First the team, in staging, opened by EM or an agent. Then a small group that agreed to try it, opened by EM. At the end everyone, opened by PM with confirmation from EM and from Data and Analytics.*

| Step | Who it reaches | Who opens it | Before moving on |
| --- | --- | --- | --- |
| 1 | The team, in staging | EM, or an agent | The technical section of the [Release Checklist](release-checklist.md) is complete |
| 2 | A small group that agreed to try it | EM. An agent, if it can be undone today and doesn't touch money, personal data or anything legal | People really used it, there are no serious errors and going back was tested |
| 3 | Everyone | PM, with confirmation from EM and from Data and Analytics | It has an owner and a review date |

How long you wait at each step depends on what can go wrong. The reference times are in the Release Checklist.

## The daily standup

The standup is every day, at the same time, and it lasts 15 minutes. The product team goes: PM, PD, EM, Data and Analytics and Customer Success. If there's already a company-wide meeting one day, that meeting takes its place.

You go over three things, in this order:

1. **Pending calls.** What's stuck, whose call it is and by when. If someone has already hit their limit, the team helps them clear it before opening anything new.
2. **Changes of course.** What you learned yesterday that moves the plan.
3. **Collisions.** Two people or two agents touching the same thing.

What each person did, and each agent, gets read in the log beforehand. That's how 15 minutes are enough.

If you work on your own, it's five minutes with your list of pending calls.

## What runs all cycle long

Two things get done when they come up, without waiting for the cooldown week:

- **The research plan.** You write it when the question comes up, in any week. An agent can have the draft that same day; PM and PD approve it before anyone recruits.
- **Small debt.** You pay it on the spot if it fits within the limits that EM (for technical debt) and PD (for design debt) left written in [The table](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/the-table/): which parts you can touch, how big the change can be and with which test. It belongs to the Debt and maintenance [initiative](initiatives.md), which gets approved once a quarter with those limits. Whatever falls outside waits for the cooldown week.

## What gets closed every cooldown week

With agents at work, some deliveries went by during the Sprint without anyone seeing them. This week is for catching up, and that's why you don't open new calls:

*Drawing: A whiteboard with four notes: audit the sample, turn it into a rule, decide what stays and clear the pending calls. All four lead to the Cycle Close.*

1. **Audit the sample.** Whoever has the call on each topic reviews their part with the [audit guide](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/guides/audit-an-agent/).
2. **Turn what you corrected twice into a rule.** Write it where the agent reads it.
3. **Decide what stays and what goes.** Everything that reached its review date gets a call: it stays, gets adjusted or gets retired.
4. **Clear the pending calls.** If one has been there the whole Sprint, ask if you still need it.

You write the result in the [Cycle Close](cycle-close.md), which puts what was planned next to what happened.

## The cooldown week retrospectives

The cooldown week includes two retrospectives, and both are required. The whole product team takes part: PM, PD, EM, Data and Analytics and Customer Success.

### Session 1: Process Retrospective

It takes 60 minutes and the PM facilitates it.

You go over how the team worked during the Sprint: what got in the way, what worked and what needs adjusting in the process.

Guiding questions:

- What worked well in this Sprint that we should do again?
- What caused friction or slowed us down?
- What work had to wait for a call, and for how long?
- What did we correct an agent on more than once?
- Is there any part of the system we're not applying well?
- What would we change for the next Sprint?

> **Rule:** you talk about processes and systems. Nobody gets evaluated here.

### Session 2: Results Retrospective

It takes 45 minutes and the PM facilitates it.

You go over the progress of the active initiatives and the backlog for the next Sprint. Everyone shows up having read the draft of the [Cycle Close](cycle-close.md).

Agenda:

- What was planned and what happened in each active initiative (which D is it in? what moved, and why?)
- What goes into the next Sprint?
- Are there any changes to the current Opportunity Mapping?
