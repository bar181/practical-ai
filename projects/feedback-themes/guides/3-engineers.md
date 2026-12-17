# Feedback themes: Feedback digest checker

> A digest format a program can read, a checker for every numbered quote and count, and a
> week-on-week comparison.

- **For:** agentic developers and coding agents: Claude Code, Codex and others.
- **You need:** an agent that loads Agent Skills, or any agent that can read a Markdown file; Python 3
  for the scripts, standard library only. No key, no network.
- **Tested:** the scripts' 86 unit tests pass. Three agents new to the tool followed this guide on invented
  files and then tried to break the checker, and reviewers tried again after the fixes. Every attack by someone
  new got many wrong digests past it. What got through, before and after the fixes, is on the [evidence page](../quality-results/README.md).
  Not yet installed as a plugin by a person.

## What you get beyond Level 2

Level 2 asks a model to count carefully. Level 3 checks it. A model can sort comments well and still
round a count, merge two comments, or tidy a quote into words nobody wrote. The parts below make those
mistakes visible to a program, so a digest can be blocked before a person reads it.

| Part | Where | What it gives you |
| --- | --- | --- |
| Agent skill | [`SKILL.md`](../skills/feedback-themes/SKILL.md) | The procedure, the output shape, the theme list and the JSON format, portable to any agent that reads skills |
| Digest format | [`references/digest-format.md`](../skills/feedback-themes/references/digest-format.md) | `feedback-themes/1`: comments, themes, coding, quotes, urgent, headline, and the output contract, with a [JSON Schema](../skills/feedback-themes/references/digest.schema.json) and a [sample](../skills/feedback-themes/references/sample-digest.json) |
| Numberer | [`scripts/number_comments.py`](../skills/feedback-themes/scripts/number_comments.py) | CSV or text in, numbered comments out, text unchanged. Guesses the text column of a CSV, or takes `--column`; keeps the other columns (an issue number, a date) as `meta` |
| Digest checker | [`scripts/check_digest.py`](../skills/feedback-themes/scripts/check_digest.py) | Errors (exit 1): a quote not word for word, a comment coded twice or not at all (a repeated JSON key included), a count, share or headline that does not match; with `--comments`, a comment dropped or reworded since it was collected. Warnings: urgent words left out of the urgent list, too much "Other", duplicate comments, an empty theme, a long next step, a theme with one comment. A theme marked `"saved": true` may have a quiet week. `--strict` fails on warnings; `--json` for a program |
| Reply checker | [`scripts/check_reply.py`](../skills/feedback-themes/scripts/check_reply.py) | Reads a chat reply in Markdown back into the format and applies the same checks, plus every numbered quote anywhere in the reply, the quotes in the themes table and Act today, the headline, the saved list's counts, the number on each sorted line and the tally line. `--saved` for a reply made with a saved theme list, and `--block` with last time's list to check that nothing the person wrote was lost and that a "Since last time" table is right; `--save` writes a reply that passes back as JSON. Exit 2 if the reply cannot be read |
| Renderer | [`scripts/render_digest.py`](../skills/feedback-themes/scripts/render_digest.py) | The Level 1 Markdown from a checked JSON, with counts taken from the coding, never from stated numbers. Refuses a digest with errors |
| Comparison | [`scripts/compare_digests.py`](../skills/feedback-themes/scripts/compare_digests.py) | Each theme's share last time and this time, matched by name, labelled new, rising, falling, gone or steady from the exact shares: a move of 5 points (`--step`) and of two comments' worth (`--least`), and how many points one comment is worth. Refuses a digest with errors |
| Tests | [`scripts/test_scripts.py`](../skills/feedback-themes/scripts/test_scripts.py) | 86 unit tests, standard library only |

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
python3 $S/check_digest.py digest.json --comments comments.json --strict   # exit 1: fix, or look
python3 $S/render_digest.py digest.json --out digest.md
python3 $S/compare_digests.py last-week.json digest.json
```

To check a weekly reply from Level 2, keep last week's saved list and put the digest and the comparison in one
file. Nothing else from last week is needed:

```bash
cat digest-message.md compare-message.md | python3 $S/check_reply.py comments.json - --saved --block last-week-list.md
```

To check a reply a chatbot already wrote (Level 1 or 2), number the same comments and run
`python3 $S/check_reply.py comments.json reply.md`. Add `--save digest.json` to keep it: the
renderer writes the same digest again from that file. Every script takes `-` for standard input, and
exits 2, with one line, on a file it cannot read.

The checker's urgent words are a short list in `scripts/fb_common.py`, a prompt for a person to look,
not a classifier. A comment can be urgent with none of them: the model's Act today list is the
judgement; the warning only catches what it may have missed. In one test file, the three comments that
needed action today used none of the listed words, and the one it flagged was harmless. So treat a
"None found" as a claim to sample, not a proof.

Run `--strict` in a pipeline so a warning stops the digest until a person has looked. Then record what
they decided in the digest, `"looked_at": {"C6": "a moan about password rules"}`, and it passes. Always
pass `--comments`: the digest carries its own copy of the comments, and a model can drop or reword one.

What no checker catches: a quote cut so it means something else (a "not" or "if" cut off
right beside the quote is a warning; one further away is not), a quote
of the wrong sentence, an invented quote of two words in prose, sarcasm quoted as praise, a
claim written without quotation marks, words in single marks, in « » or in a block quote, a comment under the wrong theme, and a quiet danger left out of
the urgent list. The checker proves the words and the arithmetic; a person reads the themes.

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
