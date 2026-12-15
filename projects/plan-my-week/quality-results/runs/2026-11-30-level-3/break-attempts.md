# Trying to break the checker

Each bad plan is a copy of the passing [`plan.json`](plan.json) with one change, made by a script.
The files and the checker's `--json` output for each are in [`break/`](break/). Command:
`python3 skills/plan-my-week/scripts/check_plan.py break/<file>.json --json`. Invented data.

The two asked for:

| # | Bad plan | Change | Exit | Caught? | What the checker said |
| --- | --- | --- | --- | --- | --- |
| 1 | `bad-1-lost-task.json` | The workshop sketch (t8) stays in `tasks` but its `does_not_fit` entry is deleted, so the task silently vanishes from the plan | 1 | Yes | `task 't8' (Sketch ideas for the January workshop): 2 h estimated, but 0 h scheduled and 0 h listed as not fitting` |
| 2 | `bad-2-block-over-meeting.json` | Thursday's prototyping block moved from 13:00-15:00 to 14:00-16:00, on top of the 15:00-16:00 portfolio review call | 1 | Yes | `blocks[10] thu 14:00-16:00 (t6): overlaps the fixed commitment 'Portfolio review call' (15:00-16:00)` |

Three more, to find the edges the guide's claim covers:

| # | Bad plan | Change | Exit | Caught? | Why |
| --- | --- | --- | --- | --- | --- |
| 3 | `bad-3-task-deleted-everywhere.json` | t8 deleted from `tasks` and from `does_not_fit` | 0 | No | The checker only knows the tasks in the file. A task lost before the JSON was written is invisible to it. The week now reads 25.5 h of tasks and everything fits |
| 4 | `bad-4-shrunk-estimate.json` | Mockups `hours` 8 changed to 5 and Tuesday's 3 h mockups block removed | 0 | No | The estimate is an input to the checker, not something it checks. A shrunk estimate with matching blocks adds up |
| 5 | `bad-5-after-wed-noon.json` | Mockups and case study swap slots: the last 3 h of mockups move to Wednesday 13:00-16:00, after the Wednesday noon deadline | 0 | No | `due` holds a day only, so a block on the due day after the due time passes |

## What this shows

- The checker reliably catches what is inside the file: a task whose hours do not add up (1) and a
  block on a meeting (2).
- It cannot catch a task dropped from `tasks`, or an estimate shrunk in `tasks` (3, 4). The guide
  says "a week that looks as if it fits because a task went missing, an estimate shrank, or a block
  sits on top of a meeting ... The checker counts every task's hours, so none of those can pass."
  That holds only when the task list and estimates in the JSON are right. Something outside the
  checker (the agent's own step 1, a person, or a second input such as the original task list) has
  to guard them.
- Deadlines with a time ("Wednesday noon") are not expressible, so they are checked by hand (5).
