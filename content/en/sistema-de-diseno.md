# Design system

It's a product's design decisions, written down so that whoever designs, whoever codes and the agents working with them can follow them. The components, the Figma file and the documentation all come out of it.

It's in the [shared foundation](#/base-compartida) because every discipline uses it and at least two of them take care of it. Design writes the decisions, Engineering turns them into code and Product makes room for them in the plan.

## What it's for

An agent builds with what it finds. If the decisions aren't written down, it copies the first screen it sees, mistakes and all, and it does it fast.

When they're written down, it follows them from the first version. And if something comes out wrong, you fix it in one place and the fix reaches the whole product.

## What agentic means

There are two levels. The first one is already useful on its own, and a team can stay there as long as it likes.

| Level | What the agent does | What it needs |
| --- | --- | --- |
| Agent-ready | It **uses** the system. It finds the component that already exists, understands what it's for and doesn't invent another one | The decisions written down and a map of what there is |
| Agentic | It also helps **maintain** it. It checks what was built against the rules, says what drifted and proposes the fix | The above, plus a review on every change |

At both levels, a script counts whatever can be counted, and decisions carry a person's name.

The two levels come from Cristian Morales Achiardi, who published how he put his together. This document builds on his work. What's his and what we added here is in [How proven it is](#/sistema-de-diseno/que-tan-probado-esta).

## Which case are you in

![Three paths that reach the same place. If you don't have a system: write ten decisions, choose a library and make six complete components. If you outgrew it: count what there is, decide what stays and change each screen as you touch it. If it's already solid: measure how an agent does, write what each thing is for and turn on the review. All three reach a system that people and agents read.](assets/graficos/en/tres-rutas.svg)

Answer yes, partly or no. If you don't code, ask Engineering or an agent to go through it with you.

1. Does every color, space and font size have a name, and does the product take them from a single place?
2. Do the components that repeat the most exist only once?
3. Do Design and Engineering call them the same thing?
4. Is it written down when to use each one, and why?
5. Does something warn you when a change breaks the rules?

| If you answered | Your case | Go here |
| --- | --- | --- |
| No to 1 and 2 | There's no system. An installed library with no decisions of your own also counts | [Start from scratch](#/sistema-de-diseno/empezar-de-cero) |
| No or partly to any of the first three | There is one, and you outgrew it | [Bring it up to date](#/sistema-de-diseno/ponerlo-al-dia) |
| Yes to the first three | It's solid, and agents still can't read it | [Make it agentic](#/sistema-de-diseno/volverlo-agentico) |
| Yes to all five | It's already agentic | [Review and fix](#/sistema-de-diseno/revisar-y-corregir) |

If you're torn between two, take the one higher up. Whatever's missing there is going to get in the way of the next one.

## What holds in all three cases

1. **The decision comes before the component.** First you write what has to happen and why. The component is the shape it takes in your technology, and that changes.
2. **One thing has one name.** The same one in design, in code and in the agent's instructions.
3. **A script counts what can be counted.** It gives the same result every time it runs. The agent decides when to run it and reads the result.
4. **One of them leads: the code or Figma.** The other one gets updated from it. How to choose is in [The four layers](#/sistema-de-diseno/las-cuatro-capas:does-the-code-lead-or-does-figma).
5. **Following a rule is solo. Changing it needs a call.** It's the same split as in [People and agents](#/personas-y-agentes).
6. **You start with one part of the product.** You measure it, and with that you decide if the next one is worth it.

## How much of it is yours, depending on your size

| | On your own | One team | Several teams |
| --- | --- | --- | --- |
| Who decides the rules | You, with the design hat on | PD, and EM on the technical side | One person who answers for the system, with someone from each team |
| Where it is | In your project folder | In the repository, next to the components | In a versioned package that everyone installs |
| What's enough | Ten decisions and the values with a name | The four layers, for what's used the most | The four layers and the review on every change |

## How it connects to the rest

**With [Evidence](#/evidencia).** A design rule is a hypothesis about what works for people. Write down where it came from: a study, a test or someone's judgment. When the evidence changes, so does the rule.

**With [Development](#/desarrollo).** Building it or bringing it up to date is an initiative, and it competes for capacity like any other: it goes through [Opportunity Mapping](#/plantillas/opportunity-solution-tree), it has its [Initiative Spec](#/plantillas/initiative-spec) and it closes with its [Impact Report](#/plantillas/impact-report). The everyday care goes in the cooldown weeks, along with the [Design Debt Review](#/guias/design-debt-review).

**With the [Disciplines](#/disciplinas).** Each craft has its role. The split is in [Who does what](#/sistema-de-diseno/quien-hace-que), and Design's own part is in [its playbook](#/disciplinas/diseno/papel-en-el-sistema-de-diseno).

## What's in here

What always applies:

- [How to write a decision down](#/sistema-de-diseno/como-se-escribe-una-decision)
- [The four layers](#/sistema-de-diseno/las-cuatro-capas)
- [Review and fix](#/sistema-de-diseno/revisar-y-corregir)
- [Who does what](#/sistema-de-diseno/quien-hace-que)
- [How proven it is and where it comes from](#/sistema-de-diseno/que-tan-probado-esta)

What depends on your case:

- [If you don't have one: start from scratch](#/sistema-de-diseno/empezar-de-cero)
- [If you outgrew it: bring it up to date](#/sistema-de-diseno/ponerlo-al-dia)
- [If it's solid: make it agentic](#/sistema-de-diseno/volverlo-agentico)
