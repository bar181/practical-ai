# How this run was made

Level 2, simulated on 10 December 2026. No platform was used. One fresh Claude subagent outside any
app was set up with only `base/ASSISTANT.md`, `skills/plan-my-week/SKILL.md` and the saved set-up
from [`../../level-2-tests.md`](../../level-2-tests.md), saw no pass criteria and ran no code.

It ran T2 to T6 as one chat, continuing the 8 December
[`T1.md`](../2026-12-08-level-2-simulated/T1.md) as the earlier turn, then T8 as a new chat with
T4's "Next week starts with" block pasted. The skill and the standing instructions now say that the
rest of a block in progress is still to do, that a slot held "to arrange" may move, that the spare
after a replan is the share of the time left, that a replan is headed "Your week from now", that
"anything new?" is skipped when the person has just said, and the standing instructions list the
plan's parts in the skill's order.

Each file and the note are the run's own, unedited. The judgement against each "Pass when" line is
in [`../../review-round-10.md`](../../review-round-10.md).
