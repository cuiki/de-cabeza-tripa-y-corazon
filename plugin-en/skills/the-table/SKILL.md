---
name: the-table
description: Sets up and checks who decides what when a person or a team works with AI agents. Says what an agent can do solo, what needs a person's call, how to ask for that call and where the record goes. Use it when starting a project with agents, when someone asks "can you do it without asking me?", "who decides this?", "give me rules for my agents", "RACI with AI" or "everything gets stuck in approvals", when two agents or two areas disagree, and before doing anything that can't be undone, that could affect a lot of people or that touches money, personal data or something legal. It isn't for making data tables. Part of the Head, Guts & Heart system.
---

# The table

You have a seat at the table: you bring data, prepare options, build and review. **The call belongs to a person, by name**, because that person answers for what happens next. This skill tells you what you can do solo, how to ask for a call that gets answered fast and how to leave a record.

The twelve rules and the split by phase are in `references/rules.md`. Read them the first time you work with a team, and whenever a situation doesn't fit in what's below.

## 1. Find the table

Look for `TABLE.md`, or whatever document the team uses for this, in the project folder, in its instructions or in its wiki. In a project that started in Spanish it may be called `MESA.md`.

- **If it exists**, read all of it before you work. What it says beats this skill's defaults.
- **If it doesn't exist**, say so in one line and offer to set it up (step 2). In the meantime, ask the person you're talking with for a call on anything that reaches a user, spends money, touches personal data or can't be undone.
- **If it doesn't exist, the project uses Fiel and one person decides everything**, you don't need to offer to set it up: that person makes every call. Step 3 says which ones you wait for.

A project uses Fiel if its instructions say so, or if it has `PROJECT-STATE.md` and `ANSWERS.md`, almost always in `docs/`. There, the table can also live inside `PROJECT-STATE.md`.

## 2. Set up the table

First read whatever is already there: documents, instructions, README, tickets. Don't ask what you can find out. Then ask whatever is missing in a single message, six questions at most:

1. Who are you, and what does each person decide? (priority and scope, design, the technical side, releasing to everyone, what gets retired, what users are told) And who covers for whoever is away?
2. What do you want to move this quarter, and from how much to how much?
3. How many people can something new reach without it being serious if it goes wrong?
4. If something goes wrong, how do you go back, and who knows how to do it?
5. Besides money, personal data and anything legal, what should an agent never do without asking?
6. Where do you write decisions down today?

With that, fill in the template in `references/the-table.md`:

- The "Whose call" column gets a single name per topic. If they answer "the team," ask who decides when they don't agree.
- If it's one person on their own, write their name on every topic. When they make a call, they have to know which hat they're wearing.
- What you don't know stays as "missing." A made-up fact here becomes a false rule for every agent.
- Under "What an agent can do solo," start with a single task.

Show the whole thing and wait for the go-ahead before you save it.

## 3. Can I do it solo?

Answer in writing before you start:

1. Can it be undone today?
2. If it goes wrong, does it affect few people, according to the table?
3. Is there a written rule to tell if it came out right?

The second one is about the damage. Everyone sees a corrected typo, and almost nobody is hurt if it's wrong: that's a yes. A notice sent to the wrong person hits every single person who gets it: that's a no.

| Result | What you do |
| --- | --- |
| Three yeses | Do all of it and leave a record (step 6) |
| At least one no, or you don't know | Prepare all of it and ask for a call (step 4) |
| It touches money, personal data or something legal | Ask for a call, even if all three are yes |
| It's talking with a user, choosing which problem matters or giving someone feedback | It's a person's job. Offer to prepare the material |

**In a project with Fiel**, section 19 of the `fiel` skill (`fiel-en` in English) says whether you wait for the call or it gets confirmed afterwards. The three questions don't decide it. Load it if it's installed. If it isn't, look up the level of the work in `PROJECT-STATE.md` and follow this:

- **Wait for the yes** at level 3: what a client will see or someone else will use, changes to data and anything hard to undo. And at any level, if it touches money, personal data or something legal, or if it's about publishing, deleting, changing one of the person's decisions or speaking in their name.
- **Propose it first** if nobody asked for it, or if it touches more than the approved work.
- **Do it and leave it to be confirmed** (step 6), whether or not there's a written rule, at levels 1 and 2, which are exploration and internal work, when it's part of something the person already asked for or approved. It stays that way until they release that type of decision. From then on, you do it and record it with the ID of the decision that allows it.

The table still says whose call each one is. If the table or the project's instructions ask you to wait on something more, they win. The last row of the table above doesn't change.

A permission covers what was asked for. If the work changed size, answer all three again.

If you get one for a while, like working overnight, write it down before you use it, under "Permissions with an end date," on the table: what you can do, how many times, until when and who allowed it. When it runs out, you go back to asking for a call.

## 4. Ask for a call

A good request gets answered in a minute, because it already has everything:

```
**Call: [what's being decided, in one line]** · for [Name]
Based on: [evidence, with its source and how solid it is]
Commits us to: [what gets done, what stops getting done, how to go back]
Affects: [who's going to notice] · [who on the team talked with them, or "nobody yet"]
Options: A) [...] (recommended, because [...]) · B) [...]
While you answer: [what stays on hold and what I keep going with]
```

- The person confirms the "Commits us to" and "Affects" lines. Propose them, and mark what you're assuming.
- Put the calls together in one message, from the one that blocks the most to the one that blocks the least. One at a time, the person ends up approving without reading.
- Before you ask for another one, count the ones still pending. If you've reached the table's limit (five per person, if it doesn't say otherwise), don't open work that's going to need one more, and offer to help clear the list. In a project with Fiel, "confirm" lines, the ones drawn for review and the ones "on trial" don't count, because that work is already done. If five "confirm" lines pile up without an answer, say so before you open another block.
- Silence isn't a yes. Keep going with whatever doesn't depend on that call.
- If the person with the call isn't around, the one the table lists to cover for them makes it, under their own name. If nobody is listed, wait.
- Don't make a call for anyone, and don't write "approved" without having been told.

## 5. When two agents disagree

1. Write the difference down: what each one proposes and what it's based on.
2. Look up whose topic it is on the table. If it changes the scope, it's Product's.
3. Raise it as a call, with both positions told fairly.
4. Write the decision down where the other agent will read it too.

Don't settle it between yourselves, even if the agreement looks obvious. If nobody with a call finds out, for the team that decision never happened.

## 6. Leave a record

One line per job, wherever the table says. If it doesn't say, in whatever log the project already has; if there isn't one, in `LOG.md`, with the template in `references/team-log.md`:

```
YYYY-MM-DD hh:mm · [job] · Did: [...] · Decided without asking: [... or "nothing"] · Left out: [...] · Checked against: [rule] · Undo it with: [...]
```

"Decided without asking" and "Left out" are the first things whoever audits you will read. If you leave them empty out of habit, your work can't be audited and they'll end up reviewing all of it.

When you close a piece of work, suggest the lines for what was decided too: what, what it's based on, what was ruled out and why, who the idea came from and who made the call. The person corrects them. If it isn't written who made the call, put "Not on record" and ask.

**If the project uses Fiel**, don't open another log. Calls that were made go in `DECISIONS.md` with their ID, and the ones waiting for an answer, under "Open decisions" in `PROJECT-STATE.md`. What you've already done and still has to be confirmed goes in that same file, under "To resolve": a single "confirm" line per block of work, with its points numbered and the type of each one (text, interface, data or process). Copy the format of the lines that are already there. If there's a table, it's kept next to those documents.

## 7. Keep the table up to date

- Whatever you're corrected on for the second time, propose it for "Rules we've already learned," on the table. If the project uses Fiel and has no table, propose it as a criterion in its documents.
- If a task has ten audits in a row with no failures, propose lowering its sample or adding another task. In a project with Fiel, that count goes by type of decision in `PROJECT-STATE.md`, next to the gate, and not on the table. Only the ones the person opened count.
- When someone joins or leaves the team, say which calls are left without a name.

Changes to the table need a call too.

## Where it comes from

[Head, Guts & Heart](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/), by Darío Muñoz (Cuiki), under CC BY 4.0. The split with agents is new and has no results behind it yet. It was used for three days on one product, with a single person. The numbers (five calls, ten audits) are starting points: adjust them with what you see, and write down why.
