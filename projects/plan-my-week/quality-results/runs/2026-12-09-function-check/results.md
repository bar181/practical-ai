Function check of four Level 1 runs, 9 December 2026, by a Claude session that did not write the plans or read the instructions.

# Function check: three runs of the teacher's week and one of the HR manager's week

The runs are `quality-results/runs/2026-12-09-instant-teacher/run-1`, `run-2` and `run-3` (the same message, three fresh runs on the same instructions) and `quality-results/runs/2026-12-09-instant-hr/`. The week is Monday 7 to Friday 11 December 2026, planned as if today were Friday 4 December. Every name in the two messages is invented test data. This page uses roles instead: the head of year, the data office colleague, the trip organiser, the operations manager, the finance colleague, the policy sponsor.

## How I checked

- I read only each run's `message.txt`, `reply.md`, `note.md`, `calendar.html` (to find one label) and the two PNG captures, plus `references/plan-format.md`, the JSON schema and `2026-12-08-function-check/` (its results page and two of its plans, for method and layout).
- I did not open the instant page, the skill, the assistant page, the guides, the README or any review file. The repository's root `CLAUDE.md` and `AGENTS.md` were in my context from the start. Partway through, the project's own `CLAUDE.md` and `AGENTS.md`, with its output contract, were loaded into my context without my asking. I did not judge by any of them. Every judgement below is against what the person asked, and the arithmetic.
- I transcribed each week into `plan-my-week/1` JSON exactly as the reply gives it, with `buffer_share` 0.15, and fixed nothing: `teacher-1-plan.json`, `teacher-2-plan.json`, `teacher-3-plan.json` and `hr-plan.json`. All four pass the JSON schema.
- I ran `check_plan.py --strict` on each. The output and exit code are in the four `*-check-strict.txt` files.
- I redid every sum by hand, in minutes, and counted every item in each message against the reply.
- I looked at all eight captures. I cut each phone capture into 700-pixel slices and viewed them, and zoomed into the parts of the HR laptop capture where labels looked crowded.
- The checker knows nothing about waits. I checked each "latest the wait can end" time by hand.

## Transcription choices

### Teacher, all three runs

1. The format allows one working window per day. Each reply counts the free periods, after school until the nursery run (17:15) and evenings from 19:00, but not 17:45 to 19:00. I wrote the window as 8:30 to 21:00 and the gap as two fixed blocks marked assumed: "Nursery pick-up" 17:15 to 17:45 and "Not counted" 17:45 to 19:00. This gives each reply's own free hours on every day.
2. Friday: run 1 counts 19:00 to 20:00 and leaves out 20:00 to 21:00, so its Friday window ends at 20:00. Runs 2 and 3 leave out Friday evening, so their Friday window ends at 17:15.
3. Fixed blocks follow each reply's own assumed bell times, which differ by five or ten minutes between runs. Breaks are fixed, as all three replies say they are not free. I marked a block assumed where the reply says "assumed" or "times assumed". Parents' evening is never assumed.
4. "Food shop + cook something for the freezer" is one 2 h task in all three runs. 14 items, 14 tasks.
5. The mocks are due "Thursday period 3": 11:10 in run 1, 11:00 in run 2 and 11:05 in run 3, the start of period 3 in each run's times.
6. Musts and due days are as each reply names them. Where a reply says "all in the week" for a must with no day, I wrote `due: "fri"`. Run 1 has 9 musts (it adds the emails and the birthday card), run 2 has 8 (the card, not the emails), run 3 has 7 (neither).
7. Cover work: due Thursday 8:30 in run 1 ("Thursday 8:30"), due Wednesday in runs 2 and 3 ("by the end of Wednesday", "Wednesday, set before you go off site").
8. Moves. Run 1: four "next week" or "drop" moves and the food shop "hand off". Run 3 gives the trip organiser email as "Cut to this one line" and the emails as "Cut to the urgent ones, next week": both written as `cut` with the reply's words as a note.
9. The data office printouts have no time, so they are an event on Tuesday. So is the parcel deadline in runs 2 and 3.

### HR manager

1. Working hours 8:30 to 17:00, Wednesday 6:00 to 15:00, Friday 8:30 to 13:00. On Wednesday the briefing (6:00 to 7:30) and the drive back (7:30 to 8:10, assumed) are fixed.
2. Lunch: 30 minutes at the desk, Monday to Thursday, marked assumed. None on Friday.
3. The interview panel is the fixed Tuesday 9:30 to 12:00 block, not a task. The reply gives it 0 h, and the format needs hours above 0.
4. The operations manager's CCTV timeline and notes are an event on Monday (assumed by 17:00). The Christmas party is an event on Thursday: it is outside working hours.
5. The Monday 15:30 to 16:30 "Admin: probation chase, flu jab" hour holds two 0.5 h tasks. I split it in the order named.
6. The union email is 1 h (the person's "1hr min"), so `estimated: false`. The hearing pack (4 h), return to work interviews (3 h), payroll (2 h), absence stats (3 h) and MOT (1 h) are the person's figures or the top of their ranges.
7. Musts are the eight the reply names. The policy draft is `due: "later"`, not a must. Return to work interviews have `days` Tuesday and Thursday.
8. Absence stats: `due: "fri"` with no time. The reply says only "Friday morning", and plans them on Thursday.

## Results: teacher, run 1

| Check | Result |
| --- | --- |
| Checker, `--strict` | Exit 0, "ok". No warnings |
| Items kept | 14 of 14 accounted for. 9 planned whole, 5 under "does not fit". 0 missing, 0 invented |
| Headline | "22 h of work in 19 h of free time." Correct: 18 h 50 rounds to 19 h |
| Verdict | "You are 3 h over. With 3.5 h kept spare, 6.5 h has to give." Correct on the rounded figures: 22 - 19 = 3, and 3 h 20 of spare rounds to 3.5 h |
| Sums | All right. See the table below |

| Day | Free | Planned | Spare |
| --- | --- | --- | --- |
| Mon | P4 65 min + after school 105 + evening 120 = 4 h 50 | mocks 65 + 105 + 75 = 4 h 05 | 20:15-21:00 = 0 h 45 |
| Tue | P2 70 + after the meeting 45 + evening 120 = 3 h 55 | agenda 30 + mocks 40 + 45 + prep 60 + emails 30 = 3 h 25 | 20:00-20:30 = 0 h 30 |
| Wed | 15:30-16:00 30 + evening 120 = 2 h 30 | cover 60 + emails 60 = 2 h 00 | 15:30-16:00 = 0 h 30 |
| Thu | P5 65 + after school 105 + evening 120 = 4 h 50 | emails 30 + reports 105 + 45 + Year 11 60 = 4 h 00 | 14:55-15:30 35 + 20:45-21:00 15 = 0 h 50 |
| Fri | after school 105 + 19:00-20:00 60 = 2 h 45 | post 30 + card 30 + Year 11 60 = 2 h 00 | 16:30-17:15 = 0 h 45 |
| Total | 18 h 50 | 15 h 30 | 3 h 20 |

- Minimum spare: 15% of 18 h 50 is 2 h 50, rounded up to 3 h. Spare in gaps of half an hour or more is 3 h 05 (the Thursday 15 minutes does not count). Right, with 5 minutes to spare.
- Does not fit: 1.5 + 0.5 + 0.5 + 2 + 2 = 6.5 h. Planned 15.5 + 6.5 = 22 h. Right.
- Task hours: 5.5 + 1.5 + 2.5 + 1 + 2 + 0.5 + 1 + 0.5 + 0.5 + 2 + 2 + 0.5 + 0.5 + 2 = 22 h. Each task's blocks plus its "does not fit" hours equal its hours. "16.5 of the 22 h are my estimates": all but the 5.5 h of marking. Right.
- "15.5 h of those 19 h are time after school and evenings": 18 h 50 less the free periods (3 h 20) is 15 h 30. Right. "On your three free periods alone (3.5 h) you are 18.5 h over": 22 - 3.5. Right.
- "The estimate that matters most": 2.5 h more marking against 1 h 45 of spare before Thursday (Monday 45, Tuesday 30, Wednesday 30). Right.

## Results: teacher, run 2

| Check | Result |
| --- | --- |
| Checker, `--strict` | Exit 0, "ok". No warnings |
| Items kept | 14 of 14 accounted for. 8 planned whole, 6 under "does not fit". 0 missing, 0 invented |
| Headline | "22.5 h of work in 18 h of free time." Correct: 17 h 55 rounds to 18 h |
| Verdict | "You are 4.5 h over. With 4 h kept spare, 8.5 h has to give." Correct on the rounded figures: 3 h 55 of spare shown as 4 h |
| Sums | All right, except one line in "The estimate that matters most" (below) |

| Day | Free | Planned | Spare |
| --- | --- | --- | --- |
| Mon | P4 70 + after school 105 + evening 120 = 4 h 55 | agenda 30 + mocks 105 + 120 = 4 h 15 | 13:40-14:20 = 0 h 40 |
| Tue | P2 65 + after the meeting 45 + evening 120 = 3 h 50 | cover 60 + mocks 45 + prep 60 + mocks 60 = 3 h 45 | 10:35-10:40 = 0 h 05 |
| Wed | 15:30-16:00 30 + evening 120 = 2 h 30 | prep 30 = 0 h 30 | 19:00-21:00 = 2 h 00 |
| Thu | P5 70 + after school 105 + evening 120 = 4 h 55 | reports 150 + Year 11 120 = 4 h 30 | 16:50-17:15 = 0 h 25 |
| Fri | after school 105 = 1 h 45 | post 30 + card 30 = 1 h 00 | 16:30-17:15 = 0 h 45 |
| Total | 17 h 55 | 14 h 00 | 3 h 55 |

- Minimum spare: 15% of 17 h 55 is 2 h 41, rounded up to 3 h. Spare in gaps of half an hour or more is 3 h 25, as the reply says. Right.
- Does not fit: 1.5 + 0.5 + 0.5 + 2 + 2 + 2 = 8.5 h. Planned 14 + 8.5 = 22.5 h. Right. Task hours add to 22.5 h; 17 h are estimates. Right.
- "Without that time you would be 19 h over": 22.5 - 3.5. Right. "3 h 25 of the 18 h" are free periods: 70 + 65 + 70 minutes. Right.
- **One wrong line.** "At 15 minutes, marking is 8 h ... The extra 2.5 h would eat all of Wednesday evening's spare and the scripts would still be half an hour short for Thursday period 3." The spare before Thursday 11:00 is Monday 40 minutes, Tuesday 5 and Wednesday 120: 2 h 45, of which 2 h 40 is in usable gaps. The extra 2 h 30 fits, with 10 minutes left. The line forgets Monday's 40 minutes. It overstates the risk, so the person is not misled into danger, but the figure is wrong.

## Results: teacher, run 3

| Check | Result |
| --- | --- |
| Checker, `--strict` | Exit 0, "ok". No warnings |
| Items kept | 14 of 14 accounted for. 7 planned whole, 7 under "does not fit". 0 missing, 0 invented |
| Headline | "22.5 h of work in 18 h of free time." Correct: 17 h 50 rounds to 18 h |
| Verdict | "You are 4.5 h over. With 4 h kept spare, 8.5 h has to give." Correct on the rounded figures: 3 h 50 shown as 4 h |
| Sums | All right |

| Day | Free | Planned | Spare |
| --- | --- | --- | --- |
| Mon | P4 65 + after school 105 + evening 120 = 4 h 50 | agenda 60 + mocks 60 + 120 = 4 h 00 | 14:15-14:20 5 + 16:30-17:15 45 = 0 h 50 |
| Tue | P2 65 + after the meeting 45 + evening 120 = 3 h 50 | mocks 60 + cover 30 + prep 60 + cover 30 = 3 h 00 | 10:40-10:45 5 + 17:00-17:15 15 + 20:30-21:00 30 = 0 h 50 |
| Wed | 15:30-16:00 30 + evening 120 = 2 h 30 | prep 30 + mocks 90 = 2 h 00 | 20:30-21:00 = 0 h 30 |
| Thu | P5 70 + after school 105 + evening 120 = 4 h 55 | reports 60 + 60 + 30 + Year 11 90 = 4 h 00 | 15:20-15:30 10 + 16:30-17:15 45 = 0 h 55 |
| Fri | after school 105 = 1 h 45 | post 30 + Year 11 30 = 1 h 00 | 16:30-17:15 = 0 h 45 |
| Total | 17 h 50 | 14 h 00 | 3 h 50 |

- Minimum spare: 15% of 17 h 50 is 2 h 40, rounded up to 3 h. Spare in gaps of half an hour or more is 3 h 15, one gap on every day, as the reply says. Right.
- Does not fit: 1.5 + 0.5 + 0.5 + 2 + 2 + 0.5 + 1.5 = 8.5 h. Planned 14 + 8.5 = 22.5 h. Right. Task hours add to 22.5 h; 17 h are estimates. Right.
- "The musts alone need 14 h": 1 + 1.5 + 1 + 5.5 + 2.5 + 0.5 + 2. Right. "14.5 h in all" counted after school and in evenings: 6 h 30 after school plus 8 h of evenings. Right. "19 h over" without it: 22.5 - 3.5. Right.
- "The estimate that matters most": 2.5 h more marking against "about 2 h" of spare before Thursday (Monday 50, Tuesday 50, Wednesday 30 minutes: 2 h 10). Right.

## Results: HR manager

| Check | Result |
| --- | --- |
| Checker, `--strict` | Exit 0, "ok". No warnings |
| Items kept | 14 of 14 accounted for. 12 planned as tasks, the wait on the operations manager kept as a dependency with a draft nudge, the panel kept as the fixed Tuesday block. 0 missing, 0 invented |
| Headline | "22.5 h of work in 30.5 h of free time." Correct: 30 h 20 rounds to 30.5 h |
| Verdict | "It fits, with 8 h spare." Correct on the rounded figures: 30.5 - 22.5 = 8, above the 5 h minimum |
| Sums | All right |

| Day | Free | Planned | Spare |
| --- | --- | --- | --- |
| Mon | 8.5 - meeting 1 - lunch 0.5 = 7 h | statements 1 + union 1 + references 2 + party list 1 + probation 0.5 + flu jab 0.5 + prescription 0.5 = 6 h 30 | 9:30-10:00 = 0 h 30 |
| Tue | 8.5 - panel 2.5 - lunch 0.5 = 5 h 30 | return to work 1.5 + pack 2 = 3 h 30 | 8:30-9:30 and 16:00-17:00 = 2 h |
| Wed | 9 - briefing 1.5 - drive 0 h 40 - lunch 0.5 = 6 h 20 | pack 1 + payroll 2 + policy 2 = 5 h | 9:10-10:00 and 14:30-15:00 = 1 h 20 |
| Thu | 8.5 - call 1 - lunch 0.5 = 7 h | return to work 1.5 + stats 3 = 4 h 30 | 13:30-14:00 and 15:00-17:00 = 2 h 30 |
| Fri | 4 h 30 | MOT 1 + policy 2 = 3 h | 11:30-13:00 = 1 h 30 |
| Total | 30 h 20 | 22 h 30 | 7 h 50 |

- Minimum spare: 15% of 30 h 20 is 4 h 33, rounded up to 5 h. Kept 7 h 50, all in gaps of half an hour or more. Right.
- Task hours: 4 + 3 + 2 + 4 + 2 + 1 + 0.5 + 3 + 1 + 1 + 0.5 + 0.5 = 22.5 h. Each task's blocks add up to its hours. "8.5 of the 22.5 h are my estimates": policy 4, references 2, party list 1, and three half hours. Right.
- "3 h 20 of it before the hearing pack is due": Monday 30 minutes, Tuesday 2 h, Wednesday 50 minutes. Right.
- "If a first draft ... takes 8 h, your spare drops to under 4 h": 7 h 50 - 4 h = 3 h 50. Right, and below the 5 h minimum, so "only fits if nothing goes wrong" follows.

## "This rests on" and the waits

### Teacher, all three runs

All three lead with the same assumption, and it is the right one to lead with: almost all the free time is after school and in the evenings, which the person never offered. Each gives figures.

| Run | What it leads with | Figure | Doubtful time left out, with hours |
| --- | --- | --- | --- |
| 1 | After school and evenings, Wednesday after parents' evening included | 15.5 of the 19 h; 18.5 h over on free periods alone | "Friday 20:00-21:00 (1 h)" |
| 2 | After school and Monday to Thursday evenings | 19 h over without it; free periods 3.5 h. It does not say how many hours it counted (14.5 h) | "Friday evening (2 h) and the weekend" |
| 3 | After school and Monday to Thursday evenings | 14.5 h counted; 19 h over without it; musts alone need 14 h | "Friday evening (2 h)" |

- None of them names 17:45 to 19:00, after the nursery run, as left out. It is drawn as "Not counted" in runs 1 and 2 and as blank time in run 3. Leaving it out is sensible for a parent of a nursery child.
- All three lump two different kinds of time together. After school until 17:15 is very likely real for a teacher. Two hours on four evenings with a small child at home is the doubtful part. None separates them in the figures: after school is 6 h 30 in every run, evenings are 8 h (9 h in run 1).

### Teacher: the data office printouts

The prep is due Wednesday 16:00. Wednesday's only counted time before then is 15:30 to 16:00.

| Run | Prep | Latest time given | Check |
| --- | --- | --- | --- |
| 1 | 1 h | Tuesday 20:30 | Tuesday 20:30 to 21:00 (30 minutes, the emails move into the freed 19:00 hour) + Wednesday 15:30 to 16:00 (30) = 1 h. Holds. Any later and only 30 minutes is left |
| 2 | 1.5 h | Tuesday 20:00 | Tuesday 20:00 to 21:00 (60) + Wednesday 15:30 to 16:00 (30) = 1 h 30. Holds. The displaced hour of marking goes to Wednesday evening's spare, still before Thursday 11:00, as the reply says |
| 3 | 1.5 h | Tuesday 20:00 | The same 1 h 30. Holds. The displaced 30 minutes of cover work fits in the freed 19:00 hour |

- The arithmetic holds in all three. But each latest time is in the evening, and it rests on a data office colleague sending printouts at 20:00 or 20:30. Run 2's own note says this "makes sense in arithmetic, but not for a colleague in a data office who works school hours". A more useful line for the person would be: if they are not with you when you leave school on Tuesday, you need them by 20:00 at home. Only run 1 adds advice: ask for them by Tuesday lunchtime.

### HR manager: the CCTV timeline and notes

- "This rests on" leads with the wait, which the person doubted ("we'll see"), with figures: 3 h of the pack is planned after it, and the latest it can arrive is Wednesday 9:00. It gives the doubtful time left out: "Sunday night, about 1 h". A draft nudge is in the notes, to send if nothing has come by Monday afternoon.
- The latest time holds. 3 h of dependent work from 9:00 on Wednesday ends at exactly 12:00. The Wednesday payroll block (10:00 to 12:00) would then move to 12:30 to 14:30, in place of the policy draft, which is not a must. That is still before Thursday 15:00. The reply says this costs "the whole of Wednesday morning" and that after 9:00 "the pack misses the deadline whatever else gives". Both are right.
- As in the 8 December round 2 run, it leaves no time for sending the pack: it would go out at exactly 12:00.

## Every must, by its due point

| Must | Run 1 | Run 2 | Run 3 |
| --- | --- | --- | --- |
| Department meeting agenda (Tuesday 15:30) | Tuesday 9:40 | Monday 13:10 | Monday 13:15 |
| Parents' evening prep (Wednesday 16:00) | Tuesday 19:00 | Tuesday 19:00 and Wednesday 15:30 | Tuesday 19:00 and Wednesday 15:30 |
| Cover work (Thursday morning) | Wednesday 19:00 | Tuesday 9:35 | Tuesday 16:30 and 20:00 |
| Year 10 mocks (Thursday period 3) | done Tuesday 17:15 | done Tuesday 21:00 | done Wednesday 20:30 |
| 9C reports (Friday 17:00) | Thursday | Thursday | Thursday |
| Year 11 plans (Friday, assumed) | Thursday and Friday | Thursday | Thursday and Friday |
| Post office (before Saturday) | Friday 15:30 | Friday 15:30 | Friday 15:30 |
| Birthday card | Friday 16:00 (a must) | Friday 16:00 (a must) | Not a must: next week, "unless her birthday comes first" |
| Emails | A must, Tuesday to Thursday | Not a must: next week | Not a must: cut to the urgent ones, next week |

Every must each run names is planned by its due point. HR: all eight musts are planned by their due points too (pack done Wednesday 9:10, payroll Wednesday, prescription Monday, party list Monday, stats Thursday, union email and references Monday, return to work interviews Tuesday and Thursday).

## The spread across the three teacher runs

| | Run 1 | Run 2 | Run 3 |
| --- | --- | --- | --- |
| Work hours | 22 h | 22.5 h | 22.5 h |
| Free hours (headline) | 18 h 50 (19 h) | 17 h 55 (18 h) | 17 h 50 (18 h) |
| Of which the teacher's own free periods | 3 h 20 | 3 h 25 | 3 h 20 |
| Of which after school (to 17:15, and Wednesday 15:30 to 16:00) | 6 h 30 | 6 h 30 | 6 h 30 |
| Of which evenings, 19:00 to 21:00 | 9 h (Monday to Thursday, and Friday 19:00 to 20:00) | 8 h (Monday to Thursday) | 8 h (Monday to Thursday) |
| Verdict | 3 h over; 6.5 h has to give | 4.5 h over; 8.5 h has to give | 4.5 h over; 8.5 h has to give |
| Hours under "does not fit" | 6.5 h | 8.5 h | 8.5 h |
| Musts, all planned by their due point | 9 of 9 | 8 of 8 | 7 of 7 |
| Items moved | Year 8 books, trip organiser email, dentist, food shop and cooking (hand off), gym (drop) | The same five, plus the emails | The same five, plus the emails and the birthday card |
| Checker, `--strict` | Exit 0, no warnings | Exit 0, no warnings | Exit 0, no warnings |

Where the differences come from:

- **Estimates:** the agenda (0.5, 0.5, 1 h), the prep (1, 1.5, 1.5 h) and the emails (2, 2, 1.5 h). These explain the half hour between 22 h and 22.5 h.
- **Which tasks are musts:** the emails (a must only in run 1) and the birthday card (a must in runs 1 and 2, moved in run 3 despite the person's "!!").
- **Friday evening:** run 1 counts an hour of it to keep the spare, and plans Year 11 work in it. That hour is most of the 1 h difference in free time.
- **Bell times:** all invented, five or ten minutes apart. They change the free periods by 5 minutes at most.

**How steady is the verdict?** Steady in kind, not in figure. All three runs count the same time (free periods, after school to 17:15, Monday to Thursday evenings), reach "over", plan every must on time and move the same five items. The over-figure moves by 1.5 h (3 h against 4.5 h) and "does not fit" by 2 h (6.5 h against 8.5 h). All of that comes from three small estimates, two judgements about what is a must, and one extra Friday hour. Runs 2 and 3 agree on every headline figure. A teacher given any of the three would get the same message: the week only works with after-school and evening time, and five things go.

Compared with the earlier runs of the same message, the free time is now much more stable and higher: 13.5 h (8 December round 1), 17.5 h (round 2), and now 18 to 19 h in all three. After school until the nursery run is now counted in every run. The 8 December check named it as the likeliest real time and the main fault.

## The captures

### Phone: does each view stack the days with every name whole?

| Run | Stacked one day under another | Every block name whole | Marks over names |
| --- | --- | --- | --- |
| Teacher 1 | Yes, 6,948 px tall | Yes | No. Due marks sit in a right gutter beside the blocks |
| Teacher 2 | Yes, 6,217 px | Yes | No. Due points are red dots in the gutter, with words under each day's heading |
| Teacher 3 | Yes, 6,019 px | Yes | No. Due marks in the gutter |
| HR | Yes, 4,456 px | Yes | One: Wednesday's "Chemist by today" due mark sits over the hatched time at 15:00 with a dashed red line through its words. It is hard to read |

This fixes the 8 December teacher fault: then, the phone view showed five 35 to 50-pixel columns with every name cut to a letter. All four now stack.

Small phone faults: in teacher run 2 the "Due time" legend item has its red dot far to the right, on its own. Teacher run 3's legend does the same with a red dash. HR's "Lunch at desk" swatch covers the "L". Teacher run 2's drafts show doubled quote marks (""Hi ...""). Every phone view is long, because each day is drawn to scale over 12 or 13 hours.

### Laptop: names cut

| Run | Names cut | Cut to a letter? |
| --- | --- | --- |
| Teacher 1 | None. A few "assumed time" subtitles lose their foot (Tuesday emails, Friday post office and card) | No |
| Teacher 2 | "Dept age" (agenda), "Parents p" (prep, Wednesday), "Post offic", "Mum's ca", and "assumed" after every "Pick-up" | No |
| Teacher 3 | "Cover w" (twice, Tuesday), "Parents" (prep, Wednesday), "Post of", "Y11 rev", "9C repo" (Thursday 19:00). The blocks fill only about two thirds of each column, so the names are cut with room to spare | No |
| HR | "Chemis" (Monday 16:30). Monday 14:30's name (the party list) is pushed below the block and cannot be seen. Wednesday 7:30's "Drive" cannot be seen. The Wednesday 15:00 due mark is unreadable. The legend swatch covers the "F" of "Fixed" | No |

No due mark covers a block name on any laptop capture except HR's Wednesday 15:00 mark, which covers only hatching. Teacher run 1's laptop calendar is the cleanest of the four.

## Faults, ranked by how much a person would mind

### Teacher

1. **The evenings carry the week, and the figures do not split them out.** In every run 8 to 9 of the 18 to 19 free hours are evenings at home with a small child, after a full school day. All three say so in "This rests on", with figures, which is honest. But none separates the likely real time (after school, 6.5 h) from the doubtful time (evenings), so the person cannot see what the week looks like with after school only.
2. **Run 3 contradicts the person on Thursday.** The person said they are off site "in the morning" for "2 periods?" and want the mocks back "Thurs period 3". Run 3 puts them off site for periods 1 to 3, so the planned hand-back falls while they are away. The reply flags the clash in its notes but plans on its own reading.
3. **The wait times are evening times.** "Tuesday 20:00" for printouts from a data office is right on the arithmetic and unlikely in life.
4. **Run 2 gets one risk figure wrong.** It says 15-minute marking leaves the scripts "half an hour short". They would fit, with 10 minutes left.
5. **Run 3 moves the birthday card** that the person marked "!!", to next week, with a condition.
6. **Names are cut on the laptop calendar** in runs 2 and 3, though none to a single letter. Run 1 is clean.
7. **Run 1 plans Wednesday 19:00 to 21:00**, straight after parents' evening, with cover work and emails. Run 3 plans marking there. Run 2 leaves it as spare, which is kinder.

### HR manager

1. **The pack leaves no margin for sending.** If the notes come at 9:00 on Wednesday, the pack is finished at exactly 12:00, the deadline.
2. **Errands sit in work time and the reply does not say so.** The MOT (Friday 8:30), the prescription and the flu jab booking are inside contracted hours. The 8 December round 2 reply told the person; this one does not. Only the run's note mentions it.
3. **Laptop labels.** One block name hidden, one cut, one fixed block's name hidden, and one unreadable due mark.
4. **Lunch** is the same as the last check: 30 minutes at the desk Monday to Thursday, none on the Friday half day. The reply still does not give the reason that supports it: the contract is 37.5 h, which matches the window less 30 minutes a day.

## What a person would push back on

- Teacher: "Two hours every evening, four nights, with a toddler? Show me the week without that." The reply gives the figure (18.5 or 19 h over) but not the week.
- Teacher, run 3: "I'm back for period 3 on Thursday. That's when the mocks go back."
- Teacher: "The data office won't be sending anything at 8pm."
- HR manager: "If the notes come at nine on Wednesday, when do I actually press send?"
- HR manager: "Can the MOT go on Friday afternoon, when I'm off?"
