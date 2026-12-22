# The week plan format: `plan-my-week/1`

One JSON object per week. Write it when an agent or a program needs the plan, then run
`scripts/check_plan.py` on it. People read the Markdown plan in `SKILL.md`; this is the same plan for
a program.

## Contents

- [An example](#an-example)
- [The fields](#the-fields)
- [What the checker enforces](#what-the-checker-enforces)
- [Running the checker](#running-the-checker)

## An example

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

## The fields

| Field | Rule |
| --- | --- |
| `format` | Always `plan-my-week/1` |
| `week_of` | The Monday of the week, `YYYY-MM-DD`. Used only for calendar dates |
| `working_hours` | `default` applies Monday to Friday. Any day can be given as `[start, end]` or `null` for a day off, a public holiday included: the checker does not know the calendar, so it cannot tell you one was missed. Saturday and Sunday are off unless given. One window per day: put a lunch break in `fixed` |
| `buffer_share` | Optional. The share of free time to leave unplanned, from 0 to 1. The checker rounds it up to the half hour, as the skill does, and warns when less is left |
| `buffer_reason` | Optional. Why `buffer_share` is below the skill's 0.15, in a few words: "the set-up says 10%". A smaller share is the person's choice, never the planner's |
| `fixed` | Commitments that do not move: `day` (`mon` to `sun`), `start`, `end` (24-hour `HH:MM`), `title`, and `assumed: true` if the planner assumed it (a lunch hour, the part of a day on call). Keep "(assumed)" out of the title: the title can go into a calendar |
| `tasks` | Every task the person gave, once: a unique `id`, their `title` in their words, `hours` (a number above 0), `estimated` (true if the planner estimated it), `due` (`mon` to `sun`, `later`, or `null`), an optional `due_time` (`HH:MM` on the due day, for "Wednesday noon"), an optional `on` (`mon` to `sun`, for a task the person gave a day: "payroll Thursday"), an optional `days` (the days it can happen, when it needs someone who is only in some days: `["tue", "thu"]`) and `must` (true if it has to happen this week) |
| `blocks` | Planned work: `day`, `start`, `end`, `task` (an id from `tasks`). Buffer time is left empty, never written as a block |
| `events` | Optional. Things with a day but no time ("demo Thursday"): `day` and `title`. Not counted against free hours |
| `from` | Optional, for a replan: `{"day": "wed", "time": "10:00"}`, the point it starts from. Free hours and the spare are counted from here. Blocks that started before it are the past: with `--baseline` each must stay as it was, or end at the point if it was still running |
| `does_not_fit` | Hours of a task that are not planned this week: `task`, `hours`, `move` (`next week`, `cut`, `hand off`, `drop` or `ask`), an optional `note`, an optional `person_chose` (true when the person chose this move themselves: "Sam does payroll this week". Never set it for a move the planner chose), and an optional `needs` (what work that is not a must needs that the plan's spare cannot give, in two words or more: "a garage slot", "a clear day") |

## What the checker enforces

For every task, scheduled hours plus `does_not_fit` hours equal its `hours`. Nothing is lost, and no
estimate is quietly shrunk to make the week fit. Blocks sit inside working hours, never overlap a
fixed commitment or each other, and never fall after their task's due day (or, with `due_time`,
end after that time on the due day). A task with `on` is planned on that day only. A `must` task, or one due
this week, that does not fit is a warning: the person has someone to tell. With `--strict` it is an
error when the plan could have kept it:

- a task that is not a must, with no due day, takes time the must could have used ("musts go in first");
- a must due later, with no day of its own, takes time before the first must's due point, on a day
  the first must could use ("musts go in by due day");
- the usable spare before the must's due day and time is more than the plan's minimum spare by half
  an hour or more ("plan the must into it"). Under half an hour, down to a quarter, it is a warning
  only ("slip only what has to");
- usable spare sits before the must's due point while work due later, or not a must, is planned
  after it ("spare in the wrong place": swap them, and the week keeps the same spare).

The last rule holds for other work too, once the room holds a real block: work that is not a must
and slips while the week keeps an hour or more of usable spare beyond the minimum before it is due
(or all of what slipped, if that is under an hour) is a warning (an error with `--strict`). The spare is a floor, not a place to leave work out of an empty week. A move the person
chose (`"person_chose": true`) is theirs, so none of these rules counts it. Work that is not a must
and needs what the spare cannot give (`"needs": "a garage slot"`: a place, a clear day, someone who
is away; two words at least) is not counted by the empty-room rule either, since spare at a desk is
no use to it. A must gets no such pass. The checker always warns, so a person sees the reason. With
`--baseline` a whole plan, a fix may not add a `needs` the baseline did not have, or give it more
hours, unless the task is named with `--new`. A first plan checked against the task list alone has
no moves to compare, so read its `needs` reasons with the person. With `--baseline`, a fix
or replan may not add `person_chose` to a task the baseline did not mark (name the task with `--new`
if the person made the move since). A task given a day, or one whose `days` all fall on or before a
must's due day, had nowhere later to go, so it is not counted as taking the must's time.

The checker only knows the tasks in the file. A task never written into `tasks`, or an estimate cut
in `tasks` itself, adds up. So compare the first plan's tasks with the person's own list once, then
pass that plan as `--baseline` on every later round: a fix can then neither drop a task nor shrink
an estimate.

The checker treats the minimum spare (`buffer_share` of the free hours, rounded up to the half hour
as the skill rounds it: 15% of 26 h is 3.9 h, so 4 h) as a warning, or as an error with `--strict`.
Only gaps of half an hour or more count toward it: a quarter hour between two blocks is no time for
a surprise. The summary reports both `buffer` and `usable_buffer`. With `--strict`, a plan with no
`buffer_share` is an error, and so is a share above 0 but below 0.15, by any amount, with no `buffer_reason`. `week_of`
must be a Monday. With `--baseline`, a task that is not in the baseline is an error too: a fix must
not invent work. When the person adds a task, make a new baseline.

The calendar export gives each event an ID made of the week, the task and its block number, so a
replan's file updates the events it moved instead of adding copies, as long as the blocks keep
their order. Each event carries a `SEQUENCE`. Pass `--previous week.ics`, the calendar file the
person last imported, and the new file's `SEQUENCE` is one higher, and each earlier event the replan
no longer has is written as cancelled. `--previous EARLIER.json` works from the earlier plan instead;
it writes 1, so on a second replan pass `--sequence` yourself.

A JSON Schema for the shape is in [`plan-my-week-1.schema.json`](plan-my-week-1.schema.json), for a
validator in any language. It checks fields and types only; the arithmetic is the checker's.

With `--baseline`, the checker also stops a fix from changing a task's title, `due`, `due_time`,
`on`, `days` or `must`, and, when the baseline is a whole plan, from removing or moving a fixed
commitment, changing the working hours or lowering `buffer_share`. A replan that adds what came up
names the new task ids, and the title of any fixed commitment the person reported, with `--new`
(`--new t11,"Incident call"`), and sets `from`. Unknown fields are a warning, and an error with
`--strict` (the schema rejects them too), so a typo such as `due_tme` is not silently ignored. With no `buffer_share`, the spare is not checked, and the
checker says so.

## Running the checker

```sh
python3 scripts/check_plan.py plan.json          # a summary, then warnings and errors; exit 1 on any error
python3 scripts/check_plan.py plan.json --json   # {"ok", "errors", "warnings", "summary"}
python3 scripts/check_plan.py plan.json --baseline first-plan.json   # also: no task dropped, added or cut
python3 scripts/check_plan.py plan.json --strict  # too little spare is an error, not a warning
python3 scripts/check_plan.py replan.json --strict --baseline plan.json --new t11   # a replan with "from" set
python3 scripts/plan_to_ics.py plan.json > week.ics   # the blocks as a calendar file the person imports
python3 scripts/plan_to_ics.py replan.json --previous week.ics > update.ics   # moved blocks updated, removed ones cancelled
python3 scripts/plan_to_ics.py plan.json --tz Europe/London > week.ics   # times in the person's zone, written in UTC
```
