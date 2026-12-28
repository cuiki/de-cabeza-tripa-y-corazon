<!-- Copy of content/en/plantillas/reporte-de-hallazgos.md. It's generated with herramientas/skills.js: changes go in the wiki. -->

# Findings Report

*A research template (practice from the [Evidence Engine](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/en/evidencia)) · phases D2, D3 and D5*

It closes the study with a verdict per bet and a recommendation. PD writes it and presents it live, in a 30-minute session where the team discusses it and PM signs the decision. If an agent prepared the draft, it's still presented by a person who can defend it without reading from it.

## [Name of the study]

| Field | Value |
| --- | --- |
| Study | [Name] |
| Initiative | [Name] |
| Phase of the [Development Framework](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/en/desarrollo) | D[#] |
| Report owner | [Name] |
| Analysis prepared by | [Person or agent · who reviewed it] |
| Closing date | [Date] |
| Audience | [Team · roles] |
| Attached to | [Initiative Spec](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/en/desarrollo/el-initiative-spec) D[#] · [Subpage] |
| Version | [v1.0 · Final] |

### Executive summary

[One page at most. It's what almost the whole team is going to read.]

#### Overall verdict

> - **Green: Build** · _[N of N] bets pass. Move on to [next phase / delivery]._
> - **Amber: Pivot** · _[N of N] bets pass. Adjust [specific aspects] before building._
> - **Red: No build** · _[N of N] bets pass. Back to the opportunity backlog._
>
> Keep only the verdict that applies and delete the other two.

#### Summary of the study

[One sentence: _"Moderated concept test of [feature]. N=[#] participants. Run between [date] and [date]. [N] bets evaluated."_]

#### Main findings

> [Three to five short points. Each one with its specific N.]
>
> - Managers (X of Y) [behavior] when [condition]. The [X] strategy works.
> - X of Y managers express [concern/observation] about [aspect]. Implication: [...].
> - The story of [X] resonates with [segment A] but creates friction with [segment B] (X of Y vs. 0 of Y). It needs segmentation.

#### Recommendation

> [A single sentence with the action the team should take.]
>
> - If it's build: _"Move on to detailed UI for [X] with no structural changes to the concept. Schedule [next phase] for [date]."_
> - If it's pivot: _"Move on to detailed UI with [N] specific redesigns: (1) [...], (2) [...], (3) [...]."_
> - If it's no build: _"Drop [X] in its current form. Document the findings to inform future attempts. Free up capacity for [next initiative]."_

### Context of the study

#### The initiative

[Two paragraphs at most:
1. What [initiative] is (in one sentence) and which friction it wants to solve.
2. Why it went into the discovery track (with a reference to the PRD and the Plan).]

#### The research question

> **Main question:** [One sentence, copied from the Research Brief without changing it.]  
> **Sub-questions:**  
> [About A1]  
> [About A2]  
> [About A#]

#### The validated bets

| Bet | Verdict |
| --- | --- |
| A1 [Name] | [PASS / AMBIGUOUS / FAIL] |
| A2 [Name] | [...] |
| A3 [Name] | [...] |
| ... |  |

_The details of each bet go in "Findings per bet."_

#### What the study doesn't validate

[State the study's limitations so nobody reads too much into it.]

- [Visual design / detailed UI (it's validated in Phase 2 with a final UI prototype)]
- [How it really works under conditions of use]
- [Features for other roles]
- [Performance, speed, microinteractions]
- [Decisions the owner took for granted that weren't tested]
- [Limitations that came up while running it]

### Validity of the study

#### Methodology

[One sentence: _"Moderated concept test over Zoom, [N] participants, [average length] per session, run between [date] and [date]."_
If there were significant deviations from the original Plan, mention them here.]

#### Participants

| ID | Profile | Size of the operation | Maturity | Format |
| --- | --- | --- | --- | --- |
| P1 | [Customer · medium usage] | [Medium (X stalls)] | [Mixed] | [Zoom · 70 min] |
| P2 | [...] | [...] | [...] | [...] |
| ... |  |  |  |  |

#### Validity of the data

Answer four questions and be specific about the limits. Readers trust a study whose limits they know more than one that seems to be hiding something.

- **Is the sample representative?** Compare the actual composition with the quotas planned in the Research Brief. If there were imbalances (e.g., fewer prospects than planned), say so.
- **How solid is each main finding?** Confirmed, supported or directional. The definitions are in [Analysis](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/en/evidencia/analisis:how-solid-is-what-we-know).
- **Are the findings triangulated?** For each main finding, which other source confirms it (Customer Success, analytics, previous demos). If a finding only comes from the sessions, mark it _"not triangulated, medium confidence."_
- **Were there factors that compromise the data?** Sessions cut short, technical problems, facilitator biases spotted during the analysis.

### Findings per bet

> **Repeat this structure for each bet from A1 to A#.** Use the same order as the Research Brief. If you sort them by verdict, you bias the reading.

#### Bet A[#] · [Name]

**Verdict:** [PASS / AMBIGUOUS / FAIL]

**Quantitative count:**

- [N of N] sessions with positive valence.
- [N of N] sessions with negative valence.
- [N of N] sessions with ambiguous valence.

##### Central finding

[The main statement, supported by the data. Explicit subject + actionable verb + condition + specific N.]

##### Supporting findings

- [A secondary pattern that adds nuance]
- [A secondary pattern that rounds it out]

##### Illustrative quote

> _"[A verbatim quote that sums up the finding, anonymized with the participant's code.]"_ P[#]

##### Insight

> **Finding:** [summary of the central finding]. **Interpretation:** [what it means for the decision]. **Implication:** [a concrete action the team can take].

---

[Repeat for A2, A3, ... A#]

### Emerging findings

They came up during the analysis and don't match any bet. You report them because they may be useful later.

- **[Emerging theme 1]:** [N sessions where it came up]. [Implication].
- **[Emerging theme 2]:** [...]

### Consolidated insights

[The 3 to 5 central insights of the study, written with the formula Finding · Interpretation · Implication. They're the ones you present in the live session.]

### Recommendation

#### Overall verdict and the reason for it

> [Verdict + N of bets that pass + a short reason.]
>
> Include:
>
> - What the recommendation is.
> - Why, with reasons beyond the count.
> - Risks you spotted in following this recommendation.
> - Risks you spotted in not following it (alternatives considered).

#### Changes to the concept (if they apply)

[If the recommendation is to pivot, list the specific redesigns. If it's to build with no changes, say so explicitly. If it's no build, leave it out.]

| # | Change | Owner | When |
| --- | --- | --- | --- |
| 1 | [A concrete change] | [Role] | [Sprint / date] |
| 2 | [...] | [...] | [...] |

#### Plan for Phase 2 (if it applies)

[If the recommendation is to build or pivot, say when and how Phase 2 will be run. If it's no build, leave it out.]
- **When:** [estimated time frame]
- **Prerequisites:** [Detailed UI, unmoderated testing tool, findings processed, etc.]
- **Size:** [estimated sample]
- **Main question:** [what we validate in Phase 2 that wasn't validated here]

#### The decision

_You fill it in at the end of the presentation session._

- **Decision:** [build / pivot / no build]
- **Signed by (PM):** [Name] · [YYYY-MM-DD]
- **What was discussed and carried weight:** [one or two lines, with the objections that remained]

#### Findings for future initiatives

[Findings that this initiative won't address and that could help another one.]

- [An emerging finding that informs another area of the product]
- [A pattern that suggests future segmentation]

### Attachments

#### Evidence repository

- **Recordings:** [link to the folder]
- **Transcripts:** [link]
- **Finished notes template:** [link to the Sheets file with tagged observations]
- **[Research Plan](research-plan.md):** [link]
- **[Research Brief](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/en/plantillas/research-brief):** [link]
- **Signed consent forms:** [link, accessible only to the study owner]

#### Glossary of terms

Include it if someone from outside the team is going to read the report. If not, delete this section.

[Common terms to define if they apply: Bet · Observable · Valence · Triangulation · N=X · Discovery track · Initiative Spec D[#]. The definitions are in the [glossary](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/en/evidencia/glosario).]

#### Changes to the original plan

[If you strayed from the Plan (changes to the script, adjustments to recruiting, decisions along the way), write it down here so the final decision can be audited.]

- D[#]: [specific change and reason]
- D[#]: [...]
