<!-- Copy of content/en/personas-y-agentes.md. It's generated with herramientas/skills.js: changes go in the wiki. -->

# People and agents

You can already have several agents researching, designing and building at the same time. This page says what's up to them, what's up to you, and how to review their work without reading all of it. It applies to the whole system: if another page says something different, this one wins.

## Who sits at the table and who makes the call

An agent has a place at the table. It brings data, prepares options, builds and reviews. The **call** belongs to a person.

Making the call is deciding something with your name on it: which problem gets attention, what ships, who gets it, what gets retired. In the [responsibility matrix](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/development/raci-responsibility-matrix/), the call is the A, for accountable. An agent does fit in the other three letters.

The reason is practical. When a decision goes wrong, someone faces the user, pays for the fix and changes course. Whoever carries that has to be the one who decided.

What takes effort has changed too. The usual ways of making product were designed when building was the expensive part, so almost everything went through a meeting before it started. With agents, the first thing to run out is the attention of whoever decides. If everything waits for your okay, the work gets stuck with you and you end up approving without reading. That's why there are fewer calls here, and each one has to carry more.

### What a complete call includes

It's three lines. If one of them is empty, you can't make the call yet:

1. **What it's based on.** The evidence, with its source and how solid it is.
2. **What it commits you to.** What will be done, what stops being done and how you'd go back if it goes wrong.
3. **Who it affects.** Who will notice, and who on your team talked with those people.

An agent can prepare all of the first one. You write the other two.

*Drawing: An order slip with the three lines of a call. What it's based on, which an agent can prepare. What it commits you to and who it affects, which a person writes. At the bottom, the name of who makes the call: Laura, PM.*

*Here's what one looks like, in a made-up example:*

> **Call: send a message to vendors who are more than 30 days behind**
>
> - **Based on:** 9 of 12 managers already send that message by hand. March interviews, confirmed.
> - **Commits us to:** answering the questions that come in through that channel. It can be switched off from settings the same day.
> - **Affects:** vendors who are behind. Support talked with five of them.
> - **Whose call:** Laura, PM · April 14.

## Three ways of working

| Way | What the agent does | What you do | When |
| --- | --- | --- | --- |
| **Solo** | Does all of it and leaves a record | Review a sample afterwards | It can be undone, a mistake affects few people and there's a written rule |
| **Needs a call** | Prepares all of it, with options and what each one implies | Decide, with your name on it | It commits the team, a mistake affects many people, or it touches money, personal data or something legal |
| **Yours** | Helps: schedules, takes notes, searches, sorts | Do it yourself | Talking with users, choosing which problem matters, taking care of your people |

### How to tell which one it is

*Drawing: Three doors in a row: can it be undone today?, if it goes wrong, does it affect few people?, and is there a written rule? With three yeses, the agent does it solo and you review a sample. With one no, or if it touches money, personal data or something legal, it needs a call: the agent prepares it and a person decides.*

Answer three questions before you start:

1. Can it be undone today?
2. If it goes wrong, does it affect few people?
3. Is there a written rule to tell if it came out right?

With three yeses, the agent goes solo. With one no, it needs a call. If it touches money, personal data or something legal, it needs a call even with three yeses.

The second question is about harm. Everybody sees a corrected piece of copy, and if it comes out wrong, hardly anyone is hurt by it: that's a yes. A payment reminder that reaches the wrong vendor hurts every person who gets it: that's a no.

Each team defines how many is "few people" in [The table](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/the-table/), along with who makes which call.

### Where it gets written down: The table

[The table](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/the-table/) is a sheet with three things: who's on the team, who decides each topic and what an agent can do solo. You fill it in before you give an agent any work. The agent reads it every time it starts, and when something needs a call, it can see whose call it is.

## The twelve rules

| # | Rule | Why | How to check it |
| --- | --- | --- | --- |
| 1 | Every call belongs to a person with a name | Someone answers for what happens next | The [log](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/templates/team-log/) says who decided and when |
| 2 | Each topic is one person's call | With two people in charge, the topic goes in circles, and with agents it goes in circles faster | When two agents disagree, both know whose call it is. If the clash is about scope, it goes to Product |
| 3 | A call says what it's based on, what it commits you to and who it affects | With an empty line, you're deciding blind | All three lines are written |
| 4 | An agent goes solo only if it can be undone, a mistake affects few people and there's a written rule | If it fails, the damage is small and you can see it | The three answers are written down before starting |
| 5 | Money, personal data and legal matters always need a call | A small mistake there is already serious | The agent doesn't have the technical permission to do it without you |
| 6 | What nobody reviewed before gets audited after | Without a sample, you can't know if it still does it well | Each cycle has audits on record, with their results |
| 7 | What you correct twice becomes a rule | The third time, you're doing the agent's work | The rule is where the agent reads it and, if possible, checks itself |
| 8 | Every conclusion goes all the way back to its data | An agent sounds just as sure when it's right as when it makes things up | You open three conclusions at random and each one leads to its source. The threshold was written before anyone saw the data |
| 9 | What an AI generates doesn't count as a source | It tells you what the model already had. Your user wasn't part of it | In the evidence table, every source is a person, a record or a measurement |
| 10 | Whoever makes the call has listened to someone who lives the problem | The summary leaves out exactly what you didn't expect | This quarter they were in at least one session, call or visit about that problem |
| 11 | There's a limit to pending calls | With more than you can read, you approve without reading | Once you hit the limit, nobody starts work that needs another call |
| 12 | Everything that ships has an owner and a date to decide if it stays, gets adjusted or gets retired | Building it was cheap, and you pay to maintain it every month | Nothing is in production without those two facts |

The numbers are a starting point: five pending calls per person, one session per quarter and the samples in the [audit guide](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/guides/audit-an-agent/). Change them based on what you see in your team, and write down why.

## Phase by phase

| Phase | The agent goes solo | The agent prepares and a person makes the call | Up to a person |
| --- | --- | --- | --- |
| D1 · Discover | Gathers and sorts tickets, metrics and interviews. Looks for contradictions | Which opportunity gets in, and by which route (PM) | Talking with users. Choosing the outcome |
| D2 · Design | Makes prototypes to learn, variations, and drafts of the Design Brief, the RFC and the Design Spec. Checks them against each other | The bets with their threshold, and build / pivot / no build (the team discusses it and PM decides) | Moderating sessions with users. Deciding which bet is worth testing |
| D3 · Develop | Builds, tests, documents and checks against the written rules | Scope changes (PM). Architecture and data (EM). Whatever the design didn't foresee (PD) | Using the first version in the Product Jam |
| D4 · Deploy | Opens the release to the first small group when it meets rule 4. Gathers the evidence for the Release Checklist | Opening it to everyone (PM, with EM's confirmation) | Telling the people whose work will change |
| D5 · Demonstrate | Measures, compares against the goal and drafts the Impact Report | If it stays, gets adjusted or gets retired (PM) | Listening to the people who already use it |

Writing things in parallel is fine. The calls keep their order: first the problem, then the bets, then the solution.

## Two scenes

### You work on your own, or you're two or three

You run the app that managers use to collect the market fees, by yourself. It's nine in the morning and you have three agents working:

- **One is sorting this month's tickets.** It can be redone, nobody outside sees it and the categories are already written. It goes solo.
- **Another one is preparing two ways to show who's behind on payments.** It goes solo up to the prototype. Showing it to five managers is up to you.
- **The third wants to fix how late fees are calculated.** That's money. It prepares the change, tests it and waits for your call.

By noon there's one call waiting for you. The other two jobs carried on without you. On Friday, you open one in five of the ones that went out solo and [audit](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/guides/audit-an-agent/) them.

When you work on your own, every call is yours, and the risk is making all of them wearing the same hat. Before you make one, say out loud which hat you're deciding from: product, design or engineering.

### You're a full team

Product, Design and Engineering each show up with their agents. Design's agent suggests dropping a step from sign-up. Engineering's answers that the step saves a piece of data the law asks for.

Neither of them decides. They write down the disagreement and what each position is based on, and the topic goes up to whoever has the call. Since it changes the scope, it's PM's, who checks with PD and EM.

Each agent works for someone, and that person's limits are its limits. Design's agent can have an opinion on architecture; EM is the one who accepts it. The next time two agents run into the same clash, the decision is already written and nobody needs another meeting.

## What an agent needs to work with you

An agent wasn't in yesterday's meeting. Before you give it work, make sure it can read four things:

1. **Where you're headed.** The outcome for the quarter and the opportunity it's working on.
2. **What's already decided.** With the why, so it doesn't open it up again.
3. **Where its limit is.** What it does solo, what needs a call and whose.
4. **Where it leaves a record.** What it did, what it decided without asking and what it left out.

Three pieces of data keep it from being wrong with confidence:

- **Which source wins** if two of them say different things.
- **What's left out on purpose,** so it doesn't fill it in on its own.
- **What isn't known, and who has it.** If you don't say so, it makes something up.

Give it only what that task needs. With the whole history in front of it, it misses what matters. And call each thing by a single name in every document: if you sometimes say "fee" and sometimes "monthly payment," it'll think there are two.

The first two are in the [Initiative Spec](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/development/the-initiative-spec/) and the other two in [The table](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/the-table/). If several people or several agents work on the same thing, have just one of them write the shared records, and let the others suggest changes. That way they don't step on each other. If the place warns you when two people change the same thing, one agent per person can write. For what gets decided, there's the [Team log](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/templates/team-log/).

[Fiel](https://github.com/cuiki/fiel) helps get all of that into every conversation and every tool. How they work side by side is in the [Overview](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/system/).

## How to start

1. **Fill in [The table](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/the-table/).** Who makes which call, what the limits are and where the record goes. A small team can do it in one sitting.
2. **[Take the system to your agents](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/for-your-agents/).** It's four skills that carry these rules and the templates.
3. **Give an agent a single task to do solo.** Audit all of it the first few times. When you stop finding anything, move on to reviewing a sample and give it the next one.

## How tested it is and where it comes from

The oldest part of the system comes from real teams that worked without agents. The split on this page is new: no team has run it from end to end yet, and there are no results to show. If you try it, [tell me](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/about/) what worked and what didn't.

This is what others have already found, and where it matters here:

| What it says | Where it comes from | Where it matters |
| --- | --- | --- |
| When you delegate to an agent, the person assigned still answers for it | [Linear](https://linear.app/docs/assigning-issues), which built it into its tool | Rule 1 |
| AI amplifies what the team was already doing, good and bad. More gets delivered, and more breaks too | [DORA 2025 report](https://services.google.com/fh/files/misc/2025_state_of_ai_assisted_software_development.pdf), from Google | Rules 6 and 12 |
| They compared 12 first-click tests with 3,431 people against a model's answers. In 53% of the tasks, the clicks were significantly different | [Kuric, Demcak and Krajcovic, 2026](https://arxiv.org/abs/2605.18302) (preprint) | Rule 9 |
| Building got cheaper, and taking something to production and keeping it running still costs | [Teresa Torres and Petra Wille](https://www.producttalk.org/delivery-isnt-free-all-things-product-podcast-with-teresa-torres-petra-wille), on their podcast | Rule 12 |
| People who handed all of the code to AI learned less about what they were using | [Shen and Tamkin, 2026](https://arxiv.org/abs/2601.20245) (preprint) | [Growing when an agent can do the task](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/disciplines/product-design/career-ladder-and-rubrics/#growing-when-an-agent-can-do-the-task) |
