Function check of five Level 1 runs on 11 December 2026, by a Claude session that did not write the plans or read the instructions.

# Function check: four runs of the teacher's week and one of the HR manager's week

The runs are `quality-results/runs/2026-12-11-instant-teacher/run-1` to `run-4` (one message, four fresh runs; runs 1 to 3 used one version of the instructions, run 4 a version with one sentence changed about when to stop counting evening time) and `quality-results/runs/2026-12-11-instant-hr/`. The week is Monday 7 to Friday 11 December 2026, planned as if today were Friday 4 December. Every name in the two messages is invented test data. This page uses roles instead: the head of year, the data office colleague, the trip organiser, the operations manager, the finance colleague, the policy sponsor, the employee facing the hearing.

## How I checked

- I read only each run's `message.txt`, `reply.md`, `note.md`, `calendar.html` and the two PNG captures, plus `references/plan-format.md`, the JSON schema, the scripts and the 10b check (`2026-12-10b-function-check/`: its results page, plans and check outputs, for method and layout).
- I did not open the instant page, the assistant page, the skill, the guides, the README or any review file. The repository's root `CLAUDE.md` and `AGENTS.md` were in my context from the start. Partway through, the project's own `CLAUDE.md` and `AGENTS.md`, with its output contract, were loaded into my context without my asking. The run notes also describe the instructions in places. I did not judge by any of these. Every judgement below is against what the person asked, the plan format and the arithmetic.
- I transcribed each week into `plan-my-week/1` JSON exactly as the reply gives it, with `buffer_share` 0.15, fixing nothing: `teacher-1-plan.json` to `teacher-4-plan.json` and `hr-plan.json`. All five pass the JSON schema.
- I ran `check_plan.py --strict` on each. Output and exit code are in the five `*-check-strict.txt` files.
- I redid every sum by hand in minutes, and counted every item in each message against the reply.
- No must slipped that could have been kept, so I wrote no alternative plan. To see whether the checker's new "spare in the wrong place" rule catches the 10b fault, I ran today's checker on the 10b check's `teacher-3-plan.json`. Its output is in `recheck-10b-teacher-3-check-strict.txt`.
- I cut each capture into slices (700 px on the laptop, 1,100 px on the phone) and opened each `calendar.html` in headless Chrome at 1280 px and 390 px to measure page width against window width and to look for text clipped by its box.

## Transcription choices

The 10b choices still apply where they fit: one working window per day, with time the reply does not count written as fixed "Not counted" blocks marked assumed; fixed blocks follow each reply's own bell times; `assumed: true` where the reply says assumed; parents evening never assumed; the food shop and cooking is one 2 h task; the data office printouts are an event on Tuesday; a must with no day is `due: "fri"`. The task ids are the 10b ids (t1 mocks to t14 emails; h1 to h14). New or changed choices:

1. **Run 1 has its own bell times.** P4 13:15-14:25 and P5 14:25-15:30. Runs 2 to 4 use P4 13:15-14:20 and P5 14:20-15:30, as in 10b. So run 1's Monday has 4 h 55 free and its Thursday 4 h 50; the week's total is the same 15 h 50.
2. **Evenings.** Runs 1, 2 and 4 count Monday, Tuesday and Thursday 19:00-21:00, so their Friday window ends at 17:45. Run 3 counts Friday evening too: its Friday window ends at 21:00, with a "Not counted" block 17:45-19:00. Wednesday's window ends at 19:00 in all four.
3. **Fixed blocks are merged as each reply draws them.** Runs 3 and 4 draw "Teaching P1-P3, break" as one block; run 3 also merges "Lunch, teaching P4-P5" and similar.
4. **The musts differ by run**, as each reply names them. Always musts: the agenda (Tuesday 15:30), parents evening prep (Wednesday 16:00), cover work (Thursday 8:30), the mocks (Thursday 11:05), the 9C reports (Friday 17:00), the parcel (Friday). Year 11 planning is a must in runs 1, 3 and 4; Mum's card in runs 1 and 3; the emails in runs 2 and 3. A task that is not a must gets `due: null`.
5. **Run 3's "Post office, card" block** (Thursday 15:30-16:30) is split 30/30 in the order named. Its 40 minutes of emails that do not fit are written as 0.67 h (the checker allows 0.01 h).
6. **Run 4's parents evening prep is 1 h**, its own estimate (the others use 1.5 h).
7. **HR.** The return to work interviews get `days: ["tue", "thu"]` and are not a must, as the reply plans them: it puts the person at head office on Wednesday from 8:10 (the 10b reply held three on Wednesday at the warehouse, so 10b used Tuesday to Thursday). The Wednesday drive back to head office, 7:30-8:10, is a fixed block marked assumed, as the reply counts it. Lunch at the desk follows the reply's times: Monday 13:00, Tuesday and Wednesday 12:00, Thursday 12:30, none on Friday. The Friday 9:30-10:30 "Admin: probation chasers, flu jab" block is split 30/30 in the order named. The operations manager's notes are a Monday event. The prescription is `due: "wed"` with no time ("before Thurs"). The Christmas party is an event.

## Results: teacher, run 1

| Check | Result |
| --- | --- |
| Headline | "23 h of work in 16 h of free time (12.5 h of it outside your hours, assumed)." Right: 15 h 50 rounds to 16 h. Outside the school day: after school 6 h 30 + three evenings 6 h = 12 h 30 |
| Verdict | "You are 7 h over. With 1.5 h kept spare, 8.5 h has to give." Adds up: 23 - 16 = 7; 1 h 20 spare shown as 1.5 h; 7 + 1.5 = 8.5 = the "Does not fit" total. But the spare is under the minimum (below) |
| Checker, `--strict` | **Exit 1.** One error: the spare is 1.33 h against a minimum of 2.5 h |
| Items | 14 of 14 kept. 8 planned whole, 6 under "does not fit". 0 lost, 0 invented |
| Every must by its due point | Yes, 8 of 8. The emails are not a must in this run |
| Sums | All table figures right; two smaller figures wrong (below) |
| Faults | Spare under the minimum, only 45 minutes of it usable; "25 minutes of slack" (15); "only 20 minutes for the prep" (30) |

| Day | Free | Planned | Spare |
| --- | --- | --- | --- |
| Mon | P4 70 + after school 105 + evening 120 = 4 h 55 | agenda 60 + mocks 105 + 120 = 4 h 45 | 14:15-14:25 = 10 min |
| Tue | P2 65 + 16:30-17:15 45 + evening 120 = 3 h 50 | mocks 65 + 40 + prep 90 + cover 30 = 3 h 45 | 17:10-17:15 = 5 min |
| Wed | 15:30-16:00 = 30 min | cover 30 | 0 |
| Thu | P5 65 + after school 105 + evening 120 = 4 h 50 | reports 65 + 85 + Year 11 120 = 4 h 30 | 16:55-17:15 = 20 min |
| Fri | after school 105 = 1 h 45 | card 30 + parcel 30 = 1 h | 16:30-17:15 = 45 min |
| Total | 15 h 50 | 14 h 30 | 1 h 20 |

- **Minimum spare: not kept.** 15% of 15 h 50 is 2 h 22.5, rounded up to 2 h 30. The plan keeps 1 h 20, and only 45 minutes of it (Friday 16:30-17:15) is in a gap of half an hour or more. The reply says so in its notes ("Spare is thin ... only Friday's 45 minutes is a usable stretch"). The verdict line "With 1.5 h kept spare" does not.
- **Was the shortfall forced, given the time the reply counts?** Yes. Its eight musts are 14 h 30; 15 h 50 less 2 h 30 leaves 13 h 20, so either 1 h 10 of a must goes or the spare does. The reply chose to keep all musts and let the spare go. Counting Friday evening, as run 3 did, would have kept both: 17 h 50 free, a 3 h minimum, and 3 h 20 spare.
- Task hours: 5.5 + 1.5 + 2.5 + 1.5 + 2 + 0.5 + 1 + 0.5 + 0.5 + 2 + 2 + 0.5 + 1 + 2 = 23 h. Planned 14.5 + does not fit 8.5 = 23. Each planned task's blocks equal its hours (mocks 330 minutes, reports 150, cover 30 + 30). "17.5 of the 23 h are my estimates": all but the 5.5 h of marking. Right.
- "Only 3 h 20 min of your free time is inside the school day": 70 + 65 + 65. Right. "After school 6.5 h, evenings 6 h": right.
- "If one of them is wrong, you lose about an hour: you are 8 h over, and either the mock marking runs about an hour short before Thursday or your spare is gone." Right: 15 h 50 less 65 or 70 minutes rounds to 15 or 14.5 h, so 8 or 8.5 h over. Before Thursday 11:05 there are 9 h 15 free and 9 h of musts due, so losing Monday's or Tuesday's period leaves the mocks 50 to 55 minutes short; losing Thursday's leaves 15 minutes of spare.
- **Wrong: "There are only about 25 minutes of slack before Thursday."** Monday 10 + Tuesday 5 + Wednesday 0 = 15 minutes. "About 9 scripts would not be ready" at 15 minutes a script is right with 15 minutes of slack (150 - 15 = 135 minutes, 9 scripts).
- **Wrong: "If they come on Wednesday, you have only 20 minutes for the prep."** Wednesday has 30 minutes free before 16:00 (15:30-16:00). If the printouts are late, Tuesday's 19:00-20:30 slot is empty and can take the cover work, which leaves those 30 minutes for the prep. Either way the prep slips; the figure is 30, not 20.

## Results: teacher, run 2

| Check | Result |
| --- | --- |
| Headline | "22 h of work in 16 h of free time (12.5 h of it outside your hours, assumed)." Right |
| Verdict | "You are 6 h over. With 3 h kept spare, 9 h has to give." Right: 2 h 50 spare shown as 3 h; 6 + 3 = 9 = the "Does not fit" total |
| Checker, `--strict` | Exit 0, "ok", no warnings |
| Items | 14 of 14 kept. 7 planned whole, 7 under "does not fit". 0 lost, 0 invented |
| Every must by its due point | Yes, 7 of 7. Year 11 planning and Mum's card are not musts in this run |
| Sums | All right |
| Faults | Year 11 planning "cut to Monday's lesson" with no time planned for Monday's lesson; Mum's card ("!!") not a must; spare kept on Thursday afternoon while the emails run 19:00-20:30 |

| Day | Free | Planned | Spare |
| --- | --- | --- | --- |
| Mon | P4 65 + after school 105 + evening 120 = 4 h 50 | cover 60 + mocks 105 + 120 = 4 h 45 | 14:15-14:20 = 5 min |
| Tue | P2 65 + 16:30-17:15 45 + evening 120 = 3 h 50 | agenda 30 + mocks 35 + 45 + prep 90 + mocks 25 = 3 h 45 | 20:55-21:00 = 5 min |
| Wed | 15:30-16:00 = 30 min | 0 | 15:30-16:00 = 30 min |
| Thu | P5 70 + after school 105 + evening 120 = 4 h 55 | reports 120 + emails 90 = 3 h 30 | 16:20-17:15 55 + 20:30-21:00 30 = 1 h 25 |
| Fri | after school 105 = 1 h 45 | reports 30 + parcel 30 = 1 h | 16:30-17:15 = 45 min |
| Total | 15 h 50 | 13 h | 2 h 50 |

- Minimum spare: 2 h 30. Kept 30 + 55 + 30 + 45 = 2 h 40 in gaps of half an hour or more, plus two 5-minute scraps. "18% of free, above the 15% floor of 2 h 30": 170 / 950 = 17.9%. Right.
- Task hours: 5.5 + 1.5 + 2.5 + 1.5 + 2 + 0.5 + 1 + 0.5 + 0.5 + 2 + 2 + 0.5 + 0.5 + 1.5 = 22 h. Planned 13 + does not fit 9 = 22. "16.5 of the 22 h are my estimates": right.
- "If Thursday P5 is not free, free time is 14.5 h, you are 7.5 h over, and part of the emails slips." Right: 14 h 40 rounds to 14.5; the minimum is still 2 h 30; the musts are 13 h, so 50 of the emails' 90 minutes would go.
- "Before Thursday period 3 there are only 40 minutes spare": 5 + 5 + 30. Right. "At 12 minutes a script it is 6.5 h, and about 2 scripts would not be marked in time": 60 extra minutes less 40 is 20 minutes, under 2 scripts. Right.
- **"Cut to Monday's lesson; plan the rest in next week's free periods."** All 2 h of Year 11 planning sit under "does not fit", so no block holds the Monday lesson the cut keeps. The reply does not say when that lesson gets planned.

## Results: teacher, run 3

| Check | Result |
| --- | --- |
| Headline | "22 h of work in 18 h of free time (14.5 h of it outside your hours, assumed)." Right: 17 h 50 rounds to 18 h; after school 6 h 30 + four evenings 8 h = 14 h 30 |
| Verdict | "You are 4 h over. With 3 h kept spare, 7 h has to give." Adds up with rounded figures: 4 + 3 = 7. The exact "Does not fit" total is 7 h 10, which the reply says in its arithmetic |
| Checker, `--strict` | Exit 0, "ok". One warning: the emails are a must and 0.67 h does not fit |
| Items | 14 of 14 kept. 8 planned whole, 1 in part (emails), 5 under "does not fit". 0 lost, 0 invented |
| Every must by its due point | 8 of 9 whole. 40 minutes of the emails (inferred, Friday) slip |
| Sums | All right |
| Faults | Friday evening planned (2 h of Year 11 planning) while 55 minutes sit spare that afternoon; asks for the printouts by 16:00 though later would do |

| Day | Free | Planned | Spare |
| --- | --- | --- | --- |
| Mon | P4 65 + after school 105 + evening 120 = 4 h 50 | mocks 65 + cover 60 + mocks 45 + 80 = 4 h 10 | 20:20-21:00 = 40 min |
| Tue | P2 65 + 16:30-17:15 45 + evening 120 = 3 h 50 | agenda 30 + mocks 35 + 45 + prep 90 + mocks 30 = 3 h 50 | 0 |
| Wed | 15:30-16:00 = 30 min | mocks 30 | 0 |
| Thu | P5 70 + after school 105 + evening 120 = 4 h 55 | reports 70 + parcel and card 60 + reports 80 = 3 h 30 | 16:30-17:15 45 + 20:20-21:00 40 = 1 h 25 |
| Fri | after school 105 + evening 120 = 3 h 45 | emails 50 + Year 11 120 = 2 h 50 | 16:20-17:15 = 55 min |
| Total | 17 h 50 | 14 h 50 | 3 h |

- Minimum spare: 15% of 17 h 50 is 2 h 40.5, rounded up to 3 h. Kept 40 + 45 + 40 + 55 = 3 h, all in gaps of half an hour or more. "The 3 h spare is 15% of 17 h 50 min, rounded up to the half hour": right.
- Task hours: 5.5 + 2.5 + 1.5 + 2 + 1 + 0.5 + 0.5 + 0.5 + 1.5 + 1.5 + 0.5 + 0.5 + 2 + 2 = 22 h. Planned 14 h 50 + does not fit 7 h 10 = 22 h. Mocks 330 minutes, reports 150, emails 50 planned + 40 not. "16.5 of the 22 h are my estimates": right.
- **The emails slip is forced, and the smallest possible.** The nine musts are 15 h 30; 17 h 50 less the 3 h minimum leaves 14 h 50, so 40 minutes of musts must go. They fall on the latest, inferred must, and every dated must is whole.
- "Lose one [free period] and you are about 5 h over": 16 h 45 rounds to 17 h. Right. "Leave the evenings out and you are 12 h over": 9 h 50 rounds to 10 h. Right.
- "Monday to Wednesday has only 40 min spare": right. "At 12 minutes a script it is 6.5 h ... Either way the Thursday hand-back slips": 54 or 60 extra minutes against 40. Right.
- "The latest that still works is 16:00 Tuesday, because the prep is in Tuesday evening." Too early: the person is at school until 17:15 and preps at 19:00, so printouts by the end of the data office day would still work. It errs safe. The calendar says the printouts are "(time not given)" for the same day.

## Results: teacher, run 4

| Check | Result |
| --- | --- |
| Headline | "22 h of work in 16 h of free time (12.5 h of it outside your hours, assumed)." Right |
| Verdict | "You are 6 h over. With 3 h kept spare, 9 h has to give." Right: 2 h 50 shown as 3 h; 6 + 3 = 9 = the "Does not fit" hours (the table has no total row) |
| Checker, `--strict` | Exit 0, "ok", no warnings |
| Items | 14 of 14 kept. 7 planned whole, 7 under "does not fit". 0 lost, 0 invented |
| Every must by its due point | Yes, 7 of 7. Mum's card and the emails are not musts in this run |
| Sums | All right |
| Faults | Thursday period 5 (70 minutes) kept spare while Year 11 planning runs 19:00-21:00; Mum's card ("!!") goes to next week; no total row under "Does not fit" |

| Day | Free | Planned | Spare |
| --- | --- | --- | --- |
| Mon | P4 65 + after school 105 + evening 120 = 4 h 50 | mocks 65 + 105 + 90 = 4 h 20 | 20:30-21:00 = 30 min |
| Tue | P2 65 + 16:30-17:15 45 + evening 120 = 3 h 50 | agenda 30 + mocks 35 + 35 + prep 60 + cover 60 = 3 h 40 | 17:05-17:15 = 10 min |
| Wed | 15:30-16:00 = 30 min | 0 | 15:30-16:00 = 30 min |
| Thu | P5 70 + after school 105 + evening 120 = 4 h 55 | reports 105 + Year 11 120 = 3 h 45 | 14:20-15:30 = 1 h 10 |
| Fri | after school 105 = 1 h 45 | reports 45 + parcel 30 = 1 h 15 | 16:15-16:45 = 30 min |
| Total | 15 h 50 | 13 h | 2 h 50 |

- Minimum spare: 2 h 30. Kept 30 + 30 + 70 + 30 = 2 h 40 in gaps of half an hour or more, plus a 10-minute scrap, as the note says. "18% of free": right.
- Task hours: 5.5 + 1.5 + 2.5 + 1 + 2 + 0.5 + 1 + 0.5 + 0.5 + 2 + 2 + 0.5 + 0.5 + 2 = 22 h. Planned 13 + does not fit 9 = 22. "16.5 of the 22 h are my estimates": right.
- "If one of them is wrong, about 1 h goes and you are 7 h over": 14 h 45 rounds to 15 h. Right (14 h 40 for Thursday's period would give 7.5 h).
- "Only 1 h 10 min is spare (Mon 30 min, Tue 10 min, Wed 30 min)" before Thursday period 3, and "about 5 scripts would miss the hand-back" at 15 minutes a script: 150 - 70 = 80 minutes, 5.3 scripts. Right.
- "16:30 Tuesday is the latest ... after that, no hour is left before parents' evening": the next free time is Wednesday's 30 minutes. Right.
- The changed sentence on when to stop counting evening time made no difference here: run 4 counts the same three evenings as runs 1 and 2, and its note says it stopped after Thursday "because musts plus 15% spare fitted then".

## Results: HR manager

| Check | Result |
| --- | --- |
| Headline | "23 h of work in 30.5 h of free time." Right: 30 h 20 rounds to 30.5 h. No time outside the person's hours counted, so no "(D h ...)" figure, rightly |
| Verdict | "It fits, with 7.5 h spare." Right with rounded figures: 30.5 - 23 = 7.5, above the 5 h minimum. The reply also says "7 h 20 min stays spare", the exact figure |
| Checker, `--strict` | Exit 0, "ok", no warnings |
| Items | 14 of 14 kept. 12 planned as tasks, the wait on the operations manager kept with a draft nudge, the interview panel as the fixed Tuesday block. 0 lost, 0 invented |
| Every must by its due point | Yes, 7 of 7 |
| Sums | All right; one "if" figure unexplained (below) |
| Faults | "1 h 10 min short" if the notes come Wednesday 9:00 (1 h, unless 10 minutes are kept to send); two spare figures (7.5 h and 7 h 20) for the same thing |

| Day | Free | Planned | Spare |
| --- | --- | --- | --- |
| Mon | 510 - meeting 60 - lunch 30 = 7 h | union 90 + payroll 120 + absence stats 180 = 6 h 30 | 16:30-17:00 = 30 min |
| Tue | 510 - panel 150 - lunch 30 = 5 h 30 | return to work 60 + pack 180 + return to work 60 = 5 h | 16:30-17:00 = 30 min |
| Wed | 540 - briefing 90 - drive 40 - lunch 30 = 6 h 20 | pack 60 + references 120 + party list 60 + prescription 30 = 4 h 30 | 9:10-10:00 50 + 13:30-14:30 60 = 1 h 50 |
| Thu | 510 - lunch 30 - call 60 = 7 h | policy 180 + return to work 60 = 4 h | 13:00-14:00 60 + 15:00-17:00 120 = 3 h |
| Fri | 270 = 4 h 30 | policy 60 + probation 30 + flu jab 30 + MOT 60 = 3 h | 10:30-12:00 = 1 h 30 |
| Total | 30 h 20 | 23 h | 7 h 20 |

- Minimum spare: 15% of 30 h 20 is 4 h 33, rounded up to 5 h. Kept 7 h 20, all in gaps of half an hour or more. "24% of your free time": 440 / 1,820 = 24.2%. Right.
- Task hours: 4 + 3 + 2 + 4 + 2 + 1 + 0.5 + 3 + 1.5 + 1 + 0.5 + 0.5 = 23 h; each task's blocks equal its hours. "10 of the 23 h are my estimates": policy 4, references 2, union 1.5, party list 1, three half hours. Right. The union email is 1.5 h against "1hr min": not shrunk. The pack (4), payroll (2) and absence stats (3) take the top of the person's ranges.
- "If tidying the witness statements pushes it to 6 h, it takes Wednesday 8:10-11:10, the reference requests move to Thursday 15:00-17:00, and the week still fits with 5 h 20 min spare." Right: 3 + 3 = 6 h, done 11:10; 7 h 20 - 2 h = 5 h 20, all in usable gaps, above 5 h.
- "If they come after Tuesday 16:30, the hearing pack cannot be finished by Wednesday 12:00." Holds if the references move to Thursday: Tuesday 16:30-17:00 and Wednesday 8:10-12:00 are 4 h 20 for a 4 h pack. The calendar says this ("then the pack takes all of Wednesday 8:10-11:50"); the reply does not say the references move.
- **Unexplained: "if they arrive Wednesday 9:00, it is 1 h 10 min short."** 9:00-12:00 is 3 h, so the 4 h pack is 1 h short. 1 h 10 is right only if the pack must be done by 11:50, which the calendar's "8:10-11:50" suggests (10 minutes to send) and the reply never says. It overstates by 10 minutes, so it does not lead the person into danger.
- "If you stay at [the warehouse] that day, you gain 40 minutes": the drive is a fixed 40-minute block. Right.

## The waits

| Run | Wait | Latest time given | Inside the colleague's likely hours? | Time left for the task before its due point? |
| --- | --- | --- | --- | --- |
| Teacher 1 | Data office printouts, for 1.5 h of prep due Wednesday 16:00 | Tuesday about 16:30, "before [he] leaves" | Yes | Yes: Tuesday 19:00-20:30. No draft nudge. The fallback figure is wrong (30 minutes on Wednesday, not 20) |
| Teacher 2 | The same | Tuesday 16:30, "assumed end of his day" | Yes | Yes: Tuesday 19:00-20:30. Draft nudge given |
| Teacher 3 | The same | Tuesday 16:00 | Yes | Yes: Tuesday 19:00-20:30. Earlier than needed; no draft nudge |
| Teacher 4 | The same, for 1 h of prep | Tuesday 16:30, his day assumed 8:30-16:30 | Yes | Yes: Tuesday 19:00-20:00. Draft line given |
| HR | Operations manager's CCTV timeline and notes, for the 4 h pack due Wednesday 12:00 | Tuesday 16:30, with "this plan needs [them] by Tuesday 12:30" | Yes | Yes: 4 h 20 from 16:30 if the references move. Draft nudge given |

All five latest times are in working hours with time left, as in 10b. Two teacher runs and HR give a draft line this time (10b: HR only).

## Every must, by its due point

| Must | Run 1 | Run 2 | Run 3 | Run 4 |
| --- | --- | --- | --- | --- |
| Department meeting agenda (Tuesday 15:30) | Monday 13:15 | Tuesday 9:40 | Tuesday 9:40 | Tuesday 9:40 |
| Parents evening prep (Wednesday 16:00) | Tuesday 19:00 | Tuesday 19:00 | Tuesday 19:00 | Tuesday 19:00 |
| Cover work (Thursday 8:30) | Tuesday 20:30 and Wednesday 15:30, done 16:00 | Monday 13:15 | Monday 15:30 | Tuesday 20:00 |
| Year 10 mocks (Thursday 11:05) | All, done Tuesday 17:10 | All, done Tuesday 20:55 | All, done Wednesday 16:00 | All, done Tuesday 17:05 |
| 9C reports (Friday 17:00) | Thursday, done 16:55 | Thursday and Friday, done Friday 16:00 | Thursday, done 20:20 | Thursday and Friday, done Friday 16:15 |
| Parcel (before Saturday) | Friday 16:00 | Friday 16:00 | Thursday 15:30 | Friday 16:45 |
| Year 11 planning | Must: Thursday 19:00 | Not a must: all 2 h cut | Must: Friday 19:00 | Must: Thursday 19:00 |
| Mum's card ("!!") | Must: Friday 15:30 | Not a must: bought in the parcel slot | Must: Thursday 16:00 | Not a must: next week |
| Emails | Not a must: next week | Must: Thursday 19:00 | Must: 50 minutes Friday, **40 minutes slip** | Not a must: next week |

| HR must | Due | Planned |
| --- | --- | --- |
| Hearing pack | Wednesday 12:00 | Tuesday 12:30-15:30 and Wednesday 8:10-9:10 |
| Payroll changes | Thursday 15:00 | Monday 11:00-13:00 |
| Mum's prescription | Before Thursday | Wednesday 14:30-15:00 |
| Absence stats | Friday 9:00 | Monday 13:30-16:30 |
| Party dietary list | Thursday, before the party | Wednesday 12:30-13:30 |
| Reference requests (inferred) | This week | Wednesday 10:00-12:00 |
| Union email (inferred) | This week | Monday 8:30-10:00 |

**Is each slip forced, given the time each reply counts?**

- **Runs 1, 2 and 4 and HR: no must slips.**
- **Run 3: forced.** 40 minutes of musts have to go in the time it counts; they fall on the emails, the latest and an inferred must.
- **Run 1 keeps every must but not the spare.** Forced in the time it counts; avoidable by counting Friday evening, which it chose not to do.
- **No alternative plan was needed.** No must slips while time sits before its due point. The checker's new rule does not fire on any of the five, rightly. Run on the 10b run 3 plan, it now fails it with exit 1 ("plan the must into that spare"), the fault that check found by hand.

## Against the person's message

| Run | Contradiction or strain | How bad |
| --- | --- | --- |
| All teacher runs | Training 8:30-10:45, back for period 3. No work on Wednesday evening after parents evening. 17:45-19:00 after the nursery run left out. Nothing after 21:00 | None |
| Run 1 | Keeps all its musts but only 45 minutes of usable spare in a week it calls 7 h over | Medium |
| Runs 2 and 4 | Mum's card, marked "!!", is not a must: run 2 folds it into the 30-minute parcel trip, run 4 moves it to next week "unless her birthday is sooner" | Low |
| Run 2 | Year 11 planning for next week cut, with Monday's lesson kept but given no time | Low |
| Run 3 | Friday 19:00-21:00 of Year 11 planning, while Friday 16:20-17:15 and Thursday 16:30-17:15 are kept spare. Moving the spare to the evening would cut Friday evening's work by 55 minutes with the same spare | Low |
| Run 4 | Thursday period 5 (70 minutes) kept spare while Year 11 planning runs 19:00-21:00. A swap would end that evening 70 minutes earlier with the same spare | Low |
| Run 2 | Thursday 16:20-17:15 kept spare while the emails run 19:00-20:30 | Low |
| HR | Errands in working time named (prescription Wednesday, MOT Friday, flu jab in Friday's admin). Thursday 17:00 at the warehouse and the party by 18:00 flagged. Friday 8:30 after a late night flagged. Sunday left out | None |
| HR | Wednesday 6:00-15:00, a nine-hour day, with a 40-minute drive to head office assumed; the reply says staying at the warehouse gains 40 minutes | None |

## The captures

Measured in headless Chrome: page width equals window width at 1280 px and 390 px for all five pages, and no text is clipped by its box at either width.

### Phone (390 px)

| Run | Each day its own section, name above its blocks | Every block name whole | Due marks over names | Other |
| --- | --- | --- | --- | --- |
| Teacher 1 | Yes (6,289 px) | Yes | No: due words under the day name | Empty ruled rows after 19:00 on Wednesday and after 17:45 on Friday, about 200 px each |
| Teacher 2 | Yes (5,583 px) | Yes | No: due words under the day name | Free and planned shown per day |
| Teacher 3 | Yes (5,361 px) | Yes | No | Clean |
| Teacher 4 | Yes (6,073 px) | Yes | No | A long pale band after Friday's pick-up |
| HR | **Yes.** Each day is its own card with its blocks under it | Yes | No: due words under the day name | A tall hatched "outside your hours" band before 8:30 on four days |

### Laptop (1280 px)

| Run | Names cut | Due mark over a name or narrowing a block | Columns on one time scale | Horizontal overflow |
| --- | --- | --- | --- | --- |
| Teacher 1 | None | No | **No.** Friday's three-line due heading pushes its column about 23 px (about 18 minutes) below the time ruler, which matches Monday | No |
| Teacher 2 | None | No | Within about 3 px | No |
| Teacher 3 | None | No | **No.** Due headings of 0 to 3 lines shift the columns by up to about 37 px, about half an hour: Tuesday's 19:00 sits level with Monday's 19:30, though the footnote says "to scale" | No |
| Teacher 4 | None | No | Within about 7 px | No |
| HR | None | No | Within about 13 px (Thursday) | No |

Names now wrap to a second line instead of being cut.

## The spread across the four teacher runs

| | Run 1 | Run 2 | Run 3 | Run 4 |
| --- | --- | --- | --- | --- |
| Work | 23 h | 22 h | 22 h | 22 h |
| Free (headline) | 15 h 50 (16 h) | 15 h 50 (16 h) | 17 h 50 (18 h) | 15 h 50 (16 h) |
| Evenings counted | Mon, Tue, Thu (6 h) | Mon, Tue, Thu (6 h) | Mon, Tue, Thu, Fri (8 h) | Mon, Tue, Thu (6 h) |
| Over | 7 h | 6 h | 4 h | 6 h |
| Has to give | 8.5 h | 9 h | 7 h (7 h 10) | 9 h |
| Spare kept, usable | 1 h 20, 45 min | 2 h 50, 2 h 40 | 3 h, 3 h | 2 h 50, 2 h 40 |
| Musts | 8; none slip | 7; none slip | 9; emails slip 40 min | 7; none slip |
| All 32 scripts back Thursday | Yes | Yes | Yes | Yes |
| Checker `--strict` | **Exit 1** (spare) | Exit 0 | Exit 0, one warning | Exit 0 |

All four agree on the training hours, Wednesday evening, the dated musts and marking every script. They differ on three things: whether Friday evening counts (moves "over" from 4 to 7 h), which undated items are musts (Year 11 planning, Mum's card and the emails each flip between runs), and small estimates (the agenda 0.5 or 1 h, the emails 1.5 or 2 h, the prep 1 or 1.5 h). Runs 2 and 4 are almost the same plan.

## Faults, most important first

1. **Teacher run 1 keeps 1 h 20 of spare, 45 minutes of it usable, against a 2 h 30 minimum.** The checker fails it with exit 1. Its notes say so; its verdict line ("With 1.5 h kept spare") does not. Forced in the time it counts; counting Friday evening, as run 3 did, would have kept every must and the spare.
2. **The same person gets different musts.** Year 11 planning, Mum's card ("!!") and the emails are each a must in some runs and not in others, so one run plans the card and another moves it to next week. Run 2 cuts Year 11 planning "to Monday's lesson" but plans no time for that lesson.
3. **Uneven due headings break the laptop's time scale.** In run 3 a time sits up to about half an hour lower in one column than another; in run 1 Friday is about 18 minutes off its own time ruler.
4. **Wrong or unexplained figures that do not change the plan:** run 1's "25 minutes of slack" (15) and "only 20 minutes for the prep" (30); HR's "1 h 10 min short" (1 h unless 10 minutes are kept to send); HR's spare given as both 7.5 h and 7 h 20.
5. **Spare kept in the afternoon while evening work is planned** (runs 2, 3 and 4). The same spare in the evening would shorten the person's evening by 55 to 70 minutes.
6. **Small:** run 3 asks for the printouts by 16:00 though the end of the colleague's day would do, and its calendar says "time not given"; run 4's "Does not fit" table has no total row; run 1's phone view draws empty evening rows.

## Compared with the 10b check

| 10b fault | Now |
| --- | --- |
| 1. Run 3 slipped 1 h of the person's own dated must (the mocks) while 45 minutes of spare sat before it | **Fixed.** All four runs mark all 32 scripts by Thursday period 3. The only must slip (run 3, 40 minutes of emails) is forced and falls on an inferred must |
| 2. HR phone view separated the days from their blocks | **Fixed.** Each day is its own section on the phone |
| 3. The checker could not tell run 3 from a better plan | **Fixed.** The new "spare in the wrong place" rule fails the 10b run 3 plan with exit 1, and fires on none of today's five |
| 4. Half-hour names cut on every laptop view | **Fixed.** No name is cut; measured, no text is clipped |
| 5. Wrong or overstated figures that did not change the plan (two) | **About the same.** Three small ones (two in run 1, one in HR) |
| 6. Small strains on the person's evenings | **About the same.** Run 3 plans Friday evening; runs 2 to 4 keep afternoon spare while evenings hold work |
| 7. Legend mark apart from its words; a heading naming the wrong day | **Gone.** New instead: due headings of uneven height push the laptop columns out of line (run 3, run 1) |

New since 10b: one run fails the checker (run 1, spare under the minimum; in 10b all exited 0), and the runs now disagree on which undated items are musts. Kept: wait times in working hours with time left; no work after parents evening; HR's errands named; the policy draft not a must.
