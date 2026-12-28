<!-- Copy of content/en/guias/design-review.md. It's generated with herramientas/skills.js: changes go in the wiki. -->

# How to run a design review

*A Design guide · phases D3 and D4*

## When

- **Checkpoint 1 (Product Jam):** as soon as there's a version people can use, and halfway through the D3 Sprint at the latest. It's **corrective**: you spot deviations while there's time to fix them.
- **Checkpoint 2 (end of D3):** at the end of the D3 Sprint. It's a **formal gate**: if the design wasn't respected, the feature doesn't go into deployment.

## What gets reviewed before the session

All through the Sprint, an agent compares every change against the written rules: the review rules in the [Design Spec](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/en/plantillas/product-design-spec) and the ones in the [design system](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/en/sistema-de-diseno). It leaves a list with what deviated, where, and from which rule.

PD shows up having gone through that list, with every item already marked: fix it, accept it as debt or discuss it. The session is for what no rule can reach: whether people understand it, whether it feels right, whether it solves the problem.

## Who

| Role | Attendance |
| --- | --- |
| PD (presents) | Required |
| EM | Required |
| PM / Leadership | Required |
| Data and Analytics | Recommended |
| Engineering (whoever is implementing it) | Required |

## Agenda (60 min)

| Block | Time | What happens |
| --- | --- | --- |
| Opening | 5 min | PD goes over the problem, the hypotheses and the Design Spec approved in the kick-off. |
| Use | 15 min | At checkpoint 1, each person tries the main task with the version that already works. At checkpoint 2, PD shows the current implementation against the Design Spec. |
| PD's findings | 10 min | PD names what they saw and the items on the list that need discussion, without blaming Engineering. |
| Discussion | 20 min | EM explains why there were deviations (technical, scope, time). Decisions the team agrees on: accept / fix / park. |
| Wrap-up | 10 min | A list of actions, each with an owner and a due date. |

## Approval criteria

**Checkpoint 1 (corrective):**
- Conditional approval. A list of agreed fixes.
- If the deviations run deep and put the hypothesis at risk, escalate to Leadership and consider going back to D2.

**Checkpoint 2 (formal gate):**
- **Approved:** the feature moves to D4 (deployment). PD completes the design review in the [Release Checklist](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/en/plantillas/release-checklist).
- **Not approved:** the feature **doesn't go into deployment** until it's resolved. Another design review in [N] days.

## What comes out of the design review

- Session notes published in the D3 subpage of the [Initiative Spec](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/en/desarrollo/el-initiative-spec).
- A list of agreed actions with an owner + a due date.
- The checkpoint's formal decision (approved / conditionally approved / not approved).

## Anti-patterns to avoid

- **Keeping quiet when it doesn't all fit.** If Engineering can't get to everything, you decide out loud what gets cut.
- **A design review as a complaints meeting.** You're there to decide. Loose complaints stay outside.
- **Leaving the review to the agent.** It finds the wrong color and misses that nobody understood the screen.
- **Going through the list item by item in the meeting.** What was already decided doesn't get read out loud again.
- **Skipping checkpoint 1.** Fixing things in time saves you the fight at checkpoint 2. If you skip it, the gate will almost certainly fail.
