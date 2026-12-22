# How this run was made: a restaurant manager's week

Level 1, 22 December 2026, on the trimmed `INSTANT.md` (1,427 words), before the one sentence on
holidays with no clue to where was added. The builder wrote the to-do list: two service shifts a day,
an admin Monday and a must to the printer on Friday. One fresh Claude subagent, playing a chat app
that cannot draw, was told only that today was Thursday 14 January 2027, 16:00. `message.txt` is what it got;
`reply.md` and `note.md` are its own, unedited.

**Result:** 12 h of work in 21 h free; it fits, with 9 h spare. It guessed the UK from "rota" and
"till", so named no holiday, and noted that Monday is Martin Luther King Jr. Day in the US. Strict check
exit 0, every item kept. The function check found three small faults: an unflagged clash with the
inspection on Thursday, "Friday 12" read only as noon, and a "no slack left" line that is 1.5 h too
cautious ([check](../2026-12-22-function-check/results.md)).
