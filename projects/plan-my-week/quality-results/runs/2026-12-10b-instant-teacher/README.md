# How this run was made

Level 1, run on 10 December 2026 on the teacher week, three times on the second text tried today.
`message.txt` is the same message as the first-text runs
([`../2026-12-10-instant-teacher/`](../2026-12-10-instant-teacher/README.md)). The person, the
school and every name are invented.

The second text adds four things to the first, each from the first-text function check: when the
musts still do not fit, the person's own dated musts are planned before ones the run inferred, with
no more spare before a due point than the 15% needs; every clue to a commitment's length is used
("2 periods?", a hand-back straight after); in the verdict, N over plus S spare is M to give; and
on a narrow screen each day stacks as its own section, its name above its blocks. `INSTANT.md` is
1,422 words, 21 over the size round 8 asked for.

Each run was one fresh Claude subagent playing a chat app that can draw, given only `message.txt`
and the content of `base/INSTANT.md` as the page at the link, told that today was Friday 4
December, 08:00, to read nothing else, to set aside the repository's `CLAUDE.md` and `AGENTS.md`,
and to run no code. `reply.md`, `calendar.html` and `note.md` are the run's own, unedited. The
builder took the captures with Playwright (1280 px and 390 px).

A separate session that did not read the instructions checked all three:
[`../2026-12-10b-function-check/results.md`](../2026-12-10b-function-check/results.md).

| | Run 1 | Run 2 | Run 3 |
| --- | --- | --- | --- |
| Headline | 23.5 h of work in 18 h free (14.5 h outside your hours) | 22.5 h in 18 h (14.5 h outside) | 23 h in 16 h (12.5 h outside) |
| Verdict | 5.5 h over, 9 h to give | 4.5 h over, 8 h to give | 7 h over, 10.5 h to give |
| `check_plan.py --strict` | exit 0 | exit 0 | exit 0 |
| Items kept, invented | 14 of 14, none | 14 of 14, none | 14 of 14, none |
| Every dated must by its due point | yes (the inferred emails slip) | yes (the inferred emails slip) | no: 1 h of mocks slips that the spare could have held |
| Off site ends before period 3 | yes | yes | yes |

Better than the first text: the off-site reading, the verdict sums, which musts slip in runs 1 and
2, and no page overflows. Still open: run 3 slips an hour of mocks a better plan keeps (the
function check built one), the checker cannot see that, and half-hour names are cut on every laptop
view.


The session tools loaded the project's own `CLAUDE.md` and `AGENTS.md` (with the output contract)
into some sessions' context without being asked: first-text teacher run 3, the second-text HR run
and both function checks say so in their notes or results. None was told to use them.
