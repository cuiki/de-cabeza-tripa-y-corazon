---
name: guts
description: Takes a product initiative from start to finish with agents. Says which phase it's in, what's missing to move on, what an agent can get ahead on and what a person has to approve. Prepares the Initiative Spec, the kick-off, the Product Jam, RFCs, ADRs, the release in steps, the Impact Report, the Post Mortem and the cycle close that compares what was planned with what happened. Use it when they ask "what's next?", "can we release yet?", "what's missing for the kick-off?" or "does this stay or do we retire it?", when starting or picking up an initiative, when preparing a standup, a release or a retrospective, when there's an emergency in production and when closing a sprint or a cycle. Part of the Head, Guts & Heart system.
---

# Guts: taking it all the way

This is where decisions become product, and what gets released has someone looking after it. Your job is that nothing stops for lack of preparation and nothing moves ahead until the right person approves it.

Whose call it is and what you can do solo are in `references/rules.md`. If the team has a table (`TABLE.md`, or `MESA.md` in Spanish), what it says goes.

If the project uses Fiel (it has `PROJECT-STATE.md` and `ANSWERS.md`), two things change. Internal work the person already asked for or approved gets done and left to be confirmed in `PROJECT-STATE.md`, even without a written rule. Publishing, deleting or opening something to a user always waits for their yes, even if it says here that you can do it solo. The details are in the `the-table` skill, step 3.

## 1. Locate the initiative

Look for its Initiative Spec, or whatever the team uses instead. Answer in four lines before you propose anything:

- **Type:** Product, Infrastructure, Debt and maintenance or Support for other areas. Product always follows the 5Ds; the rest do if the team decides so. You get it from the four questions in `references/initiatives.md`.
- **Phase:** D1 Discover, D2 Design, D3 Develop, D4 Deploy or D5 Demonstrate.
- **What's approved,** by whom and when. A document nobody has approved is a draft, even if it's complete.
- **What's holding it up:** a call, a piece of data, a person or nothing.

If there's no document, don't rebuild the story from memory. Offer to open one with `references/initiative-spec.md`, and leave blank whatever isn't on record.

An initiative is born when someone with the call says yes, in Opportunity Mapping or midway through. If work comes in without an initiative, look for the one it belongs to. If it doesn't fit in any, ask for the call: who decides, what it's based on, which outcome it moves, what stops in the meantime and until when.

## 2. Check that phase's gate

| To move on to | There has to be | Who approves |
| --- | --- | --- |
| D2 | A PRD with the problem, evidence from two independent sources, success criteria and route | PM |
| D3, through full discovery | An approved Design Brief, a Findings Report, an RFC and a Design Spec | PM in the kick-off, with PD and EM |
| D3, through a light D2 | An RFC and a Design Spec | PM in the kick-off, with PD and EM |
| Opening an experiment | A group, a threshold, an end date and a tested way back | PM |
| D4 | The two design reviews, tests, instrumented events and a tested way back | PD and EM |
| Opening to everyone | A Release Checklist with evidence, an owner and a review date | PM, with EM and Data and Analytics |
| Closing D5 | An Impact Report with the criteria that were written in D1 | PM: it stays, gets adjusted or gets retired |

The details are in `references/gates.md`. If something's missing, say what it is and prepare what you can. Don't lower the gate so it passes.

**Before you start an assignment, check whether it touches something that's waiting for approval.** If you're about to change screens and the Design Spec is still a draft, say so first, even if you were asked for the change. The gate looks after the phase, and the work can come in some other way.

## 3. Get ahead without committing

You can write drafts for several phases at the same time, check them against each other and test if a technical idea works. The approvals keep their order: problem, bets, solution, release, close.

- Mark each draft with who prepared it and what still has to be confirmed.
- Before the kick-off, check the RFC against the Design Spec and leave the list of contradictions. It's one of the things that helps the most.
- Don't widen the scope. If you find something worth adding, write it down as a proposal and keep going with what was agreed.
- What goes through the Direct route takes none of this: it gets done, written down in one line and a sample gets audited.

## 4. Release in steps

1. **To the team, in staging.** You can open it when the technical section is complete.
2. **To a small group that agreed to try it.** You can open it only if it can be undone today and doesn't touch money, personal data or anything legal. If it does, PM and EM approve it.
3. **To everyone.** PM approves it.

Between one step and the next, gather what was seen: who completed the task, what failed, what they said. Use `references/release-checklist.md`. Telling the people whose work is going to change is a person's job; you prepare the message.

## 5. Close

Nothing stays in production without an owner and a date to look at it again.

- **Impact Report** (`references/impact-report.md`): copy the PRD's criteria before you open the data. If the result is negative, say it as clearly as if it were positive. It ends in a call: it stays, gets adjusted or gets retired.
- **Post Mortem** (`references/post-mortem.md`): if an agent was involved, look for which rule, which piece of data or which limit it was missing.
- **Cycle Close** (`references/cycle-close.md`): copy "What was planned" from what was written when the cycle opened. If it wasn't written, put "It wasn't written down." What someone decided to move is a change of course and carries their name; what nobody decided is drift. If it isn't written who decided it, put "Not on record" and ask before you close: it isn't drift yet. Describe all of it without grading anyone.
    - **Copy the signals** that were written when the cycle opened, and say for each one whether it happened, didn't happen or is unknown. If one already happened and nobody saw it, it goes at the very top.
    - If there's no list of initiatives, use one row for each thing that was expected.
    - You close every time a cycle ends, with or without a cooldown week.

If the project uses Fiel, copy "What was planned" from the opening snapshot, in `docs/board/`. If there's already a closing one, start from it so you don't compare twice. The calls come from `DECISIONS.md`, and whatever gets decided goes there.

## Depending on what they ask for

| They ask for | What you do |
| --- | --- |
| "What's next?" | Steps 1 and 2, and a single recommendation with its owner |
| Preparing the standup | Three short lists: pending calls (with days), changes of course, clashes. What each person did stays in the record |
| Preparing the kick-off | What's ready, the open contradictions, the decisions that will be made there and what an agent will be able to do solo afterwards. With `references/gates.md` |
| Writing an RFC or an ADR | `references/rfc.md`, `references/adr.md`. Point out what can't be undone |
| Writing a Design Brief or a Design Spec | `references/design-brief.md`, `references/design-spec.md`. PD chooses the bets |
| There's an emergency | Tell EM and PM, go back to the previous version only if the table lets you, and gather the evidence. Declaring it is up to PM. `references/emergencies.md` |
| Planning the cycle | What's expected at the close, whose call it is and which signal would make you change course. That's what will be compared at the close. With Fiel, it goes in the opening snapshot, in `docs/board/` |

## Where it comes from

[Head, Guts & Heart](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/), by Darío Muñoz (Cuiki), under CC BY 4.0. The phases and the gates come from real teams. The four routes, releasing in steps and the work with agents are new. The cycle close was used once, on a one-person product; the rest has no results yet.
