# How proven it is and where it comes from

This document builds on what Cristian Morales Achiardi, a product designer, has published. He measures what he does and shows it, and that makes it possible to say how far it goes. There are parts of our own too, and here they're kept apart.

## What he measured

He did 11 runs in 4 days on the same code, with the same questions and a single model: 5 with no map and no instructions, and 6 with them.

| | Unprepared | Prepared |
| --- | --- | --- |
| Right answers | 65% | 100% |
| How much it changed from one run to the next | 26.5% | 0.04% |
| Tokens it used | 27.2 thousand | 28.2 thousand |

He also reports that the answers came out 58% faster.

## How far it reaches

- **It's one person measuring their own work,** on one project and with one model. It's a signal that points the way. Other teams still have to repeat it.
- **He's the only designer at a small company,** with direct access to the code. He says himself that he doesn't have the recipe for big teams.
- **A system that fixes itself is still a goal.** Today his audits, reports and proposes the fix. A person approves it.

## What's his and what's ours

| From Morales | Added here |
| --- | --- |
| The chain of reasons that reaches something outside of design | The market example, and writing tastes down as tastes |
| The rule as a contract: when, what to do and why | The exception, with the name of who approved it, as a fourth part |
| Values, intent, map and instructions | Who drafts each one and whose call it is |
| Having a script calculate the data and the agent decide when to run it | The table with what a script, an agent and a person each do |
| Having the code lead and Figma follow | How to choose which one leads |
| Components that are born complete, and the review on every change | Having the review warn first and block later |
| Agent-ready and agentic, and the three steps: audit, report, compose | The three cases, their routes and the five questions |

The split of calls comes from [People and agents](#/personas-y-agentes). No team has run all three routes from start to finish. If you try one, [tell me](#/acerca) what helped and what got in the way.

## Sources

If you're only going to read two, start with 2 and 9.

**Towards an agentic design system**, on how he built his:

1. [Building an AI-ready design system](https://www.giorris.dev/thoughts/building-an-ai-ready-design-system)
2. [Towards an agentic design system](https://www.giorris.dev/thoughts/towards-an-agentic-design-system): the two levels, the three steps and the tests
3. [Design system documentation as structured metadata](https://www.giorris.dev/thoughts/design-system-documentation-as-structured-metadata): each component's card
4. [Mapping your design system for AI agents](https://www.giorris.dev/thoughts/mapping-your-design-system-for-ai-agents): the map
5. [Agent orchestration for design systems](https://www.giorris.dev/thoughts/agent-orchestration-for-design-systems): the instructions
6. [Encoding governance on agentic design systems](https://www.giorris.dev/thoughts/encoding-governance-on-agentic-design-systems): existing and meaning the right thing
7. [The human layer in agentic design systems](https://www.giorris.dev/thoughts/the-human-layer-in-agentic-design-systems): when it's the rule that's wrong
8. [What building agentic systems taught me](https://www.giorris.dev/thoughts/what-building-agentic-systems-taught-me): what changes for teams

**Design systems foundations**, on where a decision comes from:

9. [Articulation is design craft](https://www.giorris.dev/thoughts/articulation-is-design-craft): the chain of reasons
10. [Design systems are contracts, not libraries](https://www.giorris.dev/thoughts/design-systems-are-contracts-not-libraries): the parts of a rule
11. [Building language for design systems](https://www.giorris.dev/thoughts/building-language-for-design-systems): the shared vocabulary

Also:

- [His whole system, on a map you can walk through](https://agentic-design-system-visualization.vercel.app/)
- [Shane P. Williams's interview with Morales](https://www.designsystemscollective.com/you-dont-fix-the-output-you-fix-the-system-cristian-morales-achiardi-on-agentic-design-3892531d7d31), on contracts and too much context
- [The public Design Tokens format](https://www.designtokens.org/), from the W3C group
