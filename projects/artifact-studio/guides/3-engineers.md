# Artifact Studio: engineer guide

> Run Artifact Studio from a coding agent or your own harness: the skill, the MCP server, and the contract every output meets.

- **For:** agentic engineers who use Claude Code, Codex or another agent that loads Agent Skills or calls MCP tools.
- **You need:** a clone of this repository. For the MCP server, Python 3.10 or later.
- **Tested:** a second agent ran the skill end to end on 16 November 2026, and an agent built a page from the MCP tools alone. Both worked and both reported friction. Not yet tried inside a desktop assistant.

The dense files are written for your agent, not for you: [`AGENTS.md`](../AGENTS.md) is the entry
point, and [`SKILL.md`](../level-2-files/artifact-studio/SKILL.md) is the whole procedure.

## Three ways in

| Your agent can | Use | Entry point |
| --- | --- | --- |
| Load Agent Skills | The skill | [`level-2-files/artifact-studio/SKILL.md`](../level-2-files/artifact-studio/SKILL.md) |
| Call MCP tools | The MCP server | `studio_overview`, then `recommend` |
| Neither | One file of instructions | [`base/AI-INSTRUCTIONS.md`](../base/AI-INSTRUCTIONS.md) |

The steps are the same in all three: find the job, the reader and the shape; choose a template, a
voice and a look; build one file from the person's content only; check it; return it with a
delivery note.

## Install the skill

The skill is a folder in the open Agent Skills format: a `SKILL.md`, eight reference cards it reads
when needed, starter files and evals.

```sh
git clone https://github.com/bar181/practical-ai
mkdir -p ~/.claude/skills
cp -r practical-ai/projects/artifact-studio/level-2-files/artifact-studio ~/.claude/skills/
```

That path is for Claude Code, for every project you open. For one project, copy it to
`.claude/skills/` in that project. For another agent, copy the folder to its skills directory.

Then ask:

```
Use the artifact-studio skill.
Content: the attached estimate, site notes and three photos.
Invent no facts, mark every gap, and run the pre-ship check before you show me.
```

## Connect the MCP server

The server lets an agent browse the library, get a scored recommendation and pull starter code by
itself. It runs on your own computer and nothing is hosted.

```sh
cd practical-ai/projects/artifact-studio/level-3-files
python3 -m pip install "mcp>=2"
python3 mcp/server.py
```

The second command sits and waits. That means it is working. For a client that runs local servers,
add this to its MCP settings, with the real path:

```json
{
  "mcpServers": {
    "artifact-studio": {
      "command": "python3",
      "args": ["/full/path/to/artifact-studio/level-3-files/mcp/server.py"]
    }
  }
}
```

Check every tool through a real client:

```sh
python3 mcp/test_client.py
```

| Tool | Returns |
| --- | --- |
| `studio_overview` | Counts, the kinds of template, and the words to use for goal, audience and format |
| `recommend` | The best combinations for a goal, an audience and a format, each with its reason and a strong, fair or weak fit |
| `get_template`, `get_component` | Options, a small starter file to copy and fill, or reference code |
| `get_rules` | The build rules, the checklist, and the recipe, voice and look cards |
| `make_palette` | Seven colours from one brand colour, with the contrast of every text and background pair |

Ten tools in all. One of them, `add_inspiration`, writes a small text file; start the server with
`--read-only` to leave it out. The full list, the web address option and its warning are in
[the server's reference](../level-3-files/README.md). **The server has no sign-in.** Use
`--read-only` whenever it is reachable from outside your computer.

## The output contract

Every run returns two things.

1. **One HTML file.** Self-contained, phone first, readable with motion off and with scripts off.
2. **A delivery note** with these four headings, in this order.

```text
Chose: <template>, <voice>, <look>. <one line on why, if you chose>
Assumed: <each assumption, one per line, or "nothing">
Missing: <every gap, one per line, or "nothing". Say which are marked [needs: ...] on the page>
Check before sharing: <the numbers, names and claims a person must verify>
```

Five rules never bend: no invented facts; a voice is a style, never a person's words; example
content never carries into the person's page; a design the person likes is recorded as an idea, not
copied; and the agent stops before anything is posted, sent or published. They are in
[`AGENTS.md`](../AGENTS.md#rules-that-never-bend).

## Change the library

Edit the source in [`_build/`](../_build/README.md), then rebuild. Never edit a generated file. Each
one says so at the top.

```sh
python3 projects/artifact-studio/_build/build.py
```

The build writes the two master pages, the worked examples, `base/AI-INSTRUCTIONS.md`, the skill's
starter files and the library the MCP server reads. The Pages workflow runs it and fails if the
committed pages differ from their source.

## Where the evidence is

| You want | Read |
| --- | --- |
| Every recorded run, with its prompt, reply, page and friction notes | [`_build/examples/runs/`](../_build/examples/runs/README.md) |
| What was checked, by whom, and what was not | [`quality-results/README.md`](../quality-results/README.md) |
| The skill's evals | [`evals.json`](../level-2-files/artifact-studio/evals/evals.json) |

Read `friction.md` in a run folder before you trust a rule that looks odd.

## Next

- Design is one step of three. For the words, hand off to [Tone Studio](../../tone-studio/AGENTS.md). For the sections of a site, [Web Sections](../../web-sections/AGENTS.md). To publish, [Site Studio](../../site-studio/AGENTS.md).
- For people on your team who do not code: the [business guide](2-business.md).

This guide was written on 29 November 2026 from the project's existing files. The skill copy and
the MCP check were run again that day in a Linux container, with `mcp` 2.3.0, and both worked. The
skill was not loaded into Claude Code for this guide, and no one else has followed it yet.
