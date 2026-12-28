# Review and fix

A design system drifts with every small change: a hand-coded color, a button that's almost the same, an exception nobody wrote down. Here's how to see it in time, who fixes it and what to do when what's wrong is the rule.

## The two questions

- **Does it exist?** The value or the component is in the system. A hand-coded color doesn't pass. A script answers this one.
- **Does it mean the right thing?** It's used for what it's for. A gray meant for footnotes, used in the main text, exists and is still wrong. An agent answers this one with the rules in front of it.

Start with the first one, which is cheaper. With it, Morales's auditor found 43 problems. When he added the second one, on the same files, it found 64.

## How serious it is

Without levels, twenty small warnings bury the one that matters. Four are enough:

| Level | What it is | What happens |
| --- | --- | --- |
| Blocks | It leaves someone unable to use it, or breaks a rule the team marked as required | The change doesn't go in |
| Error | A hand-coded value, a repeated component, a retired word | It gets fixed before it goes in, or it's approved as an exception |
| Warning | It exists, and it seems to be used for something else | A person looks at it |
| Note | It could be better | It goes to the design debt |

The review also says what it did **not** get to check. Without that, "no problems" can mean it didn't look.

## The cycle

![A cycle of five steps. Review, done by a script with an agent. Report and propose, an agent. Approve, a person. Fix, an agent or whoever codes. From there you review again.](assets/graficos/en/ciclo-del-sistema.svg)

| Step | What happens | Who |
| --- | --- | --- |
| Review | The change gets checked against the rules | A script, and an agent for what takes judgment |
| Report | A list comes out, sorted by severity: what, where and which rule it breaks | An agent |
| Propose | Each problem comes with its exact fix and its why | An agent |
| Approve | The fix is accepted, or the exception is approved | A person. Small things with a written rule are solo |
| Fix | It gets applied and reviewed again | An agent or whoever codes |

### What's solo and what needs a call

They're the same [three questions](#/personas-y-agentes:how-to-tell-which-one-it-is) as always. In the design system they almost always end up like this:

| Solo | Needs a call |
| --- | --- |
| Swapping a hand-coded value for the same one with a name | Changing, adding or removing a rule |
| Updating the map and the fields that come from the code | Creating a component or retiring it |
| Fixing copy against the guide | Approving an exception |
| Marking what drifted | Any fix the user is going to notice |

## When it's the rule that's wrong

Sometimes everything complies and it looks wrong. A review checks that the rules were followed. Whether the rule is any good, someone has to notice.

1. Someone sees something odd on a screen.
2. They run the review to find out if the rules were followed.
3. If they weren't, you fix the screen.
4. If they were, the mistake is in the rule, and it's PD's.
5. PD fixes it at the source and the fix reaches the whole product.

In a case Morales tells, a developer noticed that a warning was hard to read. The component complied with everything. The problem was the yellow scale, which he had put together badly: he redid it and published the change in about an hour. If she had put in another color by hand, that warning would have looked fine and all the others would still be wrong.

For this to work, whoever sees something odd has to know who to tell, and that nobody is going to get upset.

## Exceptions

They show you where a rule is incomplete. If the same one already has three, it has to be rewritten.

Each exception says which rule it doesn't follow, why, who approved it and when you'll look at it again. In the cooldown week you read them together: some become part of the rule and others get removed.

## How often

| When | What you do |
| --- | --- |
| On every change | The review runs by itself |
| Every week | PD audits a [sample](#/guias/auditar-a-un-agente) of what the agents did solo. What they correct for the second time becomes a rule |
| In the cooldown week | The [Design Debt Review](#/guias/design-debt-review) looks at the exceptions, what's retired and still in use, and what came up more than once |
| Every quarter | You ask the agent the [ten questions](#/sistema-de-diseno/volverlo-agentico:step-1-measure-how-an-agent-does-today) again, and remove the rules that are no longer needed |

## How you know it's working

- The number of deviations per cycle goes down.
- The same thing gets corrected fewer times.
- Engineering moves ahead without asking about visual consistency.
- The system covers more screens.

How each one is measured is in [Design's metrics](#/disciplinas/diseno/metricas).
