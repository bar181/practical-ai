# Feedback themes: Feedback digest checker

> A digest format a program can read, a checker for every quote and count, and a week-on-week
> comparison.

- **For:** agentic developers and coding agents: Claude Code, Codex and others.
- **You need:** an agent that loads Agent Skills, or any agent that can read a Markdown file; Python 3
  for the scripts, standard library only. No key, no network.
- **Tested:** the scripts' 45 unit tests pass. An agent loaded the skill as below on an invented file
  of issues, checked its digest against the contract and tried 12 ways to break the checker; the fixes
  that followed are in the [evidence page](../quality-results/README.md). Not yet installed as a
  plugin by a person.
  See the [evidence page](../quality-results/README.md).

## What you get beyond Level 2

Level 2 asks a model to count carefully. Level 3 proves it. A model can sort comments well and still
round a count, merge two comments, or tidy a quote into words nobody wrote. The parts below make those
mistakes visible to a program, so a digest can be blocked before a person reads it.

| Part | Where | What it gives you |
| --- | --- | --- |
| Agent skill | [`SKILL.md`](../skills/feedback-themes/SKILL.md) | The procedure, the output shape, the theme list and the JSON format, portable to any agent that reads skills |
| Digest format | [`references/digest-format.md`](../skills/feedback-themes/references/digest-format.md) | `feedback-themes/1`: comments, themes, coding, quotes, urgent, headline, and the output contract |
| Numberer | [`scripts/number_comments.py`](../skills/feedback-themes/scripts/number_comments.py) | CSV or text in, numbered comments out, text unchanged. Guesses the text column of a CSV, or takes `--column`; keeps the other columns (an issue number, a date) as `meta` |
| Digest checker | [`scripts/check_digest.py`](../skills/feedback-themes/scripts/check_digest.py) | Errors E1 to E12 (exit 1): a quote not word for word, a comment coded twice or not at all (a repeated JSON key included), a count, share or headline that does not match. Warnings W1 to W5: urgent words left out of the urgent list, too much "Other", duplicate comments, an empty saved theme, a long next step. `--strict` fails on warnings; `--json` for a program |
| Reply checker | [`scripts/check_reply.py`](../skills/feedback-themes/scripts/check_reply.py) | Reads a chat reply in Markdown back into the format and applies the same checks, plus every quote anywhere in the reply, the Act today quotes, the number on each sorted line and the tally line. Exit 2 if the reply cannot be read |
| Renderer | [`scripts/render_digest.py`](../skills/feedback-themes/scripts/render_digest.py) | The Level 1 Markdown from a checked JSON, with counts taken from the coding, never from stated numbers. Refuses a digest with errors |
| Comparison | [`scripts/compare_digests.py`](../skills/feedback-themes/scripts/compare_digests.py) | Each theme's share last time and this time, matched by name, labelled new, rising, falling, gone or steady from the exact shares (`--step`, default 5 points), and how many points one comment is worth |
| Tests | [`scripts/test_scripts.py`](../skills/feedback-themes/scripts/test_scripts.py) | 45 unit tests, standard library only |

## Install the skill

In Claude Code, inside a session:

```claude-code
/plugin marketplace add bar181/practical-ai
/plugin install feedback-themes@practical-ai
```

In any agent that reads skill folders, copy [`skills/feedback-themes/`](../skills/feedback-themes/)
into its skills folder.

## A pipeline, step by step

```bash
S=skills/feedback-themes/scripts
python3 $S/number_comments.py tickets.csv --column body --source "Support, week 48" --out comments.json
# The agent reads comments.json, follows SKILL.md, and writes digest.json in feedback-themes/1.
python3 $S/check_digest.py digest.json            # exit 1: fix and run again
python3 $S/render_digest.py digest.json --out digest.md
python3 $S/compare_digests.py last-week.json digest.json
```

To check a reply a chatbot already wrote (Level 1 or 2), number the same comments and run
`python3 $S/check_reply.py comments.json reply.md`.

The checker's urgent words are a short list in `scripts/fb_common.py`, a prompt for a person to look,
not a classifier. A comment can be urgent with none of them: the model's Act today list is the
judgement; the warning only catches what it may have missed. Run `--strict` in a pipeline so a
warning stops the digest until a person has looked.

What no checker catches: a quote cut with "..." so it means something else, and a comment put under
the wrong theme. The checker proves the words and the arithmetic; a person reads the themes.

## The output contract

Every digest has, in order: a bold headline (comments read, how many need action today, the biggest
theme with count and share), Act today, What people are saying (largest first, with bar, count, share,
mood, word-for-word quotes with comment numbers, next step), Keep doing, Worth watching, Every comment
sorted with a tally equal to the total, and notes. The full rules are in
[`references/digest-format.md`](../skills/feedback-themes/references/digest-format.md) and
[`AGENTS.md`](../AGENTS.md).

## Composes with

| Tool | How |
| --- | --- |
| [Rubric reviewer](../../rubric-reviewer/) | Score a digest against a rubric written before it was made |
| [Weekly status update](../../weekly-status-update/) | Feed the headline and Act today into the week's update |
| [Learnings database](../../learnings-database/) | Log a theme that keeps coming back as a lesson |

---

**Feedback themes guides:** [Level 1, instant](1-instant.md) · [Level 2, business](2-business.md) · Level 3, engineers ·
[Back to the README](../README.md)
