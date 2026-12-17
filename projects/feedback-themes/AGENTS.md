# Feedback themes: instructions for agents

You are here because a person wants a pile of feedback (reviews, survey answers, tickets, course
feedback, issues) turned into counted themes in the customers' own words, with anything urgent
first. People start at the [README](README.md) and the [guides](guides/), one for each level. Send a
person there; do not paste this file to them.

## Three ways to use it

The levels are about who is using it. Their words, acceptance lines and evidence are in
[`_build/site.json`](_build/site.json); the standard is `projects/agentic-process/base/LEVELS.md`.

| Level | Who | The request looks like | Guide |
| --- | --- | --- | --- |
| 1. Instant feedback themes | Everyone | "What are people saying in these reviews?", with the comments pasted | [`guides/1-instant.md`](guides/1-instant.md) |
| 2. Weekly feedback assistant | Business users and their assistants | "Here are this week's reviews", "How does this compare with last week?" | [`guides/2-business.md`](guides/2-business.md) |
| 3. Feedback digest checker | Developers and coding agents | Theme a CSV of feedback in a pipeline and prove every count and numbered quote | [`guides/3-engineers.md`](guides/3-engineers.md) |

## The path

| You can | Do this |
| --- | --- |
| Load skills and run Python | Load [`skills/feedback-themes/SKILL.md`](skills/feedback-themes/SKILL.md). Number the comments with `scripts/number_comments.py`, write the digest as JSON, run `scripts/check_digest.py` until it exits 0, then `scripts/render_digest.py` |
| Load skills only | Follow the skill and check the result by hand: the tally adds up, every quote is in its comment |
| Neither | Read [`base/INSTANT.md`](base/INSTANT.md) as plain instructions |

## Output contract

Every digest, in this order (the full rules are in
[`references/digest-format.md`](skills/feedback-themes/references/digest-format.md)):

1. A bold headline: "N comments read. U need action today. The biggest theme: <theme> (n of N, p%)."
   A tie adds "tied with ..."; a lead of one or two comments adds "just ahead of ...".
2. Act today: comment, their words, why today, suggested move; or "None found" with what was looked for.
3. What people are saying: one row per theme, largest first, with a bar, count and share, mood, one or
   two word-for-word quotes with comment numbers, and a next step.
4. Keep doing, and Worth watching: one line each.
5. Every comment, sorted: each theme's comment numbers, and a tally that equals N.
6. Notes, three at most: how the comments were split and what was assumed.

`scripts/check_digest.py` (for JSON) and `scripts/check_reply.py` (for a Markdown reply) exit 0 only
when every comment is coded once, every count and share matches the coding, and every quote it can read (in double
marks, with its comment number) is word for word in that comment. Words in quotation marks with no number are a warning;
run `--strict` to stop on it. Always give `check_digest.py` the collected comments with `--comments`, and
`check_reply.py` last time's saved theme list with `--block` when there is one.

## Rules that never bend

1. No invented comments, numbers, customers or quotes. A count is a count of the comments given.
2. Urgent outranks frequent: one comment about safety, legal action, money taken, privacy, harassment
   or a customer about to leave goes first.
3. Do not guess who wrote a comment, or their age, gender, background or health.
4. Examples use invented data and say so.
5. Stop before anything is sent, posted or replied to. A person decides.

## How the folder is laid out

| Folder | Holds |
| --- | --- |
| [`guides/`](guides/) | One guide per level: `1-instant.md`, `2-business.md`, `3-engineers.md` |
| [`skills/feedback-themes/`](skills/feedback-themes/) | The skill, in the Agent Skills layout, with `references/` (the format) and `scripts/` (numberer, checkers, renderer, comparison, tests) |
| [`templates/`](templates/) | `my-themes.md`, the theme list a person saves for Level 2 |
| [`base/`](base/) | Stable public addresses: `INSTANT.md` (Level 1), `ASSISTANT.md` (Level 2) and the worked example. Never move it |
| [`quality-results/`](quality-results/) | The evidence for each level, the runs, the reviews and the paper |
| [`_build/`](_build/) | The level metadata, `site.json`, and the pictures in `img/` |
