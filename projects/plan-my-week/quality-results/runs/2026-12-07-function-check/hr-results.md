Function check of the fourth week, 7 December 2026, by a Claude session that did not write the plan or read the instructions.

# Function check: the HR manager's week

The run is `quality-results/runs/2026-12-07-instant-hr/`. The week is Monday 7 to Friday 11 December 2026. All names in the message (people, a payroll bureau, a law firm, two sites) are invented test data. This page uses roles instead.

## How I checked

- I read only `message.txt`, `reply.md`, `calendar.html`, the two PNG captures, `note.md`, `references/plan-format.md` and the schema. I did not open the instant page, the skill, the assistant page, the guides, the README or any review file.
- The repository's root `CLAUDE.md` and `AGENTS.md` were in my context from the start. Partway through, the project's own `CLAUDE.md` and `AGENTS.md` were loaded too, including its output contract. I did not judge by any of them. Every judgement below is against what the person asked.
- I transcribed the week into `hr-plan.json` exactly as the reply gives it, with `buffer_share` 0.15, and fixed nothing. It also passes the JSON schema.
- I ran `check_plan.py --strict` on it. The output and exit code are in `hr-check-strict.txt`.
- I redid every sum by hand, then checked the 14 items, the hours, the wait on the operations manager and both captures. I cropped the tall phone capture into five slices and zoomed into the due marks.

## Transcription choices

1. Working hours: 8:30 to 17:00, Wednesday 6:00 to 15:00, Friday 8:30 to 13:00, as the reply's notes give them.
2. Fixed: the HR team meeting, the interview panel, the consultation briefing, the solicitor call, the Wednesday drive (marked assumed) and five lunches (marked assumed).
3. The Christmas party has a start (18:00) but no end ("till late"), and falls outside working hours. I wrote it as an event, not a fixed block.
4. The operations manager's notes are "a wait, 0 h" in the reply. A task needs hours above 0, so I wrote it as a Monday event.
5. The interview panel item is the fixed Tuesday 9:30 to 12:00 commitment ("fixed, 0 h"), so it is not a task.
6. The one 8:30 to 9:30 Tuesday "Admin: probation, flu jab" block holds two tasks of 0.5 h each. I split it in the order named: probation 8:30 to 9:00, flu jab 9:00 to 9:30.
7. The union email is 1.5 h, of which 0.5 h is an estimate. I marked the whole task `estimated: true`.
8. The hearing pack (4 h), payroll (2 h), absence stats (3 h), return to work interviews (3 h) and MOT (1 h) are the person's own figures or the top of their ranges, so `estimated: false`.
9. The flexible working draft is "not due this week", so `due: "later"`, not a must.
10. The return to work interviews take `days: ["tue","thu"]`, the two warehouse days the reply assumes.
11. Absence stats take `due_time: "12:00"`. Only the calendar gives that time ("12:00, assumed"). The reply's text says "Friday morning".
12. Musts are the eight the reply names: hearing pack, prescription, payroll, party list, absence stats, union email, references and return to work interviews.
13. A variant with the flexible draft `due: null`, no due time on the stats and no `days` also passes with exit 0. The result does not depend on these choices.

## Results

| Check | Result |
| --- | --- |
| Checker, `--strict` | Exit 0, "ok". No warnings |
| Tasks kept | 14 of 14 accounted for. 12 planned as tasks, the wait kept as a dependency, the panel kept as the fixed Tuesday block. 0 missing, 0 invented |
| Headline | "23 h of work in 27.5 h of free time." Correct by hand |
| Verdict | "It fits, with 4.5 h spare." Correct. 23 h equals 27.5 h less the 4.5 h minimum, so it fits exactly, and the reply says so |
| Sums by hand | All match. Free 6.5 + 5 + 5.5 + 6.5 + 4 = 27.5 h. Planned 6 + 4.5 + 4 + 6 + 2.5 = 23 h. Spare 0.5 + 0.5 + 1.5 + 0.5 + 1.5 = 4.5 h. Minimum 15% of 27.5 h = 4.125 h, so 4.5 h. Estimates 4 + 2 + 1 + 0.5 + 0.5 + 0.5 + 0.5 = 9 h, as stated. Every task's blocks add up to its hours |

### Sums by day

| Day | Window | Fixed and lunch | Free | Planned | Spare |
| --- | --- | --- | --- | --- | --- |
| Mon | 8.5 h | meeting 1, lunch 1 | 6.5 h | 1.5 + 1 + 2 + 1 + 0.5 = 6 h | 12:00 to 12:30 = 0.5 h |
| Tue | 8.5 h | panel 2.5, lunch 1 | 5 h | 1 + 2 + 1.5 = 4.5 h | 16:30 to 17:00 = 0.5 h |
| Wed | 9 h | briefing 1.5, drive 1, lunch 1 | 5.5 h | 1 + 2 + 1 = 4 h | 9:30 to 10:00 and 14:00 to 15:00 = 1.5 h |
| Thu | 8.5 h | call 1, lunch 1 | 6.5 h | 3 + 1.5 + 1.5 = 6 h | 16:30 to 17:00 = 0.5 h |
| Fri | 4.5 h | lunch 0.5 | 4 h | 2.5 h | 11:00 to 12:30 = 1.5 h |

### The 14 items

| Item | In the reply |
| --- | --- |
| Hearing pack | Kept, 4 h (top of 3 to 4 h): Mon 1 h, Tue 2 h, Wed 1 h, done 9:30 Wednesday |
| The wait on the operations manager | Kept as a dependency, assumed Monday, with a draft message |
| 6 return to work interviews | Kept, 3 h, at the warehouse Tuesday and Thursday |
| Payroll changes | Kept, 2 h (top of range), Wednesday 10:00 to 12:00, before the Thursday 15:00 deadline |
| Flexible working draft | Kept, 4 h est., Thursday and Friday, named as the first thing to move |
| Interview panel x2 | Merged with the fixed Tuesday 9:30 to 12:00, which is the same thing |
| Reference requests | Kept, 2 h est., a must (assumed) |
| Party dietary list and seating | Kept, 1 h est., Monday, "to arrange" with the finance colleague |
| Probation chases | Kept, 0.5 h est. Shares a calendar block with the flu jab |
| Absence stats | Kept, 3 h (top of range), Thursday |
| Union rep's email | Kept, 1.5 h (1 h minimum plus 0.5 h est.) |
| Car MOT | Kept, 1 h, Wednesday 13:00 |
| Prescription | Kept, 0.5 h est., Monday 16:30 |
| Flu jab booking | Kept, 0.5 h est., Tuesday |

### Hours and the wait

- It uses the hours given: 8:30 to 17:00, the Wednesday 6:00 start, the 15:00 Wednesday finish, the 13:00 Friday finish. The maybe extra Wednesday afternoon and the Sunday hour ("if I have to") are both left out, and both are named.
- Travel: the Wednesday drive from the warehouse to head office is a fixed, assumed hour. The Tuesday and Thursday commute is assumed to be outside working hours, and said so.
- The party: shown at 18:00, outside working hours, not counted. Correct.
- No estimate is cut. Every range is planned at its top.
- The task that waits on the operations manager: the dependent 3 h sit Tuesday 13:00 to 15:00 and Wednesday 8:30 to 9:30, after the assumed Monday arrival and 2.5 h before the Wednesday 12:00 deadline. The wait has figures: "as late as 8:30 on Wednesday", and "after about 9:00" the pack cannot be finished. Both are right by hand. 8:30 to 12:00 holds the 3 h with 0.5 h over, if payroll moves into the freed Tuesday slot.
- "This rests on" leads with the operations manager's notes. That is the assumption the person doubted themselves ("we'll see"), so it is the right one to lead with.

## Defects, most serious first

1. **Lunch goes against the person's words, with no reason given.** The person said "I eat at my desk". The reply keeps an hour a day anyway: "You eat at your desk, but I kept it off the plan anyway." That is 4.5 h of lunch, exactly the week's whole spare. A real reason exists (8:30 to 17:00 is 8.5 h a day against a 37.5 h contract, which implies an hour's break), but the reply never gives it. The lunch is named in "This rests on", third.
2. **Friday's assumed lunch shortens the given half day.** The person works 8:30 to 13:00. The reply puts lunch at 12:30 to 13:00, the last half hour before they leave, which nobody would take. It cuts Friday's free time from 4.5 h to 4 h.
3. **Personal errands sit in contracted time, and the person is not told.** The MOT (Wednesday 13:00 to 14:00), the prescription (Monday 16:30 to 17:00) and the flu jab booking go inside working hours. Wednesday after 15:00 and Friday afternoon are free and would suit them. Only the run note says this. The reply does not.
4. **The knock-on for a 5 h hearing pack does not add up as written.** "Payroll moves to Thursday morning", but Thursday morning is already full (absence stats 8:30 to 11:30, return to work 11:30 to 13:00). The reply does not say what moves out. The other half, "an hour of the flexible working draft goes to next week", is right.
5. **A confusing line under the week.** "Also this week, time not given: mum's prescription before Thursday, the absence stats due Friday morning, and the party dietary list." All three have times in the plan. The line reads as if they were unplanned.
6. **The union email is called a must with no basis.** The person gave no deadline. The notes list three inferred musts (references, return to work, dietary list) but not this one, and it is not marked "(assumed)".
7. **The calendar adds a due time the text does not give.** The Friday due mark says "Stats due am (12:00, assumed)". The reply says "Friday morning" and lists no 12:00 assumption.
8. **Clipped text on the laptop capture.** The Friday due mark's closing bracket is cut off at the edge of the day column: "(12:00, assumed" with the ")" half hidden. The phone capture shows it whole.
9. **"Start here" picks the union email over the hearing pack.** The hearing pack is the critical must and the person flagged its risk. The statement tidying does not need the notes and could start at 8:30. The reply does name the message to the operations manager as "one message to send today", which covers the most urgent step.

## The captures

- Legend: every swatch sits next to its words, on both. On the phone the legend wraps to three lines with each swatch kept with its label.
- Every block shows a start and an end time. The party shows "18:00-late", the person's own words.
- No name is cut to a letter. Short blocks (the half-hour spares, the prescription, Friday lunch) keep time and name.
- Due marks ("Pack due 12:00", "Payroll due 15:00", "Stats due") sit in a gutter to the right of each day, never over a name.
- Phone: no sideways scroll. The page is 390 px wide with even side gutters, and nothing runs off the right edge.
- One clipped piece of text, on the laptop only (defect 8).
