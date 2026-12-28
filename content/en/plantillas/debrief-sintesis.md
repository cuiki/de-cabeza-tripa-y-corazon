# Debrief and quick synthesis

*A research template (practice from the [Evidence Engine](#/evidencia)) · after the session*

## When it's used

The debrief is like taking the chicken out of the oven. If you leave it in "for later," it dries out. What you saw fresh turns into a blurry memory, mixed up with the next 4 sessions.

| Field | Value |
| --- | --- |
| Phase of the [Development Framework](#/desarrollo) | D1 (after each exploratory interview), D2 (after each usability test), D5 (after each post-launch interview). |
| Who facilitates | PD + note-taker (Data and Analytics or Customer Success). You do the debrief together, while it's fresh. |
| When it's filled in | (1) Right after each session, without skipping it. (2) Once all the sessions are done, in a group synthesis session. |
| Expected deliverable | A document with findings already filtered that feeds: the internal research summary, the D1 subpage of the [Initiative Spec](#/desarrollo/el-initiative-spec) (PRD), or the [Impact Report](#/plantillas/impact-report) (D5). |
| Rule | If you don't debrief in the first 30 minutes after the session, first impressions get lost and the synthesis takes much longer. |

<!-- plantilla -->

## Step 1 · Debrief (after the session)

_Fill it in within 30 minutes of saying goodbye to the participant, preferably live with whoever took notes. If you're in the same place, use sticky notes._

| Field | Value |
| --- | --- |
| Initiative | [Name · e.g., Prototype validation · Shared space bookings] |
| Version | 1.0 (YYYY-MM-DD) |
| Participant | [Name · profile · e.g., Manager with 8 months on the product, a 35-stall market in Coyoacán, Mexico City] |
| Facilitator | [Name · role] |
| Note-taker | [Name · role] |
| Estimated length | 45 to 60 min |
| Recording | [link] |

### Table of quick impressions

| Keep doing this | There are questions | Fix this |
| --- | --- | --- |
| e.g., Automatically blocking dates for maintenance. The manager noticed it in 2 seconds and understood it with no explanation. | e.g., Why does the manager assume "Reserve" is a button for the vendor and not for her? Is it a copy problem or a visual hierarchy problem? | e.g., The calendar shows dates in US format (mm/dd). The manager got confused twice. Change it to dd/mm. |
| e.g., The "Upcoming bookings" section on the dashboard was the first thing she looked at. Hypothesis: the chronological feed does its job. | e.g., It took the manager 40 seconds to find where to assign the booking to a specific vendor. Is it the flow or the label? | e.g., Nobody gets the "Pre-approved" status. Try "Payment pending" or "Reserved." |
| ... | ... | ... |
| ... | ... | ... |

### Highlights

- **Memorable verbatim quote:** e.g., _"What I need is to see at a glance what's overdue and what isn't, without having to go looking for it."_
- **Key emotional reaction:** [e.g., The manager frowned when she saw the "Vendor balance" field; she asked, _"Is this what he owes me or what he owes the whole market?"_]
- **Facilitator's surprise:** [something you didn't expect that makes you rethink a hypothesis]

### Immediate actions

- [ ] [Something concrete to adjust before the next session, if it applies]
- [ ] [The decision to stop digging into topic X because it's already saturated]

## Step 2 · Quick synthesis (after all the sessions)

_When all the sessions are over, get together with whoever took notes and work through the four sections below. Don't take more than 90 minutes. A synthesis on time beats a perfect one._

### Initiative covered

- **Name:** e.g., Validation of Shared space bookings v2
- **Sessions covered:** [n] sessions · [profiles] · [YYYY-MM-DD to YYYY-MM-DD]

### The top 5 insights

_Something that repeated in at least 3 sessions. What came up in one or two gets written down separately, as an isolated observation._

1. e.g., Managers **don't clearly tell "Shared spaces" and "Areas" apart**; they use the terms interchangeably. Risk: the future merge with the Activities module will break conceptually if we don't sort out the labels first.
2. e.g., Maintenance staff **don't open apps on their phones during the day**; they use WhatsApp. Any new flow that depends on the staff opening the app starts at a disadvantage.
3. e.g., The vendors' board pressures the manager **mostly around three topics:** fee collection, upkeep of the facilities and cleaning the aisles. Any visibility feature should put these ahead of the rest.
4. e.g., When managers can't find something in the app, they don't report it: they open WhatsApp. The friction is disguised as "low usage of module X."
5. e.g., The metric that moves managers the most emotionally is **how many vendors paid this month**, even more than how much money came in.

### Low-hanging fruit (short-term changes)

_Adjustments that can be made in the next Sprint without opening a new initiative._

- e.g., Change the label "Pre-approved" → "Payment pending" in the bookings module.
- e.g., Force the date format to dd/mm/yyyy across the whole product.
- e.g., Add a tooltip to the "Vendor balance" field that explains whether it's owed to the market or to the manager.

### High-impact opportunities

_Findings that a cosmetic change won't solve and that should be an opportunity in the next Opportunity Mapping. Each one comes with its causal hypothesis._

- e.g., **Opportunity: operational visibility for the vendors' board.** Managers are losing credibility with the vendors' board because they have no evidence anyone can trace. **Causal hypothesis:** if we give the vendors' board a view of completed activities (read-only) → they question the manager less → fewer frustrated managers churn → it moves the NSM of active accounts.
- e.g., **Opportunity: a WhatsApp bridge for the staff.** The staff aren't going to open the app because they're convinced. If we don't find a bridge from WhatsApp (a bot, a shared number), every feature aimed at the staff will have low adoption. **Causal hypothesis:** if the staff can work without opening the app → adoption of the Activities module goes up → traceability goes up → the manager's confidence goes up → retention goes up.

### The next 5 steps

1. e.g., PD: adjust the prototype with the "low-hanging fruit" changes before the Sprint 2 kick-off.
2. e.g., PD + Data and Analytics: write up "visibility for the vendors' board" as a candidate opportunity for the next Opportunity Mapping (cooldown week 2 of Q2).
3. e.g., Customer Success: review the tickets from the last 90 days to see if there's a quantitative signal that supports insight #4.
4. e.g., PD: schedule 2 extra sessions with members of the vendors' board to validate insight #3.
5. e.g., EM: assess whether the WhatsApp bridge for the staff (insight #2) is technically feasible. It's a question for a future RFC.

<!-- /plantilla -->

## Appendix · Tips for a good synthesis

- **Count how many times it repeated.** In 1 session it's an anecdote, and in 2 it's a signal worth following. With 3 or more it's already a finding, and it becomes an insight when you add the interpretation and what it implies.
- **Write your impressions first, then read the agent's.** If you have an AI taking notes, its summary gets there before you've closed the video call. What stuck with you gets lost if you read it first.
- **Separate what the person said from what you interpret.** Verbatim quote ↔ your reading.
- **Don't mix how much you want to validate your hypothesis with the data.** If the session contradicted it, write it down anyway.
- **Close with actions.** Stakeholders read two things: the insights and the next steps. Don't make them hunt for the "so what?"

The deliverables get handed over as an internal research summary or attached to the D1 subpage of the Initiative Spec. The Opportunities go to Data and Analytics before the next Opportunity Mapping.
