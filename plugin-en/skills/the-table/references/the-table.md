<!-- Copy of content/en/plantillas/la-mesa.md. It's generated with herramientas/skills.js: changes go in the wiki. -->

# The table: who decides what

*A template for the whole team · you fill it in once and review it every quarter*

The table is a one-sheet agreement. It says who's on the team, who decides each topic and what an agent can do without asking.

It's called that because people and agents both sit at it. Everyone contributes, and each decision carries one person's name. Here, deciding with your name on it is **making the call**.

## What it solves

Without that agreement, one of two things happens. The agent asks you about everything and the work gets stuck with you, or it asks about nothing and you find out when you see the result. It's the same between people: two of them think it's their decision, or nobody knows whose it is.

## When it happens

*Drawing: On the left, the sheet with its three parts: who's here, who decides each topic and what an agent does solo. On the right, the four moments when it's used: before you start, every day, when there's a decision to make and at the end of the cycle.*

| Moment | What happens | Who |
| --- | --- | --- |
| Before you start | The team fills in the sheet, in one sitting | PM, PD and EM. If you're on your own, you |
| Every day | The agent reads it before working and knows what it can do solo | The agent |
| When there's a decision to make | The agent prepares the options and stops | The person named on the sheet |
| At the end of the cycle | You review a sample of what was done solo, and whatever you corrected twice becomes a rule | Everyone, for their own topics |

An example: an agent wants to send a payment reminder to every vendor. It reads the sheet and sees that a message to more than ten people needs a call, and that the topic is Laura's. It prepares the message, explains to her who would get it, and waits. Laura decides.

## How to fill it in

| | |
| --- | --- |
| Who fills it in | PM with PD and EM. If you work on your own, you |
| When | Before you give an agent any work. You review it at the start of the quarter and when someone joins or leaves |
| Where it's kept | Where your agents can read it: the project folder, the repository or their instructions |

> **Rule:** the "Whose call" column gets a person's name, only one per topic. An open position or "the team" won't do.

Why it works this way is in [People and agents](rules.md).

## The table for [name of the product or team]

- **Last reviewed:** [YYYY-MM-DD]
- **Outcome for the quarter:** [from baseline to goal, with a date]
- **Where decisions are kept:** [link to the [Team log](team-log.md) and to the Initiative Specs]

### Who's at the table

| Person or agent | Which hats they wear | Who they work for |
| --- | --- | --- |
| [Name] | [Product / Design / Engineering / Data / Support] | Not applicable |
| [Agent for…] | [What it does] | [Name of the person who answers for it] |

### Who makes which call

| Topic | Whose call | Check first with |
| --- | --- | --- |
| Outcome, priority and scope | [Name] | [Name] |
| Experience and design | [Name] | [Name] |
| Architecture, data and security | [Name] | [Name] |
| Releasing to everyone | [Name] | [Name] |
| If something stays, gets adjusted or gets retired | [Name] | [Name] |
| What you tell users | [Name] | [Name] |

**If two topics clash:** [Name] decides.

**If the person with the call isn't around:** [Name of who covers each topic, who makes the call under their own name. If nobody is listed, you wait].

**Changes to this sheet are decided by:** [Name].

### What an agent can do solo

_It can be undone today, a mistake affects few people and there's a written rule. All three._

- **"Few people" here means:** [number of accounts or people]
- **"Undone today" means:** [how you go back, and who knows how to do it]

| Task | Which rule it's checked against | Sample you audit |
| --- | --- | --- |
| [Sort tickets] | [Link to the categories] | [All / 1 in 5 / 1 in 10] |
| [Fix copy] | [Link to the tone guide] | [ ] |
| [Task] | [Rule] | [ ] |

### Permissions with an end date

_What an agent can do solo for a while, like working overnight. When it runs out, it goes back to asking for a call._

| What it can do | Until when | How many times | Who allowed it |
| --- | --- | --- | --- |
| [Task, with its limit] | [YYYY-MM-DD hh:mm] | [Number or "no limit"] | [Name] |

### What always needs a call

- [ ] Money: charges, prices, refunds, invoices
- [ ] Personal data: asking for it, moving it, deleting it
- [ ] Legal: contracts, notices, permits
- [ ] Messages to more than [number] people
- [ ] Deleting something that can't be recovered
- [ ] [Whatever your product needs to add]

### Limits

- **Pending calls, per person:** [5]
- **Jobs open at the same time:** [number]
- **Everyone listens to a user:** [once a quarter or more]

### Where the record goes

- **What each agent did:** [where]
- **The calls, with their three lines:** [where]
- **The audits:** [where]
- **Who writes the shared records:** [a single person or agent. If the place warns you when two change the same thing, one agent per person]

### Rules we've already learned

_Every time you correct the same thing for the second time, write it here._

| Rule | Where it came from | Does it check itself? |
| --- | --- | --- |
| [What's correct and what isn't] | [Date and case] | [Yes, with… / No] |

## Example · a team of three

_This is a made-up example._

Laura runs product and support, Memo designs and Nadia codes. They make an app for collecting stall fees in markets.

| Topic | Whose call | Check first with |
| --- | --- | --- |
| Outcome, priority and scope | Laura | Memo and Nadia |
| Experience and design | Memo | Laura |
| Architecture, data and security | Nadia | Laura |
| Releasing to everyone | Laura | Nadia |
| If something stays, gets adjusted or gets retired | Laura | Memo and Nadia |

- **"Few people" here means:** up to 10 markets that agreed to try new things.
- **"Undone today" means:** switching the feature off. Nadia and Memo know how.
- **What an agent already does solo:** sort tickets, fix copy against the tone guide and fix bugs that have an automated test.
- **A rule they've already learned:** the total on a receipt shows cents even when they're zero. They corrected it twice in February, and now a test checks it.
