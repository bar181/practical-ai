Function check, round 2, 4 December 2026, by a Claude session that did not write the plans or read the instructions.

# Plan my week: function check of designer-4

Designer-4 is the same designer message, run in a fresh session on slightly revised instructions. The week planned is Monday 7 to Friday 11 December 2026. I checked it the same way as the first four runs (see `results.md`). I did not open INSTANT.md or SKILL.md.

## Result at a glance

| Run | Checker (strict) | Tasks kept | Headline | Verdict | Sums by hand |
| --- | --- | --- | --- | --- | --- |
| designer-4 | exit 0 | 12 of 12, none invented | 33 h of work in 30 h free | 3 h over, 8 h has to give | All add up |

The plan is in `out/designer-4/plan.json` and the checker output in `out/designer-4/check-strict.txt`. As before, I split the Wednesday admin block in the order named (invoices 1 h, quote 1 h, renewal 0.5 h), wrote the tax estimate as `due: "later"`, and wrote "cut to just the backups, next week" as `cut`.

## Sums by hand

- **Free.** Monday to Thursday: 8 h less 15 min nursery, 1 h lunch, and 30 min pick-up or the Wednesday call, so 6.25 h each. Friday: 6 h less 15 min nursery and the 1 h pitch, so 4.75 h. Total 29.75 h, shown as 30 h (a quarter rounds up).
- **Planned.** Monday 2 + 1.75 + 1.25 = 5 h. Tuesday 2.75 + 2.25 + 0.75 = 5.75 h. Wednesday 1.5 + 2.5 + 1 = 5 h. Thursday 2.75 + 2.25 + 0.5 = 5.5 h. Friday 0.75 + 2.5 + 0.5 = 3.75 h. Total 25 h.
- **Spare.** 1.25 + 0.5 + 1.25 + 0.75 + 1 = 4.75 h, which is 16%. The 15% floor is 4.46 h, so 4.5 h. All of it is in gaps of half an hour or more.
- **Does not fit.** 2.5 + 3 + 0.5 + 2 = 8 h. 25 + 8 = 33 h.
- **Per task.** Deck 5 + 1.5 + 2.75 + 0.75 = 10 h. Fernside 0.75 + 2.25 + 0.5 + 2.5 = 6 h. Harbourlight 1.75 + 1.25 = 3 h. Portfolio 0.5 planned plus 2.5 moved = 3 h.
- **Headline and verdict.** 33 less 30 is 3 h over. 30 less 5 spare is 25, plus 8 is 33. It adds up from the rounded figures. The headline says "5 h kept spare", the table 4.75 h, as in the earlier runs.

## Tasks

All 12 items are kept in the person's words. None is invented. The Friday pitch is drawn as a fixed meeting, as in every run. Two estimates are higher than in any earlier run: the portfolio fix and the tax estimate are 3 h each, where all three earlier runs gave 2 h. Both end up mostly in "Does not fit".

## This rests on

Present on the reply and on both calendar captures. It names three assumptions, each with a figure, and the estimate share:

1. A 1 h lunch Monday to Thursday. Without it, 34 h free and it only fits if nothing goes wrong. Checked: 29.75 + 4 = 33.75 h, shown as 34 h. 33 h is under 34 h but more than 34 less a 5.5 h spare.
2. Working 15:45 to 17:00 after pick-up. Stop at pick-up and it is 26 h free, 7 h over. Checked: 29.75 less 3.75 is 26 h. 33 less 26 is 7.
3. The "if desperate" evening hour, not counted. Four evenings would make 34 h free. Checked.
4. 23 of the 33 h are the model's estimates. Checked: everything but the 10 h deck.

**Does the assumption that moves the verdict most come first?** By the figures, yes, just. The lunch and the evening hours each move free time by 4 h, the pick-up by 3.75 h. Only the lunch, listed first, changes the verdict's word (from "over" to "fits only if nothing goes wrong"). But it is the least likely to happen: few people drop lunch entirely. The pick-up assumption, which the reply's own note calls "probably the likeliest to be true", comes second. A 30 minute lunch (32 h free, 1 h over) would be a more useful figure than no lunch at all.

## Calendar

- Headline, verdict and "This rests on" are at the top of both captures.
- Every block shows its time on both captures, including all the 30 minute blocks: the pick-ups, the Wednesday call, the spare at 14:45, 16:30 and 16:15, and the Friday portfolio fix. A browser check found no clipped or overflowing text and no horizontal scroll at 1280 or 390 pixels.
- Assumed blocks say "assumed": lunch, pick-ups, the pitch and the gym. Each day says "Hours 9:00-17:00 (assumed)".
- Legend: five of the six swatches sit next to their words. The "Outside your hours" swatch does not. On the laptop it sits at the far left edge of the page, flush against it, before "Must this week". On the phone it is drawn over the word, so the legend reads "Out[swatch]e your hours". The cause is a CSS rule for the hatched outside-hours area (`.off { position: absolute ... }`) that also matches the swatch (`.sw.off`). This is the same kind of fault as the "Due mark" swatch in designer-1 and designer-2.

## Defects, most important first

1. **A must goes into the doubtful after-pick-up time while daytime is left spare.** On Monday, 1.25 h of the Harbourlight changes (due Wednesday noon) are planned at 15:45 to 17:00, with a child just home. The same day leaves 11:15 to 12:00 and 14:45 to 15:15 empty as spare. Done in the daytime, the work would fit before pick-up, as in designer-1 and designer-2. Across the week, 2.5 h of musts sit after pick-up (Monday 1.25 h, Tuesday 0.75 h, Thursday 0.5 h).
2. **The verdict is the worst of all runs, but the planned week is the same as the others.** "3 h over" comes from raising the portfolio fix and the tax estimate to 3 h each, two tasks that go to next week anyway. The plan this week has 25 h of work and 4.75 h of spare, as in every designer run. A person reading "3 h over" next to another run's "fits only if nothing goes wrong" would think their week had changed when it has not.
3. **The "Outside your hours" legend swatch is detached.** It sits at the page's left edge on the laptop and covers the word on the phone.
4. **"This rests on" leads with the least likely assumption.** See above. It is right by the figures, but a person reads the first item as the main risk.
5. **Friday lunch eats the spare.** Friday gets no lunch. The notes say to eat in the 10:00 spare. I ran the checker with a 30 minute lunch at 10:00: it fails the spare floor (4.25 h kept, 4.5 h needed). The same fault was in designer-3.
6. **Small mismatches.** The headline's "5 h spare" against 4.75 h in the table. The tidy files move mixes "cut" and "next week". The MOT goes to next week while half an hour of the portfolio fix stays; the reply flags the swap.

## The spread across the four designer runs

| | designer-1 | designer-2 | designer-3 | designer-4 |
| --- | --- | --- | --- | --- |
| Work | 31 h | 29.5 h | 30.5 h | 33 h |
| Free (rounded) | 30 h | 30 h | 30 h | 30 h |
| Free (exact) | 29.75 h | 29.75 h | 29.75 h | 29.75 h |
| Planned | 25 h | 25 h | 25 h | 25 h |
| Spare kept | 4.75 h (5 h) | 4.75 h (5 h) | 4.75 h (5 h) | 4.75 h (5 h) |
| Does not fit | 6 h | 4.5 h | 5.5 h | 8 h |
| Verdict | 1 h over | Fits only if nothing goes wrong | 0.5 h over | 3 h over |
| Model's estimates | 21 of 31 h (68%) | 19.5 of 29.5 h (66%) | 20.5 of 30.5 h (67%) | 23 of 33 h (70%) |
| Fernside newsletters | 6 h | 4.5 h | 5 h | 6 h |
| Invoices and chase | 1 h | 1 h | 1.5 h | 1 h |
| Portfolio fix | 2 h | 2 h | 2 h | 3 h |
| Tax estimate | 2 h | 2 h | 2 h | 3 h |
| Software renewal | must, planned | not a must, moved | must, planned | must, planned |
| Work after pick-up | none planned, 3.75 h spare | none planned, 3.25 h spare | 2.5 h of musts | 2.5 h of musts |
| First item in "This rests on" | the 9:00 to 17:00 day and lunch, then after pick-up | the 17:00 finish | the day and after pick-up | the 1 h lunch |

**What drives the spread.** The free time does not vary: all four runs make the same assumptions and get 29.75 h free, 25 h planned and 4.75 h spare. The whole spread is in the model's estimates for four tasks. Eight of the twelve estimates are the same in every run. Work now ranges from 29.5 h to 33 h (3.5 h), wider than the 1.5 h across the first three runs. Designer-4 alone adds 2 h, from the portfolio fix and the tax estimate.

**Why it matters for the verdict.** Those four tasks are all ones that end up partly or wholly in "Does not fit". So the estimates that swing the headline are mostly for work that is not planned this week. The plan the person would follow is nearly the same in all four runs. The headline and verdict word are not.

**Against the earlier runs.** Older instructions gave free time from 28 h to 30 h, work from 29.5 h to 32 h, and verdicts from "only fits if nothing goes wrong" to "3 h over". The revised instructions fixed free time at 29.75 h. Work still spreads by up to 3.5 h, so the verdicts still run from "fits only if nothing goes wrong" to "3 h over".
