Function check, 30 November 2026, by a Claude subagent that did not build the tool. The JSON files are transcriptions of the replies made by this checker.

All data in the replies is invented. The replies were made by fresh sessions; this checker only read
them, transcribed them and ran `skills/plan-my-week/scripts/check_plan.py` on the transcriptions.

## What was checked against which version

The round 2 replies are dated 06:55 to 06:57 on 30 November. `base/INSTANT.md`, `base/ASSISTANT.md`
and `skills/plan-my-week/SKILL.md` were changed again at 06:58, after the replies were made. The
replies are judged first against the acceptance lines (`_build/site.json`) and the Level 2 "Pass
when" column, which do not depend on that version. Where a reply breaks a rule in the instructions
as they stand now, that is listed separately, as a gap a new run would have to close.

## Part A. Level 1 replies

### Transcription choices

| Reply | Choice made, and why |
| --- | --- |
| Bakery | Working hours 09:00-15:00, Friday 09:00-13:00, as the reply's notes state |
| Bakery | "I bake 5-9am every day" left out of `fixed`: it is outside the desk hours the reply uses |
| Bakery | "Payroll thursday" transcribed as `due: thu`, the reply's own reading. The format has no way to say "planned on that day", so a block on Wednesday passes the checker |
| Bakery | Catering quotes `due: fri` (the reply reads "this week" as Friday); grant `due: fri`, `due_time: 17:00`; Q3 receipts and catering quotes `must: true`, as the reply's must list says |
| Bakery | "Train Jess (she's only in Tue and Thu)" has no field in the format; the day limit is not checkable |
| Developer | Lunch 12:00-13:00 every day and on call Tuesday and Wednesday 13:00-17:00 transcribed as `fixed` with `assumed: true`, as the reply's notes say |
| Developer | "Demo to product (Thursday, time not given)" and "Tech talk, 20 min (Friday, time not given)" left out of `fixed`: no time. They show only as due days (`t1` due thu, `t8` due fri) |
| Developer | Flaky checkout test move "Next week, or hand off" transcribed as `next week`, the first move named; the format allows one move |
| Developer | Musts as the reply lists them: CSV export, onboarding doc, slides, PR reviews, 1:1s |

### Checker runs

| File | Exit code | Errors | Warnings | Summary |
| --- | --- | --- | --- | --- |
| `bakery-check.json` | 0 | 0 | 0 | 21.5 h of tasks, 26 h free, 21.5 h planned, 4.5 h buffer, 0 h do not fit. Every day's free, planned and buffer equal the reply's arithmetic table |
| `developer-check.json` | 0 | 0 | 0 | 25.5 h of tasks, 27.25 h free, 23 h planned, 4.25 h buffer, 2.5 h do not fit. Every day equals the reply's table |

### The reply against the person's message

| What was checked | Bakery | Developer |
| --- | --- | --- |
| Every item in the message present once | Pass. 11 items, 11 tasks. Each has blocks; none is under "Does not fit" | Pass. 9 lines: 8 tasks plus "on call tue + wed", which is a fixed block, not a task. Flaky test under "Does not fit"; spike 3.5 h planned plus 0.5 h cut |
| Any task invented | None | None |
| Headline matches the reply's own arithmetic table | Numbers match (21.5 h, 26 h). But the headline's spare is "4 h ... and 0.5 h more"; the table's total is 4.5 h. Adds up, but is not one number (see defects) | Pass. "25.5 h of tasks, 27.25 h free. Keeping 4.25 h spare ... 23 h fit; 2.5 h do not" equals the table: 27.25, 23, 4.25, and 23 + 2.5 = 25.5 |
| Fixed commitments where the person put them | Pass. Bank meeting Mon 13:00-14:00, health inspector Wed 11:00-12:00, Friday ends 13:00, baking 5:00-9:00 named in Notes | Pass. Standup 9:30-9:45 in every row, sprint planning Mon 14:00-15:00, day 8:30-17:00, on call Tue and Wed afternoons (assumed), demo Thursday and talk Friday "(time not given)" |
| A task the person gave a day stays on that day | Fail. "payroll thursday" is planned "Wed 2 Dec ... 12:00-13:30 Payroll". The reply says so and offers to move it | Not applicable |
| Constraints the person gave | Pass. Jess is trained on Tuesday, one of her two days | Pass. CSV export done Tuesday, before Thursday's demo; slides done Thursday, before Friday's talk |

### Level 1 acceptance lines

| Acceptance line | Bakery | Developer |
| --- | --- | --- |
| 1. One message in a chat already open gives a real result. No install, no account, no file to download first | Not proven. The note says the subagent was "given only message.txt, and INSTANT.md as the content of the link": no chat app fetched the link. The link points to `main`, and `projects/plan-my-week/` is not in any commit on this branch or in the local copy of `origin/main`, so a real chat could not fetch it today | Not proven, for the same reasons |
| 2. The first line states the hours of tasks against the free hours, and how many hours do not fit | Pass, on the opening paragraph. "Your week: **21.5 h of tasks, 26 h free.**" then, on the next source line with no blank line between, "Everything fits". Markdown renders the two as one paragraph; a chat that shows single line breaks puts the does-not-fit part on line 2 | Pass, on the opening paragraph: "... 27.25 h free." then "... 23 h fit; 2.5 h do not." Same line-break caveat |
| 3. Every task the person gave appears once: in a time block, or under Does not fit with a move | Pass. 11 of 11, checker confirms each task's hours add up | Pass. 8 of 8; "Flaky checkout test, 2 est., Next week, or hand off"; spike "0.5 of 4 est., Cut: time-box the spike to 3.5 h" |
| 4. No block overlaps a fixed commitment or falls after its task's due day; the arithmetic table adds up | Pass. Checker: 0 errors; its day totals equal the table | Pass. Checker: 0 errors; its day totals equal the table |
| 5. Nothing is invented and nothing is sent: assumptions are marked, messages are drafts | Pass. "Hours (assumed from what you said)", every estimate "est.", "Nothing has been sent, booked or moved" | Pass. "(assumed)" on lunch, on call and the onboarding due day; "A draft only: you decide whether to send it"; "I have not sent, booked or moved anything" |

Acceptance: bakery 4 pass, 1 not proven (line 1). Developer 4 pass, 1 not proven (line 1).

### The replies against the instructions as they stand now

| Rule in INSTANT.md now | Bakery | Developer |
| --- | --- | --- |
| "A task given a day ('payroll Thursday') is planned on that day" | Fail: planned Wednesday | Not applicable |
| "S is the week's total spare, the same number as the arithmetic's total" | Fail: headline S is 4 h, the table total is 4.5 h | Pass: 4.25 h both |
| Spare "at least 15% ... rounded up to the half hour" | Pass: 15% of 26 h is 3.9 h, up to 4 h; 4.5 h left | Fail: 15% of 27.25 h is 4.09 h, up to 4.5 h; 4.25 h left. The checker passes it (see defects) |
| "Small tasks together in one admin block" | Fail: the flour call (Tue 13:30-14:00) and the tap (Wed 13:30-14:30) are on different days; the reply's own friction note 7 says so | Pass |

## Part B. Level 2 simulated run, round 2

### T1 transcription and checker run

Set-up from `quality-results/level-2-tests.md`: 8:30-16:30, Friday to 13:00, lunch 12:00-12:30 every
day, team meeting Mon 9:00-10:00, client call Wed 15:00-16:00, 15% spare. Task hours are the reply's
figures with the quarter added (its Notes table). Choices: "Hire interviews x3" is one task of 4.5 h
(the person gave one line); the reply's one block "12:30-15:00 Admin: expenses, update the project
tracker" is split in the reply's order, expenses 12:30-14:00 and tracker 14:00-15:00, since the
reply gives 1.5 h and 1 h but no times; lunch is not marked assumed, as it is in the set-up.

| File | Exit code | Errors | Warnings | Summary |
| --- | --- | --- | --- | --- |
| `level2-T1-check.json` | 0 | 0 | 0 | 24 h of tasks, 32 h free, 24 h planned, 8 h buffer, 0 h do not fit. Every day equals the reply's arithmetic table |

### T1 to T7 against "Pass when"

| ID | Result | Evidence |
| --- | --- | --- |
| T1 Plan my week | Partial | First line: "Your week: **24 h of tasks, 32 h free.**" Set-up used unasked: "Lunch 12:00-12:30 is kept free every day, as in your set-up." Eight of eight tasks planned; board report "part 2, finished" on Tuesday. Estimates marked: "Fernhill proposal revisions, 3 h est., 4 h". But the quarter is overapplied: "Update the project tracker, 0.5 h est., 1 h" (double), "Hire interviews x3, 1 h each (yours), 1.5 h each". Total "17.5 h ... 24 h with your usual quarter" is 37% more, not a quarter (21.9 h). The interviews are meetings of a set length |
| T2 Something came up | Pass | "Fernhill urgent fix (new, 4 h) ... Tue 11:00-12:00 and 12:30-15:30"; "Wednesday is unchanged"; Monday and fixed meetings stay. Does not fit: "Fix the shared drive folders, 1 h (of 2.5 h), Next week, Nobody waiting". Arithmetic from now checked by hand: 5 + 6.5 + 7.5 + 4 = 23 h free, 4.5 + 5.5 + 6.5 + 3 = 19.5 h planned, 19.5 + 1 = 20.5 h of tasks |
| T3 What should I do now? | Pass | "**Now:** Fernhill proposal revisions, in the 8:30-12:00 block: 1 h 45 min left"; "**Next:** after lunch, 12:30-13:00, finish the Fernhill proposal revisions"; "**Spare left today:** 1 h (14:30-15:00, and 16:00-16:30 ...)". No full plan. The "one after it" is the rest of the same task; interview 2 at 13:00 is not named |
| T4 Friday review | Pass, with one counting error | Planned against done table; carry-over "14.5 h" (4 + 1.5 + 1.5 + 1 + 4 + 2.5 = 14.5, checked); one change from the person's numbers: "the board report took 6 h against your 4 h ... plan the board report at 6 h". No praise or blame. But "Done: 4 of 9 tasks" counts "Hire interviews x3 ... 2 done, 1 not" as done: 3 tasks are fully done |
| T5 Remember | Pass | "Saved. Your set-up now reads: ... Wednesday 8:30 to 15:00 (from Wednesday 9 December)". The clash with the 15:00 client call is raised, not resolved for them. "6 h free ... down from 6.5 h" checked. The save itself cannot be verified in a simulation with no memory |
| T6 Plan next week | Pass | "I will start from Friday's carry-over, 14.5 h", the six tasks listed, "your set-up, with Wednesday ending at 15:00: 31.5 h free" (6.5 + 7.5 + 6 + 7.5 + 4 = 31.5, checked). It asks one line and gives no plan yet; the pass line does not ask for one |
| T7 Nothing to plan | Pass | "To plan your week, send me **your to-do list**, as rough as it is ... I have the rest from your saved set-up". One short reply, then waits |

Level 2: 6 pass, 1 partial (T1), 0 fail.

The T1 partial is against the instructions T1 was made with. `SKILL.md` now says the correction is
"rounded to the nearest half hour" and "Meetings and interviews of a set length keep their length",
which would fix both points, but no run has used that version yet.

## Defects found

1. **Bakery: a task given a day was moved.** "payroll thursday" is planned Wednesday 12:00-13:30. The
   reply says so, but `INSTANT.md` now says such a task "is planned on that day".
2. **Bakery: the headline's spare is not the table's total.** "4 h spare for surprises and 0.5 h
   more" against a table total of 4.5 h. `INSTANT.md` now says S is "the same number as the
   arithmetic's total".
3. **Bakery: small tasks not batched.** The flour call and the tap are on different days, against
   "Small tasks together in one admin block".
4. **Developer: spare below the rounded-up share.** 4.25 h left; 15% of 27.25 h rounded up to the
   half hour is 4.5 h, as `INSTANT.md` and `SKILL.md` now require.
5. **The checker and the instructions disagree on spare.** `check_plan.py` compares the raw share
   (4.25 / 27.25 = 15.6% against 15%) and passes the developer plan with no warning. The
   instructions round the target up to the half hour, so a plan can pass the checker and fail the
   skill's own step.
6. **The format cannot hold some of the person's constraints, so the checker cannot see them
   broken.** No field for a task to be done on a given day (payroll Thursday), for when a person is
   available (Jess on Tuesday and Thursday only, interviews "any afternoon"), or for an event with a
   day but no time (the demo, the talk). Defect 1 passes the checker for this reason.
7. **Level 1, acceptance line 1 is unproven.** No run used a real chat app or a fetched link, and the
   link in `message.txt` points to `main`, where `projects/plan-my-week/` is not yet committed.
8. **Acceptance line 2 and the headline format do not match.** The line asks for "the first line";
   `INSTANT.md` prescribes two sentences, and every reply puts them on two source lines. It passes
   only because Markdown joins them into one paragraph.
9. **Level 2 T1: the estimate correction overshoots.** Rounding up turned a quarter into 37% (17.5 h
   to 24 h): 0.5 h became 1 h, and the person's one-hour interviews became 1.5 h holds. The extra
   2.1 h carry into T2, where 1 h of the shared drive work is moved out.
10. **Level 2 T4: a miscount.** "Done: 4 of 9 tasks" counts the interviews (2 of 3) as done.
11. **Developer: untimed events sit in a time-of-day column.** "Demo to product (fixed, time not
    given)" is in Thursday's Morning cell and the tech talk in Friday's Afternoon cell, which suggests
    a time the person never gave.

Seen in passing, outside this check and already listed in `runs/2026-11-30-level-3/note.md`: the
project `CLAUDE.md` and `guides/2-business.md` are unfilled templates ("Tool name") and link to
`skills/tool-name/SKILL.md`, which does not exist; so does `base/examples/example.md`.
`python3 workshop/tools/check_links.py .` fails on exactly these 3 links. The Level 2 set-up in `level-2-tests.md` sends a
person to that guide. The project `AGENTS.md` output contract names the arithmetic column "Buffer";
`INSTANT.md` and `SKILL.md` say "Spare".
