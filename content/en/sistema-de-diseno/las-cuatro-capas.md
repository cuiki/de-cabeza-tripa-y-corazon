# The four layers

To work with your system, an agent needs answers to four questions. Each one gets answered in a layer.

![On the left, the four layers the AI reads: values, intent, map and instructions. On the right, three steps of what it does: audit, report and compose. The last one is an outline, because it's still in the future.](assets/graficos/en/sistema-agentico.svg)

| Layer | The question it answers | What it holds | Where it comes from |
| --- | --- | --- | --- |
| Values | Which value goes here? | Colors, spaces and type, with a name | PD decides them |
| Intent | Is this the right one? | What each component is for, when to use it and when not to | An agent drafts it from what already exists, and PD corrects it and adds the why |
| Map | What else moves if I change this? | Which component uses which, and which values each one uses | A script generates it |
| Instructions | Where do I start, and what do I check? | What to read, what to run and what needs a call | PD and EM write them |

Each layer rests on the one above it. If the values are a mess, everything else inherits the mess.

## Values

A value with a name is called a *token*. The name says what it's for: `danger` survives a brand change, and `red` doesn't.

It helps to keep them on two floors:

- **The palette.** Every color that exists, with its shade: `blue-500`.
- **The roles.** What each one is used for: `main-action`, `secondary-text`, `danger`. Each role points to a color in the palette.

Components use only roles. That way, the day the brand's blue changes, you change it in one place.

There's a public format for storing them, from the [W3C Design Tokens group](https://www.designtokens.org/). If you use it, any compatible tool can read them, and you don't depend on just one.

## Intent

Each component carries a card next to its code. The same fields on all of them:

- **What it's for.** In one sentence.
- **When to use it and when not to.** Every "don't" says why, and what to use instead.
- **What it combines with.** What it can have inside and what it sits next to.
- **Its variants.** Which one is the normal one and when it changes.
- **Its states.** Empty, loading, error, disabled.
- **Accessibility.** Keyboard, screen reader and contrast.

The documentation page people read also comes out of that card. You write it once and it works for both.

Since the fields are fixed, a script can say which card is missing something. If the fields change one day, the version number of the format changes too, so you know which cards are the old ones.

## Map

It's a list of what uses what, and a script makes it. It's there so the agent can look things up instead of searching file by file.

A case Morales tells: an agent without a map recommended deleting a component nobody seemed to be using. It was three levels deep inside others, and removing it would have broken the copy button across his whole site.

It gets regenerated every time a component is added, removed or changed. If it depends on someone remembering, it gets old, and an old map is more confusing than having none.

## Instructions

They say how to work inside the system. They come in three parts:

- **The usual.** A short page the agent reads when it starts: where everything is, what to run before and after, what needs a call.
- **What belongs to each topic.** Rules that load only when it touches those files: the color ones, if it's touching colors.
- **The tasks with steps.** Creating a component, reviewing a change, updating the map. You write them once as a [skill](#/agentes) and they come out the same every time.

**More context doesn't always help.** In an interview, Morales says that in some of his tests the agents did better with fewer instructions. Give it what it needs for the task and keep the rest within reach.

## A single vocabulary

Design says "outline," the code says `outlined` and another screen says `bordered`. A person understands they're the same. An agent makes three.

In a review of 88 components, Morales found more than 200 different properties and 10 serious deviations among their names. To keep that from happening, the team keeps a table:

| We say | In the code | In Figma | No longer used |
| --- | --- | --- | --- |
| Danger | `danger` | Danger | red, error, destructive |
| Outline | `outline` | Outline | `outlined`, `bordered` |
| Small | `sm` | sm | `small`, `s`, mini |

*It's an example. Yours comes from what you already use.*

A script pulls the list of words that are already in the code. Choosing which one stays is a decision, and it needs a call. What's left over gets marked and changed calmly: if you fix it silently, someone is going to keep using the old word.

## What a script does, what an agent does and what a person does

| | Its job | For example |
| --- | --- | --- |
| A script | What has only one right answer | Counting uses, finding hand-coded colors, generating the map, seeing if a card is missing a field |
| An agent | What takes reading and judging | Deciding when to run the script, noticing that two components do the same thing, proposing the fix |
| A person | What someone has to answer for | Choosing the rule, approving an exception, retiring a component |

Morales reports that once a script made the map, the agent's results barely changed from one run to the next. If it gives you a different answer every time, check whether you're asking it to count.

## Does the code lead, or does Figma?

They can't both lead: the day they don't match, nobody will know which one is right. Morales chose the code. Here it depends on how you work.

| | The code leads | Figma leads |
| --- | --- | --- |
| It makes sense if | The product already exists, or you already design and prototype in code | The product is just taking shape, or another company builds it |
| What happens on the other side | Figma's components and variables get updated from the code | The values get exported from Figma and the code receives them |
| What to watch out for | Whoever designs has to be able to change the code, or ask an agent to do it | What Figma doesn't hold, like behavior or edge cases, gets written down separately |

You make that call once, and it's written down on [The table](#/plantillas/la-mesa).
