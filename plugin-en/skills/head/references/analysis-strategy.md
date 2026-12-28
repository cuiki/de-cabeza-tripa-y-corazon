<!-- Copy of content/en/plantillas/estrategia-de-analisis.md. It's generated with herramientas/skills.js: changes go in the wiki. -->

# Analysis Strategy

*A research template (practice from the [Evidence Engine](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/en/evidencia)) · phases D1 to D3*

It defines how the study's data is going to be processed. You write it as soon as you finish running the sessions, before you tag anything. It's an attachment to the [Research Plan](research-plan.md), and PD writes it.

## [Name of the study]

| Field | Value |
| --- | --- |
| Study | [Name] |
| Analysis owner | [Name] |
| Observer / blind analysis | [Name, or an agent under the blind analysis conditions] |
| What an agent does | [Nothing / Sort and tag / Second coder / Draft of the report] |
| Sessions to analyze | [N] |
| Analysis window | [Start date to end date · typically 2 days] |
| Expected deliverable | [Findings Report](findings-report.md) attached to the [Initiative Spec](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/en/desarrollo/el-initiative-spec) D[#] |
| Version | [v1.0] |

### Base model

The analysis follows the **Data → Findings → Insights** model (Adrián Solca).

- **Data:** quotes, observations, metrics. Raw.
- **Findings:** patterns that repeat in N≥3 independent sources.
- **Insights:** an interpretation with the formula Finding · Interpretation · Implication.

> **The no-skip rule:** you have to be able to trace every insight back down to the raw data. If you can't, it's an opinion.

More details in [Analysis](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/en/evidencia/analisis).

### The four steps of the analysis

| Step | What you do | When (a typical study with [N] sessions) |
| --- | --- | --- |
| 1. Review | Read the transcripts without analyzing. Check the notes against the transcript. | Day 1, morning (~3 hrs) |
| 2. Code | Tag observations by bet and valence. Blind analysis with the observer. | Day 1, afternoon (~3 hrs) |
| 3. Find themes | Patterns that show up in N≥3 sessions. Triangulation with Customer Success and analytics. | Day 2, morning (~3 hrs) |
| 4. Insights and verdict | Apply the formula Finding · Interpretation · Implication. Preliminary verdict per bet. | Day 2, afternoon (~3 hrs) |

### Step 1 · Review

#### Procedure

- For each session: read the full transcript **without analyzing**, only to reconnect with the session.
- Check that the live notes match the transcript. Mark any discrepancies.
- If a critical observation didn't make it into the notes, add it with a timestamp.

#### Deliverable for Step 1

- List of discrepancies between notes and transcript (if there are any).
- Additional critical observations you spotted while reading.

### Step 2 · Code

#### The coding system

Each observation has five fields: Type, Bet, Valence, Descriptor and timestamp. Together they make up the code.

| Literal observation | Bet | Valence | Descriptor |
| --- | --- | --- | --- |
| [Verbatim quote from the participant] | A[#] | [Positive/Negative/Neutral/friction/Ambiguous] | [mental model / findability / functional gap / contextual barrier / etc.] |
| [Behavioral observation] | A[#] | [...] | [...] |

#### Procedure

- A clean pass, sheet by sheet: for each observation, check that it has a Bet and a Valence assigned. Tag the empty ones.
- For observations that could map to more than one bet, decide which one dominates. If two are tied, **duplicate the row**, one with each bet.
- Refine the descriptors. Use consistent words: _mental model, friction, functional gap, contextual barrier, emotional validation, resistance,_ etc.

#### Blind analysis with the observer

- The observer (or a third party) goes over the same sheets **without seeing the tags you already put**. They tag independently.
- On a [60 min] call, compare tags:
    - **Matches** → reliable code. It moves on to Step 3.
    - **Differences** → ambiguous observation. Talk it through: the disagreement says something too.

> **Why you do it:** if the facilitator also designed the solution, they have confirmation bias. The observer doesn't.
>
> **If there's no observer:** do a self-review 24 hours later. Code everything without looking at the notes you took in the session, then compare.
>
> **If the second coder is an agent:** give it the transcripts and the code definitions. Don't tell it who designed the solution, what you're hoping to find or how you tagged. Ask it to mark what doesn't fit in any code. The reason is in [blind analysis](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/en/evidencia/analisis:blind-analysis).

#### Deliverable for Step 2

- Notes template with all the tagging done and validated.
- List of discrepancies from the blind analysis and how they were resolved.

### Step 3 · Find themes

#### Procedure

- Filter the master sheet by bet. For each bet, count:
    - How many observations are positive, negative, ambiguous, friction.
    - How many different sessions each pattern shows up in.
- Apply the **N≥3 rule**: a pattern is a finding only if it shows up in ≥3 independent sessions. Patterns with N=1 or N=2 get reported as isolated observations.
- Write each finding with an explicit subject + an actionable verb + a precise condition + a specific N.

#### What a well-written finding looks like

- **Bad:** _"Managers like the idea of presets."_ The subject is vague, the verb says nothing, and there's no N and no evidence.
- **Good:** _"Managers (5 of 6) pick a preset on the first setup when the catalog covers the typical areas of their market. Reason given: less work up front."_

#### Triangulating with other sources

Before you call a finding a conclusion, check it against at least one other source.

| To validate… | Check against… |
| --- | --- |
| Findings about operational friction | Customer Success tickets from the last [N] months with relevant keywords. |
| Findings about frequency of use | Analytics: actual behavior in the product. |
| Findings about willingness to pay / adopt | Request tickets · historical rate of plan changes. |
| Findings about vocabulary / mental model | Free text in tickets · transcripts of previous demos. |

#### Sorting findings by valence and bet

At the end of Step 3 you should have a list of [12 to 25] triangulated findings. Each one is sorted by (a) which bet it touches and (b) whether it supports it or contradicts it.

#### Deliverable for Step 3

- Each finding with how solid it is: confirmed, supported or directional.
- List of written findings, with a specific N and triangulation.
- An "Analysis per Bet" sheet with quantitative counts.

### Step 4 · Insights and verdict

#### The difference between a finding and an insight

A finding describes what happened. An insight explains what that means for the decision the team has to make.

| Finding (descriptive) | Insight (interpretive) |
| --- | --- |
| [N of N] [profile] [does something concrete] when [condition]. | The [X] strategy works. Implication: [concrete action]. |

#### Anatomy of a well-formed insight

An insight has three parts, and you need all three:

> **[Finding] · [Interpretation] · [Implication]**

- Without a **finding**, it's an opinion.
- Without an **interpretation**, it's just the data.
- Without an **implication**, it doesn't help you decide.

#### Procedure

- For each bet from A1 to A#: read all the findings sorted under that bet. Identify the **central finding** (highest N, strongest evidence). The rest are supporting findings.
- For each central finding, write the insight by applying the formula.
- Apply the pass/fail thresholds (defined in the Plan) to each bet.
- Work out the **preliminary verdict** per bet (PASS / AMBIGUOUS / FAIL) and the **overall verdict** (Green / Amber / Red).

#### Deliverable for Step 4

- List of insights per bet (with the formula Finding · Interpretation · Implication).
- Preliminary verdict per bet.
- Overall verdict.
- Draft of the Findings Report (following the template).

### Suggested calendar

| Day | Block | Activity |
| --- | --- | --- |
| D[N] [Analysis day 1] | AM (3h) | Step 1: Reviewing transcripts |
| D[N] | PM (3h) | Step 2: Coding + tagging |
| D[N] | Evening | Blind analysis session with the observer (60 min) |
| D[N+1] | AM (3h) | Step 3: Finding themes + triangulation |
| D[N+1] | PM (3h) | Step 4: Insights + verdict + draft of the report |
| D[N+1] | End | Share the draft with [reviewers] for a silent review |

> **If the analysis runs late:** limit yourself to the top [3] findings per bet. A finished report with [N] well-written findings is worth more than an exhaustive one that's half edited. The study closes in the presentation to the team; the report supports it.

### What the analysis delivers (5 artifacts)

By the time the analysis closes, you should have:

1. **List of findings:** all written with the formula, with a specific N, a bet tag and a valence.
2. **Analysis per bet sheet:** quantitative counts + preliminary verdict.
3. **List of insights:** one per main bet, with the full formula.
4. **Findings Report** (draft), using its [template](findings-report.md).
5. **Consolidated evidence repository:** recordings, transcripts, notes templates, all in one folder.
