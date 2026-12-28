<!-- Copy of content/en/plantillas/post-mortem.md. It's generated with herramientas/skills.js: changes go in the wiki. -->

# Post Mortem

*A template for the whole team · phase D5*

The Post Mortem looks for the root cause of something that went wrong, so it doesn't happen again. You're not looking for someone to blame here. EM leads it, the whole team contributes and it goes in the D5 subpage of the [Initiative Spec](initiative-spec.md).

## Does it apply?

It's required if at least one of these is true:

- [ ] A security incident
- [ ] A financial incident: duplicate charges, wrong calculations or transaction errors
- [ ] A system outage longer than 10 minutes
- [ ] A high-impact initiative that didn't move the success metric defined in the [PRD](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/en/plantillas/prd)
- [ ] An agent did something that needed a call and didn't ask for it
- [ ] An emergency was carried out: the short version is enough

If none of them is true, you mark it "Not applicable" in the Initiative Spec.

> **Short version (30 min).** After an emergency, the summary, the root cause and the actions are enough. When something counts as an emergency is in the [Emergency protocol](emergencies.md).

## Before you start

- You talk about processes and systems, not about people.
- The timeline gets built from records (logs, messages, tickets). Memory plays tricks on you. An agent can put it together; the people who were there correct it.
- If you don't know the cause yet, you write that. A made-up cause is worse than one that's still open.

## Summary

| Field | Value |
| --- | --- |
| What happened | [One sentence] |
| Criterion that triggered it | [From the list above] |
| Date and duration | [Start, end and total time] |
| Led by (EM) | [Name] |
| Taking part | [Names and roles] |
| Status | [Under analysis / Actions in progress / Closed] |

## Impact

- **Who it affected:** [users or accounts, with a number]
- **What it was like for them:** [what they couldn't do]
- **Effect on business or data:** [money, data or trust]
- **What still needs to be repaired:** [list or "Nothing"]

## Timeline

| Date and time | What happened | Who noticed or acted | Source |
| --- | --- | --- | --- |
| [YYYY-MM-DD hh:mm] | [The problem starts] | [Role] | [Log, ticket or message] |
| [...] | [It's detected] | [...] | [...] |
| [...] | [It's resolved] | [...] | [...] |

## Root cause

[Ask "why?" until you reach something in the system or the process that the team can change. If the answer is a person's name, you're missing another "why?"]

- **Root cause:** [...]
- **What made it more likely or more serious:** [...]
- **Evidence behind it:** [...]

### If an agent was involved

_If the answer is "the agent got it wrong," you're missing another "why?" Look for what it was lacking._

| Question | Answer |
| --- | --- |
| Was there a written rule for this? | [Yes, and where / No] |
| Could it read it? | [...] |
| Did it have permission to do something that needed a call? | [...] |
| Is there a record of what it decided without asking? | [...] |
| Would the audit sample have caught it? | [...] |

### If the initiative didn't move the metric

_Use the data in the [Impact Report](impact-report.md) and find where the chain broke._

| Where did it break? | Question | Answer |
| --- | --- | --- |
| Problem | Did the problem exist, and did it matter to enough users? | [...] |
| Causal hypothesis | Does solving it move the outcome? | [...] |
| Solution | Does what we built solve the problem? | [...] |
| Adoption | Did users find it and use it? | [...] |
| Measurement | Did we measure it right, and for long enough? | [...] |

## What worked and what didn't

- **It worked:** [what kept it from being worse and is worth repeating]
- **It didn't work:** [what delayed the detection or the fix]
- **We got lucky with:** [what turned out fine without us having planned for it]

## Actions

| Action | What it's for | Owner | Date | Status |
| --- | --- | --- | --- | --- |
| [A concrete action you can verify] | [Prevent / Detect sooner / Reduce the damage] | [Name] | [YYYY-MM-DD] | [ ] |

_Each action goes into the backlog with its owner. A Post Mortem with no actions assigned isn't finished._

## Closing

- [ ] The whole team read the document and had the chance to correct it
- [ ] The actions are in the backlog, with an owner and a date
- [ ] What was learned got to where it's useful: opportunity tree, [red flags](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/en/desarrollo/red-flags), templates, monitoring or the rules in [The table](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/en/plantillas/la-mesa)
- [ ] There's a date scheduled to check that the actions got done
