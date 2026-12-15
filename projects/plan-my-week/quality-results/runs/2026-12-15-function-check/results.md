Function check of five Level 1 runs on 15 December 2026, by a Claude session that did not write the plans or read the instructions.

# Function check: two nurse runs, two teacher runs, one HR run

Every name in the messages is invented test data. This page uses roles. The week is 7 to 11 December 2026.

## How I checked

- For each run I read only the message, reply, note, calendar page and two captures, plus the plan format and the 14 December check. I did not open the instructions. The repository's general agent rules were in my context and the run notes mention some planning rules; I judged by neither.
- I transcribed each week as it stands into `NAME-plan.json` and ran the checker with `--strict` (`NAME-check-strict.txt`).
- I redid every sum in minutes, and every "if" figure by hand.
- I viewed all ten captures. I also measured the pages at 1280 px and 390 px for cut text, overlaps and column alignment.

## Transcription choices

1. Time a reply names as not counted, inside the drawn day, is a fixed "Not counted" block marked assumed. Later evenings and Sunday sit outside the window.
2. Breaks missing from the teacher tables are fixed, assumed. Combined blocks are split 30/30: parcel and card in teacher run 2, probation and flu jab in HR.
3. The steriliser engineer is an event in nurse run 1. Run 2 holds 14:00 to 15:00, so he is also fixed.
4. Inferred musts with no day are due Friday. "Ask for set time" is `ask`. HR's 8:10 to 8:30 on Wednesday is not counted.

## Results

True of all five: the checker exits 0 with no warnings; no item is lost or invented; every must is done on time and none slips; the calendar matches the reply; no name is cut or overlapping; the columns share one time scale; all five days are on the phone.

### Nurse run 1

| Check | Result |
| --- | --- |
| Headline, verdict | Right: 22.5 h in 9 h, 13.5 over, 1.5 spare, 15 to give |
| Table, estimates | Right: 7.5 h planned, 19.5 h estimated |
| "If" figures | Right: 8 h and 14.5 over without the meetings' time, or without staying on Friday; log can grow to 4.5 h. |
| Items | 14 of 14: 7 planned, 7 out. |
| Spare | Wednesday 13:30 and Friday 13:00 to 14:00. Last in the counted time, none before work |

### Nurse run 2

| Check | Result |
| --- | --- |
| Headline, verdict | Right: 22 h in 9 h, 13 over, 1.5 spare, 14.5 to give |
| Table, estimates | Right: 7.5 h planned, 19 h estimated |
| "If" figures | Right: 14 over without the meetings' time; a 5 h log has 4.5 h, 0.5 short. It never gives the figure for not staying on Friday: 8 h, 14 over, 0.5 spare |
| Items | 14 of 14: 7 planned, 7 out |
| Spare | As run 1 |
| Calendar | It shows the engineer at 14:00 only, not "any time after" |

### Teacher run 1

| Check | Result |
| --- | --- |
| Headline, verdict | Right, rounded: 21 h in 16 h 20, 4 h 40 over, 2 h 50 spare, 7.5 to give |
| Table, estimates | Right: 13.5 h planned, 15.5 h estimated |
| "If" figures | Evenings out, 11 over: right. Mocks at 15 minutes: 8 h against 6 h 40, 1 h 20 short, 6 scripts: right. 12.5 minute limit: right. Late printouts: wrong by 10 minutes (fault 4) |
| Items | 14 of 14: 8 planned, 6 out |
| Spare | Monday and Thursday 20:20, Wednesday 15:30, Friday 16:45 and 20:30. Always after the work |

### Teacher run 2

| Check | Result |
| --- | --- |
| Headline, verdict | Right, as run 1 |
| Table, estimates | Right: 13.5 h planned, 15.5 h estimated |
| "If" figures | Evenings out, 11 over, and after school out too, 17.5 over: right. Mocks at 12 minutes fit (6 h 24 of 6 h 40); at 13, 16 minutes short, two scripts: right. Late printouts: same 10 minute error |
| Items | 14 of 14: 8 planned, 6 out. Parcel and card share a block |
| Spare | Monday 20:30, Wednesday 15:30, Friday 16:05 and 20:30, plus two 5 minute scraps on Tuesday. Never before the work, scraps apart. Thursday has none, and it says so |

### HR run

| Check | Result |
| --- | --- |
| Headline, verdict | Right: 23 h in 30 h, 7 h spare, nothing out |
| Table, estimates | Right: 23 h planned, 10 h estimated |
| "If" figures | Drive costs 2 h 40, spare 4 h 20: right, but the words overstate it (fault 5). Policy at 8 h leaves 3 h, so 1.5 h slips to keep 4.5: right. Latest arrival and shortfall: 10 minutes out (fault 3) |
| Items | 14 of 14: 12 tasks, the wait kept with a message, the interview panel as the fixed Tuesday slot. Return to work interviews in two blocks |
| Spare | No outside hours counted. Monday and Tuesday last in the day. Wednesday and Thursday between blocks. **Friday 8:30 to 9:30 is before the work** |

## Faults, worst first

1. **Both nurse runs: the two main risks are never added together.** Each reply tells her everything with a deadline fits. If the meetings come out of desk time and she cannot stay on Friday, she has 7 h for 7.5 h of musts. Half an hour of a must slips and there is no spare. With only the meetings out, spare falls from 1.5 h to 0.5 h; neither says so.
2. **Nurse run 2: the parking permit waits until Wednesday.** She said "runs out thursday I think". The plan leaves one day's margin and does not tell her to check the date. Run 1 does it on Monday and tells her to check.
3. **HR: the latest time for the operations manager is 10 minutes out, with no reason given.** The pack is due at 12:00, but the reply counts Wednesday only to 11:50. By its own start of 8:30, the latest is **Tuesday 16:30, not 16:20**. If he sends at 17:00, Wednesday holds **3 h 30, not 3 h 20, and 30 minutes are short, not 40**. It errs on the safe side. The calendar repeats it.
4. **Both teacher runs: the late printouts figure.** The reply counts Wednesday 15:30 to 15:50. Its own table shows 15:30 to 16:00 free, so the slot holds **30 minutes, not 20, and 30 are short, not 40**.
5. **HR: "it only fits if nothing goes wrong" is too strong.** If the drives count, 4 h 20 is still spare, 16% of 27 h 20. It is 10 minutes under the rounded 4.5 h minimum.
6. **Teacher run 2: no lunch on Wednesday.** The duty fills the whole hour before a day that ends at 19:00, and the reply does not mention it. Run 1 keeps half an hour.
7. **HR: Friday's first hour is spare, before the work, unexplained.**
8. **Small.** Nurse run 1 drops her note that the crown fitting waits on the lab. Nurse run 2 offers no message for the dentist and no warning about a complaints time limit; run 1 has both. Both teacher runs count Friday 20:30 to 21:00; a spare half hour then is little use.

## Nurse run 1 against run 2

**Agrees:** 9 h free, 7.5 h planned, 1.5 h spare in the same two places; the same seven musts and seven items out, with the same moves; the log on Tuesday and Thursday; consumables first on Monday; the checklist on Friday.

**Moves:** the rota is 1.5 h or 1 h, which is the whole difference in work, over and "has to give". Desk time is after lunch (13:00) or before it (11:30). The permit is on Monday or Wednesday. The complaint draft is on Wednesday or Monday, so the dentist gets two days or four. The engineer is listed, or held for an hour.

## Teacher run 1 against run 2

**Agrees:** every headline figure, all 14 estimates, the bell times, the evenings counted, free time each day, the eight musts, the six items out with the same moves, 2 h 50 spare, the agenda first on Monday.

**Moves:** cover work is Tuesday evening or Tuesday period 2, so the mocks finish Tuesday 17:15 or 20:55. Spare is spread (Thursday 40 minutes, Friday 1 h) or mostly on Friday (1 h 40) with none on Thursday. Wednesday lunch is half an hour or none.
