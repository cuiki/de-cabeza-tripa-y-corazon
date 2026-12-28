<!-- Copy of content/en/sistema-de-diseno.md, content/en/sistema-de-diseno/como-se-escribe-una-decision.md, content/en/sistema-de-diseno/las-cuatro-capas.md, content/en/sistema-de-diseno/revisar-y-corregir.md, content/en/sistema-de-diseno/quien-hace-que.md. It's generated with herramientas/skills.js: changes go in the wiki. -->

# Design rules an AI can read

## What agentic means

There are two levels. The first one is already useful on its own, and a team can stay there as long as it likes.

| Level | What the agent does | What it needs |
| --- | --- | --- |
| Agent-ready | It **uses** the system. It finds the component that already exists, understands what it's for and doesn't invent another one | The decisions written down and a map of what there is |
| Agentic | It also helps **maintain** it. It checks what was built against the rules, says what drifted and proposes the fix | The above, plus a review on every change |

At both levels, a script counts whatever can be counted, and decisions carry a person's name.

The two levels come from Cristian Morales Achiardi, who published how he put his together. This document builds on his work. What's his and what we added here is in [How proven it is](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/en/sistema-de-diseno/que-tan-probado-esta).

## Which case are you in

*Drawing: Three paths that reach the same place. If you don't have a system: write ten decisions, choose a library and make six complete components. If you outgrew it: count what there is, decide what stays and change each screen as you touch it. If it's already solid: measure how an agent does, write what each thing is for and turn on the review. All three reach a system that people and agents read.*

Answer yes, partly or no. If you don't code, ask Engineering or an agent to go through it with you.

1. Does every color, space and font size have a name, and does the product take them from a single place?
2. Do the components that repeat the most exist only once?
3. Do Design and Engineering call them the same thing?
4. Is it written down when to use each one, and why?
5. Does something warn you when a change breaks the rules?

| If you answered | Your case | Go here |
| --- | --- | --- |
| No to 1 and 2 | There's no system. An installed library with no decisions of your own also counts | [Start from scratch](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/en/sistema-de-diseno/empezar-de-cero) |
| No or partly to any of the first three | There is one, and you outgrew it | [Bring it up to date](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/en/sistema-de-diseno/ponerlo-al-dia) |
| Yes to the first three | It's solid, and agents still can't read it | [Make it agentic](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/en/sistema-de-diseno/volverlo-agentico) |
| Yes to all five | It's already agentic | [Review and fix](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/en/sistema-de-diseno/revisar-y-corregir) |

If you're torn between two, take the one higher up. Whatever's missing there is going to get in the way of the next one.

## What holds in all three cases

1. **The decision comes before the component.** First you write what has to happen and why. The component is the shape it takes in your technology, and that changes.
2. **One thing has one name.** The same one in design, in code and in the agent's instructions.
3. **A script counts what can be counted.** It gives the same result every time it runs. The agent decides when to run it and reads the result.
4. **One of them leads: the code or Figma.** The other one gets updated from it. How to choose is in [The four layers](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/en/sistema-de-diseno/las-cuatro-capas:does-the-code-lead-or-does-figma).
5. **Following a rule is solo. Changing it needs a call.** It's the same split as in [People and agents](rules.md).
6. **You start with one part of the product.** You measure it, and with that you decide if the next one is worth it.

## First, the whole why

"The button is round because it conveys warmth" gives only one reason, and that reason is another way of saying round. To know if a decision has something to hold on to, ask why until you reach something outside of design:

- **People.** What's happening to them, where they are and how rushed they are.
- **The brand.** How it wants to treat those people.
- **The technology.** What the screen, the phone or the connection can handle.
- **The business or the law.** What was promised and what has to be complied with.

*A made-up example, in the app used to collect a market's stall fees:*

> **The total to collect goes in the largest size on the screen.**
>
> - Why? Because it's the first thing the manager looks for.
> - Why do they look for it first? Because they collect standing up, with people in line and the phone half an arm away.

It ends there, because that already happens in the market, outside of design.

To check it, change the last link: if the manager collected sitting in an office, would the total still be that big? If the decision would change too, the chain is real.

When the chain runs out at the first question, what you have is a matter of taste. You're allowed to have one. Write it that way, "Memo prefers it," so nobody defends it like a law.

## The four parts of a rule

*Drawing: A sign with the four parts of a rule. When: a screen with more than one action. What to do: only one gets the main color. Why: the manager collects in a rush and has to find it without reading. Exception: the day's collection repeats it at the end, because the list is long; Memo approved it.*

| Part | What it says | In the example |
| --- | --- | --- |
| When | The situation where it applies | A screen with more than one action |
| What to do | What has to happen, with no room for interpretation | Only one gets the main color. The rest go in secondary |
| Why | The reason, all the way to something outside of design | The manager collects in a rush and has to find it without reading |
| Exception | When it doesn't apply, and who approved it | The day's collection repeats it at the end, because the list is long. Memo approved it |

The why is what keeps the rule alive. When the brand, the technology or the screen changes, someone is going to have to decide if it still applies, and without the reason, all they can do is obey it or delete it.

## From the loose phrase to the rule

| In someone's head | Written as a rule |
| --- | --- |
| "Red is for sensitive things" | The danger color is used only for actions that can't be undone, like canceling a stall |
| "Let it breathe" | The space between two cards is always the same one, the one called `large` |
| "Keep the buttons short" | A button has one to three words and starts with a verb: "Record payment" |
| "Make it clear something's missing" | A field with an error says what happened and how to fix it, below the field and without deleting what the person typed |

The test: show the rule and two screens to someone who wasn't in the meeting. If they pick the right one without asking you, the rule works.

## To copy

```markdown
## [Short name of the rule]

- **When:** [the situation]
- **What to do:** [what has to happen]
- **Why:** [the reason, all the way to something outside of design]
- **Right:** [an example]
- **Wrong:** [an example]
- **Exception:** [which one and who approved it, or "none"]
- **How it's checked:** [with a script / with an agent / by eye]
- **Where it came from:** [a study, a test or someone's judgment]
- **Made the call:** [name] · [date]
```

## What a script does, what an agent does and what a person does

| | Its job | For example |
| --- | --- | --- |
| A script | What has only one right answer | Counting uses, finding hand-coded colors, generating the map, seeing if a card is missing a field |
| An agent | What takes reading and judging | Deciding when to run the script, noticing that two components do the same thing, proposing the fix |
| A person | What someone has to answer for | Choosing the rule, approving an exception, retiring a component |

Morales reports that once a script made the map, the agent's results barely changed from one run to the next. If it gives you a different answer every time, check whether you're asking it to count.

## Review and fix

A design system drifts with every small change: a hand-coded color, a button that's almost the same, an exception nobody wrote down. Here's how to see it in time, who fixes it and what to do when what's wrong is the rule.

### The two questions

- **Does it exist?** The value or the component is in the system. A hand-coded color doesn't pass. A script answers this one.
- **Does it mean the right thing?** It's used for what it's for. A gray meant for footnotes, used in the main text, exists and is still wrong. An agent answers this one with the rules in front of it.

Start with the first one, which is cheaper. With it, Morales's auditor found 43 problems. When he added the second one, on the same files, it found 64.

### How serious it is

Without levels, twenty small warnings bury the one that matters. Four are enough:

| Level | What it is | What happens |
| --- | --- | --- |
| Blocks | It leaves someone unable to use it, or breaks a rule the team marked as required | The change doesn't go in |
| Error | A hand-coded value, a repeated component, a retired word | It gets fixed before it goes in, or it's approved as an exception |
| Warning | It exists, and it seems to be used for something else | A person looks at it |
| Note | It could be better | It goes to the design debt |

The review also says what it did **not** get to check. Without that, "no problems" can mean it didn't look.

### The cycle

*Drawing: A cycle of five steps. Review, done by a script with an agent. Report and propose, an agent. Approve, a person. Fix, an agent or whoever codes. From there you review again.*

| Step | What happens | Who |
| --- | --- | --- |
| Review | The change gets checked against the rules | A script, and an agent for what takes judgment |
| Report | A list comes out, sorted by severity: what, where and which rule it breaks | An agent |
| Propose | Each problem comes with its exact fix and its why | An agent |
| Approve | The fix is accepted, or the exception is approved | A person. Small things with a written rule are solo |
| Fix | It gets applied and reviewed again | An agent or whoever codes |

#### What's solo and what needs a call

They're the same [three questions](rules.md) as always. In the design system they almost always end up like this:

| Solo | Needs a call |
| --- | --- |
| Swapping a hand-coded value for the same one with a name | Changing, adding or removing a rule |
| Updating the map and the fields that come from the code | Creating a component or retiring it |
| Fixing copy against the guide | Approving an exception |
| Marking what drifted | Any fix the user is going to notice |

### When it's the rule that's wrong

Sometimes everything complies and it looks wrong. A review checks that the rules were followed. Whether the rule is any good, someone has to notice.

1. Someone sees something odd on a screen.
2. They run the review to find out if the rules were followed.
3. If they weren't, you fix the screen.
4. If they were, the mistake is in the rule, and it's PD's.
5. PD fixes it at the source and the fix reaches the whole product.

In a case Morales tells, a developer noticed that a warning was hard to read. The component complied with everything. The problem was the yellow scale, which he had put together badly: he redid it and published the change in about an hour. If she had put in another color by hand, that warning would have looked fine and all the others would still be wrong.

For this to work, whoever sees something odd has to know who to tell, and that nobody is going to get upset.

### Exceptions

They show you where a rule is incomplete. If the same one already has three, it has to be rewritten.

Each exception says which rule it doesn't follow, why, who approved it and when you'll look at it again. In the cooldown week you read them together: some become part of the rule and others get removed.

### How often

| When | What you do |
| --- | --- |
| On every change | The review runs by itself |
| Every week | PD audits a [sample](audit-an-agent.md) of what the agents did solo. What they correct for the second time becomes a rule |
| In the cooldown week | The [Design Debt Review](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/en/guias/design-debt-review) looks at the exceptions, what's retired and still in use, and what came up more than once |
| Every quarter | You ask the agent the [ten questions](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/en/sistema-de-diseno/volverlo-agentico:step-1-measure-how-an-agent-does-today) again, and remove the rules that are no longer needed |

### How you know it's working

- The number of deviations per cycle goes down.
- The same thing gets corrected fewer times.
- Engineering moves ahead without asking about visual consistency.
- The system covers more screens.

How each one is measured is in [Design's metrics](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/en/disciplinas/diseno/metricas).

## The split by topic

Each topic gets only one call, as in the whole [system](rules.md).

| Topic | Whose call | Check first with | An agent helps |
| --- | --- | --- | --- |
| Which decisions become a rule, and the exceptions | PD | EM | Gather what was corrected more than once |
| Colors, type, spaces and their names | PD | EM | Check contrast and find the ones you don't need |
| Whether a new component is needed | PD | EM | Look for something that already solves it |
| Base library, where the code lives and whether the code or Figma leads | EM | PD | Compare options |
| How a component gets built and tested | EM | PD | Prepare it with the template |
| What blocks a change and what only warns | EM | PD | Count how many warnings were true |
| How much time it gets, and when | PM | PD and EM | Gather the data on what it costs |
