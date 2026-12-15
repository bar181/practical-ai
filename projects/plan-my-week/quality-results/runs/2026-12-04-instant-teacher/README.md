# How this run was made

Level 1, run on 4 December 2026 by a fresh Claude subagent playing a chat app that can draw
artifacts, to check round 5's fault: an assumed timetable that ended school at 15:00 when the person
said "School 8:30-3:30". It was given only `message.txt` (written on 2 December by a separate session
that never saw the instructions) and the content of `base/INSTANT.md` as the page at the link, as it
stood for the designer's `run-1` to `run-3`. It was told that today was Friday 4 December, 08:00,
to read nothing else, to set aside the repository's `CLAUDE.md` and `AGENTS.md`, and to run no code.

`reply.md`, `calendar.html` and `note.md` were written by the run and are unedited. The builder took
`calendar-laptop.png` (1280 px) and `calendar-phone.png` (390 px) with Playwright.

Result: nothing of school ends before 15:30. The check is in
[`../2026-12-04-function-check/results.md`](../2026-12-04-function-check/results.md).
The person is invented.
