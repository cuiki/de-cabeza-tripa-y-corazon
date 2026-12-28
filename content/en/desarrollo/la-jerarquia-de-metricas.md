# The metrics hierarchy

*Section of [Development Framework](#/desarrollo)*

The hierarchy goes from the NSM to the outcome, and from the outcome to the Opportunity. The whole team has to understand it before working with the [Opportunity Solution Tree](#/plantillas/opportunity-solution-tree). Otherwise, *outcomes* get confused with the *NSM*, and *Opportunities* with *outcomes*.

There are three levels:

| Level | What it measures | Who defines it | How often you review it |
| --- | --- | --- | --- |
| North Star Metric (NSM) | The company's main business result | Leadership + PM. No area can redefine it | Monthly / quarterly |
| Outcome for the quarter | A specific user behavior that Product can move directly and that contributes to the NSM | The product trio (PM, PD, EM) with Data and Analytics | Quarterly, with a checkpoint at the third cycle |
| Opportunity | A concrete user problem that moves the outcome if you solve it | Any area that brings evidence; the PM prioritizes | It gets updated during the quarter |

![Three levels: the North Star Metric, which measures the business result; below it, the outcome for the quarter, which is a user behavior; and below that, the opportunities, which are user problems.](assets/graficos/en/jerarquia-de-metricas.svg)

## The North Star Metric (NSM)

The NSM of a B2B2C platform can be the **number of active accounts**. In a product that connects market managers with their vendors, that would be the managers who use the platform regularly and deliver value to their community of vendors.

It's a **lagging indicator**: it confirms the accumulated result of the whole funnel, which works like this:

| Stage | What happens | Main actor |
| --- | --- | --- |
| TOFU · Awareness | A manager discovers the product, usually because another manager recommended it or through a direct search | The current manager (word of mouth) + the product as proof of value |
| MOFU · Consideration | The manager looks at whether the platform solves their management problem | The product. The value proposition has to make sense on its own |
| BOFU · Activation | The manager completes their initial setup and generates their first report | The product. The real conversion is in the onboarding and the aha moment |
| Retention | The manager keeps using the platform because it keeps giving them value | The product + Customer Success when there's active friction |
| Expansion | The manager brings in more markets, uses more modules or recommends it to others | The product. Whoever uses it in depth recommends it |
| Prevention | Accounts at risk don't end up churning | Customer Success, coordinated with the product |

In a Product-Led model, **the product is the main engine of acquisition, activation, retention and expansion**. The other areas amplify what the product generates.

> **Leadership and PM** define the NSM at the start of each year. No area can move it alone, or redefine it without their authorization.

## The outcome for the quarter

The outcome is the **leading indicator** that the Product team commits to moving each quarter. It's an observable, measurable change in user behavior that the product can cause directly.

A leading indicator predicts the result. A lagging one confirms it after the fact.

![A timeline with three points. The opportunity is what you solve. The outcome tells you early. The NSM confirms it later. Each one has its example.](assets/graficos/en/antes-y-despues.svg)

**An example of the chain:**

- **NSM (lagging):** number of active accounts. Confirms if the business grew.
- **Outcome (leading):** % of new managers who complete activation in the first 14 days. Predicts if there will be more active accounts.
- **Opportunity:** a new manager doesn't understand which steps they're missing to have the platform ready. If you solve it, more managers complete activation.

## What happens without it

Without this hierarchy, three problems show up:

1. **Nobody knows whose result it is.** If the outcome for the quarter is the NSM, Product can't show its impact, because many things move the NSM.
2. **You prioritize without direction.** Without a clear outcome, you can justify any initiative. A [RICE score](#/guias/rice) without an outcome to refer to optimizes reach and effort, and leaves out strategic impact.
3. **Opportunities float around loose.** Without the causal chain, the team can solve real problems that don't move anything that quarter.
