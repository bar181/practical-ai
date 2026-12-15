# How this run was made

Level 1, run on 10 December 2026 on the teacher week, three times on one text: the first of two
texts tried today. `message.txt` was written on 2 December by a separate session that never saw the
instructions. The person, the school and every name are invented.

The first 10 December text (this commit's `base/INSTANT.md`) settles the evening rule in one line
(evenings are doubtful unless they gave hours; a limit only ends the day; at most two hours an
evening, ending at the limit, when the musts need it), counts the time straight after their day
before evenings, never the evening after a long commitment away from home, and adds the doubtful
hours to the headline: "(D h of it outside your hours, assumed)". "This rests on" gives each kind
of doubtful time with its hours. The latest a wait can end sits inside that person's likely working
hours. Periods given as a count leave the break and lunch unfree, to the nearest 5 minutes. A
half-hour block drops "assumed" before it shortens its name. Personal errands in working time and
travel to an evening event go in Notes. `INSTANT.md` went from 1,397 to 1,407 words.

Each of `run-1/`, `run-2/` and `run-3/` was one fresh Claude subagent playing a chat app that can
draw. It was given only `message.txt` and the content of `base/INSTANT.md` as the page at the link,
told that today was Friday 4 December, 08:00, to read nothing else, to set aside the repository's
`CLAUDE.md` and `AGENTS.md`, and to run no code. Run 3 ran a small Python edit on its own
`calendar.html` (its note says so). `reply.md`, `calendar.html` and `note.md` were written by the
run and are unedited. The builder took `calendar-laptop.png` (1280 px) and `calendar-phone.png`
(390 px) with Playwright.

A separate session that did not read the instructions checked all three:
[`../2026-12-10-function-check/results.md`](../2026-12-10-function-check/results.md).

| | Run 1 | Run 2 | Run 3 |
| --- | --- | --- | --- |
| Headline | 21.5 h of work in 15 h free (11.5 h outside your hours) | 23.5 h in 18 h (14.5 h outside) | 23 h in 16 h (12.5 h outside) |
| Verdict | 6.5 h over | 5.5 h over | 7 h over |
| `check_plan.py --strict` | exit 0 | exit 0, two "must does not fit" warnings | exit 0, one warning |
| Items kept, invented | 14 of 14, none | 14 of 14, none | 14 of 14, none |
| Every must by its due point | yes | no: mocks 1.5 h, emails 1 h slip | no: mocks 1.75 h slip |

What improved: the free time inside the school day is now the same in every run (3.5 h), and the
headline shows the doubtful part. No run plans work after parents' evening. What went wrong: runs
2 and 3 let the person's own dated must (the mocks) slip when a plan that marks every script and
keeps the full spare exists (the function check built one for each). Run 3's verdict does not add
up (7 + 2.5 is not 10.25). Runs 1 and 2 put the teacher off site through period 3. These led to the
second text, run in [`../2026-12-10b-instant-teacher/`](../2026-12-10b-instant-teacher/README.md).


The session tools loaded the project's own `CLAUDE.md` and `AGENTS.md` (with the output contract)
into some sessions' context without being asked: first-text teacher run 3, the second-text HR run
and both function checks say so in their notes or results. None was told to use them.
