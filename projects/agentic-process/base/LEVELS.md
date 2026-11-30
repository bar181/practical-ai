# Three ways to use a tool: the level standard

Every Practical AI tool offers up to three ways in. The levels are about **who is using it and
what for**, not about how much set-up it takes. They are not beginner, intermediate and advanced:
an experienced engineer may use Level 1 every day because it is the fastest way to a result.

**Think of it as** a good restaurant. You can taste a dish at the counter today (Level 1), have it
on your standing order every week (Level 2), or take the recipe into your own kitchen (Level 3). It
is the same food each time. Who is eating, and how often, is what changes.

Together the levels make three offerings: **a library of instant AI experiences**, **a capability
library for business and personal AI assistants**, and **an engineering toolkit for agentic
systems**. That split drives the website, the repository, each project and the daily builder.

| | Level 1 | Level 2 | Level 3 |
| --- | --- | --- | --- |
| Name | Instant experience | Assistant capability | Engineering toolkit |
| The offering | A library of instant AI experiences | A capability library for AI assistants | A toolkit for building agentic systems |
| For | Everyone | Business users and their assistants: ChatGPT, Claude, Gemini, Grok, GrokBot, Muse and others | Agentic developers and coding agents: Claude Code, Codex and others |
| Set-up | None | Once, where the assistant keeps instructions | As needed |
| How often | Once, or when needed | Every week | Built into a system |
| What it gives | The wow: a real result from one message | The full capability, invoked in plain words | Modular parts a program can call and check |
| The link points at | One file that does the one instant job | The assistant's standing instructions | The skill and its scripts |

**Not every tool has all three.** A level that adds nothing is left out, with the reason. Do not
invent one.

## Each level

**Level 1, instant experience: the "try it now".** One message, no extra instructions, no setup,
and a result that makes someone sit up. It works on something the person already has, or runs a
whole process on one command. For example: turn a Markdown file into a professional page with
front-end craft and photo effects; take a business request through every step of a process from
one sentence; score a piece of work against a rubric. The prompt links to **one file built for that
one job**, small and decisive, not to the whole method. A careful result that looks almost the same
as the input fails Level 1, however correct it is.

**Level 2, assistant capability: the full functionality for business users and their AI
assistants.** A capability the assistant keeps, not a saved prompt. The person sets it up once in a
Claude or ChatGPT Project, a Gemini Gem, Grok, or a personal assistant such as GrokBot or Muse, then
asks in plain words, without naming the tool. It covers the recurring jobs: making new work,
keeping a brand consistent, updating an earlier output, writing professional communications. It
ships as **portable standing instructions** that fit an assistant's instruction box, with the full
method as a file or knowledge, a list of the plain-language commands it answers, and **test scripts**
a person can run on each platform.

**Level 3, engineering toolkit: for developers and coding agents.** Modular parts an engineer can
reuse one at a time: a portable skill in the Agent Skills layout, scripts with exact behaviour
(checkers, converters), components, reference implementations and integration notes, with an output
contract a program can check. Plugins and MCP servers are optional ways to distribute or connect
the parts, never the definition of Level 3.

## How a project shows its levels

**At the top of the README,** right after the one-paragraph answer to "What is it?", comes
`## Three ways to use <Tool>`: one row per level, each with who it is for and the one link that
starts it, chosen for that use case. Level 1's row leads to `## Try it now`, the next section, which
holds the prompt. The website shows the same three cards under its first screen. Both read the
words from one file, `_build/site.json`.

| Standard in every tool | The tool's own |
| --- | --- |
| The three names, their order, the card's parts (`Level n · name`, a headline, one line, who it is for, one call to action) and the section at the top of the README | The headline, the line, the call to action and the demonstration |
| Where each level lives: Level 1's file and `## Try it now`, Level 2's standing instructions and `guides/2-business.md`, Level 3's skill and `guides/3-engineers.md` | What each file does, and how it is built |
| One metadata file, `_build/site.json` | The use cases, the commands, the platforms and the acceptance lines |
| Validation in three layers, recorded per level | The runs behind it |

## Validation, in three layers

A level is claimed only with **functional evidence**: someone ran it and looked at the result.
Keep the three layers apart; each answers a different question.

| Layer | The question | How it is checked | Who |
| --- | --- | --- | --- |
| Structure | Is it laid out as the standard says? | `workshop/tools/check_project.py`: the files, the metadata, the README's sections, the guides' titles, the links | A script, on every change |
| Function | Does it do the job? | Recorded runs in fresh sessions, with the tool's own checks on the result (for Artifact Studio: every word, picture and working part kept, and the output contract met) | A fresh AI session or a person, then a script |
| Quality | Would the person be glad of it? | A reviewer who did not build it scores the result against the level's bar, with captures, and says what falls short | A separate reviewer; a person has the last word |

A structural pass is not a functional pass, and a functional pass is not a quality pass. Record each
in `quality-results/` and summarise each in the level's `evidence`.

**Platforms are intended or tested, never assumed.** For Level 2, list each platform the tool is
written for, and for each whether it has been **tested** (a person or session ran the test script
on that platform), **simulated** (an AI session followed the same instructions outside the
platform), or **not tested**. Name the tests a person must run, and leave their results blank until
they do.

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
      "use_case": "Redesign a page, report, training document or dashboard already in your chat",
      "interface": "The chat you already have open",
      "configuration": "none",
      "cta": "Try the instant transformation",
      "how": "Open the chat where your page already is, and send this.",
      "prompt": "## Try it now",
      "link": "base/INSTANT.md",
      "guide": "guides/1-instant.md",
      "demos": [{ "name": "A report", "before": { "src": "...", "alt": "..." }, "after": { "src": "...", "alt": "..." }, "href": "..." }],
      "acceptance": ["...", "..."],
      "evidence": { "status": "partly tested", "text": "...", "function": "...", "quality": "...", "runs": ["quality-results/runs/..."] }
    },
    "2": {
      "...": "the same fields, with link: the standing instructions, guide: guides/2-business.md",
      "commands": [{ "say": "Make this look professional", "do": "Enhance it" }],
      "platforms": [{ "name": "ChatGPT", "kind": "chatbot", "tested": "not tested", "note": "..." }]
    },
    "3": { "...": "the same fields, with link: the skill folder, guide: guides/3-engineers.md, capabilities: [{ name, path, what }]" }
  }
}
```

| Field | Rule |
| --- | --- |
| `title` | The use case's name. The level's guide is titled `<Tool>: <title>` |
| `headline`, `line`, `cta` | The card's heading, its one line and its call to action. The README's three ways section carries each headline word for word |
| `audience`, `use_case`, `interface`, `configuration` | Who, what for, where, and what set-up. Level 1's `configuration` is `none` |
| `link` | The one file that starts this level, chosen for its use case. Level 1's prompt links to it as a raw GitHub address |
| `prompt`, `how` | Level 1: the README heading that holds the prompt, `## Try it now`, and the line that says where to send it |
| `demos` | Level 1: before and after pictures from recorded runs, each with alt text, and the live page |
| `commands` | Level 2: what a person says in plain words, and what the assistant does |
| `platforms` | Level 2: each target, with `tested` as `tested`, `simulated` or `not tested` |
| `capabilities` | Level 3: each part an engineer can use on its own, with the path that holds it. Every path must exist |
| `acceptance` | Three to six lines this level must meet, each one checkable |
| `evidence` | `status` is `tested`, `partly tested` or `not yet tested`. `text` says who ran it and who has not. `function` and `quality` give the two layers above once anything has run. `runs` link the raw records |
| `applies` | `false` only for a level that adds nothing, with `reason` |

## Acceptance, for every tool

| Level | The tool passes when |
| --- | --- |
| 1 | One message in a chat already open gives a striking, real result, with no extra instructions. Recorded runs on at least two different inputs, each checked for function, and a reviewer judged the result worth keeping |
| 2 | Set up once where the person already works, it answers plain-language requests for the recurring jobs. Portable instructions, a command list and test scripts ship with it, and every platform is marked tested, simulated or not tested |
| 3 | An engineer gets parts that work alone and that Level 2 does not give: a portable skill, scripts with exact behaviour, components and a contract a program can check, each with a test or a recorded run |
| All | Each level does something different, and all serve the tool's one job. The README, the guides and the website follow `_build/site.json` |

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

The owner, Bradley Ross, set these definitions on 30 November 2026 and refined them the same day:
the three offerings, Level 1 as the wow from one message, Level 2 as an assistant capability for
chatbots and personal assistants, Level 3 for developers and coding agents, validation in three
layers, and platforms marked intended or tested. They replace the earlier reading of the levels as
stages of installation. Artifact Studio is the reference: [its metadata](../../artifact-studio/_build/site.json)
and [its README](../../artifact-studio/README.md).
