# Tools

*Section of the [Product Design Playbook](#/disciplinas/diseno)*

With AI, tools change almost every week. A list of brands expires before the team finishes learning it. That's why the work your tools have to solve comes first here, and then which tools work today for each job.

## What your tools have to solve

Change tools as many times as you like. Just check that none of these jobs is left unsolved:

| Job | How you know it's solved |
| --- | --- |
| **Explore.** Seeing where an idea can go | You open several versions in one afternoon, and throwing them away costs you little |
| **Refine.** Adjusting by hand what people see and feel | You adjust what you can't quite explain to an agent in words |
| **Write the rules.** Having everything look and behave the same | An agent reads them and follows them without you repeating them |
| **Build.** Taking it to production | The agent works with the Design Spec and the rules, and leaves a record |
| **Test with users.** Finding out if it's useful to anyone | You see people use it, and every finding goes all the way to its data |
| **Remember.** Finding what was decided and why | A person or an agent finds the decision without asking anyone |

## Tools for each job

Choose a job and get to know them. Many are good for more than one. The list was reviewed in December 2026: before you adopt one, confirm it's still the way it says here.

<!-- herramientas -->

| Tool | What it does | Good for |
| --- | --- | --- |
| [Figma](https://www.figma.com) | The canvas for designing as a team. It also makes prototypes with AI, and in Specs, which is in beta, you write the spec next to the design | Explore · Refine · Write the rules |
| [Dessn](https://www.dessn.com) | A canvas that runs your product's real code. You change something there and your agent gets the code | Explore · Refine · Build |
| [Paper](https://paper.design) | A canvas made of HTML and CSS. Your agent reads and edits the same thing you see | Explore · Refine |
| [Claude Design](https://support.claude.com/en/articles/14604416-get-started-with-claude-design) | Screens, prototypes and design systems inside Claude, and from Claude Code too | Explore · Refine · Write the rules |
| [Inflight](https://inflight.co) | You put several prototypes side by side, and your team uses them and comments on them. It's in beta, with a waitlist | Explore · Refine |
| [Claude](https://claude.ai) | For thinking through an idea, making prototypes that work and writing specs | Explore · Write the rules |
| [ChatGPT](https://chatgpt.com) | For thinking through an idea, researching and making images | Explore |
| [Gemini](https://gemini.google.com) | A second engine for comparing answers and making images | Explore |
| [Lovable](https://lovable.dev) | You describe an app and it hands it to you working. It connects to GitHub | Explore · Build |
| [Claude Code](https://claude.com/product/claude-code) | An agent that reads, writes and tests code in your repository | Explore · Build |
| [Codex](https://openai.com/codex/) | OpenAI's coding agent. It also opens the browser to check what it did | Explore · Build |
| [Grok Build](https://cursor.com) | A code editor with agents inside. It used to be called Cursor | Explore · Build |
| [Storybook](https://storybook.js.org) | Shows each component working. Your agent can look things up in it too, through its MCP server | Write the rules · Build |
| [Maze](https://maze.co) | Prototype tests with users and surveys, without you having to be there | Test with users |
| [Useberry](https://www.useberry.com) | Prototype tests, card sorting, tree testing and surveys | Test with users |
| [Granola](https://www.granola.ai) | Takes notes on meetings and interviews without putting a bot on the call | Test with users · Remember |
| [Gemini Notebook](https://notebook.google.com) | You upload your sources and it answers based on them. It used to be called NotebookLM | Test with users · Remember |
| [Wispr Flow](https://wisprflow.ai) | You dictate in any application, and it also takes notes on your meetings | Write the rules · Remember |
| [GitHub](https://github.com) | Keeps the code, the rules and the why behind every change | Write the rules · Build · Remember |
| [Fiel](https://github.com/cuiki/fiel) | Keeps the project's decisions and context so your agents can read them. I make it | Write the rules · Remember |

[See other people's workflows](#/craft/workflows-de-diseno) for this.

## How a tool comes in and how it goes out

Four rules:

1. **It solves something you can't do today.** Learning a new tool and maintaining it takes time.
2. **It gets along with your agents.** Between two options that do the same thing, the one an agent can read and use wins.
3. **No duplicates.** If it overlaps more than 50% with one you already have, one of the two goes.
4. **You can leave.** What you make inside comes out in a format another tool can open, like code or Markdown.

Trying and adopting are handled differently:

- **Trying** doesn't need permission, as long as you don't give it user data or access to production.
- **Adopting** one with a recurring cost means writing four things: which problem it solves, which of the current ones goes, how much it costs per month and when the trial ends. The trial lasts 60 days, and at the end it stays or it goes.
- **Who decides:** the Design team proposes, PM approves the cost and the business funds it.
- **Every quarter** the tools get reviewed by how much they're really used. What nobody used, or was used at under 30% of its capacity, is a candidate to go.

Two things are worth leaving out from the start. One is Adobe Creative Cloud for occasional illustration or brand work, because Affinity is enough. The other is having several project management tools at the same time: the team uses just one, aligned with the [Development Framework](#/desarrollo).

## What it costs

Prices change and depend on the region, the currency and how many people use it, so there's no quote here. Get quotes the day you're going to decide, and put together three scenarios:

| Scenario | What it includes | Who it's for |
| --- | --- | --- |
| Minimum viable | AI on a standard plan, a design tool for whoever refines, basic unmoderated testing and everything else on its free plan | For trying out this way of working before you commit a budget |
| Recommended | The minimum, plus an AI plan with more capacity for whoever works with agents the most | The best balance between cost and impact |
| Complete | The recommended one, qualitative research with recording, and paid capture and synthesis | When you want to cover every case |

Two decisions move almost the whole bill:

- **The capacity of the AI plan.** Whoever builds the [design system](#/sistema-de-diseno) with agents keeps running into the limits of the standard plan, and in practice doesn't finish it.
- **The seats for inspecting designs.** You need them if Engineering still builds by looking at screens. If it gets prototypes in code and specs, you save them.

AI and the design tool are paid per person, so they go up with every hire. The research one usually includes several seats and holds up until the first one. Viewing and reviewing components is almost always free.
