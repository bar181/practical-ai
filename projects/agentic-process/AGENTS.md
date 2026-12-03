# For agents: building a tool with Agentic Process

You were asked to turn a job someone repeats into a tool, or to build a project like the ones in
this repository. Follow the builder skill: [`skills/agentic-process/SKILL.md`](skills/agentic-process/SKILL.md).
The method behind it is [`base/PROCESS.md`](base/PROCESS.md); the three levels every project offers
are in [`base/LEVELS.md`](base/LEVELS.md); start every project from [`base/template/`](base/template/).
People start at the [README](README.md) and the [guides](guides/).

## Three ways to use it

| Level | Who | The request looks like | Start from |
| --- | --- | --- | --- |
| 1. Your first tool in one conversation | Everyone | "Turn this job I repeat into a tool", in a chat | [`base/PROCESS.md`](base/PROCESS.md), as the README's try-it prompt links it. Guide: [`guides/1-instant.md`](guides/1-instant.md) |
| 2. A builder in your assistant | Business users and their assistants | "Turn this job into a tool", to an assistant that keeps the method | [`base/PROCESS.md`](base/PROCESS.md) in the assistant's instructions. Guide: [`guides/2-business.md`](guides/2-business.md) |
| 3. A project factory for agentic developers | Developers and coding agents | "Build a project for this job, in this repository's format, and write its paper" | [`skills/agentic-process/SKILL.md`](skills/agentic-process/SKILL.md), [`base/template/`](base/template/), `workshop/tools/check_project.py`. Guide: [`guides/3-engineers.md`](guides/3-engineers.md) |

## Rules

- Write the five-line usable-result spec (U1 to U5), and each level's use case in `_build/site.json`, before building anything.
- Reuse first: if something existing does the whole job, ship a quick-start README and stop.
- Test in a separate session that has only the README and what it says to paste. If you cannot
  start one, write "not yet run" and put the exact test messages in the hand-back.
- Never write a result yourself and present it as a test result. Keep structure, function and
  quality apart, and mark each platform tested, simulated or not tested.
- Hand back; do not merge, publish or send anything. A person publishes a gist. In this repository,
  merging the pull request publishes the paper through `.github/workflows/publish-gists.yml`.

## Where things are

| You need | Go to |
| --- | --- |
| The procedure | [`skills/agentic-process/SKILL.md`](skills/agentic-process/SKILL.md). An exact copy stays at `level-2-files/agentic-process/SKILL.md`, because prompts in use link there; `check_project.py` keeps the two the same |
| The project template | [`base/template/`](base/template/): README with three ways first, guides per level, skill, `base/INSTANT.md`, `base/ASSISTANT.md`, evidence page and `_build/site.json` |
| The paper for a gist, and its picture | [`templates/gist-paper.md`](templates/gist-paper.md), [`templates/gist-visual.svg`](templates/gist-visual.svg); the steps are in [`guides/gists.md`](guides/gists.md). For a gist people try and agents follow, also [Gist publisher](../gist-publisher/AGENTS.md) and its standard |
| What renders in a README and a gist | [`guides/visuals.md`](guides/visuals.md): documented, not documented, and a working example of each |
| What to check before building, and how to write the plan | `workshop/skills/landscape-review/` and `workshop/skills/plan-writer/` at the repository root |
| What earlier runs taught the builder | [`quality-results/README.md`](quality-results/README.md) |
