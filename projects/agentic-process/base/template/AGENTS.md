# Tool name: instructions for agents

<!-- For AI agents, dense on purpose. People start at README.md and the guides. Delete this comment. -->

You are here because a person wants [the job, in one line]. People start at the [README](README.md)
and the [guides](guides/), one for each level. Send a person there; do not paste this file to them.

## Three ways to use it

The levels are about who is using it. Their words, acceptance lines and evidence are in
[`_build/site.json`](_build/site.json); the standard is `projects/agentic-process/base/LEVELS.md`.

| Level | Who | The request looks like | Guide |
| --- | --- | --- | --- |
| 1. [Level 1 title] | Everyone | [The Level 1 request] | [`guides/1-instant.md`](guides/1-instant.md) |
| 2. [Level 2 title] | [Level 2 audience] | [A recurring job] | [`guides/2-business.md`](guides/2-business.md) |
| 3. [Level 3 title] | [Level 3 audience] | [Built into a system] | [`guides/3-engineers.md`](guides/3-engineers.md) |

## The path

| You can | Do this |
| --- | --- |
| Load skills | Load [`skills/tool-name/SKILL.md`](skills/tool-name/SKILL.md) and follow it |
| Neither | Read the same file as plain instructions |

## Output contract

[Exactly what every run returns, in order, so a program can check it.]

## Rules that never bend

1. No invented facts. A gap is marked and listed.
2. Examples use invented data and say so.
3. Stop before anything is sent, posted, paid or published. A person decides.

## How the folder is laid out

| Folder | Holds |
| --- | --- |
| [`guides/`](guides/) | One guide per level: `1-instant.md`, `2-business.md`, `3-engineers.md` |
| [`skills/tool-name/`](skills/tool-name/) | The skill, in the Agent Skills layout |
| [`base/`](base/) | Stable public addresses: the worked examples. Never move it |
| [`quality-results/`](quality-results/) | The evidence for each level |
| [`_build/`](_build/) | The level metadata, `site.json`, and the pictures in `img/` |
