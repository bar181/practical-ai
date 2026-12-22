# Independent check of the week plan replies

**Verdict:** All five plans add up, meet every deadline, lose or invent no item, and pass the strict checker; the real fault is one wrong public holiday claim in C-T6, plus six small slips in wording and assumptions.

Everything here is invented test data. I checked the replies against the person's own words only.

## Faults, worst first

1. **C-T6, Notes, "I found no public holiday on 1 to 5 February in the places I know of".** This is wrong. Ireland's St Brigid's Day bank holiday is the first Monday in February, which is Monday 1 February 2027. Mexico's Constitution Day is also kept on the first Monday in February, so 1 February there too. Sri Lanka's Independence Day is Thursday 4 February. In South Korea, Lunar New Year falls on Saturday 6 February 2027, so the Seollal holiday covers Friday 5 February. Why it matters: in T1 the same chat named holidays in Australia and India, so the person has reason to trust a "none". Someone in Ireland gets a full Monday planned (2 h of Fernhill revisions, the tracker and the last interview) on a day off. The week would still fit: free time drops to 25 h, with 12 h planned and 13 h spare against a 4 h minimum. The reply should have named the holiday and said so.

2. **A, the Thursday plan (10:00-12:00 spring menu descriptions).** The reply assumes the health inspection is on Thursday, with no time given, then plans two hours of writing on Thursday morning. It does not say the two could clash. There is a fallback (Friday 10:30-12:00 is spare, before the Friday 12:00 deadline), but the reply never points to it.

3. **A, "due to printer friday 12".** The reply reads this as Friday 12:00 and makes the menu a must this week. Friday 12 February 2027 is also a real Friday, and a spring menu printed in mid February is plausible. The reply flags other doubts ("please check") but not this one. Planning the menu early does no harm. But the must count, the deadline in "Must do this week" and the Friday note all depend on this reading.

4. **A, "The estimate that matters most", "you would have no slack left before Thursday".** This overstates the problem. If the prep takes 5 h and uses Mon 16:00-18:00 and Wed 11:00-12:00, 1.5 h of spare still sits before Thursday (Tue 16:30-17:00 and Wed 16:00-17:00), and the week keeps 6 h. The error leans cautious, but the figure is wrong.

5. **A, "This rests on", the 14 h case.** It says that if 15:00-17:00 is not working time, "it only fits if nothing goes wrong". The arithmetic holds: 2 h spare against a 2.5 h minimum. But the interviews must be on a "Tue or Wed afternoon", and without 15:00-17:00 there is no afternoon slot (service 12-3, break 17:00-18:00, service 6-10). In that case the interviews cannot happen as the person asked, and the reply does not say so.

6. **C-T1, "12.5 of the 19.5 h are my estimates".** The tasks the reply marks "est." add up to 11.5 h (4 + 0.5 + 0.5 + 1.5 + 2.5 + 2.5). You only get 12.5 h by counting the extra hour the person's own "quarter longer" rule adds to their 4 h board report as the planner's estimate, and the reply's own notes say otherwise. The same line names Fernhill (4 h) and the offsite (2.5 h) as the main estimates, though the shared drive folders are also 2.5 h. This is small, but it is the line meant to show how far to trust the plan.

7. **C-T2, "I counted Monday and this morning as done".** The replan assumed all of Monday's work was done without asking. In T4 the person said the project tracker (planned Monday 12:30-13:30 with expenses) was not done. So T2's "17 h of work" was 0.5 h low. The reply did state the assumption, so this is low risk, but asking would have been better.

8. **C-T4, the "Next week starts with" block.** It lists Fernhill proposal revisions as "4 h; no due day" and drops the fact that it was a must (assumed, because the client waits). T6 made it a must again from the set-up, but if the block is pasted into a new chat, it carries no must. This is low risk.

I found no fault in B.

## Checker exit codes (`--strict`)

| Reply | Command | Exit code | Fault |
| --- | --- | --- | --- |
| A | `check_plan.py A-plan.json --strict` | 0 | None |
| B | `check_plan.py B-plan.json --strict` | 0 | None |
| C-T1 | `check_plan.py C-T1-plan.json --strict` | 0 | None |
| C-T2 | `check_plan.py C-T2-plan.json --strict --baseline C-T1-plan.json --new c9` | 0 | None |
| C-T6 | `check_plan.py C-T6-plan.json --strict` | 0 | None |

No exit was non-zero, so there was no fault to assign to the reply or the checker. One checker quirk: in C-T2 its first line says "23.5 h of tasks, 23 h free". The task total covers the whole week, work already done included, while free time counts from the replan point. The reply's "17 h of work from now" is the right figure. The checker cannot see time-of-day limits such as "afternoon", public holidays, or carry-over against what the person said was done. I checked those by hand.

### How I typed the plans

- **A:** Working hours Monday 10:00-18:00, Tuesday to Friday 10:00-22:00. The services, the 17:00-18:00 break (assumed), Monday lunch (assumed), the bank run and the P&L review (length assumed) are `fixed`. The P&L review is on the person's list but the reply treats it as fixed, so it is not a task. The reply's Monday 14:00-15:00 "Admin: dishwasher, glassware quote" is typed as 14:00-14:30 dishwasher and 14:30-15:00 glassware; the reply gives no order. Glassware is one 1 h task with two blocks. The interviews have `days: [tue, wed]`; the format cannot hold "afternoon". Health inspection prep is due Wednesday ("before thursday"). The inspection is an `event` on Thursday.
- **B:** Monday is `null` (the reply's assumed holiday), with office hours still listed as fixed there. The mentor lunch is fixed (time assumed). The two manuscript reviews are one 6 h task. The IRB amendment is 2 h, not marked as an estimate (the top of the person's range). Email is due Friday (assumed in the reply).
- **C-T1:** The board report is 5 h, not marked as an estimate: the person's 4 h plus their set-up's quarter. The format holds one number. The three interviews are one 3 h task. Monday's admin hour is typed as 12:30-13:00 expenses and 13:00-13:30 tracker.
- **C-T2:** C-T1 with `from` Tuesday 11:00. The Tuesday board report block is cut to 08:30-11:00, and the new task c9 is the Fernhill urgent fix (4 h, due Tuesday, a must).
- **C-T6:** Wednesday's working hours are 08:30-15:00. The client call stays fixed at 15:00-16:00, outside those hours, as the reply keeps it.

## Items and sums per reply

| Reply | Person's items | In the reply once | Invented | Free / planned / spare (reply) | By hand | Deadlines |
| --- | --- | --- | --- | --- | --- | --- |
| A | 9 (8 tasks, plus the P&L review as a fixed slot) | Yes, all 9 | None | 21 / 12 / 9 h | Match. Task hours add to 12. "6.5 of 12 h are estimates" is right. 9 h is 43%, and the minimum is 3.5 h | All met: rota Monday (due Wednesday), prep Tuesday (before Thursday), menu Thursday (due Friday 12:00), till Monday (Kev's day), interviews Tuesday afternoon |
| B | 9 (8 tasks, plus the mentor lunch as a fixed slot) | Yes, all 9 | None | 24.5 / 19.5 / 5 h | Match on every day. Task hours add to 19.5. "5 h are estimates" is right. The minimum is 4 h | All met: reagent Tuesday 11:15 (before 12:00), Maya's letter Tuesday, grant done Wednesday 11:00, slides Wednesday (before Thursday 14:00), reviews Wednesday and Friday |
| C-T1 | 8 | Yes, all 8 | None | 32 / 19.5 / 12.5 h | Match. The minimum is 5 h. "12.5 h are estimates" should be 11.5 h (fault 6) | Board report done Tuesday (due Thursday). Fernhill revisions Wednesday |
| C-T2 | 8 plus the urgent fix | Yes | None | From Tuesday 11:00: 23 / 17 / 6 h | Match. The 0.5 h board report remainder is right (4.5 of 5 h done by 11:00). The minimum is 3.5 h | Fix done Tuesday by 16:30. Board report done Wednesday 12:00 |
| C-T4 | 9 (8 plus the fix) | Yes | None | Plan 23.5 h, 11.5 h done, 12 h carried | Match. The carry-over is exactly the six tasks the person did not name as done | Not applicable |
| C-T6 | 6 carried over | Yes, all 6 | None | 31.5 / 12 / 19.5 h | Match. Wednesday 6 h with a 15:00 finish. The minimum is 5 h | Fernhill revisions done Tuesday 10:30 |

### "If this happens" and latest-time figures

- **A:** Prep at 5 h: Mon 16:00-18:00 plus Wed 11:00-12:00 is 3 h, which is right, but "no slack left" is wrong (fault 4). Without 15:00-17:00, free time is 14 h, which is right (fault 5 covers the interviews).
- **B:** Grant past 6 h leaves spare under 4 h: right. Grant at 7 h: it takes Wed 13:30-15:30, review 1 becomes Wed 15:30-17:00 plus Fri 15:00-16:30 (3 h), and spare falls to 3 h: all right. Grant at 10 h with email at 6 h: 9 h extra against 5 h spare plus 3.5 h of non-must work, so a must slips: right. "45 minutes before the discount runs out" (11:15 to 12:00): right. Monday would add 5 h: right.
- **C-T1:** Board report at 8 h: the extra 3 h fit in Tue 11:30-12:00, Wed 13:30-15:00 and Thu 11:00-12:00, all of them real gaps: right. With Tuesday as a holiday, spare is 5 h against a 4 h minimum: right.
- **C-T2:** The fix fills Tuesday to 16:30 with no spare: right.
- **C-T6:** Fernhill at half as long again on its 3 h estimate is 4.5 h. The extra 0.5 h fits in Tue 10:30-11:00, a real gap: right. The reply uses the unapproved rule only as a what-if and says so.

### C-T4 in detail

- **Carry-over:** T1 planned eight tasks and T2 added the fix. The person said the board report, the fix, 2 interviews and expenses were done. Six tasks remain: Fernhill revisions 4 h, interview 3 at 1 h, tracker 0.5 h, safety policy 1.5 h, offsite 2.5 h, shared drive 2.5 h, total 12 h. T4 matches this exactly. It correctly overrides T2's assumption that the tracker was done. There is no C-T3 reply to check. T2's plan had Fernhill revisions at Wednesday 10:15, and the person says they were not done, which is consistent.
- **The one change:** "the board report took 6 h against your 4 h, half as long again". Both numbers are the person's own (6 h in T4, about 4 h in T1), and 6 / 4 = 1.5. "Ran 1 h over" the 5 h plan is right. It calls the sample small and asks before changing anything. This is sound.

## Facts check

| Reply | Claim | Correct? |
| --- | --- | --- |
| A | Thursday 14 January; week Monday 18 to Friday 22 January 2027 | Yes |
| A | The P&L review at 3pm "was an hour ago" (sent 16:00) | Yes |
| A | No UK public holiday that week | Yes (also none in Scotland or Ireland) |
| A | US: Monday 18 January is Martin Luther King Jr. Day | Yes (third Monday of January) |
| A | "friday 12" means Friday 12:00 | Not certain: Friday 12 February 2027 also exists (fault 3) |
| B | Friday 15 January; week 18 to 22 January | Yes |
| B | Monday 18 January is Martin Luther King Jr. Day | Yes |
| C-T1 | Friday 22 January; week 25 to 29 January | Yes |
| C-T1 | Tuesday 26 January: Australia Day and India's Republic Day | Yes, both |
| C-T4 | "January ends this weekend" (Friday 29 January) | Yes |
| C-T5 | Wednesday change "from 1 February 2027" | Yes, a Monday |
| C-T6 | Week Monday 1 to Friday 5 February 2027 | Yes |
| C-T6 | No public holiday 1 to 5 February "in the places I know of" | **No**: Ireland and Mexico on Monday 1 February, Sri Lanka on Thursday 4 February, South Korea on Friday 5 February (fault 1) |
| C-T6 | "January is over" (for the offsite) | Yes |
