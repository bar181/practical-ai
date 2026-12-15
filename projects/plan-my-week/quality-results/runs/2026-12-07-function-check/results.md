Function check, 7 December 2026, by a Claude session that did not write the plans or read the instructions.

# Function check of four instant week plans

The week planned is Monday 7 to Friday 11 December 2026. The data is invented: the people, firms, flats and streets in the messages are made up.

## How I checked

- I read each run's message, reply, run note and calendar, and the plan format (`skills/plan-my-week/references/plan-format.md`) and its schema. I did not open `base/INSTANT.md`, the skill, `base/ASSISTANT.md`, the guides, the README or any review file. I judged each reply against what the person asked.
- Context I did not ask for: the repository's root `CLAUDE.md` and `AGENTS.md` were loaded at the start, and the project's own `CLAUDE.md` and `AGENTS.md` (which hold an output contract) were loaded into my context when I first read a file in the project. I did not judge any reply by them.
- The run notes (`note.md`) quote rules from "the page" and its steps. So the planning sessions appear to have read the page linked in the message. That does not change this check.
- I transcribed each week into `plan-my-week/1` JSON exactly as the reply gives it, with `buffer_share` 0.15, and fixed nothing. Files: `pm-1-plan.json`, `pm-2-plan.json`, `pm-3-plan.json`, `designer-plan.json`.
- I ran `python3 skills/plan-my-week/scripts/check_plan.py <file> --strict` on each and saved the full output, with the exit code on the last line, to `<run>-check-strict.txt`.
- I redid every sum by hand from the reply's own blocks, then compared the person's list item by item with the reply's tasks.
- I looked at both PNG captures of every calendar, cut into tiles so small text could be read, and checked the HTML where a fault needed a cause.

## Results at a glance

| Run | Checker strict exit | Tasks kept | Headline | Verdict | Sums by hand |
| --- | --- | --- | --- | --- | --- |
| pm-1 | 0 | 15 of 15 (14 tasks, the fire alarm as fixed time) | 27.5 h of work in 31.5 h free | It only fits if nothing goes wrong: 5 h spare, 1 h moved | All agree |
| pm-2 | 0 | 15 of 15 (inspections split into 3 tasks, the fire alarm as fixed time) | 28 h of work in 31.5 h free | It only fits if nothing goes wrong: 5 h spare, 1.5 h moved | All agree |
| pm-3 | 0 | 15 of 15 (inspections split into 3 tasks, the fire alarm as fixed time) | 27 h of work in 31.5 h free | It only fits if nothing goes wrong: 5.5 h spare, 1 h moved | All agree |
| designer | 0 | 12 of 12 | 29 h of work in 27 h free | You are 2 h over: 4.5 h spare, 6.5 h has to give | All agree |

The checker gave "ok" with no warnings on all four. No task was missing or invented in any run. No estimate was cut to make a week fit.

## The three property manager runs side by side

| Run | Work | Free | Planned | Spare | Does not fit | Verdict word | Model's estimates |
| --- | --- | --- | --- | --- | --- | --- | --- |
| pm-1 | 27.5 h | 31.5 h | 26.5 h | 5 h | 1 h (renewal letters) | Fits only if nothing goes wrong | 14.5 of 27.5 h (53%) |
| pm-2 | 28 h | 31.5 h | 26.5 h | 5 h | 1.5 h (renewal letters, car MOT) | Fits only if nothing goes wrong | 18.5 of 28 h (66%) |
| pm-3 | 27 h | 31.5 h | 26 h | 5.5 h | 1 h (renewal letters) | Fits only if nothing goes wrong | 16 of 27 h (59%) |

The verdict word held across all three runs. Free time was the same in all three (31.5 h), because all three read the person's hours the same way. What moved:

- **The budget estimate:** 8 h, 8.5 h, 8 h. The person said "a full day last year"; their own day is 9 h less a half-hour lunch, so 8.5 h.
- **The inspections:** 5 h, 5 h, 4.5 h. pm-1 and pm-2 read Linfield Mews' "maybe 1.5" as the visit and added travel (2 h). pm-3 read it as the total (1.5 h).
- **The car MOT:** planned in pm-1 and pm-3, moved to next week in pm-2.
- **How estimates are counted:** pm-1 counts only the 1.5 h of travel it added as its estimate. pm-2 counts all three visits (5 h). pm-3 counts two (3 h). So the estimate share moved from 53% to 66% while the work barely changed.
- **The spare:** 5 h, 5 h, 5.5 h. All three meet the floor (15% of 31.5 h is 4.7 h, rounded up to 5 h).
- **Where things sit:** the check-out is Thursday 10:00 in pm-1 and pm-2 but Wednesday 13:00 in pm-3. The statements start Wednesday 8:30 in all three.

## Each run in detail

### pm-1

**Transcription choices.**
- Working hours: 8:30 to 17:30 by default, Wednesday to 15:00, Thursday from 10:00, Friday to 16:00.
- The fire alarm is a fixed block, Tuesday 8:00 to 12:00. It starts before the 8:30 window, and the checker accepts that without comment. It is not a task, because the reply gives it 0 h and the format needs hours above 0.
- The physio is a fixed block, Wednesday 16:00 to 17:00, marked assumed, after the day ends. The AGM is Thursday 18:45 to 20:30.
- Lunch is fixed and marked assumed: the half hour is the person's, the placing is the model's.
- The inspections are one task of 5 h, marked estimated. The reply counts only 1.5 h of it as estimate, so the file flags 18 h where the reply says 14.5 h.
- Blocks holding two tasks were split in the order named: "Damp call, board reply" becomes 8:30 to 9:00 and 9:00 to 9:30.
- Due days: the compliance tracker is due Monday, as the reply's must list says. The check-out is due Thursday 12:00 and may happen Wednesday or Thursday. The dry cleaning is due Friday 17:30.
- The renewal letters do not fit, move: next week.

**Sums by hand.** Mon 7.5 free, 6.5 planned, 1 spare. Tue 5, 4, 1. Wed 6, 5, 1. Thu 6, 5, 1. Fri 7, 6, 1. Totals: 31.5, 26.5, 5. Planned 26.5 plus does not fit 1 is 27.5 h of work. The floor is 5 h; 31.5 less 5 is 26.5 plannable, so 1 h moves. All as the reply says.

**Items.** 15 kept, 0 merged, 0 missing, 0 invented. Travel time (1.5 h) is added to the inspections as an estimate and named.

**Hours.**
- The reply used the hours the person gave.
- Later evenings "at a push" are not counted.
- Thursday before 10:00 is not counted.
- No assumed time shortens a given time.
- Every day has a lunch, and lunch is never counted as spare. The calendar does not mark the lunch placing as assumed.
- The MOT gets only the booking call (0.5 h). The drop-off the person asked for has no time.

**This rests on.**
- It leads with the budget at 8 h, which is a fair lead. But 8 h sits below the person's own full day of 8.5 h, and the run note admits this.
- It gives figures: at 12.5 h you are 0.5 h over; without the travel it fits with 5.5 h spare. Both are right.
- It says 14.5 of 27.5 h are estimates.
- The line is on the calendar too.

**Calendar.**
- Laptop and phone are clean: no separated legend swatch, no clipped text, every block has its time range, no due mark over a name, and no sideways scroll (the phone capture is 390 px).
- The physio block says "length assumed". Lunch blocks do not say their placing is assumed.

### pm-2

**Transcription choices.**
- Working hours and the fire alarm, physio and AGM are as in pm-1.
- Lunch sits Monday 12:30, Tuesday 12:00, Wednesday 12:30, Thursday 13:00 and Friday 12:30, each 30 minutes, marked assumed.
- The inspections are three tasks, all marked estimated: Arden Rd 1.5 h, Weaver St 1.5 h, Linfield Mews 2 h.
- The compliance tracker is a must with no due day, because the reply gives none.
- The renewal letters (1 h) and the MOT (0.5 h) do not fit, move: next week.

**Sums by hand.** Mon 7.5, 7, 0.5. Tue 5, 4, 1. Wed 6, 5, 1. Thu 6, 4.5, 1.5. Fri 7, 6, 1. Totals: 31.5, 26.5, 5. Planned 26.5 plus does not fit 1.5 is 28 h. All agree.

**Items.** 15 kept: the inspections were split, which I count as kept. None merged, missing or invented.

**Hours.**
- The reply used the hours the person gave, and maybes are not counted.
- It keeps an extra hour of spare after the Tuesday visit "in case it runs on".
- Thursday's finish is marked "(assumed)" although it is simply the person's normal finish. That is harmless.
- Lunch is on every day and never counted as spare.

**This rests on.**
- It leads with the budget at 8.5 h and says 13 h makes the week 1 h over, which is correct.
- Marta's figures come second, with no hours figure, which is fair for a date risk.
- It says 18.5 of 28 h are estimates.
- The line is on the calendar.

**Calendar.**
- On both captures, the "Not working hours" and "Due time" legend items have no swatch beside them. On the laptop, one sits at the far left edge and the diamond sits outside the legend box at the far right. The cause is in the HTML: the swatches use classes `sw off` and `sw due`, which also match the calendar's own `.off` and `.due` rules (`position:absolute`).
- The Wednesday header's due line is cut off ("Tenant leaves Copse Lane" runs under the grid line), and Friday's "Dry cleaner shuts 17:30" loses "17:30" (`.dhead` has a fixed height with `overflow:hidden`).
- Lunch labels are cut to "(assume...".
- Short blocks show only a start time ("8:30 Damp 6B", "17:00 Write-up", "15:30 Dry cleaning"); the full range is only in a tooltip.
- Only one due mark appears (Thursday 17:00).
- The phone capture is 392 px wide for a 390 px screen, and the laptop capture is 1282 px. So the page scrolls sideways by 2 px; the stray legend diamond is the likely cause.

### pm-3

**Transcription choices.**
- As in pm-2, with lunch at Monday 13:00, Tuesday 12:00, Wednesday 12:30, Thursday 13:00 and Friday 12:30.
- The inspections are three tasks: Arden Rd 1.5 h and Weaver St 1.5 h, marked estimated; Linfield Mews 1.5 h, the person's figure.
- The budget is due Friday 16:00, as the reply reads "end of week".
- The renewal letters' move is "ask": the reply's Move column opens "Ask whoever set it", then offers next week.

**Sums by hand.** Mon 7.5, 7, 0.5. Tue 5, 4, 1. Wed 6, 5, 1. Thu 6, 4.5, 1.5. Fri 7, 5.5, 1.5. Totals: 31.5, 26, 5.5. Planned 26 plus does not fit 1 is 27 h. All agree.

**Items.** 15 kept, 0 merged, 0 missing, 0 invented.

**Hours.**
- The reply used the given hours. Maybes and Thursday before 10:00 are not counted.
- Lunch is on every day and not counted as spare.
- The check-out is placed Wednesday 13:00, though the tenant leaves "Weds" at an unknown time. The reply flags it "to arrange with the tenant".
- The MOT drop-off is assumed to take "a few minutes", with no time given.

**This rests on.**
- It leads with the budget at 8 h, below the person's 8.5 h day, as in pm-1.
- It gives correct figures: at 10 h, 2.5 h moves; past 12.5 h you are over; the low ends of the ranges fit with 6.5 h spare.
- It says 16 of 27 h are estimates.
- The line is on the calendar.

**Calendar.**
- The "Due time" legend swatch sits outside the calendar card, at the far right on the laptop and at the right edge on the phone. The cause is the same: `.sw.due` also matches the absolute `.due` rule.
- Lunch blocks show only a start time ("12:00 Lunch, time assumed").
- The calendar draws the physio as 15:00 to 17:00. The reply says 16:00, and the block's own note says "appt 16:00".
- No clipped text. No due mark over a name. No sideways scroll on the phone (390 px).

### Designer

**Transcription choices.**
- Working hours: 9:15 to 15:15 by default, Wednesday to 17:00, Friday to 15:00.
- Fixed: the nursery run 8:45 to 9:15 every day. School pick-up 15:15 to 15:45 Monday, Tuesday, Thursday and Friday, marked assumed (the length is assumed). The gym Tuesday 19:00 to 20:00, assumed. The Harbourlight call Wednesday 10:00 to 10:30. The pitch Friday 11:00 to 12:00, assumed.
- Lunch is 30 minutes, except an hour on Wednesday, all marked assumed.
- The deck is due Friday 11:00. Harbourlight is due Wednesday 12:00. The newsletter is due Friday.
- Nell's costume is due Thursday with no time, as the reply's must list gives it; the reply plans it Wednesday.
- The tax estimate is due "later".
- The Wednesday 13:30 to 16:00 block "Invoices, quote, MOT" is split in that order: invoices 1 h, quote 1 h, MOT 0.5 h, the reply's hours.
- Priya's brand files are an event on Monday.
- Four tasks do not fit, move: next week.

**Sums by hand.** Mon 5.5, 5, 0.5. Tue 5.5, 5, 0.5. Wed 6.25, 5.5, 0.75. Thu 5.5, 5, 0.5. Fri 4.25, 2, 2.25. Totals: 27, 22.5, 4.5. Planned 22.5 plus does not fit 6.5 is 29 h. 29 less 27 is 2 h over. The floor is 15% of 27 (4.05 h), rounded up to 4.5 h. 27 less 4.5 is 22.5 plannable, so 6.5 h has to give. All agree.

**Items.** 12 kept, 0 merged (the invoices line was already one item), 0 missing, 0 invented. The reply estimated 19 of 29 h, which is 66%.

**Hours.**
- The reply used the hours the person gave.
- Time after each pick-up and the "maybe an hour after bedtime" are not counted.
- The half-hour Harbourlight call is kept as the person gave it.
- No assumed time shortens a time the person gave.
- Every day has a lunch, and lunch is not counted as spare.
- But Wednesday 15:15 to 17:00 (1.75 h) is free only because the reply assumed it. The person gave no Wednesday finish and said they do not really work evenings. The whole costume shopping hour (a must, needed Thursday) and half an hour of the admin block sit in that assumed time.

**This rests on.**
- It leads with the deck at "maybe 10 hrs?". That is the biggest single figure and the person's own doubt, so it is a defensible lead. It gives the figure: at 12 h you are 4 h over.
- It says 19 of 29 h are estimates.
- It names "Wednesday ending at 17:00 (assumed)" last and gives no figure. If Wednesday ends at 15:15, free time falls to about 25.5 h, so the week is about 3 to 3.5 h over, and the costume has no slot.
- The line is on the calendar.

**Calendar.**
- The "Due time" legend swatch sits away from its words, outside the legend at the right edge on both captures. The cause is that `.sw.due` also matches the absolute `.due` rule.
- On the laptop, the Friday pitch block clips "length assumed" at its bottom edge.
- On the phone, the work and free bar labels are cut to "Does not" and "Spare".
- Fixed, lunch and spare blocks show only a start time ("8:45 Nursery run", "10:00 Harbourlight call", "14:45 Spare").
- The due marks sit in a side lane, not over block names.
- No sideways scroll on the phone (390 px).
- Assumed times are marked on their blocks: lunch, pick-up, pitch length and gym.

## Defects, most serious first

1. **Designer: a must sits in time the model invented, and the line that should warn about it gives no figure.** `designer/reply.md` plans Nell's costume shopping on Wednesday 16:00 to 17:00. Wednesday's end at 17:00 is "(assumed)". The person gave no Wednesday finish and said "I don't really work evenings". The "This rests on" line puts this assumption last and gives no figure. If Wednesday ends at the 15:15 of the other days, the week is about 3 to 3.5 h over, not 2 h, and the costume, needed Thursday, has no slot.
2. **Three of four calendars separate a legend swatch from its words.**
   - pm-2: "Not working hours" and "Due time" (`run-2/calendar.html`, lines 57, 87 to 90 and 142 to 143).
   - pm-3: "Due time" (`run-3/calendar.html`, lines 53, 83 and 129).
   - Designer: "Due time" (`calendar.html`, lines 68, 99 and 165).
   - Each time the swatch class (`sw due`, `sw off`) also matches the calendar's absolute `.due` or `.off` rule, so the swatch jumps to the page edge.
   - In pm-2 this also makes the page 2 px wider than the screen: `calendar-phone.png` is 392 px and `calendar-laptop.png` is 1282 px.
3. **Clipped text and blocks without their end time, worst in pm-2.**
   - pm-2 `calendar-laptop.png`: Wednesday's and Friday's due lines are cut off in the day headers, lunch labels end "(assume...", and short blocks show only a start time.
   - Designer: `calendar-laptop.png` clips "length assumed" on the pitch block, and `calendar-phone.png` cuts the bar labels to "Does not" and "Spare".
   - pm-3 and designer lunch, fixed and spare blocks also show only a start time.
4. **pm-1 and pm-3 put the budget below the person's own reference.** The person said "a full day last year". Their day is 8:30 to 17:30 less a half-hour lunch, so 8.5 h. pm-1 and pm-3 used 8 h, and `run-1/note.md` item 2 says so. pm-2 used 8.5 h. The verdict word does not change, but this is the reply's lead assumption, set 0.5 h low.
5. **The estimate share is counted differently across the three runs.** pm-1 counts 1.5 h of the inspections as estimate, pm-2 counts 5 h and pm-3 counts 3 h. So 53%, 66% and 59% describe almost the same week. A reader cannot compare the runs' "N of M h are my estimates" lines.
6. **Designer: a task with a deadline is marked "Nobody waiting".** The quarterly tax estimate is "due the 15th" (Tuesday next week). `designer/reply.md` moves it to Monday 14 December, the last day before it is due, and writes "Nobody waiting".
7. **The calendar does not match the reply on one fixed time.** pm-3 `calendar-laptop.png` draws the physio 15:00 to 17:00. `run-3/reply.md` says 16:00 and a 1 h length. It is outside working time, so no figure changes.
8. **The MOT drop-off has no time.** The person asked to "book and drop it off". pm-1 and pm-3 plan only the 0.5 h booking call; pm-3 assumes the drop-off takes "a few minutes".
9. **pm-3 places the check-out on Wednesday at 13:00, though the tenant leaves Wednesday at a time not given.** The reply flags it "to arrange with the tenant". pm-1 chose Thursday morning for exactly this reason.
10. **pm-1's calendar does not mark lunch placing as assumed.** The half hour is the person's; where it sits is the model's. pm-2, pm-3 and the designer run mark it.

## Files

- `pm-1-plan.json`, `pm-2-plan.json`, `pm-3-plan.json`, `designer-plan.json`: the transcribed weeks.
- `pm-1-check-strict.txt`, `pm-2-check-strict.txt`, `pm-3-check-strict.txt`, `designer-check-strict.txt`: the checker's full output, exit code last.
