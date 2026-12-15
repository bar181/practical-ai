# How this run was made

Level 1, run on 7 December 2026 as a regression check of the designer week (written on 2 December
by a separate session) after the 7 December change to doubtful time. One fresh Claude subagent
played a chat app that can draw, given only `message.txt` and the content of `base/INSTANT.md` as
the page at the link, in the same way as the property manager runs beside it. `reply.md`,
`calendar.html` and `note.md` are unedited; the builder took the two captures with Playwright.

What changed against 4 December: the run no longer counts the time after the 15:15 pick-up as
work, so free time fell from 29.75 h to 27 h and the verdict is "You are 2 h over" (6.5 h has to
give). Before, the plan counted 15:45 to 17:00 on four days, with a child just home, for a person
who said they do not really work evenings.

The function check ([`../2026-12-07-function-check/`](../2026-12-07-function-check/)) passed it
(strict exit 0, 12 of 12 tasks) and found one fault: it plans the costume shopping on Wednesday
16:00 to 17:00, time that is free only because Wednesday's finish was assumed at 17:00, and names
that assumption last with no figure. This run used the text before the three round 2 fixes. The
person and clients are invented.
