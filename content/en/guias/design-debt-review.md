# How to run a Design Debt Review

*A Design guide · across phases*

## When

- **How often:** monthly, in the last week of the cycle (cooldown week).
- **How long:** 60 to 90 min.
- **Who calls it:** PD (Lead).

## What ends up here

Whatever wasn't paid on the spot. Small debt gets fixed during the Sprint, if it fits within the limits PD left written in [The table](#/plantillas/la-mesa): for example, swapping a hand-coded color for the one in the system. An agent can do it solo and leave its line in the log.

This session is for what touches several screens, what changes how something is used and what nobody knows how to solve yet.

## Who

- PD (all of them, if there's a design team)
- EM (one representative; design debt usually touches technical debt)
- PM / Leadership (they don't attend; they get the result)

## Procedure

| Block | Time | What happens |
| --- | --- | --- |
| 1. Up-to-date inventory | 15 min | Go over the design debt backlog in the project management tool. PD brings new items spotted during the cycle and whatever the continuous review found more than once. |
| 2. Sorting | 20 min | Each item gets sorted by impact (high/medium/low) and effort (high/medium/low). A simple matrix in Sheets or Miro. |
| 3. Prioritizing | 15 min | The top 3 to 5 items for the next cooldown week, based on the matrix: high impact + low effort first (quick wins). High impact + high effort only if PM approves it. |
| 4. Assigning | 10 min | Each prioritized item has an owner and a due date (the next cooldown week). |
| 5. Rules | 5 min | Whatever showed up twice gets written as a design system rule, so it checks itself. |
| 6. Wrap-up | 5 min | Result: the list of design debt agreed for the next cooldown week, published in Design's wiki. |

## Prioritization criteria

| Criterion | Weight |
| --- | --- |
| Frequency: how many users run into the debt per day or per week | High |
| Severity: does it block?, does it confuse?, or does it just look bad? | High |
| Cascade: do other design decisions inherit the problem? | Medium |
| External visibility: do prospects see it in demos?, do customers see it in production? | Medium |
| Effort: what the fix costs in PD and Engineering hours | Taken into account |

## Anti-patterns to avoid

- **Piling up without prioritizing.** The backlog grows on its own. Without a monthly review, nobody sees it.
- **Taking care of new items only.** Old debt is the kind that drags you down the most. Don't drop it for being old.
- **Going after the whole backlog in one cooldown week.** Capacity is limited. Three to five items is realistic.

## What comes out of it

- A prioritized list for the next cooldown week (3 to 5 items with an owner and a due date).
- An up-to-date design debt backlog in the project management tool.
- A summary for the team (a message in Design's channel).
