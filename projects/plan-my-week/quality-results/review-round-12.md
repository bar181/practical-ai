Review round 12, 14 December 2026, by a Claude reviewer agent that did not build the tool.

# Quality review, round 12: Plan my week

The standard is `projects/agentic-process/base/LEVELS.md`. I read round 11's review and its remaining
fixes, the commit that followed it (`ea2de8c`, 11 December), and today's uncommitted changes with
`git diff`: `base/INSTANT.md` and `skills/plan-my-week/SKILL.md`. I read the README,
`_build/site.json`, `ASSISTANT.md`, the skill, the guides, `quality-results/README.md` and
`runs/2026-12-11-level-3/recheck.md`.

For Level 1 I read the teacher message, all four replies and notes, the HR message, reply and note,
and the function check in full. The function check covered runs 1 to 3 and HR, not run 4. For run 4
I redid every day's free, planned and spare figure by hand, each task's blocks against its hours,
the "Does not fit" total, the headline, the verdict and every "if this happens" figure. I then wrote
run 4 as `plan-my-week/1` JSON, starting from the function check's run 2 file (run 4 uses the same
bell times), and ran `check_plan.py --strict` on it: exit 0, with the same daily figures as mine. I
kept that file in my scratchpad, not in the project. I also re-ran `--strict` on the function
check's four plans (all exit 0) and `test_scripts.py` (52 tests, OK). I cut all ten captures into
slices and viewed both captures of run 4, the laptop captures of runs 1, 2 and 3 and HR, and the
phone captures of run 3 and HR. Level 2 and the Level 3 agent check were not re-run today, and I
did not re-run them. I wrote only this file. A person has the last word.

## The builder's claims

| Claim | Verdict | What I found |
| --- | --- | --- |
| 1. Musts agree: in `INSTANT.md` step 4, "!!" counts as the person saying so, and work needed before next week starts is due Friday; the skill says the same, with "must" and "need" as well | In the text; shows | The birthday card ("!!") and Year 11 planning are musts in all four teacher runs. On 11 December each flipped. The emails still flip: a must in run 3 ("people waiting"), not in runs 1, 2 and 4. The new rule does not reach them. Run 4 lists the card under "Must, inferred", though "!!" now makes it the person's own; only its due day is inferred |
| 2. Spare in counted doubtful time, "last in the day" (it read "first" for runs 1 to 3 and HR); the skill adds "the end of the evening, not the hour before it" | In the text; shown once | "First" did not do the job: runs 2 and 3 still keep after-school spare while that evening holds work, and run 1 does it on Friday (the function check's fault 4). Run 4, the only run on "last in the day", does what the change is for: Thursday's spare is 20:30 to 21:00, and Friday evening, counted only to hold the spare, holds nothing else. No day in run 4 keeps spare earlier in its counted time than work. One run is the whole evidence |
| 3. A worked "if this happens" line in step 8 and the skill's step 10 | In the text; not shown to work | Runs 1 to 3 and HR all had it. Run 2 has two figures that say more than the arithmetic shows, and HR's fallback slot is 20 minutes short (below). Run 1's "3 or 4 scripts" is 2.9. Run 4 gets every "if" figure right. The count of faulty figures is about the same as on 11 December |
| 4. One rounded S, with the exact spare beside it once | Done; shows | Runs 2, 3 and 4 say "3.5 h (3 h 20)", HR "7.5 h (7 h 20)", once, in the verdict and the calendar. Run 1 kept exactly 3 h and needed no second figure. No reply now gives one spare two figures in its verdict |
| 5. `INSTANT.md` at 1,396 words | Done | `wc -w` gives 1,396. The trim removed two examples that quoted the teacher message ("2 periods?" and "after school 6.5 h, evenings 8 h"). That is good for an unseen week, and all four runs still read the training as two periods. It also removed "each day's free minus planned is its spare" from step 8. No run got a daily figure wrong, so no harm shows yet. Lines 50 and 58 run past the wrap width (107 and 157 characters) |

The runs were made from a folder outside the project. Each note says the repository's root
`CLAUDE.md` and `AGENTS.md` were in context and set aside, as on 11 December. Those carry writing
rules, not planning rules. Unlike 11 December, today's run folders have no README to say how they
were made and which text each run used. The task brief and the notes are the only record.

## Quality verdict on today's Level 1 results

I judge quality apart from function. All five runs pass `--strict` (run 4 on my transcription).
Every run keeps all 14 items and invents none. All four teacher runs mark all 32 scripts before the
hand-back. The question is whether a person would be glad of them.

**Teacher run 4 is the best teacher week so far.** It is the only run on the final text. Its first
screen says, in numbers a teacher can check: 22.5 h of work in 17.5 h of free time, 14 h of it after
school and in the evening; 5 h over; six things go, each with a move and a message. Every figure is
right. The week reads as a teacher would live it. Monday and Tuesday are marking until 21:00.
Wednesday keeps half an hour before parents' evening and nothing after. On Thursday the reports and
the post office come after school, and Year 11 planning runs to 20:30. On Friday the reports go by
16:05, and the Friday evening is left free as spare. "If nothing goes wrong, Friday evening is
yours" is the kind of result the person would feel. It also catches a real clash the person did not
see: the scripts go back in period 3 on the morning of off-site training. Its fallback for the late
printouts is right ("30 min short"), and its estimate line is honest that before the hand-back the
only usable spare is Wednesday's half hour. Both views read cleanly. Every day heading is the same
height, every column runs on the same time scale, and no name is cut.

**What a teacher would still push back on in run 4.** First, "3.5 h (3 h 20) kept spare" includes
two 5-minute scraps. The usable spare is 3 h 10, and 2 h 10 of it is Friday, after the deadlines
that matter. The reply says this in the estimate line, but the headline figure is the rounded-up
one. Second, the emails are "Cut: answer only the ones that need you before next week" with no time
planned for that answer. Third, no draft line goes to the data office colleague, though two runs
gave one on 11 December. None of the three changes the week.

**Runs 1 to 3 are sound weeks with the old spare sentence.** Run 1 is closest to run 4: spare at
the end of the Thursday and Friday evenings, "so if nothing goes wrong you stop at 20:00". But it
keeps Friday 16:15 to 17:15 spare and plans Year 11 work at 19:00 that night. Runs 2 and 3 keep 45
to 55 minutes of after-school spare on Thursday and Friday (run 3 on Tuesday too), while those
evenings hold work. Run 3 slips 30 minutes of the inferred emails where 10 had to go. Run 1's
laptop view cuts "Mock marking" in three short blocks, a fault 11 December had removed. Run 3's
phone view is a list, not to scale. It reads well at half the length, but it is not what the text
asks.

**The spread is narrower.** Across the four runs "over" is 4 to 5.5 h (4 to 7 h on 11 December),
and "has to give" is 7.5 to 8.5 h. All four count the same time: the three free periods, every
after-school slot and the Monday, Tuesday, Thursday and Friday evenings, never Wednesday's. What
still moves "over" is the model's own estimates (the reports 2.5 or 3 h, the prep 1 or 1.5 h, the
agenda 0.5 or 1 h) and the emails flipping.

**The HR week is one a person would keep, with one risky line.** Every sum is right. It fits, with
7.5 h (7 h 20) spare. The errands in work time are named with an after-hours choice, and there is a
draft nudge to the operations manager. The risk line is the week's most important advice, and it
is the one that is wrong. "If [the notes are] late: swap payroll into Tuesday 13:00-15:00 and do
the pack on Wednesday 8:10-11:50" is 3 h 40 for a 4 h pack, and the calendar's "Watch" box repeats
it. The latest time, "Tuesday 16:40", is right under the text's own rule (every block done 10
minutes before a due time), because it counts Tuesday 16:40 to 17:00. The function check did not
read the instructions, so it could not see that. But the fallback sentence leaves those 20 minutes
out, and the reply never says why the 16:40 time keeps 10 minutes in hand. A person who follows the
box exactly misses a legal deadline by 20 minutes.

**Read as a person reads them:** every teacher week is worth acting on, and run 4 is one a teacher
could live by with the evenings named. The HR week is worth keeping on both screens, if its
fallback sentence is fixed. The next gains: show "last in the day" in more than one run, get the
"if" figures right, and keep the names whole.

## The rubric

"AI cannot close" marks a limit no AI session can remove: no person has used it, no real chat app
has fetched the link (it resolves only after merge), Level 2 has not run on a real platform, and no
calendar app has imported a file. Everything else is the builder's to fix, except the tie rule,
which is the owner's decision.

| Criterion | Target | Round 11 | Round 12 | Evidence |
| --- | --- | --- | --- | --- |
| Level 1: immediate value | 95 | 94 | 94 | Held. Three of round 11's six reasons are closed and shown: the card and Year 11 planning are musts in four of four runs, "over" narrows to 4 to 5.5 h, and every laptop view keeps one time scale. Run 4 is the best teacher week yet. Held below target because the main fix, spare at the end of the evening, ran once; "if" figures are still wrong in three of five runs, and the HR one is the risk advice; a cut name came back on run 1's laptop; run 3 slips 20 minutes more than it had to; and the emails still flip. Builder can fix all of these. AI cannot close: a person's reaction |
| Level 1: zero configuration | 100 | 84 | 84 | Held. Still one message, no install, 1,396 words. The trim removed two phrases quoted from the test message. The notes name open points the text does not settle: whether "end of its due day" is 15:30 or 21:00 (runs 1, 2), a sub-half-hour leftover when the fit is exact (run 1), whether "someone waiting" covers unanswered emails or a request with no date (run 3, HR), lunch on a half day and "1 h min" as the person's number (HR), and spare that sits after the last deadline (run 4). No chat app has fetched the raw link. AI cannot close the fetch |
| Level 2: practical business value | 90 | 90 | 90 | Held at target, not re-run. `SKILL.md` changed today (musts, where the spare sits, how S is shown), and Level 2 plans with it, so the last runs (11 December) predate it. No evidence of harm; no evidence it carries over either. The tie rule is still the owner's call. AI cannot close: a real Project |
| Level 2: personal assistant usability | 90 | 84 | 84 | Held, not re-run. Every platform is still "simulated" or "not tested". AI cannot close |
| Level 3: engineering utility | 90 | 92 | 93 | Up one. Both of round 11's reasons are closed, after that review and before today. The "spare in the wrong place" rule now counts only spare the swap would free in gaps of half an hour or more, with round 11's break plan as a test (52 tests; I ran them). The five changed results are recorded in `recheck.md`. Today's four plans and my run 4 transcription all exit 0. Held from more by a blind spot today's check found: run 3's 20 needless minutes are under the checker's half-hour threshold. The checker also has no view of where the spare sits within a day, the rule Level 1 just gained |
| Level 3: integration flexibility | 90 | 89 | 89 | Unchanged. `--sequence` is still by hand after a second replan (it defaults to 1 with `--previous`). No calendar app has imported a file. Builder can fix the first. AI cannot close the import |
| Differentiation between levels | 95 | 91 | 91 | Held. The split still shows: a chat gives the week, an assistant carries it on, a script finds faults no reader sees. But today Level 1 gained a rule (spare last in the day) that Level 3 cannot check, and a fault (20 minutes slipped) that Level 3 cannot see. The levels' value is still shown only by AI sessions |
| Consistency with the tool's purpose | 95 | 93 | 94 | Up one. `INSTANT.md` and `SKILL.md` say the same thing on musts, where the spare sits, "if" figures and S. Run 4 puts the spare in the hours the person would rather not work, as "cramming everything in is failure" asks. No verdict now quotes a spare below the minimum. Round 11's record gaps were mostly closed on 11 December: `site.json`, the README status, the evidence page, the paper, and `guides/3-engineers.md` at 52 tests. Still open: today's run folders have no README, the records stop at 11 December, the README picture is still the 30 November bakery run, and two lines in `INSTANT.md` run past the wrap width. Builder can fix all of these |

## Does each level deliver distinct, demonstrable value?

**Level 1: yes.** One message tells a teacher what they half know, in numbers they can act on. Of
17.5 free hours, 14 are after school and in the evenings; the week is 5 hours over even so; these
six things go, each with a message. It names a clash with the training they had not seen. Four
runs now agree on what must be done, and on the final text the evening they get back is the end of
Thursday and all of Friday. It gives the HR manager a week that fits, with the one real risk named.
Its fallback sentence for that risk is 20 minutes short.

**Level 2: yes, in simulation, on the skill as it stood on 11 December.** The Friday review, the
"Remember" and a new chat hand the week on in a fixed block. Today's skill changes have not run at
this level. The set-up living in a real Project or Gem is still only described.

**Level 3: yes.** A format with a schema, a checker that guards the arithmetic, the musts' order and
needless slips without false alarms on forced ones, a replan, and an export at the right hour in
any time zone. It passes all five of today's plans. It cannot yet see a needless slip under half an
hour, or spare placed early in a day.

## What changed since round 11

| Round 11 fix | Done? | What I found |
| --- | --- | --- |
| 1. Runs agree on musts, spare in the person's own time, three teacher runs and one HR on the final text | Partly | "!!" and "before next week" settle the card and Year 11 planning in four of four. The emails still flip. "Spare first" did not move after-school spare in runs 1 to 3; "last in the day" did in run 4. "Over" narrowed to 4 to 5.5 h. Only one run used the final text, again; HR used the earlier one |
| 2. Every laptop column on one time scale | Done | Added on 11 December. All five pages have headings of one height, and each column puts each time at the same pixel (function check, and my view of run 4). New: three cut names on run 1's laptop |
| 3. Records | Mostly, on 11 December | Committed with its runs. `site.json`, the README status, the evidence page, the paper and the engineer guide were brought to 11 December and 52 tests. `recheck.md` records the five changed results. The HR folder says which text it used. Not done: a recorded run for the README picture. Today's work is uncommitted and its run folders have no README |
| 4. The checker rule proves its swap | Done | Only spare freed in gaps of half an hour or more counts. Round 11's break plan is now a test and passes. `--sequence` is still by hand |
| 5. The small figures | Half | One S with its exact figure once: done in four runs. The worked "if" line: in the text, but faulty "if" figures are about as many as on 11 December (run 2 two, HR one, run 1 one rounding high). Run 4 has none |
| 6. The tie rule | Not done | The owner's decision |
| 7. A person, real platforms, the real link | Not done | AI cannot close |

## Remaining fixes, most important first

1. **Run the final text enough to trust it, on a week nobody has tuned to.** Run the current text
   three times on the teacher week and once on the HR week. Today, as on 11 December, only one run
   used the final text. Check that the spare sits last in the counted time each day, that no must
   slips more than it has to, and that the cards agree. The "!!" and "before next week" rules came
   from the teacher message, and both test messages are now well known. So also have a separate
   session that never saw the instructions write a fifth week, the first since 7 December, and run
   it once. Builder can fix.
2. **Get the "if this happens" figures right, starting with the risk advice.** The worked line did
   not cut the errors. Add two plain rules. A slot you name for a task must hold all its hours,
   counting any time before it ("Tuesday 16:40-17:00 and Wednesday 8:10-11:50"). A latest time that
   keeps the 10 minutes to send says so ("16:40, leaving 10 minutes to send"). Or quote fewer "if"
   figures. A second figure that is right is worth more than two that are nearly right. Builder
   can fix.
3. **Settle the last flipping must and the small slip.** Say in step 4 whether unanswered messages
   with no date or named person count as "someone waiting" (run 3 says yes, the others no). Say in
   step 6 that what slips is only what must, to 5 minutes, not rounded to the half hour (run 3
   slipped 30 where 10 had to go). In the checker, consider a warning when a must slips while
   usable spare above the minimum before it is due is more than its slip, not only more by half an
   hour. Builder can fix.
4. **Keep every name whole on a laptop.** Run 1 cut "Mock marking" in three blocks of 30 to 45
   minutes. 11 December had none. Say what gives first on a short block: the end time, then the
   name shortened to one word, never text past the edge. Re-check in the next captures. Builder can
   fix.
5. **Records.** Give each 14 December run folder a README, as on 11 December: how it was made,
   which text each run used (runs 1 to 3 and HR "first", run 4 "last in the day"), and that only
   the root `CLAUDE.md` and `AGENTS.md` were in context. Bring the evidence page, `site.json`, the
   README status and the paper to today and this round, and commit with the runs. Put the daily
   check ("each day's free minus planned is its spare") back in step 8 if the words allow, and fold
   lines 50 and 58. Consider run 4 for the README picture in place of the 30 November bakery run.
   Builder can fix.
6. **Carry today's skill changes to Levels 2 and 3.** Level 2 plans with `SKILL.md`, which changed
   today. Re-run T1 and a plan that needs doubtful time, and check the spare sits last and S shows
   once. At Level 3, consider a `--strict` warning for spare kept earlier in a day's counted
   doubtful time than planned work, so the program can see what Level 1 is told. Automate
   `--sequence` from `--previous` if it is cheap. Builder can fix.
7. **The tie rule.** Whether "a quarter longer" turns a 1 h estimate into 1.5 h is the owner's
   decision. A person decides; record the answer in the skill either way.
8. **A person, real platforms, the real link.** A person runs T1 to T9 in a Claude or ChatGPT
   Project. Level 1 runs from the raw link once merged, read by a person who says whether they
   would use the week. `week.ics` and an update, with and without `--tz`, go into one calendar app.
   These hold the lowest scores. AI cannot close.

## Overall

**90 out of 100** (round 1: 73, round 2: 78, round 3: 83, round 4: 85, round 5: 86, round 6: 86,
round 7: 87, round 8: 88, round 9: 89, round 10: 89, round 11: 90).

| Criterion | Target | Round 1 | Round 2 | Round 3 | Round 4 | Round 5 | Round 6 | Round 7 | Round 8 | Round 9 | Round 10 | Round 11 | Round 12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Level 1: immediate value | 95 | 70 | 81 | 86 | 89 | 90 | 90 | 92 | 92 | 93 | 93 | 94 | 94 |
| Level 1: zero configuration | 100 | 75 | 80 | 83 | 83 | 83 | 83 | 83 | 83 | 83 | 83 | 84 | 84 |
| Level 2: practical business value | 90 | 78 | 77 | 82 | 85 | 86 | 86 | 88 | 89 | 90 | 90 | 90 | 90 |
| Level 2: personal assistant usability | 90 | 66 | 66 | 72 | 73 | 75 | 76 | 77 | 79 | 80 | 81 | 84 | 84 |
| Level 3: engineering utility | 90 | 80 | 86 | 88 | 89 | 89 | 90 | 90 | 91 | 92 | 91 | 92 | 93 |
| Level 3: integration flexibility | 90 | 76 | 79 | 85 | 85 | 85 | 85 | 85 | 88 | 89 | 89 | 89 | 89 |
| Differentiation between levels | 95 | 84 | 85 | 88 | 90 | 90 | 90 | 90 | 90 | 90 | 90 | 91 | 91 |
| Consistency with the tool's purpose | 95 | 72 | 75 | 79 | 86 | 88 | 89 | 90 | 91 | 92 | 93 | 93 | 94 |
| Overall | | 73 | 78 | 83 | 85 | 86 | 86 | 87 | 88 | 89 | 89 | 90 | 90 |

One criterion is more than 10 points below target: Level 1 zero configuration (16), held mainly by
a real chat app fetching the link, which no AI session can close. Level 2 personal assistant
usability is 6 below, held by platforms no AI session can test. Level 2 practical business value and
Level 3 engineering utility meet their targets. Level 1 immediate value, Level 3 integration
flexibility and consistency are 1 below.

The builder closed round 11's checker fix and most of its records on 11 December. Today's text
settles the two musts that flipped, and on the final text puts the spare where a person gets an
evening back. Run 4 is the best teacher week in twelve rounds. The overall holds at 90 because the
gains rest on one run, the "if" figures did not improve, and the most consequential of them is the
HR week's risk advice. A cut name and a small needless slip also came back. The largest gaps are
still the ones no AI session can close: a person, a real chat app fetching the link after merge,
and Level 2 in a real assistant.
