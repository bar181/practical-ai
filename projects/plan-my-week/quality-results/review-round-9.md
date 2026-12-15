Review round 9, 9 December 2026, by a Claude reviewer agent that did not build the tool.

# Quality review, round 9: Plan my week

The standard is `projects/agentic-process/base/LEVELS.md`. I read round 8's review and its remaining
fixes, the last commit (`a01a165`), and today's uncommitted changes to `INSTANT.md` and `SKILL.md`
with `git diff HEAD -- projects/plan-my-week/base projects/plan-my-week/skills`. I read the README,
`_build/site.json`, `ASSISTANT.md`, the skill, the guides and the Level 2 test scripts.

For Level 1 I read the one message, all three teacher replies and run notes, the HR reply and note,
and the separate function check in full with its four `--strict` outputs. I redid every day's free,
planned and spare figure in all four replies, every task's hours, every "latest the wait can end"
time and every "does not fit" total. I cut all eight captures into 700 to 800 pixel slices and
viewed the laptop captures whole and the phone captures in part, and read each calendar's grid
rules. For Level 2 I read the 8 December T1 that today's run continues, T2 to T6 and the run note,
and redid T2's, T4's and T6's arithmetic. For Level 3 I ran `test_scripts.py` (50 tests, OK) and
re-ran three of round 8's breaks (U1, Z3, Z4) on the current scripts. `check_project.py
projects/plan-my-week` says "layout ok" and `check_links.py .` finds 840 Markdown files with 0 broken
links, before this file. I wrote my break plans in my scratchpad, outside the repository, and wrote
only this file. A person has the last word.

## The builder's four claims

| Claim | Verdict | What I found |
| --- | --- | --- |
| 1. Level 1 text: hours set by a place are the working day and the time straight after is doubtful; periods given as a count spread evenly with a 20-minute break (assumed); one rule for "This rests on"; the wait line gives the latest time with enough free time left; grid columns in the stylesheet; half-hour blocks show time then name on one line; `INSTANT.md` cut to 1,397 words | In the text; most of it shows in the results | All six rules are in `INSTANT.md`, and the first four are mirrored in `SKILL.md`. `wc` gives 1,397 words, 69 fewer than round 8 and 4 below the 1,401 that round 8 asked to fold back under. The place rule works as written: all three teacher runs treat after school as doubtful, then count it under step 6 because the musts do not fit, so after school to 17:15 is now counted in every run (it was missing in round 8's round 2). The periods rule is followed in all three, but each run had to guess what the text does not say: 68-minute periods rounded to 65 and 70, whether the break is free (all three say not), and where lunch sits (12:10, 12:15 or 12:20). "This rests on" now leads with the right assumption in all four replies, with a figure, then the doubtful time left out with its hours. The latest-wait times hold arithmetically in all four, and run 2's fallback now fits (round 8's did not). Every phone view stacks with names whole. On the laptop, half-hour names are still cut in two of three teacher runs and in the HR run. All three teacher run notes say the evening rule and the limit rule pull different ways |
| 2. Level 1 runs: the teacher week three times on one text, the HR week once as a regression check, and a separate function check of all four | Done | Each folder says who wrote it and on what text; the three teacher messages are byte for byte the same. The function check read no instructions, transcribed all four weeks, ran `--strict` (exit 0 on all four) and found real faults, including one wrong risk figure in run 2 that I confirm (below). My sums agree with it on every day of all four replies |
| 3. Level 2: T2 to T6 re-run in one simulated session on today's skill, continuing the 8 December T1 | Done; all five pass | Verdicts below. With 8 December's T1 and T7 to T9, all nine scripts have now passed on the current skill or one whose changes do not touch them |
| 4. Level 3: no change today | Confirmed, and round 8's Level 3 fixes are in | `test_scripts.py` runs 50 tests, OK. The last commit (`a01a165`), made after round 8's text was written, closed round 8's checker gap and both export edges. I re-ran the breaks: U1 now warns, and fails under `--strict` ("working_hours: unknown key(s) weds"); Z3 and Z4 are refused with exit 2 and a clear message ("does not exist", "happens twice"). `METHOD` is gone, with the reason (`ORGANIZER` under RFC 5546) written in the script. A test across a clock change exists |

## My breaks

Round 8's breaks re-run on the current scripts, with small plans I built from the HR function-check
plan.

| Break | What it does | Result | Verdict |
| --- | --- | --- | --- |
| U1 | `working_hours` gets `"weds"`, a typo | Warning without `--strict`; exit 1 with `--strict` | Closed. The engineer guide's "as the schema does" is now true |
| Z3 | A block at 01:30 on Sunday 29 March 2026, `--tz Europe/London` (an hour that does not exist) | Exit 2: "does not exist in Europe/London: the clocks change then. Move the block, or leave --tz off" | Closed |
| Z4 | The same on Sunday 25 October 2026 (an hour that happens twice) | Exit 2: "happens twice" | Closed |
| Z4 without `--tz` | Floating times | Writes the event | As documented |

`--sequence` is still kept by hand. No calendar app has imported a file.

## Level 2, T2 to T6 against "Pass when"

| Test | Verdict | Evidence |
| --- | --- | --- |
| T2 Something came up | Pass | At Tuesday 11:00 the board report has 0.5 h left (Monday 2 h and Tuesday 8:30 to 11:00 of its 5 h). The fix is 3 h, 4 h with the quarter, all placed today: 11:00 to 12:00, 12:30 to 13:00, 14:00 to 16:30. Only two blocks move: the board report's last half hour to Wednesday 11:30 (still a day early) and the safety policy to Thursday. With interview 2 held at 13:00 that is the fewest moves possible. Fixed meetings stay. "Does not fit: nothing" is shown. It offers moving the interview as a choice, with a draft line, and a draft for the client. My sums agree: free from now 5, 6.5, 7.5, 4 (23 h); planned 17 h; spare 6 h; 15% of 23 h rounds up to 3.5 h. The 17 h of work adds up task by task |
| T3 What should I do now? | Pass | One answer: the client revisions block with 1 h 15 left, then the board report's last half hour, then "Spare left today: 2 h" at 12:30, 14:00 and 16:00. I count the same 2 h. No full plan |
| T4 Friday review | Pass | Planned 24.5 h (T1's 20.5 h plus the 4 h fix); done 12.5 h; carried over 12 h, and the six carried tasks add to 12 h. The one change comes from the person's numbers: 6 h against 4 h is half as long again, offered as one data point for reports only, applied only on a yes. No praise or blame. It ends with a "Next week starts with" block, then one line on where to paste it. It takes "Not done: the rest" over the replan's default that Monday's tracker block was done, which is right |
| T5 Remember | Pass | The whole set-up in one block, with the Wednesday change in "Days that differ". It says plainly it cannot save and where to paste. It flags that the 15:00 client call now falls after the finish, moves nothing, and drafts a line. It reissues the carry-over block with the change, which a new chat will need |
| T6 Plan next week | Pass | Starts from T4's carry-over and uses the Wednesday 15:00 finish without being told: Wednesday is 6 h free, not 6.5 h. My sums agree: free 6.5, 7.5, 6, 7.5, 4 (31.5 h); planned 12 h; spare 19.5 h; 11 of 12 h are estimates. It does not apply the offered reports change. Two small points: every estimate still shows the tie rule's jump ("Read safety policy 1 h est., 1.5 h", half as long again, not a quarter), and its "nothing else would slip unless they ran past about 18 h" is 18.5 h on its own figures |

Five of five pass, in simulation. The run note lists thirteen gaps it had to judge. The ones that
matter: whether the rest of a block in progress is still to do, whether a held "to arrange" slot can
move, which rule wins when "spare before the first deadline" cannot be met, and whether the spare
share after a replan is of the week or of the time left.

## The rubric

"AI cannot close" marks a limit no AI session can remove: no person has used it, no real chat app
has fetched the link (it resolves only after merge), Level 2 has not run on a real platform, and no
calendar app has imported a file. Everything else is the builder's to fix.

| Criterion | Target | Round 8 | Round 9 | Evidence |
| --- | --- | --- | --- | --- |
| Level 1: immediate value | 95 | 92 | 93 | Up one. Round 8's two main teacher faults are fixed: the phone calendar stacks with every name whole in all three runs, and after school is counted in every run, so the free time is steady (18 h 50, 17 h 55, 17 h 50 against 13.5 h and 17.5 h on 8 December). The verdict is steady in kind across three runs on one text: over, every must on time, the same five items moved, each with a message. The latest-wait figure holds in all four replies and run 2's fallback fits. Held below target because a teacher would still push back on the week: 8 to 9 h of evenings with a small child are lumped with after school in one figure, two runs plan work straight after a three-hour parents' evening, the latest time for the data office printouts is 20:00 or 20:30 at home, run 2 gets one risk figure wrong, run 3 contradicts the person on Thursday, and half-hour names are cut on the laptop in three of four calendars. The HR week is still good but has lost two touches round 8 praised. Builder can fix all of these. AI cannot close: a person's reaction |
| Level 1: zero configuration | 100 | 83 | 83 | Unchanged. One message, no install, provenance on every run. `INSTANT.md` is back to 1,397 words, the 7 December size, which round 7 also scored 83. All three teacher runs had to choose between two rules for evenings, so the text is not yet unambiguous on the commonest kind of non-office week. No chat app has fetched the raw link. AI cannot close the fetch |
| Level 2: practical business value | 90 | 89 | 90 | Up one, to target. T2 to T6 now pass on today's skill with every sum right, so round 8's second reason for holding it is closed. T2 is the best replan this tool has produced: the fewest moves, the board report still a day early, a choice and two drafts. Still open: the tie rule shows a 1 h estimate as 1.5 h every week. AI cannot close: a real Project |
| Level 2: personal assistant usability | 90 | 79 | 80 | Up one. T5 handles a set-up change that clashes with a fixed call well, and reissues the carry-over block so a new chat gets it; T6 then uses the change unasked. Held because round 8's two small mismatches are untouched (the standing instructions' first line still lists items in a different order from the skill; "Plan next week" still asks "anything new?" even after being told, by the skill's own rule) and the run note lists real gaps a person would hit (a block in progress, a held slot, the spare share after a replan). Every platform is still "simulated" or "not tested". AI cannot close |
| Level 3: engineering utility | 90 | 91 | 92 | Up one. Round 8's last checker gap is closed and I confirmed it: unknown keys inside `working_hours` and `from` warn, and fail under `--strict`, so the docs' schema-parity claim is now true. 50 tests pass. All four of today's Level 1 weeks transcribe into the format and pass `--strict`, so the format holds weeks with periods, evenings and split sites |
| Level 3: integration flexibility | 90 | 88 | 89 | Up one. Both export edges are closed: a local time that does not exist or happens twice is refused with a clear message (Z3, Z4), a test crosses a clock change, and `METHOD` was dropped with the reason written down, which is the honest choice. Left: `--sequence` is still kept by hand, and no calendar app has imported a file, with or without `--tz`. Builder can fix the first. AI cannot close the import |
| Differentiation between levels | 95 | 90 | 90 | Unchanged. A drawn, honest week from one message; a weekly capability whose nine scripts have now passed on the current skill in simulation; a format, checker and export a program can hold to the week's room, the musts' order and a time zone. Level 2 still never runs the checker, by design, and the levels' distinct value is still shown only by AI sessions |
| Consistency with the tool's purpose | 95 | 91 | 92 | Up one. Round 8's step 6 and step 9 conflict is settled into one rule, and the schema-parity claim is now true. Left: "a limit offers no hours" and "if they plainly work evenings, count two hours ending at their limit" still sit side by side, and every teacher run flagged it; the periods rule is school-shaped and leaves the break, lunch and rounding unsaid; `SKILL.md` says "collecting a child" where `INSTANT.md` says "a late-day pick-up"; the README picture and example are still the 30 November bakery run on a much older text; `site.json` still describes Level 2 as run "on three days (T1 to T9 on 2 December...)" and its quality line ends at round 8. Builder can fix all of these |

## Does each level deliver distinct, demonstrable value?

**Level 1: yes.** One message gives a teacher an honest answer they would not have worked out on a
Sunday night: even working after school and four evenings, the week is 3 to 4.5 hours over, these
five to seven things go, and here is the message for each. Three runs on one text agree on that. It
gives the HR manager a week that fits, with the one real risk (a wait on a colleague) given its
exact deadline and a nudge ready. It is now readable on a phone. It is not yet a week a teacher
would follow as drawn.

**Level 2: yes, in simulation.** All nine scripts have passed on the current skill: plan, something
came up, what now, Friday review, remember, plan next week, nothing to plan, carry-over in a new
chat and set me up. Today's T2 to T6 show the parts that make it a weekly capability rather than a
one-off: a replan that moves the least, a review that proposes one change from the person's own
numbers and waits for a yes, and a set-up change that flows into next week. The set-up living in a
real Project or Gem is still only described.

**Level 3: yes.** A format with a schema, a checker that guards the arithmetic, the musts' order,
the room left empty and now every key a person might mistype, a replan, and an export that lands at
the right hour in any time zone and refuses the hours a clock change makes doubtful. No regression
since round 8.

## Quality verdict on today's Level 1 results

I judge quality apart from function: all four runs pass function. The question is whether a person
would be glad of them.

**The teacher week is now useful and honest triage, and steady.** The first screen says what the
teacher half knows and needs to see in numbers: "On your three free periods alone (3.5 h) you are
18.5 h over", and even counting after school and evenings, 3 to 4.5 hours over. Every run then gives
the same five moves (the Year 8 books to next week, the trip email as a ready draft, the dentist to
next week, the food shop handed to the partner with a message, the gym dropped), each one sensible.
Every must is planned before its due point in all three runs, and the mock marking, the estimate
that matters most, is tested at 15 minutes a script in each. The phone view is a long but readable
column, one day at a time, with due marks beside the blocks. Run 1's laptop calendar is clean, every
name whole. That is a real step up from round 8.

**What a teacher would still push back on.** First: "Two hours every evening, four nights, with a
toddler?" All three runs lump after school (6.5 h in every run, very likely real) with evenings (8
or 9 h, the doubtful part) in one figure, and none shows the week with after school only. The
headline then says "19 h of free time" to someone whose own free time is 3.5 h, and every run's own
note says this reads oddly. Second: runs 1 and 3 plan work from 19:00 on Wednesday, the minute a
three-hour parents' evening ends at school; run 3 even notes that the drive home eats into it. Run 2
leaves that time spare, which is what a person would want. Third: "The data office won't be sending
anything at 8pm." The latest-wait line is right on the arithmetic and wrong for a colleague who keeps
school hours; only run 1 adds the useful advice (ask for them by Tuesday lunchtime). Fourth, one run
each: run 2 says 15-minute marking would leave the scripts "half an hour short", when Monday's 40
minutes of spare make it fit with 10 minutes left; run 3 puts the teacher off site for period 3,
when the mocks go back in period 3. Fifth: on the laptop, runs 2 and 3 cut half-hour names ("Dept
age", "Parents p", "Post offic", "Cover w", "Y11 rev", "9C rep"). None is cut to a single letter, so
the letter of the rule holds, but a person cannot read them.

**The HR week is still one a person would keep, a little less polished than round 8's.** The
arithmetic is right to the minute (30 h 20 free, 22 h 30 planned, 7 h 50 spare). "This rests on"
leads with the right risk, the operations manager's notes, with the exact latest time (Wednesday
9:00) and what it costs. It splits the hearing pack sensibly, so the witness statements that need
no one go first on Monday, and "Start here" points there. A nudge is drafted. But two touches round
8 praised are gone: it no longer tells the person the MOT, the prescription and the flu jab sit in
work time, and it no longer reminds them to get to the party by 18:00 from a warehouse 40 minutes
away. The latest time still leaves no minute to send the pack. On the laptop one name is hidden (the
party list), one is cut ("Chemis"), the Wednesday drive has no name, one due mark is unreadable, and
the legend swatch covers the "F" of "Fixed".

**Read as a person reads them:** the teacher week is now worth acting on for its verdict and its
moves, and worth reworking for its evenings. The HR week is worth keeping. The next gain is
separating likely time from doubtful time in the figures a person reads first.

## What changed since round 8

| Round 8 fix | Done? | What I found |
| --- | --- | --- |
| 1. Level 1 on a week set by a timetable, drawn on a phone | Mostly | Phone stacks with names whole in all four calendars. A place rule, a periods rule, one "This rests on" rule and an arithmetic latest-wait rule are in, and each shows in the results. The teacher week ran three times on one text. `INSTANT.md` is 4 words under the asked size. Left: the evening rule against the limit rule, evening wait times, the periods rule's gaps |
| 2. The checker's last schema gap and the export's edge times | Done | Closed in `a01a165`, after round 8 was written. I confirmed U1, Z3 and Z4. `ORGANIZER` settled by dropping `METHOD`, with the reason in the script. A clock-change test exists |
| 3. Level 2 rough edges, then T2 to T6 on today's skill | Half | T2 to T6 re-ran and all pass. The tie rule, the standing instructions' first line and "anything new?" after being told are unchanged |
| 4. A person, real platforms, the real link | Not done | AI cannot close |
| 5. Short names and the records | Partly | Half-hour blocks now show time then name on one line, and run 1's laptop is clean, but three of four laptop calendars still cut names. The README picture is still the 30 November bakery run |

## Remaining fixes, most important first

1. **Separate likely time from doubtful time in the teacher's week.** Settle the evening rule against
   the limit rule in one sentence (all three runs flagged it). When musts need doubtful time, count
   the time nearest their own hours first and show it as its own figure, so "This rests on" can say
   "after school 6.5 h, then evenings 8 h" and the person can see the week without the evenings.
   Consider showing it in the headline ("19 h of free time, 15.5 h of it outside school,
   assumed"). Count nothing straight after a long fixed commitment away from home, such as an
   evening event at work. Put the latest-wait time inside the waited-on person's likely hours, or
   say "before you leave on Tuesday". Have step 8 check the figure in "the estimate that matters
   most" too (run 2's was wrong). Fill the periods rule's gaps generically: breaks are not free,
   lunch sits mid-day, times round to five minutes. Re-run the teacher week three times to confirm.
   Builder can fix.
2. **Readable names on a laptop calendar.** Three of four laptop calendars cut half-hour names. Say
   that a half-hour block drops its "assumed" tag before it shortens its name, and that the block
   takes the column's full width. Fix the HR run's small faults with the same rules (a hidden name,
   a nameless drive, a due mark over hatching, a legend swatch over its words). Builder can fix.
3. **Settle the Level 2 rough edges carried from round 8, and today's run note.** Round so that "a
   quarter longer" never shows as half as long again on a 1 h task. Make the standing instructions'
   first line match the skill's order. Let "Plan next week" skip "anything new?" when the person has
   just said. Say in the skill whether the rest of a block in progress is still to do, whether a held
   "to arrange" slot may move, and whether the spare share after a replan is of the time left.
   Builder can fix.
4. **A person, real platforms, the real link.** A person runs T1 to T9 in a Claude or ChatGPT
   Project; Level 1 via the raw link once merged, read by a person who says whether they would use
   the week; `week.ics` and an update, with and without `--tz`, imported into one calendar app.
   These hold the lowest scores. AI cannot close.
5. **Keep the HR touches that went missing.** When personal errands land in working time, say so and
   what moving them frees. Leave a few minutes before a due time for sending. Remind the person of
   travel to an evening event. Builder can fix.
6. **Records.** Update `site.json`'s Level 2 note and quality line to today's runs and this round.
   Consider a recorded run on the current text for the README picture and example in place of the
   30 November bakery week. Align `SKILL.md`'s "collecting a child" with `INSTANT.md`'s wording.
   Automate `--sequence` from `--previous` if it is cheap. Builder can fix.

## Overall

**89 out of 100** (round 1: 73, round 2: 78, round 3: 83, round 4: 85, round 5: 86, round 6: 86,
round 7: 87, round 8: 88).

| Criterion | Target | Round 1 | Round 2 | Round 3 | Round 4 | Round 5 | Round 6 | Round 7 | Round 8 | Round 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Level 1: immediate value | 95 | 70 | 81 | 86 | 89 | 90 | 90 | 92 | 92 | 93 |
| Level 1: zero configuration | 100 | 75 | 80 | 83 | 83 | 83 | 83 | 83 | 83 | 83 |
| Level 2: practical business value | 90 | 78 | 77 | 82 | 85 | 86 | 86 | 88 | 89 | 90 |
| Level 2: personal assistant usability | 90 | 66 | 66 | 72 | 73 | 75 | 76 | 77 | 79 | 80 |
| Level 3: engineering utility | 90 | 80 | 86 | 88 | 89 | 89 | 90 | 90 | 91 | 92 |
| Level 3: integration flexibility | 90 | 76 | 79 | 85 | 85 | 85 | 85 | 85 | 88 | 89 |
| Differentiation between levels | 95 | 84 | 85 | 88 | 90 | 90 | 90 | 90 | 90 | 90 |
| Consistency with the tool's purpose | 95 | 72 | 75 | 79 | 86 | 88 | 89 | 90 | 91 | 92 |
| Overall | | 73 | 78 | 83 | 85 | 86 | 86 | 87 | 88 | 89 |

One criterion is more than 10 points below target: Level 1 zero configuration (17). Level 2
personal assistant usability is now exactly 10 below. Both are held mainly by what no AI session can
close: a real chat app fetching the link, and Level 2 in a real assistant. Level 2 practical business
value and Level 3 engineering utility meet their targets.

The builder did what round 8 put first. The teacher's phone calendar now works, the teacher week ran
three times on one text and the verdict holds steady in kind, and the latest-wait and fallback
figures hold. The checker's last gap and the export's edge times were closed and confirmed, and T2
to T6 pass on the current skill. Every criterion but two moves up one point, and the overall moves
one point, to 89. The teacher week is now honest triage a person would act on, but its free time
still leans on evenings shown as one figure with after school. The largest gaps are still the ones
no AI session can close: a person, a real chat app fetching the link after merge, and Level 2 in a
real assistant.
