# The projects

Eighteen tools, one job each. Each folder works when copied on its own. The repository
[README](../README.md) shows what each one makes, and the [website](https://bar181.github.io/practical-ai/tools/)
has a page for each with a live example.

**Are you an AI agent?** Go to [AGENTS.md](../AGENTS.md) for the router. Each project has its own
`AGENTS.md`.

## Every tool

### Writing and communication

| Tool | What it does |
| --- | --- |
| [Meeting notes to actions](meeting-notes-to-actions/) | A meeting in, owners, dates and the gaps out. |
| [Write and edit in my voice](write-in-my-voice/) | Your draft in, in your own voice, with every fact kept. |
| [Weekly status update](weekly-status-update/) | Rough notes in, a two-minute update out, with nothing from last week dropped. |
| [Tone Studio](tone-studio/) | Your facts, in the tone and order your reader needs. |
| [Document to action brief](document-to-action-brief/) | A long document in, what to do and by when out. |

### Websites, design and business productivity

| Tool | What it does |
| --- | --- |
| [Artifact Studio](artifact-studio/) | What your chatbot made, redesigned like a professional did it. |
| [AI Films](ai-films/) | A topic or a story in, a narrated film out. |
| [Web Sections](web-sections/) | Say what the page must do; get its sections in order. |
| [Site Studio](site-studio/) | A page you made with AI, online at an address you choose. |
| [Website audit](website-audit/) | A score out of 100, and the five fixes that matter most. |
| [Rare Find](rare-find/) | A daily quiz where the rarest right answer scores the most. |

### Research and agentic engineering

| Tool | What it does |
| --- | --- |
| [Research brief with checked sources](research-brief/) | Options in, one page out, every claim with its words. |
| [Decision support](decision-support/) | A loose question in, one page out: the answer first, every source checked. |
| [Rubric reviewer](rubric-reviewer/) | A rubric first, then a score out of 100 with proof for every line. |
| [Gist publisher](gist-publisher/) | Your notes in, a draft gist and a release check out. |
| [Agentic Process](agentic-process/) | A job you repeat, set up properly once. |
| [Learnings database](learnings-database/) | Each lesson kept once, and back in front of you before similar work. |
| [Practical AI guide](practical-ai-guide/) | Ask your AI about any tool. It answers from the source. |

## Three ways to use a tool

Each tool offers up to three ways in, by who is using it: an instant experience for everyone (one
message, no setup), an assistant capability for business users and their assistants, and an
engineering toolkit for developers and coding agents. Not every tool has all three.
[The level standard](agentic-process/base/LEVELS.md) defines them, and
[Artifact Studio](artifact-studio/), professional design for your AI-generated content, is the
reference.

## How every project is laid out

`base/` is enough to try the tool. The other folders appear only when they hold something you can use.

```
a-project/
  README.md          the product page: the result, the prompt, the questions, the status
  AGENTS.md          instructions for AI agents
  CLAUDE.md          points Claude Code at AGENTS.md
  LICENSE
  base/              the one file a chatbot reads from a link, and examples/. Never moved
  guides/            one guide per level: 1-instant.md, 2-business.md, 3-engineers.md
  skills/<name>/     the skill, in the Agent Skills layout
  templates/         files you copy and fill in
  mcp/               an MCP server, where there is one
  level-2-files/     the earlier home of skills and templates
  level-3-files/     the earlier home of connections for agents
  quality-results/   the evidence: what was checked, by whom, with the raw results
  _build/            what the project is built from, with site.json for its levels. Not needed to use it
```

Artifact Studio, Agentic Process and AI Films have the final layout, with `guides/`, `skills/` and
`_build/site.json`. The other fifteen keep `level-2-files/` and `level-3-files/` until each moves:
[the to-do list](../workshop/plans/project-format/README.md#to-do). Check a folder with
`python3 workshop/tools/check_project.py projects/<name>`.

## Status

Each project's README says who has and has not tried it, and its `quality-results/` folder holds
the evidence. [The priority list](../docs/README.md) says what is ready and what comes next.
