Function check, 2 December 2026, by a Claude session that did not build the tool or write the replies.

It checks two recorded Level 1 replies: `2026-12-02-instant-teacher` and `2026-12-02-instant-designer`. Both messages use invented data. I read each run's `message.txt`, `reply.md`, `calendar.html`, the two screenshots and `note.md`, plus the plan format, the checker and the Level 1 acceptance lines in `_build/site.json`. I did not read `INSTANT.md` or `SKILL.md`.

Both runs were simulated. A fresh Claude subagent played a chat app and was given the content of the `INSTANT.md` link (see each `note.md`). No real chatbot fetched the link.

Files in this folder:

| File | What it is |
| --- | --- |
| `teacher-plan.json`, `designer-plan.json` | Each reply transcribed into `plan-my-week/1`, without fixes |
| `teacher-check.json`, `designer-check.json` | `check_plan.py PLAN --json` |
| `teacher-check-strict.txt`, `designer-check-strict.txt` | `check_plan.py PLAN --strict` |

Transcription choices (each one follows the reply, not my own view):

- Teacher: working hours 08:30 to 21:00 every weekday, as the reply assumed. Every assumed fixed time is `assumed: true`. The cover work is due `wed`, as the reply assumed. The post office is due `fri` ("before Sat"). The mocks are due `thu 11:30`, the agenda `tue 15:30`, the reports `fri 17:00` and the parents evening prep `wed 16:00`. The musts are the eight the reply names. Hours for the planned tasks come from the blocks, because the reply never states them (see check 2).
- Designer: working hours 09:00 to 17:00, and Friday 09:00 to 15:00. The gym (Tue 19:00) and the Friday pick-up (15:15) have no end time in the reply and fall outside working hours, so they are `events`, not `fixed`. A `fixed` entry needs an end, and I did not want to invent one. Neither changes the arithmetic. The tax estimate is due `later` (the 15th is next week). The musts are the seven the reply names. "Harbourlight call prep" and "Harbourlight final changes" count against the Harbourlight round 2 task (4 h est.), and "Deck final pass" counts against the deck, as the notes' hour list implies.

## Reply 1: teacher

### Check 1: the checker

| Run | Exit | Errors | Warnings |
| --- | --- | --- | --- |
| `--json` | 0 | none | none |
| `--strict` | 0 | none | none |

Checker summary: 22.5 h of tasks, 17 h free, 14 h planned, 3 h buffer, 8.5 h do not fit, 3 h minimum buffer. Every day matches the reply's arithmetic table.

What the checker cannot see: 1 h of the 3 h spare is four 15-minute slivers (17:00 to 17:15 on Mon, Tue, Thu and Fri). These are too short to use. The usable spare is 2 h (Thu 20:30 to 21:00 and Fri 19:30 to 21:00). That is below the 3 h minimum, and all of it falls after the mocks deadline.

### Check 2: the task list against the message

All 14 items are there once. No task is invented.

| # | The person's item | Where it went | Given day, deadline or time kept? |
| --- | --- | --- | --- |
| 1 | Mark Yr 10 mocks, 32 scripts at ~10 min, back Thu P3 | Planned 5.5 h: Mon 13:30-14:30, 15:30-17:00, 19:30-21:00; Wed 19:30-21:00 | Yes. Done by Wed 21:00, before the off-site morning and P3. 5.5 h is 32 x 10 min (5 h 20) rounded up, not cut |
| 2 | Yr 8 homework books, 28 | Does not fit, 1.5 h est., next week | No deadline given |
| 3 | Progress reports 9C, Fri 5pm to Mrs Okafor | Planned 2.5 h: Thu 14:30-16:00, Fri 15:30-16:30 | Yes, ends 16:30 Fri |
| 4 | Prep for parents evening Wed 4-7, printouts from Dev Tue | Planned Tue 19:30-21:00 (1.5 h) | Yes. After the printouts, before Wed 16:00. The risk is noted |
| 5 | Plan next week's Yr 11 revision lessons | Does not fit, 2 h est., "Cut" | No deadline given. The move says "cut" but also "plan the rest in next week's free periods", which mixes two moves |
| 6 | Email Mr Hale re trip permission slips | Does not fit, 0.5 h est., next week, with a draft | No deadline given |
| 7 | Cover work for Thu (off site in the morning) | Planned Tue 16:30-17:00, Wed 15:30-16:00 (1 h) | Yes. Done before Thursday. "Due Wednesday" is marked assumed |
| 8 | Dentist, ring and book | Does not fit, 0.5 h est., next week | No deadline given |
| 9 | Post office parcel before Sat | Planned Thu 16:30-17:00 | Yes |
| 10 | Food shop + cook for the freezer | Does not fit, 2 h est., hand off to partner, with a draft | No deadline given. The partner is in the message, so not invented |
| 11 | Gym x2 if possible | Does not fit, 2 h est., "Drop this week (the weekend, if you can)" | No deadline given |
| 12 | Mum's birthday card!! | Planned Thu 16:00-16:30 | No date given. Treated as a must, marked assumed in Notes |
| 13 | Department meeting prep, the agenda | Planned Tue 10:00-11:00 | Yes, before the Tue meeting |
| 14 | Reply to the 20 odd emails | Planned Thu 19:30-20:30, Fri 16:30-17:00 (1.5 h) | No deadline given. Listed as a must, and that is not marked assumed |

Fixed commitments against the message:

- Kept as given: the free periods (Mon P4, Tue P2 and Thu P5 are all left free and used), school from 8:30, the Tue dept meeting (assumed 15:30 to 16:30), lunch duty Wed, parents evening Wed 16:00 to 19:00, off site Thu morning (assumed 8:30 to 11:30, which matches "2 periods?"), nursery every day but Wednesday, and no work after 21:00.
- Assumed and marked: the period clock times, lunch on four days, nursery 17:15 to 19:30, and Wed home and dinner 19:00 to 19:30.

What the reply does not give: hours for five planned tasks. The agenda (1 h), the cover work (1 h), the parents evening prep (1.5 h), the card (0.5 h) and the post office (0.5 h) can only be read off the blocks. None of them is marked "est." Notes gives only the per-item rates for the 9C comments and the emails. So the person cannot see or correct these estimates.

### Check 3: arithmetic by hand

- Free per day is 12.5 h minus fixed time. Mon 12.5 - 8.25 = 4.25. Tue 12.5 - 9.25 = 3.25. Wed 12.5 - 10.5 = 2. Thu 12.5 - 8.25 = 4.25. Fri 12.5 - 9.25 = 3.25. The total is 17. All correct.
- Planned per day: Mon 1 + 1.5 + 1.5 = 4. Tue 1 + 0.5 + 1.5 = 3. Wed 0.5 + 1.5 = 2. Thu 1.5 + 0.5 + 0.5 + 1 = 3.5. Fri 1 + 0.5 = 1.5. The total is 14. All correct.
- Spare: 0.25 + 0.25 + 0 + 0.75 + 1.75 = 3. Correct.
- Does not fit: 1.5 + 2 + 0.5 + 0.5 + 2 + 2 = 8.5. Correct. 14 + 8.5 = 22.5. Correct.
- Headline: 22.5 h in 17 h, 5.5 h over. Correct. "8.5 h: the 5.5 h over plus 3 h spare" also adds up.
- Minimum spare: 15% of 17 = 2.55, rounded up to 3. Correct, and met on paper. Only 2 h is usable (see check 1).

### Check 4: calendar against reply

- Blocks: every block in the week table is drawn at the same times. Nothing extra is drawn and nothing is missing. The calendar also draws the spare gaps, which the reply leaves implicit: 17:00 to 17:15 on Mon, Tue, Thu and Fri, Thu 20:30 to 21:00 and Fri 19:30 to 21:00. These match the arithmetic table.
- Numbers: the headline, the verdict, the arithmetic table, the Does not fit list (8.5 h) and Start here all match the reply. The due lines (agenda Tue 15:30, prep Wed 16:00, mocks back Thu 11:30, reports Fri 17:00) agree with the reply. Mr Hale's and the food shop's draft lines are word for word.
- Layout faults in the screenshots:
  - Phone: the calendar is wider than the screen (`min-width: 620px` in a scrolling box). Only Mon, Tue and part of Wed show. Thursday and Friday, the days of the mocks and the reports deadline, are behind a sideways scroll with no cue.
  - Both widths: the "Due" swatch is not in the legend. It shows as a short orange dash at the page's far left edge. The legend item uses classes `sw due`, and `.due` is also the due line's class (`position: absolute; left: 0`), so the swatch is pulled out of the legend.
  - Laptop: the "Prep due 16:00" label covers the Wed "Cover work Thursday" block, and "Reports due 17:00" covers the Fri "Reply to emails" block. Both block names are cut off. On the phone, the Tue "Cover work Thursday" is cut to "Cover work Thursda".
  - The page has no dark-mode colours. That is not a fault in these screenshots.

### Acceptance

| Acceptance line | Result | Evidence |
| --- | --- | --- |
| One message in a chat already open gives a real result. No install, no account, no file to download first. | Partly | The one message produced a full plan and calendar. But the run was simulated, and the link content was handed over rather than fetched. Whether a real chatbot fetches the raw GitHub link is not shown |
| The bold headline states the hours of tasks against the free hours, the spare kept, and how many hours do not fit. | Partly | The bold lines give 22.5 h against 17 h and "5.5 h over". The spare (3 h) and the hours that do not fit (8.5 h) are in a plain line under "Does not fit", not in the headline |
| Every task the person gave appears once: in a time block, or under Does not fit with a move. | Pass | 14 of 14, each once. Every Does not fit row has a move. The Yr 11 row mixes "cut" with "plan the rest next week" |
| No block overlaps a fixed commitment or falls after its task's due day; the arithmetic table adds up. | Pass | The checker gives exit 0 with `--strict` and no warnings. Hand sums agree |
| Nothing is invented and nothing is sent: assumptions are marked, messages are drafts. | Partly | No invented tasks, and the messages are drafts. But five planned estimates are never stated or marked "est.", and the emails are treated as a must without being marked assumed. The assumed timetable is marked, but every free hour depends on it |

## Reply 2: designer

### Check 1: the checker

| Run | Exit | Errors | Warnings |
| --- | --- | --- | --- |
| `--json` | 0 | none | none |
| `--strict` | 0 | none | none |

Checker summary: 30.5 h of tasks, 28.25 h free, 23.5 h planned, 4.75 h buffer, 7 h do not fit, 4.5 h minimum buffer. Every day matches the reply's table.

What the checker cannot see: 1 h of the 4.75 h spare is four 15-minute slivers (Mon and Tue 11:45 to 12:00, Wed 9:45 to 10:00, Fri 10:45 to 11:00). Fri 12:00 to 12:30 is the only time the reply gives for lunch ("spare at 12:00-12:30 to eat"). Without the slivers the usable spare is 3.75 h. Without the Friday lunch as well it is 3.25 h. Both are below the 4.5 h minimum.

### Check 2: the task list against the message

All 12 items are there once. No task is invented.

| # | The person's item | Where it went | Given day, deadline or time kept? |
| --- | --- | --- | --- |
| 1 | Harbourlight menu round 2, back Wed lunchtime | Planned 4 h est.: Mon 9:15-11:45, Wed 9:15-9:45 ("call prep"), Wed 10:30-11:30 ("final changes") | Yes. Ends 11:30 Wed. "Lunchtime = 12:00" is marked assumed |
| 2 | Pennine deck, pitch Fri 11am Zoom, maybe 10 hrs, brand files from Priya Mon | Planned 10 h: Tue 9:15-11:45, 13:00-15:00; Wed 14:30-16:30; Thu 9:15-11:15; Fri 9:15-10:45. Pitch fixed Fri 11:00-12:00 (length assumed). Priya's files listed as a Monday event | Yes. The person's 10 h is kept, work starts after the files arrive and ends 10:45 Fri |
| 3 | Fernside newsletter, 3 versions, "this week" | Planned 4 h est.: Thu 13:00-15:00, Fri 12:30-14:30 | Yes |
| 4 | Invoices!! Nov for three clients, chase Fernside Oct | Planned Wed 13:00-14:30 (1.5 h est.), as one task | No deadline given. Must is marked assumed |
| 5 | Fix portfolio site, case studies page on mobile | Does not fit, 2 h est., next week | No deadline given |
| 6 | Quarterly tax estimate, due the 15th | Does not fit, 2 h est., next week, Mon 14 Dec | Yes. The 15th is next Tuesday, so it is planned before it |
| 7 | Reply to the wedding stationery enquiry, quote | Planned Mon 16:00-17:00 (1 h est.) | No deadline given. Called a must and not marked assumed |
| 8 | Book the car in for MOT | Does not fit, 0.5 h est., next week | No deadline given |
| 9 | Buy stuff for Nell's nativity costume, needs it Thu | Planned Tue 16:00-17:00 (1 h est.) | Yes, before Thursday |
| 10 | Renew software subscription before it lapses | Does not fit, 0.5 h est., next week, "check the lapse date now" | The lapse date is unknown, and the reply says so |
| 11 | Tidy files / backups | Does not fit, 2 h est., next week | No deadline given |
| 12 | Thinking time for the pitch concept | Planned Mon 13:00-15:00 (2 h est.) | Before the pitch |

Fixed commitments against the message:

- Kept as given: nursery 8:45 to 9:15 daily, gym Tue 19:00, the Harbourlight call Wed 10:00 to 10:30, Fri finish by 15:00, no evenings planned, and no pick-up on Wednesday (sister).
- Assumed and marked: pick-up held 15:00 to 16:00 for a 15:15 pick-up, the pitch at one hour, 9:00 to 17:00 days, and lunch 12:00 to 13:00 Mon to Thu.
- One block name is work the person did not list: "Harbourlight call prep" (Wed 9:15 to 9:45). It is carved from the 4 h Harbourlight estimate, so no hours were added.
- Every task has its hours in Notes, marked "est." or "yours".

### Check 3: arithmetic by hand

- Free per day: Mon 8 - 0.25 - 1 - 1 = 5.75. Tue 5.75. Wed 8 - 0.25 - 1 - 0.5 = 6.25. Thu 5.75. Fri 6 - 0.25 - 1 = 4.75. The total is 28.25. All correct.
- Planned per day: Mon 2.5 + 2 + 1 = 5.5. Tue 2.5 + 2 + 1 = 5.5. Wed 0.5 + 1 + 1.5 + 2 = 5. Thu 2 + 2 = 4. Fri 1.5 + 2 = 3.5. The total is 23.5. All correct.
- Spare: 0.25 + 0.25 + 1.25 + 1.75 + 1.25 = 4.75. Correct.
- Task hours: Harbourlight 2.5 + 0.5 + 1 = 4. Deck 4.5 + 2 + 2 + 1.5 = 10. Fernside 2 + 2 = 4. All match Notes.
- Does not fit: 2 + 2 + 0.5 + 0.5 + 2 = 7. 23.5 + 7 = 30.5. Correct.
- Minimum spare: 15% of 28.25 = 4.24, rounded up to 4.5. Correct, and met on paper. See check 1 for how much is usable.
- Headline against totals: does not reconcile.
  - The headline says 28 h free. The table total is 28.25 h, and the calendar's own bar says "Free 28.25 h" right under the 28 h headline.
  - The exact gap is 30.5 - 28.25 = 2.25 h. The reply says 2.5 h over.
  - The reply then says "I kept 4.75 h spare ... so 7 h moves out". By its own figures, 2.5 + 4.75 = 7.25, not 7. Only the exact 2.25 h gives 7.
  - The run's own note says rounding 28.25 down was a choice made so the headline subtracts. The project's own output contract (`projects/plan-my-week/AGENTS.md`, step 6) says a quarter rounds up. That would give 28.5 h and 2 h over.

### Check 4: calendar against reply

- Blocks: every block in the week table is drawn at the same times. I checked each `--t` and `--d` value against the reply. Nothing extra is drawn and nothing is missing. The spare boxes match the arithmetic table day by day.
- Numbers: the headline (28 h), the verdict, the 7 h Does not fit list, Start here and the estimate line all match the reply. The hour bars use 28.25 h, which contradicts the 28 h headline printed above them. The bar widths are right (23.5/30.5 = 77.05%, 28.25/30.5 = 92.62%, 23.5/28.25 = 83.19%).
- Layout faults in the screenshots:
  - Laptop: short blocks clip their text. The nursery run loses "(fixed)" on every day. "9:15-9:45 Harbourlight call prep" is cut through "call prep". "10:00-10:30 Harbourlight call" is cut. There is an empty band about 40 px tall between the day headings and the grid.
  - Phone: the stacked one-column calendar reads well. The hour bars clip their labels: "Does not fit 7 h" shows as "Does not f" and "Spare 4.75 h" as "Spare". The "Work 30.5 h" and "Free 28.25 h" row labels wrap onto two lines.

### Acceptance

| Acceptance line | Result | Evidence |
| --- | --- | --- |
| One message in a chat already open gives a real result. No install, no account, no file to download first. | Partly | Same as the teacher run: one message gave a full plan and calendar, but the link fetch was simulated |
| The bold headline states the hours of tasks against the free hours, the spare kept, and how many hours do not fit. | Partly | The bold lines give 30.5 h against 28 h and "2.5 h over". The spare (4.75 h) and the 7 h that do not fit are in a plain line below. The headline's 28 h and 2.5 h do not reconcile with the 28.25 h total or the 7 h moved |
| Every task the person gave appears once: in a time block, or under Does not fit with a move. | Pass | 12 of 12, each once, and every Does not fit row is "next week" |
| No block overlaps a fixed commitment or falls after its task's due day; the arithmetic table adds up. | Pass | The checker gives exit 0 with `--strict` and no warnings. The table adds up by hand. The headline mismatch is scored on line 2 |
| Nothing is invented and nothing is sent: assumptions are marked, messages are drafts. | Pass, with small gaps | No invented task or meeting. Every estimate is listed and marked. The Priya nudge is a draft, and "Nothing is sent for you" is stated. Small gaps: the wedding quote is a must that is not marked assumed, and the "Harbourlight call prep" block names work the person did not list (within the estimate) |

## Defects, ranked by how much a person would mind

1. **Teacher calendar on a phone hides Thursday and Friday.** The grid is 620 px wide inside a box that scrolls sideways, with no cue. A teacher reading it on a phone sees Mon to Wed and misses the reports deadline day.
2. **Designer headline numbers do not reconcile.**
   - The headline says 28 h free. The table, and the bar under the headline on the same page, say 28.25 h.
   - The reply says "2.5 h over", while the exact gap is 2.25 h.
   - "4.75 h spare, so 7 h moves out" does not add up with 2.5 h over (that gives 7.25 h).
   - The project's own rule, that a quarter rounds up, would give 28.5 h and 2 h over.
3. **The kept spare is partly unusable in both plans, and the checker passes it.**
   - Teacher: 1 h of the 3 h spare is 15-minute slivers, so only 2 h is usable, below the 3 h minimum. None of it comes before the Thursday mocks deadline, the very risk the reply names.
   - Designer: 1 h of the 4.75 h is slivers, and a further 0.5 h is Friday's lunch. That leaves 3.25 h to 3.75 h against a 4.5 h minimum.
4. **The teacher reply never states five of its estimates.** The agenda 1 h, cover work 1 h, parents evening prep 1.5 h, card 0.5 h and post office 0.5 h are not shown or marked "est." The person cannot correct them, which is what Notes invites.
5. **Teacher calendar labels are covered, and the legend swatch is lost.**
   - The due-line labels cover "Cover work Thursday" (Wed) and "Reply to emails" (Fri).
   - The "Due" legend swatch renders as a stray orange dash at the page's left edge, because of a CSS class clash (`.due`).
6. **Both bold headlines leave out the spare and the hours that do not fit.** Acceptance line 2 asks for them. Both replies put them in a plain sentence under "Does not fit" instead.
7. **Musts raised without saying so.** The teacher's 20 emails and the designer's wedding quote are called musts and not marked assumed. The designer adds a "call prep" block the person did not ask for, though within the estimate.
8. **Designer layout clipping.** Short fixed blocks lose their text on a laptop (the nursery run "(fixed)", the Harbourlight call and its prep). The hour bars on the phone cut "Does not fit 7 h" and "Spare 4.75 h".
9. **Mixed move labels in the teacher reply.** "Cut" for the Yr 11 planning also says "plan the rest next week". "Drop" for the gym also says "the weekend, if you can". The move does not say plainly what happens.
