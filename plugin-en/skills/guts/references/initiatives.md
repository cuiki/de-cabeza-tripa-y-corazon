<!-- Copy of content/en/desarrollo/iniciativas.md. It's generated with herramientas/skills.js: changes go in the wiki. -->

# Initiatives

An initiative is work that someone with the call said yes to, and that you'll want to look back on to see if it was worth it. Everything the team does belongs to one.

When everyone knows which one their work belongs to, you can see where the time goes and who decided it. There are four types, and each one answers a different question.

*Drawing: Four boards, one per type of initiative, with the question it answers. Product: which problem we're solving, for whom, and which outcome moves. Infrastructure: what will take us less effort. Debt and maintenance: what will stop failing or costing. Support for other areas: who it helps, and with what.*

## Which type is it?

Answer these questions in order and stop at the first yes:

1. **Does what you deliver stay outside the product?** It's Support for other areas.
2. **Does it fix something already in use, without changing what it's for?** It's Debt and maintenance.
3. **Is it only for the team to work with?** It's Infrastructure.
4. **Does it end up changing what the customer uses?** It's Product.

If two people answer differently, whoever makes the call on outcome, priority and scope in [The table](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/the-table/) decides.

## Product

It changes what the customer uses. It's there to solve a problem that already has evidence, and to move the [outcome for the quarter](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/development/the-metrics-hierarchy/#the-outcome-for-the-quarter) by doing it.

- **Which question it answers:** Which problem are we solving, for whom, and which outcome should move?
- **What the work is:** Research, design, build, launch and measure. It always follows the [5Ds](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/development/the-5ds-cycle/), with a [PRD](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/templates/prd/) and an [Initiative Spec](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/development/the-initiative-spec/).
- **What would make it good:** The outcome moved as much as you wrote, by the date you wrote.

| Subtype | What it is | Example |
| --- | --- | --- |
| A feature | Something the customer can't do today | Exporting the fee collection report to PDF |
| An area of the product | Several screens that solve one problem together | All of fee collection, from the moment the fee is generated until the receipt arrives |
| A retirement | Removing something nobody uses, that doesn't solve the problem or costs more than it gives | Turning off the notice board nobody opens |

## Infrastructure

It improves how the team works. It's there so the initiatives that follow cost less.

- **Which question it answers:** What will take us less effort?
- **What the work is:** Building and documenting what several initiatives share, and moving today's work to the new way.
- **What would make it good:** The team already uses it, and what used to be hard takes less. To be able to say so, write down beforehand what it costs today, in hours, back-and-forth or bugs.

| Subtype | What it is | Example |
| --- | --- | --- |
| [Design system](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/design-system/) | The components, the values and their rules | Getting every collection form to use the same components |
| Agents and ways of working | The skills, rules and permissions that people and agents work with | Writing the tone guide an agent checks the copy against |
| Measurement | The events and dashboards that tell you what happened | Knowing which step new managers get stuck on |
| Technical platform | The environments, the tests and the way you ship | Being able to go back to the previous version the same day |

## Debt and maintenance

It fixes something already in use, without changing what it's for. It takes care of what the customer already has.

- **Which question it answers:** What will stop failing or costing?
- **What the work is:** Fixing, updating and tidying up. Small things take the [Direct route](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/development/the-fork/#direct), and a sample gets audited.
- **What would make it good:** What was failing stopped failing, or it costs less to keep. You answer once, for the whole initiative.
- **How it gets approved:** Once a quarter, with its limits: which parts you can touch, how big the change can be and with which test.

| Subtype | What it is | Example |
| --- | --- | --- |
| Bugs and adjustments | Whatever doesn't do what was specified, and small changes | The total in the report doesn't match the sum of the debts |
| Technical debt | Code that works and costs more to change every time. EM sets its limits | The late fee calculation is written in three places |
| [Design debt](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/guides/design-debt-review/) | Screens that kept old rules. PD sets its limits | Three screens use the previous button |
| A change of provider or version | The same thing, on a different base | Sending notices through another provider |

## Support for other areas

What you deliver stays outside the product, and another area uses it. It's there so that area can do its part.

- **Which question it answers:** Who does it help, and with what?
- **What the work is:** Whatever the area needs: a page, a guide, an analysis. Whoever asks for it says what they'll use it for and by when.
- **What would make it good:** The area used it for what they asked.

| Subtype | What it is | Example |
| --- | --- | --- |
| Sales and marketing | What helps someone find out about the product or choose it | A price calculator for the public site |
| Customer Success | What helps someone who's already a customer, outside the product | The guide a market gets when it starts |
| Leadership | What the company needs to make a decision | The data to decide if the basic plan goes up in price |

If the same request comes back every month, check if there's a Product or Infrastructure initiative in there.

## What the yes includes

All four need a call and say beforehand what would make them good. Product ones always follow the 5Ds. The other three follow them if the team decides so.

| | |
| --- | --- |
| Who proposes it | Anyone on the team, or an agent |
| Who approves it | Whoever makes the call on outcome, priority and scope in [The table](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/the-table/). It's almost always the PM |
| When it's born | When that person says yes, in [Opportunity Mapping](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/templates/opportunity-solution-tree/) or midway |
| What that yes says | Who decides it, what it's based on, which outcome it moves, what stops in the meantime and until when |
| What it opens | The first decision, which problem gets attention. The ones that follow keep their [order](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/development/the-5ds-cycle/#the-5ds-are-the-order-of-the-decisions) |

## Small adjustments and emergencies

**An adjustment** goes inside the initiative under way. If it fixes something that's already in use, it goes in the one for Debt and maintenance. When it needs a call of its own, or something has to stop to do it, it's a separate initiative.

**An emergency** gets handled right away, with its [protocol](emergencies.md). When it's over, you log it in the one for Debt and maintenance, because it fixes something already in use.

## Rearrange the work you already have

It works the same if you're on your own. You give the yeses, and it's worth writing them down.

1. **Gather everything in progress.** Projects, to-dos and favors, from every list.
2. **Give each thing a type,** with the four questions.
3. **Group them.** Work that's after the same thing is one initiative, even if three people do it.
4. **Write down who said yes and what would make it good.** If nobody did, take it to whoever makes the call.
5. **Set aside what has no initiative.** Either it hasn't been placed yet or someone still has to decide it.
6. **Look at how much time goes to each type.** The system doesn't suggest a percentage. Ask yourselves if someone decided that split.

## Add your own subtypes

The ones on this page are examples. A subtype helps when the initiatives under it get approved or measured the same way. Start with the ones you already have in progress and add another when you need it.

## Tricky cases

| Case | Where it goes |
| --- | --- |
| A new design system component | Infrastructure. If it also changes what the customer can do, that part is Product |
| Switching payment providers | Debt and maintenance if vendors keep paying the same way. Product if they can now pay another way |
| A dashboard with collection data | Support if Leadership asked for it to make a decision. Infrastructure if the team will use it every week. Product if managers will see it |
| Something a single customer asked for | It's a [request](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/development/glossary/#request) until someone with the call says yes |
| Work that fits in two types | It goes in the one that explains why it was approved. If the other part needs its own call, it's another initiative |
