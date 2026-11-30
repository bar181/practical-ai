# Three ways to use a tool: the level standard

Every Practical AI tool offers up to three ways in. The levels are about **who is using it and
what for**, not about how much set-up it takes. They are not beginner, intermediate and advanced:
an experienced engineer may use Level 1 every day because it is the fastest way to a result.

**Think of it as** a good restaurant. You can taste a dish at the counter today (Level 1), make it
part of your weekly order (Level 2), or take the recipe into your own kitchen (Level 3). It is the
same food each time. Who is eating, and how often, is what changes.

**Experience it, use it, build with it.**

| | Level 1 | Level 2 | Level 3 |
| --- | --- | --- | --- |
| Name | Instant experience | Everyday productivity | Agentic engineering |
| Purpose | Experience it | Use it | Build with it |
| For | Everyone | Business users and their AI assistants | Agentic developers |
| Set-up | None | Once, as needed | As needed |
| How often | Once, or when needed | Every week | Built into a system |
| Value | Shows what it can do | Saves time on recurring work | Extends what a system can do |
| Where | The chat already open, or a demo | A chatbot project, a Gem, a personal AI assistant | A coding agent, a pipeline, an application |
| Built as | Specific to the tool | Specific to the tool | Specific to the tool |

## What is standard, and what is not

The **presentation** is standard, so a visitor knows where everything is on every tool. The
**content and the build** are the tool's own.

| Standard in every tool | The tool's own |
| --- | --- |
| The three level names, their order, and the card's parts: `Level n · name`, a headline, one line, who it is for, one call to action | The headline, the line and the call to action |
| Where each level lives: the README's `## Three ways to use <Tool>`, the website's three cards, `guides/1-instant.md`, `guides/2-business.md`, `guides/3-engineers.md` | The use case, the demonstration and the prompt |
| One metadata file, `_build/site.json`, that the README, the guides and the website follow | How each level is built: a prompt, a saved project, a skill, a script, a server |
| Acceptance criteria and evidence for each level | The criteria themselves, and the runs behind them |

## Each level

**Level 1, instant experience.** The tool's value, now, with nothing to install, configure or
prepare. It is not a quick-start guide. It is a demonstration that does real work: one message in a
chat the person already has open, ideally on something they already made. The README's
`## Try it now` holds its prompt, and the website shows it beside a before-and-after toggle where
one fits. Pass mark: a stranger gets a result worth keeping on the first try.

**Level 2, everyday productivity.** The tool as a standing capability for recurring business or
personal work: a Claude or ChatGPT Project, a Gemini Gem, a personal AI assistant's standing
instructions. Set it up once, then a one-line request is enough. The guide is organised by the
jobs a person repeats, each with its own prompt and a worked example.

**Level 3, agentic engineering.** What an engineer needs to build the tool into an agent, a
pipeline or an application: a skill in the Agent Skills layout, components, templates, scripts, an
API or an MCP server, and an output contract a program can check. It must give real engineering
value beyond installing the Level 2 instructions. Add a server or a plugin only where it removes
recurring work.

**A level that adds nothing is left out.** Do not invent one. Write `"applies": false` and the
reason in `_build/site.json`, leave its guide out, and the README and the website say in one line
why there is no such level.

## The metadata: `_build/site.json`

```json
{
  "name": "Artifact Studio",
  "levels": {
    "1": {
      "title": "Instant artifact transformation",
      "headline": "Enhance something you've already created",
      "line": "See professional design effects in seconds.",
      "audience": "Everyone",
      "use_case": "Enhance a page, report or deck already in your chat",
      "interface": "The chat you already have open",
      "configuration": "none",
      "cta": "Try the instant transformation",
      "prompt": "## Try it now",
      "guide": "guides/1-instant.md",
      "how": "Open the chat where your page, report or deck already is, and send this.",
      "demo": {
        "before": { "src": "_build/img/enhance-before.webp", "alt": "..." },
        "after": { "src": "_build/img/enhance-after.webp", "alt": "..." },
        "caption": "..."
      },
      "acceptance": ["...", "..."],
      "evidence": { "status": "tested", "text": "Who ran it, where and when, and who has not", "runs": ["quality-results/runs/..."] }
    },
    "2": { "...": "the same fields, with guide: guides/2-business.md and no prompt" },
    "3": { "...": "the same fields, with guide: guides/3-engineers.md and capabilities: [{ name, path, what }]" }
  }
}
```

| Field | Rule |
| --- | --- |
| `title` | The use case's name, the tool's own. The level's guide is titled `<Tool>: <title>` |
| `headline`, `line` | The card's heading and its one line. The README's three ways section carries the headline word for word |
| `audience`, `use_case`, `interface`, `configuration` | Who, what for, where, and what set-up. Level 1's `configuration` is `none` |
| `cta` | The card's call to action, a verb first: "Try the instant transformation" |
| `prompt`, `how` | Level 1 only: the README heading whose first code block is the prompt, `## Try it now`, and the one line that says where to send it |
| `guide` | The level's guide in `guides/`. Level 1's guide repeats the prompt word for word |
| `demo` | Level 1, where a before and after fits: two pictures from `_build/img/`, each with alt text, made from a recorded run |
| `capabilities` | Level 3: each thing an engineer gets, with the path that holds it. Every path must exist |
| `acceptance` | Three to six lines this level must meet, each one checkable |
| `evidence` | `status` is `tested`, `partly tested` or `not yet tested`. `text` says who ran it, where, when, and who has not. `runs` link the raw records in `quality-results/` |
| `applies` | `false` only for a level that adds nothing, with `reason` |

`workshop/tools/check_project.py` checks this file against the README, the guides and the folder.
The website reads it at build time, so the cards never drift from the folder.

## Acceptance, for every tool

Each level's own criteria go in `acceptance`. These hold for every tool, and the checker or a
reviewer tests each one.

| Level | The tool passes when |
| --- | --- |
| 1 | One message in a chat already open gives a real result. No install, no account, no file to download first. A fresh session has run the prompt and the run is recorded |
| 2 | It is set up once where the person already works, and then saves time on a job they repeat. The guide is organised by jobs, each with a prompt and a worked example |
| 3 | An engineer gets something they can build on that Level 2 does not give: a skill, components, templates, scripts, an API or a server, and a contract a program can check |
| All | Each level does something different, and all three serve the tool's one job. The README, the guides and the website say the same thing, because they follow `_build/site.json` |

## The rubric

Score each applicable level separately, with evidence, before a tool is approved. A tool does not
pass because it has three guides: each level must deliver distinct value that someone has seen.

| Criterion | Target |
| --- | --- |
| Level 1: immediate value | 95 |
| Level 1: zero configuration | 100 |
| Level 2: practical business value | 90 |
| Level 2: personal assistant usability | 90 |
| Level 3: engineering utility | 90 |
| Level 3: integration flexibility | 90 |
| Differentiation between levels | 95 |
| Consistency with the tool's purpose | 95 |

A level marked `"applies": false` is scored on whether leaving it out was right.

## Where this came from

The owner, Bradley Ross, set these definitions on 30 November 2026. They replace the earlier
reading of the levels as stages of installation (paste a prompt, save a skill, connect a server).
Artifact Studio is the reference: [its metadata](../../artifact-studio/_build/site.json) and
[its README](../../artifact-studio/README.md).
