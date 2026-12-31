<!-- Copy of content/en/evidencia/fundamentos.md, content/en/evidencia/analisis.md, content/en/evidencia/estandares-de-calidad.md, content/en/evidencia/anti-patrones-y-red-flags.md. It's generated with herramientas/skills.js: changes go in the wiki. -->

# Evidence: what counts and how solid it is

## Guiding principle: just enough research

The engine aims for **enough information to decide, without a false sense of security or a false expectation of certainty**. In practice:

- When you're in a hurry (two-week sprints, decisions that can't wait), evaluative research almost always wins. You make a prototype, put it in the user's hands and measure. It's faster and cheaper than a deep exploration, and for most initiatives it's enough to validate.
- Generative research is saved for big bets with a lot of uncertainty: new features, new approaches to the product, adjacent markets. You don't need it to optimize or improve something.
- A prototype costs very little now. Before you make one, write down what you want to learn from it.
- If a mistake is easy to fix, opening a small version to a small group is research too. That's the [Ship to learn](routes.md) route, and it has a threshold and an end date like any other study.
- Before you ask how much research to do, ask which research feeds this decision.

Because of this principle, research is assigned per initiative, and the engine is a layer of the system that cuts across every department.

## What an AI generates isn't evidence

An agent helps you find evidence, sort it and cross-check it. When you ask it what your user thinks, it answers with what it already had from somewhere else. Your user wasn't there.

| This is fine | This doesn't count as a source |
| --- | --- |
| Transcribing and tagging what people said | Asking the AI what a manager would say |
| Finding similar tickets and counting them | A survey answered by made-up users |
| Looking for which finding contradicts another | A market report without sources you can open |
| Pointing out which bet ended up with no data | Two answers from the same model that agree |

**Synthetic users** (an AI that acts as your user) are good for rehearsing a script or catching badly written questions before the first session. They never count toward N≥3. In a 2026 study with 12 first-click tests and 3,431 people, the model's clicks were significantly different from people's in 53% of the tasks ([Kuric, Demcak and Krajcovic](https://arxiv.org/abs/2605.18302), preprint).

**Interviews run by an AI** get reported as what they are: a survey with open questions. They give you volume, and they don't replace the sessions where someone from the team was listening.

## The Data → Findings → Insights pyramid

*Drawing: A pyramid with three levels. At the bottom, data: raw observations, like quotes and metrics. In the middle, findings: patterns with N of 3 or more. At the top, insights: the implication that lets you decide.*

- **Data:** raw, unprocessed information. Verbatim quotes, literal observations, metrics as they come. *"At minute 12, P3 said: 'I don't get what this preset means.'"*
- **Findings:** patterns that show up in the data and get grouped into categories. *They aren't conclusions yet.* You build them with N≥3. *"5 of 6 managers pick a preset the first time they set things up, instead of starting from a blank page."*
- **Insights:** an interpretation of the findings in the context of the problem. This is what you decide with. *"The strategy of using presets to speed up the setup works. Implication: investing in a wider catalog has a clear return."*

**The no-skip rule:** you have to be able to trace every insight back down to the raw data behind it. If you can't, it's an opinion.

The rule applies just the same to what an agent writes, and there it's needed even more: it sounds just as sure when it's right as when it makes things up. Ask it to give each finding the participant's code and the minute, and open three at random.

## Anatomy of a well-formed insight

An insight has three parts, and you need all three:

> **[Finding] · [Interpretation] · [Implication]**

Without a finding, it's an opinion. Without an interpretation, it's still a finding. Without an implication, it doesn't help you decide.

**Example:**

> *Finding:* Managers (5 of 6) pick presets the first time they set things up because it saves them work. *Interpretation:* This confirms that the "guided onboarding" pattern works for this audience, and that managers are willing to trust the system's suggestions when they're specific to their context. *Implication:* Investing in a wider catalog of presets has a high ROI, and the same pattern can be applied to other first-time setups.

## Blind analysis

*Drawing: The facilitator and an observer tag the same transcripts without seeing each other's work. Then they compare. Where they match, the code is reliable and becomes part of the finding. Where they differ, the observation is ambiguous and gets reported that way or left out of the verdict.*

How it goes:

1. The facilitator and the observer (or a third party) code the same transcripts independently, without seeing each other's tags.
2. You compare the tags.
3. **Matches** → reliable code. It becomes part of the finding.
4. **Differences** → ambiguous observation. It gets reported that way or left out of the verdict.

It's the best defense against confirmation bias when the researcher also designed the solution.

**If the second coder is an agent**, take care of three things. If one is missing, a match proves nothing:

- Don't tell it who designed the solution or what result you're hoping for.
- Give it the code definitions and the transcripts. Keep your tags to yourself.
- Have it also mark what doesn't fit in any code.

If they match, review a portion yourself too: they could both be wrong in the same way. With a big bet, make the second coder a person.

## How solid is what we know

*Drawing: Five walls, from tallest to shortest: confirmed, supported, directional, assumed and simulated. The more bricks, the more solid the data and the more it's good for. The simulated one is just an outline: it's for rehearsing.*

Every piece of data that goes into a PRD, a report or a call carries one of these five labels. That way, whoever decides knows what they're standing on, and an agent doesn't treat a measurement and a hunch the same way.

| Label | What it means | What it's good enough for |
| --- | --- | --- |
| Confirmed | Someone checked it at the original source, or it was confirmed by someone who can | Committing |
| Supported | Two or more independent sources point to the same thing, without direct verification | Committing to something you can undo |
| Directional | A useful signal, still small | Deciding what to research |
| Assumed | We take it as true and nobody has checked it | Moving ahead, with the doubt in writing |
| Simulated | It was made up on purpose: prototype data, a synthetic user's answers | Rehearsing. It's never presented as real |

What you notice when you use your own product counts too, as a single source. Label it directional, write down that it's your own use, and what you're going to check once someone from outside uses it. If the one who notices is the one who decides, say that as well.

When there's no data, you also say which of these it is: it wasn't measured, nobody knows, it doesn't apply or it's zero. Those are four different things, and a blank space mixes them up.

*The names of the labels come from Adrián Solca, [Arquitectura de Contexto](https://doi.org/10.5281/zenodo.23547546) (2026). The definitions are adapted to product work.*

## Planning standards

Before you run the Plan, check:

- **A named decision.** Does the research question name a specific decision that the study unblocks? (*"To understand users better"* doesn't qualify.)
- **Explicit bets.** Does each bet have an observable + a decision threshold, defined before anyone sees data?
- **A justified method.** Does the methodology explain why you chose this method and why you ruled out the alternatives?
- **Balanced recruiting.** Do the quotas save ≥30% of the spots for people with medium or low usage?
- **Documented risks.** Are the main risks of the study listed, each with a concrete mitigation?
- **Real approval.** Do you have written approval from the people involved before the first participant?

## Analysis standards

Before you declare any findings, check:

- **Blind analysis done.** If the facilitator also designed the solution, did you do a [blind analysis](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/evidence/analysis/#blind-analysis) with an observer or a third party?
- **The N≥3 rule respected.** Does every reported finding show up in ≥3 independent sources? Isolated observations get reported as isolated.
- **Documented triangulation.** Does each main finding have at least one other source that confirms it (Customer Success, analytics, previous demos)?
- **The no-skip rule respected.** Can you trace every insight back down to the raw data? If you can't, it's an opinion.
- **Contradictory findings included.** Does the analysis include findings that contradict the initial hypotheses, or only the ones that confirm them?
- **Real sources.** Is each source a person, a record or a measurement? What an AI generates [doesn't count](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/evidence/fundamentals/#what-an-ai-generates-isn-t-evidence).
- **An open sample.** If an agent did the analysis, did someone follow three random findings all the way to the original quote?

## Sample sizes

| Method | Minimum | Recommended | Saturation |
| --- | --- | --- | --- |
| In-depth interviews | 5 | 6 to 8 | 8 to 12 |
| Moderated concept test | 5 | 6 to 8 | 8 to 10 |
| Moderated usability test | 5 | 6 to 8 | 8 to 10 |
| Unmoderated usability test | 15 | 20 to 25 | 30+ |
| Unmoderated preference test | 15 | 20 to 30 | 50+ |
| Quantitative survey | 50 | 100 to 200 | 300+ |
| Card sorting / tree testing | 8 | 15 to 25 | 30+ |

With less than the minimum, you don't do the study. The recommended range gives you the most for what it costs. At saturation, adding participants doesn't give you new findings anymore; it's good to know so you don't recruit too many.

## Planning anti-patterns

| Anti-pattern | Symptom | Mitigation |
| --- | --- | --- |
| Research that starts with the solution | The plan describes the solution before the question. The research "validates" what's already decided. | Make people write the research question before they mention any design. |
| Vague objective | "We want to know what users think." That's a wish. | Test the objective: "…and depending on what we find, we'll decide whether to do X or Y." |
| Biased recruiting | The participants are the team's friends, or the power users who always answer. | Define quotas by usage level and by how long they've been customers. Save ≥30% of the spots for people with medium or low usage. |
| Method before objective | "Let's do interviews" before knowing what you want to find out. | You choose the method at the end of planning, after the [four planning questions](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/evidence/anatomy-of-a-research-plan/#the-four-planning-questions). |
| Skipping the Plan | A study that starts without an approved document. | Golden rule: no test without an approved Plan. |
| The Plan nobody thought through | An agent wrote all of it and it got approved as is. It sounds great and doesn't name a single decision. | A person answers the fourth [planning question](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/evidence/anatomy-of-a-research-plan/#the-four-planning-questions) in their own words before approving it. |

## Analysis and reporting anti-patterns

| Anti-pattern | Symptom | Mitigation |
| --- | --- | --- |
| Cherry-picking quotes | Reporting only the quotes that confirm what you wanted to confirm. | Report the findings that contradict the initial hypotheses too. [Blind analysis](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/evidence/analysis/#blind-analysis) prevents it. |
| Generalizing from N=1 | "Users think that…" when only one participant said it. | Never use plurals without ≥3 confirmations. If it's an isolated observation that matters: "One participant mentioned…" |
| Skipping the finding | Reporting the interpretation as if it were the data. | The [no-skip rule](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/evidence/analysis/#the-data-findings-insights-pyramid): you have to be able to trace every insight back down to the raw data. |
| Sending the report without presenting it | Sending the Report over Slack and hoping the team reads it. Nobody reads it. | A 30 min [live presentation](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/evidence/sharing-findings/#live-presentation), with discussion and a record of the decisions. |
| Quoting the AI | The source of a finding is a model's answer, or a synthetic user. | Only people, records and measurements count. The rest [gets labeled as simulated](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/evidence/analysis/#how-solid-is-what-we-know). |
| The summary of the summary | One agent summarized the sessions, another one summarized that summary, and the nuance that mattered got lost along the way. | Every analysis starts from the transcripts. A summary is never the source of another one. |
| Not connecting to the decision | A report that describes what happened but doesn't recommend what to do. | Each finding ends in an explicit "Recommendation: …". A [verdict](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/evidence/sharing-findings/#an-explicit-verdict) per bet. |
| Deciding from the researcher's chair | The researcher concludes build / pivot / no build and presents it as a decision that's already made. | The report recommends, the team discusses and [PM decides](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/evidence/sharing-findings/#who-decides). |
