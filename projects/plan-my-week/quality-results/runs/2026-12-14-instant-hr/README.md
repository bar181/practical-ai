# How this run was made

Level 1, run once on 14 December 2026 on the HR week, as a regression check on the 14 December text
(see the teacher run's [README](../2026-12-14-instant-teacher/README.md); this run used the text of
teacher runs 1 to 3, not the final one). The message is the same as the 11 December run. The person,
the firms and every name are invented. The run was made exactly as the teacher runs were, by one
fresh Claude subagent working outside the repository, so the project's own `AGENTS.md` was not in
its context; its files are its own, unedited, and the builder took the captures.

Result: "23 h of work in 30.5 h of free time. It fits, with 7.5 h (7 h 20) spare." The separate
function check ([`../2026-12-14-function-check/results.md`](../2026-12-14-function-check/results.md))
found `--strict` exit 0. The verdict and the table now give the spare as one figure with its exact
beside it, which round 11 asked for. One fault remains: the fallback "do the pack Wednesday
8:10-11:50" gives 3 h 40 for a 4 h pack; it works only with Tuesday 16:40 to 17:00 as well, and the
reply does not say so ([`../../review-round-12.md`](../../review-round-12.md)).
