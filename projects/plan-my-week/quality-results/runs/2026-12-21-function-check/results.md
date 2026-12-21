# Six week plans, checked

All six replies add up, and no item is lost. The faults are about judgement, mostly Christmas Day. For the UK person I would hand over **b1**.

## Faults, worst first

1. **a1 puts a must on Christmas Day.** The VAT return finishes Friday 25 December, 8:00 to 9:30. Debt chasing, a course and the website follow. It flags the date near the top, and its fallback works. But the main plan is the wrong one.
2. **a2 also counts Christmas Day as 6 h 50 free.** Its headline (4 h over) depends on it. The harm is smaller: every must is done by Wednesday.
3. **c1 leaves all 3 h of place cards to Wednesday**, "the only day for them". The message does not support that. The 34 residents are already known. Monday has 2.75 h spare, and Tuesday has 1.5 h after 3:30.
4. **d1 understates the "if you meant today" case.** It says the log means staying until 14:00. The induction checklist would also be due before Monday. Both take until 15:30. It also never offers today's desk time for next week's overload.
5. **b2 inflates the person's own numbers.** 45 min becomes 1 h, and 1 h 10 becomes 1.5 h. That adds 35 min. It says so.
6. **b2 takes the van to a garage on Monday** with no booking, though it is needed at 9:00 on Tuesday. It warns about this. The others only ring.
7. **c1 puts the attendance logs last**, on Friday afternoon. The person said "id rather not leave it", and Monday 1:30 to 3:00 is empty.
8. **a1, a2 and b1 never say Priya's job is on Christmas Eve.**

## Checker results

| Reply | Exit | Why |
|---|---|---|
| a1 | 1 | The format's fault. It wants 1.42 h of extra spare filled with barn work. It cannot know the job needs a clear day. |
| a2 | 1 | The same, with 1.08 h. |
| b1 | 0 | |
| b2 | 0 | |
| c1 | 1 | Mostly the format's fault. The oil change slips while 11.5 h is usable, but that is time at work, not at a garage. |
| d1 | 0 | |

There were no overlap, deadline or sum errors. I repaired nothing. The format allows one window a day, so I wrote two uncounted gaps as assumed commitments: b2 Wednesday 14:45 to 15:15, and d1 Wednesday 10:00 to 11:00. `encode.py` holds what I typed in.

## Items and sums

| Reply | Items, message / reply | Work | Free | Planned | Spare | Slips |
|---|---|---|---|---|---|---|
| a1, a2 | 14 / 14 | 22 h 55 | 19 h 05 | 14 h 25 | 4 h 40 | 8.5 h |
| b1 | 14 / 14 | 22 h 25 | 13 h 15 | 10 h 55 | 2 h 20 | 11.5 h |
| b2 | 14 / 14 | 24 h | 15 h | 12.5 h | 2.5 h | 11.5 h |
| c1 | 13 and the pie / 14 | 15.5 h | 26.5 h | 14.5 h | 12 h | 1 h |
| d1 | 14 / 14 | 23 h | 11 h | 9 h | 2 h | 14 h |

Nothing is lost or invented. Every day row, total and headline is right, allowing for stated rounding. "Van" becomes ringing a garage, or dropping it off in b2. All four say the repair is not counted.

**Deadlines.** All are met. In d1 this holds only if "Friday" means 11 December and "next monday" means the 14th. It asks near the top, which is right.

## "If this happens" and latest times

| Reply | Figure | Result |
|---|---|---|
| a1 | Friday off: 50 min spare, 2 h 05 for the VAT | Right, but 15 of the 50 min is the gap before the barn |
| a1 | Receipts 4 h, with or without Friday | Right |
| a2 | Friday off: 10.5 h over | Exactly 10 h 40. Fair rounding. |
| a2 | Receipts 4 h and Friday off: 1 h 25 slips | Right |
| b1 | Receipts 3 h or 4 h; Friday adds 7 h | Right |
| b2 | Receipts 4 h: no slots left. 5 h: 1 h short | Right. Monday's spare would cut that to 30 min. |
| c1 | Half of desk time lost: about 1 h over | 45 min over. Fair. |
| c1 | Cards take 6 h | Right, 15 min left |
| c1 | Denise, latest Wednesday 11:20 | Right |
| c1 | Rosa, latest Wednesday noon | An hour early. 1:00 works, with 3 h left before 5:00. Errs safe. |
| d1 | Meetings eat desk time: 13 h over | Right |
| d1 | Log takes 4 h or 5 h | Right |
| d1 | Dentist's OK, latest Friday 12:30 | Right, unless the log has used that half hour |

## Christmas week, side by side

Time counted as free:

| Day | a1 | a2 | b1 | b2 |
|---|---|---|---|---|
| Mon 21 | 0 h 30 | 0 h 30 | 0 h 30 | 1 h 30 |
| Tue 22 | 6 h | 6 h | 7 h | 7 h |
| Wed 23 | 5 h 45 | 5 h 45 | 5 h 45 | 6 h 30 |
| Thu 24, Christmas Eve | 0 | 0 | 0 | 0 |
| Fri 25, Christmas Day | **6 h 50** | **6 h 50** | 0 | 0 |
| VAT finishes | **Fri** | Wed | Wed | Wed |

What each tells them. All four flag Christmas Day, the dentist and the school pick-up.

| Point | a1 | a2 | b1 | b2 |
|---|---|---|---|---|
| Shops and suppliers may shut | wholesaler only | yes | yes | yes |
| Priya's is Christmas Eve | no | no | no | yes |
| Party is Boxing Day | no | no | yes | no |
| Monday 28 is a bank holiday | no | no | yes | yes |
| VAT is usually due on the 7th | yes | no | "check" only | yes |

**I would hand over b1.** It leaves Christmas Day alone and puts every must before it. It keeps the person's own numbers. It leaves two gaps of about an hour where the receipts could overrun. I would add b2's Christmas Eve line and VAT note. b2 is a close second, but uses 2 h 45 outside the person's hours. a2 is third: its order of work is sound. a1 is last.

## The other two weeks

**c1, Thanksgiving week.** Handled well. Thursday has no desk time. Calls and orders go before the holiday. It says some places may shut on Friday too. The person's own Friday stays normal, as they said.

**d1, 7 to 11 December.** No holiday. Desk time matches what she said. Nothing lands on football nights or Sunday. The log avoids the engineer and is handed over a day early.

## Facts

I found no wrong date or holiday. The unsupported claim that matters is c1's "only day". c1 also states a half hour break on Thursday as if given. The person described only a normal-day lunch.
