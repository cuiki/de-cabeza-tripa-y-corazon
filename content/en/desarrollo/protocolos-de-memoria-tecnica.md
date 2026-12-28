# Technical memory

*Section of [Development Framework](#/desarrollo)*

There are two technical documents that become required in certain cases:

- **[ADR](#/plantillas/adr) (Architecture Decision Record):** when the core data schema changes, when you adopt a new technology or when the communication architecture between services changes.
- **[Post Mortem](#/plantillas/post-mortem):** when there's a security or financial incident, a system outage, a major initiative that didn't move the success metric defined in the PRD, or an agent that did something that needed a call and didn't ask for one.

Both go as subpages of their initiative's [Initiative Spec](#/desarrollo/el-initiative-spec).

## Who they're written for now

They used to be written for the person who'd show up in six months. Now they're also read by an agent that shows up tomorrow morning and knows nothing about you. If the decision isn't written down, it'll suggest what you already ruled out, with very good arguments.

That's why each record carries three things that used to stay in the conversation:

- **What was ruled out, and why.**
- **How long it holds.** A review date, or the condition that would make it change.
- **Who decided it.** So you know who to ask if something doesn't add up anymore.

An agent can write the draft of both documents. EM approves the ADR, and EM closes the Post Mortem with the people who were there.
