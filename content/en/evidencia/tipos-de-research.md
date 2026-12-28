# Types of research

*Section of [Evidence Engine](#/evidencia)*

## Generative vs. evaluative

| Generative | Evaluative |
| --- | --- |
| Produces new information. | Confirms or rejects information you already have. |
| Lives in the problem space. | Lives in the solution space. |
| Asks which problem is worth solving. | Asks if this solution solves the problem. |
| Typical methods: interviews, ethnography, ticket analysis. | Typical methods: concept test, usability test, A/B test, survey. |

![The question "What do I need to know?" opens two paths. The generative one lives in the problem space and asks what's worth solving. The evaluative one lives in the solution space and asks if this solution works.](assets/graficos/en/tipos-de-research.svg)

In a product that changes all the time, evaluative research carries most of the work. Bets get validated with prototypes or with incremental changes in production. You use generative research when there's a big bet with a lot of uncertainty: a new module, a wider scope or a hypothesis about an adjacent market.

## Descriptive vs. analytical

| Descriptive | Analytical |
| --- | --- |
| How someone does something. | How many people do it. |
| Qualitative. | Quantitative. |
| Isn't statistically representative. | Is representative (with a large enough sample). |
| Gives you context, mental models, vocabulary. | Gives you distributions, proportions, magnitudes. |
| Methods: interviews, ethnography, moderated concept tests, qualitative card sorting. | Methods: surveys, A/B tests, analytics, fake doors, unmoderated tree testing. |

![A matrix with both axes. Generative and descriptive: exploratory interview. Evaluative and descriptive: moderated concept test. Generative and analytical: open survey to a large base. Evaluative and analytical: A/B test.](assets/graficos/en/ejes-de-research.svg)

The two axes cross. A method can be **generative and descriptive** (an exploratory interview), **generative and analytical** (an open survey to a large base, to spot new patterns), **evaluative and descriptive** (a moderated concept test) or **evaluative and analytical** (an A/B test).

## The information matrix

Another way to sort methods is by the kind of data they give you:

| | What people say (attitudinal) | What people do (behavioral) |
| --- | --- | --- |
| Listen to opinions | Interviews, focus groups, forms, concept tests | Doesn't apply |
| Watch actions | Doesn't apply | Usability tests, ethnography, eye tracking |
| Measure attitudes | Surveys, NPS, CSAT | Doesn't apply |
| Measure actions | Doesn't apply | Analytics, A/B tests, tree testing |

It's easy to slip into treating what people say as evidence of what they do. To find out if someone will use a feature, put it in front of them and watch what they do. Asking if they'd use it won't tell you.

## Sources of information: a hierarchy of quality

![A ruler that measures how far each source is from the person who uses the product. Primary: you hear and see them yourself. Secondary: someone who deals with them tells you. Tertiary: you read it in a report. Quality drops with distance.](assets/graficos/en/que-tan-cerca.svg)

| Type of source | Quality | When to use it |
| --- | --- | --- |
| Primary research: the user in their context or in a moderated session. | Highest. | By default, to validate hypotheses. |
| Secondary research: people who deal with the user (Customer Success) or who picture the user (executives, Legal). | Medium. It comes with corporate bias. | As a complement, never as a substitute. |
| Tertiary research: industry reports, public market benchmarks. | Low for product decisions, high for market context. | Context. It doesn't validate anything. |

## How to choose the right type

Four questions, in order:

1. **Am I in the problem space or the solution space?** → Tells you if it's generative or evaluative.
2. **Do I need to understand how, or how much?** → Tells you if it's descriptive or analytical.
3. **Do I need to know what they say or what they do?** → Places you in the information matrix.
4. **Can I reach the primary user, or only secondary sources?** → Places you in the hierarchy of quality.

You choose the method at the end, once you've answered all four. Saying *"let's do interviews"* before you know what you want to find out is one of the most common anti-patterns.
