# Fundamentals

*Section of [Evidence Engine](#/evidencia)*

## What user research is

User research is understanding how a specific user uses a specific solution in a specific context. It's applied research: you do it for a concrete decision.

That decision lives in the **Initiative Spec** of the [Development Framework](#/desarrollo). Every study exists to lower the risk of something the team already has on the table: entering discovery, moving into design, committing delivery Sprints or going back to the problem space.

The templates it uses are in [Resources](#/recursos): [Research Plan](#/plantillas/plan-de-investigacion), [Research Brief](#/plantillas/research-brief), [Analysis Strategy](#/plantillas/estrategia-de-analisis) and [Findings Report](#/plantillas/reporte-de-hallazgos).

Research done well produces three things, in this order:

- **Data:** quotes, observations, tickets, metrics. It isn't information yet.
- **Findings:** patterns that repeat across N≥3 independent sources.
- **Insights:** an interpretation that lets you decide to build, pivot or not build.

The most important rule of the Evidence Engine is the **no-skip rule**: you have to be able to trace every insight back down to the raw data behind it. Skipping a level is the most common mistake, and the most expensive one.

## Why it matters to the Development Framework

The [Development Framework](#/desarrollo) assumes that decisions are made with evidence. Someone has to produce it, process it and share it in time for it to count.

In many teams that responsibility is scattered and nobody names it. Customer Success touches it with tickets, Data and Analytics with metrics, Product and Design with tests, and leadership with decisions. Without a shared framework, each area generates evidence the others don't use, and in the end you decide by gut or by the loudest voice in the room. The Evidence Engine brings that work together and gives it a name.

## A mental framework: double diamond and layers

![Two diamonds. The problem diamond is about building the right thing, with generative methods. The solution diamond is about building the thing right, with evaluative methods. Below, the five layers of design: strategy, scope, structure, content and visual.](assets/graficos/en/doble-diamante.svg)

Research lives in two spaces:

- **Problem space:** *build the right thing.* Generative methods go here: interviews, ethnography, ticket analysis. They give you new information about who the user is, what they're trying to do and what friction they run into.
- **Solution space:** *build the thing right.* Evaluative methods go here: concept tests, usability tests, A/B tests. They confirm or reject whether a specific solution solves the problem.

Design decisions are built in layers (JJ Garrett's model): Strategy → Scope → Structure → Content → Visual. The lower ones hold up the upper ones, and research feeds them all.

## Core vocabulary

The Evidence Engine uses the vocabulary from Adrián Solca's workbook. These terms come up in the sections that follow:

- **Planning · Execution · Communication:** the three stages of any research. Every discovery initiative follows this order.
- **Data · Findings · Insights:** the analysis pyramid.
- **Generative vs. evaluative:** whether the study produces new information or validates what you already have.
- **Descriptive vs. analytical:** whether the data is qualitative and not representative, or quantitative and representative.
- **Methodology vs. method:** the methodology is the reasoning behind each study, flexible and unique. Methods are fixed recipes (interview, concept test, A/B test).

## Guiding principle: just enough research

The engine aims for **enough information to decide, without a false sense of security or a false expectation of certainty**. In practice:

- When you're in a hurry (two-week sprints, decisions that can't wait), evaluative research almost always wins. You make a prototype, put it in the user's hands and measure. It's faster and cheaper than a deep exploration, and for most initiatives it's enough to validate.
- Generative research is saved for big bets with a lot of uncertainty: new features, new approaches to the product, adjacent markets. You don't need it to optimize or improve something.
- A prototype costs very little now. Before you make one, write down what you want to learn from it.
- If a mistake is easy to fix, opening a small version to a small group is research too. That's the [Ship to learn](#/desarrollo/la-bifurcacion-discovery-vs-delivery) route, and it has a threshold and an end date like any other study.
- Before you ask how much research to do, ask which research feeds this decision.

Because of this principle, research is assigned per initiative, and the engine is a layer of the system that cuts across every department.

## What the Evidence Engine is not

- **It doesn't add a process on top of the [Development Framework](#/desarrollo).** It spells out what the Development Framework already takes for granted.
- **It doesn't belong to a single area.** Product Design facilitates it: they run the qualitative studies, organize the information and turn data into insights. The other areas bring evidence.
- **It doesn't decide.** Research gives each bet a verdict (PASS / AMBIGUOUS / FAIL) and the whole set a color (Green / Amber / Red). The team discusses the build / pivot / no build decision when the report is presented, and PM signs it.

## What an AI generates isn't evidence

An agent helps you find evidence, sort it and cross-check it. When you ask it what your user thinks, it answers with what it already had from somewhere else. Your user wasn't there.

| This is fine | This doesn't count as a source |
| --- | --- |
| Transcribing and tagging what people said | Asking the AI what a manager would say |
| Finding similar tickets and counting them | A survey answered by made-up users |
| Looking for which finding contradicts another | A market report without sources you can open |
| Pointing out which bet ended up with no data | Two answers from the same model that agree |

**Synthetic users** (an AI that acts as your user) are good for rehearsing a script or catching badly written questions before the first session. They never count toward N≥3. In a 2026 study with 12 first-click tests and 3,431 people, the model's clicks were significantly different from people's in 53% of the tasks ([Kuric, Demcak and Krajcovic](https://arxiv.org/abs/2605.18302), preprint).

**Interviews run by an AI** get reported as what they are: a survey with open questions. They give you volume, and they don't replace the sessions where someone from the team was listening.
