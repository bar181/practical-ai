# How this run was made

Level 1, run once on 11 December 2026 on the HR week, as a regression check on the 11 December text
(see the teacher run's [README](../2026-12-11-instant-teacher/README.md); this run used the text of
teacher runs 1 to 3). The message is the same as the 10 December runs. The person, the firms and
every name are invented. The run was made exactly as the teacher runs were, by one fresh Claude
subagent working outside the repository, so the project's own `AGENTS.md` was not in its context;
its files are its own, unedited, and the builder took the captures.

Result: "23 h of work in 30.5 h of free time. It fits, with 7.5 h spare." The separate function
check ([`../2026-12-11-function-check/results.md`](../2026-12-11-function-check/results.md)) found
`--strict` exit 0. The phone view now stacks each day with its own blocks, which 10 December's
two HR runs did not.
