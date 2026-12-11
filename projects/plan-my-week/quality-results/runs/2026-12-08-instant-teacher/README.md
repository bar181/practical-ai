# How this run was made

Level 1, run on 8 December 2026 on the teacher week, which round 7 asked to see on the current text.
`message.txt` was written on 2 December by a separate session that never saw the instructions. The
person, the school and every name are invented.

- **Round 1** (this folder) ran on the 7 December text. One fresh Claude subagent played a chat app
  that can draw. It was given only `message.txt` and the content of `base/INSTANT.md` as the page
  at the link, told that today was Friday 4 December, 08:00, to read nothing else, to set aside the
  repository's `CLAUDE.md` and `AGENTS.md`, and to run no code.
- **Round 2** ([`round-2/`](round-2/)) ran the same way on the 8 December text: a task that waits on
  someone says the latest the wait can end, and if the musts alone do not fit, doubtful time before
  the slipping must's due point is counted first. The wording that sets calendar columns in the
  stylesheet, and "name it in This rests on" in place of "lead with it", came after this run and
  have not run.

`reply.md`, `calendar.html` and `note.md` in each folder were written by the run and are unedited.
The builder took `calendar-laptop.png` (1280 px) and `calendar-phone.png` (390 px) with Playwright.

A separate session that did not read the instructions checked both rounds:
[`../2026-12-08-function-check/results.md`](../2026-12-08-function-check/results.md). Both pass
`check_plan.py --strict`, keep all 14 items and invent none, and every sum is right.

- Round 1: 23.5 h of work in 13.5 h free, 10 h over. 3 h of the Year 10 marking, a must due Thursday
  period 3, misses its hand-back. The time after school and before the nursery run is not counted.
- Round 2: 23 h in 17.5 h free, 5.5 h over. Every must is planned by its due point, but about half
  the gain comes from a timetable the model assumed (8:30 to 9:00 free each day), and the after-school
  time is still not counted.
- Both rounds: the phone calendar does not stack the days, because each column is placed inline.

One week, one run each. It shows the rule change helps the musts, and that the free time still moves
with whatever timetable the model assumes.
