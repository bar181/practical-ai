# How this run was made

Level 1, run twice on 15 December 2026 on the teacher week, both on the final text of the day. The
message is the same as the [14 December runs](../2026-12-14-instant-teacher/README.md), and each run
was made as the [nurse runs](../2026-12-15-instant-nurse/README.md) were. The person, the school and
every name are invented.

The text changed since 14 December in these ways, from round 12's fixes 1 to 5: someone waiting means
a named person, not a pile of unread messages; a must slips only by the minutes that have to; an "if
this happens" line adds up the slots the task would use against all its hours; each day's free minus
planned is its spare; and a short calendar block drops "assumed", then the end time, before its name is
shortened.

| | Run 1 | Run 2 |
| --- | --- | --- |
| Headline | 21 h of work in 16.5 h of free time, 13 h of it outside school hours | the same |
| Verdict | 4.5 h over, 3 h (2 h 50) spare, 7.5 h to give | the same |
| `check_plan.py --strict` | exit 0, no warnings | exit 0, no warnings |
| Emails a must | no | no |
| A must slipped | no | no |
| Laptop: names whole, one time scale | yes | yes |

Checked by a separate session: [`../2026-12-15-function-check/results.md`](../2026-12-15-function-check/results.md).
