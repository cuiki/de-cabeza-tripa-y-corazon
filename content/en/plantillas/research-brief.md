# Research Brief

*A research template (practice from the [Evidence Engine](#/evidencia)) · phases D1 to D3*

It's the working attachment to the [Research Plan](#/plantillas/plan-de-investigacion): hypotheses, observables, script and scenarios. You make one for each test, and PD writes it.

<!-- plantilla -->

## [Name of the test]

| Field | Value |
| --- | --- |
| Test | [Type · e.g.: Moderated concept test of feature X] |
| Question | [The question for this test, taken from the Plan] |
| Hypothesis | [The specific hypothesis for this test] |
| Participants | [N · customer/prospect mix · base profile] |
| Format | [Moderated · video call / unmoderated · testing tool / etc. · length] |
| Facilitator | [Name] |
| Observer | [Name · sessions they cover] |
| Bets it covers | [Codes: A1, A2, ... A#] |
| Deliverable | Tagged notes · Evidence repository · Findings report |
| Attached to | [Initiative Spec](#/desarrollo/el-initiative-spec) D[#] · [Subpage] |
| Version | [v1.0 · Draft / v1.0 · Ready] |

> **How to use it.** The facilitator prints it or keeps it on screen during each session. The most important part is the session script, with its scenarios; the rest is context. You don't read it out word for word: it's the safety net for when you get stuck.

### Quick context

This Research Brief is an attachment to the [Research Plan](#/plantillas/plan-de-investigacion) · {initiative}. If you've already read the Plan, here's what you need on hand during the session.

#### The hypothesis for the test

> **Main hypothesis:** If [condition / stimulus of the test], then [expected effect on the participant], resulting in [an observable result that validates the hypothesis].

The hypothesis is split into the bets in the Plan. Each scenario in the script activates one or more.

#### What we're not testing

Remind the participant, and whoever facilitates, what's left out:

- [Visual design / detailed UI]
- [Performance, speed, microinteractions]
- [Features for other roles]
- [Something else that's explicitly out]

That way nobody reads too much into the findings.

### Session logistics

| Item | Details |
| --- | --- |
| Length | [60 to 75 min / 30 min / etc.] |
| Platform | [Video call / unmoderated testing tool] |
| Recording | [Audio + screen] |
| Consent | [Link to the doc] |
| Prototype | [URL + backup URL] |
| Notes template | [Link to Sheets / to the template] |

### Recruiting for this test

Quotas specific to this test (they have to be consistent with the Plan):

| Type | Target N | Notes |
| --- | --- | --- |
| Active customers | [N] | [Specific criteria] |
| Prospects | [N] | [Specific criteria] |
| Other profiles | [N] | [...] |

#### Exclusion criteria

- [Who shouldn't take part, and why]

#### Handling no-shows

[Policy: e.g., "Pay the incentive for making themselves available. Take them off future studies if they ask."]

### Observables per bet

They're what the facilitator and the observer have to be able to see in the session to validate or invalidate each bet. A bet without observables can't be measured.

You tag these observables in the notes template using the codes A1 to A#.

| Code | Observables to look for |
| --- | --- |
| A1 · [Name] | · [A concrete, observable action/behavior]?<br>· [A specific thing you hope or don't want to hear them say]?<br>· [Another signal]? |
| A2 · [Name] | · [...]<br>· [...] |
| ... |  |

### Session script

The session has four blocks. **Total time: [60 to 75 min].** The facilitator learns the prompts and adapts them to each participant.

#### Block 1 · Warm-up ([5 to 8] min)

**Purpose:** Break the ice, consent to record, the participant's day-to-day context. Without touching the prototype.
**Base prompts:**
- _"Before we start, is it okay if I record this session so I can take notes? The recording is for the product team's internal use."_
- _"Tell me briefly: [question about their day-to-day context]"_
- _"How do you do it today?"_

#### Block 2 · Open exploration ([15 to 18] min)

**Purpose:** Thinking aloud, with no tasks. It captures the mental model and the first reaction to the concept. No guiding.
**Heads-up at the start:**
> _"What you're about to see is a prototype that's still being built, made quickly to test the idea. It's going to have visual inconsistencies and things that look odd, and that's fine. What I'm interested in is what you think of the concept: how you imagine yourself using it, what you'd want it to have, what confuses you. Don't worry about the visual design, that comes later."_

**Base prompts:**
- _"Look around this and tell me what you think it is and how you'd use it."_
- _"What did you expect to find here?"_

#### Block 3 · Scripted scenarios ([30 to 35] min)

**Purpose:** [N] realistic situations that activate bets A1 to A#. The facilitator watches, answers with questions, leaves silences.

##### Scenario 1: [Name]

- **Activates bets:** [A#]
- **Setup:** [The context you give the participant]
- **Task/question:** _"[Verbatim prompt]"_
- **What to watch for:** [Key behaviors to record]

##### Scenario 2: [Name]

- **Activates bets:** [A#]
- **Setup:** [...]
- **Task/question:** _"[...]"_
- **What to watch for:** [...]

##### Scenario [N]: [...]

#### Block 4 · Closing and desirability ([8 to 10] min)

**Purpose:** Explicit questions. It captures qualitative intent to use. No probing on the UI.
**Base prompts:**
- _"Would you use it? When?"_
- _"What would you like it to have?"_
- _"Who else would you recommend it to?"_
- _"On a scale of 1 to 5, where would you put what you saw? Why that number, and not one less or one more?"_

With a small N the number doesn't say much. What you analyze is the "why that number."

### Moderation rules and backup prompts

#### Moderation rules

- **Answer questions with questions.** _"What does this button do?"_ → _"What do you imagine it does?"_
- **Create hypothetical contexts.** _"Imagine that…"_ gets the participant to stop reviewing the screen and start solving the problem.
- **Leave 3 to 5 seconds of silence** before you jump to the next question.
- **Watch for what isn't said.** Hesitations, phrases that repeat, when they freeze.
- **Avoid "Did you like it?"** at the end. Replace it with _"Would you use it? When?"_

The most common mistakes are in [execution anti-patterns](#/evidencia/anti-patrones-y-red-flags:execution-anti-patterns).

#### When the participant gets stuck

- _"Take your time, there's no rush."_
- _"If this were your system, what would you do now?"_
- _"What would you need to feel safe doing X?"_

#### When the participant wanders off

- _"That's interesting. Let me take you back to [previous topic] for a moment, and then we'll come back to this."_

#### When the prototype fails technically

- _"It looks like the prototype got stuck. While I fix it, tell me: if what you were doing worked perfectly, what would you expect to happen next?"_

If the failure doesn't let you go on, move to Block 4 (verbal questions) and reschedule the interactive part if you need to.

### Notes template

The observer (and the facilitator, in the post-session debrief) fills in this template for each session. It's in [Sheets / link to the template].

#### Structure of the sheet

| Timestamp | Block | Type | Literal observation | Tag |
| --- | --- | --- | --- | --- |
| 00:08:34 | B2 | Quote | "[Verbatim quote]" | A[#] · [descriptor] |
| 00:14:12 | B2 | Observation | [Behavior, uninterpreted] | A[#] · [descriptor] |
| 00:21:45 | B3 / E2 | Quote | "[...]" | A[#] · [descriptor] |
| 00:31:02 | B3 / E3 | Inference | [What you interpret from their body language] | A[#] · [descriptor] |

#### Capture rules

- **"Quote" type:** a literal transcription in quotation marks. If you couldn't capture it exactly live, mark it "Paraphrase" and check it against the transcript.
- **"Observation" type:** what you see, without interpretation. How long it takes to find something, where they click, what they overlook.
- **"Inference" type:** what you interpret from their body language or tone. You always mark it as an inference, so the analysis treats it with caution.
- **Tag:** bet code (A1 to A#) + descriptor (positive, negative, friction, gap, mental model, etc.).

#### Working routine

- During the session: the observer takes notes in real time.
- Right after the session (15 min): debrief between facilitator + observer. Validate the most critical observations.
- Same day (1 to 2h): the facilitator goes over the transcript, completes missing entries, validates tags.
- Analysis day: all the sheets get pulled into a single view you can filter by tag.

> **Don't let it pile up.** Tag the same day as the session.

### Closing

If you adjust the script between sessions, write it down at the bottom of the Research Brief. Don't rewrite it without saying so.
