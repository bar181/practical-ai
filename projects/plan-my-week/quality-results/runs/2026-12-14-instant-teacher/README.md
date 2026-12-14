# How this run was made

Level 1, run on 14 December 2026 on the teacher week, four times. `message.txt` is the same message
as the 11 December runs ([`../2026-12-11-instant-teacher/`](../2026-12-11-instant-teacher/README.md)).
The person, the school and every name are invented.

The text changed in four ways since 11 December, each from round 11's fixes 1 and 5: emphasis the
person gave ("!!") counts as saying a task is a must; work needed before next week starts is due
Friday; the spare goes in counted doubtful time; and an "if this happens" figure has a worked line,
with one rounded spare and the exact beside it once ("3 h (2 h 50) kept spare"). Two examples quoted
from this teacher message ("2 periods?", "after school 6.5 h, evenings 8 h") were removed, so the
text no longer teaches to this test.

Runs 1 to 3 used one text, with "Spare goes in counted doubtful time first." The function check
found that all three put the spare in after-school slots and still planned work in the evening
after it. The sentence was then changed to "Spare goes in counted doubtful time, last in the day."
(the skill to match), and run 4 used that final text (1,396 words).

Each run was one fresh Claude subagent playing a chat app that can draw, working in a folder outside
the repository, given only `message.txt` and the content of `base/INSTANT.md` as the page at the
link, told that today was Friday 4 December, 08:00, to read nothing else and to run no code. Each
note says the repository's root `CLAUDE.md` and `AGENTS.md` were in context and were set aside; the
project's own `AGENTS.md` was not. `reply.md`, `calendar.html` and `note.md` are the run's own,
unedited. The builder took the captures with Playwright (1280 px and 390 px) and copied the files in.

A separate session that did not read the instructions checked runs 1 to 3:
[`../2026-12-14-function-check/results.md`](../2026-12-14-function-check/results.md). The round 12
reviewer checked run 4's sums by hand ([`../../review-round-12.md`](../../review-round-12.md)).

| | Run 1 | Run 2 | Run 3 | Run 4 (final text) |
| --- | --- | --- | --- | --- |
| Verdict | 5.5 h over, 3 h spare, 8.5 h to give | 5 h over, 3.5 h (3 h 20) spare, 8.5 h to give | 4 h over, 3.5 h (3 h 20) spare, 7.5 h to give | 5 h over, 3.5 h (3 h 20) spare, 8.5 h to give |
| `check_plan.py --strict` | exit 0 | exit 0 | exit 0, one warning | exit 0 (reviewer's transcription) |
| Mum's card and Year 11 planning musts | yes | yes | yes | yes |
| Emails a must | no | no | yes | no |
| A must slipped more than it had to | no | no | yes: 30 min of emails where 10 had to | no |
| Spare last in the day's counted time | no (Friday) | no (Thursday, Friday) | no (Tuesday, Thursday, Friday) | yes |
| Laptop: one time scale | yes | yes | yes | yes |
| Laptop: every name whole | no: "Mock marking" cut three times | yes | yes | yes |
