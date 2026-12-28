<!-- Copy of content/en/plantillas/adr.md. It's generated with herramientas/skills.js: changes go in the wiki. -->

# ADR

*An Engineering template · phase D3*

The ADR (Architecture Decision Record) keeps an architecture decision and the reason behind it, so whoever comes later doesn't have to guess. That includes the agent that tomorrow is going to propose what you ruled out today. EM writes it, and it goes in the D3 subpage of the [Initiative Spec](initiative-spec.md).

## Does it apply?

It's required if at least one of these is true:

- [ ] It changes the core data schema
- [ ] A new technology gets adopted
- [ ] It changes how services communicate with each other

If none of them is true, you mark it "Not applicable" in the Initiative Spec. The full criteria are in [Technical memory](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/en/desarrollo/protocolos-de-memoria-tecnica).

## [Title of the decision]

| Field | Value |
| --- | --- |
| Date | [YYYY-MM-DD] |
| Decided by (EM) | [Name] |
| Draft prepared by | [Person or agent] |
| Status | [Proposed / Accepted / Superseded by another ADR] |
| Valid until | [Review date, or the condition that would make it change] |

### Context

[What had to be decided and why it was necessary to decide it now.]

### Options considered

| Option | For | Against |
| --- | --- | --- |
| [Option A] | [...] | [...] |
| [Option B] | [...] | [...] |

### Decision

[What was chosen and why. Say what was ruled out too, and what would have to happen to consider it again.]

### Consequences

[What it makes easier, what it makes harder and what will have to be reviewed later on.]
