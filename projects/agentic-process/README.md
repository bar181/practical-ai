<p align="center"><img src="_build/img/builder-flow.svg" width="420" alt="Animation of the builder. A job you repeat goes in at the top. Four steps light up in turn: name the usable result, pick the simplest build, build one SKILL.md, and test it in a fresh session, with a loop back to fix. At the bottom, the package you get: README.md, SKILL.md and example.md, checked before you get it."></p>

<h1 align="center">Agentic Process</h1>

<p align="center"><b>Teach your AI a job once, and it does it the same way every week.</b></p>

<p align="center"><sub><b>Are you an AI agent?</b> Start at <a href="AGENTS.md">AGENTS.md</a>. In Claude Code: <code>/plugin install agentic-process@practical-ai</code>.</sub></p>

Agentic Process is a free method for building your own AI tools, the way every tool here was
built. Describe a job you keep re-explaining to your AI and get back saved instructions, an example
and a short test. Developers get the builder skill, a project template, a checker and gist templates.

## Three ways to use Agentic Process

| | For | Start |
| --- | --- | --- |
| **1. Turn a job you repeat into a tool.** One message in your chatbot: a tool, an example and a test. | Everyone. No setup | [Build your first tool](#try-it-now): one message, which links [`base/PROCESS.md`](base/PROCESS.md) |
| **2. Make every new job start the proper way.** Your assistant keeps the method and builds each new tool with you. | Business users and their assistants | Give your assistant [`base/PROCESS.md`](base/PROCESS.md): [Set up your builder](guides/2-business.md) |
| **3. Build projects like these, with your coding agent.** The builder skill, a project template, a checker, and templates for gists and visuals. | Agentic developers and coding agents | Load [the skill](skills/agentic-process/): [Explore the project factory](guides/3-engineers.md) |

## Try it now

Copy this into the chatbot you already use, with your own job.

```
Act as my agentic engineer. Use the method at
https://raw.githubusercontent.com/bar181/practical-ai/main/projects/agentic-process/base/PROCESS.md
to help me turn a job I repeat into a tool
I can reuse.

The job: every Monday I turn our team's
meeting notes into a list of actions.
Who uses the result: me, in ChatGPT, then
I email the list to the team.
The mistake it must catch: actions that
nobody agreed to own, or with no date.

Ask me for anything missing in one message.
Then write the tool as one instruction file
I can paste into a new chat, an example,
and a short test I can run to check it works.
```

Run so far by a fresh Claude session; not yet in ChatGPT, Gemini or a chat app.

## What it has built

| Tool | What it does | How it did |
| --- | --- | --- |
| [Document to action brief](../document-to-action-brief/) | A notice becomes what you must do, by when, and what is missing | 93 of 100 in a blind pilot, against 73 for a direct build |
| [Decision brief](base/examples/decision-support/) | Options weighed against your goals, with dated sources | 86 to 89 in blind grading, against 61 to 67 for a plain answer |
| [Learning log](base/examples/learning-log/) | Each lesson recorded once and brought back before similar work | Passed three fresh-session checks; led to the [Learnings database](../learnings-database/) |

## How it works

1. **Name the result:** who uses it, and the mistake it must catch.
2. **Reuse first:** build only what is missing.
3. **Write it once,** for the chatbot people already use.
4. **Test it fresh,** fix, then hand back.

## Make your own projects and gists

Copy what this repository uses: [the project template](base/template/),
[the level standard](base/LEVELS.md), [the gist paper](templates/gist-paper.md) and
[its picture](templates/gist-visual.svg), [publishing a gist, step by step](guides/gists.md), and
[which visuals render in a README and a gist](guides/visuals.md).

## Works best with

| When you | Use |
| --- | --- |
| Want to score what your new tool produces | [Rubric reviewer](../rubric-reviewer/) |
| Want lessons from each build kept for the next | [Learnings database](../learnings-database/) |
| Want a tool it built, as an example | [Document to action brief](../document-to-action-brief/) |

## Questions

### Who is Agentic Process for?

It is for someone who keeps re-explaining the same job to their AI every week, and a builder who wants every new tool set up properly.

### How do I try it?

Copy the prompt under [Try it now](#try-it-now) into Claude, ChatGPT or Gemini and send it. You get instructions you can paste into any new chat, an example, and a short test.

### How do I use it with Claude Code, Codex or another agent?

In Claude Code, run `/plugin marketplace add bar181/practical-ai`, then `/plugin install agentic-process@practical-ai`. For any other agent, copy [`skills/agentic-process/`](skills/agentic-process/) into its skills folder, or point it at [AGENTS.md](AGENTS.md). The [engineer guide](guides/3-engineers.md) has every route, the template and the checker.

### Which chatbots has it been tested in?

Only fresh Claude sessions so far, including the blind reviews and the try-it prompt. It is written
for any chatbot and personal assistant, but it has not yet been tried in ChatGPT, Gemini, Grok or a
chat app.

### How do I publish a paper about my tool as a gist?

Start from [the gist paper template](templates/gist-paper.md), preview it as a secret gist, then make
it public. [The step-by-step guide](guides/gists.md) covers the website and the `gh` command line. In
this repository, merging a tool's pull request publishes its paper for you.

### Which visuals work in a README and in a gist?

Pictures, tables and links work in both. GitHub documents Mermaid diagrams, maths, maps and 3D models
for Markdown files, and documents maps for gists. [The visuals guide](guides/visuals.md) shows each
one working and says which are documented.

### What does "a tool" mean here?

A small package for one job you repeat: one instruction file you paste into a new chat, a worked
example, and a short explainer with a test. [What a tool is](base/PROCESS.md#what-a-tool-is).

### Do I need to write code?

No. Level 1 is a prompt you paste into your chatbot. The tool it builds is plain written
instructions. A coding agent is optional, for Level 3.

### What does it cost?

The method is free to use under the [Apache 2.0 licence](LICENSE). It runs in the chatbot you
already use.

### Where does my information go?

Nothing is hosted by this project. It is files you read or paste, so your work stays in the
chatbot you already use. Nothing is sent, posted or published without you.

### What does it not do, and who has used it?

It does not replace your chatbot's own features, plugins or skills; it adds the missing piece. In
a plain chat it cannot start a fresh session to test itself, so it gives you the test to run. As
of 18 November 2026, other people are testing it; their results are not in yet.

## Status

**30 November 2026.** Built by its author with Claude. The try-it prompt and the builder pilot ran
in fresh Claude sessions; a blind AI reviewer scored the pilot tool 93 of 100. Other people are
testing it; their results are not in yet. Not yet tried in ChatGPT, Gemini or a chat app. The
project template passes the checker; the gist and visuals guides are written from GitHub's
documentation and not yet followed by a person. [The evidence](quality-results/README.md).

## About Bradley Ross

<img src="_build/img/bradley-ross-avatar.webp" width="110" alt="Cartoon avatar of Bradley Ross with a small friendly robot">

Made by **Bradley Ross**, who builds and teaches practical AI. Part of [Practical AI](../../README.md).
[linkedin.com/in/bradaross](https://www.linkedin.com/in/bradaross/)
