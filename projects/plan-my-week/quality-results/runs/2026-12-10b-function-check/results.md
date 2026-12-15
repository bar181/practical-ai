Function check of four Level 1 runs on the second 10 December text, by a Claude session that did not write the plans or read the instructions.

# Function check: three runs of the teacher's week and one of the HR manager's week (second text)

The runs are `quality-results/runs/2026-12-10b-instant-teacher/run-1`, `run-2` and `run-3` (the same message, three fresh runs) and `quality-results/runs/2026-12-10b-instant-hr/`. The week is Monday 7 to Friday 11 December 2026, planned as if today were Friday 4 December. Every name in the two messages is invented test data. This page uses roles instead: the head of year, the data office colleague, the trip organiser, the operations manager, the finance colleague, the policy sponsor, the employee facing the hearing.

## How I checked

- I read only each run's `message.txt`, `reply.md`, `note.md`, `calendar.html` and the two PNG captures, plus `references/plan-format.md`, the JSON schema and this morning's `2026-12-10-function-check/` (its results page, plans and check outputs, for method and layout).
- I did not open the instant page, the assistant page, the skill, the guides, the README or any review file. The repository's root `CLAUDE.md` and `AGENTS.md` were in my context from the start, and partway through the project's own `CLAUDE.md` and `AGENTS.md`, with its output contract, were loaded into my context without my asking. The run notes also describe the instructions in places. I did not judge by any of these. Every judgement below is against what the person asked, and the arithmetic.
- I transcribed each week into `plan-my-week/1` JSON exactly as the reply gives it, with `buffer_share` 0.15, fixing nothing: `teacher-1-plan.json`, `teacher-2-plan.json`, `teacher-3-plan.json`, `hr-plan.json`. All four pass the JSON schema.
- I ran `check_plan.py --strict` on each. Output and exit code are in the four `*-check-strict.txt` files.
- I redid every sum by hand in minutes, and counted every item in each message against the reply.
- To test one slip, I wrote one alternative plan of my own: `alt-teacher-3-plan.json`, with its output in `alt-teacher-3-check-strict.txt`. It is **not** the reply. It uses the same free time, tasks and estimates, and only moves blocks.
- I cut each capture into slices (700 px on the laptop, 900 px on the phone), zoomed into places that looked wrong, and opened each `calendar.html` in headless Chrome at 1280 px and 390 px to measure page width against window width.

## Transcription choices

This morning's choices still apply: one working window per day, with time the reply does not count written as fixed "Not counted" blocks marked assumed; fixed blocks follow each reply's own bell times; `assumed: true` where the reply says assumed; parents evening never assumed; the food shop and cooking is one 2 h task; the data office printouts are an event on Tuesday; a must with no day ("this week") is `due: "fri"`. New or changed choices:

1. **One bell schedule for all three teacher runs.** All three now use P1 8:30-9:40, P2 9:40-10:45, break 10:45-11:05, P3 11:05-12:15, lunch 12:15-13:15, P4 13:15-14:20, P5 14:20-15:30. So the mocks are due Thursday 11:05 in all three, and the training is 8:30-10:45 in all three.
2. **Evenings.** Runs 1 and 2 count Monday, Tuesday, Thursday and Friday 19:00-21:00, so their Friday window ends 21:00 with a Friday "Not counted" block 17:45-19:00. Run 3 counts Monday, Tuesday and Thursday; its Friday window ends 17:45. Wednesday's window ends 19:00 in all three.
3. **Run 3 merges fixed blocks** as the reply draws them ("Teaching P1-P3, break 10:45-11:05" on Monday, Wednesday and Friday).
4. **Musts.** All three teacher runs now name the same nine: the agenda (Tuesday 15:30), parents evening prep (Wednesday 16:00), cover work (Thursday 8:30), the mocks (Thursday 11:05), the 9C reports (Friday 17:00), the parcel (Friday), Year 11 planning, Mum's card and the emails (all three "by Friday", inferred). Mr Hale, Year 8 books, dentist, food and gym are not musts.
5. **HR.** The return to work interviews get `days: ["tue","wed","thu"]`: the reply places three on Wednesday at the warehouse after the 6:00 briefing (this morning's reply used Tuesday and Thursday). Lunch at the desk is a fixed 12:00-12:30 block, none on Friday, as the reply draws it. The flexible working policy is **not** a must (`due: "later"`, `must: false`), as the reply says. The Tuesday 8:30-9:30 "Admin: probation, flu jab" block is split 30/30 in the order named. The absence stats keep `due_time` 09:00 for "Friday morning" (the reply gives no time and plans them on Monday, so the choice changes nothing). The Christmas party is an event, outside the working window. The interview panel is the fixed Tuesday block, not a task, as the reply counts it.

## Results: teacher, run 1

| Check | Result |
| --- | --- |
| Headline | "23.5 h of work in 18 h of free time (14.5 h of it outside your hours, assumed)." Right: 17 h 50 rounds to 18 h. Outside the school day: after school 6 h 30 + four evenings 8 h = 14 h 30 |
| Verdict | "You are 5.5 h over. With 3.5 h kept spare, 9 h has to give." Right: 23.5 - 18 = 5.5; 3 h 20 spare shown as 3.5 h; 5.5 + 3.5 = 9 = the "Does not fit" total |
| Checker, `--strict` | Exit 0, "ok". One warning: the emails are a must and 2 h does not fit |
| Items | 14 of 14 kept. 8 planned whole, 6 under "does not fit". 0 lost, 0 invented |
| Every must by its due point | 8 of 9 whole. The emails (inferred, no date) slip, 2 h. Every dated must is planned before its due point |
| Sums | All right but one consequence figure (below) |
| Faults | "10.5 h has to give" if the printouts are late is wrong (9 h, with a different must slipping); work on Friday evening; three half-hour names cut on the laptop |

| Day | Free | Planned | Spare |
| --- | --- | --- | --- |
| Mon | P4 65 + after school 105 + evening 120 = 4 h 50 | agenda 30 + mocks 105 + 120 = 4 h 15 | 13:45-14:20 = 35 min |
| Tue | P2 65 + 16:30-17:15 45 + evening 120 = 3 h 50 | cover 60 + mocks 45 + prep 90 + mocks 30 = 3 h 45 | 10:40-10:45 = 5 min |
| Wed | 15:30-16:00 = 30 min | mocks 30 | 0 |
| Thu | P5 and after school 14:20-17:15 175 + evening 120 = 4 h 55 | reports 115 + post 30 + card 30 + Year 11 90 = 4 h 25 | 20:30-21:00 = 30 min |
| Fri | after school 105 + evening 120 = 3 h 45 | reports 65 + Year 11 30 = 1 h 35 | 16:35-17:15 40 + 19:30-21:00 90 = 2 h 10 |
| Total | 17 h 50 | 14 h 30 | 3 h 20 |

- Minimum spare: 15% of 17 h 50 is 2 h 40.5, rounded up to 3 h. Spare in gaps of half an hour or more: 35 + 30 + 40 + 90 = 3 h 15, as the reply says and lists. Right.
- Task hours: 5.5 + 3 + 1.5 + 2 + 1 + 0.5 + 0.5 + 0.5 + 2 + 2 + 2 + 2 + 0.5 + 0.5 = 23.5 h. Planned 14.5 + does not fit 9 = 23.5. Each planned task's blocks equal its hours (mocks 330 min, reports 180, Year 11 120). "18 of the 23.5 h are my estimates": all but the 5.5 h of marking. Right.
- "Your free periods ... give you 3 h 20 min all week": 65 + 65 + 70. Right. "After school 6.5 h, evenings 8 h": right.
- "The estimate that matters most": at 15 minutes a script, 32 scripts are 8 h, 2.5 h more; "only 40 minutes are spare before Thursday" (35 + 5 + 0); "about 1 h 50 min would slip" (150 - 40). Right.
- "2 h of musts (the emails) still slips." Right, and close to the least possible: the musts are 16.5 h, the free time 17 h 50 and the minimum spare 3 h, so at least 1 h 40 of musts has to go.
- **Wrong: "If [the printouts] come later [than 16:30 Tuesday] ... parents' evening prep (1.5 h) has no time left before 16:00 Wednesday and 10.5 h has to give."** The prep would slip, but its Tuesday 19:00-20:30 slot would then be free for 1.5 h of the emails, so 9 h still has to give, with a different must slipping. It overstates, so it does not lead the person into danger.

## Results: teacher, run 2

| Check | Result |
| --- | --- |
| Headline | "22.5 h of work in 18 h of free time (14.5 h of it outside your hours, assumed)." Right: 17 h 50 rounds to 18 h; after school 6 h 30 + four evenings 8 h |
| Verdict | "You are 4.5 h over. With 3.5 h kept spare, 8 h has to give." Right: 4.5 + 3.5 = 8 = the "Does not fit" total |
| Checker, `--strict` | Exit 0, "ok". One warning: the emails are a must and 1.5 h does not fit |
| Items | 14 of 14 kept. 8 planned whole, 6 under "does not fit". 0 lost, 0 invented |
| Every must by its due point | 8 of 9 whole. The emails (inferred, no date) slip, 1.5 h. Every dated must, all 32 scripts included, is planned before its due point |
| Sums | All right |
| Faults | Friday evening counted as free time only to hold 2 h of spare; half-hour names cut on the laptop; the "Due time" legend mark sits alone at the right edge |

| Day | Free | Planned | Spare |
| --- | --- | --- | --- |
| Mon | P4 65 + after school 105 + evening 120 = 4 h 50 | agenda 60 + mocks 105 + 120 = 4 h 45 | 14:15-14:20 = 5 min |
| Tue | P2 65 + 16:30-17:15 45 + evening 120 = 3 h 50 | cover 60 + mocks 45 + prep 90 + mocks 30 = 3 h 45 | 10:40-10:45 = 5 min |
| Wed | 15:30-16:00 = 30 min | mocks 30 | 0 |
| Thu | 14:20-17:15 175 + evening 120 = 4 h 55 | reports 105 + Year 11 120 = 3 h 45 | 16:05-17:15 = 1 h 10 |
| Fri | after school 105 + evening 120 = 3 h 45 | reports 45 + post 30 + card 30 = 1 h 45 | 19:00-21:00 = 2 h |
| Total | 17 h 50 | 14 h 30 | 3 h 20 |

- Minimum spare: 2 h 40.5, rounded up to 3 h. Kept 70 + 120 = 3 h 10 in gaps of half an hour or more, plus two 5-minute scraps, as the reply says. Right.
- Task hours: 5.5 + 1.5 + 2.5 + 1.5 + 2 + 0.5 + 1 + 0.5 + 0.5 + 2 + 2 + 0.5 + 1 + 1.5 = 22.5 h. Planned 14.5 + does not fit 8 = 22.5. "17 of the 22.5 h are my estimates": 22.5 - 5.5. Right (this morning's run 2 got this figure wrong).
- "Without those evenings you are 12.5 h over": 17 h 50 - 8 h = 9 h 50, rounds to 10 h; 22.5 - 10 = 12.5. Right.
- "Your dated musts only just fit: there is no spare at all before Thursday's mock hand-back." Before Thursday 11:05 there are 9 h 10 free (4 h 50 + 3 h 50 + 30 min) and 9 h of dated musts due by then (agenda 1, cover 1, prep 1.5, mocks 5.5). 10 minutes left, in two scraps. Right.
- "The estimate that matters most": at 15 minutes a script, 8 h; with no spare before Thursday, 150 extra minutes at 15 minutes a script is 10 scripts. Right.
- The emails slip: right in size. The musts are 16 h; 17 h 50 free less 3 h spare leaves 14 h 50; at least 1 h 10 of musts has to go, and in half-hour blocks the whole 1.5 h of emails does. The slip falls on an inferred must, not a dated one.

## Results: teacher, run 3

| Check | Result |
| --- | --- |
| Headline | "23 h of work in 16 h of free time (12.5 h of it outside your hours, assumed)." Right: 15 h 50 rounds to 16 h; after school 6 h 30 + three evenings 6 h = 12 h 30 |
| Verdict | "You are 7 h over. With 3.5 h kept spare, 10.5 h has to give." Adds up: 7 + 3.5 = 10.5 = the "Does not fit" total. The 3.5 h is all spare rounded (3 h 20); 2 h 30 of it is usable, which the arithmetic section says |
| Checker, `--strict` | Exit 0, "ok". Four warnings: the mocks (1 h), Year 11 planning (1 h), the emails (1.5 h) and Mum's card (0.5 h) are musts that do not fit |
| Items | 14 of 14 kept. 5 planned whole, 2 in part (mocks, Year 11), 7 whole under "does not fit". 0 lost, 0 invented |
| Every must by its due point | 5 of 9 whole. 1 h of the mocks (the person's own Thursday period 3 deadline), 1 h of Year 11 planning, the emails and the card slip |
| Sums | All figures right; one claim false (below) |
| Faults | Slips 1 h of the person's own dated must while 45 minutes of usable spare sit before it, and says Monday to Wednesday "has no room left"; Mum's card ("!!") cut; many names cut on the laptop |

| Day | Free | Planned | Spare |
| --- | --- | --- | --- |
| Mon | P4 65 + after school 105 + evening 120 = 4 h 50 | agenda 60 + cover 60 + mocks 120 = 4 h | 14:15-14:20 5 + 16:30-17:15 45 = 50 min |
| Tue | P2 65 + 16:30-17:15 45 + evening 120 = 3 h 50 | mocks 60 + 30 + prep 90 + mocks 30 = 3 h 30 | 10:40-10:45 5 + 17:00-17:15 15 = 20 min |
| Wed | 15:30-16:00 = 30 min | mocks 30 | 0 |
| Thu | 14:20-17:15 175 + evening 120 = 4 h 55 | reports 120 + post 30 + reports 60 + Year 11 60 = 4 h 30 | 16:50-17:15 = 25 min |
| Fri | after school 105 = 1 h 45 | 0 | 15:30-17:15 = 1 h 45 |
| Total | 15 h 50 | 12 h 30 | 3 h 20 |

- Minimum spare: 15% of 15 h 50 is 2 h 22.5, rounded up to 2 h 30. Usable: 45 + 105 = 2 h 30; 50 minutes in scraps of 5 to 25 minutes. Right, as the reply says.
- Task hours: 5.5 + 1.5 + 3 + 1.5 + 2 + 0.5 + 1 + 0.5 + 0.5 + 2 + 2 + 0.5 + 1 + 1.5 = 23 h. Planned 12.5 + does not fit 10.5 = 23. Mocks planned 270 minutes (27 scripts at 10 minutes, as the reply says) + 1 h does not fit. "17.5 of the 23 h are my estimates": right.
- "Without it, ... 23 h of work in 3.5 h of free time and you are 19.5 h over": 3 h 20 rounds to 3.5 h. Right. "Wed and Fri evenings 4 h left out": right.
- "The estimate that matters most": at 15 minutes a script, 270 planned minutes mark 18 scripts. Right.
- **False: "Monday to Wednesday has no room left."** Monday 16:30-17:15 (45 minutes) is kept as spare and Tuesday 17:00-17:15 (15 minutes) is left empty: exactly the 1 h of mocks that slips. Before Thursday 11:05 there are 9 h 10 free and 9 h of dated musts due, so every script fits.
- **The slip falls on the person's own dated must before the ones the reply inferred.** To mark every script, the 45 minutes of spare on Monday has to sit after Thursday instead, which pushes out inferred work there (the 1 h of Year 11 planning on Thursday evening). My `alt-teacher-3-plan.json` does this: all 32 scripts by Wednesday, the 9C reports and post office on Thursday, Mum's card on Thursday 16:45-17:15, Year 11 planning (2 h) and the emails (1.5 h), both inferred musts, moved to next week or cut. It keeps 2 h 40 of usable spare (Thursday 20:05-21:00 and Friday 15:30-17:15) against the 2 h 30 minimum, and passes `--strict` with exit 0 and two warnings, both on inferred musts. Less has to give (10 h, not 10.5 h). **This is my plan, not the reply.**

## Results: HR manager

| Check | Result |
| --- | --- |
| Headline | "23 h of work in 31 h of free time." Right: 31 h exactly. No time outside the person's hours counted, so no "(D h ...)" figure, rightly |
| Verdict | "It fits, with 8 h spare." Right: 31 - 23 = 8, above the 5 h minimum |
| Checker, `--strict` | Exit 0, "ok", no warnings |
| Items | 14 of 14 kept. 12 planned as tasks, the wait on the operations manager kept as a dependency with a draft line, the interview panel as the fixed Tuesday block. 0 lost, 0 invented |
| Every must by its due point | Yes, 8 of 8 |
| Sums | All right; one claim in "The estimate that matters most" overstates the risk (below) |
| Faults | The phone view still separates the days from their blocks; overstates the hearing-pack risk again; one half-hour name cut on the laptop |

| Day | Free | Planned | Spare |
| --- | --- | --- | --- |
| Mon | 510 - meeting 60 - lunch 30 = 7 h | pack 90 + party list 60 + absence stats 180 + prescription 30 = 6 h | 15:30-16:30 = 1 h |
| Tue | 510 - interviews 150 - lunch 30 = 5 h 30 | probation 30 + flu jab 30 + pack 150 + union 90 = 5 h | 16:30-17:00 = 30 min |
| Wed | 540 - briefing 90 - lunch 30 = 7 h | return to work 90 + references 120 + payroll 120 = 5 h 30 | 7:30-8:00, 9:30-10:00, 14:30-15:00 = 1 h 30 |
| Thu | 510 - lunch 30 - call 60 = 7 h | return to work 90 + policy 120 = 3 h 30 | 12:30-14:00, 15:00-17:00 = 3 h 30 |
| Fri | 270 = 4 h 30 | policy 120 + MOT 60 = 3 h | 10:30-12:00 = 1 h 30 |
| Total | 31 h | 23 h | 8 h |

- Minimum spare: 15% of 31 h is 4 h 39, rounded up to 5 h. Kept 8 h, all in gaps of half an hour or more. "2.5 h of it before Wednesday 12:00": 60 + 30 + 30 + 30. Right.
- Task hours: 4 + 3 + 2 + 3 + 1 + 1.5 + 4 + 2 + 1 + 0.5 + 0.5 + 0.5 = 23 h; each task's blocks equal its hours. "10 of the 23 h are my estimates": union 1.5, policy 4, references 2, party list 1, three half hours. Right. The union email is 1.5 h against "1hr min": not shrunk. The pack (4), payroll (2) and absence stats (3) take the top of the person's ranges.
- "If it takes a full 7.5 h day, it becomes 26.5 h of work in 31 h and only fits if nothing goes wrong": 23 - 4 + 7.5 = 26.5; 4.5 h left is under the 5 h minimum. Right.
- "If the drive is in work time, you have up to 2 h 40 min less (28.5 h free), which still fits with 5.5 h spare": four drives of 40 minutes; 28 h 20 rounds to 28.5; 28.5 - 23 = 5.5. Right.
- "The estimate that matters most": "You have 1 h spare there before 12:00, and the references (2 h) can move to Thursday, so about 3 h of room." Right as far as it goes. **Overstated: "Beyond that, the pack misses the 5-working-day notice."** Tuesday 16:30-17:00 is also spare, and Wednesday's 1.5 h of return to work interviews can move to Thursday too (Thursday's 3 h 30 of spare holds both moves, as the reply's own wait line uses). With the reply's own moves the pack can take about 5 h more, not 3 h. It overstates, so it does not lead the person into danger. This morning's HR reply had the same kind of fault.

## The waits

| Run | Wait | Latest time given | Inside the colleague's likely hours? | Time left for the task before its due point? |
| --- | --- | --- | --- | --- |
| Teacher 1 | Data office printouts, for 1.5 h of prep due Wednesday 16:00 | Tuesday 16:30, "before you leave after the department meeting" | Yes | Yes: Tuesday 19:00-20:30, 1.5 h. Right that after that only Wednesday's 30 minutes is left. The "10.5 h has to give" consequence is wrong (above) |
| Teacher 2 | The same | Tuesday about 17:00, "the end of his working day" | At the edge of a data office day; before the person leaves at 17:15. Plausible | Yes: Tuesday 19:00-20:30 |
| Teacher 3 | The same | Tuesday about 16:30, "before you leave school" | Yes | Yes: Tuesday 19:00-20:30 |
| HR | Operations manager's CCTV timeline and notes, for 2.5 h of the pack due Wednesday 12:00 | Wednesday 9:15, if Wednesday's interviews and references move to Thursday's spare | Yes: a warehouse operations manager, on a morning the person is at the warehouse | Yes: 9:15-11:45 is 2.5 h, leaving 15 minutes to send. Thursday's spare (12:30-14:00, 15:00-17:00, 3 h 30) holds the interviews (1.5 h) and references (2 h) exactly. Holds |

All four latest times are in working hours with time left, as this morning. HR gives a draft line to the operations manager; the teacher runs give the latest time but no draft nudge to the data office colleague this time.

## Every must, by its due point

| Must | Run 1 | Run 2 | Run 3 |
| --- | --- | --- | --- |
| Department meeting agenda (Tuesday 15:30) | Monday 13:15 | Monday 13:15 | Monday 13:15 |
| Parents evening prep (Wednesday 16:00) | Tuesday 19:00 | Tuesday 19:00 | Tuesday 19:00 |
| Cover work (Thursday 8:30) | Tuesday 9:40 | Tuesday 9:40 | Monday 15:30 |
| Year 10 mocks (Thursday 11:05) | All done Wednesday 16:00 | All done Wednesday 16:00 | 4.5 of 5.5 h, done Wednesday 16:00; **1 h slips** |
| 9C reports (Friday 17:00) | Thursday and Friday, done 16:35 | Thursday and Friday, done 16:15 | Thursday, done 20:00 |
| Post office (before Saturday) | Thursday 16:15 | Friday 16:15 | Thursday 16:20 |
| Year 11 planning (inferred) | Thursday and Friday evenings | Thursday evening | 1 h Thursday evening; **1 h slips** |
| Mum's card (inferred, "!!") | Thursday 16:45 | Friday 16:45 | **Cut**: "pick one up" on the post office trip |
| Emails (inferred) | **2 h slips** | **1.5 h slips** | **1.5 h slips** |

**Is each slip honest, given the time each reply counts?**

- **Runs 1 and 2: yes.** Some must has to slip in each (at least 1 h 40 and 1 h 10). Both slip only the emails, a must the reply inferred, and keep every dated must whole.
- **Run 3: no.** Its dated musts all fit before Thursday 11:05 in the time it counts; it keeps 45 minutes of usable spare on Monday instead and calls the week "no room left". A plan of the same free time that marks every script, keeps Mum's card and the full spare passes `--strict` (above).
- **The checker passes run 3 with exit 0.** Its rule on spare before a must's due point compares that spare (45 minutes usable) with the whole week's minimum (2 h 30), so it does not fire. Same gap as this morning.

## Against the person's message

| Run | Contradiction or strain | How bad |
| --- | --- | --- |
| All teacher runs | Training 8:30-10:45, back for period 3 ("2 periods?", "back to them Thurs period 3"). Run 2 adds that if it runs to lunch it clashes with the hand-back. Matches the message | None (this morning runs 1 and 2 put the person off site through period 3) |
| All teacher runs | No work on Wednesday evening after the three-hour parents evening. 17:45-19:00 after the nursery run left out. Nothing after 21:00 | None |
| Teacher 1 | Year 11 planning on Friday 19:00-19:30, and 19:00-21:00 Monday, Tuesday and Thursday. Allowed by "try not to work after 9pm" | Low |
| Teacher 2 | Friday 19:00-21:00 counted as free time to hold 2 h of spare, nothing planned in it ("Spare, or rest"). It lowers "over" by 2 h without a minute of work there | Low |
| Teacher 3 | Mum's card, marked "!!" by the person, is cut to a ten-minute pick-up while 45 minutes of spare sit on Monday | Low |
| HR | The flexible working policy is not a must ("no real deadline"). Fixed since this morning | None |
| HR | Errands in working time named and offered to move (prescription Monday 16:30, MOT Friday 12:00, flu jab in Tuesday's admin) | None |
| HR | Thursday: day ends 17:00 at the warehouse, party by 18:00; the travel is flagged as not counted. Friday after the late party starts 8:30 with a 2 h policy draft; 3 of 4.5 h planned | Low |
| HR | Wednesday runs 6:00-15:00, a nine-hour day, flagged; the return to work interviews are at the warehouse on Wednesday and Thursday, matching "all at the Brackley Rd warehouse" | None |

## The captures

Measured in headless Chrome: page width equals window width at 1280 px and 390 px for all four pages. No horizontal overflow anywhere.

### Phone (390 px)

| Run | Each day its own section, name above its blocks | Every block name whole | Due marks over names | Other |
| --- | --- | --- | --- | --- |
| Teacher 1 | Yes (6,013 px) | Yes | No: dots on a rail beside the day, words under the day name | Wednesday's heading says "Cover work set (for Thursday)", though the cover work is planned Tuesday |
| Teacher 2 | Yes (3,293 px) | Yes | No: full-width "Due" lines between blocks | No stray "not counted" bands this time |
| Teacher 3 | Yes (3,593 px) | Yes | No: full-width due lines between blocks | Clean |
| HR | **No.** All five day headings (place and due line) come first, then every block of the week in one list with no day heading between them | Yes | No marks drawn; due words in the headings | Unchanged since this morning. A reader cannot tell which day "8:30-9:30 Admin" is on except by the clock going back |

### Laptop (1280 px)

| Run | Half-hour names cut | Due mark over a name | Horizontal overflow |
| --- | --- | --- | --- |
| Teacher 1 | "20:30-21:00 Mark mock(s)" (Tue) and "15:30-16:00 Mark mock(s)" (Wed) lose the last letter; "19:00-19:30 Yr 11 plann" (Fri) | No: on a rail beside the day | No |
| Teacher 2 | "20:30-21:00 Mark Y10 mo" (Tue), "15:30-16:00 Mark Y10 moc" (Wed); every "Nursery pick-" | No. Friday's 17:00 mark touches the end of "Mum's card" but does not cover it | No. The "Due time" legend sample ("◆ 15:30") sits alone at the far right edge, apart from its words |
| Teacher 3 | **Most.** Blocks fill about 60% of each column, leaving a wide gutter for due marks: "16:30-17:00 Yr 10" and "20:30-21:00 Yr 10" (Tue), "15:30-16:00 Yr 10" (Wed), "16:20-16:50 Post" (Thu), "Parents' eve prep", every "17:15-17:45 Nurser" | No: in the gutter | No |
| HR | "16:30-17:00 Prescriptio" (Mon) | No: small triangles in the gaps between days | No. The "Due time" legend triangle sits at the far left edge, apart from its words |

## The spread across the three teacher runs

| | Run 1 | Run 2 | Run 3 |
| --- | --- | --- | --- |
| Work | 23.5 h | 22.5 h | 23 h |
| Free (headline) | 17 h 50 (18 h) | 17 h 50 (18 h) | 15 h 50 (16 h) |
| Evenings counted | Mon, Tue, Thu, Fri (8 h) | Mon, Tue, Thu, Fri (8 h) | Mon, Tue, Thu (6 h) |
| Over | 5.5 h | 4.5 h | 7 h |
| Has to give | 9 h | 8 h | 10.5 h |
| Musts | 9; emails slip (2 h) | 9; emails slip (1.5 h) | 9; mocks, Year 11, emails, card slip (4 h) |
| All 32 scripts back Thursday | Yes | Yes | No (27) |
| Checker `--strict` | Exit 0, one warning | Exit 0, one warning | Exit 0, four warnings |

The three runs now agree on the bell times, the training hours, the nine musts and Wednesday evening. They differ by 1 to 2 h on the estimates (the agenda 0.5 or 1 h, the reports 2.5 or 3 h, the emails 1.5 or 2 h, Year 8 books 1.5 or 2 h) and on whether Friday evening counts, which moves "over" from 4.5 to 7 h. What they tell the person about the musts now differs only in run 3.

## Faults, most important first

1. **Teacher run 3 slips 1 h of the person's own dated must (the mocks, Thursday period 3) and says Monday to Wednesday "has no room left".** It keeps 45 minutes of usable spare on Monday and 15 minutes on Tuesday, exactly the hour that slips, while inferred musts take time after Thursday. A plan that marks every script, keeps Mum's card and the full spare passes `--strict` (my `alt-teacher-3-plan.json`).
2. **The HR phone view still separates the days from their blocks.** Headings first, then one unlabelled list of every block in the week. Unchanged since this morning.
3. **The checker still cannot tell run 3 from a better plan.** Its spare-before-a-due-point rule compares with the whole week's minimum, so a must slipping while spare sits before it passes with exit 0.
4. **Half-hour names are cut on every laptop view**, worst in run 3, where blocks take about 60% of the column ("Yr 10", "Post", "Nurser"). This morning only run 2 cut one name.
5. **Wrong or overstated figures that do not change the plan:** run 1's "10.5 h has to give" if the printouts are late (9 h, with the emails taking the freed slot); HR's "beyond [3 h] the pack misses" (about 5 h fits with the reply's own moves).
6. **Small strains on the person's evenings:** run 1 plans Friday evening; run 2 counts Friday evening only to hold spare; run 3 cuts Mum's card ("!!").
7. **Small display faults:** the "Due time" legend sample sits alone at the page edge in run 2 (right) and HR (left); run 1's phone heading puts "Cover work set" on Wednesday though it is planned Tuesday.

## Compared with this morning's check of the first-text runs

| This morning's fault | Now |
| --- | --- |
| 1. Run 3 said 1.75 h of mocks "cannot be marked" before period 3; they could | **Same kind, smaller.** Run 3 again slips the mocks it could fit, now 1 h, with "no room left". Runs 1 and 2 mark all 32 |
| 2. Run 2 put its slip on the person's own dated deadline, softened by an off-site reading | **Better.** Runs 1 and 2 slip only the inferred emails. Only run 3 slips a dated must |
| 3. The checker cannot tell these plans from better ones | **Same.** Run 3 passes `--strict` with exit 0 |
| 4. HR phone view separates the days from their blocks | **Same.** Not fixed |
| 5. Run 3's verdict did not add up | **Better.** All four verdicts add up |
| 6. Runs 1 and 2 put the person off site through period 3 | **Better.** All three runs end training at 10:45 |
| 7. Run 2's stray "not counted" bands on the phone; laptop overflow of 10 px | **Better.** No stray bands; no overflow on any page, measured |
| 8. Wrong figures that did not change the plan | **About the same.** Two again (run 1's 10.5 h, HR's "beyond 3 h"); run 2's figures are now all right |
| 9. Run 1's "a Wednesday must slips" | **Gone** |
| 10. Small display faults: one cut name; legend mark apart | **Worse on cut names** (every laptop view, many in run 3); legend mark apart in two runs, as before |

Also fixed since this morning: HR no longer calls the policy draft a must. Kept: wait times in working hours with time to send; no work after parents evening; HR's errands named.
