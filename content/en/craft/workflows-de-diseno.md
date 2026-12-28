# AI design workflows

This is how people who design or build product work with AI, from someone doing it on their own to someone on a big team. Each one carries its date, because these ways of working change in weeks. Take what's useful to you. The tools they mention, and others, are on [their own page](#/disciplinas/diseno/stack-de-herramientas).

<!-- personas -->

## Darío Muñoz · Product designer

> Starts in code and refines only the key screens in Figma.

![Darío Muñoz](assets/personas/dario-munoz.webp)

*December 2026. I'm the author of this wiki.*

1. **I start in code.** I prototype in Claude artifacts and keep moving things around until the idea gets far enough.
2. **Along the way, I refine some key screens in Figma.** It's a back and forth. If the product is new, I use those screens to help the agent draw out the rules of a design system. If it's already live, I use the system it has.
3. **I write the specs** and take them to Claude Code, which builds it properly.

Figma is still part of my process, with a much smaller role than before. I'm also trying out [Dessn](https://www.dessn.com), which paints the site onto a canvas straight from its repository. I don't know yet how it's going to change the way I work.

**Tools:** Claude, Figma, Claude Code and Dessn.

## James McDonald · Independent visual designer

> Makes himself small tools to explore shapes.

*October 2026. He told the story on [Dive Club](https://www.youtube.com/watch?v=IStiszvY5h8).*

He had always handed his designs over to engineering. This is the first client site he's building as well, and he's doing it with Claude.

1. **He makes himself small tools.** One draws variations of the logo's L shapes, and a button shuffles them at random. Another makes faces out of dots. Whatever he likes, he takes to Figma.
2. **He designs in Figma, straight in high fidelity.** That's where he compares directions, because it's easier for him to see them there.
3. **He hands a screen to Claude** through Figma's MCP and describes how it should move. From there he adjusts it by talking. Before, he used to draw a storyboard to explain the animation to someone else.
4. **He asks Claude what's missing.** In his app for viewing cameras, odd cases came up, like one that runs on battery or one with no connection. He designed those in Figma.
5. **He keeps what he throws out.** An animation he took out of one section worked in another, about two weeks later.

**Tools:** Claude, Figma and its MCP, Midjourney for images and Cosmos for references.

## Teisanu Tudor · The only UX person at his company

> Prototypes almost daily, and went back to analyzing interviews by hand.

*November 2026. He wrote it on [UX Collective](https://uxdesign.cc/how-do-i-use-ai-as-a-solo-designer-956a3954614e).*

He works at a B2B ecommerce company. He tells what has worked for him and what hasn't.

- **He prototypes almost daily with Claude Code.** He starts with a paper sketch, lays out the screens in Figma and the journey in FigJam. The prototype comes out as an HTML file, and he publishes it in a private space made with Figma Make.
- **He runs usability tests with it.** The prototype works from start to finish, so people go through it their own way. Before a session he swaps the content, for example from clothing to electronics.
- **He went back to analyzing interviews by hand.** Gemini summarized the sessions for him, and two weeks later he remembered very little. Now he pulls out the quotes and the themes on his own, and uses AI to check the writing.
- **He made a skill that gives UX feedback.** It reviews a screen against the team's guidelines. Product and front-end are trying it out, and he makes clear it doesn't replace research with users.
- **For finding a new visual style, AI didn't help him.** He tried Claude Design and Google Stitch, and they strayed a long way from what he'd asked for.

**Tools:** Claude Code, Figma, FigJam, Figma Make, Gemini, Google Meet and Atlassian Rovo.

## Katerina Bulkina · Product designer at UITOP

> Works out the logic first. Then some agents review the screen.

*December 2026. She wrote it in [her newsletter](https://katerinabulkina.substack.com/p/half-a-year-of-designing-in-claude).*

For half a year she's been putting screens together in code. The design system and its documentation stayed in Figma.

1. **She works out the logic first.** She defines which option gets disabled, which criteria can't be combined and which message shows up. Whatever she leaves open, the model makes up.
2. **Claude Code builds the screen.** On one project they matched the Figma library to the code components, and connected Figma to Claude Code through its MCP.
3. **Some agents review it.** On one prototype she used three, one for each role in the product, and they found about 45 problems. The main one was that every piece of data showed up two to four times. There were also numbers nobody had counted.
4. **What she has to repeat becomes a skill.** Claude reads it before putting a screen together.
5. **The decisions are hers.** What the product does and what stays off a screen are questions she no longer leaves to the model.

**Tools:** Claude Code, Figma and its MCP, shadcn, and FeelReal, a free reviewer her team made.

## Belén Beneyto · Product design lead at Shakers

> They discuss only the key screens on the canvas. The rest goes in code.

*November 2026. She told the story in a talk that's on the [Shakers blog](https://blog.shakersworks.com/de-figma-a-codigo-diseno-con-ia), in Spanish.*

In the summer they moved the whole team from Figma to code in one go, and it went badly. They lost the place where everyone left comments, nobody could see the progress and they ended up with more meetings. After fixing it, this is how they work:

1. **They discuss only the key screens on the canvas.** For a sign-up flow, that's four. Odd cases, errors, copy and accessibility get solved in code, with AI.
2. **The prototype comes from a branch of the real code** with test data, and the whole company can open it.
3. **It has a selector with every case.** Whoever reviews it jumps to the one they want to see without going through the whole flow.
4. **The design criteria are written for the agents,** in a `design.md` file. If someone from another area asks for "a tag," their agent knows which component to use.
5. **Design uploads its prototype and the technical team reviews it** before building. Once it's in production, they follow the metrics with Claude connected to Looker and Amplitude.

Before producing anything, she uses a skill that asks her question after question to get clear on what she wants to achieve. She also says design takes longer now, because it's responsible for a bigger part of the work.

**Tools:** Claude, Figma and Code Connect, Looker and Amplitude.

## Alex Cornell · Design Director at Meta

> Prototypes in native code and uses his own version of the app.

*December 2026. He told the story on [Dive Club](https://www.youtube.com/watch?v=2SXW5PuvoiU).*

Muse, Meta's agent, started with a prototype of his that nobody had asked for. Although he isn't an engineer, he put the app together in two or three weeks, with Cursor and Xcode, and showed it working to the leadership team.

1. **He turns it over in his head and puts it in Figma once.** He barely iterates there.
2. **He prototypes in Xcode, with agents.** Before, he'd make one in Figma and another in Origami, and he's dropped both. Since it's native code, he knows that what he designed can be built.
3. **He proves it first and polishes it later.** He wanted each person to be able to arrange their tab bar. A short prototyping session showed him it was possible, and then he took care of the details.
4. **He uses his own version of the app.** It's code he wouldn't put in production, and it lets him try out a whole idea.
5. **He shows it differently depending on who's looking.** To leadership, he told one person's story. The details of the system went to design and engineering.
6. **He tests the first use with users,** because that's where nobody has to imagine they already know the app.

**Tools:** Figma, Xcode, coding agents and Cursor, which is now called Grok Build.

## Derek Briggs · Principal designer at Shopify

> An agent watches what he ships, and his conversations become rules.

*November 2026. He told the story on [Dive Club](https://www.youtube.com/watch?v=r4IW73e6tE4).*

He joins a project for a few months, makes it better and leaves the rules behind so it keeps going well without him.

- **He measures what he ships, with an agent.** He tells it what he wants to watch and the agent checks it daily. In the morning he reads what happened and whether something needs to change right away. Almost always, he decides to wait.
- **He splits the work between agents.** He leans on Codex to analyze data and on Claude to write code. They leave the changes ready and he reviews them.
- **He turns his conversations into rules.** At the end of a long one, he asks for a summary with the questions that changed the result. Another agent moves it into a profile of how he works, so he doesn't have to repeat them.
- **He writes down what he corrects in the code** in the agent's instructions file. He also keeps pruning it, because new models need fewer directions.
- **He shares those rules as skills,** so design and engineering get it right even when he isn't there.
- **He recommends going back to the canvas.** He says an agent repeats what already exists, and that new things still come from adjusting by hand.

**Tools:** Codex, Claude Code and Markdown files with his rules.

## Noah Levin · VP of Design at Figma

> Every night, some agents bring a copy of the product up to date.

*December 2026. He told the story on [Dive Club](https://www.youtube.com/watch?v=qXQ1WzNxicE).*

They're about 70 people in design, and this is how they make Figma:

1. **They start from a lightweight copy of the product.** Every night several agents compare it with the real version and bring it up to date. In the morning they drag it onto the canvas and work on top of it.
2. **One question decides where to prototype:** does the idea need real data or the full code? If it does, an agent in Slack puts together a version for them with its own web address. If it doesn't, the copy is enough, which is the most common case.
3. **They make the prototype first and then choose where to talk about it.** It can be in FigJam, in a presentation or in a spec. They hardly stop to sketch.
4. **They bring prototypes everyone can use to the critique.** One designer puts how far along the idea is at the top, and what feedback she needs. A skill gathers the comments into three groups: do, try and consider.
5. **They combine prompts with adjustments by hand.** He figures that writing prompts is about 40% of the work. They also pull a state of the prototype out as layers and move it themselves.
6. **The handoff file has everything.** The prototype goes at the top, each state below, and a spec that product and engineering write in too. The agents of whoever is coding read it through the MCP.

He says what takes time now is deciding what to do, because many more people prototype.

**Tools:** Figma with code layers and Specs, FigJam, Figma Slides, Slack, GitHub and Zoom.

## Ezra Mechaber · Growth PM at Figma

> Between 60 and 70 PMs work with the same 31 skills.

*November 2026. He told the story on [How I AI](https://www.lennysnewsletter.com/p/how-i-ai-grok-vs-dot-vs-muse-vs-duet).*

- **The whole team uses the same rules.** Between 60 and 70 PMs share 31 skills in one repository, and an automatic check makes sure nobody is working with an old version.
- **An agent looks for the bugs.** It goes into the product with a test account, follows the scenarios on a FigJam board and writes down what fails.
- **A person reviews before anything ships.** Three agents find where people drop off, propose new copy and leave the change ready. Someone reviews it once, and that's where the experiment comes from.

**Tools:** Codex, Claude Code and FigJam.

<!-- /personas -->

## In numbers

[The Design Report 2026](https://designbetter.com/design-report), from Design Better, came out in November with answers from 604 people. Anyone who wanted to could answer it, so take the percentages as a clue. Of the tools this wiki lists, the ones the most people use regularly are Figma (73%), Claude (68%), ChatGPT (43%) and Claude Code (37%).

If you want your workflow to be here, [write to me](#/acerca).
