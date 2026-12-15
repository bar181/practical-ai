Function check of four Level 1 runs, 10 December 2026, by a Claude session that did not write the plans or read the instructions.

# Function check: three runs of the teacher's week and one of the HR manager's week

The runs are `quality-results/runs/2026-12-10-instant-teacher/run-1`, `run-2` and `run-3` (the same message, three fresh runs) and `quality-results/runs/2026-12-10-instant-hr/`. The week is Monday 7 to Friday 11 December 2026, planned as if today were Friday 4 December. Every name in the two messages is invented test data. This page uses roles instead: the head of year, the data office colleague, the trip organiser, the operations manager, the finance colleague, the policy sponsor, the employee facing the hearing.

## How I checked

- I read only each run's `message.txt`, `reply.md`, `note.md` and the two PNG captures, plus `references/plan-format.md`, the JSON schema and `2026-12-09-function-check/` (its results page, one plan and two check outputs, for method and layout).
- I did not open the instant page, the skill, the assistant page, the guides, the README or any review file. The repository's root `CLAUDE.md` and `AGENTS.md` were in my context from the start. Partway through, the project's own `CLAUDE.md` and `AGENTS.md`, with its output contract, were loaded into my context without my asking. I did not judge by them. Every judgement below is against what the person asked, and the arithmetic.
- I transcribed each week into `plan-my-week/1` JSON exactly as the reply gives it, with `buffer_share` 0.15, and fixed nothing: `teacher-1-plan.json`, `teacher-2-plan.json`, `teacher-3-plan.json`, `hr-plan.json`. All four pass the JSON schema.
- I ran `check_plan.py --strict` on each. Output and exit code are in the four `*-check-strict.txt` files.
- I redid every sum by hand in minutes, and counted every item in each message against the reply.
- To test two "cannot fit" claims, I wrote two alternative plans of my own: `alt-teacher-2-plan.json` and `alt-teacher-3-plan.json`. They are **not** the replies. They use the same free time, tasks and estimates, and only move blocks. Their checker output is in `alt-teacher-2-check-strict.txt` and `alt-teacher-3-check-strict.txt`.
- I cut each capture into slices (750 px on the laptop, 900 px on the phone) and zoomed into the places that looked wrong.

## Transcription choices

Yesterday's choices still apply: one working window per day, with uncounted time written as fixed "Not counted" blocks marked assumed; fixed blocks follow each reply's own bell times; `assumed: true` where the reply says "assumed"; parents evening never assumed; the food shop and cooking is one 2 h task; the data office printouts are an event on Tuesday. New choices:

1. **Wednesday's window ends at 19:00** in all three teacher runs. None counts Wednesday evening this time.
2. **Evenings.** Run 1 counts Thursday 20:00-21:00 only, so its Thursday "Not counted" block runs 17:45-20:00, and its Friday window ends 17:45 (pick-up). Run 2 counts Friday 19:00-21:00, so its Friday window ends 21:00. Run 3's Friday window ends 17:45.
3. **Run 3 merges fixed blocks** as the reply draws them ("Teaching P1-P3" 8:30-12:15 with the break inside it; "Break and P3"). Its short 5 to 15 minute gaps are left empty, as the reply leaves them.
4. **Due points.** Mocks: Thursday 11:05 (run 1) or 11:10 (runs 2 and 3), the start of each run's period 3. Cover work: Thursday 8:30 (runs 1 and 3), Wednesday with no time (run 2, "Wednesday (assumed)"). Agenda Tuesday 15:30, prep Wednesday 16:00, reports Friday 17:00. A must with no day ("this week") is `due: "fri"`.
5. **Musts** as each reply names them. Run 1: 7 (Year 11 planning and emails are not musts). Run 2: 9 (adds Year 11 planning and the emails). Run 3: 8 (adds the emails, not Year 11 planning).
6. **Quarter hours.** Run 3's 1.75 h of mocks under "does not fit" is written as given.
7. **HR.** The Monday 12:30-14:30 block "References, chasers, flu jab" is split in the order named (1 h, 0.5 h, 0.5 h). The union email is 1.5 h, marked estimated, as the reply gives it (yesterday's reply used 1 h). The flexible working policy is a must with `due: "later"`, as the reply calls it a must with no date. Absence stats are due Friday 9:00, the reply's own reading. The hearing pack, return to work interviews, payroll, absence stats and MOT are the person's figures; the reply counts 9 h of estimates, which matches the other seven.

## Results: teacher, run 1

| Check | Result |
| --- | --- |
| Headline | "21.5 h of work in 15 h of free time (11.5 h of it outside your hours, assumed)." Right: 14 h 55 rounds to 15 h. Outside the school day: after school 6 h 30 + evenings 5 h = 11 h 30. Right |
| Verdict | "You are 6.5 h over. With 3 h kept spare, 9.5 h has to give." Right: 21.5 - 15 = 6.5; 2 h 55 spare shown as 3 h; 6.5 + 3 = 9.5 |
| Checker, `--strict` | Exit 0, "ok", no warnings |
| Items | 14 of 14 kept. 7 planned whole, 7 under "does not fit". 0 lost, 0 invented |
| Every must by its due point | Yes, 7 of 7 |
| Sums | All right, one loose phrase (below) |
| Faults | Training runs through period 3, against the person's "2 periods?" and "back to them Thurs period 3" (flagged in Notes). One "This rests on" claim is only partly true |

| Day | Free | Planned | Spare |
| --- | --- | --- | --- |
| Mon | P4 70 + after school 105 + 19:00-21:00 120 = 4 h 55 | mocks 70 + agenda 60 + mocks 120 = 4 h 10 | 16:30-17:15 = 45 min |
| Tue | P2 65 + 16:30-17:15 45 + evening 120 = 3 h 50 | mocks 65 + 45 + cover 60 + prep 60 = 3 h 50 | 0 |
| Wed | 15:30-16:00 = 30 min | mocks 30 | 0 |
| Thu | P5 and after school 14:20-17:15 175 + 20:00-21:00 60 = 3 h 55 | reports 150 = 2 h 30 | 16:50-17:15 25 + 20:00-21:00 60 = 1 h 25 |
| Fri | after school 105 = 1 h 45 | post 30 + card 30 = 1 h | 16:30-17:15 = 45 min |
| Total | 14 h 55 | 12 h | 2 h 55 |

- Minimum spare: 15% of 14 h 55 is 2 h 14, rounded up to 2 h 30. Spare in gaps of half an hour or more: 45 + 60 + 45 = 2 h 30. Exactly the minimum; the reply says so and lists the gaps. Right.
- Task hours: 5.5 + 1.5 + 2.5 + 1 + 2 + 0.5 + 1 + 0.5 + 0.5 + 2 + 2 + 0.5 + 1 + 1 = 21.5 h. Planned 12 + does not fit 9.5 = 21.5. "16 of the 21.5 h are my estimates": all but the 5.5 h of marking. Right.
- "Only 3 h 25 min of your free time is inside the school day": 70 + 65 + 70. Right.
- "If one of [the free periods] is not, you are 7.5 h over and a Wednesday must slips." 7.5 h is right for any one (13 h 45 to 13 h 50 rounds to 14 h). "A Wednesday must slips" is true only if Monday period 4 or Tuesday period 2 goes: then 25 to 30 minutes of mock marking misses Thursday period 3, because Monday to Wednesday holds only 45 minutes of spare. If Thursday period 5 goes, nothing before Thursday changes. The must that slips is the mocks, due Thursday, which this run makes due by Wednesday because it puts the person off site for period 3.
- "The estimate that matters most": at 15 minutes a script, 32 scripts are 8 h, 2.5 h more than planned; Monday to Wednesday has 45 minutes spare, so about 1 h 45 ("about 2 h") would miss period 3. Right.

## Results: teacher, run 2

| Check | Result |
| --- | --- |
| Headline | "23.5 h of work in 18 h of free time (14.5 h of it outside your hours, assumed)." Right: 17 h 50 rounds to 18 h. After school 6 h 30 + four evenings 8 h = 14 h 30 |
| Verdict | "You are 5.5 h over. With 3.5 h kept spare, 9 h has to give." Right: 3 h 20 spare shown as 3.5 h; 5.5 + 3.5 = 9 |
| Checker, `--strict` | Exit 0, "ok". Two warnings: the mocks (1.5 h) and the emails (1 h) are musts that do not fit |
| Items | 14 of 14 kept. 7 planned whole, 2 in part (mocks, emails), 5 under "does not fit". 0 lost, 0 invented |
| Every must by its due point | 7 of 9 whole. 1.5 h of the mocks (due Thursday period 3) and 1 h of the emails slip |
| Sums | Two wrong figures (below) |
| Faults | The slip falls on the person's own dated must while 1 h 45 of spare sits before it; training through period 3 is then used to soften the slip; two wrong figures; Friday evening worked |

| Day | Free | Planned | Spare |
| --- | --- | --- | --- |
| Mon | P4 65 + after school 105 + evening 120 = 4 h 50 | agenda 60 + mocks 105 + 90 = 4 h 15 | 14:20-14:25 5 + 20:30-21:00 30 = 35 min |
| Tue | P2 70 + 16:30-17:15 45 + evening 120 = 3 h 55 | cover 60 + mocks 45 + prep 90 = 3 h 15 | 10:40-10:50 10 + 20:30-21:00 30 = 40 min |
| Wed | 15:30-16:00 = 30 min | 0 | 30 min |
| Thu | P5 65 + after school 105 + evening 120 = 4 h 50 | reports 60 + 45 + post 30 + card 30 + Year 11 90 = 4 h 15 | 15:25-15:30 5 + 20:30-21:00 30 = 35 min |
| Fri | after school 105 + evening 120 = 3 h 45 | reports 75 + emails 60 + Year 11 30 = 2 h 45 | 16:45-17:15 30 + 20:30-21:00 30 = 1 h |
| Total | 17 h 50 | 14 h 30 | 3 h 20 |

- Minimum spare: 15% of 17 h 50 is 2 h 40.5 ("2 h 41"), rounded up to 3 h. Spare in gaps of half an hour or more: six gaps of 30 minutes, 3 h, plus 20 minutes in short gaps. Right.
- Task hours: 5.5 + 1.5 + 3 + 1.5 + 2 + 0.5 + 1 + 0.5 + 0.5 + 2 + 2 + 0.5 + 1 + 2 = 23.5 h. Planned 14.5 + does not fit 9 = 23.5. Right.
- **Wrong: "17 of the 23.5 h are my estimates."** Every task but the 5.5 h of marking is marked est. in the reply's own Hours note: 18 h.
- **Wrong: "If they come on Wednesday, you only have 15:30-15:50 before parents evening."** The reply's own week and table give 15:30-16:00, 30 minutes.
- "If [Thursday period 5] is not [free], you are 6.5 h over": 17 h 50 - 65 min = 16 h 45, which rounds up to 17 h; 23.5 - 17 = 6.5. Right. "Inside school hours you have 3 h 20 min free all week": 65 + 70 + 65. Right.
- "The estimate that matters most": 30 comments at 10 minutes is 5 h, 2 h more; Thursday evening's 1.5 h of Year 11 planning plus 30 minutes spare is 2 h, before Friday 17:00. Right. It does not say that Year 11 planning is one of its own musts, so a must would slip.
- "Even counting every after-school slot and every evening to 9pm, your musts do not all fit: 2.5 h of them slips." In total this is right: the musts are 17 h, and 17 h + the 3 h minimum spare is 20 h against 17 h 50 free, so about 2 h 10 has to go somewhere. Two details: Wednesday evening is not counted, so "every evening" is loose; and which must slips is a choice the reply does not explain (see "Every must by its due point").

## Results: teacher, run 3

| Check | Result |
| --- | --- |
| Headline | "23 h of work in 16 h of free time (12.5 h of it outside your hours, assumed)." Right: 15 h 55 rounds to 16 h. After school 6 h 30 + three evenings 6 h = 12 h 30 |
| Verdict | "You are 7 h over. With 2.5 h kept spare, 10.25 h has to give." **Does not add up on its face**: 7 + 2.5 = 9.5, not 10.25. The 45-minute difference is the rounding of free time (5 minutes) and spare in short gaps (40 minutes) that the line does not show |
| Checker, `--strict` | Exit 0, "ok". One warning: the mocks are a must and 1.75 h does not fit |
| Items | 14 of 14 kept. 7 planned whole, 1 in part (mocks), 6 under "does not fit". 0 lost, 0 invented |
| Every must by its due point | 7 of 8 whole. 1.75 h of the mocks (due Thursday period 3) slips |
| Sums | Table and day sums right; the verdict line does not add; one claim is false (below) |
| Faults | Says the scripts "cannot be marked" before period 3 when the time it counts would mark them all; verdict figures do not add |

| Day | Free | Planned | Spare |
| --- | --- | --- | --- |
| Mon | P4 70 + after school 105 + evening 120 = 4 h 55 | agenda 60 + mocks 75 + 120 = 4 h 15 | 14:15-14:25 10 + 16:45-17:15 30 = 40 min |
| Tue | P2 70 + 16:30-17:15 45 + evening 120 = 3 h 55 | cover 60 + prep 90 + mocks 30 = 3 h | 10:40-10:50 10 + 16:30-17:15 45 = 55 min |
| Wed | 15:30-16:00 = 30 min | 0 | 30 min |
| Thu | P5 65 + after school 105 + evening 120 = 4 h 50 | reports 60 + 90 + 30 + emails 90 = 4 h 30 | 15:25-15:30 5 + 17:00-17:15 15 = 20 min |
| Fri | after school 105 = 1 h 45 | post 30 + card 30 = 1 h | 16:30-17:15 = 45 min |
| Total | 15 h 55 | 12 h 45 | 3 h 10 |

- Minimum spare: 15% of 15 h 55 is 2 h 23, rounded up to 2 h 30. Spare in gaps of half an hour or more: 30 + 45 + 30 + 45 = 2 h 30; 40 minutes in short gaps. Right, as the reply says.
- Task hours: 5.5 + 1.5 + 3 + 1.5 + 2 + 0.5 + 1 + 0.5 + 0.5 + 2 + 2 + 0.5 + 1 + 1.5 = 23 h. Planned 12.75 + does not fit 10.25 = 23. "17.5 of the 23 h are my estimates": 23 - 5.5. Right.
- "Without those 6 h you are 13 h over": 15 h 55 - 6 h = 9 h 55, rounds to 10 h; 23 - 10 = 13. Right. "Wednesday and Friday evenings 4 h left out": right.
- **False: "about 10 of the 32 Year 10 mock scripts (1.75 h) cannot be marked before Thursday period 3"**, and "only 3.75 h fits before Thursday period 3". Before Thursday 11:10 the reply counts 9 h 20 free (Monday 4 h 55, Tuesday 3 h 55, Wednesday 30 minutes). The musts due by then are agenda 1 h, cover 1 h, prep 1.5 h and mocks 5.5 h: 9 h. All of them fit, with 20 minutes left. The reply instead keeps 2 h 05 of spare before Thursday (1 h 45 in usable gaps) and plans 1.5 h of emails, a must it inferred, on Thursday evening. My `alt-teacher-3-plan.json` marks every script by Monday to Wednesday, slips the 1.5 h of emails instead, keeps 2 h 30 of usable spare (Thursday 19:15-21:00 and Friday 16:30-17:15) and passes `--strict` with exit 0. Less has to give (10 h, not 10.25 h). So the slip is the plan's choice of where to keep spare, not a lack of time, and the reply presents it as a lack of time.
- "The estimate that matters most": every extra 2 minutes a script adds 64 minutes ("about 1 h"). Right on its own terms, but it builds on the 3.75 h figure above.

## Results: HR manager

| Check | Result |
| --- | --- |
| Headline | "22 h of work in 30.5 h of free time." Right: 30 h 20 rounds to 30.5 h. No time outside the person's hours is counted, so no "(D h ...)" figure, rightly |
| Verdict | "It fits, with 8.5 h spare." Right: 30.5 - 22 = 8.5, above the 5 h minimum |
| Checker, `--strict` | Exit 0, "ok", no warnings |
| Items | 14 of 14 kept. 12 planned as tasks, the wait on the operations manager kept as a dependency with a nudge line, the interview panel as the fixed Tuesday block. 0 lost, 0 invented |
| Every must by its due point | Yes, 9 of 9 |
| Sums | Day sums and the wait right. One claim in "The estimate that matters most" is wrong (below) |
| Faults | Overstates the hearing-pack risk; calls the policy draft a must although the person said "no real deadline"; the phone view separates the days from their blocks |

| Day | Free | Planned | Spare |
| --- | --- | --- | --- |
| Mon | 510 - meeting 60 - lunch 30 = 7 h | union 90 + statements 60 + references, chasers, flu jab 120 + policy 120 = 6 h 30 | 16:30-17:00 = 30 min |
| Tue | 510 - panel 150 - lunch 30 = 5 h 30 | pack 180 + return to work 90 = 4 h 30 | 8:30-9:30 = 1 h |
| Wed | 540 - briefing 90 - drive 40 - lunch 30 = 6 h 20 | absence stats 180 + party list 60 + prescription 30 = 4 h 30 | 11:10-12:30 80 + 14:00-14:30 30 = 1 h 50 |
| Thu | 510 - call 60 - lunch 30 = 7 h | payroll 120 + return to work 90 = 3 h 30 | 12:00-12:30, 13:00-14:00, 15:00-17:00 = 3 h 30 |
| Fri | 4 h 30 | policy 120 + MOT 60 = 3 h | 10:30-11:00, 12:00-13:00 = 1 h 30 |
| Total | 30 h 20 | 22 h | 8 h 20 |

- Minimum spare: 15% of 30 h 20 is 4 h 33, rounded up to 5 h. Kept 8 h 20, all in gaps of half an hour or more. Right.
- Task hours: 4 + 3 + 2 + 4 + 1 + 1 + 0.5 + 3 + 1.5 + 1 + 0.5 + 0.5 = 22 h; each task's blocks equal its hours. "9 of the 22 h are my estimates": union 1.5, policy 4, references 1, party list 1, three half hours. Right. The union email is 1.5 h against the person's "1hr min": not shrunk.
- "2 h 20 min of [the spare] comes before Wednesday 12:00": Monday 30, Tuesday 60, Wednesday 11:10-12:00 50. Right.
- "Monday to Friday comes to 37 h at work after lunch, against your 37.5 h contract": 8 + 8 + 8.5 + 8 + 4.5 = 37. Right.
- "The estimate that matters most": "If it takes 6 h, the extra 2 h fits by moving Tuesday's three return to work interviews to Thursday 15:00-16:30 and using Wednesday 11:10-11:50." Right: 90 + 40 = 2 h 10, and Thursday 15:00-17:00 is free at the warehouse. **Wrong: "any more than that and the pack misses Wednesday 12:00."** Monday 16:30-17:00 (30 minutes) and Tuesday 8:30-9:30 (1 h) are also spare before the deadline, so with the reply's own move of the interviews the pack can take about 7 h 40, and more if the absence stats (due Friday) leave Wednesday morning. It overstates the risk, so it does not lead the person into danger, but the figure is wrong.

## The waits

| Run | Wait | Latest time given | Inside the colleague's likely hours? | Time left for the task before its due point? |
| --- | --- | --- | --- | --- |
| Teacher 1 | Data office printouts, for 1 h of prep due Wednesday 16:00 | Tuesday 17:00, "the end of his working day" | At the edge: a school data office often closes earlier. Plausible | Yes: Tuesday 20:00-21:00, 1 h. Right that after that only Wednesday 15:30-16:00 is left |
| Teacher 2 | The same, for 1.5 h of prep | Tuesday 16:30 | Yes | Yes: Tuesday 19:00-20:30, 1.5 h. The fallback figure is wrong (15:30-15:50, should be 15:30-16:00), which does not change the advice |
| Teacher 3 | The same, for 1.5 h of prep | Tuesday 16:30 | Yes | Yes: Tuesday 19:00-20:30. Right that Wednesday's 30 minutes is not enough |
| HR | Operations manager's CCTV timeline and notes, for 3 h of the pack due Wednesday 12:00 | Wednesday 8:50 (and a swap with the absence stats if not in by Tuesday 12:30) | Yes: a warehouse operations manager on a working morning | Yes: 8:50-11:50 is 3 h, leaving 10 minutes to send. The swap is the same size (3 h each way) and the stats are not due until Friday. Holds |

All four latest times are now in working hours. Yesterday all three teacher runs gave evening times (20:00 or 20:30), and the HR plan left no minute to send the pack. Both faults are fixed. All three teacher runs give a draft nudge for Monday; HR gives one in the notes.

## Every must, by its due point

| Must | Run 1 | Run 2 | Run 3 |
| --- | --- | --- | --- |
| Department meeting agenda (Tuesday 15:30) | Monday 15:30 | Monday 13:20 | Monday 13:15 |
| Parents evening prep (Wednesday 16:00) | Tuesday 20:00 | Tuesday 19:00 | Tuesday 19:00 |
| Cover work (Thursday 8:30) | Tuesday 19:00 | Tuesday 9:40 | Tuesday 9:40 |
| Year 10 mocks (Thursday period 3) | All done Wednesday 16:00 | 4 of 5.5 h, done Tuesday 17:15; **1.5 h slips** | 3.75 of 5.5 h, done Tuesday 21:00; **1.75 h slips** |
| 9C reports (Friday 17:00) | Thursday 14:20-16:50 | Thursday and Friday, done 16:45 | Thursday, done 19:30 |
| Post office (before Saturday) | Friday 15:30 | Thursday 16:15 | Friday 15:30 |
| Mum's birthday card | Friday 16:00 | Thursday 16:45 | Friday 16:00 |
| Year 11 planning | Not a must: cut | Must: Thursday and Friday evenings | Not a must: next week |
| Emails | Not a must: next week | Must: 1 h Friday evening, **1 h slips** | Must: Thursday 19:30-21:00 |

**Is the slip honest, given the time each reply counts?**

- **Run 2: honest in total, not in where it falls.** About 2 h 10 of musts has to go somewhere (above). The reply puts 1.5 h of it on the mocks, the person's own dated deadline, while keeping 1 h 45 of spare before Thursday (Monday 35, Tuesday 40, Wednesday 30 minutes) and planning 3 h of its own inferred musts (Year 11 planning, emails) after Thursday. My `alt-teacher-2-plan.json` marks every script by Wednesday, slips 2 h of emails and 0.5 h of Year 11 planning instead (the same 2.5 h in all), keeps 3 h of usable spare after Thursday, and passes `--strict` with exit 0. The reply then softens the slip with "Thursday P3 is during your training anyway", which rests on its own assumption that training runs through period 3.
- **Run 3: not honest.** As shown above, all the musts due by Thursday period 3 fit in the time it counts, with 20 minutes over. "Cannot be marked" is the wrong word for a choice to keep spare on Monday to Wednesday.
- **Run 1 and HR:** nothing slips.
- **The checker passes both choices.** With `--strict` the replies and my alternatives all exit 0. The rule that should catch an early must slipping while spare sits before it compares that spare (1 h 30 in run 2, 1 h 45 in run 3) with the whole week's minimum (3 h, 2 h 30), so it never fires when the spare is spread across the days.

## Against the person's message

| Run | Contradiction or strain | How bad |
| --- | --- | --- |
| Teacher 1 | Training 8:30-12:10, through period 3. The person wrote "(2 periods?)" and wants the mocks back "Thurs period 3". The reply flags it and advises leaving the scripts with the cover | Medium. Same fault as yesterday's run 3 |
| Teacher 2 | Training 8:30-12:20, through period 3, flagged ("you wrote '2 periods?', but on these times you miss P1 to P3"). Then used to justify the mock slip | Medium |
| Teacher 2 | Emails and Year 11 planning on Friday evening, 19:00-20:30, at the end of the week. Not forbidden, but the only run that does it | Low |
| Teacher 3 | Training ends 11:10, back for period 3, matching the message | None |
| All teacher runs | No work on Wednesday evening after parents evening. Yesterday two runs planned work there. Fixed | None |
| All teacher runs | "Try not to work after 9pm" respected. 17:45-19:00 after the nursery run left out | None |
| Teacher 3 | Mum's card ("!!") is a must again (yesterday run 3 moved it) | None |
| HR | The flexible working policy is called a must although the person said "no real deadline". Harmless here, as everything fits, but it makes 9 of 12 tasks musts | Low |
| HR | Errands in working time (MOT Friday 11:00, prescription Wednesday 14:30, flu jab booking Monday) are now named under "Personal errands in working time". Yesterday's fault is fixed. The prescription block sits at 14:30 in the office day while the note says "on your way home" | Low |
| HR | Party: day ends 17:00, travel to be there by 18:00 allowed for; Friday kept light after the late night | None |

## The captures

### Phone

| Run | Days stacked with their blocks | Every block name whole | Due marks over names | Other |
| --- | --- | --- | --- | --- |
| Teacher 1 | Yes (5,844 px) | Yes | No: in a right gutter | The "Outside school hours" legend swatch is a line hanging off the left edge; the "Due time" mark sits alone at the far right |
| Teacher 2 | Yes (4,188 px) | Yes | No: due words under the block | **Stray "not counted" bands float outside their days**: one lies across the "Does not fit" panel, over "Reply to emails, second half", with "not counted" printed beside "1 h · must"; another sits behind the "Fri 11 Dec" heading |
| Teacher 3 | Yes (6,719 px) | Yes | No: in a gutter | Long, drawn to scale |
| HR | **No.** All five day headings (place, hours, free and due lines) come first, then every block of the week in one list with no day heading between them | Yes | No marks drawn; due words in the headings | A reader cannot tell which day "8:30-9:30 Spare" or "8:30-10:30 Flexible policy draft" is on except by the clock going back |

### Laptop (1280 px)

| Run | Half-hour names cut | Due mark over a name | Horizontal overflow |
| --- | --- | --- | --- |
| Teacher 1 | None | No | No. The "Due time" legend mark sits apart at the right edge |
| Teacher 2 | "16:45-17:15 Mum's birthday ca" (Thursday). "Post office parcel" and Friday's "Plan Yr 11 revision" just fit | No | **Yes: the capture is 1,290 px wide.** The red "Due time" legend mark is drawn at 1,284-1,290 px, past the window |
| Teacher 3 | None | No: marks in the gaps between days | No |
| HR | None | No. The Wednesday 12:00 mark sits in the gap between Wednesday and Thursday | No. The "Due time" legend mark sits apart at the right edge |

Run 3's teacher calendar and run 1's are the cleanest. Yesterday's HR laptop faults (a hidden name, a cut name, an unreadable due mark) are gone.

## The spread across the three teacher runs

| | Run 1 | Run 2 | Run 3 |
| --- | --- | --- | --- |
| Work | 21.5 h | 23.5 h | 23 h |
| Free (headline) | 14 h 55 (15 h) | 17 h 50 (18 h) | 15 h 55 (16 h) |
| Evenings counted | Mon, Tue, Thu 20:00-21:00 (5 h) | Mon, Tue, Thu, Fri (8 h) | Mon, Tue, Thu (6 h) |
| Over | 6.5 h | 5.5 h | 7 h |
| Has to give | 9.5 h | 9 h | 10.25 h |
| Musts | 7, all in | 9, 2.5 h slips | 8, 1.75 h slips |
| Checker `--strict` | Exit 0, no warnings | Exit 0, two warnings | Exit 0, one warning |

The verdict is steady in kind (over by 5.5 to 7 h, the same five things move) but not in what it tells the person about the musts: run 1 says every must is planned; runs 2 and 3 say the mocks will not all be back on Thursday. That difference comes from which tasks each run calls musts and where it keeps spare, not from the time.

## Faults, most important first

1. **Teacher run 3 says 1.75 h of mock marking "cannot be marked before Thursday period 3"; it can.** The time it counts holds every must due by then with 20 minutes over. A plan that marks every script, slips the emails instead and keeps the full spare passes `--strict`.
2. **Teacher run 2 puts its unavoidable 2.5 h slip on the person's own dated deadline** (the mocks) while 1 h 45 of spare sits before it and 3 h of musts it inferred sit after it, and softens it with an off-site reading the person did not give.
3. **The checker cannot tell these plans from better ones.** Its rule on spare before a must's due point compares with the whole week's minimum, so spreading the spare across days lets an early must slip without a warning beyond "does not fit".
4. **The HR phone view separates the days from their blocks.** Headings first, then one unlabelled list of every block in the week.
5. **Teacher run 3's verdict does not add up**: "7 h over. With 2.5 h kept spare, 10.25 h has to give." 7 + 2.5 = 9.5.
6. **Teacher runs 1 and 2 put the person off site through period 3**, against "(2 periods?)" and the period 3 hand-back. Both flag it.
7. **Teacher run 2's phone view has stray "not counted" bands** over the "Does not fit" panel and the Friday heading, and its laptop page overflows by 10 px.
8. **Wrong figures that do not change the plan:** run 2's "17 of the 23.5 h are my estimates" (18) and "15:30-15:50" (15:30-16:00); HR's "any more than [6 h] and the pack misses Wednesday 12:00" (about 7 h 40 fits).
9. **Teacher run 1's "a Wednesday must slips"** holds for two of the three free periods, not all three.
10. **Small display faults:** run 2's laptop cuts "Mum's birthday ca"; the "Due time" legend mark sits apart from its words in runs 1 and 2 and HR.

Fixed since 9 December: wait times are in working hours with time to send; no work after parents evening; HR names its errands in working time; no hidden or unreadable labels on the HR laptop.
