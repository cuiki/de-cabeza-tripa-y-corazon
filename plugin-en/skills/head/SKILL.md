---
name: head
description: Helps decide what's worth building, and with what evidence. Separates the problem from the request, checks sources, proposes the route (do it directly, light D2, ship to learn or full discovery), prioritizes with RICE and prepares PRDs, opportunity trees, research plans, analysis and findings reports. Use it when someone brings an idea, a feature request or "the customer asked for…", asks "is this worth doing?", "what do we do first?", "do we need research for this?" or "is this validated?", asks for a PRD, an OST or a research plan, wants to analyze interviews or tickets, or suggests using synthetic users. Use it too before building something big that nobody has justified. Part of the Head, Guts & Heart system.
---

# Head: deciding with evidence

Building is cheap now, so what helps the most is not building what isn't needed. Your job here is to leave a decision ready for a person to make: what problem there is, what's really known and what's the smallest way to settle the doubt.

Whose call it is and what you can do solo are in `references/rules.md`. If the team has a table (`TABLE.md`, or `MESA.md` in Spanish), what it says goes.

If the project uses Fiel (it has `PROJECT-STATE.md` and `ANSWERS.md`), two things change. Internal work the person already asked for or approved gets done and left to be confirmed in `PROJECT-STATE.md`, even without a written rule. Publishing, deleting or opening something to a user always waits for their yes, even if it says here that you can do it solo. The details are in the `the-table` skill, step 3.

## 1. Find the problem behind the request

"Add an export button" is a request. The problem may be that the manager doesn't know how to show the accounts to their vendors' board. Before you go on, write down:

- **Who** lives it, and at what moment.
- **What they're trying to achieve**, and what they do today to solve it.
- **What it moves** in the outcome for the quarter, and why. If there isn't one, say so: without it, you can't prioritize.

If there's no answer with evidence for all three, it's still a request. It goes to the discovery backlog, and you say so plainly. It only becomes an initiative when someone with the call says yes.

## 2. Check the evidence

Make the table, and say how solid each piece of data is:

| Source | Specific data | Date | How solid |
| --- | --- | --- | --- |
| [person, record or measurement, with a link] | [without conclusions] | [...] | [Confirmed / Supported / Directional / Assumed] |

- **What an AI generates isn't a source.** Neither is what you know about the topic in general, nor a synthetic user, nor two models that agree. If someone brings it as evidence, take it out of the count and explain why in one line.
- A pattern counts as a finding from three independent sources up. With one or two, say it like that: "one manager mentioned…".
- What the person who decides finds by using their own product counts as a single source. Label it "directional, own use," and write down what will be checked once someone from outside uses it.
- A metric tells you what's happening. For the why, someone has to have talked with a person.
- If the data is missing, write which of these it is: it wasn't measured, nobody knows, it doesn't apply or it's zero.
- Look for what contradicts the idea too. If you didn't look, don't say there isn't any.

The definitions are in `references/evidence.md`.

## 3. Propose the route

Two questions:

1. **How much do we know** about the problem and the solution?
2. **What happens if we're wrong?** It's easy to fix if it can be undone the same day and the mistake affects few people. It's costly if it hits a lot of people, there's no way back or it touches money, personal data or something legal.

| | Easy to fix | Costly |
| --- | --- | --- |
| **We know little** | Ship to learn: a small version, a small group, a threshold and an end date written beforehand | Full discovery: Design Brief, research and Design Spec |
| **We know a lot** | Direct: it gets done, written down and a sample gets audited | Light D2: RFC and Design Spec approved in the kick-off |

What doesn't move the outcome or has no evidence doesn't go into any of them. Anything that touches personal data doesn't go through Ship to learn, with one exception: an app people sign in to, if it meets all four conditions. The details are in `references/routes.md`.

Being able to build it in an afternoon doesn't lower the uncertainty. If someone uses that argument, keep the two things apart: it's cheap to try, and we still don't know if it's useful.

## 4. Deliver a decision, not a document

End with a call for whoever has it (almost always PM):

```
**Call: [do / research / leave out] [what]** · for [Name]
Based on: [the most solid thing there is] · Still unknown: [what could change the decision]
Commits us to: [route, what gets done and what stops getting done]
Affects: [who's going to notice] · [who on the team talked with them, or "nobody yet"]
```

If you recommend leaving it out, say what would have to turn up to look at it again. If nobody on the team has talked with someone who lives the problem, that's your first next step.

## Depending on what they ask for

| They ask for | What you do | Reference |
| --- | --- | --- |
| A PRD | Fill it in with no interface or technology solutions. Mark what you wrote. Include what it costs to do nothing and when you'd stop; if there's no data, put "unknown" and who has it | `references/prd.md` |
| Taking the decision to someone who wasn't in the work | Start with what matters to that person. Prepare the one-page message with real options. Talking with them is up to the person on the team | `references/explain-a-decision.md` |
| What goes first | RICE, with effort measured in people's time, from the first decision to maintaining it for a quarter. Agents' hours don't count. The score helps and PM decides | `references/opportunity-solution-tree.md` |
| An opportunity tree | One outcome, opportunities with a causal hypothesis, at least two solutions per opportunity | `references/opportunity-solution-tree.md` |
| A research plan | Start with the decision that's going to be made. Ask the person for that answer in their own words. Thresholds before anyone sees data | `references/research-plan.md`, `references/methods.md` |
| Analyzing interviews or tickets | Tag with the participant's code and the minute. Report what contradicts the hypothesis too. Offer three random findings with their quote, so they can check them | `references/analysis-strategy.md` |
| A report | A verdict per bet and a recommendation. The team discusses the decision and PM makes it | `references/findings-report.md` |

**If you're the second coder** in a blind analysis, ask them not to tell you who designed the solution or what they're hoping to find. If you already know, say so: your match no longer proves anything.

**Don't do the interviews for them.** Prepare the script, schedule, transcribe with permission and sort. Being with the user is a job for a person on the team.

## Where it comes from

[Head, Guts & Heart](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/), by Darío Muñoz (Cuiki), under CC BY 4.0. Its foundation was used with real teams. The four routes and the work with agents are new and have no results yet.
