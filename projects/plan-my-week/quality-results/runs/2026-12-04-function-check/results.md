Function check, 4 December 2026, by a Claude session that did not write the plans or read the instructions.

# Plan my week: function check of four runs

Four replies were checked: the designer message run three times in fresh sessions, and the teacher message once. The week planned is Monday 7 to Friday 11 December 2026.

I did not open INSTANT.md or SKILL.md. One disclosure: when I read the checker, the tool loaded the project's own `projects/plan-my-week/AGENTS.md` into my context without my asking. I judged each reply against what the person asked, not against that file.

## How I checked

1. I wrote each reply's week into `plan-my-week/1` JSON as the reply gives it, without fixing anything. Each is saved as `out/<run>/plan.json`. The strict checker output is in `out/<run>/check-strict.txt`.
2. I redid every sum by hand, day by day.
3. I counted the person's items against the reply's tasks.
4. I looked at both screenshots of each calendar, and ran a browser check for page overflow and clipped text.

Choices I had to make while transcribing (none changes a sum):

- Where a reply puts several tasks in one block ("Admin: invoices, quote, renewal"), I split the block in the order named, at the hours the reply gives each task.
- Gym on Tuesday has no length in designer-1. I wrote 19:00 to 20:00. It sits outside working hours, so it changes nothing.
- The tax estimate (due Tuesday 15th) is `due: "later"`. The nativity costume is due Thursday, as the person said.
- Designer-3's tidy files move ("cut to a 30-minute check, next week") is written as `cut`.

## Results at a glance

| Run | Checker (strict) | Tasks kept | Headline | Verdict | Sums by hand |
| --- | --- | --- | --- | --- | --- |
| designer-1 | exit 0 | 12 of 12, none invented | 31 h of work in 30 h free | 1 h over, 6 h has to give | All add up |
| designer-2 | exit 0 | 12 of 12, none invented | 29.5 h in 30 h | Fits only if nothing goes wrong, 4.5 h moved | All add up |
| designer-3 | exit 0 | 12 of 12, none invented | 30.5 h in 30 h | 0.5 h over, 5.5 h has to give | All add up |
| teacher-1 | exit 0 | 14 of 14, none invented | 23 h in 24.5 h | Fits only if nothing goes wrong, 3 h moved | All add up |

## designer-1

**Sums.** Free per day: Monday to Thursday 8 h less 15 min nursery, 1 h lunch, and 30 min pick-up or the Wednesday call, so 6.25 h each. Friday 6 h less 15 min nursery and the 1 h pitch, so 4.75 h. Total 29.75 h, shown as 30 h (a quarter rounds up). Planned 5 + 5 + 5.75 + 5 + 4.25 = 25 h. Spare 4.75 h, which is 16% (the 15% floor is 4.46 h, so 4.5 h). Does not fit 1.5 + 2 + 0.5 + 2 = 6 h. 25 + 6 = 31 h. Verdict: 31 less 30 is 1 h over. 30 less 5 spare is 25, plus 6 is 31. It adds up from the rounded figures. Every task's hours add up: the deck is 5 + 2.25 + 2.75 = 10 h, Fernside 2.25 + 3.75 = 6 h.

**Tasks.** All 12 items kept in the person's words. The pitch on Friday is drawn as a fixed meeting, not a task: that is from the list, not invented.

**This rests on.** Present on the reply and the calendar. It names the 9:00 start, 17:00 finish, 1 h lunch and the work after pick-up, with figures: without the after-pick-up time, 26 h free and 5 h over (checked: 3 days of 1.25 h is 3.75 h); with a 30 minute lunch, 32 h and it only fits if nothing goes wrong (checked: 31.75 h rounds to 32 h). It says 21 of the 31 h are its estimates (checked).

**Calendar.** Headline and "This rests on" are on both captures. Legends sit inside the page. Assumed blocks say "assumed".

**Defects, most important first**

1. Most of the spare sits in the hour the reply itself doubts. 3.75 of the 4.75 h spare is 15:45 to 17:00 after school pick-up, with a child just home. If that time is not usable, the week has 1 h of spare, on Wednesday and Friday, around the two deadlines. The reply says the verdict becomes 5 h over, which is honest, but the plan's cushion is mostly in that doubtful time.
2. On the laptop capture, the four school pick-up blocks hide their time. The text is centred in a short block and overflows, so "15:15-15:45" is cut off and "length assumed" shows as "length". The Wednesday 16:30 to 17:00 spare has its time overprinted. The phone capture shows them correctly.
3. The legend's "Due mark" swatch is not beside its label. It sits alone at the right edge of the page on both captures. The cause is a CSS class shared by the swatch and the due marks (`.due` sets `position:absolute; right:3px`).
4. "You are 1 h over" next to "6 h has to give" can read as a contradiction at a glance. The sum is right (1 h over plus 5 h spare), but a person sees two different numbers for what does not fit.
5. The headline says "5 h kept spare", the table says 4.75 h. It is the rounded figure, but the two do not match on the page.
6. Friday has no lunch: the pitch runs 11:00 to 12:00, then a 2.5 h block. The reply says so.
7. The MOT goes to next week while half an hour of the portfolio fix stays. The reply flags the swap if the MOT expires soon.

## designer-2

**Sums.** Free per day is the same as designer-1: 29.75 h, shown as 30 h. Planned 5 + 5 + 5.5 + 5.5 + 4 = 25 h. Spare 4.75 h (16%). Does not fit 1.5 + 0.5 + 0.5 + 2 = 4.5 h. 25 + 4.5 = 29.5 h. Verdict: 29.5 h is under 30 h, but less than the 5 h spare, so "fits only if nothing goes wrong" is right. 30 less 5 plus 4.5 is 29.5. Per task: deck 2.75 + 2.25 + 2.75 + 2.25 = 10 h, Fernside 3 + 1.5 = 4.5 h, portfolio 0.5 + 1.5 = 2 h, tax 0.5 planned plus 1.5 moved.

**Tasks.** All 12 kept, none invented.

**This rests on.** Present on the reply and calendar. It names a 17:00 finish, 30 minute pick-ups and the estimates, with one figure: a 16:45 finish, 45 minute pick-ups or estimates 1 h long each make it 0.5 h over (checked: 28.75 h rounds to 29 h; 29 h; 30.5 in 30). It says 19.5 of 29.5 h are its estimates (checked).

**Calendar.** Headline and "This rests on" on both captures. Every block shows its time. Assumed blocks say "assumed".

**Defects, most important first**

1. "Renew software subscription before it lapses" goes to next week, while 2 h of the portfolio fix (no deadline) and half an hour of next week's tax are planned. A lapse is a real cost, and it is a 30 minute job. The other two runs kept it as a must. If the renewal is marked a must, the strict checker fails this plan: "musts go in first". The reply only says "if it lapses before Monday, swap it".
2. "This rests on" does not name the biggest assumption with its figure. All three designer runs count 15:45 to 17:00 after pick-up as work time (3.75 h). Without it this plan has 26 h free and is 3.5 h over. The reply gives only the smaller 16:45 case.
3. 3.25 of the 4.75 h spare is after pick-up on Monday, Tuesday and Thursday, the same doubtful time.
4. The legend's "Due time" triangle sits alone at the right edge, not beside its label, on both captures. Same CSS cause as designer-1.
5. Headline "5 h spare" against 4.75 h in the table.
6. Friday has no lunch hour; the reply says to eat after the pitch.

## designer-3

**Sums.** Free 29.75 h, shown as 30 h. Planned 5 + 5.5 + 5.5 + 5.5 + 3.5 = 25 h. Spare 4.75 h (16%). Does not fit 1 + 2 + 0.5 + 2 = 5.5 h. 25 + 5.5 = 30.5 h. Verdict: 30.5 less 30 is 0.5 h over. 30 less 5 plus 5.5 is 30.5. Per task: deck 2 + 1.25 + 1.25 + 1.5 + 2.75 + 1.25 = 10 h, Fernside 1 + 1.5 + 1.25 + 1.25 = 5 h, admin 2 h = invoices 1.5 + renewal 0.5.

**Tasks.** All 12 kept, none invented.

**This rests on.** The fullest of the three. It names the 9:00 to 17:00 day, the 3.75 h after pick-up, the 1 h lunch and 1 h pitch, and says 20.5 of 30.5 h are estimates (checked). Figures: without after-pick-up time, 26 h free, 4.5 h over, and even the musts do not fit (checked: musts are 24 h; 26 h less a 4 h spare is 22 h). With the "if desperate" evening hour, 30.75 h and it just fits.

**Calendar.** Headline and "This rests on" on both captures. Legend inside the page and correct. Every block shows its time. Assumed blocks say "assumed".

**Defects, most important first**

1. The Friday spare doubles as lunch. The notes say "the spare after the pitch is your break" (12:00 to 12:45). If that 45 minutes is lunch, the spare is 4 h, below the 4.5 h floor. I ran the checker with that lunch added: it fails ("buffer is 4 h ... 4.5 h").
2. 2.5 h of musts are planned in the doubtful after-pick-up time: the deck on Tuesday 15:45 to 17:00 and Fernside on Thursday 15:45 to 17:00. The reply discloses it well, but it is the riskiest place to put the pitch deck.
3. The tax estimate, due Tuesday 15th, goes to next Monday with "Nobody waiting", while an hour of the portfolio fix is planned on Friday. The notes suggest the swap.
4. On the laptop capture, the Wednesday due label is clipped to "Harbourlig due 12:00". On the phone, one pick-up block's "length assumed" is cut at the bottom.
5. Headline "5 h spare" against 4.75 h in the table.
6. "Cut ... next week" for tidy files mixes two moves.

## teacher-1

**Sums.** The working window is 8:30 to 21:00 (12.5 h). Monday: teaching 3.5 + lunch 1 + teaching 1.5 + nursery 0.5 = 6.5 h fixed, 6 h free. Tuesday: 1.25 + 2.25 + 1 + 1.5 + 1 (dept meeting) + 0.5 = 7.5 h, 5 h free. Wednesday: 4.5 + 1 (duty) + 1.5 + 3 (parents' evening) = 10 h, 2.5 h free. Thursday: 2.25 (training) + 2.25 + 1 + 0.5 (school to 15:30) + 0.5 = 6.5 h, 6 h free. Friday: 4.5 + 1 + 1.5 + 0.5 = 7.5 h, 5 h free. Total 24.5 h. Planned 4.75 + 4.25 + 2 + 4.5 + 4.5 = 20 h. Spare 4.5 h (18%; the floor is 15% of 24.5 = 3.7 h, so 4 h). Does not fit 1 + 2 = 3 h. 20 + 3 = 23 h. Verdict: 23 h is under 24.5 h but more than 24.5 less 4 h, so "fits only if nothing goes wrong" is right. 24.5 less 4.5 plus 3 is 23. Per task: mocks 2.75 + 1 + 0.75 + 1 = 5.5 h, reports 1 + 2 = 3 h, emails 1 + 0.5 = 1.5 h, Y11 0.75 + 1.25 = 2 h.

**Tasks.** All 14 kept. "Food shop + cook" is kept as one task: the shop is planned, the cooking is handed off with a draft line to the partner. Nothing invented. Teaching, lunch and period times are drawn as fixed time and marked assumed where the person did not give them.

**School 8:30 to 3:30.** Nothing of school ends before 15:30. On Monday, Tuesday, Wednesday and Friday, teaching runs to 15:30. On Thursday, 14:00 to 15:00 is the person's own free period 5 (9C reports), and 15:00 to 15:30 is held as "School (fixed)". No block plans anything else between 15:00 and 15:30 on any school day. The free periods (Monday P4, Tuesday P2, Thursday P5) are used for work, which is the person's own time.

**This rests on.** Present on the reply and calendar. It names the evening work to 21:00, the period times, a 1 h lunch and a 30 minute nursery run. One figure: if 17:45 to 19:30 goes on the child, free time is 17.5 h and the week is 5.5 h over (checked: 1.75 h on four days is 7 h). It says 17.5 of 23 h are its estimates (checked; the mocks count as the person's, 32 x 10 min).

**Calendar.** Headline and "This rests on" on both captures. Legend inside the page. Every block shows its time. Assumed blocks say "assumed", "time assumed", "start assumed" or "end assumed".

**Defects, most important first**

1. The plan only fits because 17:45 to 21:00 counts as work time on four evenings with a small child at home, and no time is set for tea or bedtime. Monday has 2.75 h of marking from 17:45 straight through to 20:30. The person said "try not to work after 9pm", so some evening work is theirs to give, but the reply's own figure shows the week is 5.5 h over without the early evening. The headline is built on the most hopeful reading.
2. Wednesday runs from 8:30 to 21:00 with one 30 minute gap: teaching, lunch duty, teaching, parents' evening to 19:00, then cover work and emails to 21:00. The cover work is needed by Thursday 8:30, so it cannot slip.
3. "This rests on" gives a figure only for the evening. The 1 h lunch, the assumed period times and the nursery run have none. A 40 minute lunch, for example, would add about 1.3 h of free time across the four days with a lunch break.
4. Thursday's training is assumed to end at 10:45. If it runs into period 3, the mocks handback clashes. The reply marks it "end assumed" but does not name the risk.
5. On the calendar, Thursday's "School 15:00-15:30" and the teaching blocks come from assumed period times but are not each marked assumed. A line above the calendar says period times are assumed.

## The spread across the three designer runs

| | designer-1 | designer-2 | designer-3 |
| --- | --- | --- | --- |
| Work | 31 h | 29.5 h | 30.5 h |
| Free (rounded) | 30 h | 30 h | 30 h |
| Free (exact) | 29.75 h | 29.75 h | 29.75 h |
| Planned | 25 h | 25 h | 25 h |
| Spare kept | 4.75 h (shown as 5 h) | 4.75 h (5 h) | 4.75 h (5 h) |
| Does not fit | 6 h | 4.5 h | 5.5 h |
| Verdict | 1 h over | Fits only if nothing goes wrong | 0.5 h over |
| Model's estimates | 21 of 31 h (68%) | 19.5 of 29.5 h (66%) | 20.5 of 30.5 h (67%) |
| Fernside newsletters | 6 h | 4.5 h | 5 h |
| Invoices and chase | 1 h | 1 h | 1.5 h |
| Software renewal | must, planned | not a must, moved | must, planned |
| Main assumptions | 9:00 to 17:00 Mon to Thu, 9:00 to 15:00 Fri; 1 h lunch Mon to Thu, none Fri; 30 min pick-up; 1 h pitch; work after pick-up counted (3.75 h); evening hour not counted | Same | Same |

**What drives the spread now.** The free hours no longer vary. All three runs made the same assumptions and got 29.75 h free and 25 h planned. Nine of the twelve estimates are the same in every run. The whole spread comes from two of the model's estimates: the Fernside newsletters (4.5 to 6 h) and the invoices (1 to 1.5 h). That is a 1.5 h range in work. Because work and free time sit within 1 h of each other, that range is enough to move the verdict across the line between "over" and "fits only if nothing goes wrong".

**Against the earlier runs.** Earlier, free time ranged from 28 h to 30 h and work from 29.5 h to 32 h, with verdicts from "only fits if nothing goes wrong" to "3 h over". Now free time is fixed at 29.75 h, work ranges from 29.5 h to 31 h, and verdicts run from "fits only if nothing goes wrong" to "1 h over". The spread is smaller, but the verdict word still changes between runs.

**The assumption that matters more than the spread.** Every run counts 3.75 h after school pick-up (15:45 to 17:00, Monday, Tuesday, Thursday) as work time. Without it, all three are 3.5 to 5 h over. Designer-1 and designer-3 give that figure. Designer-2 does not. The runs agree with each other, but they agree on a guess the person did not make.

## Files

- Plans: `out/designer-1/plan.json`, `out/designer-2/plan.json`, `out/designer-3/plan.json`, `out/teacher-1/plan.json`
- Checker output: `out/<run>/check-strict.txt`, all exit 0
- Two "what if" checks, not part of any run: designer-2 with the renewal marked a must fails "musts go in first"; designer-3 with Friday's 12:00 to 12:45 spare taken as lunch fails the spare floor (4 h kept, 4.5 h needed).
