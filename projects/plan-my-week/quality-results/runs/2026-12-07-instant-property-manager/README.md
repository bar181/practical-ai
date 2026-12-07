# How this run was made

Level 1, run on 7 December 2026 on a third week that the instructions were never tuned on. Round 6
of the review found that `INSTANT.md` had come to quote phrases from the two earlier test messages
(the teacher's and the designer's), so those runs no longer tested unseen input.

- `message.txt` was written on 7 December by a separate Claude session that was told the tool's
  name and the opening lines of the prompt, and was not allowed to read any file: it never saw
  `INSTANT.md`, the skill or the earlier messages. It was asked for an ordinary job that is not a
  teacher, a designer, a bakery or a parent on school runs, with messy hours. It chose a residential
  property manager. The person, firms, flats and streets are invented.
- `run-1/`, `run-2/` and `run-3/` are three fresh Claude subagents playing a chat app that can draw
  artifacts, on the same text of `INSTANT.md` (the 7 December rules: doubtful time is not free, the
  likeliest-wrong assumption first, a half-hour lunch on short days that span midday). Each was
  given only `message.txt` and the content of `base/INSTANT.md` as the page at the link, told that
  today was Friday 4 December, 08:00, told to read nothing else and to set aside the repository's
  `CLAUDE.md` and `AGENTS.md`, and told to run no code to plan or add up.
- `round-2/` is one more session, the same way, after three small fixes that the function check
  asked for: swatches get their own class (the cause of the detached legend swatch), every block
  shows its start and end time, and the estimate share counts every hour the model set. It ran on
  `INSTANT.md` as it stands in this pull request.
- `reply.md`, `calendar.html` and `note.md` were written by each run and are unedited. The builder
  took `calendar-laptop.png` (1280 px) and `calendar-phone.png` (390 px) with Playwright.

The function check of runs 1 to 3 is in [`../2026-12-07-function-check/`](../2026-12-07-function-check/).
Round 2 was checked by the round 7 reviewer.

## The spread, in one table

| Run | Work | Free | Planned | Spare | Does not fit | Verdict | Estimates |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Run 1 | 27.5 h | 31.5 h | 26.5 h | 5 h | 1 h | Fits only if nothing goes wrong | 14.5 of 27.5 h |
| Run 2 | 28 h | 31.5 h | 26.5 h | 5 h | 1.5 h | Fits only if nothing goes wrong | 18.5 of 28 h |
| Run 3 | 27 h | 31.5 h | 26 h | 5.5 h | 1 h | Fits only if nothing goes wrong | 16 of 27 h |
| Round 2 | 28 h | 31.5 h | 26.5 h | 5 h | 1.5 h | Fits only if nothing goes wrong | 15 of 28 h |

On this week the verdict word held in all four runs, and free time was the same in all four. Work
moved by 1 h, from the model's estimates of the budget (8 or 8.5 h) and of the inspection travel.
Every run left out the evenings offered "at a push", used the person's half-hour lunch, and led
"This rests on" with the budget estimate or with Marta's figures arriving late, each with a figure.

This is one message. It shows the verdict can hold on an input the text was not tuned on; it does
not show it always will. The earlier designer week, whose verdict moved most, sits near the line
between two verdicts, so small estimate changes cross it.
