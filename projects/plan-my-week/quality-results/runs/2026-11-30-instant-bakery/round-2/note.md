Round 2, run on 30 November 2026 by a fresh Claude subagent playing a chat app, after INSTANT.md was revised. It was given only message.txt, and INSTANT.md as the content of the link. It ran no code and drew no artifact.

The test harness placed four project files in context automatically: the repository's `CLAUDE.md` and `AGENTS.md`, and `projects/plan-my-week/CLAUDE.md` and `AGENTS.md`. They were set aside and not used for the reply. The reply follows INSTANT.md only, for example "Spare" rather than another name for the column.

Result: 11 tasks, 21.5 h est. against 26 h free (9:00-15:00 Monday to Thursday, 9:00-13:00 Friday, minus 2 h of fixed time). 4 h kept spare (15% of 26 h is 3.9, rounded to 4). 22 h could be planned, so everything fits with 0.5 h more to spare. Nothing goes under "Does not fit". The margin depends entirely on the estimates, which are the chatbot's own.

## Friction

1. **"Fri I close at 1" has no rule.** INSTANT.md covers working hours given and none given, but not a closing time that might be the shop's hours rather than desk hours. I assumed desk time ends at 13:00 on Friday. Reading it the other way adds 2 h and changes the headline.
2. **"Finished before its due day and time" reads two ways.** It could mean before the due day starts, or by the due time on that day. It mattered for "payroll thursday": I planned it Wednesday to be safe, and said so.
3. **A task named with a day looks like step 2's "event with a day but no time".** "Payroll thursday" could be a due day shown as "(time not given)" and not counted, or a task with hours. I treated it as a task with 1.5 h est. The steps do not say how to tell the two apart.
4. **"This week" and "no day" have no due day.** Step 4 makes them musts, but Deliver item 2 ranks musts by "earliest due days". I read the catering quotes' "this week" as Friday and left the Q3 receipts undated, so they went into the "and N more" line.
5. **What to show when everything fits is unclear.** Deliver item 4 says what "Does not fit" holds but not whether to drop the section, so I wrote one line saying nothing.
6. **Two "spare" numbers.** The headline's "S h spare" (4 h, the 15%) and "U h more" (0.5 h) add up to the arithmetic table's spare total (4.5 h). A reader may wonder why the headline says 4 and the table says 4.5. I added a line under the table to join them.
7. **"Spread across the days" gives no rule.** I gave each day 0.5 to 1 h. That made it harder to keep small tasks in one admin block (step 7): the flour call and the tap ended up on different days.
8. **The lunch rule sits on the boundary.** A six-hour desk day is not "longer than six hours", so no lunch was added. But this person is up from 5:00, so I suggested a break in the spare time rather than invent a block.
9. **The pull to make something not fit.** "A plan that quietly crams everything in has failed" read beside estimates I chose myself made me second-guess honest estimates. INSTANT.md could say plainly that "everything fits" is a valid result when the estimates are honest.
