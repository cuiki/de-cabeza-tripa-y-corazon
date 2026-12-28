# If it's solid: make it agentic

The values have a name, the components exist once, and Design and Engineering speak the same way. People already use it well. What's left is for an agent to use it well, and for the system to warn you when something drifts.

## Step 1 · Measure how an agent does today

Before you add anything, find out where it fails. Write ten questions you already know the answer to:

- How many components are there?
- Which screens use the alert?
- What breaks if I take out the tag?
- Is there something for choosing a date?
- What color does a button that cancels a stall get, and why?

Add one task: have it make a screen that's missing. Run them three times or more, each time in a new conversation, and write down:

| What you write down | What it tells you |
| --- | --- |
| How many it got right | Whether it finds things |
| What it made up | Whether it's missing the intent or the map |
| How much it changed from one run to the next | Whether it's eyeballing something a script should count |
| How long it took | Whether it's searching file by file |

Keep the result. It's what you'll compare against at the end.

## Step 2 · Generate the map

A script lists each component, what it uses, who uses it and which values it has. The agent reads it once when it starts.

Connect it so it regenerates when the code changes. It's the part that gets old the fastest.

## Step 3 · Write what each component is for

The agent can work out from the code what a component does. What it's for and when not to use it, the team knows.

1. With the map, choose the ten that are used the most.
2. An agent puts together the draft of each [card](#/sistema-de-diseno/las-cuatro-capas:intent) from what already exists: documentation, comments in Figma, code reviews.
3. PD corrects it and adds the why. It's the one thing you can't get from anywhere else.

Start with the "when not to." It's what keeps it from using a button where a link goes.

## Step 4 · Give it instructions that load when they're needed

A short page it always reads, and the rules for each topic next to that topic's files. Tasks that repeat, like creating a component or reviewing a change, get written as a skill with its steps.

## Step 5 · Connect the review to every change

Every time someone, person or agent, proposes a change in the code, the [review](#/sistema-de-diseno/revisar-y-corregir) runs. It comes in two stages:

1. **First it only warns.** For one or two cycles, count how many warnings were true. The false ones get fixed in the rule or in the script.
2. **Then it blocks.** When almost all of them are true, the most serious ones no longer let the change through. Which ones is EM's call.

If it starts out blocking and it's often wrong, people learn to skip it.

## Step 6 · Measure again

The same ten questions and the same screen. Compare with step 1:

- **It answers better and changes less.** Go on with the rest of the components.
- **It answers the same.** Check that it's really reading the map and the cards. A lot of the time nobody told it where they are.
- **It answers well and the screen comes out wrong.** Intent is missing: write the rules you had to correct.

## How far it goes

Morales sorts maturity into three steps. He has already proven the first two in his project. The third is still a goal.

| Step | What the agent does | In this system's terms |
| --- | --- | --- |
| Audit | It consults the system and answers what there is and how it's used | Solo |
| Report | It finds patterns and debt, and says what's drifting | Solo |
| Compose | It detects the drift and fixes it | The small things, solo, within the limits on [The table](#/plantillas/la-mesa). The rest needs a call |

From here on, the work is to [review and fix](#/sistema-de-diseno/revisar-y-corregir).
