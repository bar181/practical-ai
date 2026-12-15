# How this run was made

Level 1, run on 3 December 2026 by fresh Claude subagents playing a chat app that can draw
artifacts. Each was given only `message.txt` (written on 2 December by a separate session that never
saw the instructions) and the content of `base/INSTANT.md` as the page at the link, and told that
today was Thursday 3 December, 08:00. It was told to read nothing else, to set aside the
repository's `CLAUDE.md` and `AGENTS.md`, and to run no code to plan or add up.

- The files at the top of this folder are round 1, on `INSTANT.md` as it stood after 2 December.
- `round-2/` is a new session on `INSTANT.md` after the fixes of 3 December (assumed fixed blocks in
  "This rests on", musts that alone do not fit, times and "assumed" on calendar blocks).
- `reply.md`, `calendar.html` and `note.md` were written by the run and are unedited. The
  builder took `calendar-laptop.png` (1280 px) and `calendar-phone.png` (390 px) with Playwright.

The checks of each round are in [`../2026-12-03-function-check/`](../2026-12-03-function-check/).
The person and clients are invented.
