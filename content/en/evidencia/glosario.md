# Glossary

*Section of [Evidence Engine](#/evidencia)*

## Terms from Adrián Solca's workbook

- **Planning · Execution · Communication:** The three universal stages of any research process. Planning reduces the variables you can't control; Execution puts getting the information first; Communication closes the cycle in service of the team.
- **The four planning questions:** What do we want to know? From whom? How do we get it? What will knowing it be good for? If the answer to the fourth doesn't name a specific decision, the plan isn't ready.
- **Data · Findings · Insights:** The analysis pyramid. Data is raw. Findings are patterns that repeat across N≥3 independent sources. Insights are the interpretation, with the formula Finding · Interpretation · Implication. You have to be able to trace every insight back down to the raw data (the no-skip rule).
- **Generative (method):** Produces new information about the problem space. Asks *which problem is worth solving*. Methods: interviews, ethnography, ticket analysis. It's saved for big bets with a lot of uncertainty.
- **Evaluative (method):** Confirms or rejects information you already have about a solution. Asks *if this solution solves the problem*. Methods: concept test, usability, A/B test, survey. It carries most of the work in a product that changes all the time.
- **Descriptive vs. analytical:** The axis that crosses with generative/evaluative. Descriptive = qualitative, not representative. Analytical = quantitative, representative with a large enough sample.
- **Just enough research:** A principle adapted from Erika Hall: enough information to decide, without a false sense of security or a false expectation of certainty.
- **Methodology vs. method:** Methodology = the reasoning behind each study, flexible and unique. Method = the fixed recipe you run. A methodology combines several methods.

## Development Framework terms

- **Discovery track / delivery track:** The two tracks of Dual-Track Agile. Discovery validates what to build; research lives here. Delivery builds it well. Which track something takes is decided in Opportunity Mapping, based on how much uncertainty there is.
- **Initiative Spec:** The document that goes with each initiative through the 5Ds. Subpages: D1 (PRD), D2 (Design Spec + RFC), D3 (ADR), D4 (Release Checklist), D5 (Impact Report).
- **D2 of the Initiative Spec:** The D2 subpage. It holds the Design Spec (PD) and the RFC (EM). The concept test's Findings Report gets attached here before the kick-off (D2→D3 gate).
- **Value hypothesis:** The *"If [we do X] then [Y will happen] resulting in [impact Z]"* that defines the initiative's bet. It comes from the Initiative Spec, and the Plan breaks it down into bets you can test.
- **Aha moment:** The moment when a user first perceives the product's core value. It's associated with higher 90-day retention.
- **Validation funnel:** A sequence of tests where each stage only runs if the one before it passes its threshold. It saves you extra work.
- **Dual-track agile:** A model where discovery and delivery run in parallel. Conceptual basis: Marty Cagan.

## Evidence Engine terms

- **Design bet:** A design decision that assumes something nobody has validated. You write it before the test, with its observable and its decision threshold.
- **Observable:** What the researcher decides beforehand that they'd have to see to validate or invalidate a bet. Without observables, the session is tourism.
- **Decision threshold:** The criterion that separates PASS from FAIL, defined before you see any data. Specific and verifiable.
- **Data:** Raw, unprocessed information: quotes, literal observations, metrics as they come. It isn't information yet.
- **Findings:** Patterns that show up in the data and get grouped into categories. You build them with N≥3 independent sources. With N=1, all you have is an anecdote.
- **Insight:** An interpretation of a finding in the context of the problem, with the formula Finding · Interpretation · Implication. You need all three parts.
- **Evidence:** A triangulated finding: backed by ≥2 independent sources. Without triangulation, it's still a hypothesis.
- **How solid something is:** How much you can trust it: confirmed, supported, directional, assumed or simulated. It's in [Analysis](#/evidencia/analisis:how-solid-is-what-we-know).
- **Synthetic user:** An AI that answers as if it were your user. It's good for rehearsing, and it [doesn't count as a source](#/evidencia/fundamentos:what-an-ai-generates-isn-t-evidence).
- **Triangulation:** Confirming a finding with ≥2 independent sources (two qualitative methods, qual + quant, or primary + secondary). When it's time to consolidate, it's up to Data and Analytics.
- **Valence:** A coding tag: Positive · Negative · Neutral · Friction · Ambiguous. Together with the bet, it defines the full code for each observation.
- **Verdict:** A classification per bet (PASS / AMBIGUOUS / FAIL) and overall (Green / Amber / Red). Thresholds are defined before anyone sees data. The verdict recommends; the team discusses the decision and PM signs it.
- **No-skip rule:** You have to be able to trace every insight back down to the raw data. Skipping a level is the most common mistake, and the most expensive one.
- **N≥3 rule:** A pattern only counts as a finding when it shows up in ≥3 independent sources. N=1 or N=2 get reported as isolated observations.
- **Blind analysis:** Independent coding by the facilitator and the observer, without seeing each other's tags. Matches = reliable code. Differences = ambiguous observation. It's the best defense against confirmation bias.
- **Silent observer:** A required role in moderated sessions, alongside the facilitator. Takes notes, doesn't step in. Facilitating and taking notes at the same time loses ~30% of the session.
- **Pre-check:** The required check before each session: prototype, recording, script, notes, consent, backups.
- **Customer / prospect mix:** The balance in your recruiting. By default: 60 to 70% customers / 30 to 40% prospects, adjusted to the objective.
- **Too many power users:** An anti-pattern where only very active users take part. Mitigation: save ≥30% of the spots for people with medium or low usage.
- **Saturation:** The point where adding participants stops producing new findings. In moderated qualitative research, between the sixth and the eighth participant.
- **Mental model:** The way the user understands how something works, which may or may not match the system's model. When they differ, there's friction.
- **Desirability:** The user's perception that the solution would be valuable to them, before they can use it. The concept test measures it. It's different from usability and technical feasibility.
- **Audit trail:** An unchangeable record of changes, with a timestamp and an author. It has "evidentiary value": it protects the responsible user in front of third parties.
