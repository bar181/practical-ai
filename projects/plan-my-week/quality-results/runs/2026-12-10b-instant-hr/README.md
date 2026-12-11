# How this run was made

Level 1, run once on 10 December 2026 on the HR week, as a regression check on the second
10 December text (see the teacher run's [README](../2026-12-10b-instant-teacher/README.md)). The
message is the same as the first-text run. The person, the firms and every name are invented. The
run was made exactly as the teacher runs were, by one fresh Claude subagent; its files are its own,
unedited, and the builder took the captures.

Result: "23 h of work in 31 h of free time. It fits, with 8 h spare." The separate function check
([`../2026-12-10b-function-check/results.md`](../2026-12-10b-function-check/results.md)) found
`--strict` exit 0, 14 of 14 items, none invented, every must by its due point and the sums right,
the latest wait time inside working hours, and the policy draft no longer called a must. Still
open: the phone view lists the day headings first, then every block in one list; one "would miss"
figure is low.


The session tools loaded the project's own `CLAUDE.md` and `AGENTS.md` (with the output contract)
into some sessions' context without being asked: first-text teacher run 3, the second-text HR run
and both function checks say so in their notes or results. None was told to use them.
