# If you don't have one: start from scratch

It's for a new product, or for one that grew screen by screen with no rules. Also if there's an installed library and nobody has decided how to use it.

When you finish, you'll have ten decisions written down, the values with a name, six complete components and your agent's instructions. It's a small system, and an agent can already work with it.

## Before you start

- **Choose one flow.** The one that's used the most or the one that comes next in the plan. The system gets made for that flow, and it grows with the next one.
- **If you're a team, make room for it.** It's work for Design and for Engineering, so it goes into [Opportunity Mapping](#/plantillas/opportunity-solution-tree) like any other initiative.
- **Write on [The table](#/plantillas/la-mesa) who makes which call.** The rows you need are in [Who does what](#/sistema-de-diseno/quien-hace-que:what-goes-on-the-table).

## Step 1 · Write ten decisions

If there's already a product, they come from what you correct often. If not, answer these:

| Topic | The question |
| --- | --- |
| Main action | How many can there be on a screen, and how do you tell which one it is? |
| Danger | Which actions can't be undone, and how do you warn people? |
| Hierarchy | How many font sizes are there, and what's each one for? |
| Space | How much is there between things that go together, and how much between things that don't? |
| Forms | Where does the label go, when do you validate and what does an error look like? |
| Empty, loading and error | What does the person see in each one, and what can they do from there? |
| Lists | When is it a table and when is it cards? |
| Money, numbers and dates | How are they written, with how many decimals? |
| Phone | What moves and what goes away? |
| Copy | Formal or casual? What does a button start with? |

Each one gets written with its [four parts](#/sistema-de-diseno/como-se-escribe-una-decision:the-four-parts-of-a-rule). If you don't know the why behind one of them, write that down and keep going: now you know what you have to find out.

**Who:** PD writes them and makes the call. EM says if any of them can't be built as it is.

## Step 2 · Choose a base library

A component library already has the keyboard, the screen reader and the states of a button or a menu solved. Making them from scratch is almost never worth it on a small team.

To choose, check five things:

- It works with your product's technology.
- It's accessible, and it documents it.
- It lets you change colors, spaces and type from a single place.
- Its documentation is public, so an agent can read it.
- Someone maintains it: there were changes in the last few months.

With the library you also adopt its way of naming things. What already has a name stays as it comes (`variant`, `size`). What means something in your product, you name yourself (`overdue`, `paid`).

**Who:** it's EM's call, and they check with PD first.

## Step 3 · Give the values a name

First the palette and then the roles, as in [The four layers](#/sistema-de-diseno/las-cuatro-capas:values). For one flow, a few are enough. As a starting point:

- A main action, a danger, a success and a warning.
- Three text colors: normal, secondary and on color.
- Four font sizes.
- Five spaces.

They go in a single file, and the ones in the code and the ones in Figma come out of it. Check the contrast of each text on its background before you go on: it's cheaper here than in twenty screens.

**Who:** PD decides them. An agent can put the file together and check the contrast solo.

## Step 4 · Make six complete components

The ones that repeat the most in your flow. They're almost always the button, the text field, the select, the row or the card in a list, the alert and the dialog.

Complete means it's born with five things:

1. The component, with its variants and its states.
2. Its styles, using only values that have a name.
3. Its [card](#/sistema-de-diseno/las-cuatro-capas:intent): what it's for, when to use it and when not to.
4. Its tests.
5. Its place in the index, so an agent can find it.

Make the first one calmly and by hand. A template comes out of the first one, the second one puts it to the test, and the rest are born from it. That way none of them ends up with its card left "for later."

**Who:** PD and whoever codes, together. From the third one on, an agent can prepare them with the template, and PD makes the call on each one.

## Step 5 · Write your agent's instructions

They go in the file your tool reads when it starts, like `CLAUDE.md` or `AGENTS.md`. To copy:

```markdown
# How to work with our design system

1. Before you create something, look for it in [components folder]. If it exists, use it.
2. Read the component's card before you use it.
3. Use only named values, from [file]. If one is missing, stop and propose it to me.
4. A new component comes from the template at [path] and needs a call from [name].
5. The rules are in [file]. If one doesn't cover your case, say so and don't stretch it.
6. When you finish, run [review] and tell me what broke the rules, where and why.
```

## Step 6 · Try it on a real screen

Ask the agent for the next screen in the flow and count three things:

- How many values it wrote by hand.
- How many components it invented, even though there already was one.
- How many times you had to correct it, and on what.

Whatever you correct twice becomes a rule. If it came out almost right, go on with another screen. If it came out wrong, check which [layer](#/sistema-de-diseno/las-cuatro-capas) was missing before you write more instructions.

## What usually goes wrong

- **Wanting forty components before the first screen.** The ones nobody uses have to be maintained too.
- **Copying a big company's system.** It comes with answers to problems you don't have yet.
- **Writing the rules and not telling the agent where they are.** If it doesn't read them when it starts, they don't exist for it.

## What's next

With the next flow, go back to step 1 and add only what's missing. When the system covers what's used the most, turn on the [review on every change](#/sistema-de-diseno/revisar-y-corregir).
