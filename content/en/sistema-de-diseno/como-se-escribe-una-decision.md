# How to write a decision down

Almost every design decision lives in someone's head: *"this red is only for what can't be undone."* If that person isn't around, the team guesses, and an agent guesses faster.

Here's how to get them onto paper so that someone who just arrived can follow them.

## First, the whole why

"The button is round because it conveys warmth" gives only one reason, and that reason is another way of saying round. To know if a decision has something to hold on to, ask why until you reach something outside of design:

- **People.** What's happening to them, where they are and how rushed they are.
- **The brand.** How it wants to treat those people.
- **The technology.** What the screen, the phone or the connection can handle.
- **The business or the law.** What was promised and what has to be complied with.

*A made-up example, in the app used to collect a market's stall fees:*

> **The total to collect goes in the largest size on the screen.**
>
> - Why? Because it's the first thing the manager looks for.
> - Why do they look for it first? Because they collect standing up, with people in line and the phone half an arm away.

It ends there, because that already happens in the market, outside of design.

To check it, change the last link: if the manager collected sitting in an office, would the total still be that big? If the decision would change too, the chain is real.

When the chain runs out at the first question, what you have is a matter of taste. You're allowed to have one. Write it that way, "Memo prefers it," so nobody defends it like a law.

## The four parts of a rule

![A sign with the four parts of a rule. When: a screen with more than one action. What to do: only one gets the main color. Why: the manager collects in a rush and has to find it without reading. Exception: the day's collection repeats it at the end, because the list is long; Memo approved it.](assets/graficos/en/regla-completa.svg)

| Part | What it says | In the example |
| --- | --- | --- |
| When | The situation where it applies | A screen with more than one action |
| What to do | What has to happen, with no room for interpretation | Only one gets the main color. The rest go in secondary |
| Why | The reason, all the way to something outside of design | The manager collects in a rush and has to find it without reading |
| Exception | When it doesn't apply, and who approved it | The day's collection repeats it at the end, because the list is long. Memo approved it |

The why is what keeps the rule alive. When the brand, the technology or the screen changes, someone is going to have to decide if it still applies, and without the reason, all they can do is obey it or delete it.

## From the loose phrase to the rule

| In someone's head | Written as a rule |
| --- | --- |
| "Red is for sensitive things" | The danger color is used only for actions that can't be undone, like canceling a stall |
| "Let it breathe" | The space between two cards is always the same one, the one called `large` |
| "Keep the buttons short" | A button has one to three words and starts with a verb: "Record payment" |
| "Make it clear something's missing" | A field with an error says what happened and how to fix it, below the field and without deleting what the person typed |

The test: show the rule and two screens to someone who wasn't in the meeting. If they pick the right one without asking you, the rule works.

## Which ones to write first

The ones you repeat the most. Open the comments from your latest design reviews and look for what you corrected twice or more.

Leave out what an agent or a person already does well without being told. Every rule has to be read and maintained.

## To copy

```markdown
## [Short name of the rule]

- **When:** [the situation]
- **What to do:** [what has to happen]
- **Why:** [the reason, all the way to something outside of design]
- **Right:** [an example]
- **Wrong:** [an example]
- **Exception:** [which one and who approved it, or "none"]
- **How it's checked:** [with a script / with an agent / by eye]
- **Where it came from:** [a study, a test or someone's judgment]
- **Made the call:** [name] · [date]
```
