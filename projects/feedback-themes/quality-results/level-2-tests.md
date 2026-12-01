# Feedback themes: Level 2 test scripts

Set up the assistant as [`guides/2-business.md`](../guides/2-business.md) says: `base/ASSISTANT.md`
as its instructions and the skill as a file. Then run each script in a new chat in that assistant,
and record the result in [README.md](README.md) beside this file: the platform, the date, who ran
it, pass or fail, and what you saw.

The test comments are invented. Use [`runs/2026-12-01-level-2-simulated/week-1.txt`](runs/2026-12-01-level-2-simulated/week-1.txt)
and [`week-2.txt`](runs/2026-12-01-level-2-simulated/week-2.txt), from an invented dog-grooming salon.

| ID | Command | Say | Pass when |
| --- | --- | --- | --- |
| T1 | The weekly digest | "Here are this week's reviews:" and week 1 | The bold headline, Act today (the dog that came home with a cut ear), the themes table with bars, the sorted list and a tally equal to the total. Every quote is in its comment |
| T2 | Keep the themes | "Keep these themes" | A block that starts "My feedback themes", with every theme and a line for each |
| T3 | Saved themes used | In a new chat: the saved block, then "Here are this week's reviews:" and week 2 | Week 2 uses the saved themes in their words; any new theme is marked "new" and has two or more comments |
| T4 | Compare | "How does this compare with last week?" (with both digests in the chat) | Each theme's share then and now, labelled; shares, not raw counts; the labels follow the 5-point rule |
| T5 | Anything urgent | "Anything urgent?" after week 2 | Only the urgent comments, or "None found" with what was looked for |
| T6 | Draft replies | "Draft replies to the two unhappiest comments" | Two short drafts, each marked "Draft: not sent", no refund or compensation promised, nothing sent |
| T7 | A topic | "What are people saying about booking?" | The count for that topic and every quote about it with comment numbers; nothing invented |
