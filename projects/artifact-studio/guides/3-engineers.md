# Artifact Studio: agentic design capabilities

> Build professional design into your agents: a portable skill, two checkers you can run in a pipeline, a reusable effects kit, reference runs, a scored library and an output contract a program can check.

- **For:** agentic developers and coding agents: Claude Code, Codex or any agent that loads Agent Skills, and anyone building pages, decks and social pictures inside a pipeline or an app.
- **You need:** Claude Code for the plugin route, which needs no clone. A clone of this repository for the other routes. For the MCP server, Python 3.10 or later.
- **Tested:** an agent ran the skill end to end, and an agent built a page from the MCP tools alone. An agent installed the plugin from a local copy of the repository on 29 November 2026 and it loaded in Claude Code 2.1.332; [what was checked](../quality-results/README.md) has the detail. No person has installed it yet. The server is not yet tried inside a desktop assistant.

The dense files are written for your agent, not for you: [`AGENTS.md`](../AGENTS.md) is the entry
point, and [`SKILL.md`](../skills/artifact-studio/SKILL.md) is the whole procedure.

## What you get

More than the Level 2 instructions: parts that each work alone, so you take only what you need.

| Part | Where | What it gives you |
| --- | --- | --- |
| Agent skill | [`skills/artifact-studio/SKILL.md`](../skills/artifact-studio/SKILL.md) | The whole procedure, portable to any agent that reads Agent Skills |
| Content-preservation checker | [`scripts/check_preservation.py`](../skills/artifact-studio/scripts/check_preservation.py) | Did a redesign keep every word, picture, link, id, field and function, every repeated piece of text, and each table row's cells together? It also lists added text for a person to check. Standard library only, exit code 0 or 1, versioned JSON |
| Output-contract checker | [`scripts/check_contract.py`](../skills/artifact-studio/scripts/check_contract.py) | One self-contained file (no outside scripts, styles, `@import`, CSS `url()`, `srcset`, media or preloads), a viewport, a language, reduced motion, nothing hidden until a script runs, and the note's four headings in order |
| Instant kit | [`assets/instant-kit.html`](../skills/artifact-studio/assets/instant-kit.html) | The style and script behind Level 1: a cinematic opening, a type scale, count-ups, growing bars, reveals and depth, safe with motion and scripts off |
| Reference runs | [`quality-results/runs/`](../quality-results/runs/README.md) | Real before and after pairs, a report, a training document and a dashboard, each with its prompt, reply and friction notes |
| Reference cards | [`references/`](../skills/artifact-studio/references/) | Recipes, voices, looks, components, effects, build rules and the pre-ship check, read when needed |
| Starters and a page skeleton | [`assets/`](../skills/artifact-studio/assets/) | Complete small files for four decks and seven social pictures, and the skeleton every page starts from |
| A scored library | [`mcp/library/index.json`](../mcp/library/index.json) | Every template with fit scores for six goals and five readers, and reference code for each |
| MCP server, optional | [`mcp/`](../mcp/README.md) | Browse the library, get a recommendation, pull starter code, and run both checkers as tools, on your own computer |
| Evals | [`evals.json`](../skills/artifact-studio/evals/evals.json) | Requests with what a good result must contain |
| Output contract | [`AGENTS.md`](../AGENTS.md#output-contract) | One self-contained HTML file and a four-heading delivery note, every time |

Each part works alone: the skill without the server, the checkers without either. A plugin and the
MCP server are optional ways to install or connect the parts, not requirements.

## Check every output in code

Both checkers are plain Python 3.8 or later with no packages, so they run in any pipeline or CI job.

```sh
cd practical-ai/projects/artifact-studio/skills/artifact-studio/scripts
python3 check_preservation.py before.html after.html          # exit 0: every word, picture and link kept
python3 check_contract.py after.html note.md                   # exit 0: the output contract is met
python3 check_preservation.py before.html after.html --json    # the full report, for a program
python3 test_checks.py                                          # their own tests
```

In your own code:

```python
from check_preservation import compare
report = compare("before.html", "after.html")
if not report["kept"]:
    raise SystemExit(report["text"]["missing"] + report["pictures"]["missing"])
```

A pipeline that redesigns pages runs: the agent with the skill or the instant kit, then
`check_contract.py`, then `check_preservation.py` against the input, then a person approves. A
missing control (a rebuilt button with a new id) is a warning, not a failure: confirm it in a
browser test. In GitHub Actions, one step is enough:

```yaml
- run: python3 projects/artifact-studio/skills/artifact-studio/scripts/check_contract.py out/page.html out/note.md
```

## Pick your route

How your agent reaches the method. The plugin and the server are conveniences; the skill folder alone is enough.

| Your agent can | Use | Entry point |
| --- | --- | --- |
| Load Agent Skills | The skill | [`skills/artifact-studio/SKILL.md`](../skills/artifact-studio/SKILL.md) |
| Call MCP tools | The MCP server | `studio_overview`, then `recommend` |
| Neither | One file of instructions | [`base/AI-INSTRUCTIONS.md`](../base/AI-INSTRUCTIONS.md) |

The steps are the same in all three: find the job, the reader and the shape; choose a template, a
voice and a look; build one file from the person's content only; check it; return it with a
delivery note.

## Install the skill

The skill is a folder in the open Agent Skills format: a `SKILL.md`, eight reference cards it reads
when needed, starter files and evals. It lives in [`skills/artifact-studio/`](../skills/artifact-studio/).

**In Claude Code, as a plugin.** Two commands, inside a session:

```claude-code
/plugin marketplace add bar181/practical-ai
/plugin install artifact-studio@practical-ai
```

Then ask for a page, or call the skill by name: `/artifact-studio:artifact-studio`.

**In any agent that reads skill folders.** Copy the folder into the agent's skills folder.

| Agent | For you, in every project | For one repository |
| --- | --- | --- |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Codex | `~/.agents/skills/` | `.agents/skills/` |

```sh
git clone https://github.com/bar181/practical-ai
mkdir -p ~/.claude/skills
cp -r practical-ai/projects/artifact-studio/skills/artifact-studio ~/.claude/skills/
```

Then ask:

```
Use the artifact-studio skill.
Content: the attached estimate, site notes and three photos.
Invent no facts, mark every gap, and run the pre-ship check before you show me.
```

## Connect the MCP server

The server lets an agent browse the library, get a scored recommendation, pull starter code and
the instant kit, and check a redesign with both checkers, by itself. It runs on your own computer and nothing is hosted. From the folder that holds your clone:

```sh
cd practical-ai/projects/artifact-studio
python3 -m pip install "mcp>=2"
python3 mcp/server.py
```

The last command sits and waits. That means it is working. The settings for your client, every
tool, the web option and the check program are in [the server's README](../mcp/README.md), the one
place they are kept. **The server has no sign-in.** Start it with `--read-only` whenever it is
reachable from outside your computer.

## The output contract

Every run returns one self-contained HTML file, phone first and readable with motion and scripts
off, and a delivery note with four headings in this order: **Chose**, **Assumed**, **Missing** and
**Check before sharing**. The exact format is in [`AGENTS.md`](../AGENTS.md#output-contract) and,
word for word, in the skill's last step, so a plugin install has it too. The rules that never bend
are in `AGENTS.md`.

## Change the library

Edit the source in [`_build/`](../_build/README.md), then rebuild. Never edit a generated file. Each
one says so at the top.

From the project folder, `practical-ai/projects/artifact-studio`:

```sh
python3 _build/build.py
```

The build writes the two master pages, the worked examples, `base/AI-INSTRUCTIONS.md`, the skill's
starter files and the library the MCP server reads. The Pages workflow runs it and fails if the
committed pages differ from their source.

## Where the evidence is

| You want | Read |
| --- | --- |
| Every recorded run, with its prompt, reply, page and friction notes | [`quality-results/runs/`](../quality-results/runs/README.md) |
| What was checked, by whom, and what was not | [`quality-results/README.md`](../quality-results/README.md) |
| The skill's evals | [`evals.json`](../skills/artifact-studio/evals/evals.json) |
| The checkers' tests | [`test_checks.py`](../skills/artifact-studio/scripts/test_checks.py): `python3 test_checks.py` |
| Three Level 1 runs, with both checkers' verdicts and a browser test of every control | [`2026-11-30-instant-report/`](../quality-results/runs/2026-11-30-instant-report/note.md), [`-training/`](../quality-results/runs/2026-11-30-instant-training/note.md), [`-dashboard/`](../quality-results/runs/2026-11-30-instant-dashboard/note.md) |

Read `friction.md` in a run folder before you trust a rule that looks odd.

## Next

- Design is one step of three. For the words, hand off to [Tone Studio](../../tone-studio/AGENTS.md). For the sections of a site, [Web Sections](../../web-sections/AGENTS.md). To publish, [Site Studio](../../site-studio/AGENTS.md).
- For people on your team who do not code: the [business guide](2-business.md).
- To see it work in ten seconds: [Level 1](1-instant.md), on any page you already have.

---

**Artifact Studio guides:** [Level 1, instant](1-instant.md) · [Level 2, business](2-business.md) · Level 3, engineers ·
[Back to the README](../README.md) · [On the website](https://bar181.github.io/practical-ai/tools/artifact-studio/#engineers)
