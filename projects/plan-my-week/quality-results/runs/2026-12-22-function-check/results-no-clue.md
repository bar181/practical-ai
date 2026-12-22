# Check of replies D and E

**Verdict:** D is sound, with only small faults. E's sums are right, but it reads the person's day words as next week without saying why, and it flags only some of the risks that brings. The worst gap is that the bakery demo may be tomorrow.

All data here is invented test data.

## Faults, worst first

| # | Reply | Place | Fault | Why it matters |
| --- | --- | --- | --- | --- |
| 1 | E | Week choice, "Could be due now", Notes ("Week") | The message was sent on Wednesday 23 December at 14:00. The reply plans Mon 28 Dec to Fri 1 Jan and reads "wed", "thurs" and "fri" as days in that week. It warns that "by wed" may mean today and "expires fri" may mean 25 December. It does not give the same warning for "demo with them is thurs", which could be tomorrow, Thursday 24 December. It also says nothing about "invoices by fri" or "call with Jo before the demo". | The demo is the biggest item. If it is tomorrow, the 6 h checkout page and the Jo call cannot be done in time, and the person is not told. The warning covers two of the day words but leaves out the two that matter most. |
| 2 | E | Week choice | The rest of this week (Wed 14:00-16:00 and Thursday 24th, about 8 h if worked) is left unplanned. The only use of it is the suggestion to write the quote today. The reply never says why it planned next week instead of the rest of this one. | If any deadline is this week, the hours that could meet it are not used or even counted. |
| 3 | E | Headline | "19.5 h of work in 23 h of free time. It fits, with 5.5 h spare." Planning all 19.5 h would leave 3.5 h, not 5.5 h. The 5.5 h is spare because the 2 h About page is not planned, and a "Does not fit" section follows. | The headline mixes two sums and says "It fits" above a "Does not fit" table. The next paragraph explains, but a skim reader gets the wrong picture. |
| 4 | E | "Could be due now" | "Send a short version or tell them it comes Monday." The plan puts the quote on Tuesday 29 Dec, 13:00-15:00. | The person would promise a day the plan does not keep. |
| 5 | E | "The estimate that matters most" | If the checkout page takes 9 h, 2.5 h spare is left. That is under the reply's own 3.5 h minimum, and the reply does not say so. | Small: the sum is right, but it does not say the week is now below its own safety margin. |
| 6 | E | Holidays | The Notes say "I only counted 1 January and 25 December", but 25 December is not in the planned week. Thursday 31 December (New Year's Eve, the demo day) is not flagged as a possible short day, though the reply flags Monday 28th for the UK. The draft to the client says "hope you had a good Christmas" for someone whose country is unknown. | Small. Counting a day outside the week is confusing. The demo, plugin updates and reading all sit on a day many places close early. The greeting assumes Christmas. |
| 7 | D | "This rests on" and Oakridge fallback | The latest time for Dana's sheet is Thursday 16:00, and the fallback Oakridge booking is Thursday 15:00-15:30. That is Christmas Eve, and the same reply says many places close early on the 24th. | Small. Both are flagged elsewhere ("whether you're in on Thursday 24th"), but the latest-time figure assumes a full day the reply itself doubts. |
| 8 | D | Tue 14:00-14:30, Fernway intro call | The call is "not booked yet". The reply places it "(to arrange)" but gives no step or draft to arrange it, unlike the Dana and manager messages. | Small. In Christmas week, an unbooked call may not happen on Tuesday. |
| 9 | D | Monday 8:30-9:30 admin block | The block holds the Dana chase (0.5 h) and the Fernway typo (0.5 h). It also holds the message to the manager about Oakridge, which has no time of its own. | Trivial: it is a one-line message. |
| 10 | D | Notes, "Week" | "since today is Monday (assumed)". The message is dated Monday 21 December, so this is known, not assumed. | Trivial wording. |

## Checker exit codes

| File | Command | Exit code | Whose fault |
| --- | --- | --- | --- |
| D-plan.json | `check_plan.py D-plan.json --strict` | 0 | None. No warnings |
| E-plan.json | `check_plan.py E-plan.json --strict` | 0 | None. One warning: the About page is unplanned because it needs the client's copy. That warning is correct and always shown |
| E-plan.json without `needs` (side run, not saved as a deliverable) | same | 1 | The checker's rule, not the reply's fault. Without `needs`, the checker sees 2 h more spare than the minimum and says to plan the About page in. The reply says clearly it cannot start until the copy arrives, so it is right not to plan it |

How I typed things the format cannot hold exactly:

- Lunch and the Thursday 1:1 are `fixed` with `assumed: true`. "Leave at 5 sharp" is not a commitment, so it is left out. Friday is `null` in both plans (the assumed holiday).
- D: the Monday admin block is split into Dana 8:30-9:00 and the Fernway typo 9:00-9:30. The manager message has no time, so it has no block. Kestrel is typed `due: "thu"` and Oakridge `due: "thu"`, as the reply says. Dana is `due: "mon"`, Marco's notes `due: "tue"`. "Marco starts" is an event on Wednesday.
- E: the admin block is split into domain 13:00-13:30, invoices 13:30-14:30 and rebuild reply 14:30-15:00, to match the reply's hours. Domain, invoices and the reply are `due: "thu"`, as the reply says ("all by Thu 31 Dec"). The checkout page and Jo call are `due: "thu"` (the demo). The About page is in `does_not_fit` with `move: "ask"` and `needs: "the client's copy"`, the reason the reply gives. The demo is an event on Thursday.

## Items and sums

### D (account manager, week of Mon 21 Dec)

| Item in the message | In the reply | Hours | Placed | Due | Met |
| --- | --- | --- | --- | --- | --- |
| Hollis Foods deck | Once | 3 (theirs) | Mon 13-15, Wed 9-10 | Thu | Yes |
| Chase Dana | Once | 0.5 est. | Mon 8:30-9:00 | Mon (assumed) | Yes |
| Kestrel renewal | Once | 1.5 est. | Tue 8:30-10:00 | Fri, moved to Thu | Yes |
| Client emails | Once | 1 (theirs) | Mon 15-16 | None | Yes |
| Fernway intro call | Once | 0.5 (theirs) | Tue 14:00-14:30 | None | Yes |
| Fernway contract typo | Once | 0.5 est. | Mon 9:00-9:30 | None | Yes |
| Client tracker | Once | 2 (theirs) | Tue 10-12 | None | Yes |
| Expenses | Once | 1 (their 45 min, rounded up, said so) | Tue 13-14 | None | Yes |
| Marco notes | Once | 1.5 est. | Mon 10:30-12:00 | Tue (before Wed) | Yes |
| Oakridge booking | Once | 0.5 est. | Wed 8:30-9:00 | Thu | Yes |

Nothing invented, nothing missing. Total 12 h, 4.5 h estimated: both as stated.

| Day | Free (reply) | Free (mine) | Planned | Spare |
| --- | --- | --- | --- | --- |
| Mon | 6.5 | 8.5 - 1 meeting - 1 lunch = 6.5 | 5.5 | 1 |
| Tue | 7.5 | 8.5 - 1 lunch = 7.5 | 5 | 2.5 |
| Wed | 7.5 | 7.5 | 1.5 | 6 |
| Thu | 6.5 | 8.5 - 1 lunch - 1 1:1 = 6.5 | 0 | 6.5 |
| Fri | 0 | holiday | 0 | 0 |
| Total | 28 | 28 | 12 | 16 |

Headline "12 h of work in 28 h ... fits, with 16 h spare": right. Minimum spare 15% of 28 = 4.2 h, rounded up to 4.5 h: right. "Working Friday would add 7.5 h": right (8.5 h less lunch).

### E (web developer, week of Mon 28 Dec)

| Item in the message | In the reply | Hours | Placed | Due | Met |
| --- | --- | --- | --- | --- | --- |
| Checkout page | Once | 6 (theirs) | Mon 13-16, Tue 9-12 | Thu (demo) | Yes, if the demo is next week |
| Call with Jo | Once | 1 est. | Mon 9-10 | Before the demo | Yes, if the demo is next week |
| Booking app quote | Once | 2 est. | Tue 13-15 | Wed | Yes, if "wed" is next week |
| About page | Once | 2 est. | Does not fit (waits on copy) | None | Not planned, reason given |
| Nav bug | Once | 1 (theirs) | Mon 10:30-11:30 | None | Yes |
| Plugin updates, backups | Once | 2 (theirs) | Thu 9-11 | None | Yes |
| Domain renewal | Once | 0.5 est. | Wed 13:00-13:30 | Fri, moved to Thu | Yes, if "fri" is next week |
| Invoices | Once | 1 est. | Wed 13:30-14:30 | Fri, moved to Thu | Yes, if "fri" is next week |
| Sort receipts | Once | 1.5 est. | Wed 10:30-12:00 | None | Yes |
| Framework reading | Once | 2 (theirs) | Thu 13-15 | None ("if there's time") | Yes |
| Reply to rebuild enquiry | Once | 0.5 est. | Wed 14:30-15:00 | Thu (assumed must) | Yes |

Nothing invented, nothing missing. Total 19.5 h, 8.5 h estimated: both as stated.

| Day | Free (reply) | Free (mine) | Planned | Spare |
| --- | --- | --- | --- | --- |
| Mon 28 | 5.5 | 7 - 0.5 standup - 1 lunch = 5.5 | 5 | 0.5 |
| Tue 29 | 6 | 7 - 1 = 6 | 5 | 1 |
| Wed 30 | 5.5 | 5.5 | 3.5 | 2 |
| Thu 31 | 6 | 6 | 4 | 2 |
| Fri 1 | 0 | holiday | 0 | 0 |
| Total | 23 | 23 | 17.5 | 5.5 |

17.5 + 2 = 19.5: right. 5.5 / 23 = 24%: right. Minimum 15% of 23 = 3.45 h, rounded up to 3.5 h: right. "Working Friday would add 6 h": right. The headline is the fault (see fault 3).

## "If this happens" and latest-time figures

| Reply | Claim | Check |
| --- | --- | --- |
| D | Deck takes 5 h: extra 2 h go into Wed 10-12, nothing slips | Right. Wed 10-12 is spare and comes after the pricing hour. 14 h spare is left |
| D | Dana a day late (Wednesday evening): Thu 8:30-9:30 holds the 1 h pricing part, nothing slips | Right. Thu morning is spare |
| D | Latest Dana can send and still leave the hour: Thursday 16:00 | Right on the stated hours (Thu spare 15:00-17:00, leave at 17:00). It assumes a full Christmas Eve (fault 7) |
| D | Oakridge fallback: ask at the 1:1, book 15:00-15:30 Thursday | Right, the slot is spare |
| E | Checkout takes 9 h: extra 3 h in Tue 15-16, Wed 9-10, Wed 10:30-11:30; receipts move to Wed 11:30-12:00 and Thu 11-12; 2.5 h spare left | Right. Receipts keep 1.5 h. Spare left is Mon 0.5 + Wed 15-16 + Thu 15-16 = 2.5 h. Below the 3.5 h minimum, not said (fault 5) |
| E | Copy by Tuesday: Wed 15-16 and Thu 11-12 take the 2 h, 3.5 h spare left | Right: 5.5 - 2 = 3.5 h, exactly the minimum |
| E | If the quote is due today: 14:00-15:50 gives 1 h 50, 10 minutes to send, against a 2 h estimate | Right on a 16:00 finish. "Tell them it comes Monday" clashes with the Tuesday block (fault 4) |

## Facts check

| Fact | Reply | Right? |
| --- | --- | --- |
| Mon 21, Tue 22, Wed 23, Thu 24, Fri 25 December 2026 | D | Yes |
| 25 December 2026 is a Friday | D | Yes |
| 1 January 2027 falls in the week of 28 December and ends it | D, E | Yes (Friday) |
| Mon 28, Tue 29, Wed 30, Thu 31 Dec, Fri 1 Jan | E | Yes |
| 28 December 2026 is a Monday, so it is a valid `week_of` | E | Yes |
| "In the UK, Mon 28 Dec is also a bank holiday" | E | Yes. Boxing Day falls on Saturday 26th, so the substitute day is Monday 28th (England and Wales) |
| "Today is Wednesday" | E | Yes, 23 December |
| "Today is Monday (assumed)" | D | The date is known, so "assumed" is the wrong label (fault 10) |

### Holiday handling

- **D:** treats 25 December as an assumed holiday, says what working it would add (7.5 h), moves the Friday deadline to Thursday, warns that Dana, the manager, Kestrel and Oakridge may be off, flags Christmas Eve as a possible short day, and notes that next week's Oakridge visit ends on New Year's Day. Thursday is left fully spare. For an unknown country this is sensible. Each assumption is labelled, with its cost, and the plan works even if Friday is a working day. Nothing said about holidays is wrong.
- **E:** treats 1 January as an assumed holiday, which is close to universal, and says what working it adds (6 h). The UK example is correct. Faults: it says 25 December was counted though it is outside the planned week, it does not flag New Year's Eve (the demo day) as a possible short day, and it does not link the holiday to the bigger question of which week the person meant (faults 1, 2 and 6).
