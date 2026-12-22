# Plan my week: Plan format and checker

> Have an agent plan a week as JSON, check the hours with a script before anyone sees it, and export the blocks as a calendar file.

- **For:** agentic developers and coding agents: Claude Code, Codex and any agent that loads Agent Skills.
- **You need:** the skill folder, and Python 3.8 or later for the scripts. No packages, no keys, no network.
- **Tested:** the 59 script tests pass, and agent sessions followed this guide on invented weeks and tried to break the checker. See [the evidence](../quality-results/README.md). No person has run it yet, and no calendar app has imported its file.

## What you get

| Part | Where | What it gives you |
| --- | --- | --- |
| Agent skill | [`skills/plan-my-week/SKILL.md`](../skills/plan-my-week/SKILL.md) | The planning procedure and the output a person reads, portable to any agent that reads skills |
| Plan format | [`references/plan-format.md`](../skills/plan-my-week/references/plan-format.md) | `plan-my-week/1`: one JSON object per week, with a rule for every field |
| JSON Schema | [`references/plan-my-week-1.schema.json`](../skills/plan-my-week/references/plan-my-week-1.schema.json) | The format's shape for a validator in any language (draft 2020-12). The shape only: the arithmetic is the checker's job |
| Plan checker | [`scripts/check_plan.py`](../skills/plan-my-week/scripts/check_plan.py) | Fails on an overlap, a block outside working hours or after its due day and time, or a task whose hours do not add up. With `--baseline`, also on a dropped, added or cut task, a loosened deadline, a moved fixed commitment or stretched hours; with `--strict`, on too little spare, no `buffer_share`, a share below 0.15 with no `buffer_reason`, a must left out while a non-must or a must due later took its time, and any work left out while usable spare before its due point sat empty (half an hour beyond the minimum for a must, an hour for other work). A move the person chose themselves (`"person_chose": true` on a `does_not_fit` entry) is exempt from those last rules, and work that is not a must but needs what the spare cannot give (`"needs": "a garage slot"`) is exempt from the empty-room rule, with a warning that always shows the reason. A must gets no such pass. Warns on unknown fields, and on unknown keys inside `working_hours` and `from` (`"weds"`), and fails on them with `--strict` as the schema does, so a typo does not silently drop a rule. Reports free, planned, buffer and does-not-fit hours. The minimum spare is the plan's share rounded up to the half hour, as the skill rounds it. `--json` for a program, or `from check_plan import check` in Python |
| Calendar export | [`scripts/plan_to_ics.py`](../skills/plan-my-week/scripts/plan_to_ics.py) | The blocks as an iCalendar file the person imports. Event IDs survive a moved block, and `SEQUENCE` rises on a replan, so a replan updates the calendar. `--previous` writes a block the replan removed as cancelled. `--fixed` adds the fixed commitments; `--stamp` makes the file the same on every run; `--tz Europe/London` reads the times in the person's zone and writes them in UTC (Python 3.9 or later), and refuses a block at a time the clocks skip or repeat. The file has no `METHOD`: it is a plain calendar to import, not a scheduling message |
| Tests | [`scripts/test_scripts.py`](../skills/plan-my-week/scripts/test_scripts.py) | 59 tests for both scripts and the schema (the schema test runs only if `jsonschema` is installed) |

Each part works alone. The checker is useful without the skill: point it at a plan any program or
model wrote in the format.

## Install the skill

In Claude Code, inside a session:

```claude-code
/plugin marketplace add bar181/practical-ai
/plugin install plan-my-week@practical-ai
```

In any agent that reads skill folders, copy [`skills/plan-my-week/`](../skills/plan-my-week/) into its skills folder.

## Use it in a pipeline

1. Give the agent the skill and the person's to-do list, and ask for the plan and its JSON.
2. Compare the plan's tasks with the person's list once: one task per item, nothing added. Keep this
   first JSON as the baseline.
3. Check it with `--strict`. Exit 0 means the arithmetic holds, the spare is kept, musts go in by
   due day and nothing slips from an empty week; exit 1 lists every error. Without `--strict`, too little spare is only a warning.
4. Send the errors back to the agent and ask it to fix them, then check again with `--baseline`.
   Show the person the plan only after exit 0. The baseline also guards each task's title, due day
   and time, given day, allowed days and must, and (when it is a whole plan) the fixed commitments,
   the working hours and the spare share.
5. For a replan ("something came up"), write the new plan with `"from": {"day": "wed", "time":
   "10:00"}` and name the new task (and any meeting the person reported, by its title) with `--new`. Free time and the spare are then counted from that
   point, and a block that started before it must stay as it was, or end at the point.
6. If the person wants the blocks in their calendar, export the file and let them import it. After a
   replan, export again with `--previous` set to the calendar file they last imported, so blocks that
   moved are updated and blocks that went are cancelled. The script reads the file's `SEQUENCE` and
   writes the next one, for every later replan too, so you keep no count.

```sh
python3 skills/plan-my-week/scripts/test_scripts.py
python3 skills/plan-my-week/scripts/check_plan.py plan.json --json --strict --baseline first-plan.json
python3 skills/plan-my-week/scripts/check_plan.py replan.json --strict --baseline plan.json --new t11
python3 skills/plan-my-week/scripts/plan_to_ics.py plan.json --stamp 20261207T080000Z > week.ics
python3 skills/plan-my-week/scripts/plan_to_ics.py replan.json --previous week.ics > week-update.ics
```

From Python, the checker is one function with no side effects:

```python
import json, sys
sys.path.insert(0, "skills/plan-my-week/scripts")
from check_plan import check

errors, warnings, summary = check(json.load(open("plan.json")), baseline=None, strict=True, new=None)
# errors and warnings are lists of strings; summary["week"] has workload, free, planned,
# buffer, min_buffer and does_not_fit, in hours
```

The one mistake it exists to catch: a week that looks as if it fits because a task went missing, an
estimate shrank, or a block sits on top of a meeting. The checker counts every task's hours against
its estimate, and against the baseline, so a fix cannot hide any of those. What it cannot see is a
task that never reached the first plan: that is the one check by eye, in step 2.

## The output contract

What every run returns is in [`AGENTS.md`](../AGENTS.md#output-contract): the headline, the musts, the
week table, "Does not fit", the arithmetic, where to start, the notes, and for a program the
`plan-my-week/1` JSON that `check_plan.py` passes.

## Limits

- One working window per day; put breaks in as fixed commitments.
- Times are local "floating" times unless you pass `--tz`; the plan itself holds no time zone.
- Whether a calendar app applies an updated or cancelled event on import varies by app. None has
  been tried yet.
- The checker checks arithmetic, not judgement: it cannot say whether a task's estimate is right or
  whether the right things were chosen. The person decides that.

---

**Plan my week guides:** [Level 1, instant](1-instant.md) · [Level 2, business](2-business.md) · Level 3, engineers ·
[Back to the README](../README.md)
