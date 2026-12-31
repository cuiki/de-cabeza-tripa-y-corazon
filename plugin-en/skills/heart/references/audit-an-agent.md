<!-- Copy of content/en/guias/auditar-a-un-agente.md. It's generated with herramientas/skills.js: changes go in the wiki. -->

# How to audit an agent's work

*A guide for the whole team · across phases*

An agent delivers more than you can read. Auditing means picking a sample and reviewing it in depth, the way a market manager counts the cash box of three stalls picked at random. With this guide you'll know what to ask, how many jobs to open and what to do with what you find.

It applies rules 6, 7 and 8 from [People and agents](rules.md).

## When

- **What went out solo:** a sample every week, and the full review in the cooldown week.
- **What needs a call:** before you make it. Here the sample is one: that job.
- **After a scare:** as soon as something fails in front of a user, everything that agent did of that kind during the cycle.

Set aside 10 to 15 minutes per job. If an audit takes longer, it's almost always because the agent didn't leave a record, and that's already your first finding.

## Who

Whoever has the call on that topic: PD audits design, EM audits the technical side, PM audits product.

- **If you work on your own**, audit the next day. Right after you finish, everything looks good.
- **If you want help**, another agent can do the first pass and flag what looks odd. It never reviews its own work, and the verdict is yours.

## Before the five: the assignment

First, read what was asked for. A piece of work can meet everything and still be wrong, because the assignment already carried the mistake: it took for granted a permission nobody checked, or it counted one failure where there were two. If that's the case, fix the assignment and write it down. The work gets reviewed again against the new one.

Ask whoever builds, person or agent, to tell you before starting.

## The five questions

| # | Question | What you do | Red flag |
| --- | --- | --- | --- |
| 1 | What did it decide without asking? | Read its record and look for the decisions it made along the way | There's no record, or there's a decision that needed a call |
| 2 | Do its conclusions go all the way to the data? | Pick three at random and follow them to the source | The source doesn't exist, doesn't say that, or is another AI's answer |
| 3 | Which rule did it check against? | Ask it for the rule and compare it with the result yourself | It answers "it looks fine," or the rule isn't written |
| 4 | What did it leave out? | Ask what it found that didn't add up and what it didn't get to | "Nothing." There's always something |
| 5 | Can it be undone today? | Try going back, or check that someone tried it | The way back is written and nobody has tried it |

## The verdict

| Verdict | When | What's next |
| --- | --- | --- |
| **Pass** | All five come out well | You write it down and that's it |
| **Pass with a fix** | There's a mistake that doesn't change the result | You fix it. If it's the second time, you write the rule |
| **Fail** | A conclusion doesn't reach its data, it made a call that wasn't its to make, or it can't be undone | You undo it or stop it, and review everything of the same kind |

When you record a "fail," look first for what the agent was missing: a rule, a piece of data, a clear limit. If it was missing the rule, the fix is to write it.

## How many to open

The sample goes up and down with what you find:

*Drawing: Three moments: with a new task you open all of them; with ten good ones in a row, one in five; with another ten without a failure, one in ten. A "fail" takes you back to opening all of them.*

1. **A new task:** all of them, until ten in a row pass.
2. **After that:** one in five, picked at random.
3. **With ten more and no failures:** one in ten.
4. **With a "fail":** all of them again.

Pick them with a die, a draw or the last digit of the task number. If you pick them by eye, you end up opening the ones you already knew were fine.

These numbers are to get you going. If you find nothing in a month, open fewer. If you find something every week, the problem is in the rules.

## Where you write it down

One line per audit in the log of the [Initiative Spec](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/templates/initiative-spec/), or on [The table](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/the-table/) sheet if the work doesn't belong to an initiative:

> [Date] · [job] · [who audited it] · [pass / pass with a fix / fail] · [what turned up] · [new rule, if there was one]

In the [Cycle Close](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/templates/cycle-close/) you count them and decide which sample each task gets in the next cycle.

## Anti-patterns to avoid

- **Skimming and approving.** Three conclusions followed all the way down tell you more than twenty pages you flipped through.
- **Auditing only what went wrong.** That way you never know how much comes out well, and you can't let go of anything.
- **Fixing it by hand and keeping quiet.** The agent never finds out and does it again. Write the correction down in the [team log](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/templates/team-log/) and, if it happens again, write the rule.
- **Using the audit to grade a person.** You're reviewing the work and the rules. Someone's performance is a conversation for their 1:1.
