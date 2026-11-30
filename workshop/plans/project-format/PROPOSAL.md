# Proposal: the final website and project structure

For the owner's approval. Written on 29 November 2026 by an AI coding session, after an independent
evaluation of the website, the root README, the Artifact Studio README, the project folder and the
three guides. The scores, the before-and-after captures and the findings are in
[`sprint-review.html`](sprint-review.html). Nothing here is merged or published until it is approved.

**Think of it as** a franchise manual. Every shop looks and works the same, so a customer knows
where everything is in any of them, and a new shop opens from the manual, not from memory.

**The scores.** Two fresh AI reviewers scored the starting version at 77.8 out of 100; two more,
with the same brief, scored the version on this branch at 82.3. The website rose from 77.9 to 82.7,
the root README from 80.2 to 85.5, the Artifact Studio README from 81.6 to 85.6, the guides from
80.8 to 85.8, and the project folder from 68.4 to 72.0. The target, 90 with no area under 80, is not
met: the folder is held back by two hand-kept copies of one procedure and two layouts across sixteen
projects, which decisions D1, D12 and D13 and the migration address. No person has scored it.

**In one minute:** keep the structure Artifact Studio already has, because the evaluation found the
problems are in the details, not the shape. Fix the details on the reference project now. Then, once
approved, write the same shape into the builder template and the checker, prove it with one test
project, and move the other fifteen projects in four waves.

## 1. The website

No new pages and no changed addresses. Every current address keeps working.

| Address | The page's one job | Its parts, in order |
| --- | --- | --- |
| `/` | Who Bradley is, for a business reader checking how advanced he is | Name and role; the record in one line; three doors (AI research, agentic architecture, the tools as proof); the research in brief; roles; questions; contact for research partners |
| `/research/` | Show the research and where the line is between open and closed | The work in brief; what it shows; the background; questions; contact |
| `/tools/` | Every tool, each with a picture of what it makes | The promise beside six outputs; sixteen cards in three groups; one starter prompt; the idea in three points; questions |
| `/tools/<name>/` | One tool, from value to a first try in one screen | The output first; what it is in 40 to 60 words; why it matters; how it works; works best with; two calls to action (the prompt, and the details for you and your agents); questions; then tabs for the guides and examples |
| `/about/` | Career and credentials | Unchanged |

Budgets the owner set: a tool page 400 to 800 words; home, Research and the tools page 300 to 600.

## 2. One project folder

```
projects/<name>/
  README.md          for people: the product page, the same order as the website page
  AGENTS.md          for agents: the entry point, the output contract, the rules, where things are
  CLAUDE.md          one line: follow AGENTS.md
  LICENSE            Apache 2.0
  guides/            one per level: 1-instant.md, 2-business.md, 3-engineers.md, where each applies
  skills/<name>/     SKILL.md, the source of the instructions, in the Agent Skills layout
  base/              the stable public addresses that prompts and links use; never moved
    examples/        one worked example at least, invented data, labelled as invented
  templates/         optional: files a person copies and fills in
  scripts/           optional: a step that needs exact behaviour, such as a checker
  mcp/               optional: an MCP server, with a README.md
  quality-results/   README.md: what was checked, by whom, and what was not; paper.md for a daily draft
  _build/            what the pictures and generated files are made from; img/ holds the pictures
```

What each rule protects:

| Rule | Why |
| --- | --- |
| `skills/<name>/SKILL.md` is the one source of a tool's instructions | Claude Code, Codex and the open skills installer look there; the folder name is the skill's name |
| A project made before this standard keeps `base/SKILL.md` as an exact copy, checked by `check_project.py` | Prompts in use link to that address. A new project's prompt links to `skills/<name>/SKILL.md` and has no copy |
| `base/` never moves | Its addresses are public |
| The prompt lives under `## Try it now` in the README; the quick start repeats it word for word | The website copies it from there, and one heading means no special cases |
| The questions live under `## Questions` in the README, as `### question` headings | The website and search engines read them from there |
| Generated files say so at the top | Nobody edits the copy instead of the source |

## 3. Registering a project

Today a new tool touches about thirteen places: the root README, the root `AGENTS.md`,
`docs/README.md`, `workshop/plans/README.md`, `llms.txt`'s order, the marketplace file, a tile, and
six files of the website. That is where an unattended builder is most likely to slip.

**Proposed, for decision D1:** each project carries its website card in one file,
`_build/site.json` (the promise, the first-screen captures, why it matters, works best with). The
website reads it at build time, as it already reads the prompt, the guides and the questions. The
tool count is counted, not typed. Registering a tool then means: the project folder, one tile, and
one line in each of the three lists people read (root README, root `AGENTS.md`, `docs/README.md`),
plus the marketplace entry. `check_project.py` checks every one.

## 4. After approval

1. Write this shape into the builder template (`projects/agentic-process/base/template/`) and the
   builder skill, and teach `check_project.py` the final layout: required files, the README order,
   the questions, the guides, the skill folder, the marketplace entry and the site card.
2. Make one test project from the template, run every check on it, and delete it or keep it as the
   template's worked example, as the owner prefers.
3. Move the other fifteen projects in four waves (the [migration plan](#6-migration-plan)).
4. Point the daily builder's scheduled task at the template and the checker, and retire the second
   copy of its prompt that has drifted from the live one.

## 5. What changed in the reference on this branch

Every change answers a finding of the independent evaluation, and none changes the architecture.

| Finding | Change |
| --- | --- |
| Three procedures for one job, and a second `SKILL.md` named `artifact-studio` | The one-file edition's source is `_build/ai-instructions.md`; the server's copy is `mcp/library/skill/method.md`, with no skill header. One `SKILL.md` remains |
| No plugin manifest | `skills/artifact-studio/.claude-plugin/plugin.json`; the marketplace and the plugin validate, and the plugin installs in a clean Claude Code |
| Evidence mixed into `_build/` | The run logs are in `quality-results/runs/` |
| The lesson plan had left `base/` | Back at `base/TEACH-IN-30-MINUTES.md`; `base/README.md` says what `base/` holds and why it never moves |
| Business prompts copied as fragments; long lines on a phone | One complete, wrapped prompt per job |
| The MCP setup and the output contract in two places each | The engineer guide links to the one copy of each |
| Guides only link forward | Each ends with links to the other guides, the README and the website |
| The summary twice in every README | Stated once near the top; the website and structured data read it from there |
| The promise twice at the top; the prompt button second | The title card carries the promise; "Try it with one prompt" is the first, filled button |
| The agent pointer near the end | Under the buttons, in both READMEs |
| "In use" with nothing behind it | Worded as the evidence pages word it: reported by Bradley, with no results recorded |
| "Practical AI", "tools" and "projects" for one thing | "Tools" in the website's navigation and buttons, and in the README's button |
| The hero text faded in late on desktop | Visible from the first paint; only the title's words rise |
| No product on the home page's first screen; a long scroll quote | Three real outputs under the buttons; the quote is one line in the research section |
| Tabs cut off on a phone; the prompt folded away | Tabs wrap; the prompt shows in a box that scrolls |
| Three tools showed a generic star | Each has its own drawing |

## 6. Migration plan

One project per pull request, each one checked the same way. `base/` never moves; each project keeps
`base/SKILL.md` as an exact, checked copy of `skills/<name>/SKILL.md`.

| Wave | Projects | What is special |
| --- | --- | --- |
| 1 | Tone Studio, Web Sections | The rest of the design set; seven tone captures and the section library already exist |
| 2 | Meeting notes to actions, Write and edit in my voice, Document to action brief | The three starting tools on the website; small level folders that become `templates/` |
| 3 | Website audit, Site Studio, Learnings database, Practical AI guide, Research brief, Decision support | Decision support's seven step skills move to `skills/`; Learnings database's own plugin joins the marketplace; Website audit's checker moves to `scripts/` |
| 4 | Rubric reviewer, Weekly status update, Agentic Process, Rare Find | Agentic Process holds the template itself; Rare Find's chat packs stay where prompts link to them |

For each project: write the guides that apply; move the skill to `skills/<name>/` and keep the
`base/` copy; move level-folder files to `templates/`, `scripts/` or `mcp/`; add the marketplace
entry; write `_build/site.json` (if D1 is approved); make the README follow the order; run
`check_project.py`, `check_links.py`, the site build and the accessibility check.

## 7. Decisions for the owner

| # | Decision | Recommended |
| --- | --- | --- |
| D1 | Each project carries its website card in `_build/site.json`, read by the website | Yes: one place to register a tool, inside the folder that owns it |
| D2 | New projects link their prompt to `skills/<name>/SKILL.md` and have no `base/SKILL.md` copy | Yes: no second copy for new work; old projects keep theirs |
| D3 | The old `level-2-files/` and `level-3-files/` addresses: no forwarding notes | Yes: prompts link into `base/`, which does not move; the old folder links were for people browsing GitHub |
| D4 | The test project: delete after the checks pass, or keep it as the template's worked example | Keep it inside the template folder as the example, not as a seventeenth tool |
| D5 | The daily builder builds into `projects/<name>/` in the final layout, not `docs/<name>/` | Yes, with the checker as its gate; drafts stay marked "Draft" until the owner merges |
| D6 | `.claude/settings.json` turns on six outside plugins for anyone who opens the repository in Claude Code. A reviewer flagged it | Keep them on for your own sessions, but say why in `AGENTS.md`, or move them to your personal settings. Not changed here: it is your configuration |
| D7 | `projects/harness_101_interactive_training.html` is a loose file that nothing links to | Move it into a project or `docs/reports/`, or delete it. Not touched here: you uploaded it |
| D8 | The About page reads "a capstone nominated for capstone of the graduating class" | Give the exact wording; it is your fact, so it was not changed |
| D9 | Artifact Studio's tested prompt makes a scrolling keynote page, while the promise says "reports" | Keep the tested prompt, or record a fresh run of a one-page report prompt and switch |
| D10 | Project pictures stay in `_build/img/` rather than a top-level `images/` | Keep: the addresses are public, and every page and script uses them |
| D11 | The title on the home page. Reviewers read "Senior agentic engineer and research lead" as underselling a researcher and architect; you chose it on 22 November 2026, and your rules also allow "agentic architect" | Your call, for example "Research lead in deterministic AI, and agentic architect" |
| D12 | Generate the one-file edition for chatbots from the skill and its cards | Yes, after approval, with the recorded tests run again: the try-it prompt links to it |
| D13 | A plugin for every tool, and the MCP server inside Artifact Studio's plugin | A plugin per tool comes with the migration; the server stays a separate, documented step unless you want it bundled |

## 8. Revision, 30 November 2026: three levels of use

Bradley revised the architecture: the three levels are about **who is using a tool and what for**,
not how much set-up it takes. Level 1, instant experience, for everyone with no setup; Level 2,
everyday productivity, for business users and their AI assistants; Level 3, agentic engineering, for
agentic developers. The presentation is standard; each tool's use cases, titles, demonstrations and
calls to action are its own. This supersedes the earlier reading of the levels as prompt, plugin and
server stages. The review of this revision, with captures and an independent score against the level rubric, is in [`levels-review.html`](levels-review.html).

**What is on the branch, for approval:**

| Part | Where |
| --- | --- |
| The standard: the levels, the metadata, the acceptance criteria and the rubric | [`projects/agentic-process/base/LEVELS.md`](../../../projects/agentic-process/base/LEVELS.md) |
| The reference: Artifact Studio's levels, in project-local metadata | [`projects/artifact-studio/_build/site.json`](../../../projects/artifact-studio/_build/site.json) |
| Level 1 for Artifact Studio: enhance an artifact already in the chat, with one recorded run | [`README.md#try-it-now`](../../../projects/artifact-studio/README.md#try-it-now), [the run](../../../projects/artifact-studio/quality-results/runs/2026-11-30-enhance-existing/note.md) |
| The guides, one per level | [`guides/`](../../../projects/artifact-studio/guides/): `1-instant.md` (was `1-quick-start.md`), `2-business.md`, `3-engineers.md` |
| The website layout: Three ways to use it, the Level 1 prompt beside a before-and-after toggle, a footer of links | `app/components/Ways.tsx`, `BeforeAfter.tsx`, `ToolPage.tsx`; read from `_build/site.json` by `scripts/sync.mjs` |
| The canonical template, now the full project folder with level metadata | [`projects/agentic-process/base/template/`](../../../projects/agentic-process/base/template/) |
| The checker: levels against the README, the guides and the folder | [`workshop/tools/check_project.py`](../../../workshop/tools/check_project.py) |
| The daily builder's prompt, proposed; the live task is unchanged | [`workshop/plans/daily-builder/scheduled-task-prompt.md`](../daily-builder/scheduled-task-prompt.md) |

**Decision D1 is answered:** level definitions live in each project's `_build/site.json`. The rest
of the website card (the promise, the captures, the gains) can join it in the migration.

**New decisions for the owner:**

| # | Decision | Recommended |
| --- | --- | --- |
| D14 | The Level 1 prompt links to the one-file guide as raw text (`base/AI-INSTRUCTIONS.md`), not to the project's GitHub folder as in your example | Keep the raw link: a chatbot reads it in one step, and every tested prompt uses it. A folder link shows GitHub's page, and the assistant must find the instructions from there |
| D15 | The hero promise. Your example used "Make your AI outputs look extraordinary"; the page keeps "Designer-quality reports, made by you", which is in the README's title card and five other files | Keep it for now. If you prefer the new line, it changes in the title card, the website, the tools list, `docs/README.md` and `llms.txt` together |
| D16 | Level 2 names GrokBot and Muse as examples of personal AI assistants, as you did. Neither has been tried | Keep them as examples, with "not yet tried" in the evidence; drop them if you would rather name only tested assistants |
| D17 | The old tested prompt (a scrolling keynote from notes) moves to the business guide as "Your first page, from sample notes"; Level 1 is the new enhance prompt | Yes: the enhance prompt is the instant experience, and the keynote prompt is a recurring job |
| D18 | Apply the proposed daily builder prompt to the live scheduled task | After this branch merges: the builder reads the template and `LEVELS.md` from `main` |
| D19 | The other fifteen projects get their levels in the migration waves of section 6, starting from the per-project table in your brief, checked against what each can do | Yes, with one recorded Level 1 run each before its page shows the three cards |

## 9. Refinement, 30 November 2026: the product, not the documents

Bradley approved the three-level architecture in principle and asked for Artifact Studio to be
improved as a product before any migration. His decisions: D14 approved (the raw link); D15 the
positioning "Professional design for your AI-generated content"; D16 GrokBot and Muse stay as
targets, with intended and tested compatibility kept apart; D18 the live builder changes once the
template is on `main`. He also set the three offerings (instant experiences, an assistant
capability library, an engineering toolkit), Level 1 as the wow from one message, Level 2 for
chatbots and personal assistants, Level 3 for developers and coding agents, and validation in three
layers. The review of this round, with captures, the three-layer evidence and an independent score against the rubric, is in [`levels-refinement.html`](levels-refinement.html).

**D17: the decisions still open, including those left out of the last summary.**

| # | Decision | Status and recommendation |
| --- | --- | --- |
| D2 | Where a new project's prompts link | Superseded: Level 1 links `base/INSTANT.md`, Level 2 `base/ASSISTANT.md`, Level 3 the skill folder. Recommend: new projects keep those two files in `base/` and have no `base/SKILL.md` copy |
| D3 | Forwarding notes for the old `level-2-files/` and `level-3-files/` addresses | Open. Recommend none: prompts link into `base/`, which does not move |
| D4 | The template's test project | Recommend: do not keep one. The verification loop builds a project from the template and checks it on every run |
| D5 | The daily builder builds into `projects/<name>/` instead of `docs/<name>/` | Open. The proposed prompt assumes `projects/<name>/`, marked Draft until you merge |
| D6 | `.claude/settings.json` turns on six outside plugins for anyone who opens the repository | Open. Your configuration; not changed |
| D7 | The loose file `projects/harness_101_interactive_training.html` | Open. Move it or delete it; not touched |
| D8 | The About page's capstone wording | Open. Your fact; not changed |
| D10 | Pictures stay in `_build/img/` | Recommend keep |
| D11 | The home page title | Open. Your call |
| D12 | Two hand-kept copies of the method (`SKILL.md` and `_build/ai-instructions.md`) | Open, and now three related files: `INSTANT.md` is generated from one source and the kit; `ASSISTANT.md` is short and hand-kept. Recommend: generate the one-file edition from the skill in the migration, with the recorded tests run again |
| D13 | A plugin per tool, and the MCP server inside Artifact Studio's plugin | Answered in part: plugins and servers are optional distribution. Recommend a plugin per tool for easy install, and the server stays a separate, documented step |
| D19 | Migrate the other fifteen projects in waves | Waiting for your approval of this reference |
| D20 | The level names: Instant experience, Assistant capability, Engineering toolkit | New: renamed from the earlier "Everyday productivity" and "Agentic engineering" to match your three offerings. Confirm or rename |
| D21 | Set-up steps for GrokBot and Muse | New: the guide gives generic steps (wherever it keeps standing instructions) because no one here has used either. Give the exact steps, or have your team record them while running the tests |
| D22 | Live Level 2 tests on Claude, ChatGPT, Gemini, Grok, GrokBot and Muse | New, needs your team: [the test scripts](../../../projects/artifact-studio/quality-results/level-2-tests.md) are ready; only a simulated assistant has run them |
| D23 | Level 1 in a chat app | New, needs your team: run the prompt on your own artifact in Claude.ai, ChatGPT and Gemini; the three recorded runs are AI sessions outside any app |
| D25 | The dashboard's look: the independent reviewer rated it "modest" (62) and proposes the shoreline photo as a graded header | New. The guide forbids moving an embedded picture in the file, because a chat app cannot retype it. Approve a CSS-only way to show a lower picture as the header, then run Level 1 again |
| D24 | Repository organisation by offering | New. Recommend keeping each tool's three levels in its own folder (`base/INSTANT.md`, `base/ASSISTANT.md`, `skills/`), and presenting the three libraries on the website and in the root README, rather than moving files into three top-level libraries |
