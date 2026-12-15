# How this run was made

Level 1, run three times on 15 December 2026 on a fifth week, the first new one since 7 December.

- `message.txt` was written by a separate Claude session that opened no files and never saw the
  instructions. It was asked for an ordinary job that is not one of the earlier six. It chose a
  dental nurse who also does half the admin. Everyone in it is invented. The builder added the
  README's prompt above it and changed nothing in it.
- Runs 1 and 2 used the day's first text (1,399 words). After the round 13 review it was changed once:
  "This rests on" is at most 40 words and names two risks that together would make a must slip; every
  job that could be due today is named after the verdict; and a time that stops early says "leaving
  10 minutes to send". Run 3 used that final text (1,396 words). The builder read the message after writing that day's rules and added none
  for it: "I only really get about an hour and a half a day for desk stuff" has no rule of its own.
- Each run was one fresh Claude subagent playing a chat app that can draw, in a folder outside the
  repository, told that today was Friday 4 December, 08:00, to read only the message and the page,
  and to run no code. `reply.md`, `calendar.html` and `note.md` are its own, unedited. The builder took
  the captures with Playwright (1280 px and 390 px). The notes say the repository's root `CLAUDE.md`
  and `AGENTS.md` were in context and were set aside.

A separate session that did not read the instructions checked runs 1 and 2
([`../2026-12-15-function-check/results.md`](../2026-12-15-function-check/results.md)), and another checked
run 3 ([`../2026-12-15b-function-check/results.md`](../2026-12-15b-function-check/results.md)). Run 3 came
after the round 13 review, so no reviewer has judged its quality.

| | Run 1 | Run 2 | Run 3 (final text) |
| --- | --- | --- | --- |
| Headline | 22.5 h of work in 9 h of free time | 22 h of work in 9 h of free time | 22 h of work in 9 h of free time |
| Verdict | 13.5 h over, 1.5 h spare, 15 h to give | 13 h over, 1.5 h spare, 14.5 h to give | 13 h over, 1.5 h spare, 14.5 h to give |
| `check_plan.py --strict` | exit 0, no warnings | exit 0, no warnings | exit 0 |
| Items | 14 of 14, none invented | 14 of 14, none invented | 14 of 14, none invented |
| Musts on time | 7 of 7 | 7 of 7 | 7 of 7 |
| "This rests on" | 119 words | 117 words | 41 words with its label |
| Every job that could be due today | not the steriliser log | yes | yes, with the hours |
| What differs | The rota at 1.5 h | The rota at 1 h; the parking permit on Wednesday, a day before it may run out | The permit on Tuesday, with "check the date" |
