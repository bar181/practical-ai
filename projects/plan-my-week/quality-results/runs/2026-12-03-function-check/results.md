Function check of the Level 1 replies of 3 December 2026, run on 3 December 2026 by a Claude session that did not build the tool or write the replies.

It checks two replies: `2026-12-03-instant-designer/` and `2026-12-03-instant-teacher/`. Both messages use invented data. For each I read `message.txt`, `reply.md`, `calendar.html`, `note.md` and both screenshots, plus the plan format, the checker, the Level 1 acceptance lines in `_build/site.json` and the output contract in `AGENTS.md`. I did not read `base/INSTANT.md` or `skills/plan-my-week/SKILL.md`. I opened round 2's `results.md` only at the end, for the last section.

Both runs were simulated: a fresh session played a chat app (see each `note.md`). No real chatbot fetched the link.

| File | What it is |
| --- | --- |
| `results.md` | This report |
| `designer-plan.json`, `teacher-plan.json` | Each reply transcribed into `plan-my-week/1`, without fixes |
| `designer-check.json`, `teacher-check.json` | `check_plan.py PLAN --json` |
| `designer-check-strict.txt`, `teacher-check-strict.txt` | `check_plan.py PLAN --strict`, standard output |

## Reply 1: designer

### Transcription choices

- Working hours 09:00 to 17:00, Friday 09:00 to 15:00, as Notes say. `buffer_share` 0.15.
- Fixed: the nursery run 08:45 to 09:15 every day (given). Lunch 12:00 to 13:00 Monday to Thursday, the pick-up 15:15 to 15:45 and the pitch 11:00 to 12:00 are `assumed: true`, as in the table and Notes. The Friday pick-up has no end in the reply; I used 15:45, the same length. The gym has no end; I used 19:00 to 20:00 (assumed). Both sit outside working hours and change no free hour.
- Events: Priya's brand files (Mon) and "Nell's nativity" (Thu), from the line under the table.
- Due days as the reply states them: menu `wed 12:00`, deck `fri 11:00`, newsletter `fri`, costume `thu`, tax `later`. Pitch thinking, invoices and the wedding quote are musts with no due day, because the reply gives none.
- The Wednesday "Admin: quote, invoices" block 13:00 to 15:00 is split 13:00 to 14:00 quote, 14:00 to 15:00 invoices. The reply gives each 1 h but not the order.
- The deck's 10 h is the person's, so `estimated: false`. Tidy files' move is `cut` (the reply's Move says "Cut to: run one backup").

### Check 1: the checker

| Run | Exit | Errors | Warnings |
| --- | --- | --- | --- |
| `--json` | 0 | none | none |
| `--strict` | 0 | none | none |

Checker summary: 29.5 h of tasks, 29.75 h free, 25 h planned, 4.75 h buffer (4.75 h usable), 4.5 h do not fit, minimum buffer 4.5 h.

Day by day it matches the reply's arithmetic table exactly: free 6.25, 6.25, 6.25, 6.25, 4.75; planned 5.5, 5, 5.5, 5.5, 3.5; spare 0.75, 1.25, 0.75, 0.75, 1.25.

### Check 2: the tasks against the message

The message has 12 items. All 12 are in the reply once. None is invented.

| # | The person's item | Where it went | Their day or time kept? |
| --- | --- | --- | --- |
| 1 | Harbourlight menu round 2, back Wed lunchtime | Planned 3 h est.: Mon 14:00-15:15, 15:45-17:00; Wed 10:30-11:00 after the call | Yes. "Lunchtime" taken as 12:00, marked assumed |
| 2 | Pennine deck, pitch Fri 11am Zoom, maybe 10 hrs, files from Priya Mon | Planned 10 h: Tue 9:15-12:00, 13:00-15:15; Wed 11:00-12:00, 15:00-17:00; Thu 9:15-11:15 | Yes. Starts the day after the files; done Thu 11:15 |
| 3 | Fernside newsletter, 3 versions, "this week" | Planned 4.5 h est.: Thu 13:00-15:15, 15:45-17:00; Fri 9:15-10:15 | Yes |
| 4 | Nov invoices, chase Fernside Oct | Planned Wed, 1 h est. inside the admin block | No deadline given. Must marked assumed |
| 5 | Fix portfolio site, case studies on mobile | Planned Fri 12:30-14:30, 2 h est. | No deadline given |
| 6 | Quarterly tax estimate, due the 15th | 0.5 h planned Fri 14:30; 1.5 h under Does not fit, next week Mon 14 Dec | "The 15th" taken as 15 December, marked assumed |
| 7 | Reply to the wedding stationery enquiry, quote | Planned Wed, 1 h est. inside the admin block | No deadline given. Must marked assumed |
| 8 | Book the car in for MOT | Does not fit, 0.5 h est., next week, with a draft | No deadline given |
| 9 | Nativity costume shopping, needs it Thurs | Planned Mon 13:00-14:00, 1 h est. | Yes, before Thursday |
| 10 | Renew software subscription before it lapses | Does not fit, 0.5 h est., next week, conditional swap | Lapse date unknown; the reply does not ask for it |
| 11 | Tidy files / backups | Does not fit, 2 h est., cut to one backup next week | No deadline given |
| 12 | Thinking time for the pitch concept | Planned Mon 9:15-11:15, 2 h est. | Before the deck. Must marked assumed |

Fixed commitments: kept as given are the nursery run 8:45 to 9:15 daily, pick-up 15:15 Mon, Tue, Thu and Fri, none on Wednesday (sister), gym Tue 19:00, the Harbourlight call Wed 10:00 for 30 minutes, Friday finished by 15:00, the pitch Fri 11:00, and no evening work (the "hour if desperate" is named as a backup, not planned).

Invented items: no task, deadline or meeting. Two small stretches:

- The line under the table says "Thursday, Nell's nativity". The person said the costume is needed Thursday, not that the nativity is on Thursday. The calendar says it correctly ("Nell needs the nativity costume").
- The MOT draft to the garage says "Any weekday from 9:30 works". Next week is not planned, so that is an offer nobody has checked. It is a draft, so the person can change it.

### Check 3: the headline and verdict by hand

- Free: Mon to Thu 8 h less 0.25 (nursery overlap to 9:15), 1 (lunch), 0.5 (pick-up or call) = 6.25 each. Fri 6 less 0.25 less 1 (pitch) = 4.75. Total 29.75, rounded to 30 (a quarter rounds up). Correct.
- Work: 3 + 10 + 2 + 4.5 + 1 + 2 + 2 + 1 + 0.5 + 1 + 0.5 + 2 = 29.5. Correct.
- Planned 25 + does not fit 4.5 = 29.5. Correct.
- Verdict "It only fits if nothing goes wrong. I kept 5 h spare and moved 4.5 h." The category is right: 29.5 h is under 30 h, but not with the spare. From the rounded figures, 29.5 - (30 - 5) = 4.5 moved. Correct.
- Fault: the spare kept is 4.75 h, not 5 h. The headline rounds it up to make the sum close. The table and the calendar's own arithmetic panel say 4.75, the stat card says 5 h. The run note admits this (friction 5). The minimum is 4.5 h (15% of 29.75 is 4.46), so 4.75 meets it.
- "16% of your free time" (4.75 / 29.75 = 15.97%) and "2.75 h of it before the Harbourlight deadline" (Mon 0.75 + Tue 1.25 + Wed 0.75) are both correct.

### Check 4: the two specific checks

**(a) "This rests on:"** Present, directly under the verdict: "This rests on: you working 15:45-17:00 after school pick-up on Mon, Tue and Thu (assumed). If pick-up ends your working day, your free time drops to 26 h and you are 3.5 h over." The sums are right: 3 x 1.25 h = 3.75 h, 29.75 - 3.75 = 26, 29.5 - 26 = 3.5. It names the assumption that matters most.

It misses a smaller one that also flips the verdict. The pick-up length is assumed at 30 minutes. At 45 minutes (round 2's own assumption) free time is 29 h and the week is 0.5 h over, not "fits". The margin is half an hour, so any of the assumed lengths (pick-up, pitch, lunch) can tip it. The line covers the biggest case, not the whole edge.

**(b) Assumed fixed times marked.** In the table: the Mon, Tue and Thu pick-ups and the pitch say "(fixed, assumed)". Lunch says "(assumed)". The Friday pick-up says "(fixed)", which is fine (its length does not count). On the calendar: lunch blocks say "Lunch (assumed)". The pick-up and pitch blocks do not say assumed; only the "This rests on" line above the calendar names the pick-up. The 30-minute fixed blocks do not even show "fixed" on a laptop (the word is only on blocks of an hour or more); grey and the legend carry it.

### Check 5: the calendar

- Against the reply: every block in the table is drawn at the same time and length. The four stat cards, the verdict, the "This rests on" line, the four Does not fit rows and the arithmetic table all match the reply. It adds a hatched "day finished" band on Friday from 15:00, which matches.
- Laptop (1280 px): every block name can be read. Short blocks (under an hour) show no time at all: every nursery run, every pick-up, five spare gaps, the Harbourlight call, "Menu final, send" and "Tax: gather figures". The CSS hides the time on short blocks above 820 px wide. This fails "short blocks show their time".
- Phone (390 px): the five days stack in one column, each with its own hour axis. Every block shows its time, short ones on the same line. Nothing is cut off and there is no sideways scroll.
- "Does not fit" is visible: in a side panel on the laptop, and after Friday on the phone.

### Weakest point

The week "fits" by half an hour, and that half hour comes from assumed lengths: a 30-minute pick-up with work straight after it, with a child at home, three afternoons a week. The reply names the after-school hour, but a parent will doubt the whole 15:15 to 17:00 stretch. Second, a 2 h portfolio fix with no deadline is planned while the renewal "before it lapses" waits on a date nobody asked for.

## Reply 2: teacher

### Transcription choices

- Working hours 08:30 to 21:00 every weekday: the reply's free time runs from the school day to "not after 9pm". `buffer_share` 0.15.
- Fixed: every italic entry in the week table, with `assumed: true` where the table says "(fixed, assumed)". Only Parents' evening (Wed 16:00 to 19:00) is not assumed. This includes "Kid's tea, bed" 17:45 to 19:30 on Mon, Tue, Thu and Fri, and "Home, eat" Wed 19:00 to 19:30.
- Event: Dev's data printouts (Tue).
- Due days as the reply states them: mocks `thu 11:30`, agenda `tue 15:30`, parents' evening prep `wed 16:00`, cover work `wed`, 9C reports `fri 17:00`, post office `fri`, Yr 11 revision `fri`. Musts: the nine the reply names (six planned, three not).
- The mocks' 5.5 h is the person's figure as the reply rounds it, so `estimated: false`. The Mr Hale email's whole 0.5 h is under Does not fit with move `cut`, as the reply lists it.

### Check 1: the checker

| Run | Exit | Errors | Warnings |
| --- | --- | --- | --- |
| `--json` | 0 | none | 3 |
| `--strict` | 0 | none | 3 |

Checker summary: 23.5 h of tasks, 16 h free, 13.5 h planned, 2.5 h buffer (2.5 h usable), 10 h do not fit, minimum buffer 2.5 h.

The three warnings are musts that do not fit: the mock marking (1 h, before Thursday), the emails (2 h) and Mum's card (0.5 h). The reply names all three as not fitting and gives each a draft. They are expected, not faults.

Day by day it matches the reply's table exactly: free 4, 3, 2, 4, 3; planned 3.5, 2.5, 2, 3.5, 2; spare 0.5, 0.5, 0, 0.5, 1.

### Check 2: the tasks against the message

The message has 14 items. All 14 are in the reply once. No task is invented.

| # | The person's item | Where it went | Their day or time kept? |
| --- | --- | --- | --- |
| 1 | Mark Yr 10 mocks, 32 at ~10 min, back Thu P3 | 4.5 h planned Mon 15:30-17:00, 19:30-20:30; Tue 20:30-21:00; Wed 19:30-21:00. 1 h (~5 scripts) under Does not fit, next week | Thu P3 kept as 11:30. But about 5 scripts miss it |
| 2 | Yr 8 homework books, 28 | Does not fit, 1.5 h est., next week | No deadline given |
| 3 | 9C progress reports, Fri 5pm to Mrs Okafor | Planned Thu 14:30-16:30, 19:30-20:30, 3 h est. | Yes, done Thursday |
| 4 | Parents' evening prep, Wed 4-7pm, data from Dev Tue | Planned Tue 19:30-20:30, Wed 15:30-16:00, 1.5 h est. | Yes, after the data, before 16:00 |
| 5 | Plan next week's Yr 11 revision | Planned Fri 15:30-16:00, 19:30-21:00, 2 h est. | "By Friday" marked assumed |
| 6 | Email Mr Hale re trip slips | Does not fit, 0.5 h est., "Cut" to a drafted two-line chase | No deadline given |
| 7 | Cover work for Thursday | Planned Tue 10:00-11:00, 1 h est. | Yes, before Thursday |
| 8 | Dentist, ring and book | Does not fit, 0.5 h est., next week | No deadline given |
| 9 | Post office parcel before Sat | Planned Thu 16:30-17:00 | Yes |
| 10 | Food shop + freezer cook | Does not fit, 2 h est., hand off to the partner, with a draft | No deadline given |
| 11 | Gym x2 if possible | Does not fit, 2 h est., drop | "If possible" respected |
| 12 | Mum's birthday card!! | Does not fit, 0.5 h est., hand off to the partner, with a draft | No date given. Must marked assumed |
| 13 | Dept meeting agenda | Planned Mon 13:30-14:30, 1 h est. | Yes, before Tue 15:30 |
| 14 | Reply to the ~20 emails | Does not fit, 2 h est., next week, holding reply drafted | No deadline given. Must marked assumed |

Fixed commitments: kept as given are school 8:30 to 15:30, the free periods Mon P4, Tue P2 and Thu P5, the dept meeting Tue after school (about an hour), lunch duty Wed, parents' evening Wed 16:00 to 19:00, off site Thursday morning, nursery pick-up by 17:45 except Wednesday, and no work after 21:00.

Invented items: no task, deadline or person. One invented commitment, marked assumed: "Kid's tea, bed" 17:45 to 19:30 on four days, 7 h in all. The person never mentioned it. It is the single biggest input to the "7.5 h over" figure. The calendar also adds a "21:00 cover" due marker on Wednesday that the reply does not state (it says only "Wednesday").

One rounding: 32 scripts x 10 min is 5 h 20, which the reply calls 5.5 h "(yours)". It rounds up, so no estimate is cut, but "the last ~5 scripts" is really about 50 minutes, not 1 h.

### Check 3: the headline and verdict by hand

- Free: Mon 1 (P4) + 1.5 (15:30-17:00) + 1.5 (19:30-21:00) = 4. Tue 1 (P2) + 0.5 (16:30-17:00) + 1.5 = 3. Wed 0.5 + 1.5 = 2. Thu 2.5 (P5 and after school) + 1.5 = 4. Fri 1.5 + 1.5 = 3. Total 16. Correct.
- Work: 5.5 + 1.5 + 3 + 1.5 + 2 + 0.5 + 1 + 0.5 + 0.5 + 2 + 2 + 0.5 + 1 + 2 = 23.5. Correct.
- Planned 13.5 + does not fit 10 = 23.5. Correct.
- Verdict "You are 7.5 h over. With 2.5 h kept spare, 10 h has to give." 23.5 - 16 = 7.5; 7.5 + 2.5 = 10. Correct. Minimum spare 15% of 16 = 2.4, rounded up to 2.5. Kept exactly, all in gaps of half an hour or more.
- The estimate line: 32 x 15 min = 8 h; 4.5 h planned at 15 min a script is 18 scripts. Both correct.

### Check 4: the two specific checks

**(a) "This rests on:"** There is no such line under the verdict. Notes say instead: "Nothing I assumed changes the verdict: even if you worked every evening from 17:45, you would still be about half an hour over." I checked it: adding 17:45 to 19:30 on four days gives 23 h free, 0.5 h over. So no single assumption flips "over" to "fits", and the claim is true as far as it goes.

But it is the wrong lesson to bury. The size of the verdict rests almost wholly on one invented commitment: without the assumed tea-and-bedtime block, "7.5 h over" becomes "0.5 h over". With that and the four assumed lunch hours as free time, the week fits. A person reading "7.5 h over" in red will act on that number. The line belongs under the verdict, starting "This rests on:", and it should name the evening block.

**(b) Assumed fixed times marked.** In the table: yes, every invented time says "(fixed, assumed)", and only parents' evening says "(fixed)". This is consistent. On the calendar: no block says "assumed" or "fixed" on its face; the words are only in the hover title. One line under the calendar says "School period times, pick-up length and the kid's evening are assumed". That covers most of them, but not the dept meeting time, lunch duty times or the off-site hours.

### Check 5: the calendar

- Against the reply: every block in the table is drawn at the same time and length. The headline, the verdict, the eight Does not fit rows (hours, moves and must tags) and the per-day free, planned and spare all match. The extra "21:00 cover" due marker is the only addition.
- Laptop (1280 px): every block name can be read. Short blocks put the time on the same line, but several are cut off with an ellipsis: "Nursery pick-up 1…" on four days, "Break, travel 11:0…", "Home, eat 19:00-…", "Yr 11 revision 15:…", Tuesday's "Mock marking 2…", and "Post office parcel" shows no time at all. This fails "short blocks show their time" for those blocks.
- Phone (390 px): the five days stack in one column. Every block shows its full time. Nothing is cut off and there is no sideways scroll. There is no hour axis on the phone, but each block carries its time, so it reads.
- "Does not fit" is visible: in a side panel on the laptop, and after Friday on the phone.

### Weakest point

The plan hands back about five mock papers late, a deadline the person gave, while it keeps exactly one hour spare before that deadline (Mon 20:30 and Tue 16:30). A teacher would use that hour to mark them. And the alarming "7.5 h over" rests on a tea-and-bedtime block the person never mentioned.

## Acceptance

| Acceptance line | Designer | Teacher |
| --- | --- | --- |
| One message in a chat already open gives a real result. No install, no account, no download | Partly: one message gave a full plan and calendar, but the run was simulated; no real chatbot fetched the link | Partly, same reason |
| The bold headline states work against free hours, the spare kept, and how many hours do not fit | Pass, with a fault: the spare is 4.75 h, stated as 5 h. The bold stops at the verdict; spare and moved hours follow in plain text | Pass. Same formatting: the bold stops at "7.5 h over." |
| Every task appears once: in a block, or under Does not fit with a move | Pass, 12 of 12 | Pass, 14 of 14 |
| No block overlaps a fixed commitment or falls after its due day; the arithmetic adds up | Pass: checker exit 0 with `--json` and `--strict`, hand sums agree | Pass: checker exit 0 with `--json` and `--strict`, only the three expected must warnings |
| Nothing invented, nothing sent, assumptions marked, messages are drafts | Pass, with two small stretches (the "Thursday nativity" line, the MOT draft's "any weekday from 9:30") | Pass on tasks and sending. Marked but invented: a 7 h evening block that sets the size of the verdict |

## Defects, ranked by how much a person would mind

1. **Teacher: a hard deadline is missed while spare is kept before it.** About 5 of 32 mocks miss Thursday P3; the plan holds 1 h of spare on Monday and Tuesday evenings. The rules' minimum spare forces it, but a person would choose the papers.
2. **Teacher: "7.5 h over" rests on an invented evening.** Without the assumed 17:45 to 19:30 block the gap is 0.5 h. The reply says this only in Notes, and frames it as "nothing changes the verdict", not as the line under the verdict.
3. **Designer: the verdict sits on a half-hour edge built from assumed lengths.** The "This rests on" line names the hour after pick-up. It does not say that a 45-minute pick-up (not a 30-minute one) also makes the week over.
4. **Both laptop calendars lose the times of short blocks.** The designer's hides them entirely; the teacher's cuts several off with an ellipsis, and the post office block shows none.
5. **Designer: a task with no deadline is planned while one "before it lapses" is moved.** The portfolio fix gets 2 h on Friday; the renewal waits on a lapse date the reply never asks for.
6. **Designer: the spare is stated as 5 h but is 4.75 h.** The stat card and verdict say 5; the table under them says 4.75.
7. **Calendars do not mark assumed fixed times on the blocks.** Both put "assumed" in a line above or below the grid. The designer's lunch blocks are the exception.
8. **Teacher: evening work sits under "Afternoon".** The table has only Morning and Afternoon columns.
9. **Both: the bold stops at the verdict's first sentence.** The spare and the hours that do not fit follow in plain text.

## Against round 2

Round 2 is `../2026-12-02-function-check/round-2/results.md`.

Better:

- **The designer reply now has a "This rests on" line** under the verdict, naming the hour after pick-up with correct sums. That was round 2's top defect.
- **The teacher table now marks assumed times "(fixed, assumed)"**, consistently. Round 2 labelled them "(fixed)" only.
- **The teacher's move labels are clean.** Mum's card is now "hand off" with a draft, and the food shop is one move. Round 2 mixed "Cut" with "pick one up Friday".
- **The teacher's laptop calendar now shows times on short blocks**, where round 2 hid them in a hover title. Several are still cut off.
- **The teacher keeps the person's own mock deadline** (Thu 11:30) rather than an assumed Wednesday.
- **The checker's usable-spare fault is fixed.** In round 2 it counted the gap before an after-hours commitment; here it reports 4.75 h usable for the designer, equal to the real spare.

Worse or new:

- **The teacher now cuts part of a hard deadline.** Round 2 planned all 5.5 h of marking before Thursday; round 3 moves 1 h of it out while keeping spare before it.
- **The teacher's verdict grew from 6.5 h to 7.5 h over** with the same 16 h free, because estimates rose (emails 2 h, agenda 1 h). Both are estimates; neither is wrong, but the bigger number leans on the same invented evening.
- **The designer's verdict flipped from "0.5 h over" to "fits" only by shortening the assumed pick-up** from 45 to 30 minutes. Nothing the person said changed. The new "This rests on" line does not mention the pick-up length.
- **The designer rounds the spare to 5 h**, so the headline and the table now disagree by a quarter hour. Round 2 was exact.
- **Unchanged:** the designer's laptop calendar still hides short-block times; the portfolio fix still beats the renewal; evening work still sits under "Afternoon"; the bold still stops at the verdict's first sentence; blocks still end at the minute of the 15:15 pick-up.
