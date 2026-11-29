# Artifact Studio: engineer guide

> Run Artifact Studio from a coding agent or your own harness: the skill, the MCP server, and the contract every output meets.

- **For:** agentic engineers who use Claude Code, Codex or another agent that loads Agent Skills or calls MCP tools.
- **You need:** Claude Code for the plugin route, which needs no clone. A clone of this repository for the other routes. For the MCP server, Python 3.10 or later.
- **Tested:** an agent ran the skill end to end, and an agent built a page from the MCP tools alone. An agent installed the plugin from a local copy of the repository on 29 November 2026 and it loaded in Claude Code 2.1.332; [what was checked](../quality-results/README.md) has the detail. No person has installed it yet. The server is not yet tried inside a desktop assistant.

The dense files are written for your agent, not for you: [`AGENTS.md`](../AGENTS.md) is the entry
point, and [`SKILL.md`](../skills/artifact-studio/SKILL.md) is the whole procedure.

## Three ways in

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

The server lets an agent browse the library, get a scored recommendation and pull starter code by
itself. It runs on your own computer and nothing is hosted. From the folder that holds your clone:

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

Read `friction.md` in a run folder before you trust a rule that looks odd.

## Next

- Design is one step of three. For the words, hand off to [Tone Studio](../../tone-studio/AGENTS.md). For the sections of a site, [Web Sections](../../web-sections/AGENTS.md). To publish, [Site Studio](../../site-studio/AGENTS.md).
- For people on your team who do not code: the [business guide](2-business.md).

---

**Artifact Studio guides:** [Quick start](1-quick-start.md) · [Business guide](2-business.md) · Engineer guide ·
[Back to the README](../README.md) · [On the website](https://bar181.github.io/practical-ai/tools/artifact-studio/#engineers)
