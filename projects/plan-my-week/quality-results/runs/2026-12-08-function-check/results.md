Function check of two Level 1 runs, 8 December 2026, by a Claude session that did not write the plans or read the instructions.

# Function check: the teacher's week and the HR manager's week

The runs are `quality-results/runs/2026-12-08-instant-teacher/` and `quality-results/runs/2026-12-08-instant-hr/`. The week is Monday 7 to Friday 11 December 2026, planned as if today were Friday 4 December. Every name in the two messages is invented test data. This page uses roles instead: the head of year, the data office colleague, the trip organiser, the operations manager, the finance colleague, the policy sponsor.

## How I checked

- I read only each run's `message.txt`, `reply.md`, `note.md`, `calendar.html` (for its layout rules) and the two PNG captures, plus `references/plan-format.md` and the JSON schema. For comparison I read the reply of `2026-12-04-instant-teacher/`, the reply of `2026-12-07-instant-hr/` and `2026-12-07-function-check/hr-results.md`.
- I did not open the instant page, the skill, the assistant page, the guides, the README or any review file. The repository's root `CLAUDE.md` and `AGENTS.md` were in my context from the start. Partway through, the project's own `CLAUDE.md` and `AGENTS.md`, with its output contract, were loaded into my context without my asking. I did not judge by any of them. Every judgement below is against what the person asked, and the arithmetic.
- I transcribed each week into `plan-my-week/1` JSON exactly as the reply gives it, with `buffer_share` 0.15, and fixed nothing: `teacher-plan.json` and `hr-plan.json`. Both pass the JSON schema.
- I ran `check_plan.py --strict` on each. The output and exit code are in `teacher-check-strict.txt` and `hr-check-strict.txt`.
- I redid every sum by hand, counted every item in each message against the reply, and looked at all four captures. I cut each phone capture into 700-pixel slices and zoomed them to twice the size.
- For the teacher, I also ran one variant (kept in my scratch space, not in this folder): the same plan with the after-school time counted as free. Its result is in the specific answers.

## Transcription choices

### Teacher

1. The format allows one working window per day. The reply counts school (8:30 to 15:30) and evenings (19:00 to 21:00) but not the time between. I wrote the window as 8:30 to 21:00 (Wednesday 8:30 to 19:00) and wrote the uncounted gaps as fixed blocks marked assumed: "After school, not counted" from 15:30 to 17:15 (Tuesday 16:30 to 17:15, after the department meeting) and "Not counted" from 17:45 to 19:00. On Wednesday, 15:30 to 16:00 is "Not counted", as the calendar shows it. This gives the reply's own free hours on every day.
2. Fixed blocks follow the reply's assumed bell times: teaching periods, break 10:30 to 11:00, lunch 13:00 to 14:00, Wednesday lunch duty, Thursday training 8:30 to 10:30 and "travel back, break" 10:30 to 11:00, nursery pick-up 17:15 to 17:45 (not Wednesday). All are marked assumed except the department meeting (15:30 to 16:30) and parents' evening (16:00 to 19:00), whose times the person gave or nearly gave.
3. "Food shop + cook something for the freezer" is one item in the message. The reply splits it into two tasks (1 h and 1.5 h). I kept the split: 14 items, 15 tasks.
4. The Friday 19:30 to 20:30 block is "Admin: emails, Mr Hale". The reply gives emails 1.5 h (0.5 h planned, 1 h does not fit) and the trip organiser email 0.5 h. I split the hour in the order named: emails 19:30 to 20:00, trip email 20:00 to 20:30.
5. The Y10 marking is 5.5 h, from the person's own 32 x 10 minutes, so `estimated: false`. Due Thursday 11:00, the start of period 3 in the reply's bell times. 2.5 h planned, 3 h under "does not fit".
6. Due times: agenda Tuesday 15:30, parents' evening prep Wednesday 16:00, cover work Thursday 8:30, reports Friday 17:00. Post office and the birthday card are due Friday.
7. Musts are the seven the reply names: mocks, reports, agenda, parents' evening prep, cover work, post office, birthday card.
8. The Y11 revision plan is "next week, before the first lesson", so `due: "later"`, not a must.
9. Moves: mocks, Y11 plan, Y8 books, cooking, emails and dentist "next week"; gym "drop"; food shop "hand off".
10. The data office printouts on Tuesday have no time, so they are an event.

### HR manager

1. Working hours: 8:30 to 17:00, Wednesday 6:00 to 15:00, Friday 8:30 to 13:00, as the reply gives them.
2. Fixed: the HR team meeting, the interview panel, the consultation briefing, the solicitor call, and a 30-minute desk lunch Monday to Thursday (marked assumed). No Friday lunch, as the reply says.
3. The Christmas party (18:00 till late) is outside working hours, so it is an event. So is the operations manager's CCTV timeline and notes, assumed on Monday. It is a wait, not a task.
4. The interview panel is the fixed Tuesday 9:30 to 12:00 block, not a task.
5. The Wednesday "Probation chase, flu jab" hour holds two 0.5 h tasks. I split it in the order named.
6. The union email is 1.5 h (the person's 1 h minimum plus 0.5 h est.), so `estimated: true`. The hearing pack (4 h), payroll (2 h), absence stats (3 h), return to work interviews (3 h) and MOT (1 h) are the person's figures or the top of their ranges, so `estimated: false`.
7. Musts are the nine the reply names, including the flexible working policy draft, which the reply calls a must (assumed) but which is "before Christmas", so `due: "later"`.
8. Absence stats: due Friday 8:30, from the reply's "needed at the start of Friday (assumed)".
9. Return to work interviews: `days` Tuesday, Wednesday and Thursday, the warehouse days in the reply.

## Results: teacher

| Check | Result |
| --- | --- |
| Checker, `--strict` | Exit 0, "ok". One warning: the Y10 marking is a must and 3 h of it does not fit |
| Items kept | 14 of 14 accounted for (15 tasks after the split). 7 planned whole, 1 partly planned (emails), 1 partly slipped (mocks), 6 under "does not fit". 0 missing, 0 invented |
| Headline | "23.5 h of work in 13.5 h of free time." Correct by hand on the reply's assumptions |
| Verdict | "You are 10 h over. With 2.5 h kept spare, 12.5 h has to give." Correct: 23.5 - 13.5 = 10, plus the 2.5 h minimum = 12.5 |
| Sums | All right. See the table below |

| Day | Free | Planned | Spare |
| --- | --- | --- | --- |
| Mon | P4 1 + 15:00-15:30 0.5 + evening 2 = 3.5 h | agenda 1 + mocks 2 = 3 h | 15:00-15:30 = 0.5 h |
| Tue | P2 1 + 15:00-15:30 0.5 + evening 2 = 3.5 h | cover 1 + prep 1.5 + mocks 0.5 = 3 h | 15:00-15:30 = 0.5 h |
| Wed | 15:00-15:30 = 0.5 h | 0 h | 0.5 h |
| Thu | P5 1 + 15:00-15:30 0.5 + evening 2 = 3.5 h | reports 1 + 2 = 3 h | 15:00-15:30 = 0.5 h |
| Fri | 15:00-15:30 0.5 + evening 2 = 2.5 h | post 0.5 + card 0.5 + emails 0.5 + trip email 0.5 = 2 h | 20:30-21:00 = 0.5 h |
| Total | 13.5 h | 11 h | 2.5 h |

- Minimum spare: 15% of 13.5 h is 2.03 h, rounded up to the half hour is 2.5 h. Kept 2.5 h, all in half-hour gaps. Right.
- Does not fit: 3 + 2 + 2 + 1.5 + 1.5 + 1 + 1 + 0.5 = 12.5 h. Planned 11 + 12.5 = 23.5 h of work. Right.
- Task hours: 1 + 1 + 1.5 + 5.5 + 3 + 0.5 + 0.5 + 0.5 + 1.5 + 1.5 + 2 + 0.5 + 1 + 1.5 + 2 = 23.5 h. Each task's blocks plus its "does not fit" hours equal its hours.
- "About 18 of the 23.5 h are my estimates": everything except the 5.5 h of marking. Right.
- "The last 17 of 32 scripts": 2.5 h planned is 15 scripts at 10 minutes; 17 left is 2 h 50, shown as 3 h. Right.
- The other figures in "This rests on" are right: without evenings, 5.5 h free and 18 h over; with after school counted, 6.5 h more (1.75 + 0.75 + 0.5 + 1.75 + 1.75) and 3.5 h over.

## Results: HR manager

| Check | Result |
| --- | --- |
| Checker, `--strict` | Exit 0, "ok". No warnings |
| Items kept | 14 of 14 accounted for. 12 planned as tasks, the wait on the operations manager kept as a dependency with a draft nudge, the panel kept as the fixed Tuesday block. 0 missing, 0 invented |
| Headline | "23 h of work in 31 h of free time." Correct by hand |
| Verdict | "It fits, with 8 h spare." Correct: 31 - 23 = 8, above the 5 h minimum |
| Sums | All right. See the table below |

| Day | Window | Fixed and lunch | Free | Planned | Spare |
| --- | --- | --- | --- | --- | --- |
| Mon | 8.5 h | meeting 1, lunch 0.5 | 7 h | 1.5 + 1.5 + 2 + 1 = 6 h | 16:00-17:00 = 1 h |
| Tue | 8.5 h | panel 2.5, lunch 0.5 | 5.5 h | 1 + 2.5 + 1.5 = 5 h | 16:30-17:00 = 0.5 h |
| Wed | 9 h | briefing 1.5, lunch 0.5 | 7 h | 1.5 + 2 + 1 + 0.5 = 5 h | 7:30-9:00 and 14:00-14:30 = 2 h |
| Thu | 8.5 h | call 1, lunch 0.5 | 7 h | 2 + 1.5 + 1.5 + 1 = 6 h | 16:00-17:00 = 1 h |
| Fri | 4.5 h | none | 4.5 h | 1 h | 8:30-12:00 = 3.5 h |
| Total | 39.5 h | 8.5 h | 31 h | 23 h | 8 h |

- Minimum spare: 15% of 31 h is 4.65 h, rounded up to 5 h. Kept 8 h. Right.
- Task hours: 4 + 3 + 2 + 4 + 2 + 1 + 0.5 + 3 + 1.5 + 1 + 0.5 + 0.5 = 23 h. Each task's blocks add up to its hours. Planned 23 + does not fit 0 = 23 h.
- "9 of the 23 h are my estimates": 4 + 2 + 1 + 0.5 + 0.5 + 0.5 + 0.5 = 9 h. Right.
- "At 7 h your spare drops to the 5 h minimum": 8 - 3 = 5. Right.
- A check the reply does not make: 39.5 h of window less 2 h of lunch is 37.5 h, exactly the person's contract.

## Specific answers

### Teacher: evening hours

- It counts 19:00 to 21:00 on Monday, Tuesday, Thursday and Friday: 8 h, which is 8 of the 13.5 free hours. It takes "Try not to work after 9pm" as two working hours that end at 21:00.
- It leaves out Wednesday evening, after parents' evening ends at 19:00, and says so in the notes.
- It leaves out 17:45 to 19:00 after the nursery pick-up without naming it in "This rests on". Leaving it out is reasonable for a parent of a nursery child, but the reply does not say so.
- It is open about all of this. "This rests on" leads with the evenings and gives the figures without them (5.5 h free, 18 h over).

### Teacher: after school before the nursery pick-up

- Not counted. 15:30 to 17:15 (Tuesday 16:30 to 17:15, Wednesday 15:30 to 16:00) is drawn as grey "Not counted" time: 6.5 h in all.
- The reply says so in "This rests on" and gives the result if counted: 3.5 h over. That figure is right.
- I believe this is the wrong reading, and it has a cost. "School 8:30-3:30" reads as the pupils' day. A teacher who must collect a child "by 5:45" usually works at school until then. The run's own note says "For a teacher this is probably the wrong call, and it nearly flips the verdict".
- My variant counts this time as free, with nothing else changed. The checker then fails it with `--strict` (exit 1). The Y10 marking slips while 4.5 h of usable spare comes before it is due, and every slipped task could have been planned.

### Teacher: the Y10 mock marking

- A must due Thursday period 3 (11:00 in the reply's bell times). 5.5 h: 2 h on Monday evening and 0.5 h on Tuesday at 20:30 are planned. The other 3 h (17 scripts) go under "does not fit", moved to next week, with a draft line to the class: "Your mocks will come back next lesson, not Thursday".
- The headline says so plainly: "Even your musts don't all fit".
- The arithmetic is right on its own assumptions. Before Thursday 11:00 there are 7.5 h free, 1.5 h kept spare, and 9 h of musts due by then (agenda 1, prep 1.5, cover 1, mocks 5.5).
- The slip comes from two choices: leaving out after school (3 h of it falls before Thursday 11:00, exactly the shortfall) and Wednesday evening (2 h).
- Compared with the 4 December run of the same message: that run counted 8:30 to 21:00 less school, lunch, meetings and the nursery run, including after school and Wednesday 19:00 to 21:00. It had 24.5 h free, planned all 5.5 h of marking before Thursday, and moved only cooking and gym (3 h). Its verdict was "It only fits if nothing goes wrong". The new run has 11 h less free time, moves 12.5 h, and slips a must. The new run is more honest about what it assumed. The earlier run gave the person a week they could keep.

### HR manager: lunch

- 30 minutes at the desk, Monday to Thursday, written as "Lunch" blocks and taken off free time (2 h in all). "Lunch at desk" in the calendar legend.
- No lunch on the Friday half day, which ends at 13:00. The reply says so.
- This fixes the 7 December run's two lunch faults. That run kept an hour a day (4.5 h, the whole spare) and put a Friday lunch in the last half hour before the person left.
- It still counts a break the person may not take ("Lunch I usually eat at my desk lol" can mean they work through). The reply does not give the reason that supports it: the contract is 37.5 h, which matches the window less 30 minutes a day.

### HR manager: the task waiting on the operations manager

- The hearing pack is split. 1.5 h of witness statements that do not need the notes go on Monday at 8:30, and "Start here" points there. The 2.5 h that need the notes go on Tuesday 12:30 to 15:00, after the notes are assumed on Monday. Wednesday 7:30 to 9:00 is kept spare before the 12:00 deadline, and the reply says to send the pack when Tuesday's block is done.
- "This rests on" leads with the wait, which the person doubted ("we'll see"). There is a draft nudge to the operations manager in the notes.
- The threshold is wrong. The reply says: "If they arrive Wednesday morning ... it still fits; if they arrive after 12:00 Wednesday, the pack misses the notice deadline". The 2.5 h of dependent work needs the notes by 9:30 on Wednesday to finish by 12:00. Notes that arrive at 10:30 on Wednesday morning miss the deadline too. The 7 December run had this right ("after about 9:00").
- Compared with 7 December: the split, the cushion and "Start here" are better. The nudge has moved from the top of the reply to the notes. The threshold has gone backwards.

## Faults, ranked by how much a person would mind

### Teacher

1. **A must slips that the person's real week would hold.** The Y10 marking misses its Thursday hand-back because after-school time is not counted. Counting it fits all the marking before Thursday, and the checker then rejects the slip. The person is handed a draft telling their class the mocks are late.
2. **The phone calendar does not stack the days.** It shows five columns about 35 pixels wide. Every block name is cut to one or two letters. The left time column is empty. The due labels ("agenda due 15:30", "prep due 16:00", "cover due 8:30", "reports due 17:00") sit over the blocks. There is no sideways scroll, but the week cannot be read on a phone. `calendar.html` places each column with an inline `grid-column`, so its narrow-screen rule cannot stack them. The run's note says it expected this and did not fix it.
3. **The post office is planned in the school day.** Friday 15:00 to 15:30 is before the 15:30 end of school in the reply's own bell times. The note admits the fallback ("between 15:30 and the nursery run") is time the plan does not count.
4. **The "Must do this week" days are mixed up.** Agenda "Tuesday" and prep "Wednesday" are deadlines; both are planned a day earlier. Cover work says "Wednesday", but it is planned on Tuesday and due Thursday 8:30.
5. **Names are clipped on the laptop calendar.** Every half-hour block loses its name: "Post" (office parcel), "Mum's" (birthday card), "Y10" (mocks), "Spare", "Break", "Pick-up", "Not" (counted).
6. **The trip organiser is emailed late.** The email goes out on Friday at 20:00, though the person is waiting on his list. The 4 December run sent it on Monday so the list had the week to arrive.
7. **A small overstatement.** "This rests on" says the evenings hold "all of the 9C reports"; 1 of the 3 h is in period 5.

### HR manager

1. **The deadline for the operations manager's notes is wrong by 2.5 hours.** Notes that arrive at 10:00 or 11:00 on Wednesday would miss the 12:00 notice deadline, but the reply says Wednesday morning still fits. The pack is a disciplinary notice under a 5-working-day rule.
2. **The policy draft is a must and also the first thing to move.** It is called a must (assumed) and drawn as "must (assumed)" in the calendar. Then "The estimate that matters most" says to move it to next week. It has no deadline this week.
3. **Personal errands sit in work time and the person is not told.** The MOT (Friday 12:00 to 13:00, drop off and wait), the prescription (Wednesday 14:30) and the flu jab booking are all inside contracted hours. Friday afternoon is free and would suit the MOT. Only the run's note mentions it.
4. **A small layout fault on the laptop calendar.** Wednesday's header line "Free 7 h · spare 2 h" is half hidden under the 6:00 briefing block. One or two subtitles ("to arrange", "admin") are cut at the foot of their blocks. The phone view stacks the days cleanly, with no sideways scroll and every swatch beside its words.
5. **The desk lunch is counted without the reason.** It is defensible and small, but the reply does not say why.

## What a person would push back on

- Teacher: "I'm in school until five most days. Why is that not work time?" and "I'm not telling my Year 10s their mocks are late." They would also ask how to leave school at 15:00 on Friday for the post office. On a phone they could not read the calendar at all.
- Teacher: the invented bell times. They are flagged, and the person is asked to swap in their own, but every school-day block hangs on them.
- HR manager: "If the notes come at 10 on Wednesday, can I still make it?" The reply says yes; the answer is no.
- HR manager: "Why is the policy a must? I said there is no real deadline." And "lunch at my desk means I work through it", though here the contract arithmetic is on the plan's side.
- HR manager: the MOT in the last hour of a half day booked as work time, when the afternoon is free.

## Round 2

The runs are `2026-12-08-instant-teacher/round-2/` and `2026-12-08-instant-hr/round-2/`: the same two messages, made after a text change I have not seen. I followed the same rules. I read only each run's `reply.md`, `note.md`, `calendar.html` and the two captures. I did the same steps: a JSON transcription with `buffer_share` 0.15 and nothing fixed (`teacher-round-2-plan.json`, `hr-round-2-plan.json`, both valid against the schema), `check_plan.py --strict` (`teacher-round-2-check-strict.txt`, `hr-round-2-check-strict.txt`), every sum by hand, every item counted, and the captures sliced and zoomed.

### Transcription choices, round 2

Teacher:

1. Same method as round 1. The window is 8:30 to 21:00 every day. Uncounted time is written as fixed blocks marked assumed: after school until the nursery run (Monday, Tuesday after the meeting, Thursday; Friday from 16:00), 17:45 to 19:00, Wednesday 15:30 to 16:00 and 19:00 to 19:30.
2. The new assumed timetable: P1 9:00, P2 10:00, P3 11:00, P4 12:00, lunch 13:00 to 14:00, P5 14:00 to 15:00, with no morning break. That leaves 8:30 to 9:00 and 15:00 to 15:30 free in school. Wednesday lunch is split into duty (13:00 to 13:30) and lunch (13:30 to 14:00). Thursday training is 8:30 to 11:00.
3. "Food shop + cook for the freezer" is one 2 h task this time, so there are 14 tasks for 14 items.
4. Musts are the eight the reply names. The reply now counts the emails as a must ("people waiting") and gives them no due day.
5. Cover work is due "by Wednesday (assumed)", so `due: "wed"`, as the reply gives it. The marking is due Thursday 11:00 (period 3 in this timetable).
6. Moves: the trip organiser email is "Ask" and gym is "Cut to one session, at the weekend" (`cut`, with the note).

HR manager:

1. Working hours 8:30 to 17:00, Wednesday 6:00 to 15:00 and Friday 8:30 to 13:00. On Wednesday the briefing (6:00 to 7:30) and "drive back, breakfast" (7:30 to 8:30, assumed) are fixed. This gives the reply's own Wednesday: 8:30 to 15:00 less lunch.
2. Lunch: 30 minutes at the desk, Monday to Thursday (Wednesday 12:00, Thursday 12:30), none on Friday.
3. The policy draft is no longer a must ("not due this week ... but it fits, so it is planned"), so `due: "later"`, `must: false`. Musts are the eight the reply names.
4. The Thursday 15:00 to 16:00 admin hour is split in the order named: probation chase, then flu jab.
5. Return to work interviews `days` Tuesday and Thursday, as the reply says ("three on Tuesday and three on Thursday"). The party list is due Thursday 18:00 and the absence stats Friday 8:30.

### Results: teacher, round 2

| Check | Result |
| --- | --- |
| Checker, `--strict` | Exit 0, "ok". No warnings |
| Items kept | 14 of 14 accounted for. 8 planned whole, 6 under "does not fit" (Y8 books, Y11 plan, the trip organiser email, dentist, food shop and cooking, gym). 0 missing, 0 invented |
| Headline | "23 h of work in 17.5 h of free time." Correct by hand on its assumptions |
| Verdict | "You are 5.5 h over. With 3 h kept spare, 8.5 h has to give." Correct: 23 - 17.5 = 5.5, plus the 3 h minimum = 8.5 |
| Sums | All right |

| Day | Free | Planned | Spare |
| --- | --- | --- | --- |
| Mon | 8:30-9:00 0.5 + P4 1 + 15:00-15:30 0.5 + evening 2 = 4 h | mocks 0.5 + agenda 1 + mocks 2 = 3.5 h | 15:00-15:30 = 0.5 h |
| Tue | 0.5 + P2 1 + 0.5 + evening 2 = 4 h | mocks 0.5 + cover 1 + prep 1.5 + mocks 0.5 = 3.5 h | 15:00-15:30 = 0.5 h |
| Wed | 0.5 + 0.5 + 19:30-21:00 1.5 = 2.5 h | mocks 0.5 + 1.5 = 2 h | 15:00-15:30 = 0.5 h |
| Thu | P5 1 + 15:00-15:30 0.5 + evening 2 = 3.5 h | reports 1.5 + 1.5 = 3 h | 20:30-21:00 = 0.5 h |
| Fri | 0.5 + 0.5 + 15:30-16:00 0.5 + evening 2 = 3.5 h | card 0.5 + post 0.5 + emails 1.5 = 2.5 h | 15:00-15:30 and 20:30-21:00 = 1 h |
| Total | 17.5 h | 14.5 h | 3 h |

- Minimum spare: 15% of 17.5 h is 2.63 h, rounded up to 3 h. Kept 3 h, all in half-hour gaps. Right.
- Does not fit: 1.5 + 2 + 0.5 + 0.5 + 2 + 2 = 8.5 h. Planned 14.5 + 8.5 = 23 h. Right.
- The work total is 23 h, not round 1's 23.5 h: food shop and cooking are 2 h together here, against 1 h + 1.5 h in round 1.
- Evenings are 2 + 2 + 1.5 + 2 + 2 = 9.5 h, as stated. "Without them you would be 15 h over": 23 - 8 = 15. Right. "17.5 of the 23 h are my estimates": everything but the 5.5 h of marking. Right.

### Results: HR manager, round 2

| Check | Result |
| --- | --- |
| Checker, `--strict` | Exit 0, "ok". No warnings |
| Items kept | 14 of 14 accounted for. 12 planned as tasks, the wait kept as a dependency with a draft nudge, the panel kept as the fixed Tuesday block ("I have not counted it twice"). 0 missing, 0 invented |
| Headline | "23 h of work in 30 h of free time." Correct by hand |
| Verdict | "It fits, with 7 h spare." Correct: 30 - 23 = 7, above the 4.5 h minimum |
| Sums | All right |

| Day | Free | Planned | Spare |
| --- | --- | --- | --- |
| Mon | 8.5 - meeting 1 - lunch 0.5 = 7 h | pack 1.5 + union 1.5 + references 2 + party list 1 = 6 h | 16:00-17:00 = 1 h |
| Tue | 8.5 - panel 2.5 - lunch 0.5 = 5.5 h | return to work 1.5 + pack 2.5 = 4 h | 8:30-9:30 and 16:30-17:00 = 1.5 h |
| Wed | 8:30-15:00 6.5 - lunch 0.5 = 6 h | stats 3 + payroll 2 + prescription 0.5 = 5.5 h | 11:30-12:00 = 0.5 h |
| Thu | 8.5 - call 1 - lunch 0.5 = 7 h | return to work 1.5 + policy 2.5 + admin 1 = 5 h | 13:00-14:00 and 16:00-17:00 = 2 h |
| Fri | 4.5 h | policy 1.5 + MOT 1 = 2.5 h | 10:00-12:00 = 2 h |
| Total | 30 h | 23 h | 7 h |

- Minimum spare: 15% of 30 h is exactly 4.5 h. Kept 7 h. Right.
- Each task's blocks add up to its hours: pack 1.5 + 2.5, return to work 1.5 + 1.5, policy 2.5 + 1.5, and the rest whole. 9 h are estimates, as stated.
- "If the drive comes out of those hours, free time drops to about 27.5 h": four 40-minute drives are 2 h 40, so 27.3 h, shown as about 27.5 h. At 27.5 h free the minimum is 4.5 h and the spare is exactly 4.5 h, so "only fits if nothing goes wrong" is right.
- "If it really takes 8 h ... 27 h of work in 30 h ... about 1.5 h of the draft moves": 30 - 4.5 = 25.5 h can be planned, so 1.5 h moves. Right.

### Specific answers, round 2

#### Teacher: is every must planned by its due point?

Yes. All eight musts are planned before their due points.

- Agenda: Monday 12:00, before Tuesday 15:30.
- Cover work: Tuesday 10:00, before Thursday 8:30.
- Parents' evening prep: Tuesday 19:00 to 20:30, before Wednesday 16:00, on the assumption that the printouts arrive by 19:00 Tuesday.
- Marking: all 5.5 h by Wednesday 21:00, before Thursday period 3.
- Reports: by Thursday 20:30, before Friday 17:00.
- Post office, birthday card and emails: Friday.

The fit before Thursday is exact. From Monday to Thursday 11:00 there are 10.5 h free and 1.5 h kept spare. That leaves 9 h for 9 h of musts (agenda 1, prep 1.5, cover 1, marking 5.5), with nothing over. Any estimate that runs long, or printouts that arrive late, breaks it. The reply says so under "The estimate that matters most": at 12 minutes a script the extra hour eats most of the Monday to Wednesday spare.

#### Teacher: which time does it count that round 1 did not, and is it real?

Round 2 counts 4 h more free time (17.5 h against 13.5 h):

| Added time | Hours | Days | Would a person really have it? |
| --- | --- | --- | --- |
| 8:30 to 9:00 before period 1 | 2 h | Mon, Tue, Wed, Fri | Doubtful. It comes only from a new invented timetable. In many schools this half hour holds registration, a staff briefing or form time. The new timetable also drops the morning break entirely |
| Wednesday 19:30 to 21:00 | 1.5 h | Wed | Allowed by "try not to work after 9pm", and the partner does Wednesday's pick-up. But it comes after a 10.5-hour day that ends with parents' evening. Real, but hard |
| Friday 15:30 to 16:00 | 0.5 h | Fri | Real. It is after school and before the nursery run. But it is counted only on Friday, for the post office. The same after-school time on Monday, Tuesday and Thursday is still left out |

- Still not counted: after school until the nursery run on Monday, Tuesday and Thursday (and Friday from 16:00). That is about 5.5 h, and for a teacher it is the most likely real time. Round 1 named this time in "This rests on" and said what it would change. Round 2 mentions it only in the notes, with no figure. My variant counts it with nothing else changed. Free time rises to 23.5 h, and the strict checker then fails the plan (exit 1), because tasks slip while 9 h of spare is left.

#### Teacher: how much of the difference comes from a different timetable?

- Half of the extra free time: 2 of the 4 h. Round 1 started period 1 at 8:30 and kept a 10:30 to 11:00 break out of free time. Round 2 starts period 1 at 9:00 and has no break, so that half hour moves to 8:30 and is counted. The school day is 7 h either way. Only the guess about where the free half hour falls has changed.
- It decides whether the must fits. 1.5 h of that time falls before Thursday (Monday, Tuesday, Wednesday mornings). Without it, 1.5 h of the marking would slip again. Without the Wednesday evening it would slip too. The must fits only because of both changes, and one of them rests on bell times the person never gave.
- The free periods ("Mon p4, Tues p2, Thurs p5 I think") are counted the same way in both rounds.

#### HR manager: does "This rests on" give the right latest time for the notes?

Yes. It says "If they arrive after 9:30 on Wednesday, the last 2.5 h of the hearing pack cannot be done by 12:00". Wednesday working time starts at 8:30 after the briefing and drive. 2.5 h of pack from 9:30 ends at exactly 12:00. That is right, with no margin for sending.

The notes add the knock-on: Wednesday morning's absence stats move to Thursday's spare. That holds. Notes at 9:30 leave 1 h of stats on Wednesday (8:30 to 9:30). Thursday's 2 h of spare takes the other 2 h. The spare is then 5 h, still above the 4.5 h minimum. The reply does not spell out the hour count, but the move works.

This fixes round 1's fault ("Wednesday morning ... still fits"). The calendar sidebar gives the same 9:30.

#### HR manager: is lunch still right?

Yes, the same as round 1. It is 30 minutes at the desk Monday to Thursday, and none on the Friday half day. It is labelled "Lunch at desk", and the reply says so in the notes. It still does not give the reason that supports it: the contract is 37.5 h. Round 2 changes Wednesday, not lunch. It assumes a drive back to head office from 7:30 to 8:30 and counts from 8:30. Round 1 kept 7:30 to 9:00 at the warehouse as spare. That costs 1 h, so 31 h becomes 30 h. The reply names this in "This rests on".

### The captures, round 2

Teacher:

- **Phone: still not stacked.** It is the same fault as round 1. Five columns of about 50 pixels each sit side by side. Every block name is cut to one or two letters. The due labels ("Agenda due", "Prep due 4pm", "Mocks back P3", "Reports due 5pm") lie across the blocks. There is no sideways scroll, but the week cannot be read on a phone.
- **Laptop:** better than round 1. The legend is shorter, each swatch sits next to its words, and most names are whole. Two half-hour blocks still lose their names: "8:30-9:00 Mum's" (birthday card) and "15:30-16:00 Post" (office parcel). Wednesday's 13:00 to 13:30 block reads "Lunch", not "Lunch duty". The "Mocks + cover done" mark sits below the grid, under Wednesday.

HR manager:

- **Phone: stacks the days.** One day per card, no sideways scroll, every name whole, and every swatch next to its words. Each day runs from 6:00 to 19:00 with hatched "Not working" time, so the page is long (5,781 pixels): Friday is mostly hatching.
- **Laptop:** clean. One block name is cut: Wednesday "14:30-15:00 Mum's" (prescription). The Thursday "Xmas list (assumed" due mark loses its closing bracket at the column edge.

### Faults in round 2, ranked

Teacher:

1. **The must fits on invented time.** All 5.5 h of marking now land before Thursday, but with zero slack. 1.5 h of the time that makes it fit comes from a new guess at the bell times. Meanwhile the likeliest real time, after school before the nursery run, is still not counted, and it has dropped out of "This rests on".
2. **The phone calendar is still unreadable.** It is unchanged from round 1.
3. **The trip organiser email is under "does not fit".** It is a 0.5 h estimate for what the reply itself calls a five-minute draft, and the person is waiting on the list it asks for. The reply offers the draft, so little is lost, but a spare half hour sits on Monday.
4. **Two half-hour block names are clipped on the laptop.**
5. **The hand-off message asks the partner only for the food shop.** The cooking moves to the partner too, without being asked for.

HR manager:

1. **Errands still sit in work time.** The MOT on Friday 12:00 to 13:00 and the others stay inside contracted hours. The reply now tells the person and gives the gain (2 h more spare), so this is a choice they can make, not a hidden one.
2. **The latest time for the notes leaves no margin for sending.** 9:30 is right for the hours, but the pack goes out at exactly 12:00.
3. **The phone page is long.** Every day shows 6:00 to 19:00, mostly hatched.
4. **One block name and one due mark are clipped on the laptop.**

### Round 1 against round 2

Teacher:

- Round 1 was honest but harsh. It counted 13.5 h, slipped 3 h of a must, and drafted a note to the class saying the mocks would be late. It named the after-school time it had left out.
- Round 2 plans every must on time and moves less (8.5 h against 12.5 h). It gets there by counting 4 h more. Half of that comes from a new invented timetable, and 1.5 h is the Wednesday evening after parents' evening. The likeliest real time is still left out and is now harder to find in the reply.
- Arithmetic and items are right in both. Both pass the strict checker.
- The phone calendar fails in both.
- Round 2 is the better plan to hand a teacher, but its fit is narrower than it looks.

HR manager:

- Round 2 fixes the one serious fault: the latest time for the notes is now right (9:30 Wednesday).
- It also fixes the policy draft (no longer a must) and tells the person that the errands sit in work time.
- Lunch is unchanged and still right.
- Free time falls from 31 h to 30 h because of a stated drive back on Wednesday.
- Arithmetic and items are right in both, and both pass the strict checker.
- The phone view stacked well in both.
- Round 2 is the better reply on every point I checked.
