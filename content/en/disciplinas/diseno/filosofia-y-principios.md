# Philosophy and principles

*Section of the [Product Design Playbook](#/disciplinas/diseno)*

## The design function

The product design function exists to **turn real business problems into validated solutions that users adopt and that move metrics.**

**What it produces.** Documented design decisions, validated prototypes, specs that engineering can implement without ambiguity, user evidence for the roadmap, and a design system that keeps the team from slowing down as the product grows.

**For whom.** In order of priority: end users, the PM and the product team, developers and executive leadership. When all four are aligned on a problem, design has real power. When they aren't, it's decoration.

**How it's measured.** By each person's progress against the [rubrics](#/disciplinas/diseno/escalera-de-carrera-y-rubricas) and by the health of the function against [qualitative metrics](#/disciplinas/diseno/metricas). Counting screens delivered or hours in Figma says nothing. If a metric can be gamed without creating value, it's the wrong one.

## Scientific design: the stance underneath

In this system Design is practiced as **scientific design**: designing starts with knowing, and good taste comes after.

That doesn't take the creativity out of it. Design **invents what should be**: it proposes solutions that don't exist yet. Science **discovers what is**: it observes, measures and validates against reality. A designer who only invents builds beautiful things nobody asked for. One who only measures never proposes anything new. The craft is in holding both.

That's why the designer works as a facilitator and a researcher, and leaves the guru role behind. They don't own the truth about the user; they look for it, with method. Product Design facilitates the [Evidence Engine](#/evidencia) for that reason: its craft is turning ideas into hypotheses and putting them to the test. *(These ideas come from Dr. Nick Fine's scientific design.)*

## The seven founding principles

When a decision is hard and there's no time to check with the leader, the designer should be able to get the answer from here.

<!-- tarjetas -->

### Solve for meaning before aesthetics

![](assets/portadas/principio-significado.svg)

Design's job is to take care of real human needs. Impact is measured by how much easier it makes the user's life. An ugly screen that solves the right problem always beats a beautiful one that solves the wrong one.

### Lead by doing, with evidence

![](assets/portadas/principio-haciendo.svg)

Influence comes from what you do more than from your title. Show the work, explain how you thought it through and invite others in. Your opinion weighs less than a prototype tested with three real users.

### Balance friction and focus

![](assets/portadas/principio-friccion.svg)

Good design combines open collaboration with stretches of deep individual work. Pure consensus waters things down, and the lone wolf loses touch.

### Take care of the execution (craft with rigor)

![](assets/portadas/principio-ejecucion.svg)

It has to look good and work well. Executing with quality is a form of respect: for the user, for the people who are going to implement your work and for the craft. Carelessness shows, and people stop trusting.

### Make the most of constraints

![](assets/portadas/principio-restricciones.svg)

Ideal conditions don't come. Ambiguity, limited resources, technical constraints and the organization's chaos are the raw material. If you have a small design function, little engineering capacity or a heavy maintenance load, this playbook starts from there.

### Talk about impact

![](assets/portadas/principio-impacto.svg)

Design earns trust when it connects with business goals, technical realities and the market's timing. If you talk to Leadership about screens, components and pixels, you lose them. Talk to them about retention, adoption, revenue and cost.

### Let the evidence guide you

![](assets/portadas/principio-evidencia.svg)

Build to learn. Observe before you give an opinion. Every hypothesis is an open question until the data closes it.

<!-- /tarjetas -->

## AI is part of the craft

**Mastering AI tools is part of the level.** It's one of the six dimensions in the [rubrics](#/disciplinas/diseno/escalera-de-carrera-y-rubricas) (AI and Systems Thinking), and without AI fluency a designer doesn't move from Designer II to Senior.

The team is small, the product is complex and the market doesn't wait. A designer with AI produces at a higher quality and can *encode* their decisions in a system that carries them out well even when they aren't in the room. That's the idea behind the [design system](#/sistema-de-diseno). Before, the first thing that got cut in order to produce and ship was validation. Now, the time you save producing can go into validating.

Producing more doesn't set anyone apart anymore. What does is the judgment to choose among what AI proposes, and to explain why.

With agents, a designer's day shifts toward three jobs:

- **Directing.** Saying what you're after, within what limits and what counts as done well, before anyone or anything starts producing.
- **Auditing.** Opening a sample, following a conclusion to its data and noticing what no rule catches.
- **Writing rules.** Turning what you correct often into something that checks itself.

All three rest on knowing how to do the work. That's why the [career ladder](#/disciplinas/diseno/escalera-de-carrera-y-rubricas) also says what's worth doing without an agent while you learn it.

It applies to everyone, the people who are here and the ones who come. If this direction doesn't suit someone, you work on it openly in their PDP.

## Quality of the decision and quality of the result

Mike Davidson, who led Design at Twitter, proposes something we adopt here: **you evaluate the quality of the decision, even if the result went wrong**.

Making product is closer to poker than to chess. In chess, the best player wins 100 out of 100 games. In poker they lose often, because luck weighs heavily on every hand. What sets a good player apart is that they decide well over time.

If a designer made the best decision they could with the information they had, and the result failed because of something out of their control (priorities changed, there was a technical problem, the market moved), that doesn't count against them. If they decided badly and it turned out well by luck, it doesn't count in their favor either.

![A matrix with four squares: they decided well or badly, and it went well or badly. Deciding well counts in your favor even if the result fails. Deciding badly doesn't count in your favor even if it goes well. You evaluate the row, not the column.](assets/graficos/en/decision-y-resultado.svg)

What we evaluate is: Did they look for the right information? Did they consider alternatives? Did they document their reasoning? Did they involve the people they should have? Did they learn from the result, good or bad?

That way nobody pays for what they don't control, and the standard goes up where it matters: in how decisions get made.

## The five non-negotiables

The Development Framework already has [controls between phases](#/desarrollo/mecanismos-de-validacion-y-control) (D1→D2, D2→D3, D3→D4, D4→D5). These five say what they look like from Design, and add what belongs to the discipline.

### No design starts without an approved PRD

It's the D1→D2 control. You don't commit to a design if the problem isn't documented in the D1 of the Initiative Spec and approved by the PM. Prototyping to understand the problem is allowed, as long as you say it's a prototype. If someone already wants to build it and there's no PRD, the next step is to write the PRD.

### Nothing gets built for production without going through the kick-off

It's the D2→D3 control. The kick-off requires the four D2 artifacts to be published (Design Brief, Findings Report, RFC and Design Spec); in a [light D2](#/desarrollo/la-bifurcacion-discovery-vs-delivery), only the last two. Once in D3, the Product Jam is the first time the team uses what was built, and PD runs it.

### Evidence before opinion

When there's disagreement and nobody has data, the next step is to go get evidence: an interview, a Maze test, a look at analytics, a review of tickets. "I know because I've been doing this longer" doesn't count. It's the same chain as in the Development Framework: without evidence nothing goes up to the OST, without the OST there's no outcome, and without an outcome there's no legitimate product decision.

### Everything engineering implements is a design system component or on its way to being one

This one belongs to the discipline. Nothing stays hand-written in the code as a permanent exception. If an exception is made, it's documented as design debt and goes into the [design system](#/sistema-de-diseno) backlog. That's how you avoid the drift that kills systems.

### Product Design answers for what goes out to production

The work doesn't end in Figma. In D3, PD runs the two design reviews (in the Product Jam and at the end), and in D4 is R for verifying that the final implementation respects the design standard. If what went out isn't what was designed, PD tracks it down, understands why and fixes it. They answer just the same for what their agents did.

These five aren't up for a vote. Whoever doesn't accept them doesn't fit with this design function.
