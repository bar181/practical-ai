# Agentic Process: a project factory for agentic developers

> Build projects like the ones in this repository with your coding agent: the builder skill, a project template, a checker, and templates for publishing a paper as a gist.

- **For:** agentic developers and coding agents: Claude Code, Codex or any agent that loads Agent Skills.
- **You need:** a coding agent; a clone of this repository for the template and the checker; Python 3 for the checker; the `gh` command line on your own computer to publish a gist.
- **Tested:** the builder skill ran end to end in the pilot; a project made from the template passes the checker. The gist and visuals guides are written from GitHub's documentation and not yet followed by a person.

## What you get

| Part | Where | What it gives you |
| --- | --- | --- |
| The builder skill | [`skills/agentic-process/`](../skills/agentic-process/SKILL.md) | From a job to a checked tool: spec, reuse check, build, fresh-session tests, hand-back |
| The project template | [`base/template/`](../base/template/) | A complete project folder: README with three ways first, guides per level, skill, evidence page and `_build/site.json` |
| The level standard | [`base/LEVELS.md`](../base/LEVELS.md) | The three levels, the metadata, the acceptance criteria and the rubric |
| The project checker | [`check_project.py`](../../../workshop/tools/check_project.py) | Checks a project against the layout and its levels |
| The gist templates | [`templates/`](../templates/gist-paper.md) | The technical paper and an animated picture, ready to publish |
| Two more skills | [`landscape-review`](../../../workshop/skills/landscape-review/), [`plan-writer`](../../../workshop/skills/plan-writer/) | Check what already exists before you build; write the plan |

## Make a project like these, step by step

1. **Check what exists.** Run the landscape review skill on the idea. If something already does the whole job, link to it and stop.
2. **Copy the template.** Copy [`base/template/`](../base/template/) to `projects/<name>/`, rename `skills/tool-name/` to `skills/<name>/`, and replace "Tool name" and "tool-name" everywhere.
3. **Write the levels first.** In `_build/site.json`, give each level its use case, headline, call to action, the one file that starts it, and three to six acceptance lines. Leave out a level that adds nothing, with the reason ([the standard](../base/LEVELS.md)).
4. **Build the skill.** Load the builder skill and follow it: the five-line spec, the simplest build, `skills/<name>/SKILL.md`, and the files that start each level (`base/INSTANT.md`, `base/ASSISTANT.md`).
5. **Write the README and the guides** in the template's order. The README opens with how to run each level.
6. **Run each level in a fresh session** and save each run in `quality-results/`. Have a separate reviewer judge the results.
7. **Check the folder:** `python3 workshop/tools/check_project.py projects/<name>`, and `python3 workshop/tools/check_links.py .`.
8. **Register it, in this repository.** Add the skill to `.claude-plugin/marketplace.json`; the tool to the website ([Site Studio's rule 6](../../site-studio/AGENTS.md#rules-for-this-site)); its card picture with `python3 workshop/tools/make_cards.py <name>`; its tile with `python3 workshop/tools/make_readme_art.py`; and that tile to the root README.
9. **Write the paper** from [the gist template](../templates/gist-paper.md), and publish it as a gist: [the step-by-step guide](gists.md).

## Hand the whole build to your coding agent

Open it in an empty folder and paste:

```
Read the builder skill at
https://raw.githubusercontent.com/bar181/practical-ai/main/projects/agentic-process/level-2-files/agentic-process/SKILL.md
and follow it.

The job: when a supplier sends a notice
that changes our terms, work out what it
makes us do and by when.
Who uses the result: a café owner,
in the chatbot they already use.
Example input: write an invented
one-page supplier notice.
The catch: a notice that leaves out a date
or an attachment it mentions.

Put the tool in document-to-action-brief/.
Hand back what you built, the checks
you ran, and what you assumed.
```

## Install the skill

In Claude Code, inside a session:

```claude-code
/plugin marketplace add bar181/practical-ai
/plugin install agentic-process@practical-ai
```

In any agent that reads skill folders, copy [`skills/agentic-process/`](../skills/agentic-process/) into
its skills folder. Keep the folder name `agentic-process`, to match the skill's name.

---

**Agentic Process guides:** [Level 1, instant](1-instant.md) · [Level 2, business](2-business.md) · Level 3, engineers · [Gists](gists.md) · [Visuals](visuals.md) ·
[Back to the README](../README.md)
