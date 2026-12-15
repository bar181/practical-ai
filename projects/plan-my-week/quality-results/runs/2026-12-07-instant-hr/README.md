# How this run was made

Level 1, run on 7 December 2026 on a fourth week, after the round 7 review. The reviewer asked for
general rules for a range ("3-4 hrs") and for a task that waits on someone else, then a fresh,
unseen message. Both rules were added to `INSTANT.md` first.

- `message.txt` was written by a separate Claude session that could read no files. It was asked for
  an ordinary job that is not a teacher, a designer, a property manager, a bakery owner or a
  developer, with a range, a task blocked on someone else and awkward hours. It chose an HR
  generalist across two sites. The person, firms and names are invented.
- One fresh Claude subagent played a chat app that can draw, given only `message.txt` and the
  content of `base/INSTANT.md` as the page at the link, told that today was Friday 4 December,
  08:00, to read nothing else and to run no code. `reply.md`, `calendar.html` and `note.md` are
  unedited; the builder took the two captures with Playwright.

A separate session that did not read the instructions checked it:
[`../2026-12-07-function-check/hr-results.md`](../2026-12-07-function-check/hr-results.md). Strict
exit 0, all 14 items kept, none invented, every sum right. The hearing pack that waits on a
colleague's notes is planned after the assumed Monday arrival and before its Wednesday noon
deadline, and "This rests on" leads with that wait and the time after which the deadline is lost.

Its two most serious faults were about lunch: the reply kept an hour a day though the person said
they eat at their desk, and gave the 13:00 Friday half day a lunch. The lunch rule was changed after
this run ("at my desk" is a half-hour break; a short day gets a lunch only if it runs to 14:00) and
has not been re-run. One run is one run: it shows the new rules work once on unseen input, not that
they always will.
