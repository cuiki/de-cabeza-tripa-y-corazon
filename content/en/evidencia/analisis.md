# Analysis

*Section of [Evidence Engine](#/evidencia)*

The template for planning this work is the [Analysis Strategy](#/plantillas/estrategia-de-analisis).

## The four steps

| Step | What you do | When |
| --- | --- | --- |
| 1. Review | Read the transcripts without analyzing. Check that the notes match the transcript. | The day after the last session. |
| 2. Code | Tag observations by bet and by valence (positive/negative/neutral/ambiguous). Blind analysis with the observer. | Day 1 of the analysis, afternoon. |
| 3. Find themes | Identify patterns that show up in N≥3 independent sessions. Triangulate with other sources (Customer Success, analytics). | Day 2, morning. |
| 4. Insights and verdict | Apply the formula Finding · Interpretation · Implication. Preliminary verdict per bet. | Day 2, afternoon. |

An agent can get a head start on steps 1 to 3. Before you look at its analysis, read at least two full transcripts yourself. If you read the summary first, you'll find in the sessions what the summary already told you.

## The Data → Findings → Insights pyramid

![A pyramid with three levels. At the bottom, data: raw observations, like quotes and metrics. In the middle, findings: patterns with N of 3 or more. At the top, insights: the implication that lets you decide.](assets/graficos/en/datos-a-insights.svg)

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

![The facilitator and an observer tag the same transcripts without seeing each other's work. Then they compare. Where they match, the code is reliable and becomes part of the finding. Where they differ, the observation is ambiguous and gets reported that way or left out of the verdict.](assets/graficos/en/analisis-a-ciegas.svg)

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

## Available analysis techniques

You use these techniques during the four steps, mostly when you look for themes and when you write the insights. The analyst chooses based on the type of data and the question of the study.

<!-- tarjetas -->

### Thematic analysis (Braun & Clarke)

![](assets/portadas/tecnica-tematico.svg)

**What it is.** Finding themes that repeat in qualitative data by coding inductively. It's the default technique when there's no prior framework and the data is open (interviews, transcripts).

**When it applies.** Generative, descriptive studies where you don't know which patterns will come up. Analysis of Customer Success tickets when there's no taxonomy yet.

**How to do it.**
1. Getting familiar with it (a full read, no coding).
2. Generating initial codes (tags on fragments).
3. Looking for themes (grouping related codes).
4. Reviewing the themes (refine, merge, drop).
5. Defining each theme with one declarative sentence.

**Examples.**
- *Analysis of 47 Customer Success tickets about "overdue stall fees":* 3 themes came up that nobody expected (the vendor's embarrassment in front of their aisle neighbors, the fear of losing a spot they've had for years, the pressure from the vendors' board), and they changed the original PRD.
- *Exploratory interviews for Announcements:* a thematic analysis of 8 transcripts showed that the "informal channel" was the conversations in the aisles. Everyone had assumed it was WhatsApp.

### Mental model diagrams (Indi Young)

![](assets/portadas/tecnica-mental-model.svg)

**What it is.** A hierarchical diagram of how the user thinks about a task or a domain, which may not match how the system is organized. On top go their behaviors and motives; below, the features that support them, or the gap if there aren't any.

**When it applies.** When the team is redesigning the information architecture, or when the user's mental model and the way the product is organized don't line up. It also helps you spot missing features.

**How to do it.**
1. Qualitative interviews (5 to 10) focused on a specific task.
2. Extracting "atomic actions" (verbs + objects: *"remind the staff to clean," "show that they cleaned"*).
3. Grouping them into mental spaces (groups of related behaviors).
4. Mapping the current product onto the mental model, to see the gaps.

**Examples.**
- *The manager's mental model for "daily operations":* the manager thinks in "areas of the market" (food aisle, clothing aisle, entrance) before "tasks." That's where the redesign of the Areas model in Activities came from.
- *Mental model for "communicating with vendors":* the manager groups messages by social urgency, whatever the channel, so notification priority had to be rethought.

### Journey map

![](assets/portadas/tecnica-journey.svg)

**What it is.** The user's path through an experience with several touchpoints, step by step: what they do, what they think, what they feel and what could be better.

**When it applies.** When an experience spans several sessions, channels or states (more than a single screen). It helps every area see the same full experience.

**How to do it.**
1. Define the scope of the journey (entry → exit).
2. Identify the phases (typically 5 to 7).
3. For each phase: actions · touchpoints · thoughts · emotions (curve) · opportunities.
4. Sum up the pain points and the moments of truth.

**Examples.**
- *The manager's onboarding journey:* from signing the contract to the aha moment. It found 3 points where the manager throws in the towel before generating their first report.
- *The journey of "overdue fees, month to month":* it followed the manager's emotional cycle from day 1 to day 30. What hurts most is the conversation with the vendors' board, more than the missing payment.

### Affinity diagram

![](assets/portadas/tecnica-afinidad.svg)

**What it is.** Grouping loose observations by affinity, with no categories set beforehand. It's the simplest technique for finding structure in scattered data.

**When it applies.** When you have a lot of observations (50+) and you don't know how to organize them. It works well in sessions with the team.

**How to do it.**
1. One observation per note (a sticky note, physical or digital).
2. Group in silence: similar notes together, without naming the groups yet.
3. Once they're grouped, name each group with the phrase that captures it best.
4. Identify relationships between groups.

**Examples.**
- *Affinity session with Customer Success on Q1 tickets:* 120 tickets in 12 groups, 4 patterns that weren't in the official taxonomy.
- *Debrief after the concept test:* the silent observer's notes, grouped by affinity before the structured analysis, to catch signals that don't fit in the bets you'd already defined.

### Qualitative-quantitative triangulation

![](assets/portadas/tecnica-triangulacion.svg)

**What it is.** Confirming (or challenging) a qualitative finding with quantitative data, or the other way around. You use it in step 3 of the analysis, with any of the other techniques.

**When it applies.** Whenever a main finding is going into the report. Without triangulation, the finding is a hypothesis.

**How to do it.**
1. For each main finding, identify at least one other source that could confirm it.
2. Check it against that source: does the pattern show up there too?
3. Classify it: confirmed · partial · not supported · contradicted.
4. Report how confident you are in the finding based on the result.

**Examples.**
- *Qualitative finding:* "managers avoid Announcements features at night." *Triangulation:* analytics confirms that 73% of the module's use happens between 9 a.m. and 6 p.m. **Confirmed.**
- *Qualitative finding:* "managers don't use the dashboard because it's overloaded." *Triangulation:* analytics shows that 4 of the 5 most used cards are on the dashboard. **Contradicted.** The finding gets rewritten: managers do use the dashboard, but they don't remember doing it.

### Strategic planning analysis (SWOT or OKR mapping)

![](assets/portadas/tecnica-swot-okr.svg)

**What it is.** Checking the findings against the quarter's OST or a SWOT of the initiative, to see if they make strategic sense. It turns insights into portfolio decisions.

**When it applies.** At the close of the study, before the presentation, when the build / pivot / no build decision has strategic costs and benefits (Engineering capacity, the quarter's scope, priorities across teams).

**How to do it.**
1. List the main findings (3 to 5).
2. Map them against the quarter's outcome: which ones speed it up? Which ones slow it down or don't move it?
3. Map them against Engineering capacity: what does it cost to address each finding?
4. Deliverable: a prioritized list of actions, backed by evidence and by strategy.

**Examples.**
- *Activities report, Phase 1:* triangulating with the OST showed that A4 (audit trail) speeds up retention (the Q3 outcome) more than A5 (rescheduling), and that changed the order of implementation.
- *Report after the Announcements launch:* checking the findings against the SWOT showed that it was better to cancel the module and move that capacity to fee collection.

<!-- /tarjetas -->

## The difference between a finding and an insight

Two teams can read the same finding and draw different insights from it, depending on their context and priorities. That's fine. What isn't fine is skipping the finding and publishing the interpretation as if it were the data.

| Finding (descriptive) | Insight (interpretive) |
| --- | --- |
| 4 of 6 managers worry that their market staff can't scan a QR code. | Delivering by QR code assumes that the staff are more used to digital tools than they are in most markets. Implication: the QR code can't be the main route, and we have to design another one. |
| 3 of 6 managers of small markets mention that the audit trail "would be weird" for the staff they trust. | The story of the audit trail as legal protection doesn't resonate in small markets. Implication: the copy has to put the audit trail in context, depending on the size of the market. |

## How solid is what we know

![Five walls, from tallest to shortest: confirmed, supported, directional, assumed and simulated. The more bricks, the more solid the data and the more it's good for. The simulated one is just an outline: it's for rehearsing.](assets/graficos/en/que-tan-firme.svg)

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
