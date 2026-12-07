Level 3, 7 December 2026, by the builder (a Claude session). `tests.txt` is the test run (46 tests,
OK, with `jsonschema` installed). `review-7-breaks/` holds the round 7 reviewer's invented break
plans and `make.py`, which made them, copied unchanged from the reviewer's scratchpad.

# What changed in the checker today

Round 6's breaks, closed in the morning, each with a test:

- **R6, musts by due day.** A must that slips while a must due later took time before its due point,
  on a day it could use, is an error under `--strict`.
- **R8, work slipping from an empty week.** Any task that slips while the week's usable spare beyond
  the minimum, before its due point, is half an hour (a must) or an hour (other work, or all of what
  slipped if less) is an error under `--strict`.
- **R9, the person's own move.** `"person_chose": true` on a `does_not_fit` entry exempts it from the
  three rules above. Schema, `KNOWN` and `plan-format.md` updated.
- **R7a.** A share of 0.145 with no `buffer_reason` is now caught.
- **The empty-room message** gives the week's usable spare, the excess over the minimum and the part
  before the due point, so its figures add up.

The round 7 reviewer then broke the new rules with 19 plans. Three holes were closed in the
afternoon, each with a test:

- **B7d, a regression from the morning:** a task with no due day never counted Sunday. Fixed.
- **B2 and B3:** a task with any `days` list escaped the order rules, even a list of all five
  weekdays. Now a task is excused only if it was given a day, or every day it may happen on is on
  or before the slipping must's due day.
- **B12:** a replan could add `person_chose` to drop part of a must, and `--baseline` did not see it.
  Now, with `--baseline`, `person_chose` on a task the baseline did not mark is an error unless the
  task is named with `--new`.

Every break plan now gives the exit code the reviewer expected, except B8 (a planner setting
`person_chose` itself), which the checker cannot tell apart from the person's choice, by design.

# Re-run on every recorded plan

60 recorded `plan-my-week/1` files, the checker of 4 December against today's, both with `--strict`
and no baseline. Three change from exit 0 to exit 1, and all three are break files from 30 November
and 2 December that were built to fail with `--baseline` (a shrunk estimate, stretched hours, a
demoted must). Under `--strict` alone they now also fail, because each leaves work out of a week
with room for it. Each is a true catch. No other result changed.
