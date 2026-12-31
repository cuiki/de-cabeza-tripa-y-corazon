<!-- Copy of content/en/desarrollo/protocolo-de-urgencias.md. It's generated with herramientas/skills.js: changes go in the wiki. -->

# Emergency protocol

An [initiative](initiatives.md) comes in when someone with the call says yes, in Opportunity Mapping or midway. Emergencies are the exception, and they get handled right away. Small adjustments that fit the [Direct route](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/development/the-fork/) don't wait either, because they're part of an initiative that's already approved.

## What counts as an emergency?

*Drawing: A list of four criteria. If it meets at least one, it's an emergency: EM evaluates, PM authorizes, EM carries it out and there's a 30-minute Post Mortem. If it meets none, whoever has the call decides if it comes in.*

It's an emergency if it meets at least one of these criteria:

- It directly affects the operation of active accounts (a critical feature isn't working)
- It creates financial risk for vendors or managers (wrong calculations, duplicate charges, transaction errors)
- There's a legal or data security risk
- The system has been down for more than 10 minutes

## What doesn't count?

- Requests from customers or areas that don't meet the criteria above, no matter the commercial pressure
- Features that "ideally" should be there before a certain date
- Low-severity bugs that don't block the manager's operation

## The exception process

1. **EM evaluates** the technical impact and confirms if any of the emergency criteria apply
2. **PM authorizes** the exception. They're the only one who can declare an emergency; if they're not available, Leadership authorizes it. Nobody else.
3. **EM carries out** the fix with as little documentation as possible (at least a record of the problem and the solution in the project management tool)
4. **[Short Post Mortem](post-mortem.md)** (30 min) once the emergency is solved, to document the root cause and keep it from happening again

## What an agent can do in an emergency

An agent that watches the system usually finds out before anyone else. It can do three things without waiting:

- **Alert** EM and PM, with what it sees and since when.
- **Go back to the previous version**, if going back is written in [The table](https://cuiki.github.io/de-cabeza-tripa-y-corazon/en/the-table/) as something it does solo.
- **Gather the evidence** for the Post Mortem while the team works on it.

Declaring the emergency, touching data and telling users is up to a person.

> **Rule:** if the problem doesn't put the operation, the data or security at risk, it goes through the normal process: whoever has the call decides if it comes in now or in the next Opportunity Mapping.
