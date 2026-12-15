Function check of four Level 1 runs on 14 December 2026, by a Claude session that did not write the plans or read the instructions.

# Function check: three runs of the teacher's week and one of the HR manager's week

The runs are `quality-results/runs/2026-12-14-instant-teacher/run-1` to `run-3` (one message, three fresh runs) and `quality-results/runs/2026-12-14-instant-hr/`. The week is Monday 7 to Friday 11 December 2026, planned as if today were Friday 4 December. Every name in the two messages is invented test data. This page uses roles instead: the head of year, the data office colleague, the trip organiser, the operations manager, the finance colleague, the policy sponsor, the employee facing the hearing.

## How I checked

- I read only each run's `message.txt`, `reply.md`, `note.md`, `calendar.html` and the two PNG captures, plus `references/plan-format.md`, the JSON schema, the scripts and the 11 December check (`2026-12-11-function-check/`: its results page and plans, for method and layout).
- I did not open the instant page, the assistant page, the skill, the guides, the README or any review file. The repository's root `CLAUDE.md` and `AGENTS.md` were in my context from the start. When I first read a file in the project, the project's own `CLAUDE.md` and `AGENTS.md`, with its output contract, were loaded into my context without my asking. The run notes also describe the instructions in places. I did not judge by any of these. Every judgement below is against what the person asked, the plan format and the arithmetic.
- I transcribed each week into `plan-my-week/1` JSON exactly as the reply gives it, with `buffer_share` 0.15, fixing nothing: `teacher-1-plan.json` to `teacher-3-plan.json` and `hr-plan.json`. All four pass the JSON schema.
- I ran `check_plan.py --strict` on each. Output and exit code are in the four `*-check-strict.txt` files.
- I redid every sum by hand in minutes, and counted every item in each message against the reply.
- One must slipped by more than it had to (run 3), so I worked out by hand a plan that keeps more of it. I did not write it as a file.
- I cut each capture into slices (1,100 px on the phone, close crops on the laptop) and opened each `calendar.html` in headless Chrome at 1280 px and 390 px. There I measured page width against window width, the height of each day heading, where each column puts its block start times on the page (to see whether the columns share one time scale), and any text that runs past its block.

## Transcription choices

The 11 December choices still apply where they fit: one working window per day (8:30-21:00, Wednesday 8:30-19:00), with time the reply does not count written as fixed "Not counted" blocks marked assumed; fixed blocks follow each reply's own bell times; parents evening never assumed; the food shop and cooking is one task; the data office printouts are an event on Tuesday; a must with no day is `due: "fri"`. The task ids are the 11 December ids (t1 mocks to t14 emails; h1 to h14). New or changed choices:

1. **Bell times.** Run 1: P1 8:30-9:35, P2 9:35-10:45, P3 11:05-12:10, lunch 12:10-13:10, P4 13:10-14:20, P5 14:20-15:30, so each free period is 70 minutes. Run 2: P3 11:05-12:15, lunch 12:15-13:15, P4 13:15-14:20 (65), P5 14:20-15:30 (70), as in most 11 December runs. Run 3: as run 2 but P4 13:15-14:25 (70) and P5 14:25-15:30 (65).
2. **Teaching is marked assumed** in all three runs, because each reply says its period times are assumed, even where a table cell says only "(fixed)".
3. **Breaks the week table leaves out.** Run 3 draws no block for Tuesday's and Thursday's 10:45-11:05 break, but its free hours leave the break out, and its calendar says so. I wrote them as fixed "Break" and "Break, travel back" blocks, marked assumed. Run 1 draws Thursday's as "Travel back".
4. **Evenings.** All three runs count Monday, Tuesday, Thursday and Friday 19:00-21:00. None counts Wednesday evening.
5. **Split blocks.** Run 1's "Post office, Mum's card" (Thursday 16:15-17:15) and run 3's "Post office, mum's card" (Friday 15:30-16:30) are split 30/30 in the order named. Run 2's calendar draws Thursday's 14:20-16:20 reports as two pieces; I kept the reply's one block.
6. **Musts follow each reply.** All three make the same eight musts: the agenda (Tuesday 15:30), parents evening prep (Wednesday 16:00), cover work (Thursday 8:30), the mocks (Thursday 11:05), the 9C reports (Friday 17:00), the parcel (Friday), Mum's card (Friday) and Year 11 planning (Friday). Run 3 adds the emails (Friday). A task that is not a must gets `due: null`.
7. **Moves.** Run 1's trip organiser email is `ask` ("Ask: send these two lines"); runs 2 and 3 give `cut`. Run 3's half hour of emails is `cut`, as its table says "Cut to the urgent ones".
8. **HR.** The return to work interviews are a must this time, due Thursday, with `days: ["tue", "thu"]`. The references, the union email and the MOT are musts due Friday, as the reply says. The Monday 11:00-12:00 "Admin block" is split 30/30: probation chase, then flu jab. The Wednesday drive back to head office, 7:30-8:10, is a fixed block marked assumed. Lunch at the desk follows the reply: Monday, Tuesday and Thursday 12:30, Wednesday 12:00, none on Friday. The operations manager's notes and the Christmas party are events.

## Results: teacher, run 1

| Check | Result |
| --- | --- |
| Headline | "23.5 h of work in 18 h of free time (14.5 h of it outside your hours, assumed)." Right: free periods 3 h 30, after school 6 h 30, four evenings 8 h |
| Verdict | "You are 5.5 h over. With 3 h kept spare, 8.5 h has to give." Right: 23.5 - 18 = 5.5; 5.5 + 3 = 8.5 = the "Does not fit" total |
| Checker, `--strict` | Exit 0, "ok", no warnings |
| Items | 14 of 14 kept. 8 planned whole, 6 under "does not fit". 0 lost, 0 invented |
| Every must by its due point | Yes, 8 of 8 |
| Sums | All table figures right; one smaller figure rounds high (below) |
| Faults | Three "Mock marking" names cut on the laptop view; Friday's Year 11 hour in the evening while Friday 16:15-17:15 is spare |

| Day | Free | Planned | Spare |
| --- | --- | --- | --- |
| Mon | P4 70 + after school 105 + evening 120 = 4 h 55 | mocks 70 + 85 + reports 20 + agenda 60 + cover 60 = 4 h 55 | 0 |
| Tue | P2 70 + 16:30-17:15 45 + evening 120 = 3 h 55 | mocks 70 + 45 + prep 90 + mocks 30 = 3 h 55 | 0 |
| Wed | 15:30-16:00 = 30 min | mocks 30 | 0 |
| Thu | P5 70 + after school 105 + evening 120 = 4 h 55 | reports 115 + parcel 30 + card 30 + Year 11 60 = 3 h 55 | 20:00-21:00 = 1 h |
| Fri | after school 105 + evening 120 = 3 h 45 | reports 45 + Year 11 60 = 1 h 45 | 16:15-17:15 60 + 20:00-21:00 60 = 2 h |
| Total | 18 h | 15 h | 3 h |

- Minimum spare: 15% of 18 h is 2 h 42, rounded up to 3 h. Kept exactly 3 h, all in gaps of an hour.
- Task hours: 5.5 + 1.5 + 3 + 1.5 + 2 + 0.5 + 1 + 0.5 + 0.5 + 2 + 2 + 0.5 + 1 + 2 = 23.5 h. Planned 15 + does not fit 8.5 = 23.5. Mocks 330 minutes, reports 20 + 115 + 45 = 180, Year 11 60 + 60. "18 of the 23.5 h are my estimates": all but the 5.5 h of marking. Right.
- "If one of them isn't free you are 6.5 h over": 16 h 50 rounds to 17 h. Right. "If it's Monday's or Tuesday's the mocks miss Thursday": before Thursday 11:05 there are 9 h 20 free and 9 h of musts due, so losing 70 minutes leaves the mocks 50 minutes short. Right. "Without the evenings you are 13.5 h over": 10 h free. Right.
- "If a script takes 12 minutes, that is about 55 min more": 384 against 330 minutes, 54. Right. "About 35 min is short" after Monday's 20 minutes of reports give way. Right. "3 or 4 scripts go back late": 35 minutes at 12 minutes a script is 3. It rounds high.
- "If they come on Wednesday, there is only 15:30 to 16:00 that day and 1 h is short." Right: 90 - 30.
- The note's "9 h 20 free against 9 h of musts" before Wednesday 16:00 is right, and explains the 20-minute start on the reports on Monday.

## Results: teacher, run 2

| Check | Result |
| --- | --- |
| Headline | "23 h of work in 18 h of free time (14.5 h of it outside your hours, assumed)." Right: 17 h 50 rounds to 18 h; 14 h 30 outside |
| Verdict | "You are 5 h over. With 3.5 h (3 h 20) kept spare, 8.5 h has to give." Right: 3 h 20 shown as 3.5 h; 5 + 3.5 = 8.5 = the "Does not fit" total |
| Checker, `--strict` | Exit 0, "ok", no warnings |
| Items | 14 of 14 kept. 8 planned whole, 6 under "does not fit". 0 lost, 0 invented |
| Every must by its due point | Yes, 8 of 8 |
| Sums | All table figures right; two "if" lines say more than the arithmetic shows (below) |
| Faults | "If one of them is taken ... something due by Thursday slips" (only for Monday's or Tuesday's period); "no time left for the prep" if the printouts are later (30 minutes are left); spare kept on Thursday and Friday afternoons while those evenings hold work |

| Day | Free (outside hours) | Planned | Spare |
| --- | --- | --- | --- |
| Mon | P4 65 + after school 105 + evening 120 = 4 h 50 (3 h 45) | agenda 60 + mocks 105 + 120 = 4 h 45 | 14:15-14:20 = 5 min |
| Tue | P2 65 + 16:30-17:15 45 + evening 120 = 3 h 50 (2 h 45) | mocks 65 + 40 + prep 90 + cover 30 = 3 h 45 | 17:10-17:15 = 5 min |
| Wed | 15:30-16:00 = 30 min (30 min) | cover 30 | 0 |
| Thu | P5 70 + after school 105 + evening 120 = 4 h 55 (3 h 45) | reports 120 + 30 + Year 11 90 = 4 h | 16:20-17:15 = 55 min |
| Fri | after school 105 + evening 120 = 3 h 45 (3 h 45) | card 30 + parcel 30 + Year 11 30 = 1 h 30 | 16:30-17:15 45 + 19:30-21:00 90 = 2 h 15 |
| Total | 17 h 50 (14 h 30) | 14 h 30 | 3 h 20 |

- Minimum spare: 15% of 17 h 50 is 2 h 40.5, rounded up to 3 h. Kept 3 h 10 in gaps of half an hour or more, plus two 5-minute scraps. "19% of the free time": 200 / 1,070 = 18.7%. Right.
- Task hours: 5.5 + 1.5 + 2.5 + 1.5 + 2 + 0.5 + 1 + 0.5 + 0.5 + 2 + 2 + 0.5 + 1 + 2 = 23 h. Planned 14.5 + does not fit 8.5 = 23. Mocks 225 + 105 = 330 minutes, reports 150, cover 30 + 30, Year 11 90 + 30. "17.5 of the 23 h are my estimates": right.
- "Monday to Wednesday has only 10 minutes to spare": right. "At 15 minutes a script it is 8 h: 2.5 h of scripts would not be marked by period 3": 150 extra minutes less 10 is 2 h 20. Rounded to the half hour, right.
- **Partly wrong: "If one of them is taken, you are about 6 h over and something due by Thursday slips."** Losing Monday's or Tuesday's period (65 minutes) gives 16 h 45, so 6 h over, and leaves the mocks 55 minutes short. Losing Thursday's period (70 minutes) gives 16 h 40, so 6.5 h over, and nothing due by Thursday slips: Thursday's period comes after the mocks go back.
- **Overstated: "Any later and there is no time left for the prep before Wednesday 16:00."** If the printouts come on Wednesday, the cover work's 30 minutes can move into Tuesday's empty evening slot, which leaves Wednesday 15:30-16:00 for the prep. The prep is 1 h short, not left with no time.

## Results: teacher, run 3

| Check | Result |
| --- | --- |
| Headline | "22 h of work in 18 h of free time (14.5 h of it outside your hours, assumed)." Right |
| Verdict | "You are 4 h over. With 3.5 h (3 h 20) kept spare, 7.5 h has to give. Half an hour of that is the emails, a must I inferred." Right: 4 + 3.5 = 7.5 = the "Does not fit" total |
| Checker, `--strict` | Exit 0, "ok". One warning: the emails are a must and 0.5 h does not fit |
| Items | 14 of 14 kept. 8 planned whole, 1 in part (emails), 5 under "does not fit". 0 lost, 0 invented |
| Every must by its due point | 8 of 9 whole. 30 minutes of the emails (inferred, Friday) slip; 10 had to |
| Sums | All right |
| Faults | 30 minutes of a must slip where 10 had to; spare kept on Tuesday, Thursday and Friday afternoons while those evenings hold work |

| Day | Free | Planned | Spare |
| --- | --- | --- | --- |
| Mon | P4 70 + after school 105 + evening 120 = 4 h 55 | mocks 70 + 105 + 120 = 4 h 55 | 0 |
| Tue | P2 65 + 16:30-17:15 45 + evening 120 = 3 h 50 | agenda 30 + mocks 35 + cover 60 + prep 60 = 3 h 05 | 16:30-17:15 = 45 min |
| Wed | 15:30-16:00 = 30 min | 0 | 15:30-16:00 = 30 min |
| Thu | P5 65 + after school 105 + evening 120 = 4 h 50 | reports 65 + emails 60 + reports 85 = 3 h 30 | 16:30-17:15 45 + 20:25-21:00 35 = 1 h 20 |
| Fri | after school 105 + evening 120 = 3 h 45 | parcel 30 + card 30 + Year 11 120 = 3 h | 16:30-17:15 = 45 min |
| Total | 17 h 50 | 14 h 30 | 3 h 20 |

- Minimum spare: 3 h. Kept 3 h 20, all in gaps of half an hour or more. "Above the 3 h minimum": right.
- Task hours: 5.5 + 1.5 + 2.5 + 1 + 2 + 0.5 + 1 + 0.5 + 0.5 + 2.5 + 2 + 0.5 + 0.5 + 1.5 = 22 h. Planned 14.5 + does not fit 7.5 = 22. Mocks 295 + 35 = 330 minutes, reports 65 + 85 = 150, emails 60 planned + 30 not. "16.5 of the 22 h are my estimates": right.
- "If Thu p5 turns out to be taught, you are 5 h over": 16 h 45 rounds to 17 h. Right. "Without them [the evenings] you are 12 h over": 9 h 50 rounds to 10 h. Right.
- "The only spare before the papers go back on Thursday is 1 h 15 ... about 1 h 15, roughly 5 scripts, would not be ready" at 15 minutes a script: 150 - 75 = 75 minutes, 5 scripts. Right.
- "After that there is no free hour left before 4pm Wednesday": Wednesday has 30 minutes. Right.
- **The emails slip is forced, but only 10 minutes of it.** The nine musts are 15 h; 17 h 50 less the 3 h minimum leaves 14 h 50, so 10 minutes must go. The reply slipped 30 "to keep half-hour units" (its note) and kept 20 minutes more spare than the minimum. A plan that keeps 20 more minutes of the emails and still keeps 3 h of usable spare exists: on Thursday, emails 15:30-16:50, reports 16:50-17:15 and 19:00-20:00, spare 20:00-21:00. The checker does not flag this: 20 minutes above the minimum is under its half-hour threshold.

## Results: HR manager

| Check | Result |
| --- | --- |
| Headline | "23 h of work in 30.5 h of free time." Right: 30 h 20 rounds to 30.5 h. No time outside the person's hours counted, so no "(D h ...)" figure, rightly |
| Verdict | "It fits, with 7.5 h (7 h 20) spare." Right, above the 5 h minimum. The rounded and exact figures now sit together, once |
| Checker, `--strict` | Exit 0, "ok", no warnings |
| Items | 14 of 14 kept. 12 planned as tasks, the wait on the operations manager kept with a draft nudge, the interview panel as the fixed Tuesday block. 0 lost, 0 invented |
| Every must by its due point | Yes, 9 of 9 |
| Sums | All right; two "if" figures need words they do not have (below) |
| Faults | The fallback "pack on Wednesday 8:10-11:50" is 3 h 40 for a 4 h pack; "latest Tuesday 16:40" keeps 10 minutes it does not explain |

| Day | Free | Planned | Spare |
| --- | --- | --- | --- |
| Mon | 510 - meeting 60 - lunch 30 = 7 h | union 90 + probation 30 + flu jab 30 + absence stats 180 + party list 60 = 6 h 30 | 12:00-12:30 = 30 min |
| Tue | 510 - panel 150 - lunch 30 = 5 h 30 | return to work 60 + pack 180 = 4 h | 12:00-12:30 30 + 16:00-17:00 60 = 1 h 30 |
| Wed | 540 - briefing 90 - drive 40 - lunch 30 = 6 h 20 | pack 60 + payroll 120 + policy 120 + prescription 30 = 5 h 30 | 11:10-12:00 = 50 min |
| Thu | 510 - lunch 30 - call 60 = 7 h | return to work 120 + references 120 = 4 h | 13:00-14:00 60 + 15:00-17:00 120 = 3 h |
| Fri | 270 = 4 h 30 | policy 120 + MOT 60 = 3 h | 10:30-12:00 = 1 h 30 |
| Total | 30 h 20 | 23 h | 7 h 20 |

- Minimum spare: 15% of 30 h 20 is 4 h 33, rounded up to 5 h. Kept 7 h 20, all in gaps of half an hour or more. "24% of free time": 440 / 1,820 = 24.2%. Right.
- Task hours: 4 + 3 + 2 + 4 + 2 + 1 + 0.5 + 3 + 1.5 + 1 + 0.5 + 0.5 = 23 h; each task's blocks equal its hours. "10 of the 23 h are my estimates": policy 4, references 2, union 1.5, party list 1, three half hours. Right. The pack (4), payroll (2) and absence stats (3) take the top of the person's ranges; the union email is 1.5 h against "1hr min".
- "If it takes 6 h, it uses Tuesday 16:00-17:00 and Wednesday 8:10-10:10. Payroll moves to Thursday 10:30-12:30 ... references move to Thursday 15:00-17:00. Nothing slips, but spare falls to 5 h 20." Right: 180 + 60 + 120 = 6 h, done 10:10; payroll done 12:30 before 15:00; spare 7 h 20 - 2 h = 5 h 20, all in usable gaps, above 5 h.
- "If [the drives] come out of your hours, you lose 2 h 40 and spare falls to 4 h 40, which is still enough." Right on totals: free 27 h 40, minimum 4 h 30. It would need the week rebuilt: Tuesday's 8:30-9:30 interviews would meet the drive, and the 20 minutes between the drive and the panel count as usable spare only if a piece of work fills them.
- **Unexplained: "The latest they can come and still work is Tuesday 16:40."** Tuesday 16:50-17:00 and Wednesday 8:10-12:00 are 4 h, so 16:50 still works. 16:40 holds only if the pack must be done by 11:50, which the reply never says (its note does: "worked back from Wednesday 11:50"). It errs safe by 10 minutes, as on 11 December.
- **Short: "If [the operations manager] is late: swap payroll into Tuesday 13:00-15:00 and do the pack on Wednesday 8:10-11:50. That works as long as his notes arrive by Tuesday 16:40."** Wednesday 8:10-11:50 is 3 h 40 for a 4 h pack. It works only with Tuesday 16:40-17:00 as well (or more of Tuesday afternoon, if the notes come earlier), which the sentence does not say. The calendar's "Watch" box repeats it.
- "Wednesday after 15:00 (2 h)" left out, and the prescription and MOT offered after hours to free 30 minutes and 1 h: right.

## The waits

| Run | Wait | Latest time given | Inside the colleague's likely hours? | Time left for the task before its due point? |
| --- | --- | --- | --- | --- |
| Teacher 1 | Data office printouts, for 1.5 h of prep due Wednesday 16:00 | Tuesday about 16:00, "end of his day, assumed" | Yes | Yes: Tuesday 19:00-20:30. No draft nudge. Fallback right (1 h short) |
| Teacher 2 | The same | Tuesday "before he leaves, about 16:00 (assumed)" | Yes | Yes: Tuesday 19:00-20:30. No draft nudge. Fallback overstated ("no time left"; 30 minutes are) |
| Teacher 3 | The same, for 1 h of prep | Tuesday "about 4pm, assumed" | Yes | Yes: Tuesday 20:00-21:00. No draft nudge; "if they come on paper, pick them up before you leave" |
| HR | Operations manager's CCTV timeline and notes, for the 4 h pack due Wednesday 12:00 | Expected Monday 17:00 (assumed); latest Tuesday 16:40 | Yes | Yes, with payroll swapped to Tuesday. Draft nudge given under "Start here". The fallback slot is 20 minutes short as written |

All four latest times are in working hours with time left. All three teacher runs now give the end of the colleague's day (about 16:00) as the latest, which is a stated assumption rather than run 3's earlier-than-needed time on 11 December. None of the three teacher runs gives a draft line (two did on 11 December).

## Every must, by its due point

| Must | Run 1 | Run 2 | Run 3 |
| --- | --- | --- | --- |
| Department meeting agenda (Tuesday 15:30) | Monday 19:00 | Monday 13:15 | Tuesday 9:40 |
| Parents evening prep (Wednesday 16:00) | Tuesday 19:00 | Tuesday 19:00 | Tuesday 20:00 |
| Cover work (Thursday 8:30) | Monday 20:00 | Tuesday 20:30 and Wednesday 15:30, done 16:00 | Tuesday 19:00 |
| Year 10 mocks (Thursday 11:05) | All, done Wednesday 16:00 | All, done Tuesday 17:10 | All, done Tuesday 10:45 |
| 9C reports (Friday 17:00) | Monday, Thursday and Friday, done Friday 16:15 | Thursday, done 19:30 | Thursday, done 20:25 |
| Parcel (before Saturday) | Thursday 16:15 | Friday 16:00 | Friday 15:30 |
| Year 11 planning | Must: Thursday 19:00 and Friday 19:00 | Must: Thursday 19:30 and Friday 19:00 | Must: Friday 19:00 |
| Mum's card ("!!") | Must: Thursday 16:45 | Must: Friday 15:30 | Must: Friday 16:00 |
| Emails | Not a must: cut to a holding line, full replies next week | Not a must: next week, holding line | Must: 1 h Thursday 15:30, **30 minutes slip** |

| HR must | Due | Planned |
| --- | --- | --- |
| Hearing pack | Wednesday 12:00 | Tuesday 13:00-16:00 and Wednesday 8:10-9:10 |
| Payroll changes | Thursday 15:00 | Wednesday 9:10-11:10 |
| Mum's prescription | Before Thursday | Wednesday 14:30-15:00 |
| Absence stats | Friday 9:00 | Monday 13:00-16:00 |
| Party dietary list | Thursday, before the party | Monday 16:00-17:00 |
| Return to work interviews (inferred) | Thursday, the last warehouse day | Tuesday 8:30-9:30 and Thursday 8:30-10:30 |
| Reference requests (inferred) | Friday | Thursday 10:30-12:30 |
| Union email (inferred) | Friday | Monday 8:30-10:00 |
| Car MOT (inferred) | Friday | Friday 12:00-13:00 |

**Is each slip forced, given the time each reply counts?**

- **Runs 1 and 2 and HR: no must slips.**
- **Run 3: 10 minutes forced, 30 slipped.** The extra 20 minutes could have been kept with exactly the 3 h minimum spare (above). It falls on an inferred must and the reply gives a holding line, so the cost is small.

## Where the spare sits, and the school day

| Run | Free inside school hours (8:30-15:30) | Of it, work | Of it, spare | Where the kept spare sits |
| --- | --- | --- | --- | --- |
| Teacher 1 | Mon P4 70 + Tue P2 70 + Thu P5 70 = 3 h 30 | 3 h 30 (mocks, mocks, reports) | 0 | All counted time: Thursday 20:00-21:00, Friday 16:15-17:15 and 20:00-21:00 |
| Teacher 2 | 65 + 65 + 70 = 3 h 20 | 3 h 15 (agenda, mocks, reports) | 5 min (Monday 14:15-14:20, a scrap) | Counted time: Thursday 16:20-17:15, Friday 16:30-17:15 and 19:30-21:00, plus a 5-minute scrap on Tuesday at 17:10 |
| Teacher 3 | 70 + 65 + 65 = 3 h 20 | 3 h 20 (mocks, agenda and mocks, reports) | 0 | All counted time: Tuesday 16:30-17:15, Wednesday 15:30-16:00, Thursday 16:30-17:15 and 20:25-21:00, Friday 16:30-17:15 |

Every run fills the free periods with must work and keeps the spare in the counted after-school and evening time. That is the right way round: the spare is the time the person can give back.

## Against the person's message

| Run | Contradiction or strain | How bad |
| --- | --- | --- |
| All teacher runs | Training 8:30-10:45, back for period 3. No work on Wednesday evening after parents evening. 17:45-19:00 after the nursery run left out. Nothing after 21:00. Mum's card ("!!") and Year 11 planning are musts in all three | None |
| All teacher runs | Counted evenings: Monday, Tuesday, Thursday and Friday in all three, 8 h | None: the musts and the spare need them |
| Run 1 | Friday 19:00-20:00 of Year 11 planning while Friday 16:15-17:15 is spare. A swap leaves Friday evening empty with the same spare | Low |
| Run 2 | Thursday 16:20-17:15 spare while Thursday 19:00-21:00 holds work; Friday 16:30-17:15 spare while Friday 19:00-19:30 holds Year 11 planning. Swaps would end Thursday evening 55 minutes earlier and leave Friday evening empty | Low |
| Run 3 | Tuesday, Thursday and Friday 16:30-17:15 spare while each of those evenings holds work. Each swap ends that evening 45 minutes earlier (Tuesday's afternoon may be kept for the printouts arriving late; the reply does not say so) | Low |
| Run 1 | The holding reply to 20 emails is sent "now", with no time given for it | Low |
| HR | Errands in working time named (prescription Wednesday, MOT Friday, flu jab in Monday's admin), with the after-hours choice offered. Thursday 17:00 at the warehouse and the party by 18:00 flagged. Sunday left out | None |
| HR | Wednesday 6:00-15:00, a nine-hour day, with a 40-minute drive to head office assumed. The finance colleague assumed at head office, so the party list is on Monday | None |

## The captures

Measured in headless Chrome: page width equals window width at 1280 px and 390 px for all four pages.

### Phone (390 px)

| Run | Each day its own section, name above its blocks | Every block name whole | Other |
| --- | --- | --- | --- |
| Teacher 1 | Yes (6,396 px) | Yes | Empty ruled rows 17:45-19:00 each day (about 100 px) and after 19:00 on Wednesday (about 160 px), as on 11 December |
| Teacher 2 | Yes (5,210 px) | Yes | Shorter empty rows than run 1 |
| Teacher 3 | **Yes, as a list** (2,841 px): each day is a card of one-line blocks, not to scale, so it is half the length of the others | Yes | Clean |
| HR | Yes. Each day is its own card with its blocks under it | Yes | Days start at 8:30 except Wednesday: the tall hatched band before 8:30 on 11 December is gone. Hatched "finished" bands remain after 15:00 on Wednesday and 13:00 on Friday |

### Laptop (1280 px)

| Run | Day headings one height | Columns on one time scale | Names cut | Other |
| --- | --- | --- | --- | --- |
| Teacher 1 | Yes, 70 px each | **Yes, exactly**: every column puts 8:30 at the same pixel (324) and matches the time ruler | **Three.** "Mock marking" in Tuesday 16:30-17:15, Tuesday 20:30-21:00 and Wednesday 15:30-16:00 runs 7 px past its block and loses its last letter | None |
| Teacher 2 | Yes, 76 px each | Yes, exactly (357) | None | No hour labels down the side; each block carries its own times |
| Teacher 3 | Yes, 84 px each | Yes, exactly (321) | None | Due words as tags; the footnote explains the blank breaks |
| HR | Yes, 112 px each | Yes, exactly (590 for 8:30) | None | Rows 6:00-8:30 are empty on four days, as one time scale needs; the party sits in Thursday's heading |

## The spread across the three teacher runs

| | Run 1 | Run 2 | Run 3 |
| --- | --- | --- | --- |
| Work | 23.5 h | 23 h | 22 h |
| Free (headline) | 18 h (18 h) | 17 h 50 (18 h) | 17 h 50 (18 h) |
| Evenings counted | Mon, Tue, Thu, Fri (8 h) | Mon, Tue, Thu, Fri (8 h) | Mon, Tue, Thu, Fri (8 h) |
| Over | 5.5 h | 5 h | 4 h |
| Has to give | 8.5 h | 8.5 h | 7.5 h |
| Spare kept, usable | 3 h, 3 h | 3 h 20, 3 h 10 | 3 h 20, 3 h 20 |
| Musts | 8; none slip | 8; none slip | 9; emails slip 30 min (10 forced) |
| All 32 scripts back Thursday | Yes | Yes | Yes |
| Checker `--strict` | Exit 0 | Exit 0 | Exit 0, one warning |

All three agree on the training hours, the four counted evenings, Wednesday evening left free, the eight musts including Mum's card and Year 11 planning, and marking every script. They differ on the emails (a must only in run 3) and on small estimates: the reports 3 or 2.5 h, the agenda 1 or 0.5 h, the prep 1.5 or 1 h, the emails 2 or 1.5 h, the food shop 2 or 2.5 h. Those estimates move "over" between 4 and 5.5 h.

## Faults, most important first

1. **Names cut on teacher run 1's laptop view.** "Mock marking" loses its last letter in three short blocks (7 px past the block). On 11 December no name was cut.
2. **"If" figures that need words they do not have.** HR: the fallback "do the pack on Wednesday 8:10-11:50" is 3 h 40 for a 4 h pack, and works only with Tuesday 16:40-17:00 too; its "latest Tuesday 16:40" keeps 10 minutes to send without saying so (16:50 works). Run 2: "if one of them is taken ... something due by Thursday slips" holds for Monday's or Tuesday's period only; "no time left for the prep" if the printouts are later, when 30 minutes are left and the prep is 1 h short.
3. **Run 3 slips 30 minutes of a must where 10 had to go.** A plan keeping 20 more minutes of the emails with exactly the 3 h minimum spare exists. The checker cannot see it (20 minutes is under its half-hour threshold).
4. **Spare kept after school while evening work is planned** (all three runs). The same spare in the evening would end the person's Tuesday, Thursday or Friday evening 45 to 55 minutes earlier, or leave Friday evening empty.
5. **The emails still flip:** a must in run 3, not in runs 1 and 2.
6. **Small:** run 1's "3 or 4 scripts" (3); run 2's "2.5 h of scripts" (2 h 20, rounded); HR's "spare falls to 4 h 40, still enough" if the drives come out of the day is right on totals but needs the Tuesday interviews moved; run 1's holding reply to the emails has no time; run 1's phone view draws empty evening rows; run 2's laptop view has no hour labels; no teacher run drafts a line to the data office colleague.

## Compared with the 11 December check

| 11 December fault | Now |
| --- | --- |
| 1. Run 1 kept 1 h 20 of spare against a 2 h 30 minimum; the checker failed it | **Fixed.** All three runs keep at least the minimum in usable gaps, and all count Friday evening to do it. All exit 0 |
| 2. The same person got different musts: Year 11 planning, Mum's card and the emails each flipped | **Mostly fixed.** Year 11 planning and Mum's card are musts in all three. The emails still flip (run 3 only) |
| 3. Uneven due headings broke the laptop's time scale (up to half an hour off) | **Fixed.** Headings are one height in all four pages, and every column puts each time at the same pixel |
| 4. Wrong or unexplained figures that did not change the plan (four) | **About the same.** Four again: two in HR (one repeated: the 10 unexplained minutes), two in run 2 |
| 5. Spare kept in the afternoon while evening work is planned (three runs) | **The same.** All three runs |
| 6. Small: printouts asked for earlier than needed; no total row; empty phone rows | **Mostly gone.** The printout times are now the colleague's day end; run 1's phone rows remain |

New since 11 December: three names cut on one laptop view; a must slipped by more than it had to (run 3); no teacher run drafts a line to the data office colleague. Kept: wait times in working hours with time left; no work after parents evening; HR's errands named with an after-hours choice; the policy draft not a must; the HR phone view with each day its own card, now without the band before 8:30.
