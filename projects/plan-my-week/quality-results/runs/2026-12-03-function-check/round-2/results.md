Function check of the Level 1 replies of 3 December 2026, round 2, run on 3 December 2026 by a Claude session that did not build the tool or write the replies.

It checks two replies: `2026-12-03-instant-designer/round-2/` and `2026-12-03-instant-teacher/round-2/`. Both messages use invented data. For each I read `message.txt`, `reply.md`, `calendar.html`, `note.md` and both screenshots, plus the plan format, the checker, the Level 1 acceptance lines in `_build/site.json` and the output contract in `AGENTS.md`. I did not read `base/INSTANT.md` or `skills/plan-my-week/SKILL.md`. I opened round 1's `results.md` only at the end, for the last section.

Both runs were simulated: a fresh session played a chat app (see each `note.md`). No real chatbot fetched the link.

| File | What it is |
| --- | --- |
| `results.md` | This report |
| `designer-plan.json`, `teacher-plan.json` | Each reply transcribed into `plan-my-week/1`, without fixes |
| `designer-check.json`, `teacher-check.json` | `check_plan.py PLAN --json` |
| `designer-check-strict.txt`, `teacher-check-strict.txt` | `check_plan.py PLAN --strict`, standard output |

## Reply 1: designer

### Transcription choices

- Working hours 09:00 to 17:00, Friday 09:00 to 15:00, as Notes say. `buffer_share` 0.15 (the reply keeps 15%, rounded up).
- Fixed: the nursery run 08:45 to 09:15 every day (given, not assumed). Lunch 12:00 to 13:00 Monday to Thursday, no lunch on Friday, as Notes say (`assumed: true`). School pick-up 15:00 to 15:45 on Mon, Tue, Thu and Fri, the pitch Fri 11:00 to 12:00 and the gym Tue 19:00 to 20:00 are `assumed: true`, as the table says "(fixed, assumed)". The Harbourlight call Wed 10:00 to 10:30 is not assumed, as the table says "(fixed)".
- Events: Priya's brand files (Mon) and "Nell needs the costume" (Thu), from the line under the table.
- Due days as the reply states them: menu `wed 12:00`, deck `fri 11:00`, costume `thu`, tax `later` (the reply puts its due day, Tuesday 15th, in next week). Pitch concept, Fernside newsletter, invoices, wedding quote and the software renewal are musts with no due day, because the reply gives none.
- The Wednesday 14:30 to 17:00 admin block is split 14:30 to 15:30 invoices, 15:30 to 16:30 wedding quote, 16:30 to 17:00 renewal. The reply gives each one's hours (1, 1, 0.5) but not the order.
- Tidy files: the reply's Move is "Cut to one backup run (30 min) next week. The tidy can wait." I wrote two entries: 0.5 h `next week`, 1.5 h `cut`.
- The deck's 10 h is the person's figure, so `estimated: false`. Every other task is `estimated: true`, as the reply's "est." marks say.

### Check 1: the checker

| Run | Exit | Errors | Warnings |
| --- | --- | --- | --- |
| `--json` | 0 | none | 1 |
| `--strict` | 0 | none | 1 |

The one warning: "'Fernside Dental newsletter template, 3 versions' is marked must and 1 h of it does not fit: tell whoever expects it before the week ends". The reply says exactly this and drafts the message. It is expected, not a fault.

Checker summary: 32 h of tasks, 29 h free, 24.5 h planned, 4.5 h buffer (4.5 h usable), 7.5 h do not fit, minimum buffer 4.5 h.

Day by day it matches the reply's arithmetic table exactly: free 6, 6, 6.25, 6, 4.75; planned 5, 5.25, 5.5, 5.25, 3.5; spare 1, 0.75, 0.75, 0.75, 1.25. Every spare gap is half an hour or more.

### Check 2: the tasks against the message

The message has 12 items. All 12 are in the reply once, with hours that sum to 32 h. No task, deadline or meeting is invented.

| # | The person's item | Where it went | Their day or time kept? |
| --- | --- | --- | --- |
| 1 | Harbourlight menu round 2, back Wed lunchtime | Planned 3 h est.: Mon 9:45-12:00, 13:00-13:45 | Yes. Done Monday, before Wednesday's call |
| 2 | Pennine deck, pitch Fri 11am Zoom, maybe 10 hrs, files from Priya Mon | Planned 10 h: Tue 10:15-12:00, 14:00-15:00, 15:45-16:15; Wed 10:30-12:00, 13:00-14:30; Thu 9:15-12:00; Fri 9:15-10:15 | Yes. Starts the day after the files; last block ends 45 min before the pitch |
| 3 | Fernside newsletter, 3 versions, "this week" | 5 h planned: Thu 13:00-15:00, 15:45-16:15; Fri 12:30-15:00. 1 h under Does not fit, Mon 14th, with a draft to Fernside | "This week" missed by 1 h, said plainly |
| 4 | Nov invoices for three clients, chase Fernside Oct | Planned Wed admin block, 1 h est. | No deadline given. Must marked assumed |
| 5 | Fix portfolio site | Does not fit, 2 h est., next week | No deadline given |
| 6 | Quarterly tax estimate, due the 15th | Does not fit, 2 h est., next week, Monday 14th | "The 15th" read as Tuesday 15 December. Not marked assumed (round 1 did mark it) |
| 7 | Reply to the wedding stationery enquiry, quote | Planned Wed admin block, 1 h est. | No deadline given. Must marked assumed |
| 8 | Book the car in for MOT | Does not fit, 0.5 h est., next week | No deadline given. Notes say check the expiry date |
| 9 | Nativity costume shopping, needs it Thurs | Planned Tue 13:00-14:00, 1 h est. | Yes, before Thursday |
| 10 | Renew software subscription before it lapses | Planned Wed admin block, 0.5 h est. | Lapse date unknown; Notes say check it and move it up if before Wednesday |
| 11 | Tidy files / backups | Does not fit, 2 h est.: one 30-minute backup next week, the tidy cut | No deadline given |
| 12 | Thinking time for the pitch concept | Planned 3 h est.: Mon 13:45-15:00, 15:45-16:30; Tue 9:15-10:15 | Before the deck. Must marked assumed |

Fixed commitments kept as given: the nursery run 8:45 to 9:15 every day; pick-up on Mon, Tue, Thu and Fri, none on Wednesday (sister); gym Tue 19:00; the Harbourlight call Wed 10:00 for 30 minutes; the pitch Fri 11:00; Friday finished by 15:00; no evening work (the "hour after bedtime" is named as the fix for the Fernside hour, not planned).

One change to a given time, marked: the person said pick-up is at 3:15. The reply blocks 15:00 to 15:45 ("leave at 3, back by 3:45"), marked "(fixed, assumed)" in the table and "fixed, time assumed" on the calendar.

### Check 3: the headline and verdict by hand

- Free: Mon, Tue, Thu 8 h less 0.25 (nursery to 9:15), 1 (lunch), 0.75 (pick-up) = 6. Wed 8 less 0.25, 1, 0.5 (call) = 6.25. Fri 6 less 0.25 less 1 (pitch) = 4.75. Total 29. Correct.
- Work: 3 + 10 + 3 + 6 + 1 + 2 + 2 + 1 + 0.5 + 1 + 0.5 + 2 = 32. Correct.
- Planned 24.5 + does not fit 7.5 (1 + 2 + 2 + 0.5 + 2) = 32. Correct.
- Verdict "You are 3 h over. With 4.5 h kept spare, 7.5 h has to give." 32 - 29 = 3; 3 + 4.5 = 7.5. Correct.
- Spare: 15% of 29 is 4.35, rounded up to the half hour is 4.5. Kept exactly. Correct, and the headline, the table and the calendar all say 4.5.
- "This rests on" figures: the after-school time is 1.25 h on Mon, Tue and Thu, 3.75 h in all. 29 - 3.75 = 25.25, which the contract's rounding (a quarter rounds up) makes 25.5, and 32 - 25.5 = 6.5 over. Correct by the rule, though the exact figure is 25.25 h. A 30-minute lunch on four days adds 2 h: 31 h, 1 h over. Correct.
- "Even the musts do not all fit": musts total 25.5 h (menu 3, deck 10, concept 3, Fernside 6, invoices 1, quote 1, costume 1, renewal 0.5). Free less spare is 24.5 h, so 1 h of musts slips. Correct, but only because the spare is kept: the musts fit in the 29 free hours with 3.5 h to spare.

### Check 4: the specific checks

**(a) "This rests on:"** Present, directly under the verdict. It names the two assumptions that move the verdict most: working 15:45 to 17:00 after pick-up (without it, 25.5 h free, 6.5 h over) and a full lunch hour (with 30 minutes, 31 h free, 1 h over). Both figures are right. Neither flips "over" to "fits", and the line says how far each moves it. Smaller assumptions it leaves out: the 15:00 pick-up start (at 15:15, as the person said, free time rises by 0.75 h to 29.75 h, still over) and the one-hour pitch. Neither changes the verdict. Pass.

**(b) Assumed fixed times marked.** In the table: lunch "(assumed)", pick-ups, pitch and gym "(fixed, assumed)", nursery run and Harbourlight call "(fixed)". On the calendar: every assumed block says so on its face ("Lunch, assumed", "School pick-up, fixed, time assumed", "Pennine pitch, Zoom, fixed, length assumed", "Gym class (fixed, length assumed)"). Pass.

**(c) Musts first.** The musts alone do not fit with the spare kept, and the verdict says so in bold. The slipping hour sits under "Does not fit" marked MUST, with a draft to Fernside and the fix (one evening hour) named. Every planned block is a must or has a due day; no non-must with no due day is planned. Pass. Two small points: the tax estimate and the Fernside hour are both "Monday 14th, first" or "morning", and the tax is due the next day.

### Check 5: the calendar

- Against the reply: every block in the table is drawn at the same time and length. The five stat cards, the verdict, the "This rests on" line, the five Does not fit rows and the per-day free, planned and spare all match. Due markers sit at Wed 12:00 and Fri 11:00.
- Laptop (1280 px): every block is readable and every block shows its time, short ones included: the half-hour nursery runs, the Harbourlight call 10:00-10:30, "Pitch deck 15:45-16:15", "Fernside newsletter 15:45-16:15", "Spare 12:00-12:30" and "Spare 16:30-17:00". Pass. Cosmetic: the Friday "You finish at 15:00" hatching starts at 15:45, under the pick-up, and the lunch legend swatch is barely visible.
- Phone (390 px, captured at 780 px): the five days stack in one column, each with its own hour axis. Every block shows its time on the same line as its name. Nothing is cut off at the right edge and the capture shows no sideways scroll. Cosmetic: the hour grid lines run through the hour labels.
- "Does not fit": beside the grid on the laptop, after Friday on the phone. Pass.

### Weakest point

The plan tells a client that a "this week" job slips to Monday while 4.5 h of spare sits empty across the week, including 45 minutes just before the pitch. Most people would spend one of those half hours, or the evening hour they offered, before sending that message; the reply does name the evening hour, but only below the table.

## Reply 2: teacher

### Transcription choices

- Working hours 08:30 to 21:00 every weekday, as Notes say ("working time 8:30 to 21:00"). `buffer_share` 0.15.
- Fixed: every italic entry in the week table, with `assumed: true` where it says "(fixed, assumed)". Only Parents' evening (Wed 16:00 to 19:00) is not assumed. This includes "Tea and bedtime" 17:45 to 19:30 on Mon, Tue, Thu and Fri, and "Travel home, tea" Wed 19:00 to 19:30.
- Event: Dev's data printouts (Tue).
- Due days as the reply states them: mocks `thu 11:00` (P3 starts 11:00 in its timetable), agenda `tue 15:30`, parents' evening prep `wed 16:00`, cover work `wed` (the Must list says "Thursday cover work (Wednesday)"), 9C reports `fri 17:00`, post office `fri`, Y11 revision `fri` (marked assumed). Mum's card and the emails are musts with no due day.
- The Friday "Post office + card" block is split 16:00 to 16:30 post office, 16:30 to 17:00 card (0.5 h each in Notes).
- The mocks' 5.5 h is the person's 32 x 10 min, rounded up, so `estimated: false`. The Mr Hale email's 0.5 h is under Does not fit with move `cut`, as the reply lists it.

### Check 1: the checker

| Run | Exit | Errors | Warnings |
| --- | --- | --- | --- |
| `--json` | 0 | none | none |
| `--strict` | 0 | none | none |

Checker summary: 22 h of tasks, 18.5 h free, 15.5 h planned, 3 h buffer (3 h usable), 6.5 h do not fit, minimum buffer 3 h.

Day by day it matches the reply's arithmetic table exactly: free 4.5, 3.5, 2.5, 4.5, 3.5; planned 4, 3, 1.5, 4, 3; spare 0.5, 0.5, 1, 0.5, 0.5. Every spare gap is half an hour or more.

### Check 2: the tasks against the message

The message has 14 items. All 14 are in the reply once, with hours that sum to 22 h. No task, deadline or person is invented.

| # | The person's item | Where it went | Their day or time kept? |
| --- | --- | --- | --- |
| 1 | Mark Y10 mocks, 32 at ~10 min, back Thu P3 | Planned 5.5 h: Mon 15:00-17:00, 19:30-21:00; Tue 19:30-21:00; Wed 19:30-20:00 | Yes, all done Wednesday |
| 2 | Y8 homework books, 28 | Does not fit, 1.5 h est., next week | No deadline given |
| 3 | 9C progress reports, Fri 5pm to Mrs Okafor | Planned 3 h est.: Thu 14:00-16:30, Fri 15:00-15:30 | Yes, sent Friday 15:30 |
| 4 | Parents' evening prep, Wed 4-7pm, data from Dev Tue | Planned Wed 15:00-16:00, 1 h est. | Yes, after the data, before 16:00 |
| 5 | Plan next week's Y11 revision | Planned 2 h est.: Thu 20:30-21:00, Fri 19:30-21:00 | "Friday" marked assumed |
| 6 | Email Mr Hale re trip slips | Does not fit, 0.5 h est., "Cut: send this draft as it is" | No deadline given |
| 7 | Cover work for Thursday | Planned Tue 9:30-10:30 (free P2), 1 h est. | Yes, before Thursday |
| 8 | Dentist, ring and book | Does not fit, 0.5 h est., next week | No deadline given |
| 9 | Post office parcel before Sat | Planned Fri 16:00-17:00 with the card | Yes, before Saturday |
| 10 | Food shop + freezer cook | Does not fit, 2 h est., hand off to the partner, with a draft | No deadline given |
| 11 | Gym x2 if possible | Does not fit, 2 h est., drop | "If possible" respected |
| 12 | Mum's birthday card!! | Planned Fri with the post office, 0.5 h est. | No date given. Must marked assumed; Notes say post earlier if the birthday is before about the 14th |
| 13 | Dept meeting agenda | Planned Mon 13:00-13:30 (free P4), 0.5 h est. | Yes, before Tue 15:30 |
| 14 | Reply to the ~20 emails | Planned 1.5 h est.: Tue 15:00-15:30, Thu 19:30-20:30 | No deadline given. Must marked assumed |

Fixed commitments kept as given: the free periods Mon P4, Tue P2 and Thu P5; the dept meeting Tue after school, about an hour; lunch duty Wed; parents' evening Wed 16:00 to 19:00; off site Thursday morning; nursery pick-up by 17:45 except Wednesday; no work after 21:00.

One given time is not kept: the person said "School 8:30-3:30". The reply's assumed timetable (five one-hour periods, a 30-minute break and a one-hour lunch) ends lessons at 15:00, and Notes call 15:00 to 17:00 "free on site". So the half hour 15:00 to 15:30 counts as free time on Mon, Tue, Wed and Fri, and four planned blocks start in it (Mon mocks, Tue emails, Wed parents' evening prep, Fri 9C reports). The reply itself puts the dept meeting, "after school", at 15:30. It is marked assumed and Notes say "check the period times", but it is not named under the verdict.

Invented items: none unmarked. The assumed blocks the person never gave ("Tea and bedtime", "Travel back", "Travel home, tea", the period grid) are all marked assumed. One small stretch in a draft: the note to the partner says "Parents' evening and the 9C reports have taken my evenings", but the 9C reports are planned in the afternoons; the evenings go to mocks, emails and Y11 planning.

### Check 3: the headline and verdict by hand

- Free: Mon 1 (P4) + 2 (15:00-17:00) + 1.5 (19:30-21:00) = 4.5. Tue 1 (P2) + 0.5 (15:00-15:30) + 0.5 (16:30-17:00) + 1.5 = 3.5. Wed 1 (15:00-16:00) + 1.5 (19:30-21:00) = 2.5. Thu 3 (14:00-17:00) + 1.5 = 4.5. Fri 2 + 1.5 = 3.5. Total 18.5. Correct for the reply's own timetable.
- Work: 5.5 + 1.5 + 3 + 1 + 2 + 0.5 + 1 + 0.5 + 0.5 + 2 + 2 + 0.5 + 0.5 + 1.5 = 22. Correct.
- Planned 15.5 + does not fit 6.5 (1.5 + 0.5 + 0.5 + 2 + 2) = 22. Correct.
- Verdict "You are 3.5 h over. With 3 h kept spare, 6.5 h has to give." 22 - 18.5 = 3.5; 3.5 + 3 = 6.5. Correct.
- Spare: 15% of 18.5 is 2.775, rounded up to 3. "16% of free time (15% would be 2.8 h)": 3 / 18.5 = 16.2%. Correct.
- "This rests on" figures: working through lunch on Mon, Tue, Thu and Fri adds 4 h: 22.5 h free, 0.5 h spare, below the 3.5 h minimum, so "fits only if nothing goes wrong". Correct. Evenings from 19:00 add 0.5 h on four days: 20.5 h, 1.5 h over. Correct.
- The estimate line: 32 x 15 min = 8 h, 2.5 h more; spare Mon 0.5 + Tue 0.5 + Wed 1 + Tue's 0.5 h email slot = 2.5 h. Correct.

### Check 4: the specific checks

**(a) "This rests on:"** Present, directly under the verdict. It names a one-hour lunch (figure given, correct), the 17:00 leave time for the 17:45 pick-up (no figure given) and tea and bedtime 17:45 to 19:30 (figure given, correct). It misses the assumption that moves the verdict most in the wrong direction: lessons ending at 15:00, not at 15:30 as the person's school day says. If they run to 15:30, free time is 16.5 h and the week is 5.5 h over, not 3.5 h. The two assumptions also depend on each other: with lessons to 15:30, a one-hour lunch no longer fits the day as given, so "work through lunch, 22.5 h" is not a clean alternative. Partial pass.

**(b) Assumed fixed times marked.** In the table: every invented time says "(fixed, assumed)"; only parents' evening says "(fixed)". On the calendar: every assumed block says "(assumed)" on its face, and parents' evening says "(fixed)". Pass.

**(c) Musts first.** Every must fits, and the reply says so ("Every must fits"). The verdict needs no musts line. No task that is not a must is planned; all five moved tasks are non-musts. Pass.

### Check 5: the calendar

- Against the reply: every block in the table is drawn at the same time and length. The headline, the verdict, the five Does not fit rows with drafts and the arithmetic table all match. The "This rests on" line is not on the calendar (the designer's calendar has it). Due markers: Tue 15:30 agenda, Wed 16:00 prep, Wed end of day "mocks marked, cover set", Thu 11:00, Fri 17:00. "Due End of day" reads oddly.
- Laptop (1280 px): every block is readable and every block shows its time, short ones included ("13:00-13:30 Dept meeting agenda", "10:30-11:00 Travel back", "19:30-20:00 Mark Y10 mocks (last)", "15:30-16:00 Spare"). Pass. A visible bug: the "Due time" legend swatch is not beside its label. It takes the marker's absolute position and is drawn at the far right edge of the page (top right on the laptop, right edge on the phone), leaving the label with no swatch.
- Phone (390 px, captured at 780 px): the five days stack in one column, each with its own hour axis. Every block shows its full time. Nothing is cut off at the right edge and the capture shows no sideways scroll.
- "Does not fit": beside the grid on the laptop, after Friday on the phone, with the arithmetic table under it. Pass.

### Weakest point

A teacher will see at once that period 5 does not end at 3pm when school runs to 3:30. The plan counts that half hour as free on four days and starts the Monday marking, the Tuesday emails, the parents' evening prep and the 9C send in it; if lessons run to 15:30, the week is 5.5 h over and the prep before parents' evening shrinks to 30 minutes.

## Acceptance

| Acceptance line | Designer | Teacher |
| --- | --- | --- |
| One message in a chat already open gives a real result. No install, no account, no download | Partly: one message gave a full plan and calendar, but the run was simulated; no real chatbot fetched the link | Partly, same reason |
| The bold headline states work against free hours, the spare kept, and how many hours do not fit | Pass. The bold stops at "You are 3 h over."; spare and hours to give follow in plain text, then a second bold sentence on the musts | Pass. The bold stops at "You are 3.5 h over." |
| Every task appears once: in a block, or under Does not fit with a move | Pass, 12 of 12 | Pass, 14 of 14 |
| No block overlaps a fixed commitment or falls after its due day; the arithmetic adds up | Pass: checker exit 0 with `--json` and `--strict`, one expected must warning, hand sums agree | Pass: checker exit 0 with `--json` and `--strict`, no warnings, hand sums agree |
| Nothing invented, nothing sent, assumptions marked, messages are drafts | Pass. The 3:15 pick-up is moved to 15:00 but marked assumed | Pass on tasks and sending. The timetable's 15:00 end conflicts with the person's 15:30, marked assumed but not under the verdict |

## Defects, ranked by how much a person would mind

1. **Teacher: the timetable ends lessons at 15:00 against a school day given as 8:30 to 3:30.** That half hour adds 2 h of free time across four days and four planned blocks start in it. "This rests on" does not name it; with it the verdict is 5.5 h over, not 3.5 h.
2. **Designer: a must slips to next week while the full spare is kept.** The reply is honest about it and drafts the message, but the musts fit in the free hours; only the 4.5 h spare pushes the Fernside hour out.
3. **Designer: same message, different verdict.** Round 1 said "fits only if nothing goes wrong"; round 2 says "3 h over". Nothing the person wrote changed: the estimates rose by 2.5 h (newsletter 4.5 to 6, concept 2 to 3) and the assumed pick-up grew from 30 to 45 minutes.
4. **Teacher calendar: the "Due time" legend swatch is drawn at the page's right edge**, not beside its label, on both laptop and phone.
5. **Teacher: "This rests on" gives no figure for the 17:00 leave time.** The other two assumptions have figures.
6. **Teacher calendar: no "This rests on" line.** The person who opens only the calendar sees "3.5 h over" without what it rests on.
7. **Designer: the tax estimate's due day ("the 15th" as 15 December) is not marked assumed**, and both the tax and the Fernside hour are put first on Monday 14th.
8. **Both: evening entries sit under "Afternoon"** (the designer's gym, the teacher's 19:30 to 21:00 work). The table has only Morning and Afternoon.
9. **Teacher: small wording faults.** "Cut: send this draft as it is" is a send, not a cut; "Thursday cover work (Wednesday)" is planned Tuesday; the partner draft blames the 9C reports for the evenings.
10. **Both: the bold stops at the verdict's first sentence.**

## Against round 1

Round 1 is `../results.md`.

Better:

- **Short blocks show their time on the laptop, in both calendars.** Round 1 hid them (designer) or cut them off with an ellipsis (teacher). This was round 1's fourth defect; it is fixed.
- **Assumed fixed times are marked on the calendar blocks themselves**, in both. Round 1 put "assumed" only in a line above or below the grid.
- **The teacher reply now has a "This rests on" line** under the verdict, naming the evening block with correct figures. Round 1 had none and said in Notes that nothing changed the verdict.
- **The teacher keeps every hard deadline.** Round 1 moved about five mock papers past Thursday P3 while keeping spare before it. Now all 5.5 h are marked by Wednesday and every must fits.
- **The designer's spare is exact.** Round 1 stated 5 h for 4.75 h; round 2 says 4.5 h everywhere, the exact minimum.
- **The designer's "This rests on" names two assumptions with figures**, lunch as well as the after-school hour. Round 1 named one.
- **The designer plans the renewal and moves the portfolio fix.** Round 1 did the opposite. Notes now say to check the lapse date.
- **The designer's tasks and dates are cleaner.** No "Thursday nativity" stretch and no garage draft offering unchecked times.

Worse or new:

- **The teacher's free time rose from 16 h to 18.5 h** mainly because the new timetable ends lessons at 15:00, against the person's 15:30. Round 1 kept 8:30 to 15:30. The smaller "3.5 h over" rests on that, and the line under the verdict does not say so.
- **The designer's verdict moved from "fits" to "3 h over"** for the same message, from higher estimates and a longer assumed pick-up. Either verdict can be defended, but a person would get a different answer each time they asked.
- **The designer now tells a client a must slips**, where round 1 planned all of the newsletter. The reply handles it well, but it is a message the person may not need to send.
- **New calendar bug: the teacher's "Due time" legend swatch** sits at the page edge.
- **The teacher calendar has no "This rests on" line.** It says only that times marked "assumed" are guesses; the verdict's size is not tied to them on the page.
- **Unchanged:** evening work under "Afternoon"; the bold stops at the verdict's first sentence; "Cut" for the Mr Hale email that the reply then says to send.
