# The week plan format: `plan-my-week/1`

One JSON object per week. Write it when an agent or a program needs the plan, then run
`scripts/check_plan.py` on it. People read the Markdown plan in `SKILL.md`; this is the same plan for
a program.

```json
{
  "format": "plan-my-week/1",
  "week_of": "2026-12-07",
  "working_hours": { "default": ["09:00", "17:00"], "fri": ["09:00", "13:00"] },
  "buffer_share": 0.15,
  "fixed": [
    { "day": "mon", "start": "10:00", "end": "11:00", "title": "Team meeting" }
  ],
  "tasks": [
    { "id": "t1", "title": "Write the December newsletter", "hours": 3, "estimated": true, "due": "wed", "must": true }
  ],
  "blocks": [
    { "day": "mon", "start": "09:00", "end": "10:00", "task": "t1" }
  ],
  "does_not_fit": [
    { "task": "t3", "hours": 3, "move": "next week", "note": "Start the rest on Monday" }
  ]
}
```

| Field | Rule |
| --- | --- |
| `format` | Always `plan-my-week/1` |
| `week_of` | The Monday of the week, `YYYY-MM-DD`. Used only for calendar dates |
| `working_hours` | `default` applies Monday to Friday. Any day can be given as `[start, end]` or `null` for a day off. Saturday and Sunday are off unless given. One window per day: put a lunch break in `fixed` |
| `buffer_share` | Optional. The share of free time to leave unplanned, from 0 to 1. The checker warns when less is left |
| `fixed` | Commitments that do not move: `day` (`mon` to `sun`), `start`, `end` (24-hour `HH:MM`), `title`, and `assumed: true` if the planner assumed it (a lunch hour, the part of a day on call). Keep "(assumed)" out of the title: the title can go into a calendar |
| `tasks` | Every task the person gave, once: a unique `id`, their `title` in their words, `hours` (a number above 0), `estimated` (true if the planner estimated it), `due` (`mon` to `sun`, `later`, or `null`), an optional `due_time` (`HH:MM` on the due day, for "Wednesday noon"), an optional `on` (`mon` to `sun`, for a task the person gave a day: "payroll Thursday"), an optional `days` (the days it can happen, when it needs someone who is only in some days: `["tue", "thu"]`) and `must` (true if it has to happen this week) |
| `blocks` | Planned work: `day`, `start`, `end`, `task` (an id from `tasks`). Buffer time is left empty, never written as a block |
| `events` | Optional. Things with a day but no time ("demo Thursday"): `day` and `title`. Not counted against free hours |
| `does_not_fit` | Hours of a task that are not planned this week: `task`, `hours`, `move` (`next week`, `cut`, `hand off`, `drop` or `ask`) and an optional `note` |

## What the checker enforces

For every task, scheduled hours plus `does_not_fit` hours equal its `hours`. Nothing is lost, and no
estimate is quietly shrunk to make the week fit. Blocks sit inside working hours, never overlap a
fixed commitment or each other, and never fall after their task's due day (or, with `due_time`,
end after that time on the due day). A task with `on` is planned on that day only. A `must` task, or one due
this week, that does not fit is a warning: the person has someone to tell.

The checker only knows the tasks in the file. A task never written into `tasks`, or an estimate cut
in `tasks` itself, adds up. So compare the first plan's tasks with the person's own list once, then
pass that plan as `--baseline` on every later round: a fix can then neither drop a task nor shrink
an estimate.

The checker treats the minimum spare (`buffer_share`) as a warning, or as an error with `--strict`;
the skill rounds the spare up to the half hour, so a plan made by the skill clears it. `week_of`
must be a Monday. With `--baseline`, a task that is not in the baseline is an error too: a fix must
not invent work. When the person adds a task, make a new baseline.

The calendar export gives each event an ID made of the week, the task and its block number, so a
replan's file updates the events it moved instead of adding copies, as long as the blocks keep
their order.

Not yet in the format: a replan's "from now" point. Check a replan as a new plan for the rest of the week.

```sh
python3 scripts/check_plan.py plan.json          # a summary, then warnings and errors; exit 1 on any error
python3 scripts/check_plan.py plan.json --json   # {"ok", "errors", "warnings", "summary"}
python3 scripts/check_plan.py plan.json --baseline first-plan.json   # also: no task dropped, added or cut
python3 scripts/check_plan.py plan.json --strict  # too little spare is an error, not a warning
python3 scripts/plan_to_ics.py plan.json > week.ics   # the blocks as a calendar file the person imports
```
