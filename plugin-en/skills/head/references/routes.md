<!-- Copy of content/en/desarrollo/la-bifurcacion-discovery-vs-delivery.md. It's generated with herramientas/skills.js: changes go in the wiki. -->

# The Fork: discovery and delivery

The path an initiative takes depends on two questions:

1. **How much do we know?** There's **low uncertainty** if we already have enough evidence (tickets, data, validated requests), and **high uncertainty** if we don't understand the problem or the solution well yet.
2. **What happens if we're wrong?** It's **easy to fix** if you can undo it the same day and the mistake affects few people. It's **expensive** if it hits a lot of people, there's no way back, or it touches money, personal data or something legal.

The first one used to be enough, because building was almost always expensive. Today there are things you can test with ten people in the time it takes to set up the meeting to discuss them, and others where a mistake costs the same as ever. The second question tells them apart.

*Drawing: A matrix with two axes: how much we know and what it costs to be wrong. With high uncertainty, if it's easy to fix you ship to learn, and if it's expensive it goes to full discovery. With low uncertainty, if it's easy to fix it goes direct, and if it's expensive it gets a light D2. Whatever doesn't move the outcome or has no evidence doesn't get in.*

| | Easy to fix | Expensive |
| --- | --- | --- |
| **High uncertainty** · discovery track | Ship to learn | Full discovery |
| **Low uncertainty** · delivery track | Direct | Light D2 |

There are still two tracks. Each one now has a short route and a full one.

Being able to build something in an afternoon tells you nothing about the problem. If you know little, you still know little. What changed is that you can find out in a different way.

## Direct

We already know what's correct and, if it goes wrong, it's undone the same day and hardly anyone is hurt by it.

- **What gets in:** errors against a clear rule, copy, adjustments that respect the design system, small debt.
- **What it asks for:** one line in the log with what changed, which rule it was checked against and how to go back.
- **Who does it:** whoever sees it first, or an agent solo.

It doesn't need an Initiative Spec or a kick-off, and it doesn't wait for Opportunity Mapping either. Afterwards, [you audit a sample](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/en/guias/auditar-a-un-agente).

## Light D2

We already know what to do, and a mistake would be expensive. Since there are no bets to validate, you don't write a Design Brief or do research. You do need the [RFC](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/en/plantillas/rfc) and the [Design Spec](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/en/plantillas/product-design-spec), approved in the kick-off. You skip the research, and you still define the solution.

## Ship to learn

Sometimes the most honest way to settle a doubt is to have people use the real thing. You build a small version and open it to a small group so you can learn. That's research, and it has its rules:

1. **The group is small, and they know they're testing something.**
2. **The threshold and the end date get written first.** What we'd have to see to keep going, and which day it gets switched off.
3. **The way back is ready, and it's been tested.**
4. **Someone talks with those people.** Usage data tells you what they did. To find out why, talk with at least three.
5. **Never with money, personal data or anything legal.** That goes through full discovery.

It needs a short [Research Plan](research-plan.md), with the objective, the group, the threshold and the date. PM signs it.

On the end date, the team discusses build, pivot or no build, and PM signs. If it's build, the initiative moves into delivery with a light D2 so it can open to everyone. If it isn't, you switch it off and write down what it taught you. Leaving it on "while we see" is launching it without anyone having decided to.

*Example: we don't know if managers would find it useful to see the stalls on a map. We put together a simple map and open it to eight markets that agreed to try it, for three weeks. Threshold: at least five of them open it on three different market days. In the second week, PD talks with four of them.*

## Full discovery

We know little, and being wrong is expensive. This is the long way: a [Design Brief](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/en/plantillas/product-design-brief) with its bets, [research](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/en/evidencia) and a Design Spec, before you build for production. Along the way, agents help prepare, sort and cross-check. Talking with users and choosing the bets is up to a person.

## Who decides the route

The PM decides each initiative's route during Opportunity Mapping and writes it in the "Track" field of its Initiative Spec. An agent can propose it, with both answers and the data behind them.

The decision can change. If a lot of new uncertainty shows up during delivery, the initiative goes back to discovery. If something that was going Direct turns out to touch money or can't be undone, it stops and needs a call.

In your project management tool, it's best to have one board for discovery and another for delivery, both inside a "Product" folder.
