# Output contract check: Level 3 run, 30 November 2026

The output checked is [`plan.md`](plan.md) (what the person reads) followed by [`plan.json`](plan.json)
(the same plan for a program). The contract is "Output contract" in the project's `AGENTS.md`. The
input is invented: a freelance designer, Marlow Studio and Birchway Cafe are not real.

Checked by the same agent session that wrote the plan, so this is a self-check, not an independent
review.

| # | Contract item | Result | Evidence |
| --- | --- | --- | --- |
| 1 | A bold headline with the hours of tasks, the free hours, and the hours that fit and do not fit | Pass | First line: "Your week: **27.5 h of tasks, 30.5 h free.** 25.5 h fit; 2 h do not." All four numbers match the checker's `summary.week` (workload 27.5, free 30.5, planned 25.5, does_not_fit 2). Only the first two numbers are in bold, as the skill's template has it |
| 2 | "Must do this week": up to three tasks, each with its day | Pass | Two tasks: mockups (due Wednesday noon) and logo concepts (due Friday), each with its due day and planned days. They are the two tasks with `"must": true` in the JSON |
| 3 | The week: one row per working day, columns Day, Morning, Afternoon; blocks with times; fixed commitments in italics marked "(fixed)" | Pass | Five rows, Mon 30 Nov to Fri 4 Dec. Every block has a start and end time. All seven fixed items are in `*...*` with "(fixed)". A script compared every timed item in the table with `plan.json`: 19 in each, none missing on either side |
| 4 | "Does not fit": Task, Hours, Move, and a draft line for anyone who expects the work | Pass | One row: Sketch ideas for the January workshop, 2 h est., Next week. No one was named as waiting, so the row says "No message needed" instead of inventing a recipient. Matches `does_not_fit` in the JSON |
| 5 | The arithmetic: Day, Free, Planned, Buffer, with a total row | Pass | Table matches `check-round-1.json` day by day (7/6/1, 6.5/5.5/1, 7.5/7/0.5, 6.5/5/1.5, 3/2/1) and the total row 30.5/25.5/5 |
| 6 | "Start here": the first block | Pass | "Monday 9:30-12:00, Marlow homepage mockups v2", the first block in the JSON |
| 7 | Notes: assumptions marked "(assumed)", estimates marked "est.", what to check | Pass | Lunch and the 15% buffer are marked "(assumed)"; the start-before-9:30 assumption says "I assumed". All eight estimates listed with "est.". A "To check" line names the fixed commitments and the "Does not fit" choice |
| 8 | For an agent or a program: the plan as `plan-my-week/1` JSON that `check_plan.py` passes with exit 0 | Pass | `plan.json`, `"format": "plan-my-week/1"`; `check_plan.py plan.json --json` exit 0, `"ok": true`, no errors, no warnings ([`check-round-1.json`](check-round-1.json)) |

**Result: 8 of 8 pass.**

## The invariants

| Invariant | Result | Evidence |
| --- | --- | --- |
| Every task appears once, planned or under "Does not fit", hours add up | Pass | Checker: no task-total error. All eight tasks the person gave are in `tasks`, checked by hand against the message (the checker cannot do this part; see `break-attempts.md`) |
| No block overlaps a fixed commitment or another block | Pass | Checker: no overlap error |
| No block outside working hours or after its due day | Pass | Checker: no error. The "Wednesday noon" deadline is finer than the format can hold; the mockups finish Tuesday 12:00, checked by hand |

## Rules that never bend

| Rule | Result | Evidence |
| --- | --- | --- |
| No invented tasks, deadlines, meetings or people | Pass, with one assumption | The only added item is lunch 12:00-13:00, marked "(assumed)" as the skill's default |
| Estimates never cut; fixed commitments never move | Pass | No estimate was changed after planning; the fixed times are the ones the person gave |
| Never send, book or change a calendar | Pass | Only `week.ics` was written, for the person to import |
| Examples use invented data and say so | Pass in the run record | `note.md` and this file say the data is invented. `plan.md` itself does not, because it is the text as the person would receive it |
