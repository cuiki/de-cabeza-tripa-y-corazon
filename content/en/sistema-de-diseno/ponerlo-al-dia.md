# If you outgrew it: bring it up to date

There are values, there are components and maybe a library in Figma. The product kept growing, and now there are three buttons that are almost the same, hand-coded colors and two words for one thing.

The system you already have holds decisions someone made for a reason. Here you see what's really used, decide what stays, and the product changes little by little, without stopping it.

## Step 1 · Count what there is

A script goes through the code and pulls four lists:

1. Which components exist and how many times each one is used.
2. Which ones are so alike that they could be the same.
3. Which values are written by hand, and where.
4. Which different words are used for the same thing.

You can ask an agent for it. Before you believe it, check three results by hand: in Morales's first count, whole pages were missing, because the script mixed up files with the same name, and some components came out as "unused" when they were in fact being used.

Make the same list in Figma with the components that are used the most. That's where you see what no longer matches.

**Who:** Engineering or an agent. It changes nothing, so it's solo.

## Step 2 · Decide what stays

| What you found | What there is to decide | Whose call |
| --- | --- | --- |
| Several components for the same thing | Which one stays, what it's missing and where the others go | PD |
| Values written by hand | Which named value each one matches. If none, whether a value is missing or the color isn't needed | PD |
| Different words for the same thing | Which one stays, in design and in code | PD |
| Components nobody uses | Whether they get retired, after checking on the map that no other component uses them inside | EM |
| Design and code that don't match | Which of the two [leads](#/sistema-de-diseno/las-cuatro-capas:does-the-code-lead-or-does-figma) from here on | EM, and they check with PD first |

Write each decision with [its why](#/sistema-de-diseno/como-se-escribe-una-decision). Ask, too, why the version that's leaving existed: maybe it solved the case that the one staying is missing.

Start with what's used the most. With the ten components that repeat the most, almost everything people see already changes.

## Step 3 · Turn off the tap

Before you fix the old, keep it from growing. From today on, whatever is new follows the rules:

- The agent's instructions already say which component to use and which one not to.
- A review warns you when a change brings in a hand-coded value or a retired component. For now it only warns.
- The old component says on its card that it's retired, since when and which one replaces it.

## Step 4 · Change each screen as you touch it

You don't need to stop the product. When someone touches a screen for another reason, they leave it on the up-to-date system.

| An agent does it solo | Needs a call |
| --- | --- |
| Swapping a hand-coded color for the same one with a name | Merging two components that behave differently |
| Swapping the old word for the one that stayed | Any change the user is going to notice |
| Filling in the card fields that come from the code | Deleting the old component |

The screens nobody touches get left behind. In the cooldown week, the [Design Debt Review](#/guias/design-debt-review) chooses which ones are worth changing right away.

**Give the retirement a date.** An old component with no date stays forever, and all that time you have to maintain both.

## Step 5 · Defend its place in the plan

This work competes with new features, and "we have to tidy up" doesn't convince anyone. Bring what you counted:

- How many versions of the same thing there are.
- How many design fixes in the last cycle were because of that.
- A recent change that had to be made in several places, with how long it took.

With that data it goes into [Opportunity Mapping](#/plantillas/opportunity-solution-tree), and PM decides what it competes against.

## When you're done

When you answer yes to the first three [questions](#/sistema-de-diseno:which-case-are-you-in): the values come from a single place, the components that repeat the most exist once and everyone calls them the same thing.

Run the script from step 1 again and compare. If the numbers went down, go on to [make it agentic](#/sistema-de-diseno/volverlo-agentico).
