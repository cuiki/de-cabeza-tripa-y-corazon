# The cadence: Sprint and cooldown week

*Section of [Development Framework](#/desarrollo)*

This is the rhythm the system suggests. If your team works with another one, like Shape Up or Scrum, [What doesn't change](#/lo-que-no-cambia:the-five-decisions-in-your-rhythm) shows how the same decisions fit in.

Each quarter is split into **3 monthly cycles**. Each cycle has two stages:

![A quarter has three cycles of three Sprint weeks and one cooldown week. Discovery and delivery run in parallel, and the whole team has a daily standup. Opportunity Mapping for the next quarter happens in the second cooldown week, and the checkpoint, at the start of the third cycle.](assets/graficos/en/cadencia.svg)

| Stage | Focus | Length |
| --- | --- | --- |
| Sprint | Designing, building and refining product solutions | 3 weeks |
| Cooldown week | Retrospective, audit, maintenance, technical debt and getting the next cycle ready | 1 week |

The cadence is for the people: when they decide together, when they focus and when they review. Agents work inside it. One of them can finish its part on a Tuesday at midnight, and deciding what comes next waits until someone wakes up.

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
- **Small debt.** You pay it on the spot if it fits within the limits that EM (for technical debt) and PD (for design debt) left written in [The table](#/plantillas/la-mesa): which parts you can touch, how big the change can be and with which test. It belongs to the Debt and maintenance [initiative](#/desarrollo/iniciativas:debt-and-maintenance), which gets approved once a quarter with those limits. Whatever falls outside waits for the cooldown week.

## The cooldown week has two tracks

You do work during the cooldown week, just on something else. Each track has its focus:

- **Delivery track (Engineering):** the technical debt that didn't fit in the Sprint, non-critical bugs, research, infrastructure maintenance and refactoring.
- **Discovery track (PD, Data and Analytics, Customer Success):** research, insights, updating initiatives and getting the next Sprint ready.

PM and Data and Analytics review the status of the active initiatives and, if a quarter is starting, prepare Opportunity Mapping.

By area, it looks like this:

| Area / Role | Focus |
| --- | --- |
| EM + Engineering | Technical debt, non-critical bugs, research, infrastructure maintenance, refactoring and an audit of what the agents built solo |
| PD | Design debt review, updating components and their rules, preparing visual material for upcoming initiatives, gathering new evidence and handing insights to Data and Analytics |
| Data and Analytics | Analyzing the last Sprint's metrics, updating the OST, preparing the material for Opportunity Mapping |
| Customer Success | Consolidating user feedback from the last Sprint, handing insights to Data and Analytics and taking part in both retrospectives |
| PM | Reviewing the status of the active initiatives, deciding what stays, gets adjusted or gets retired, and preparing Opportunity Mapping if a quarter is starting |

## What gets closed every cooldown week

With agents at work, some deliveries went by during the Sprint without anyone seeing them. This week is for catching up, and that's why you don't open new calls:

![A whiteboard with four notes: audit the sample, turn it into a rule, decide what stays and clear the pending calls. All four lead to the Cycle Close.](assets/graficos/en/cierre-del-cooldown.svg)

1. **Audit the sample.** Whoever has the call on each topic reviews their part with the [audit guide](#/guias/auditar-a-un-agente).
2. **Turn what you corrected twice into a rule.** Write it where the agent reads it.
3. **Decide what stays and what goes.** Everything that reached its review date gets a call: it stays, gets adjusted or gets retired.
4. **Clear the pending calls.** If one has been there the whole Sprint, ask if you still need it.

You write the result in the [Cycle Close](#/plantillas/cierre-de-ciclo), which puts what was planned next to what happened.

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

You go over the progress of the active initiatives and the backlog for the next Sprint. Everyone shows up having read the draft of the [Cycle Close](#/plantillas/cierre-de-ciclo).

Agenda:

- What was planned and what happened in each active initiative (which D is it in? what moved, and why?)
- What goes into the next Sprint?
- Are there any changes to the current Opportunity Mapping?
