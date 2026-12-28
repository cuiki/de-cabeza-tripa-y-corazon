# Available methods

*Section of [Evidence Engine](#/evidencia)*

## Decision matrix: how to choose a method

This matrix starts from the kind of uncertainty the study has. Each row gives you a primary method and others to triangulate with.

| Type of uncertainty | Question it answers | Primary method | Triangulation method | Expected deliverable |
| --- | --- | --- | --- | --- |
| Problem (problem space) | Does the problem exist? How does it show up? | In-depth interviews · Ethnography · Analysis of Customer Success tickets | Surveys to your base · Funnel analytics | Mental models · friction points · jobs to be done (JTBD) |
| Desirability (solution space) | Does the solution solve the problem? Does it resonate? | Moderated concept test with a prototype | Unmoderated preference test · Survey to your base | Verdict per bet · emotional valence · vocabulary |
| Usability (solution space) | Can people operate the solution? | Unmoderated usability test · Moderated, with think-aloud | Tree testing · A/B test on the flow | Success rate · time on task · errors |
| Adoption / intent | Will people really use it? | Fake door / smoke test | Usage intent survey · cohort tracking | Activation rate · demand signal |
| Information architecture | Does the structure match the mental model? | Card sorting · tree testing | Exploratory interviews | Validated taxonomy · spontaneous vocabulary |
| Optimization (delivery) | Which variant converts better? | A/B test in production | Cohort analytics · post-use survey | Winning variant, with magnitude and significance |

If the initiative touches more than one row, start with the dominant one. For big bets with a lot of uncertainty, combine two (for example, Problem and Desirability).

## Catalog of methods

The methods go from generative to evaluative. For each one, you'll find when it applies, what information it gives you and what it doesn't, the sample size and the setup.

<!-- tarjetas -->

### In-depth interview

![](assets/portadas/metodo-entrevista.svg)

*Qualitative · Generative · Descriptive*

A conversation with structure, but open, to understand behaviors, motivations, context of use and mental models. It's the most versatile method and the easiest one to do badly.

| Field | Detail |
| --- | --- |
| When it applies | When we don't know enough about the problem, the context or the user. It's almost always the first piece of research in a new initiative. |
| What it gives you | Mental models, jobs to be done (JTBD), friction points, the words the user uses, current alternatives, context of use. |
| What it DOESN'T give you | What people do, which can be different from what they say they do. For that, ethnography or tests. It doesn't give you quantitative data either. |
| Sample | 5 to 8 per segment. Saturation between the sixth and the eighth. |
| Setup | Moderated by definition. Zoom works; in person is better when the context matters. |

### Ethnography

![](assets/portadas/metodo-etnografia.svg)

*Qualitative · Generative · Descriptive*

Watching the user in their real context. The researcher tags along without stepping in.

| Field | Detail |
| --- | --- |
| When it applies | When the physical or social context of use matters and you can't recreate it in a moderated session. |
| What it gives you | Real behavior, without the bias of a controlled environment. Descriptive information about the context. |
| What it DOESN'T give you | You can't quantify with it. It doesn't reveal inner motivations (for that, an interview alongside). |
| Sample | 4 to 6 sessions are usually enough to spot patterns in the context. |
| Setup | In person if possible. Remote with a screen recording only captures the digital context. |

### Concept test

![](assets/portadas/metodo-concepto.svg)

*Qualitative · Evaluative · Descriptive*

You show the user a prototype or an artifact that gets an idea across, and you measure desirability and comprehension before you build. It's the main method of the discovery track.

| Field | Detail |
| --- | --- |
| When it applies | Before you commit delivery Sprints to a solution. When there are design bets that need validation before they move on to the Design Spec. |
| What it gives you | How desirable the idea is, the mental model the user reads it with, potential barriers, spontaneous vocabulary, emotional valence (positive/negative/neutral) for each bet. |
| What it DOESN'T give you | Usability or performance: that's what the usability test is for, once the UI is ready. Nor real intent to use: for that, a fake door. |
| Sample | 5 to 8 participants, with the customer/prospect mix from the Plan. |
| Setup | Moderated, on Zoom. Prototype loaded in the right tool. Silent observer required. |

The structure of the session (script, scripted scenarios, prompts) is in the [Research Brief](#/plantillas/research-brief).

### Usability test

![](assets/portadas/metodo-usabilidad.svg)

*Quantitative · Evaluative · Analytical or descriptive (depending on the setup)*

The user works with a solution that's already built, or very far along, and you watch what they do.

| Field | Detail |
| --- | --- |
| When it applies | After the concept passed. Before you commit to a production release. Typically with the final UI. |
| What it gives you | Metrics: time on task, success rate, errors, clicks, drop-off. What the user does when they try to complete a flow. |
| What it DOESN'T give you | It doesn't tell you why it fails (for that, a moderated session with think-aloud). It doesn't measure desirability: someone can complete the task without wanting to use the product. |
| Sample | Moderated: 5 to 8. Unmoderated: 15 to 30 at least. |
| Setup | Unmoderated is the typical case. Moderated when the flow is complex or new. |

### Preference test

![](assets/portadas/metodo-preferencia.svg)

*Qualitative or quantitative · Evaluative · Descriptive*

You show the user two or more design alternatives and measure which one they prefer and why. It's useful when the team is split between two approaches and both sides have valid reasons.

| Field | Detail |
| --- | --- |
| When it applies | When there are 2 or 3 candidate approaches and the internal decision is stuck. With 5 variants, the user freezes. |
| What it gives you | Preference (which one) and reason (why). Unmoderated, with N≥30, it gives you a quantitative signal of proportion. |
| What it DOESN'T give you | It doesn't replace a usability test. People can like the look of an option that's less usable. Preferring something and using it well are two different things. |
| Sample | Unmoderated: 15 to 30. Moderated: 5 to 8. |
| Setup | Unmoderated (forced choice + open reason) is the typical case. |

### Card sorting and tree testing

![](assets/portadas/metodo-card-sorting.svg)

*Qualitative or quantitative · Generative or evaluative · Analytical*

Card sorting: the user groups cards (typically feature names) into categories. Tree testing: the user navigates a structure to find something. Both test whether the information architecture matches the mental model.

| Field | Detail |
| --- | --- |
| When it applies | When you're redesigning navigation, taxonomy or information architecture. Before you invest in UI. |
| What it gives you | How the user groups concepts, what names they use, where they look for things, what they expect to find where. |
| What it DOESN'T give you | It only tests the structure. It doesn't tell you if the visual design works. |
| Sample | Qualitative card sorting: 6 to 10. Tree testing: 30+ ideally, 15+ is acceptable. |
| Setup | Moderated or unmoderated for qualitative card sorting. |

### Surveys

![](assets/portadas/metodo-encuestas.svg)

*Quantitative · Generative or evaluative · Analytical*

Structured questionnaires for a large sample. They're good for measuring intent to use, satisfaction and how often people do something, and for triangulating qualitative findings.

| Field | Detail |
| --- | --- |
| When it applies | When you already have specific hypotheses you want to quantify. To explore, interviews. |
| What it gives you | Distributions, proportions, simple correlations, NPS / CSAT, intent to use. |
| What it DOESN'T give you | The why. Surveys measure the what. |
| Sample | At least 50 for a weak signal; 100+ for reasonable confidence; 300+ to be representative. |
| Setup | Unmoderated (survey tool). |

### A/B test

![](assets/portadas/metodo-ab.svg)

*Quantitative · Evaluative · Analytical*

Two versions of the same thing (a button, some copy, a layout) go live side by side and you measure which one converts better.

| Field | Detail |
| --- | --- |
| When it applies | When there's a contained change with a clear conversion metric and you need to decide between two options. To validate big ideas, a concept test. |
| What it gives you | Which variant wins on the metric you're measuring, with magnitude and significance. |
| What it DOESN'T give you | It doesn't tell you why it wins. It doesn't work for full flows or whole screens (you can't measure the exercise as a whole). |
| Sample | Enough traffic to reach significance; it depends on the baseline. |
| Setup | Unmoderated, in production. The user never knows they're in a test. |

### Fake door / smoke test

![](assets/portadas/metodo-fake-door.svg)

*Quantitative · Evaluative · Analytical*

You publish an entry point (a button, a page, an ad) for a feature that doesn't exist yet. You measure how many users activate it.

| Field | Detail |
| --- | --- |
| When it applies | To measure real intent to use, as opposed to declared intent, before you build. It's the only honest way to measure if people will use something. |
| What it gives you | Click rate or activation rate. Demand signal. |
| What it DOESN'T give you | Why they clicked, or what they expected to find. For that, a follow-up survey or an interview. |
| Sample | Enough traffic to get a signal you can interpret. |
| Setup | Unmoderated, in production. It needs a clear protocol for what users see when they click (a "coming soon" page + the option to stay in the loop). |

<!-- /tarjetas -->
