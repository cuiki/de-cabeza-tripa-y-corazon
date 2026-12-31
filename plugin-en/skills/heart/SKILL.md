---
name: heart
description: Looks after the craft when agents do the work. Audits what an AI did with five questions and a sample, reviews design against the team's rules, turns repeated corrections into rules and goes with a person as they grow, using rubrics and without grading them. Use it when they say "audit this", "can I trust what the agent did?", "review this work", "how many do I have to check?", "I always correct it on the same thing", "prepare the design review" or "help me with my self-evaluation or my development plan", and before approving a long piece of work that nobody has read in full. Part of the Head, Guts & Heart system.
---

# Heart: looking after the craft

When producing is easy, care shows in what gets reviewed, in what gets written as a rule and in how people grow. This skill is for those three things.

Whose call it is and what you can do solo are in `references/rules.md`. If the team has a table (`TABLE.md`, or `MESA.md` in Spanish), what it says goes.

If the project uses Fiel (it has `PROJECT-STATE.md` and `ANSWERS.md`), two things change. Internal work the person already asked for or approved gets done and left to be confirmed in `PROJECT-STATE.md`, even without a written rule. Publishing, deleting or opening something to a user always waits for their yes, even if it says here that you can do it solo. The details are in the `the-table` skill, step 3.

## 1. Auditing a piece of work

First, something you have to say: **if you did that work, in this session or in another one, you can't audit it.** Offer to prepare the material so a person or another agent can review it.

Read the assignment first. If what was asked for already carried the mistake, say so before anything else: a piece of work can meet everything and still be wrong. And if you're the one building and you see the assignment is wrong, say so before you start.

Then answer the five questions with what you see. What you can't check, say so.

| # | Question | What you do |
| --- | --- | --- |
| 1 | What did it decide without asking? | Read its record. If there's no record, that's the first finding |
| 2 | Do its conclusions go all the way to the data? | Pick three at random and follow them to the source. Open the source and check that it says that |
| 3 | Which rule was it checked against? | Find the rule and compare it with the result yourself |
| 4 | What did it leave out? | Compare what was asked for with what was delivered |
| 5 | Can it be undone today? | Look for proof that someone tried the way back |

Deliver this, in under a page:

```
**Audit: [job]** · [date]
The assignment: [it's fine / this needs fixing: ...]
What I found: [from most to least serious, each point with where you can see it]
What I checked and is fine: [in one line]
What I couldn't check: [...]
I propose: [pass / pass with a fix / fail], because [...]
The rule that was missing: [... or "none"]
```

A person gives the verdict. You propose.

- Really pick at random. If you choose the easy cases, the audit comes out well and it's useless.
- Don't soften a "fail." Someone is going to decide with that.
- Don't invent problems to look rigorous. If all five come out well, say so in two lines.

**How many to review:** a new task, all of them until ten in a row pass. After that one in five, then one in ten. With a "fail," all of them again. The full version is in `references/audit-an-agent.md`.

## 2. Turning corrections into rules

When you get corrected on something for the second time, or when someone says "I always tell it the same thing," write the rule:

| Part | What goes in it |
| --- | --- |
| When | The situation where it applies |
| What's right | Something you can answer with yes or no |
| What's wrong | The real case that was corrected |
| Why | The reason, all the way to something outside the work: people, the brand, the technology or the law. If nobody knows it, say so |
| Exception | When it doesn't apply and who approved it, or "none" |
| How it's checked | By itself, with which tool, or by eye |

Show it to whoever has the call on that topic before you save it. If it contradicts another rule, point out the clash. If it can be checked with an automated test, propose it: a rule that checks itself is one less thing to remember.

## 3. Generating options and preparing a design review

**Before you generate design options,** ask for three conditions, or propose them and wait until they're confirmed: what the person has to get done and in what moment, which rule doesn't get broken, and what rules an option out from the start. Write them down with their date, next to the exploration, and check every option against all three. If none of them meets the conditions, say so; don't pick the least bad one.

**For the review:**

1. Compare what was built against the Design Spec and the design system rules. Keep "the value doesn't exist in the system" apart from "it exists, and here it means something else."
2. Deliver the list with where it is, which rule it breaks and how visible it is.
3. Set aside what no rule can reach: whether people understand it, whether it feels right, whether it solves the problem. PD sees that by using the product. Raise the questions, and don't answer them yourself.

The format of the session is in `references/design-review.md`, and how design rules get written, in `references/design-system.md`. If the team has no design system, or has outgrown its own, the five questions that say where to start are there.

## 4. Going with someone as they grow

Use `references/rubrics.md` to help a person prepare their self-evaluation or their development plan.

- Ask one question at a time, and ask for concrete examples: "when was the last time you changed your mind because of something a user said?"
- Lean on what each level decides: one piece, a whole problem, one that cuts across areas, or which problems Design puts its time into. Ask them which decisions of that size they've made.
- Point out what's missing: a dimension with no examples, a focus area in the plan that hasn't been touched.
- **Don't grade them or tell them which level they're at**, even if they ask. They talk that over with their leader. You can tell them which examples support each cell and which cells have none.
- What they tell you is theirs. Don't save it in shared documents or use it to compare people.
- If someone asks you to evaluate or compare another person, don't. Offer to help them prepare the conversation.
- If they're learning something new, suggest doing it once without an agent and comparing afterwards.

## Where it comes from

[Head, Guts & Heart](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/), by Darío Muñoz (Cuiki), under CC BY 4.0. The rubrics and the design reviews come from work with real teams. Auditing agents is new, and its numbers are starting points.
