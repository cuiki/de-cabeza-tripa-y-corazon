<!-- Copy of content/en/plantillas/impact-report.md. It's generated with herramientas/skills.js: changes go in the wiki. -->

# Impact Report

*A Growth / Data template · phase D5*

## What is the Impact Report?

It's the document that closes an initiative's cycle. Releasing isn't finishing: in the [Development Framework](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/en/desarrollo), an initiative is "Done" when we can answer with data whether it solved the problem it came from and whether the outcome for the quarter moved the way we expected.

It goes in the D5 subpage of each initiative's [Initiative Spec](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/en/desarrollo/el-initiative-spec), and it ends with a call: what we released **stays, gets adjusted or gets retired**.

## Who produces it?

| Role | Responsibility |
| --- | --- |
| Data and Analytics | Coordinates the process, pulls the quantitative metrics and produces the document |
| PM | Weighs whether the impact justifies the investment and makes the call on whether the solution stays, gets adjusted or gets retired |
| PD | Supports the analysis if there's experience or usability data to interpret |
| EM | Supports it if there's relevant technical or performance data |
| Customer Success | Brings qualitative feedback and how satisfied the managers are |

An agent can bring the numbers, fill in the tables and write the draft. Data and Analytics reviews the analysis of the result, following three conclusions all the way to their data.

## When is it done?

The measurement approach **is defined in Opportunity Mapping (D1)** for each initiative, and it's recorded in the Initiative Spec from the start, long before the release.

| Approach | When it applies | How often you measure | When Data and Analytics produces the first report |
| --- | --- | --- | --- |
| Continuous | Features with adoption you can measure week by week | Weekly during the first month, then monthly | 7 days after the release |
| Periodic | Features whose impact takes longer to show | Measured at month 1 and month 3 after the release | 30 days after the release |

> **Rule for Data and Analytics:** don't wait for someone to ask for the Impact Report. Schedule its date from the start of D4, when you record the measurement approach in the Initiative Spec.

## Structure of the Impact Report

### Metadata

- Initiative:
- Link to the Initiative Spec:
- Release date:
- Report date:
- Owner (Data and Analytics):
- Measurement approach: Continuous / Periodic
- Draft prepared by: [person or agent]

### Summary

_You write it last and it goes first: 2 or 3 sentences with the result, what explains it and what's next._

### Success criteria we committed to

_Copy from the PRD: the acceptance criteria and the analytics events you committed to measuring back in D1. The analysis starts from what was promised, even if later it's more convenient to measure something else._

| Criterion committed to in the PRD | Related metric | Analytics event | Goal | Status |
| --- | --- | --- | --- | --- |
|  |  |  |  | [Met / Partial / Not met] |

> Fill it in at the start, before you see the data. Only the Status column gets completed at the end.

### Original hypothesis

_Copy the value hypothesis from the PRD and include the causal hypothesis documented in D1: what did we expect to happen as a result of this feature, and how did it connect to the outcome for the quarter?_

### Main metric

_The metric defined in the PRD as the success indicator._

| Metric | Value before the release | Current value | Change |
| --- | --- | --- | --- |
| [Name of the metric] |  |  |  |

### Supporting metrics

_Secondary metrics that give context to the main result._

| Metric | Value before | Current value | Change |
| --- | --- | --- | --- |
|  |  |  |  |

### Analysis of the result

_Answer these questions with the data you have. Only the ones that apply to this initiative._

- Does the data confirm or refute the causal hypothesis documented in D1, or is it ambiguous?
- Is there a difference between the behavior you expected and the one you observed? What could explain it?
- Are there user segments that responded differently from the average? (by tenure, size of the market, region, etc.)
- Does the data show sustained adoption, or an initial spike followed by a drop-off?
- If the data isn't enough to draw a conclusion, what additional information would you need, and how would you get it?

### Qualitative feedback

_Insights from Customer Success: what managers say about the feature in their own words. Look for patterns; a summary of tickets isn't enough._

- Which questions or points of confusion keep reaching support after the release?
- Is there a specific friction that managers bring up again and again?
- Did the feature get spontaneous positive comments? In what contexts?
- Is there something managers expected the feature to do that it doesn't?

### Conclusions and recommendations

- **Did the hypothesis hold?** Yes / Partly / No
- **What does this report recommend?** That it stays / that it gets adjusted (in what and when) / that it gets retired
- **What does it cost to maintain?** People's hours per month in support, fixes and maintenance
- **Does it create new opportunities in the OST?** If the analysis reveals a problem nobody anticipated or a new opportunity, it's added as a node in the quarter's [Opportunity Solution Tree](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/en/plantillas/opportunity-solution-tree). PM decides if it goes into the next Opportunity Mapping.
- **Key lesson for future PRDs:**
- **Does a [Post Mortem](post-mortem.md) apply?** Yes / No. It applies if a high-impact initiative didn't move the PRD's success metric.

### What we learned about the process

_Don't talk about the feature here. Talk about how we worked to release it._

- **What worked and is worth repeating:**
- **What didn't work and what we'd change:**
- **What an agent got wrong, and which rule came out of it:**

### Closing call

| Field | Value |
| --- | --- |
| Decision | [Stays / Gets adjusted / Gets retired] |
| Based on | [The data above that weighed the most] |
| Commits us to | [What gets done, who maintains it and what stops getting done] |
| Affects | [Who's going to notice, and how they'll be told] |
| Made the call (PM) | [Name] · [YYYY-MM-DD] |
| Next review | [YYYY-MM-DD, or "Not applicable" if it's retired] |

## Quality standard

For an Impact Report to count as complete:

- **Based on data:** every conclusion has a metric that backs it up.
- **Anchored in the PRD:** the criteria you committed to were filled in before seeing the data, and the success criterion isn't adjusted afterwards.
- **Honest:** if the hypothesis didn't hold, you say it as clearly as if it had.
- **Actionable:** every conclusion leads to a concrete recommendation: that it stays, gets adjusted or gets retired.
- **Shared:** it's distributed the way it's explained below.

## What to do if the analytics events aren't instrumented?

The [Release Checklist](release-checklist.md) requires the analytics events to be instrumented and validated before the release. If that didn't happen, there are two scenarios:

**If you catch it before the release:**
The Release Checklist blocks the deployment until they're instrumented. EM is responsible for instrumenting them; Data and Analytics is responsible for validating them in staging before giving the go-ahead.

**If you catch it after the release:**
Data and Analytics documents which data isn't available and uses qualitative proxies (support tickets, feedback from Customer Success) to complete the Impact Report as far as possible. The report is marked **"Incomplete, no quantitative data."** A task is opened in the project management tool to instrument the missing events in the next Sprint.

> If instrumentation is missing, something failed in the process as well as in the release. Write it down as a lesson for the next Opportunity Mapping.

## How is the Impact Report shared?

### Summary · the whole team

Data and Analytics publishes a summary in the product channel within 3 business days of finishing the measurement. The format is:

_"We released [name of the feature] on [date]. The hypothesis [held / didn't hold / partly held]. [One sentence with the main insight]. [Link to the full Impact Report]."_

### Full analysis · (PM + PD)

If the result was negative, if something is going to be retired or if there are adjustments that need alignment, PM calls a review meeting. If the result was positive and there are no pending decisions, it's delivered asynchronously.

### Closing the cycle · Opportunity Mapping

Data and Analytics brings these insights to the next Opportunity Mapping session, as evidence. If the analysis revealed new opportunities, they'll already be in the OST. If it refuted hypotheses that affect initiatives in progress, PM weighs whether the quarter's plan needs adjusting.

## Example · View of vendors with critical overdue payments in the fee collection report

_This is a made-up example, with the full report for a hypothetical initiative._

---

### Metadata

- Initiative: View of vendors with critical overdue payments in the fee collection report
- Release date: 2026-04-15
- Report date: 2026-04-22 (7 days after the release, continuous approach)
- Owner: Data and Analytics
- Measurement approach: Continuous

---

### Success criteria we committed to (from the PRD)

| Criterion we committed to | Related metric | Analytics event | Goal | Status |
| --- | --- | --- | --- | --- |
| 40% of the managers who use the report open the overdue payments view in its first week | % of unique users who open the view / total who open the report | `delinquent_view_opened` | 40% | Partial (38%) |
| 30% fewer tickets about "how do I find the vendors with overdue payments" | Volume of tickets in that category in Customer Success | Manual report from Customer Success | -30% | Met (-33%), preliminary |

---

### Original hypothesis

_If managers can quickly identify the vendors with the most critical overdue payments in a dedicated view, they'll spend less time reconciling by hand and they'll be more likely to take action to collect, which improves how much value they see in the platform and lowers the risk of churn. Causal hypothesis documented in D1: this feature contributes to the outcome for the quarter because trusting the fee collection data is a necessary condition for managers to use the platform as a management tool._

---

### Main metric

| Metric | Value before | Current value (7 days) | Change |
| --- | --- | --- | --- |
| % of managers who open the overdue payments view / total who open the report | 0% (it didn't exist) | 38% | +38 pp |

---

### Supporting metrics

| Metric | Value before | Current value | Change |
| --- | --- | --- | --- |
| Tickets about "how do I find the vendors with overdue payments" | 3 per week (12 in the last 4 weeks) | 2 in the first 7 days after the release | -33% (positive trend, needs more time) |
| Average time on the fee collection report | 4.2 min | 3.1 min | -26% |

---

### Analysis of the result

Adoption of the view (38%) is close to the 40% we committed to. With only 7 days it's a good sign, but it has to be measured again at 30 to confirm retention. Time on the report went down 26%, which suggests managers find what they're looking for faster.

The segment that adopted the view the most is markets with more than 50 stalls: 61% of those managers opened it, against 22% in markets with fewer than 20 stalls. It looks like the view is more useful to people who handle more overdue accounts. That was to be expected, and now there's data.

---

### Qualitative feedback

Customer Success reports that tickets about "how to find the vendors with overdue payments" went down, but new questions came up about how to export the list of overdue payments to Excel. This wasn't part of the initial feature. Three managers said on their own that "they can finally get the report ready for the meeting faster."

---

### Conclusions and recommendations

- **Did the hypothesis hold?** Partly. Adoption came close to the goal, tickets went down although it's too early to confirm it, and time on the report did go down.
- **What does this report recommend?** That it gets adjusted: add an Excel export for the list of overdue payments, which people are already asking for.
- **What does it cost to maintain?** About 2 hours a month, almost all of them answering support questions.
- **Does it create new opportunities in the OST?** Yes. "The manager needs to present the state of fee collection to their meeting in a professional way" is added as a sub-opportunity in the Q3 tree.

---

### Closing call

| Field | Value |
| --- | --- |
| Decision | Gets adjusted |
| Based on | 38% adoption in 7 days and fewer tickets on the topic. It's directional: it still has to be measured at 30 days |
| Commits us to | Adding the export in the next Sprint. Engineering maintains it. The filter by aisle gets postponed |
| Affects | Managers who already use the view. Customer Success lets them know |
| Made the call (PM) | Laura · 2026-04-24 |
| Next review | 2026-05-22 |
