# Quality standards

*Section of [Evidence Engine](#/evidencia)*

## Planning standards

Before you run the Plan, check:

- **A named decision.** Does the research question name a specific decision that the study unblocks? (*"To understand users better"* doesn't qualify.)
- **Explicit bets.** Does each bet have an observable + a decision threshold, defined before anyone sees data?
- **A justified method.** Does the methodology explain why you chose this method and why you ruled out the alternatives?
- **Balanced recruiting.** Do the quotas save ≥30% of the spots for people with medium or low usage?
- **Documented risks.** Are the main risks of the study listed, each with a concrete mitigation?
- **Real approval.** Do you have written approval from the people involved before the first participant?

## Execution standards

In each session, check:

- **Complete pre-check.** Are all 6 items on the [checklist](#/evidencia/ejecucion:pre-check) marked before each session?
- **Two people at least in moderated sessions.** Is there a facilitator + a silent observer? The observer doesn't step in.
- **Documented consent.** Did the participant sign the consent before the recording started?
- **Session within the time range.** Did the session last ≤60 min? If it ran over, did you write down why?
- **Notes tagged the same day.** Did you finish tagging the observations the same day as the session, without letting them pile up for the end?

## Analysis standards

Before you declare any findings, check:

- **Blind analysis done.** If the facilitator also designed the solution, did you do a [blind analysis](#/guias/analisis-ciegas) with an observer or a third party?
- **The N≥3 rule respected.** Does every reported finding show up in ≥3 independent sources? Isolated observations get reported as isolated.
- **Documented triangulation.** Does each main finding have at least one other source that confirms it (Customer Success, analytics, previous demos)?
- **The no-skip rule respected.** Can you trace every insight back down to the raw data? If you can't, it's an opinion.
- **Contradictory findings included.** Does the analysis include findings that contradict the initial hypotheses, or only the ones that confirm them?
- **Real sources.** Is each source a person, a record or a measurement? What an AI generates [doesn't count](#/evidencia/fundamentos:what-an-ai-generates-isn-t-evidence).
- **An open sample.** If an agent did the analysis, did someone follow three random findings all the way to the original quote?

## Communication standards

Before you publish the report and present it:

- **Explicit verdict.** Does each bet have its verdict (PASS / AMBIGUOUS / FAIL), and does the study have an overall verdict (Green / Amber / Red)?
- **Documented validity.** Does the report state the limitations of the study (biases, sample, anything that compromises the data)?
- **How solid it is.** Does each main finding say if it's confirmed, supported [or directional](#/evidencia/analisis:how-solid-is-what-we-know)?
- **Insights with the full formula.** Does each insight have Finding · Interpretation · Implication? If one is missing, it isn't an insight yet.
- **Peer review.** If the facilitator also designed the solution, did a peer review the report before the presentation?
- **Live presentation on the calendar.** Is there a 30 min session scheduled with the team? Slack doesn't count.
- **Accessible evidence repository.** Are the recordings, transcripts, notes templates and raw data in a folder shared with the team?

## Retrospective audit

With these lists you can audit any study that's already closed. If it missed more than 30% of the points, you mark it as a **partially falsified study**: its findings are still useful, with less confidence.

You do the audit when:

- An Impact Report contradicts what the study predicted. Why did it fail?
- Another study on the same topic gives different results. Which one do we believe?
- Someone new on the team wants to use old findings. Can they trust them?

If an emergency keeps you from meeting every standard, apply the [Emergency protocol](#/desarrollo/protocolo-de-urgencias) from the [Development Framework](#/desarrollo). The Post Mortem is required.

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

## Mix of sources

Suggested mix by type of initiative:

| Type of initiative | Customers | Prospects | Former customers |
| --- | --- | --- | --- |
| Improvement to an existing feature | 80 to 100% | 0 to 20% | 0% |
| New feature in an existing product | 60 to 70% | 30 to 40% | 0% |
| New product line | 40 to 50% | 50 to 60% | 0 to 10% |
| Churn study | 20 to 30% | 0% | 70 to 80% |

## Incentives

The incentive recognizes that the participant is giving you their time and attention. Define it before you recruit. These amounts are for Mexico, in pesos (MXN):

- **60 min moderated session:** MXN 600 to 1,000 (Amazon gift card or bank transfer).
- **30 to 45 min moderated session:** MXN 400 to 600.
- **Unmoderated test (15 to 20 min):** MXN 150 to 300.
- **Short survey (5 to 10 min):** MXN 50 to 100, or a raffle for a bigger prize.
- **Early access / platform credits:** an option for existing customers who value the product. Tell them what it's worth in money.

## Bias checklist

Before each study, check:

- [ ] Does the recruiting mix usage levels? (Not just power users.)
- [ ] Are the questions neutral? (Avoid "Don't you find it useful…?" and the like.)
- [ ] Does the facilitator know their own confirmation bias? (Whoever designs the solution shouldn't facilitate the test without an outside observer.)
- [ ] Is there an additional observer taking independent notes?
- [ ] Do at least two people do the interpretation? (Blind analysis in parallel, then a comparison.)
- [ ] Were the findings checked against at least one other source before you reported them?
- [ ] Is any "source" an AI's answer? If there is one, take it out of the count.
