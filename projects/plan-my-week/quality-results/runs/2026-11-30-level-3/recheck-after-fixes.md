# Re-check after the fixes

Run on 30 November 2026 by the builder session (not the session that made the files above), after
`check_plan.py` gained `--baseline` and `due_time` in answer to [`break-attempts.md`](break-attempts.md).
The bad plans are the ones that session made; none was changed except where said.

| # | Bad plan | Command | Exit | Caught? | What the checker said |
| --- | --- | --- | --- | --- | --- |
| 3 | `bad-3-task-deleted-everywhere.json` | `check_plan.py break/bad-3-task-deleted-everywhere.json --baseline plan-round-1.json` | 1 | Yes | `task 't8' (Sketch ideas for the January workshop) is in the baseline but not in this plan: a task was dropped` |
| 4 | `bad-4-shrunk-estimate.json` | `check_plan.py break/bad-4-shrunk-estimate.json --baseline plan-round-1.json` | 1 | Yes | `task 't1' (Marlow homepage mockups v2): 5 h here, 8 h in the baseline: an estimate was cut` |
| 5 | `bad-5-after-wed-noon.json`, with `"due_time": "12:00"` added to t1 in a scratch copy | `check_plan.py <copy>` | 1 | Yes | `blocks[7] wed 13:00-16:00 (t1): ends after 't1' is due (wed 12:00)` |
| | The passing `plan.json` | `check_plan.py plan.json --baseline plan-round-1.json` | 0 | Passes | `ok` |

What still holds: the checker cannot know about a task that was never written into the first plan.
The baseline has to be compared with the person's own list once, by the agent's step 1 or by the
person. The engineer guide now says so. The test file gained two tests for these cases (20 in all).
