# Anti-patterns and red flags

*Section of [Evidence Engine](#/evidencia)*

## Planning anti-patterns

| Anti-pattern | Symptom | Mitigation |
| --- | --- | --- |
| Research that starts with the solution | The plan describes the solution before the question. The research "validates" what's already decided. | Make people write the research question before they mention any design. |
| Vague objective | "We want to know what users think." That's a wish. | Test the objective: "…and depending on what we find, we'll decide whether to do X or Y." |
| Biased recruiting | The participants are the team's friends, or the power users who always answer. | Define quotas by usage level and by how long they've been customers. Save ≥30% of the spots for people with medium or low usage. |
| Method before objective | "Let's do interviews" before knowing what you want to find out. | You choose the method at the end of planning, after the [four planning questions](#/evidencia/anatomia-del-plan-de-investigacion:the-four-planning-questions). |
| Skipping the Plan | A study that starts without an approved document. | Golden rule: no test without an approved Plan. |
| The Plan nobody thought through | An agent wrote all of it and it got approved as is. It sounds great and doesn't name a single decision. | A person answers the fourth [planning question](#/evidencia/anatomia-del-plan-de-investigacion:the-four-planning-questions) in their own words before approving it. |

## Execution anti-patterns

| Anti-pattern | Symptom | Mitigation |
| --- | --- | --- |
| Leading the witness | "Don't you find it useful that…?" / "It'd be easier this way, right?" | Go through the script in the Research Brief looking for leading questions, and make them neutral. |
| Teaching the product | The facilitator explains how the prototype works and the data is lost. | Practice the reflex of "answering with questions" before the first session. If the participant doesn't understand, that's the finding. |
| Not having an observer | One person facilitates and takes notes, and misses 30% of the session. | Always two people in moderated sessions: facilitator and silent observer. |
| A session that's too long | Past the hour, the user gets tired and the quality of the data drops. | 60 min at most, 45 ideally. |
| Sending a bot to listen | The AI did the interviews and the team read the summary. Nobody heard anybody. | Someone from the team is in the sessions. What people told a bot gets reported [as a survey](#/evidencia/fundamentos:what-an-ai-generates-isn-t-evidence). |
| Skipping the pre-check | A tool nobody tested, a broken prototype, a recording that won't start. | A [pre-check](#/evidencia/ejecucion:pre-check) is required before each session. |

## Analysis and reporting anti-patterns

| Anti-pattern | Symptom | Mitigation |
| --- | --- | --- |
| Cherry-picking quotes | Reporting only the quotes that confirm what you wanted to confirm. | Report the findings that contradict the initial hypotheses too. [Blind analysis](#/evidencia/analisis:blind-analysis) prevents it. |
| Generalizing from N=1 | "Users think that…" when only one participant said it. | Never use plurals without ≥3 confirmations. If it's an isolated observation that matters: "One participant mentioned…" |
| Skipping the finding | Reporting the interpretation as if it were the data. | The [no-skip rule](#/evidencia/analisis:the-data-findings-insights-pyramid): you have to be able to trace every insight back down to the raw data. |
| Sending the report without presenting it | Sending the Report over Slack and hoping the team reads it. Nobody reads it. | A 30 min [live presentation](#/evidencia/comunicacion:live-presentation), with discussion and a record of the decisions. |
| Quoting the AI | The source of a finding is a model's answer, or a synthetic user. | Only people, records and measurements count. The rest [gets labeled as simulated](#/evidencia/analisis:how-solid-is-what-we-know). |
| The summary of the summary | One agent summarized the sessions, another one summarized that summary, and the nuance that mattered got lost along the way. | Every analysis starts from the transcripts. A summary is never the source of another one. |
| Not connecting to the decision | A report that describes what happened but doesn't recommend what to do. | Each finding ends in an explicit "Recommendation: …". A [verdict](#/evidencia/comunicacion:an-explicit-verdict) per bet. |
| Deciding from the researcher's chair | The researcher concludes build / pivot / no build and presents it as a decision that's already made. | The report recommends, the team discusses and [PM decides](#/evidencia/comunicacion:who-decides). |

## Structural red flags

If you see any of these signs, the whole practice needs a review:

- **More than 30% of the initiatives that enter delivery go back to discovery** because of uncertainty that came up in delivery. → Discovery is being cut short.
- **Impact Reports don't match what the research predicted.** → The research is producing guesses.
- **More than half of the team doesn't read the reports.** → The format isn't working, or how often they're shared isn't.
- **The same question shows up in consecutive studies.** → Findings aren't being kept where the team can find them.
- **The Plan gets written after the sessions start.** → The process is being used to justify what's already been done.

You raise red flags in the **[Process Retrospective of the cooldown week](#/desarrollo/la-cadencia-sprint-cooldown:session-1-process-retrospective)**, to adjust the system. The study in progress carries on.

## How they connect to the Development Framework's red flags

Five of the 21 [red flags](#/desarrollo/red-flags) in the [Development Framework](#/desarrollo) touch research too:

- **Red flag #5:** *"Technical and design debt are always out of scope."* So is research debt: if pending findings never make it into the cooldown week, they pile up and the engine loses its memory.
- **Red flag #12:** *"Someone goes straight to another area to ask for changes without going through the process."* The same thing happens in research: a request for "a quick little interview" without a Plan or a Research Brief isn't accepted, and it goes to the discovery track.
- **Red flag #15:** *"Initiatives get built because 'the customer said so.'"* A customer's request can point to a valid Opportunity, but first you triangulate it with Customer Success and Data and Analytics, before anyone touches a Plan.
- **Red flag #17:** *"The source of a conclusion is an AI's answer."* It comes out of the count, and the finding goes back to being a hypothesis until someone confirms it with people.
- **Red flag #18:** *"Nobody on the team has listened to a user so far this quarter."* Even if there are new reports every week, the engine is off. You schedule a session before the next call.
