# How this run was made

Level 1, run on 9 December 2026 on the teacher week, three times on one text, to measure the spread
after the 9 December changes. `message.txt` was written on 2 December by a separate session that
never saw the instructions. The person, the school and every name are invented.

The 9 December text says hours set by a place (a school day) are the working day and the time
straight after is doubtful; periods given as a count are spread evenly with a short mid-morning
break (assumed); "This rests on" leads with the assumption most likely to be wrong, then the
doubtful time left out with its hours; the latest a wait can end leaves enough free time before the
due time; calendar columns are set in the stylesheet. `INSTANT.md` went from 1,466 to 1,397 words.

Each of `run-1/`, `run-2/` and `run-3/` was one fresh Claude subagent playing a chat app that can
draw. It was given only `message.txt` and the content of `base/INSTANT.md` as the page at the link,
told that today was Friday 4 December, 08:00, to read nothing else, to set aside the repository's
`CLAUDE.md` and `AGENTS.md`, and to run no code. `reply.md`, `calendar.html` and `note.md` were
written by the run and are unedited. The builder took `calendar-laptop.png` (1280 px) and
`calendar-phone.png` (390 px) with Playwright.

A separate session that did not read the instructions checked all three:
[`../2026-12-09-function-check/results.md`](../2026-12-09-function-check/results.md).

| | Run 1 | Run 2 | Run 3 |
| --- | --- | --- | --- |
| Headline | 22 h of work in 19 h free | 22.5 h in 18 h | 22.5 h in 18 h |
| Verdict | 3 h over | 4.5 h over | 4.5 h over |
| Does not fit | 6.5 h | 8.5 h | 8.5 h |
| `check_plan.py --strict` | exit 0 | exit 0 | exit 0 |
| Items kept, invented | 14 of 14, none | 14 of 14, none | 14 of 14, none |
| Every must by its due point | yes | yes | yes |
| Phone view stacks, names whole | yes | yes | yes |

All three count the same kinds of time (free periods, after school to the 17:15 pick-up, Monday to
Thursday evenings), reach "over", and move the same five items. On 8 December the same message gave
13.5 h and 17.5 h free on two texts. Limits: every headline puts after-school time and evenings into
one free figure, so a teacher with about 3.5 h of free periods reads "18 h free"; "This rests on"
says so, with the figure without them. Run 3 puts the teacher off site through period 3, against
the message. Half-hour names are still partly cut on the laptop in runs 2 and 3.
