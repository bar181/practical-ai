Function check of Level 1 round 2, 2 December 2026, by a Claude session that did not build the tool or write the replies.

It checks the two round 2 replies: `2026-12-02-instant-teacher/round-2/` and `2026-12-02-instant-designer/round-2/`. Both messages use invented data. For each I read `message.txt` (one level up), `reply.md`, `calendar.html`, both screenshots and `note.md`, plus the plan format, the checker and the Level 1 acceptance lines in `_build/site.json`. I did not read `INSTANT.md` or `SKILL.md`. I opened the round 1 replies and the round 1 `results.md` only at the end, for the last section.

Both runs were simulated. A fresh Claude subagent played a chat app and was given the content of the `INSTANT.md` link (see each `note.md`). No real chatbot fetched the link.

Files in this folder:

| File | What it is |
| --- | --- |
| `teacher-plan.json`, `designer-plan.json` | Each reply transcribed into `plan-my-week/1`, without fixes |
| `teacher-check.json`, `designer-check.json` | `check_plan.py PLAN --json` |
| `teacher-check-strict.txt`, `designer-check-strict.txt` | `check_plan.py PLAN --strict` |

Transcription choices (each follows the reply, not my own view):

- Teacher: working hours 08:30 to 21:00 every weekday, as the reply's hours line says. Fixed commitments are the italic entries of the week table, plus two the reply states elsewhere: 17:45 to 19:30 "pick-up, tea and bedtime" on Mon, Tue, Thu and Fri (the hours line), and Wed 19:00 to 19:30 home (Notes). Assumed times are `assumed: true`. Due days are the reply's: the mocks `wed` (the reply's assumption; the person said Thursday period 3, which is later, so the plan also meets the person's own deadline), the cover work `wed`, the agenda `tue 15:30`, the parents evening prep `wed 16:00`, the reports `fri 17:00`, the post office `fri`, the Yr 11 lessons `fri`. Musts are the nine the reply names. The mocks' 5.5 h is the person's figure, so `estimated: false`. Food shop's move is `hand off` (the reply also says "cook next week"; the format takes one move).
- Designer: working hours 09:00 to 17:00, Friday 09:00 to 15:00. Lunch 12:00 to 13:00 Monday to Thursday, the pick-up 15:15 to 16:00 and the pitch 11:00 to 12:00 are `assumed: true`, as in Notes. The reply gives the gym no end, so I gave it 19:00 to 20:00 (assumed) to keep it a fixed commitment; it is outside working hours and changes no free hour. The tax estimate is due `later`. Musts are the seven the reply names. The deck's 10 h is the person's, so `estimated: false`.

## Reply 1: teacher

### Check 1: the checker

| Run | Exit | Errors | Warnings |
| --- | --- | --- | --- |
| `--json` | 0 | none | 3 |
| `--strict` | 0 | none | 3 |

Checker summary: 22.5 h of tasks, 16 h free, 13.5 h planned, 2.5 h buffer (all of it usable), 9 h do not fit, 2.5 h minimum buffer. Every day matches the reply's arithmetic table.

The three warnings are must tasks that do not fit: the 20 emails (1.5 h), the rest of the Yr 11 revision planning (0.5 h) and Mum's card (0.5 h). The reply names all three under "Must do this week" as not fitting, and gives the emails a draft holding line. The warnings are expected, not faults.

### Check 2: the task list against the message

All 14 items are there once. No task is invented. Every task has its hours in Notes, marked "est." except the mocks (the person's 32 x 10 min).

| # | The person's item | Where it went | Given day, deadline or time kept? |
| --- | --- | --- | --- |
| 1 | Mark Yr 10 mocks, 32 scripts at ~10 min, back Thu P3 | Planned 5.5 h: Mon 15:30-17:00, 19:30-21:00; Tue 16:30-17:00; Wed 15:30-16:00, 19:30-21:00 | Yes. Done by Wed 21:00, before the off-site morning. 32 x 10 min is 5 h 20, rounded up to 5.5, not cut |
| 2 | Yr 8 homework books, 28 | Does not fit, 1.5 h est., next week (or ticks only) | No deadline given |
| 3 | Progress reports 9C, Fri 5pm to Mrs Okafor, 30 comments | Planned 3 h est.: Thu 15:30-17:00, 19:30-21:00 | Yes, done Thursday |
| 4 | Prep for parents evening Wed 4-7, printouts from Dev Tue | Planned Tue 19:30-21:00 (1.5 h est.) | Yes. After the printouts, before Wed 16:00. The risk is named |
| 5 | Plan next week's Yr 11 revision lessons | Planned Fri 19:30-21:00 (1.5 h); 0.5 h under Does not fit, next week | "By Friday" is marked assumed |
| 6 | Email Mr Hale re trip permission slips | Does not fit, 0.5 h est., next week, with a draft | No deadline given |
| 7 | Cover work for Thu (off site, 2 periods?) | Planned Tue 9:30-10:30 (1 h est.) | Yes. "By Wednesday" is marked assumed |
| 8 | Dentist, ring and book | Does not fit, 0.5 h est., next week | No deadline given |
| 9 | Post office parcel before Sat | Planned Fri 15:30-16:00 | Yes |
| 10 | Food shop + cook for the freezer | Does not fit, 2 h est., hand off the shop to the partner, cook next week, with a draft | No deadline given. The partner is in the message |
| 11 | Gym x2 if possible | Does not fit, 2 h est., drop this week | "If possible" is quoted |
| 12 | Mum's birthday card!! | Does not fit, 0.5 h est., "Cut: pick one up on the Friday post office trip" | No date given. Must is marked assumed, and the reply asks when the birthday is |
| 13 | Department meeting prep, the agenda | Planned Mon 13:00-13:30 (0.5 h est.) | Yes, before the Tue meeting |
| 14 | Reply to the 20 odd emails | Does not fit, 1.5 h est., next week, with a holding line | No deadline given. Must is marked assumed |

Fixed commitments against the message:

- Kept as given: the free periods Mon P4, Tue P2 and Thu P5 (all used or kept spare), school 8:30 to 15:30, the Tue dept meeting after school, lunch duty Wed, parents evening Wed 16:00 to 19:00, off site Thursday morning, the nursery run every day but Wednesday, and nothing after 21:00.
- Assumed and marked in Notes or the hours line: the whole period grid (P1 8:30, break 10:30, P3 11:00, lunch 12:00, P4 13:00, P5 14:00, end of day 15:00 to 15:30), the dept meeting 15:30 to 16:30, the nursery run 17:00 to 17:45, 17:45 to 19:30 not working, off site 8:30 to 10:30 (two periods, matching "2 periods?"), and Wed home by 19:30.
- In the week table and the calendar, the assumed fixed times are labelled "(fixed)", not "(assumed)". The calendar footer and Notes say they are assumed.

### Check 3: arithmetic by hand

- Free per day: Mon 1 (P4) + 1.5 (15:30-17:00) + 1.5 (19:30-21:00) = 4. Tue 1 + 0.5 + 1.5 = 3. Wed 0.5 + 1.5 = 2. Thu 1 (P5) + 1.5 + 1.5 = 4. Fri 1.5 + 1.5 = 3. Total 16. Correct.
- Planned per day: Mon 0.5 + 1.5 + 1.5 = 3.5. Tue 1 + 0.5 + 1.5 = 3. Wed 0.5 + 1.5 = 2. Thu 1.5 + 1.5 = 3. Fri 0.5 + 1.5 = 2. Total 13.5. Correct.
- Spare: 0.5 + 0 + 0 + 1 + 1 = 2.5, in three gaps of half an hour or more (Mon 13:30-14:00, Thu 14:00-15:00, Fri 16:00-17:00). Correct, and none of it is slivers.
- Task hours: mocks 1.5 + 1.5 + 0.5 + 0.5 + 1.5 = 5.5. Reports 1.5 + 1.5 = 3. Yr 11 1.5 + 0.5 = 2. All match Notes.
- Work: 5.5 + 1.5 + 3 + 1.5 + 2 + 0.5 + 1 + 0.5 + 0.5 + 2 + 2 + 0.5 + 0.5 + 1.5 = 22.5. Correct.
- Does not fit: 1.5 + 0.5 + 0.5 + 1.5 + 0.5 + 0.5 + 2 + 2 = 9. 13.5 + 9 = 22.5. Correct.
- Rounding rule: work 22.5 and free 16 are already on the half hour; the gap from those is 6.5. Correct. Minimum spare 15% of 16 = 2.4, rounded up to 2.5. Kept exactly.
- Verdict: "You are 6.5 h over. With 2.5 h kept spare, 9 h has to give." 6.5 + 2.5 = 9, the Does not fit total. Correct.
- The estimate line: Monday to Wednesday holds 0.5 + 1 + 1.5 + 5.5 = 8.5 h of musts in 4 + 3 + 2 = 9 h free. 32 x 15 min = 8 h. Both correct.

### Check 4: calendar against reply

- Blocks: every block in the week table is drawn at the same time and length (I checked each `--s` and `--d`). The calendar adds two non-working bands the reply states only in prose: "Tea and bedtime" 17:45 to 19:30 and Wed "Home" 19:00 to 19:30. No task block is extra or missing.
- Numbers: headline, verdict, the 9 h Does not fit list (same eight rows, same hours and moves), the arithmetic table and the per-day spare all match. The draft lines are not repeated on the page; it says "nothing is sent".
- Phone (390 px): days stack in one column. All five days are reached by scrolling down; there is no sideways scroll. Every block name is readable; short blocks put the time on the same line.
- Laptop (1280 px): every block name is visible. Short and middle blocks hide their times (the agenda 13:00-13:30, the Mon spare, Tue mocks 16:30-17:00, "Back to school", every nursery run); the time is only in a hover title. No label covers a block.

### Acceptance

| Acceptance line | Result | Evidence |
| --- | --- | --- |
| One message in a chat already open gives a real result. No install, no account, no file to download first. | Partly | One message gave a full plan and a calendar, with no install or account. But the run was simulated and the link content was handed over, not fetched. Whether a real chatbot fetches the raw GitHub link is not shown |
| The bold headline states the hours of tasks against the free hours, the spare kept, and how many hours do not fit. | Pass | "22.5 h of work in 16 h of free time", "6.5 h over", "2.5 h kept spare", "9 h has to give", all in the two headline lines and all correct. In `reply.md` the spare and the 9 h sit just after the bold verdict, not inside it; on the calendar page the whole verdict line is bold |
| Every task the person gave appears once: in a time block, or under Does not fit with a move. | Pass | 14 of 14, each once; the Yr 11 task is split 1.5 h planned and 0.5 h moved. Every Does not fit row has a move. Two moves are mixed: Mum's card says "Cut" and also "pick one up Friday", food shop says "hand off" and "cook next week" |
| No block overlaps a fixed commitment or falls after its task's due day; the arithmetic table adds up. | Pass | Checker exit 0 with `--json` and `--strict`, no errors; the only warnings are the three musts that do not fit. Hand sums agree |
| Nothing is invented and nothing is sent: assumptions are marked, messages are drafts. | Pass | No invented task. The period grid, evening hours, nursery and meeting times, due days and three musts are marked assumed in the hours line and Notes. Messages are drafts: "I have not sent, booked or moved anything." Small gap: the week table and calendar label assumed times "(fixed)" |

## Reply 2: designer

### Check 1: the checker

| Run | Exit | Errors | Warnings |
| --- | --- | --- | --- |
| `--json` | 0 | none | none |
| `--strict` | 0 | none | none |

Checker summary: 29.5 h of tasks, 29 h free, 24.5 h planned, 4.5 h buffer, 5 h do not fit, 4.5 h minimum buffer. Every day matches the reply's table.

The checker reports 6.75 h of usable buffer, more than the 4.5 h of buffer. That is a checker fault, not the reply's: see "A fault in the checker" below. The true usable spare is 4.5 h, in seven gaps of half an hour or more, which meets the minimum exactly.

### Check 2: the task list against the message

All 12 items are there once. No task is invented. Every task has its hours in Notes, marked "est." or "(yours)".

| # | The person's item | Where it went | Given day, deadline or time kept? |
| --- | --- | --- | --- |
| 1 | Harbourlight menu round 2, back Wed lunchtime | Planned 3 h est.: Mon 13:00-15:15, Tue 9:15-10:00 | Yes, done Tue 10:00. The reply flags that "Wed" may mean today and offers a replan |
| 2 | Pennine deck, pitch Fri 11am Zoom, maybe 10 hrs, brand files from Priya Mon | Planned 10 h: Tue 10:00-12:00, 13:00-14:45; Wed 10:30-12:00, 13:00-16:00; Thu 9:15-11:00. Pitch fixed Fri 11:00-12:00 (length assumed). Priya's files a Monday event | Yes. The person's 10 h is kept, work starts the day after the files, and ends Thu 11:00 |
| 3 | Fernside newsletter, 3 versions, "this week" | Planned 4.5 h est.: Thu 11:00-12:00, 13:00-15:15; Fri 9:15-10:30 | Yes, in the week |
| 4 | Invoices!! Nov for three clients, chase Fernside Oct | Planned Mon 16:00-17:00 (1 h est.), one task | No deadline. Must is marked assumed |
| 5 | Fix portfolio site, case studies page on mobile | Planned Fri 12:30-14:30 (2 h est.) | No deadline |
| 6 | Quarterly tax estimate, due the 15th | Does not fit, 2 h est., next week, Mon 14 Dec | The 15th is next Tuesday (marked assumed). Planned for the day before |
| 7 | Reply to the wedding stationery enquiry, quote | Planned Wed 16:00-17:00 (1 h est.) | No deadline. Must is marked assumed |
| 8 | Book the car in for MOT | Does not fit, 0.5 h est., next week, with a draft | No deadline |
| 9 | Buy stuff for Nell's nativity costume, needs it Thu | Planned Tue 16:00-17:00 (1 h est.) | Yes, before Thursday |
| 10 | Renew software subscription before it lapses | Does not fit, 0.5 h est., next week, "unless it lapses before Friday 11th: then swap it in for half an hour of the portfolio fix" | The lapse date is unknown; the reply does not ask for it |
| 11 | Tidy files / backups | Does not fit, 2 h est., next week | No deadline |
| 12 | Thinking time for the pitch concept, hard to say how long | Planned Mon 9:15-11:15 (2 h est.) | Before the deck. Must is marked assumed |

Fixed commitments against the message:

- Kept as given: nursery 8:45 to 9:15 daily, school pick-up at 15:15 Mon, Tue, Thu and Fri and none on Wednesday (sister), gym Tue 19:00, the Harbourlight call Wed 10:00 to 10:30, Friday finished by 15:00, and no evenings planned (the "hour after bedtime" is offered, not used).
- Assumed and marked: 9:00 to 17:00 days, lunch 12:00 to 13:00 Monday to Thursday, the pick-up as 15:15 to 16:00, the pitch at one hour, the week as 7 to 11 December, and the tax date.
- Two assumptions carry more weight than the reply says. The pick-up starts at 15:15 with no travel before it, so the Monday menu block and the Thursday newsletter block end at the minute the person should be at the school gate (round 1 held 15:00 to 16:00 for travel). And 16:00 to 17:00 after pick-up, with a child home, is counted as work on Mon, Tue and Thu. Notes mark both times as assumed but do not say the verdict rests on them. If the pick-up needs 15:00 to 16:00 and the hour after it is not work time, free time falls from 29 h to 25.25 h (25.5 h rounded) and the week is 4 h over, not 0.5 h.

### Check 3: arithmetic by hand

- Free per day: Mon 8 - 0.25 (nursery to 9:15) - 1 (lunch) - 0.75 (pick-up) = 6. Tue 6. Wed 8 - 0.25 - 1 - 0.5 (call) = 6.25. Thu 6. Fri 6 - 0.25 - 1 (pitch) = 4.75. Total 29. Correct.
- Planned per day: Mon 2 + 2.25 + 1 = 5.25. Tue 0.75 + 2 + 1.75 + 1 = 5.5. Wed 1.5 + 3 + 1 = 5.5. Thu 1.75 + 1 + 2.25 = 5. Fri 1.25 + 2 = 3.25. Total 24.5. Correct.
- Spare: 0.75 + 0.5 + 0.75 + 1 + 1.5 = 4.5. The "Spare gaps" line lists seven gaps that add to 4.5; none is shorter than half an hour. Correct.
- Task hours: menu 2.25 + 0.75 = 3. Deck 2 + 1.75 + 1.5 + 3 + 1.75 = 10. Newsletter 1 + 2.25 + 1.25 = 4.5. All match Notes.
- Work: 3 + 10 + 4.5 + 1 + 2 + 2 + 1 + 0.5 + 1 + 0.5 + 2 + 2 = 29.5. Correct.
- Does not fit: 2 + 0.5 + 0.5 + 2 = 5. 24.5 + 5 = 29.5. Correct.
- Rounding rule: work 29.5 and free 29 are already on the half hour (the per-day quarters add to a whole number); the gap is 0.5. Correct. Minimum spare 15% of 29 = 4.35, rounded up to 4.5. Kept exactly.
- Verdict: "You are 0.5 h over. With 4.5 h kept spare, 5 h has to give." 0.5 + 4.5 = 5, the Does not fit total. Correct.

### Check 4: calendar against reply

- Blocks: every block in the week table is drawn at the same time and length. The calendar also draws the seven spare gaps (matching the "Spare gaps" line), lunch, and a Friday "Finished for the week" band from 15:00. The gym and the Friday pick-up, outside the drawn hours, are notes under their days, as in the reply.
- Numbers: headline, verdict, the four Does not fit rows (hours and moves), the arithmetic table, per-day free and spare, and Start here all match the reply. The MOT draft is word for word.
- Musts are orange and the one non-must planned (portfolio) is blue, matching the reply's must list.
- Phone (390 px): days stack in one column. All five days are reached by scrolling down; there is no sideways scroll. Every block name and time is readable. The hour lines show through the dashed spare boxes, which is cosmetic.
- Laptop (1280 px): every block name is visible. Short blocks hide their times (every nursery run, the Harbourlight call, the 30-minute spares); the time is not shown anywhere on the page for those blocks.

### Acceptance

| Acceptance line | Result | Evidence |
| --- | --- | --- |
| One message in a chat already open gives a real result. No install, no account, no file to download first. | Partly | Same as the teacher: one message gave a full plan and calendar, but the run was simulated and the link fetch is not shown |
| The bold headline states the hours of tasks against the free hours, the spare kept, and how many hours do not fit. | Pass | "29.5 h of work in 29 h of free time", "0.5 h over", "4.5 h kept spare", "5 h has to give", all correct and reconciled. Same formatting note as the teacher: in `reply.md` the spare and the 5 h follow the bold verdict |
| Every task the person gave appears once: in a time block, or under Does not fit with a move. | Pass | 12 of 12, each once; every Does not fit row is "next week". The subscription's move is conditional on a date nobody has checked |
| No block overlaps a fixed commitment or falls after its task's due day; the arithmetic table adds up. | Pass | Checker exit 0 with `--json` and `--strict`, no errors or warnings. Hand sums agree. Two blocks end exactly at the assumed 15:15 pick-up start, which is not an overlap by the rule |
| Nothing is invented and nothing is sent: assumptions are marked, messages are drafts. | Pass | No invented task or meeting. Every estimate is listed. Lunch, pick-up length, pitch length, tax date, the week and three musts are marked assumed. "Nothing has been sent or booked. The messages above are drafts" |

## Acceptance, both replies

| Acceptance line | Teacher | Designer |
| --- | --- | --- |
| One message gives a real result, no install, account or download | Partly (simulated) | Partly (simulated) |
| Bold headline: work against free, spare, hours that do not fit | Pass | Pass |
| Every task once, planned or moved | Pass | Pass |
| No overlap, nothing after its due day, arithmetic adds up | Pass | Pass |
| Nothing invented or sent, assumptions marked, drafts only | Pass | Pass |

## Defects, ranked by how much a person would mind

1. **Designer: the afternoon around school pick-up is planned as if travel and the after-school hour cost nothing.** The pick-up is "3:15", taken as the start of a 45-minute slot with no travel before it, so Monday's menu block and Thursday's newsletter block run until 15:15 exactly. Then 16:00 to 17:00 with the child home is work time on Mon, Tue and Thu. Both are marked assumed, but the reply does not say the verdict depends on them: with a 15:00 to 16:00 pick-up and no work after it, the week is 4 h over, not 0.5 h.
2. **Designer: a task with no deadline is planned while two with deadlines are moved.** The portfolio fix (no deadline, 2 h) has Friday afternoon. The software renewal ("before it lapses", date unknown) and the tax estimate (due Tuesday 15th) go to next week. The renewal's move asks the person to check the lapse date and swap it in themselves; the reply never asks for the date. The tax estimate lands on the day before it is due, with no slack.
3. **Teacher: the plan leaves almost no room before its hardest deadline.** Only 0.5 h of the 2.5 h spare comes before the mocks go back on Thursday period 3. Tuesday and Wednesday have none, yet they carry the mocks, the cover work and the parents evening prep, which itself waits on Dev's printouts. The reply says so plainly ("The estimate that matters most"), and the week cannot hold more before Thursday, but a person will still feel it on Wednesday night after parents evening.
4. **Teacher: Mum's card has a move that contradicts itself.** It is an assumed must, listed as "Cut", and the move says to pick one up on Friday's post office trip, inside a 0.5 h block that has no time added for it. The calendar shows it with a red "must" tag next to "Cut".
5. **Teacher: every free hour rests on an invented period grid.** The free periods are the person's, but their clock times, break, lunch and the end of the day are assumed. Notes say so and ask the person to check; the week table and calendar label those times "(fixed)" rather than "(assumed)".
6. **Both laptop calendars hide the times of short blocks.** The names show, but the 30-minute blocks (the agenda, spares, the Harbourlight call, every nursery run) give no time on the page; the teacher's has it in a hover title only. The phone views show every time.
7. **Teacher: evening blocks sit under "Afternoon".** The table has only Morning and Afternoon, so 19:30 to 21:00 work reads as afternoon work.
8. **Both: the spare and the hours that do not fit sit just outside the bold.** The figures are right and on the headline lines; only the bold stops at "N h over."
9. **Small move labels.** Teacher food shop: "hand off" the shop and "next week" for cooking in one row. Designer gym: no end time, so it is a note, not a block.

## A fault in the checker

Not in either reply, but it showed up here. `usable_gaps()` in `scripts/check_plan.py` clips each commitment to the working window, but does not skip one that lies wholly outside it. A commitment after the end of the day (the designer's gym at 19:00, and the Friday pick-up at 15:15 after a 15:00 finish) then counts the time from the last block to its start as a usable gap. For the designer plan it reports 6.75 h of usable buffer against 4.5 h of real buffer (Tue 2.5 h instead of 0.5 h, Fri 1.75 h instead of 1.5 h). With those two commitments removed it reports 4.5 h. Here it changes no result, because the real usable spare meets the minimum. In another plan it could hide a shortfall of usable spare, the warning the function exists to raise. I did not change the checker.

## Against round 1

Round 1 is `../reply.md` in each run folder and `../results.md` here.

Better:

- **The teacher calendar now works on a phone.** Round 1 hid Thursday and Friday behind a sideways scroll; round 2 stacks all five days. The covered labels and the stray legend swatch are gone.
- **The designer headline now reconciles.** Round 1 said 28 h free against a 28.25 h table and 7 h moved against 7.25 h; round 2 is 29 h, 0.5 h over, 4.5 h spare, 5 h moved, all consistent.
- **No unusable spare.** Round 1 had 1 h of 15-minute slivers in each plan; round 2 keeps every spare gap at half an hour or more.
- **Every estimate is visible.** Round 1's teacher reply hid five estimates; round 2 lists every task's hours, and both verdicts now name the hours that do not fit.
- **Assumed musts are marked** in both replies, which round 1 missed for the teacher's emails and the designer's wedding quote.

Worse or new:

- **The designer's pick-up lost its travel time.** Round 1 held 15:00 to 16:00; round 2 holds 15:15 to 16:00 and plans work up to 15:15. That makes the week look 0.75 h freer, and it is part of why the verdict moved from 2.5 h over to 0.5 h over.
- **The teacher now moves three musts out of the week** (the emails, part of the Yr 11 planning, Mum's card), where round 1 planned the emails and the card. This follows from round 2's tighter period grid, 16 h free against 17 h; both grids are invented.
- **Mixed move labels remain** (Mum's card "Cut" but bought Friday).
