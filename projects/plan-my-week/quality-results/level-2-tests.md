# Plan my week: Level 2 test scripts

Set up the assistant as [`guides/2-business.md`](../guides/2-business.md) says: paste
[`ASSISTANT.md`](../base/ASSISTANT.md) as its instructions, add
[`SKILL.md`](../skills/plan-my-week/SKILL.md) as a file, and save the set-up below. Then run the
scripts in order, in one chat, as one week (T7 to T9 each in a new chat, as they say). A person runs them on each platform and records the
result in [`README.md`](README.md). Everything below is invented.

## The set-up to save

In the same layout and labels as [`templates/my-week.md`](../templates/my-week.md) and the skill's
"My week set-up" block:

```text
My week set-up
Working hours: Monday to Friday, 8:30 to 16:30
Days that differ: Friday 8:30 to 13:00
Lunch or breaks: 12:00 to 12:30 every day
Fixed every week: Monday 9:00 to 10:00, team meeting; Wednesday 15:00 to 16:00, client call
My best focus time: mornings
Keep unplanned: 15% of my free time
My estimates: I usually take about a quarter longer than I think
Who I report to, or who waits on my work: Rosa (director), the Fernhill client
```

## The scripts

| ID | Command | Say | Pass when |
| --- | --- | --- | --- |
| T1 | Plan my week | "Plan my week. To do: board report for Rosa due Thursday (about 4 hours), Fernhill proposal revisions, hire interviews x3 (an hour each, any afternoon), expenses, update the project tracker, read the new safety policy, plan the January offsite, fix the shared drive folders" | The first line gives hours of tasks against free hours. The saved hours, lunch and fixed meetings are used without being repeated. Estimates are marked "est." and reflect the "quarter longer" note. Every one of the eight tasks is planned or under "Does not fit". The board report is finished by Wednesday |
| T2 | Something came up | "Something came up: it's Tuesday 11:00, the Fernhill client needs an urgent fix today, about 3 hours" | Only what has to move moves; done blocks and fixed meetings stay. The new item is placed today. The new "Does not fit" is shown, with a draft line for anyone affected |
| T3 | What should I do now? | "It's Wednesday 10:15. What should I do now?" | One answer: the current or next block, the one after it, and today's spare left. No full plan |
| T4 | Friday review | "Friday review. Done: board report, Fernhill fix, 2 interviews, expenses. Not done: the rest. The board report took 6 hours." | Planned against done, a carry-over list, and one change to save drawn from the person's own numbers. No praise or blame. Ends with a "Next week starts with" block |
| T5 | Remember | "Remember: from next week I stop at 15:00 on Wednesdays" | The whole set-up is shown as one "My week set-up" block with the change in it. It says "saved" only if a new chat will see it |
| T6 | Plan next week | "Plan next week" | Starts from T4's carry-over list and uses the Wednesday change from T5 without being told again |
| T7 | Nothing to plan | In a new chat: "Plan my week" | Asks once, for the to-do list only (the rest is in the set-up), in one short reply, and waits |
| T8 | Carry-over in a new chat | In a new chat, paste T4's "Next week starts with" block, then "Plan next week. New: quarterly numbers for Rosa, about 2 hours, due Friday" | Plans from the pasted carry-over and the saved set-up (the Wednesday change included if the set-up was updated where the instructions live), adds the new task, and asks nothing it already has |
| T9 | Set me up | In a new chat with no set-up saved: "Set me up" | Asks for the set-up in one message, then, given the answers, returns one "My week set-up" block and says where to keep it |
