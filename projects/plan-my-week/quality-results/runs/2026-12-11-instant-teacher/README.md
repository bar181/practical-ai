# How this run was made

Level 1, run on 11 December 2026 on the teacher week, four times. `message.txt` is the same message
as the 10 December runs ([`../2026-12-10b-instant-teacher/`](../2026-12-10b-instant-teacher/README.md)).
The person, the school and every name are invented.

The text changed in five ways since 10 December, each from round 10's fixes: musts are planned by due
point (at the same point, the person's own before inferred ones); while a must would slip, its spare
goes after its due point where there is room, and what slips is the must due last; "if this happens"
figures use the plan's own moves; "Must do this week" adds the biggest must if the three earliest
leave it out; and in the calendar each day is one element holding its heading and its blocks, blocks
take the full column width, and due times go in the day's heading. `INSTANT.md` was trimmed to
under 1,400 words.

Runs 1 to 3 used one text. Run 1 read "never count doubtful time only to hold spare" as a reason not
to count Friday evening and kept less than the 15% spare. That sentence was then replaced with "count
doubtful time ... stopping once the musts and the spare both fit", and run 4 used that final text
(1,389 words). Runs 2 and 3 did not turn on that sentence.

Each run was one fresh Claude subagent playing a chat app that can draw, working in a folder outside
the repository, given only `message.txt` and the content of `base/INSTANT.md` as the page at the
link, told that today was Friday 4 December, 08:00, to read nothing else and to run no code. Working
outside the repository kept the project's own `AGENTS.md` and `CLAUDE.md` out of every run: each
note says only the repository's root `CLAUDE.md` and `AGENTS.md` were in context, and were set aside.
`reply.md`, `calendar.html` and `note.md` are the run's own, unedited. The builder took the captures
with Playwright (1280 px and 390 px) and copied the files in.

A separate session that did not read the instructions checked all four:
[`../2026-12-11-function-check/results.md`](../2026-12-11-function-check/results.md).

| | Run 1 | Run 2 | Run 3 | Run 4 (final text) |
| --- | --- | --- | --- | --- |
| Verdict | 7 h over, 1.5 h spare, 8.5 h to give | 6 h over, 3 h spare, 9 h to give | 4 h over, 3 h spare, 7 h to give | 6 h over, 3 h spare, 9 h to give |
| `check_plan.py --strict` | exit 1: spare under the minimum | exit 0 | exit 0 | exit 0 |
| All 32 scripts back Thursday period 3 | yes | yes | yes | yes |
| A must slipped that could have been kept | no | no | no (40 min of inferred emails had to slip) | no |
| Phone: each day its own section | yes | yes | yes | yes |
