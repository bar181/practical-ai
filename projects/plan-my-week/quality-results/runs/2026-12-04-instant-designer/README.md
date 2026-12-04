# How this run was made

Level 1, run on 4 December 2026 to measure how much the verdict moves when one message is run more
than once. Fresh Claude subagents played a chat app that can draw artifacts. Each was given only
`message.txt` (the designer week, written on 2 December by a separate session that never saw the
instructions) and the content of `base/INSTANT.md` as the page at the link, and told that today was
Friday 4 December, 08:00. Each was told to read nothing else, to set aside the repository's
`CLAUDE.md` and `AGENTS.md`, and to run no code to plan or add up.

- `run-1/`, `run-2/` and `run-3/` are three separate sessions on the same text of `INSTANT.md`:
  the 4 December fixes (set lengths for a pick-up and a call, the rest of the hours 9 to 5 when
  only some are given, no assumed time shortening a given one, "if desperate" time not counted,
  the estimate share and "This rests on" on the calendar).
- `round-2/` is one more session after three small fixes (the assumption that moves the verdict most
  goes first; lunch and fixed time are never spare; legend swatches beside their words, a short
  block's time first). It ran on `INSTANT.md` as it stands in this pull request.
- `reply.md`, `calendar.html` and `note.md` were written by the run and are unedited. The builder
  took `calendar-laptop.png` (1280 px) and `calendar-phone.png` (390 px) with Playwright.

The checks are in [`../2026-12-04-function-check/`](../2026-12-04-function-check/).
The person and clients are invented.

## The spread, in one table

| Run | Work | Free | Planned | Spare | Does not fit | Verdict | Estimates |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Run 1 | 31 h | 30 h (29.75) | 25 h | 4.75 h | 6 h | 1 h over | 21 of 31 h |
| Run 2 | 29.5 h | 30 h (29.75) | 25 h | 4.75 h | 4.5 h | Fits only if nothing goes wrong | 19.5 of 29.5 h |
| Run 3 | 30.5 h | 30 h (29.75) | 25 h | 4.75 h | 5.5 h | 0.5 h over | 20.5 of 30.5 h |
| Round 2 | 33 h | 30 h (29.75) | 25 h | 4.75 h | 8 h | 3 h over | 23 of 33 h |

Free, planned and spare are now the same in every run. Before these fixes, free time ranged from
28 h to 29.75 h on the same message. What still moves is the model's own estimates of four tasks
that end up partly or wholly under "Does not fit" (the newsletter, invoices, the portfolio fix, the
tax estimate). So the verdict word moves between "fits only if nothing goes wrong" and "3 h over"
while the week the person would follow barely changes. Every reply says how many of its hours are
its own estimates.
