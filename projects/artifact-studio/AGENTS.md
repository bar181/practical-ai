# Artifact Studio: instructions for agents

You are here because a person wants a web page, a slide deck or a social post picture made from
their own content, and wants it to look designed. This file is written for you, and it is dense on
purpose. People start at the [README](README.md), which is short, and at the three
[guides](guides/), one for each level. Send a person there; do not paste this file to them.

## Three ways to use it

The levels are about who is using it, not how much set-up it takes. Their definitions, the cards'
words and the evidence for each are in [`_build/site.json`](_build/site.json); the standard is
[the level standard](../agentic-process/base/LEVELS.md).

| Level | Who | The request looks like | Start from |
| --- | --- | --- | --- |
| 1. Instant experience | Everyone | "Enhance my existing artifact", "make this look professional": a page, report, training document or dashboard already in the chat | [`base/INSTANT.md`](base/INSTANT.md) and its kit. The guide is [`guides/1-instant.md`](guides/1-instant.md) |
| 2. Assistant capability | Business users and their assistants: ChatGPT, Claude, Gemini, Grok, GrokBot, Muse | A recurring job in plain words: create, update last month's, use our brand, write and design an email | [`base/ASSISTANT.md`](base/ASSISTANT.md), with [`base/AI-INSTRUCTIONS.md`](base/AI-INSTRUCTIONS.md) as its file. The guide is [`guides/2-business.md`](guides/2-business.md) |
| 3. Engineering toolkit | Agentic developers and coding agents | The skill, the checkers, the kit or the library inside their own system | [`skills/artifact-studio/`](skills/artifact-studio/), with `scripts/check_contract.py` and `scripts/check_preservation.py`. The guide is [`guides/3-engineers.md`](guides/3-engineers.md) |

## Hand off to another project when

Artifact Studio is the design step. Check this table before you start.

| The person mainly needs | Hand off to | Then |
| --- | --- | --- |
| The words in a tone: a pitch, a one-pager, a story | [Tone Studio](../tone-studio/AGENTS.md) | Design the words it returns. Do not rewrite them |
| The sections of a site or page laid out, or a social post size | [Web Sections](../web-sections/AGENTS.md) | Keep its sections and their order. Design around them |
| The page online: a shared link, GitHub Pages, their own domain | [Site Studio](../site-studio/AGENTS.md) | Hand over the one HTML file. A person publishes |
| A check of a live website | [Website audit](../website-audit/AGENTS.md) | Nothing here |

If they hand you words or sections from either, keep them and design around them.

## The path

Take the first of these that you can do.

| You can | Do this |
| --- | --- |
| Load skills | Load [`skills/artifact-studio/SKILL.md`](skills/artifact-studio/SKILL.md) and follow it. It is the whole procedure, with reference cards it reads when needed |
| Call MCP tools, and the `artifact-studio` server is connected | Call `studio_overview`, then `recommend`. To redesign an existing page, call `get_instant_kit`, then check with `check_preservation` and `check_contract`. [`mcp/README.md`](mcp/README.md) lists every tool |
| Neither | Read [`base/AI-INSTRUCTIONS.md`](base/AI-INSTRUCTIONS.md). It is the same procedure in one file |
| Redesign something that already exists, in any of the above | Follow [`base/INSTANT.md`](base/INSTANT.md): keep every word, picture and working part, and make the change obvious with the kit. If you can run code, check the result with `skills/artifact-studio/scripts/check_preservation.py` and `check_contract.py` |

Whichever you use, the steps are the same: find out the job, the reader and the shape; choose a
template, a voice and a look and say why in one line; build one self-contained file from the
person's content only; check it; return it with the delivery note below.

## Where things are

| You need | Read |
| --- | --- |
| A complete small file to copy and fill, for a deck or a social picture | [`skills/artifact-studio/assets/starters/`](skills/artifact-studio/assets/starters/) |
| How to show a social post, an email or a blog as its audience will see it | Moved to [Web Sections](../web-sections/AGENTS.md) on 21 November 2026: its post previews page and reference |
| The skeleton every page is built on | [`page-skeleton.html`](skills/artifact-studio/assets/page-skeleton.html) |
| Which effect fits which job, including the cinematic effects | [`effects-index.md`](skills/artifact-studio/references/effects-index.md) |
| The rules, and the cards for each recipe, voice and look | [`skills/artifact-studio/references/`](skills/artifact-studio/references/) |
| Every template with its fit scores, and reference code for each | [`mcp/library/`](mcp/library/): `index.json`, `sources/` and `svg/` |
| Every template, voice and effect, open in a browser | [`showcase.html`](showcase.html) (photo, scroll and cinematic effects, layouts, social picture sizes, voices) and [`components.html`](components.html) (pages, decks, parts, design ideas, the picker, the skill). Live at https://bar181.github.io/practical-ai/artifact-studio/showcase.html and https://bar181.github.io/practical-ai/artifact-studio/components.html |
| What to tell a person who asks how to use it | [`guides/1-instant.md`](guides/1-instant.md) (one message on a page they already have), [`guides/2-business.md`](guides/2-business.md) (set it up once, then five jobs, each with the request that made its worked example) and [`guides/3-engineers.md`](guides/3-engineers.md) (the skill, the MCP server and this contract, for a coding agent) |
| What a good result looks like | [`base/examples/`](base/examples/): one worked example for each voice, for photo effects and for a report. Each shows the prompt, the sample input and the finished page. [`before-after/`](base/examples/before-after/) is one lesson the author made for a client three ways (plain, teacher, story) from one source, with that source |
| The person's standing preferences | A file named `preferences.md`, if they have one. The template is [`templates/preferences.md`](templates/preferences.md) |
| Designs the person liked, in their own words | [`mcp/inspiration/`](mcp/inspiration/), or call `list_inspiration` |

## Inputs you can expect

| Input | Form | If it is missing |
| --- | --- | --- |
| Content | Notes, a document, a spreadsheet, a transcript, a link | Ask for it. Do not write a page from nothing |
| Media | Photos, a logo, a chart image, a video link | Build without. Never use a stock image as if it were theirs |
| Preferences | `preferences.md` | Use the defaults for the template |
| Request | A sentence, or a template id from the index | Choose with the rules above and say what you chose |

## Output contract

Return two things.

1. **One HTML file.** Self-contained, phone first, readable with motion off and with scripts off.
2. **A delivery note** with these four headings, in this order.

```
Chose: <template>, <voice>, <look>. <one line on why, if you chose>
Assumed: <each assumption, one per line, or "nothing">
Missing: <every gap, one per line, or "nothing". Say which are marked [needs: ...] on the page>
Check before sharing: <the numbers, names and claims a person must verify>
```

## Rules that never bend

1. No invented facts. A gap that would mislead the reader is marked `[needs: ...]` on the page.
   Every gap is listed in the delivery note.
2. A voice is a style. Never attribute words to the person who inspired it.
3. Every company, person and figure in the templates is invented, except on the visionary page,
   which is about this repository and names its author. Adapt the pattern and never
   carry the example content into the person's page.
4. When the person shows you a design they like, record the idea in your own words. Do not copy
   its text, pictures, logo, characters or code.
5. Stop before anything is posted, sent or published. A person decides.

## How the folder is laid out

| Folder | Holds |
| --- | --- |
| [`guides/`](guides/) | For people, one guide per level: `1-instant.md`, `2-business.md`, `3-engineers.md` |
| [`base/`](base/) | The files a chatbot reads from a link: `INSTANT.md` (Level 1), `ASSISTANT.md` (Level 2) and `AI-INSTRUCTIONS.md` (the whole method); the worked examples, with the Level 1 runs live in `examples/instant/`; and the lesson plan. Prompts in use link here: never move it |
| [`skills/artifact-studio/`](skills/artifact-studio/) | The skill, in the Agent Skills layout: `SKILL.md`, `references/`, `assets/` (with the instant kit), `scripts/` (the two checkers and their tests), `evals/` |
| [`templates/`](templates/) | Files a person copies and fills in: `preferences.md`, `design-spec.md` (colours and type) and `content-brief.md` (who one page is for) |
| [`mcp/`](mcp/) | The MCP server and the library it serves |
| [`quality-results/`](quality-results/), [`_build/`](_build/) | The evidence, and what everything is built from |

**Where a new file goes**

| A new | Goes in |
| --- | --- |
| Worked example, made by a fresh session from its prompt | `quality-results/runs/<date>-<name>/`, then the build wraps it into `base/examples/` |
| File a person fills in | `templates/` |
| Card, starter or rule the skill reads | `skills/artifact-studio/references/` or `assets/`, then rebuild |
| Template, effect or component for the library | `_build/views/` or `_build/svg/`, then rebuild |
| Guide for a level | `guides/1-instant.md`, `2-business.md` or `3-engineers.md`, named in `_build/site.json` |
| Picture for the README or the website | `_build/img/` |
| Record of a check | `quality-results/README.md`, with its raw output in `quality-results/runs/` |

The repository's [`.claude-plugin/marketplace.json`](../../.claude-plugin/marketplace.json) lists the skill
folder as a plugin, so `/plugin install artifact-studio@practical-ai` installs it in Claude Code.

## To change the README or a guide

The README is the product page for people: the result first, the three ways to use it, the Level 1
prompt, then the questions as plain headings, late, and one status paragraph. Keep it under 450
words above the Questions section, outside the prompt; `check_project.py` enforces that. Detail
belongs in a guide or in this file.

Change a level's words in [`_build/site.json`](_build/site.json) first, then the README and the
guide. `check_project.py` fails when the README's three ways section lacks a level's headline, a
guide's title is not `Artifact Studio: <the level's title>`, or the Level 1 guide does not repeat the
prompt under `## Try it now` word for word. The website reads the file, the prompt and the guides at
build time. Change a prompt only with a fresh run to back it, record the run in the level's
`evidence`, and say so in the status.

## To change the library

Edit the files in [`_build/`](_build/), run `python3 _build/build.py`, and check that
the two master pages, `showcase.html` and `components.html`, and the files in `base/examples/` open. Never edit a generated file. Each one says so at the top.

## Known limits

- A second agent ran the skill end to end on 16 November 2026 and an agent built a page from the
  MCP tools alone. Both worked and both reported friction; the logs are in
  [`quality-results/runs/`](quality-results/runs/). Read `friction.md` there before you trust a rule
  that looks odd.
- Level 1 ran in fresh AI sessions on three invented artifacts in three rounds on 30 November
  2026, scored by a separate AI reviewer; Level 2 ran only in a simulated assistant. Claude, ChatGPT,
  Gemini, Grok, GrokBot and Muse are not tested until a person runs the scripts in
  [`quality-results/level-2-tests.md`](quality-results/level-2-tests.md). No person has tried any level.
- The MCP server has not been tried inside a desktop assistant, and it is not hosted. The two master
  pages and the worked examples are published to GitHub Pages by `.github/workflows/pages.yml`.
