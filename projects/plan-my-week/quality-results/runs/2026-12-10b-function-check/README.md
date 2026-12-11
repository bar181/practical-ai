# How this check was made

A separate Claude subagent on 10 December 2026 checked the second-text runs
([`../2026-12-10b-instant-teacher/`](../2026-12-10b-instant-teacher/README.md) and
[`../2026-12-10b-instant-hr/`](../2026-12-10b-instant-hr/README.md)) without reading the
instructions that made them. Everything here is its own: [`results.md`](results.md), the four plans
transcribed from the replies, their `check_plan.py --strict` outputs, and one alternative plan of
its own (`alt-teacher-3-plan.json`, marked as not a reply) that marks every script by Thursday
period 3 with the full spare kept.
