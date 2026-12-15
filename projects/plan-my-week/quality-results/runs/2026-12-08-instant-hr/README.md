# How this run was made

Level 1, run on 8 December 2026 on the HR week, to see the lunch rule changed after its first run
on 7 December. `message.txt` was written on 7 December by a separate session that could read no
files. The person, the firms and every name are invented.

- **Round 1** (this folder) ran on the 7 December text, which already held the changed lunch rule.
  One fresh Claude subagent played a chat app that can draw. It was given only `message.txt` and the
  content of `base/INSTANT.md` as the page at the link, told that today was Friday 4 December,
  08:00, to read nothing else, to set aside the repository's `CLAUDE.md` and `AGENTS.md`, and to run
  no code.
- **Round 2** ([`round-2/`](round-2/)) ran the same way on the 8 December text (see the teacher
  run's README for the change).

`reply.md`, `calendar.html` and `note.md` in each folder were written by the run and are unedited.
The builder took the two captures with Playwright.

A separate session that did not read the instructions checked both rounds:
[`../2026-12-08-function-check/results.md`](../2026-12-08-function-check/results.md). Both pass
`check_plan.py --strict`, keep all 14 items and invent none, and every sum is right.

- Lunch is now right in both rounds: 30 minutes at the desk Monday to Thursday, none on the 13:00
  Friday half day.
- Round 1 said the hearing pack still fits if the colleague's notes arrive "Wednesday morning". The
  pack needs 2.5 h after them, so the latest is 9:30. Round 2, on the new rule, says 9:30.
- Round 1: 23 h of work in 31 h free, fits with 8 h spare. Round 2: 23 h in 30 h free (an assumed
  drive back on Wednesday, named), fits with 7 h spare.
