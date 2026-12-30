# Opportunity Solution Tree

*A template for Product and the team · phase D1*

## What is Opportunity Mapping?

It's the session that opens every quarter. The product team gets together to decide which initiatives are worth pursuing over the next 3 months, with business evidence, user behavior and the team's capacity on the table.

Without this session, every area pulls in its own direction. With it, everyone knows why they're building what they're building.

Opportunity Mapping is the session; the Opportunity Solution Tree is the tool you use in it to put the decisions in order.

## What is the Opportunity Solution Tree?

The Opportunity Solution Tree (OST) is a diagram that connects four things: outcomes, opportunities, solutions and experiments.

You should be able to follow any initiative in the quarter with your finger, from the experiment we're going to run to the business outcome we want to move. If you can't trace that line, the initiative shouldn't be in the plan.

You draw it because that way the team understands a complex problem without long explanations, and everyone sees how each solution connects to its opportunity and to the outcome.


## Structure of the tree · the 4 levels

![The tree from top to bottom: the North Star Metric as context, one outcome, its opportunities with a causal hypothesis, at least two solutions per opportunity and one experiment for each solution that goes to discovery.](assets/graficos/en/anatomia-del-arbol.svg)

### Level 1: Outcome

The business outcome the Product team commits to moving this quarter. **There's only one outcome per quarter.** With two or three, the tree turns into every area's wish list.

An outcome is a measurable change in the manager's behavior. The team can influence it directly from the product, and that change contributes to the North Star Metric (NSM). A feature or a task isn't an outcome, and neither is the NSM.

A valid outcome meets three criteria:

- **The product can cause it directly:** without needing Customer Success or Marketing to step in for the behavior to happen. They can amplify the effect, but they can't be a condition for it.
- **It has a documented causal hypothesis:** we can explain why, if this behavior improves, the NSM will improve as a result.
- **It has a real baseline and a goal with a date:** a number for today and a target number.

**Reference formula:** _"Increase / Reduce [the manager's observable behavior] from [current baseline] to [goal] by [date]."_ It's a guide. If the behavior meets the three criteria, the outcome is valid even if it doesn't follow the formula to the letter.

**Examples of well-written outcomes:**

| Outcome | Why is it right? |
| --- | --- |
| Increase the percentage of new managers who complete the initial setup and generate their first fee collection report within the first 14 days of activation, from 40% to 60%, by the end of Q2 2026. | It describes the manager's behavior. Product can move it directly (onboarding UX, tooltips, checklist). It has a baseline and a goal. It connects causally to the NSM: more managers who complete activation → more active accounts. |
| Reduce the rate at which managers drop off at the initial setup step for the market structure, from 45% to 25%, by the end of Q2 2026. | A specific, measurable behavior that can be attributed to Product. It has a concrete baseline and goal. |
| Increase the percentage of active managers with more than 6 months who use at least 3 modules of the product, from 30% to 50%, by the end of Q3 2026. | It measures how deeply the product is adopted, and Product can influence it directly with discovery and UX improvements. |

**Examples of what isn't an outcome:**

| Wrong wording | Why it's wrong |
| --- | --- |
| "Increase active accounts from 1,000 to 1,200." | This is the NSM. It depends on many factors in the funnel. Product can't attribute its impact to it directly. |
| "Release the payments module." | It describes a deliverable (what gets built), not an outcome (the behavior that changes). Releasing the module doesn't guarantee that users will adopt it. |
| "Improve the user experience." | It can't be measured. It has no baseline and no goal. |
| "Increase retention of active accounts from 75% to 80%." | Valid only if there's evidence that the Product team can move it directly in that quarter. If it also depends on other areas, it isn't a Product outcome. |
| "Do everything the customer asked for this quarter." | It measures nothing and isn't connected to any metric. |

**Diagnostic test: is my outcome well written?**

Before presenting it in the session, PM checks that it passes all of these questions:

- Does it describe an observable, measurable user behavior (not what the team builds or delivers)?
- Can the Product team move it directly through the product, without needing Customer Success or Marketing to step in for it to happen?
- Does it have a real numeric baseline (not an estimate) and a specific goal?
- Can we state the causal hypothesis: "If we achieve this outcome, the NSM will improve because [reason]"?
- Does it avoid describing what's going to be built, released or delivered?

> **Rule:** PM defines the outcome for the quarter **before** the session, in coordination with Leadership. It isn't debated in the meeting; everyone arrives with it as the starting point.

### Level 2: Opportunities

Opportunities are **users' real problems, needs or frictions** that, if solved, move the outcome. You're not talking about solutions here yet.

#### The reframe: pain → opportunity

Every pain point is an opportunity. In the tree, "users complain about X" gets rewritten as "users need to be able to do X without friction because Y." When you write it that way, the team has to think about the problem from the user's side.

_Examples of well-written opportunities:_

- "The manager doesn't understand what each number in their fee collection report means..."
- "It takes the manager too long to work out which vendors have overdue payments..."
- "The manager doesn't know how to tell their vendors' board about the market's finances in a professional way..."

#### Sub-opportunities

An opportunity can be too big to solve in one go. Then you split it into **sub-opportunities**, child nodes with more specific aspects of the same problem. That way you don't throw out as "too complex" an opportunity that has parts you can take care of separately.

_Example:_

```yaml
Opportunity: The manager doesn't understand their fee collection report
    Sub-opportunity: They don't get the difference between a pending balance and an overdue balance
    Sub-opportunity: They don't know how to read the history chart
    Sub-opportunity: They can't quickly spot the most critical overdue accounts
```

#### Required: the causal hypothesis

Every Opportunity that goes into the tree has to come with its **causal hypothesis**. Without it, there's no way to check that the Opportunity moves the outcome for the quarter, so it doesn't go in.

**Causal hypothesis format for an Opportunity:**

_"We believe that [user problem] prevents [the behavior the outcome wants to move] because [concrete evidence]. If we solve this problem, [behavior] will improve, which will move the outcome for the quarter."_

_Example in use:_

Opportunity: "New managers don't understand which steps they need to complete to have the platform ready."

Causal hypothesis: "We believe that the lack of clarity about the setup steps prevents new managers from completing the initial activation because the current flow doesn't tell them what to do or why it matters to complete it (evidence: 45% drop-off at the structure setup step, Q1 2026). If we solve this problem, the percentage of managers who complete activation will go up, which will move the outcome for the quarter."

#### A request isn't an opportunity

It's the most common mistake. "We need to add a button for X" or "the customer asked for the screen to do Y" are **feature requests**.

They're useful as a signal, but they don't go straight into the tree. First you have to understand the problem behind them and ask: _which of the manager's problems does this solve?_ If there's no clear answer, the request doesn't go in.

![If you put feature requests in the tree, there's no way to define an experiment that validates them. If you put user problems, each one opens up solutions and can be tested.](assets/graficos/en/solicitud-o-problema.svg)

> Taking feature requests straight to Design / Engineering without going through this process is a **red flag**.

### Level 3: Solutions

They're the possible ways to solve each opportunity. This is where features, flow changes and UX improvements show up.

**Rules for this level:**

1. **Every opportunity needs at least 2 proposed solutions** before you choose one. That way the team doesn't marry the first idea.
2. **Ideas can come from anyone:** Data and Analytics, Customer Success, Engineering and even users themselves can propose them. Anyone can propose, but not everything gets built.
3. **A solution that doesn't map to any opportunity doesn't go into the tree.** If it can't be connected to a real user problem that in turn connects to the outcome, it's a request in disguise.

_Example of solutions for the opportunity "The manager can't quickly spot the most critical overdue accounts":_

- _Add a "Top 10 overdue payments" view, sorted by amount, to the fee collection report._
- _Send an automatic weekly notification with a summary of the critical overdue accounts._
- _Add a "more than 30/60/90 days overdue" filter to the vendor list._

### Level 4: Experiments

They're the smallest tests that tell you if a solution solves the opportunity before you build all of it.

**Rules for this level:**

1. **One experiment per solution at a time.** If you test two solutions at once with the same group of users, you can't tell which one caused the result. You test one, evaluate it, and if it fails you refine it or move on to the next solution in the tree.
2. **If the experiment fails, there are two paths:** refine the solution and test again, or drop it and test the next solution in the tree.
3. Experiments can be: prototypes, user interviews, A/B tests, a limited release to one segment, or a manual test before you automate.

## The tree changes during the quarter

The session starts with the outcome PM defined, maps the first opportunities and proposes candidate solutions. After that, the tree gets updated as new evidence comes in:

- An interview with a user can add a sub-opportunity we hadn't seen.
- A failed experiment can make a solution disappear from the tree.
- A change in the business context can mean adding a new opportunity.

It lives in the quarter's Opportunity Mapping task, in the project management tool. The whole team can see it and only PM changes it.

## Who takes part in the session?

| Role | Participation | What they bring |
| --- | --- | --- |
| PM | Final decision-maker, facilitates the session | Brings the defined outcome, filters opportunities, decides the fork for each initiative |
| Leadership | Co-decision-maker (while PM builds up full autonomy) | Company vision, high-level business priorities |
| Data and Analytics | Active participant in opportunities and solutions | Retention and funnel data, activation metrics |
| PD | Active participant in opportunities and solutions | Experience problems spotted in real use, pending design debt |
| Customer Success | Active participant in opportunities | Customer frictions with direct evidence: cases, volume and accounts affected |
| EM | Active participant in solutions | Technical capacity for the quarter, critical technical debt, feasibility of solutions |

> **A note on Customer Success:** Customer Success presents the customers' frictions in the session. Data and Analytics consolidates those inputs first. What they bring goes into the tree like everything else, with a causal hypothesis and evidence: a customer's request isn't an opportunity in itself.

## When is it done?

- **Main session:** During the second cooldown week of the previous quarter, 1 to 2 days of work.
- **Checkpoint:** A quick 1 to 2 hour review at the start of the third monthly cycle, to check that the bets are still valid or adjust if the context changed.

## What information do you bring to the session?

Each participant prepares their input before the session:

| Role | What they prepare |
| --- | --- |
| PM | Proposed outcome for the quarter, status of the North Star Metric, OKRs, relevant market context and the list of what reached its review date |
| Data and Analytics | Funnel and retention data, activation metrics for the features from the previous quarter |
| Customer Success | The customers' top 5 frictions with evidence (cases, volume, accounts affected), prepared together with Data and Analytics |
| PD | Experience problems spotted in real use, pending design debt with an impact on users |
| EM | Engineering capacity available in the quarter, how much of it goes into maintaining what already exists, critical technical debt, known technical limitations |

An agent can gather almost all of this: group the quarter's tickets, bring the data and point out where it contradicts itself. Everyone reviews their own part before bringing it, because in the session they'll be defending it with their name on it.

## How to build the tree · step by step

![Before the session, PM defines the outcome with Leadership and each role prepares its opportunities with evidence. In the session, PM presents the outcome, the team maps opportunities, PM prioritizes them, the team proposes solutions and PM defines the fork. What comes out: the tree, the list of initiatives and a summary for the whole team.](assets/graficos/en/pasos-de-la-sesion.svg)

### Before you add, what gets retired

The session starts with what's already in production and reached its review date. PM says what stays, what gets adjusted and what gets retired. What gets retired frees up capacity for what's coming.

### Step 1: PM presents the outcome

PM presents the outcome for the quarter, already written. The team can ask about anything that isn't clear, but PM and Leadership already made the decision before the session.

### Step 2: The team maps opportunities (from the bottom up)

Each participant shares the user frictions and needs they've prepared. They go into the tree unfiltered; there'll be time to narrow it down. If a problem is too broad, this is where it's split into sub-opportunities.

**Entry criterion for an opportunity:** it has to have at least one source of evidence behind it (support ticket, analytics data, user interview, documented observation). An AI's answer isn't one of them. Hunches with no evidence go to the discovery backlog, not to the quarter's tree.

### Step 3: PM prioritizes the opportunities

Not all of them make it into the quarter. PM prioritizes them by how much they can move the outcome and how much evidence they have. The ones that don't make it stay in the tree as nodes with no solution assigned. They aren't committed work: they're evaluated again in the next Opportunity Mapping, where they can move up, keep waiting or get dropped, depending on the new outcome.

### Step 4: The team proposes solutions

For each prioritized opportunity, the team proposes at least 2 candidate solutions. Ideas can come from anyone in the room. Solutions that don't connect to any opportunity in the tree get dropped, no matter who proposes them.

### Step 5: PM defines the fork

For each candidate solution, PM defines the track and the route with two questions: how much we know and what happens if we're wrong.

![A matrix with two axes: how much we know and how much it costs to be wrong. With high uncertainty, if it's easy to fix you ship to learn, and if it's costly it goes to full discovery. With low uncertainty, if it's easy to fix it goes direct, and if it's costly it takes a light D2. What doesn't say what it's for or has no evidence doesn't go in.](assets/graficos/en/rutas.svg)

| Level of uncertainty | Track | If it's easy to fix | If being wrong is costly |
| --- | --- | --- | --- |
| High: we don't really know if the solution will solve the opportunity | Discovery track | Ship to learn: a small version, a small group, a threshold and an end date | Full discovery: experiments before building for production |
| Low: there's enough evidence that the solution works | Delivery track | Direct: it doesn't wait for this session | Light D2: RFC and Design Spec approved in the kick-off |

Each route is explained in [The Fork](#/desarrollo/la-bifurcacion-discovery-vs-delivery).

This decision is recorded in each initiative's [Initiative Spec](#/desarrollo/el-initiative-spec), and it can change. If significant uncertainty shows up while you're building, the initiative can go back to discovery.

## What comes out of the session

At the close of Opportunity Mapping, the team has:

1. **The quarter's Opportunity Solution Tree:** with the outcome defined, the opportunities prioritized, the candidate solutions and the fork for each one.
2. **The list of initiatives for the quarter:** name, opportunity it solves, entry track and starting phase.
3. **A message to the whole team:** everyone involved, even if they weren't in the session, gets a summary of the quarter's bets and the reason for each one. If the team doesn't understand where it's headed, the system doesn't work.

## Rules of the process

- PM defines the outcome for the quarter before the session. It isn't debated in the meeting.
- Changing the outcome or a bet halfway through the quarter requires an explicit justification and PM's approval.
- An initiative can also come in halfway through the quarter, if whoever makes the call on priority says yes. That yes says what stops in the meantime, and the initiative gets added to the tree.
- The tree is built from the bottom up in the session: everyone brings frictions, PM sorts them toward the outcome.
- An idea without evidence isn't an opportunity. It goes to the discovery backlog.

### What happens with unfinished initiatives from the previous quarter?

It depends on the phase they're in:

| Phase at the end of the quarter | What happens? |
| --- | --- |
| D1 or D2 (still in discovery) | It's re-evaluated in the new quarter's Opportunity Mapping. It can continue, pause or get dropped, depending on the new outcome. It doesn't continue automatically. |
| D3 or D4 (already being built) | It continues automatically in the new Sprint. Its PRD, RFC and Design Spec are approved, so there's no need to re-evaluate it. |
| D5 (measuring) | The measuring goes on. The change of quarter doesn't interrupt it. |
| An open experiment (Ship to learn) | It closes on the date that was written when it opened. It doesn't renew itself. |

> **General rule:** Only initiatives in discovery are re-evaluated in Opportunity Mapping. The ones already being built stay on course.

### How do you use the RICE score to prioritize?

It helps when several initiatives compete for the same track. The tree says what should exist, and RICE helps you decide what goes first.

**Formula:** `Score = (Reach × Impact × Confidence) ÷ Effort`

| Variable | What it measures | Scale |
| --- | --- | --- |
| Reach | How many active accounts does it affect directly? | 1 to 10 (1 = fewer than 50 accounts, 10 = more than 1,000 accounts) |
| Impact | How much does it move the North Star Metric? | 1 to 10 (1 = an internal improvement with no impact on the NSM, 10 = it brings in or retains accounts directly) |
| Confidence | How sure are we of that estimate? | 0.5 = a hunch with no evidence; 1.0 = some data or feedback; 2.0 = an experiment or quantitative data |
| Effort | How much of your people's time does it ask for, from the first decision to maintaining it for a quarter? | 1 = up to a day<br>2 = a week<br>3 = two weeks<br>4 = a month<br>5 = more than a month |

**Effort counts people's hours.** With agents, building can take an afternoon, and the initiative still asks you to decide, review, explain it to people, give support and fix what breaks. That's what you run out of. The hours an agent works don't count.

**Example in use:**

| Initiative | Reach | Impact | Confidence | Effort | Score | Connection to the outcome |
| --- | --- | --- | --- | --- | --- | --- |
| View of critical overdue accounts in the fee collection report | 8 | 6 | 1.0 | 1 | 48 | High: it directly supports the manager's trust in their fee collection data |
| New color palette for the dashboard | 10 | 1 | 0.5 | 2 | 2.5 | None: it doesn't go in the plan |
| Automatic notification for overdue payments | 7 | 5 | 1.0 | 2 | 17.5 | Medium: it can support adoption of the fee collection module |

Here the view of overdue accounts goes first: it affects a lot of accounts, asks little of the team's time and connects directly to the outcome.

> **Rule:** the RICE score helps, but it doesn't decide. PM reads it with the strategic context of the quarter and makes the final decision. An initiative with Impact = 1 should be questioned before it goes in the plan.

## References

- Opportunity Solution Tree (Teresa Torres)
- RICE method (Intercom)

## Example · Q2 2026

This is what a team's tree would look like in a hypothetical quarter.

![Example of a tree for Q2 2026: one activation outcome, three opportunities, their sub-opportunities, six solutions split between discovery and delivery, and three experiments with their goal.](assets/graficos/en/ejemplo-del-arbol.svg)

**Outcome:**
_Increase the percentage of new managers who complete the initial setup and generate their first fee collection report within the first 14 days of activation, from 40% to 60%, by the end of Q2 2026._

> **Causal hypothesis for the outcome:** We believe that managers who complete early activation and reach their first aha moment have higher 90-day retention. If we increase the percentage of managers who complete this cycle, the number of accounts that stay active will go up. That contributes to the NSM and can be attributed directly to Product's work.

---

**Opportunity · Incomplete activation:**
New managers can't complete their initial setup without outside help, and they give up before they reach their first aha moment.

> **Causal hypothesis:** 45% of new managers drop off at the structure setup step (analytics, Q1 2026). That drop-off keeps them from reaching the aha moment, which directly lowers the outcome for the quarter.

- Sub-opportunity "unclear steps": They don't understand which steps they need to complete to have the platform ready.
- Sub-opportunity "stuck on the structure": They get stuck when they try to set up their market's structure (areas, aisles, stalls) for the first time.

Candidate solutions for the "unclear steps" Sub-opportunity:

- A) A getting-started checklist, visible on the dashboard with progress per step. → **Delivery** (low uncertainty, we already have evidence that this works on other SaaS platforms)
- B) An interactive step-by-step guide that starts automatically when the account is created. → **Discovery.** Experiment hypothesis: "We believe that new managers drop off at the structure setup step **because the current flow doesn't tell them what to do or why it matters to complete it** (evidence: 45% drop-off at that step, Q1 2026). If we turn on an interactive guide at the first login that walks them through it step by step, the percentage who complete that step will go up, and that will directly move the outcome for the quarter. We'll know it works when at least 70% of the managers who see the guide complete that step in their first session (vs. 55% today)."

---

**Opportunity · Distrust in the data:**
Active managers don't trust the data in their fee collection report because they don't understand how it's calculated.

> **Causal hypothesis:** Distrust in the data → the manager doesn't use the report as a management tool → they see less value → the risk of churn goes up → it threatens the retention of active accounts in the NSM.

- Sub-opportunity "pending vs. overdue": They don't understand the difference between a pending balance and an overdue balance.
- Sub-opportunity "the chart misleads": The history chart shows data that looks right but isn't.

Candidate solutions for the "pending vs. overdue" Sub-opportunity:

- A) Tooltips on every field in the report. → **Delivery** (clear solution, low effort)
- B) An expandable "How is this calculated?" section in the report. → **Delivery** (clear solution, low effort)

---

**Opportunity · Low module adoption:**
Managers with more than 6 months on the platform don't use modules that could save them time, because they don't know they exist or don't know how to use them.

> **Causal hypothesis:** Low module adoption → the manager doesn't experience the full value of the platform → higher risk of churn in mature accounts → negative impact on the retention of active accounts.

Candidate solutions:

- A) A reactivation campaign segmented by unused modules. → **Discovery.** Experiment hypothesis: "We believe that notifying managers about the modules most relevant to their profile will increase exploration. We'll know it works when at least 30% of the managers we contact open the module we told them about within the following week."
- B) Feature callouts on the dashboard for users with low adoption of key modules. → **Discovery.** Experiment hypothesis: "We believe that visually highlighting unused modules on the dashboard for managers with more than 6 months will increase exploration. We'll know it works when at least 25% of the managers who see the callout click on it in the first 7 days."

---

_This is a made-up example. Your quarter's tree gets built in the session, with your team's data._
