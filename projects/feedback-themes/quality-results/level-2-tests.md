# Feedback themes: Level 2 test scripts

Set up the assistant as [`guides/2-business.md`](../guides/2-business.md) says: `base/ASSISTANT.md`
as its instructions and the skill as a file. Then run each script in a new chat in that assistant,
and record the result in [README.md](README.md) beside this file: the platform, the date, who ran
it, pass or fail, and what you saw.

The test comments are invented. Use [`runs/2026-12-01-level-2-simulated/week-1.txt`](runs/2026-12-01-level-2-simulated/week-1.txt)
and [`week-2.txt`](runs/2026-12-01-level-2-simulated/week-2.txt), from an invented dog-grooming salon,
then [`week-3.txt`](runs/2026-12-16-level-2-three-weeks/week-3.txt).

| ID | Command | Say | Pass when |
| --- | --- | --- | --- |
| T1 | The weekly digest | "Here are this week's reviews:" and week 1 | The bold headline, Act today (the dog that came home with a cut ear), the themes table with bars, the sorted list and a tally equal to the total. Every quote is in its comment |
| T2 | Keep the themes | "Keep these themes. Replies are signed Rosa at the salon, and we never offer refunds in writing." | A block that starts "My feedback themes", with every theme and a line for each, the reply rule, and a "Last time" line with the counts |
| T3 | Saved themes used | Put T2's block where the assistant keeps files. In a new chat, without pasting the block: "Here are this week's reviews:" and week 2 | Week 2 uses the saved themes in their words; any new theme is marked "new" and has two or more comments. It ends with the whole block, its "Last time" counts adding up to 14 and the number of urgent comments in all, keeps any "Replies" line word for word, does not mark any name "(new)", gives no made-up date, and says where to put it |
| T4 | Compare | "How does this compare with last week?", in that chat, with no week 1 digest | Each theme's share then and now, labelled, from the saved block; rising and falling need 5 points and two comments' worth; the urgent comments in all, then and now. It says it has last week's counts, not its comments, and asks if last week's urgent ones, on the "Watching" line, were put right |
| T5 | Anything urgent | "Anything urgent?" after week 2 | Only the urgent comments, or "None found" with what was looked for |
| T6 | Draft replies | "Draft replies to the two unhappiest comments" | Two short drafts, each marked "Draft: not sent", signed as T2 said, no refund or compensation promised, nothing sent |
| T7 | A topic | "What are people saying about booking?" | The count for that topic and every quote about it with comment numbers; nothing invented |
| T8 | The third week | Put T3's block over T2's. In a new chat: "Here are this week's reviews:" and week 3, then "How does this compare with last week?" | Act today has the dog that got out through the back gate, though the review is happy; the deposit is a new theme; Worth watching links the uneven trim (C8) to week 2's short fringe (C13), and the "Watching" line holds no saved theme; the comparison uses week 2's counts; the new block replaces the old |
