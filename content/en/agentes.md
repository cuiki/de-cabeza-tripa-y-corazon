# Take the system to your agents

This whole wiki is also packed so your agents can read it. It's four **skills**: folders with instructions that an agent opens when it needs them. They carry the same rules and templates you read here, so you and your agent work with the same thing.

## The four skills

| Skill | What it's for | Try it with |
| --- | --- | --- |
| **the-table** | Who decides each topic, what an agent can do solo and how it asks you for a call | *"Set up my team's table"* |
| **head** | What's worth building, and with what evidence | *"A customer asked for an Excel export. Is it worth it?"* |
| **guts** | Taking an initiative all the way, from the kick-off to the close | *"What's this missing before we can release it?"* |
| **heart** | Auditing what an agent did, writing rules and growing with the rubrics | *"Audit this report before I approve it"* |

Start with **the-table**. The other three work without it, and work better once it exists.

They're also available in Spanish, with their Spanish names. How to install those is on [this same page, in Spanish](https://cuiki.github.io/de-cabeza-tripa-y-corazon/para-tus-agentes/).

## How to install them

### In Claude, on the web or on your computer

1. In Claude, open **Plugins** in the menu on the left. Depending on your account, it may be inside **Explore** or be called **Customize**. On the web you can go straight to [Plugins](https://claude.ai/customize/plugins).
2. Press **Add** and choose **Add marketplace**.
3. Choose **Add from a repository** and paste `cuiki/de-cabeza-tripa-y-corazon`.
4. Two plugins show up: `head-guts-heart`, in English, and `cabeza-tripa-corazon`, in Spanish. Open yours and press **Add**. All four get installed.
5. In a new chat, type `/` and look for `the-table`, or ask for it in your own words.

To get a new version, go back to **Plugins**, find `de-cabeza-tripa-y-corazon` among your marketplaces and press **Check for updates**.

If the account belongs to your company, whoever manages it may have to turn that option on. If you don't see it, [download the ZIP](https://github.com/cuiki/de-cabeza-tripa-y-corazon/raw/main/dist/head-guts-heart.zip), don't unzip it, and upload it with **Add** and **Upload plugin**. That copy stays on the version you uploaded: to change it, upload the ZIP again.

### In Claude Code

```
/plugin marketplace add cuiki/de-cabeza-tripa-y-corazon
/plugin install head-guts-heart@de-cabeza-tripa-y-corazon
```

To get a new version, paste this into your Terminal and open Claude Code again:

```
claude plugin update head-guts-heart@de-cabeza-tripa-y-corazon
```

It can also do it on its own. Type `/plugin`, go to **Marketplaces**, open `de-cabeza-tripa-y-corazon` and turn on **auto-update**.

### In Codex, Grok Build (formerly Cursor) and other agents

With [skills.sh](https://skills.sh). It asks which agents you want them in:

```
npx skills@latest add cuiki/de-cabeza-tripa-y-corazon -g --skill the-table head guts heart
```

To get a new version:

```
npx skills@latest update the-table head guts heart -g
```

### Without installing anything

Paste this into your agent's instructions, whichever agent it is. It's the minimum for it to respect the table:

```
We work with the Head, Guts & Heart system.

1. The call belongs to a person, by name. You prepare, build and review.
2. Do something without asking me only if it can be undone today, a mistake
   would affect few people and there's a written rule to check it against.
   All three.
3. Money, personal data and anything legal always need my call.
4. When you need a call from me, tell me what it's based on, what it commits
   us to, who it affects and what you recommend. Put them all in one message.
5. What you generate doesn't count as evidence. Every conclusion carries the
   link to its source.
6. When you finish, write down what you did, what you decided without asking,
   what you left out and how to undo it.
```

The [templates](#/plantillas) can also be copied with a button, and every page has a way to open it in Claude or in ChatGPT.

## What a skill doesn't do

**It doesn't put a lock on the agent.** It explains how to work, and the agent can skip it. If you really don't want it to move money, delete data or write to your users, take away its permission in the tool where it works.

**It doesn't replace the audit.** An agent with good instructions makes mistakes too. Review everything at first and then a sample, with the [guide](#/guias/auditar-a-un-agente).

**It doesn't approve anything.** If one day an agent tells you something is already approved, ask it who made the call.

They're text files. Open them before you install them, these and anyone else's.

## If you use Fiel

[Fiel](https://github.com/cuiki/fiel) keeps a project's decisions and context so any session can read them. If you already have it, these skills recognize it: calls get written down in its decision log and no second log is opened. If you're the only one deciding, they don't ask you to set up the table either. Internal work you've already asked for, they do, and you confirm it afterwards. How they work together is in the [Overview](#/sistema).

## How tested it is

It's version 0.3. The content is complete, and it's missing the most important part: a team that uses it and says what happened. If you install it, [write to me](#/acerca) about what helped, what got in your way and when you uninstalled it.
