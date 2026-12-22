# How these runs were made: no clue to the country

Level 1, 22 December 2026, after the round 14 review found that the rule "with no clue to where, name
no holiday" would plan Christmas Day and New Year's Day. The text now keeps only 1 January and 25
December as holidays "(assumed)" when nothing says where. A separate Claude session that never saw the
tool wrote both to-do lists, told to give no clue to the country (no currency, no place names, no
spelling that differs by country) and not to mention any holiday. Each ran once in a fresh Claude
subagent playing a chat app that cannot draw. `message.txt` is what it got; `reply.md` and `note.md`
are its own, unedited. The rule added afterwards, for a day name that could fall later this week, was
not in the text.

| Week | Told today is | Result |
| --- | --- | --- |
| [`christmas-week/`](christmas-week/reply.md): an account manager | Monday 21 December 2026, 08:00 | 12 h of work in 28 h; fits, with 16 h spare. Friday 25 December left out, "(assumed)"; the renewal due Friday is due Thursday; Christmas Eve flagged as a possible short day |
| [`new-year-week/`](new-year-week/reply.md): a web developer | Wednesday 23 December 2026, 14:00 | 19.5 h of work in 23 h; fits, with 5.5 h spare. Friday 1 January left out, "(assumed)"; the invoices and the domain due Friday are due Thursday |

A separate session checked both ([`../2026-12-22-function-check/results-no-clue.md`](../2026-12-22-function-check/results-no-clue.md)):
both pass `--strict`, keep every item and invent none, and every sum and date is right. The worst
fault: in the New Year week, "demo is thurs", said on a Wednesday, could mean tomorrow, and the reply
does not say so. It warns only for "by wed" (today) and "expires fri". The skill and `INSTANT.md` now
ask for that case; it has not run. The developer's Notes also name a UK bank holiday as an example of
what was not checked, which the text does not ask for.
