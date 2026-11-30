# Plan my week: Plan format and checker

> Have an agent plan a week as JSON, check the hours with a script before anyone sees it, and export the blocks as a calendar file.

- **For:** agentic developers and coding agents: Claude Code, Codex and any agent that loads Agent Skills.
- **You need:** the skill folder, and Python 3.8 or later for the scripts. No packages, no keys, no network.
- **Tested:** the 24 script tests pass, and one agent session followed this guide on an invented week and tried to break the checker. See [the evidence](../quality-results/README.md). No person has run it yet.

## What you get

| Part | Where | What it gives you |
| --- | --- | --- |
| Agent skill | [`skills/plan-my-week/SKILL.md`](../skills/plan-my-week/SKILL.md) | The planning procedure and the output a person reads, portable to any agent that reads skills |
| Plan format | [`references/plan-format.md`](../skills/plan-my-week/references/plan-format.md) | `plan-my-week/1`: one JSON object per week, with a rule for every field |
| Plan checker | [`scripts/check_plan.py`](../skills/plan-my-week/scripts/check_plan.py) | Fails on an overlap, a block outside working hours or after its due day and time, or a task whose hours do not add up. With `--baseline`, also on a dropped, added or cut task; with `--strict`, on too little spare. Reports free, planned, buffer and does-not-fit hours. `--json` for a program |
| Calendar export | [`scripts/plan_to_ics.py`](../skills/plan-my-week/scripts/plan_to_ics.py) | The blocks as an iCalendar file the person imports. Event IDs survive a moved block, so a replan updates the calendar. `--fixed` adds the fixed commitments; `--stamp` makes the file the same on every run |
| Tests | [`scripts/test_scripts.py`](../skills/plan-my-week/scripts/test_scripts.py) | 24 tests for both scripts |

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
3. Check it. Exit 0 means the arithmetic holds; exit 1 lists every error.
4. Send the errors back to the agent and ask it to fix them, then check again with `--baseline`.
   Show the person the plan only after exit 0.
5. If the person wants the blocks in their calendar, export the file and let them import it.

```sh
python3 skills/plan-my-week/scripts/test_scripts.py
python3 skills/plan-my-week/scripts/check_plan.py plan.json --json --baseline first-plan.json
python3 skills/plan-my-week/scripts/plan_to_ics.py plan.json --stamp 20261207T080000Z > week.ics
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
- Times are local "floating" times; the export writes no time zone.
- The checker checks arithmetic, not judgement: it cannot say whether a task's estimate is right or
  whether the right things were chosen. The person decides that.

---

**Plan my week guides:** [Level 1, instant](1-instant.md) · [Level 2, business](2-business.md) · Level 3, engineers ·
[Back to the README](../README.md)
