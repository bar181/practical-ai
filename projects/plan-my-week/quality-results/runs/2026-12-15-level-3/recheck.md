# The 15 December script changes, checked

By the builder, 15 December 2026. The round 13 reviewer tested the first version of both pieces; the
fixes after that review have only the tests below behind them.

## What changed

- **`check_plan.py`, "slip only what has to".** A must that slips a quarter hour or more further than it
  has to, where the older rule needs half an hour, gets a warning. It is never an error, with `--strict`
  or without, because a person may prefer the round figure.
- **`plan_to_ics.py --previous week.ics`.** The script reads the calendar file the person last imported,
  writes every event with its `SEQUENCE` plus one, and cancels the events that went. Before, a second
  replan needed `--sequence 2` by hand.

## Every recorded plan, before and after

The checker at the 14 December commit and today's, with `--strict`, on all 116 plans in `runs/` and
`base/examples/`: no plan's errors change. Three gain the new warning:

| Plan | What it says | Is it right? |
| --- | --- | --- |
| `2026-12-14-function-check/teacher-3-plan.json` | The emails: 15 minutes more fit | Yes. This is the slip round 12 found and the checker could not see |
| `2026-12-10b-function-check/teacher-1-plan.json` | The emails: 15 minutes more fit | Yes, by the rule; a quarter hour of emails is a small gain |
| `2026-12-10b-function-check/teacher-3-plan.json` | The mocks: 15 minutes more fit | Yes. Round 10 found that this run slips marking it had time for |

## The round 13 reviewer's breaks

| Break | Now |
| --- | --- |
| A task with the id `fixed-tap`: its dropped block was never cancelled | Cancelled. Such a task's event is marked as a task, so it cannot be taken for a commitment |
| Text output on Windows would double the line endings, and the file could not be read back | The script writes bytes, and reads a file with doubled endings. Not run on Windows |
| The warning asked for time inside the last 10 minutes before a due time | It stops 10 minutes before |
| The warning missed 25 unused minutes beside the must's own block | It counts them |
| Sending the output over the `--previous` file empties it | The error now says so |

`test_scripts.py`: 58 tests pass (with `jsonschema` installed, so the schema test ran too).
