# Who does what

A design system sits between Design and Engineering, and what sits between two is easy for nobody to take care of. This is the split.

## The split by topic

Each topic gets only one call, as in the whole [system](#/personas-y-agentes:the-twelve-rules).

| Topic | Whose call | Check first with | An agent helps |
| --- | --- | --- | --- |
| Which decisions become a rule, and the exceptions | PD | EM | Gather what was corrected more than once |
| Colors, type, spaces and their names | PD | EM | Check contrast and find the ones you don't need |
| Whether a new component is needed | PD | EM | Look for something that already solves it |
| Base library, where the code lives and whether the code or Figma leads | EM | PD | Compare options |
| How a component gets built and tested | EM | PD | Prepare it with the template |
| What blocks a change and what only warns | EM | PD | Count how many warnings were true |
| How much time it gets, and when | PM | PD and EM | Gather the data on what it costs |

## What each one takes care of

**Design** writes the decisions, adds the why and answers for what comes out of them. Its own part, with its time and how you grow at this, is in [Design's role](#/disciplinas/diseno/papel-en-el-sistema-de-diseno).

**Engineering** chooses the technical base, turns the decisions into code and connects the review to every change. It also says so when a rule can't be built the way it's written.

**Product** makes room for it in the plan and asks about it at the cycle close. Without time assigned, the system gets taken care of "when we can."

**Customer Success** is the first to hear when something is confusing. If several people get stuck on the same thing, the problem may be in a rule.

**Data and Analytics** helps you know which components and which screens are used the most, so you can start there.

**Agents** search, count, write drafts, review and propose. Each one works for a person, and its limit is that person's limit.

## If you work on your own

Every call is yours. The risk is writing a rule with the design hat on and skipping it with the engineering one because it's urgent. When that happens, write it down as an exception: by the third one you'll see if the rule is wrong or if it was just the rush.

## If you're several teams

- **One person answers for the system.** They can have another job as well. When nobody knows who to ask, every team makes its own copy.
- **Every team proposes.** Whoever needs something different brings it to the system before building it on their own: what's missing, in which case and what they tried.
- **There's a deadline for answering.** If no answer comes, the team moves ahead with an exception written down, and it's reviewed in the cooldown week.
- **Changes come with a version and a notice.** Each team knows what changed, what it has to do and by when.

This is our own proposal. Morales works as the only designer at a small company, and he says he doesn't have the recipe for big teams.

## What goes on The table

These rows go under "Who makes which call," on your team's [Table](#/plantillas/la-mesa):

```markdown
| Topic | Whose call | Check first with |
| --- | --- | --- |
| Design system rules, values and components | [PD] | [EM] |
| Library, system code and what blocks a change | [EM] | [PD] |
| How much time the design system gets | [PM] | [PD and EM] |
```

And this, under "What an agent can do solo":

```markdown
| Task | Which rule it's checked against | Sample you audit |
| --- | --- | --- |
| Swap hand-coded values for the same ones with a name | [values file] | [1 in 5] |
| Update the component map | [script] | [1 in 10] |
```
