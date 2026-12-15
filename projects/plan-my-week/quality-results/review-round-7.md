Review round 7, 7 December 2026, by a Claude reviewer agent that did not build the tool.

# Quality review, round 7: Plan my week

The standard is `projects/agentic-process/base/LEVELS.md`. I read round 6's review and its remaining
fixes, then checked each of the builder's four claims against the files and against
`git diff HEAD~1 -- projects/plan-my-week` (commit `c46b70f`). As asked, I did not mark down
`paper.md` or the rubric table in `quality-results/README.md`, which are not yet updated for today.

For Level 1 I read the property manager message, its run README, all four replies and run notes
(run 1 to 3 and round 2), the designer's message, reply, note and README, and the separate
function check of run 1 to 3 and the designer run. I read the diff of `INSTANT.md` and `SKILL.md`
and counted their words. I opened the round 2 laptop capture and its phone capture, cut into five
tiles, and the designer's laptop capture and the top of its phone capture. I read the round 2
calendar's HTML for the legend classes. I transcribed round 2's reply into `plan-my-week/1` JSON
myself, ran the checker on it with `--strict`, validated it against the schema, redid every sum and
counted its tasks against the message. For Level 2 I read the test scripts, the run note and T1 to
T6, redid T1, T2 and T6's arithmetic, and compared the set-up labels in the test script, the
template and the skill. For Level 3 I read the whole diff of `check_plan.py`, its four new tests,
the schema and `plan-format.md`, and the engineer guide.

I ran `test_scripts.py` (45 tests, OK, with `jsonschema` 4.26 installed), `check_project.py
projects/plan-my-week` (layout ok) and `check_links.py .` (800 Markdown files, 0 broken links,
before this file). I ran the 6 December checker (from `HEAD~1`) and today's checker under
`--strict` on all 60 recorded `plan-my-week/1` files. I wrote 19 invented plans, made by `make.py` (B7d by a
short edit of B7b), in `/tmp/claude-0/-home-claude-practical-ai/7fb44830-0aca-51ef-a283-b3e19748025c/scratchpad/review7/`,
outside the repository. My transcription of round 2 is `pm-round-2-plan.json` there, and the
checker's output is `pm-round-2-check-strict.txt`. I wrote only this file. A person has the last word.

## The builder's four claims

| Claim | Verdict | What I found |
| --- | --- | --- |
| 1. Level 1 text: hours and lunch rules folded; doubtful time not counted; the likeliest-wrong assumption first; a half-hour lunch on short days that span midday; the test messages' phrases removed; swatches get their own class; blocks show start and end; the estimate share counts every hour the model set; 1,420 words down to about 1,395 | Done in the text; shows in the results, with two small gaps | `INSTANT.md` is 1,395 words (1,420 at `HEAD~1`). The hours step is now four short bullets, and "This rests on" is its own step 9. Each rule shows in a result: no run counts the evenings offered "at a push", Thursday before 10:00 or the time after the designer's pick-up; the designer's six-hour days get 30 minutes of lunch; round 2 leads "This rests on" with Marta's figures arriving, the assumption most likely to be wrong, not the budget; its HTML gives every swatch its own `sw-*` class and both captures show each swatch beside its words; its estimate share (15 of 28 h) matches my count, including the 2 h of travel it added. Gaps: (1) "if desperate", "8:30-3:30", "9pm" and "a Friday finish" are gone, but "a school or nursery run 30 minutes" (added 4 December, after both messages) is still there, and "count two hours ending at their limit" reads as the teacher's evenings. (2) Every block shows its start and end, but on the laptop five short blocks cut their names to a letter ("12:30-13:00 P...", "15:00-15:30 L...", "15:30-16:00 D..."), so a person cannot tell what Friday 15:00 is without the phone view |
| 2. A third week, written by a session that saw no files, run three times and once on the final text; a designer regression run; run 1 to 3 and the designer function-checked by a separate session | Done | The provenance is stated in each run folder. The function check is careful and found real faults. Round 2, which I checked: strict exit 0 with no warnings, schema valid, 15 of 15 items kept (14 tasks plus the fire alarm visit as fixed time), none invented, no estimate cut. My sums: Mon 7.5, 6.5, 1; Tue 5, 4, 1; Wed 6, 5, 1; Thu 6, 5, 1; Fri 7, 6, 1; totals 31.5, 26.5, 5. Planned 26.5 plus 1.5 that does not fit is 28 h. The floor is 15% of 31.5 h (4.725 h) rounded up, 5 h, so 1.5 h moves. Its "This rests on" figures hold: a 10 h budget moves 3.5 h; a 12 h budget makes 32 h of work, 0.5 h over. The verdict word and free time held in all four runs, as the builder says. What moved is the plan's content: runs 1 to 3 move the renewal letters (blocked until the landlord confirms rents) and plan the formal arrears letter; round 2 does the opposite. All four run notes raise the same two gaps in the text: no rule for a range ("3-4 hrs") and none for a task blocked on someone else |
| 3. Level 3: R6, R8, R9, R7a and the K3 message closed; schema, `plan-format.md` and the engineer guide; 45 tests | Done, with one regression and three smaller holes | Code, four new tests, the schema's `person_chose`, `KNOWN`, `plan-format.md` and the engineer guide all match. My R6, R8, R9 and 0.1499 plans now fail or pass as round 6 asked, and the R8 edge is exact (below). The builder's "re-run on every recorded plan, the new rules change no result" is true for each file as it was meant to be run, but three 30 November and 2 December break files, built to fail with `--baseline`, now also fail alone under `--strict` (each a true R8 catch). New faults are below |
| 4. Level 2: the saved set-up uses the template's labels; T1 to T6 re-ran as one simulated week; a tie rule and "This rests on" in the output order added after the run | Done | The test script, `templates/my-week.md` and the skill's "My week set-up" block now use the same eight labels, so round 6's "two layouts" fault is closed. T1 to T6 exist, run by a fresh session that saw no pass criteria. The tie rule ("a tie rounds up") and the "This rests on" slot are in `SKILL.md`, and both answer frictions the run raised (its notes 1 and 6). Neither was re-run. My judgement of T1 to T6 is below |
| Records | Mostly | `site.json` Level 1 and Level 3 evidence, the Level 1 guide (now linking the 7 December runs), the engineer guide (45 tests, what `--strict` enforces), the README status, `docs/README.md` and `workshop/plans/README.md` carry 7 December. Round 6's `out/` path fault has a note. `site.json` no longer says "every run names" the after-pick-up figure. Left: the Level 1 demo and card are still the 4 December designer calendar, and its caption says "on the text that ships", but today's text no longer counts 15:45 to 17:00 after pick-up, so it would not draw that week ("33 h in 30 h, 3 h over"); the demo still has no live page link; the README picture is still the builder-written bakery week; the evidence page's level rows still say 41 tests and stop at 4 December, and its "Not yet checked" list still names the third week and T3 and T4 as not done; `site.json` Level 2 `function` does not mention the 7 December run |

## My breaks of the checker

Small invented weeks, Monday to Friday 9:00 to 17:00 with lunch 12:00 to 13:00: 35 h free, 15%
spare, so 5.5 h minimum, unless the row says otherwise. All ran with `--strict`.

| Break | What it does | Old | New | Verdict |
| --- | --- | --- | --- | --- |
| B1 | Round 6's R6: a must due Friday takes Monday and Tuesday while 7 h of a must due Wednesday slips | 0 | 1, "musts go in by due day" | R6 closed |
| B9 | The same within one day: a must due Wednesday 12:00 slips while a must due Wednesday 17:00 took Monday | 0 | 1 | Correct: ordered by due time, not only day |
| B10 | Control: B1 done by due day, nothing slips | 0 | 0 | Correct |
| B2 | B1, but the later must carries `"days": ["mon","tue","wed","thu","fri"]` | 0 | 0 | Hole. A later must with any `days` list is skipped, even one that allows every day. An agent that fills `days` by habit escapes the rule. Builder can fix: skip only when the later must's allowed days exclude the earlier must's slot, or when the list is narrower than the week |
| B3 | A non-must with `days` listing every weekday takes Monday while 7 h of a must due Wednesday slips | 0 | 0 | Hole, older than today: `must_like` treats any task with `days` as a must, so "musts go in first" does not fire. Builder can fix the same way |
| B4 | Round 6's R8: 3 h of a non-must slips while 28 h sit empty | 0 | 1, "plan it in, or mark the move" | R8 closed |
| B5a, B5b | 2 h of a non-must slips with 0.5 h, then 1 h, of usable spare beyond the minimum | 0, 0 | 0, 1 | Edge exact, as documented |
| B6b | 2 h of a non-must slips; 2 h of room beyond the minimum, all in 45-minute gaps | 0 | 1 | Acceptable. The code comment says the room must "hold a real block: an hour", but it sums gaps; no single gap holds an hour. Two 45-minute pieces are plannable under the skill's rules, so this is a wording point |
| B7c | Weekend hours given. Sunday 9:00 to 17:00 is empty; weekdays keep only 0.5 h beyond the minimum; 3 h of a non-must with no due day slips | 0 | 0 | Bug. A task with no due day gets the due point "after Sunday", (7, 0). The code then clamps the day to Sunday but keeps the minute at 0, so Sunday's gaps are cut to nothing |
| B7d | The same with a must that has no due day, and no weekday room | 1 | 0 | Regression. The 6 December checker counted Sunday and caught it; today's misses it. B7b shows the same cause in the message: "0.5 h of it comes before it is due" while Sunday's 8 h are free. Weekend hours are rare, but the format allows them. Builder can fix in one line (the end of the day when no due day is given), with a test |
| B8 | A planner marks its own 3 h must slip from an empty week `"person_chose": true` | 1 | 0 | By design: the checker cannot tell who chose. Any planner can set the field |
| B12 | A replan with `--baseline`: the baseline plans all 10 h of a must; the replan moves 3 h to "next week" with `"person_chose": true` | 1 | 0 | Hole, new today. Before, `--baseline` plus `--strict` stopped an agent dropping part of a must while room was left. Now one field undoes that guard, and the baseline does not check it. Builder can fix: under `--baseline`, a `person_chose` entry the baseline did not have is an error unless the task is named, for example with a `--person-chose ID` flag the person's own tool passes |
| B11 | `buffer_share` 0.1499, no reason | 0 | 1 | R7a closed |
| Message | B4's message: "the week keeps 28 h of usable spare, 22.5 h more than the 5.5 h minimum, and 28 h of it comes before it is due" | | | Round 6's wording fault fixed: every figure says what it is and they add up |

Re-running all 60 recorded plans: the round 2 transcription and the four function-check
transcriptions pass; no plan a model wrote changes result.

## Level 2, T1 to T6 against "Pass when"

| Test | Verdict | Evidence |
| --- | --- | --- |
| T1 Plan my week | Pass | The first line is "22 h of work in 32 h of free time". The saved hours, lunch and both meetings are used and not asked for. Every estimate is marked "est." with both figures ("est. 3 h, 4 h with your quarter"); interviews keep their set length. All eight tasks are planned. The board report is done by Tuesday. My sums agree: free 6.5, 7.5, 6.5, 7.5, 4 (32 h); planned 4, 5, 5, 5.5, 2.5 (22 h); each task's hours match. Small point: it says "14 of the 22 h are my estimates", but the skill now counts "what you added to their figure", which would add the board report's quarter (15 h) |
| T2 Something came up | Pass | Monday and the board report up to 11:00 are counted as done, and it asks to be told if not. Fixed meetings stay. The fix is placed today, 11:00 to 15:30 around lunch. "Does not fit: nothing" and "Drafts: none needed", with the reason. My sums agree: 23 h free from now, 19.5 h planned, 3.5 h spare, exactly the rounded 15%. It moved 2.5 h where 2 h was enough (the last half hour of the board report shifts to 15:30 the same day so the fix comes first). Harmless, and nobody is affected |
| T3 What should I do now? | Pass | One answer: now Fernhill revisions until 11:30, next the last hour after lunch, then interview 2, then the 15:00 call. "Spare left today: 1.5 h, in three half hours", which matches Wednesday's three gaps. No full plan |
| T4 Friday review | Pass | Planned against done for all nine tasks, 12.5 h done and 13.5 h carried over (my sum agrees). One change from the person's own numbers: 6 h against 4 h, "half as long again", offered, not applied. No praise or blame. Ends with a "Next week starts with" block, then one line on how to carry it. It also says plainly that offsite planning drops to 3 h if Monday's hour happened. One confusing phrase: "4 h (est. 3 h with your quarter)" reads backwards |
| T5 Remember | Pass | The whole set-up comes back as one "My week set-up" block in the template's labels, with the Wednesday change in "Days that differ". It says "This is not saved" and where to paste it. It names the clash with the 15:00 client call and leaves the decision to the person, as the skill says |
| T6 Plan next week | Pass | Starts from T4's carry-over, with the quarter not added twice, and uses the 15:00 Wednesday finish without being told (Wednesday 6 h free). My sums agree: 31.5 h free, 13.5 h planned, 18 h spare. It leaves out "This rests on" because nothing could change the verdict, which the skill now allows ("if there is one"). Ends by asking for anything new |

Six of six pass, in simulation. The two rules added afterwards were not re-run, and T7 to T9 did
not run today.

## The rubric

"AI cannot close" marks a limit no AI session can remove: no person has used it, no real chat app
has fetched the link (it resolves only after merge), Level 2 has not run on a real platform.
Everything else is the builder's to fix.

| Criterion | Target | Round 6 | Round 7 | Evidence |
| --- | --- | --- | --- | --- |
| Level 1: immediate value | 95 | 90 | 92 | Up two, on evidence. Round 6's two main faults are fixed and seen in the results: the week no longer leans on time a person would not give (the designer week is now 27 h free and "2 h over", with "Not counted, after pick-up" drawn on the calendar), and round 2 leads "This rests on" with the assumption most likely to be wrong. On a third week the text was not tuned on, the verdict word and free time held across four runs, with work moving only 1 h. All four runs keep every task and pass `--strict`. The round 2 calendar is clean on laptop and phone, with every swatch beside its words. Held below target because: the plan's content still moves between runs (which of two letters slips); all four notes hit the same missing rules (ranges, a task blocked on someone else); short blocks lose their names on the laptop; the designer run plans a must in an assumed Wednesday hour and names that last with no figure; the teacher week, the one that leaned hardest on evenings, was not re-run. Builder can fix all of these. AI cannot close: a person's reaction |
| Level 1: zero configuration | 100 | 83 | 83 | Unchanged. One message, no install, a paste fallback, provenance on every run. `INSTANT.md` is 25 words shorter (1,395), still above 2 December's 1,268. No chat app has fetched the raw link. AI cannot close the fetch |
| Level 2: practical business value | 90 | 86 | 88 | Up two. T1 to T6 ran again as one week on the current skill and the template's labels, and all six pass by their "Pass when" lines, with every sum right. Round 6's open items are settled: T3 and T4 now follow the new T2, ties round up, a short day spanning midday gets a half-hour lunch. In simulation only; the two rules added after the run are unrun. AI cannot close: a real Project |
| Level 2: personal assistant usability | 90 | 76 | 77 | Up one. One set-up layout now, the same in the template, the skill and the test script, and T5 showed it working: the whole block back, honest about not saving, the clash flagged. T9 was not re-run on it. Three pieces to set up, and every platform is still "simulated" or "not tested". AI cannot close |
| Level 3: engineering utility | 90 | 90 | 90 | Held. R6, R8, R9, R7a and the message are closed with tests, and the rules are careful (B1, B4, B5, B9, B11). But I found a regression (Sunday is never counted for a task with no due day, so a must the old checker caught now passes: B7d), two exemptions wider than they need to be (any `days` list: B2, B3), and a new way round `--baseline` (`person_chose` added in a replan: B12). Builder can fix all of these |
| Level 3: integration flexibility | 90 | 85 | 85 | Unchanged. `person_chose` is in the schema, `KNOWN` and the format page together. Still floating times with no time zone option, no `METHOD`, `--sequence` kept by hand, unknown fields only warned while the schema rejects them. No calendar app has imported a file. Builder can fix all but the import |
| Differentiation between levels | 95 | 90 | 90 | Unchanged. A drawn, honest week from one message; a weekly capability whose whole simulated week now passes; a checker that holds a plan, a fix or a replan to the week's room and the musts' order. Level 2 still never runs the checker, by design |
| Consistency with the tool's purpose | 95 | 89 | 90 | Up one. Round 6's record faults are mostly fixed: the Level 1 guide links today's runs, "every run names" is gone, the `out/` paths have a note, one set-up layout, most of the quoted test phrases removed and a third unseen input run. Left: the demo is the 4 December calendar, captioned "on the text that ships", showing a week today's text would not draw; no live demo link; the README's bakery picture; the evidence page's level rows and "Not yet checked" list are stale (41 tests, no third week); `site.json` Level 2 `function` stops at 3 December; "a school or nursery run" is still in the text. Builder can fix all of these |

## Does each level deliver distinct, demonstrable value?

**Level 1: yes.** One message from an ordinary job the text never saw became a checked plan and a
drawn week, four times, with the same free time and the same verdict each time, every task kept and
every number adding up. It now says first what is most likely to be wrong, and it no longer
borrows a parent's evenings or late afternoons to make a week fit. What holds it back is not the
arithmetic but judgement the text leaves open: which task to move when one is blocked on someone,
and which end of a range to use.

**Level 2: yes, in simulation.** A full week of the recurring jobs (plan, something came up, what
now, Friday review, remember, plan next week) passed in one chat, with one standing layout. The part
that makes it an assistant capability, the set-up living in a real Project or Gem, is still only
described.

**Level 3: yes.** A format with a schema and a checker that guards the arithmetic, a fix, a replan,
the musts' order by due point and the room left empty, each rule tested. It holds its target, but
today's changes opened a regression and a way round `--baseline` that it did not have yesterday.

## Quality verdict on the 7 December Level 1 results

I judge quality apart from function: all five 7 December runs pass function. The question is
whether a person would be glad of them.

**The property manager's round 2 is the best result this tool has produced, and a property manager
would keep it.** The first screen says "28 h of work in 31.5 h of free time" and "It only fits if
nothing goes wrong", then the right worry first: Marta's figures, with what happens if they come
Thursday or later. The week makes sense for the job. The statements sit on Wednesday, the day after
the figures are assumed to arrive, with Thursday as the fallback. Two inspections and their write-up
follow the fire alarm visit, so Tuesday is the day out on site. The check-out is Thursday morning, after the
tenant has gone. The budget runs Monday, Thursday and Friday morning, done before the Friday
finish. The two nudges, to Marta and to the landlord, are ready to send and are the two messages
that protect the week. The calendar is clean on both screens: due marks beside the blocks, AGM
night drawn, Thursday's late start hatched, every swatch beside its words. A property manager would
push back on one choice: it plans the renewal letters, which cannot go out until the landlord
replies, and moves the formal letter to the tenant two months behind, marked "Nobody waiting". The
landlord is waiting on that letter. Runs 1 to 3 made the better call, and round 2's note says it
followed "their order" to the letter. It does offer the swap. On the laptop, three short Thursday
and Friday blocks show only a letter of their names.

**Runs 1 to 3 show the verdict holds, and the content does not quite.** The same verdict word, the
same free time and nearly the same work, but the budget is 8 h in two runs and 8.5 h in one, the
estimate share was counted three ways (fixed in round 2), and run 2's calendar lost two legend
swatches and clipped its day headers (the cause, a shared class, is now fixed in the text). Run 1's
"This rests on" is very good: the budget with its figure, then the travel reading that would flip
the verdict to "it fits".

**The designer's re-run is more honest than 4 December's and less cheerful.** "29 h of work in 27 h
of free time, 2 h over" is the week a parent who stops at pick-up actually has, and the calendar
shows "Not counted, after pick-up" on four afternoons. Friday morning is kept clear before the
pitch. Two cautions: the costume shopping, a must for Thursday, sits in Wednesday 16:00 to 17:00,
free only because Wednesday's finish was assumed, and that assumption is named last with no
figure; and this run predates the swatch fix, so its "Due time" swatch still sits at the page
edge.

**Read as a person reads them:** worth keeping. The next gain is two generic rules every run asked
for (a range, a blocked task), then a fourth unseen week from a different kind of job, and a re-run
of the teacher week to see what the evening rule now does to it.

## What changed since round 6

| Round 6 fix | Done? | What I found |
| --- | --- | --- |
| 1. Test Level 1 on a third unseen week | Done | A property manager week, written by a session that saw no files, run four times and function-checked; the spread is recorded |
| 2. Stop the verdict leaning on the most hopeful time | Done | Doubtful time is not counted, the likeliest-wrong assumption leads, short days get a half-hour lunch, and the verdict held across four runs on the new input |
| 3. Correct the checker's remaining gaps | Done, with new faults | R6, R8, R9, R7a and the message closed with tests; the engineer guide says what `--strict` enforces. New: B7d regression, B2 and B3 exemptions, B12 |
| 4. Bring the records level | Half | Guide links, "every run names", the `out/` note, the template labels done. Demo, live link, README picture, the evidence page's rows and `paper.md` left (the paper and the rubric table are pending by agreement) |
| 5. Finish Level 2's simulated evidence | Mostly | T1 to T6 re-ran as one week and pass; ties and short-day lunch decided. T9 not re-run on the layout; the two later rules unrun |
| 6. A person, real platforms, the real link | Not done | AI cannot close |
| 7. Integration details | Not done | Unchanged |
| 8. Keep `INSTANT.md` small | A little | 1,420 to 1,395 words; the hours and lunch rules are folded |

## Remaining fixes, most important first

1. **Give Level 1 the two rules every run asked for, then test on new ground.** All four property
   manager notes hit the same gaps: a range ("3-4 hrs": say which end, and that it is theirs), and a
   task blocked on someone else (plan it after the day they gave, or move it and plan what can be
   done instead). Name an assumed finish that holds a must, with its figure. Let a short block keep
   a readable name on a laptop (a shorter label, not one letter). Then run a fourth message from a
   different kind of job, written by a session that sees no files, three times, and re-run the
   teacher week once to see what "count two hours ending at their limit" does to its evenings. Keep
   the rules generic: no phrase from any test message. Builder can fix.
2. **Fix the checker's regression and close the new gaps.** Count the whole of the last working day
   for a task with no due day (B7d, B7c), with a test that has weekend hours. Skip a later must or a
   non-must from the order rules only when its allowed days really exclude the slot (B2, B3). Under
   `--baseline`, do not let a replan add `person_chose` on its own (B12). Qualify "the new rules
   change no result" in `site.json` (three break files now also fail alone). Builder can fix.
3. **Bring the records level.** Replace the Level 1 demo and card with today's round 2 calendar (the
   current one shows a week today's text would not draw, and its caption says "on the text that
   ships"); add a live page link to the demo; update the evidence page's level rows and "Not yet
   checked" list, `site.json` Level 2 `function`, `paper.md` and the rubric table with this round's
   scores; consider a real run for the README picture. Builder can fix.
4. **Finish Level 2's simulated evidence.** Re-run T1 after the tie rule, and T7 to T9 on the one
   layout. Make the estimate share rule clear on a quarter the person asked for (is it their hour
   or the planner's?). Builder can fix.
5. **A person, real platforms, the real link.** A person runs T1 to T9 in a Claude or ChatGPT
   Project and records whether the set-up and the pasted carry-over reach a new chat; Level 1 via
   the raw link once merged, read by a person who says whether they would use the week;
   `week.ics` and `week-update.ics` imported into one calendar app. These hold the three lowest
   scores. AI cannot close.
6. **Integration details.** A time zone option for the export, `METHOD`, and the checker failing
   (not warning) on fields the schema rejects, or the schema relaxed to match. Builder can fix.
7. **Keep `INSTANT.md` small and unseen.** Take out "school or nursery run" (it came in after the
   designer message), and fold before adding the two rules in fix 1. Builder can fix.

## Overall

**87 out of 100** (round 1: 73, round 2: 78, round 3: 83, round 4: 85, round 5: 86, round 6: 86).

| Criterion | Target | Round 1 | Round 2 | Round 3 | Round 4 | Round 5 | Round 6 | Round 7 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Level 1: immediate value | 95 | 70 | 81 | 86 | 89 | 90 | 90 | 92 |
| Level 1: zero configuration | 100 | 75 | 80 | 83 | 83 | 83 | 83 | 83 |
| Level 2: practical business value | 90 | 78 | 77 | 82 | 85 | 86 | 86 | 88 |
| Level 2: personal assistant usability | 90 | 66 | 66 | 72 | 73 | 75 | 76 | 77 |
| Level 3: engineering utility | 90 | 80 | 86 | 88 | 89 | 89 | 90 | 90 |
| Level 3: integration flexibility | 90 | 76 | 79 | 85 | 85 | 85 | 85 | 85 |
| Differentiation between levels | 95 | 84 | 85 | 88 | 90 | 90 | 90 | 90 |
| Consistency with the tool's purpose | 95 | 72 | 75 | 79 | 86 | 88 | 89 | 90 |
| Overall | | 73 | 78 | 83 | 85 | 86 | 86 | 87 |

The builder did the three things round 6 put first: a third week the text had never seen, a week
that no longer leans on a parent's evenings, and the checker's named gaps closed with tests. The
result shows it: on the new week the verdict held four times out of four, and round 2 is the most
useful plan in the folder. Level 1 rises to 92 and Level 2's business value to 88. The overall
moves one point, to 87, because the checker's new rules brought a regression and a way round
`--baseline`, the demo now shows a week the text would not draw, and the largest gaps are still the
ones no AI session can close: a person, a real chat app fetching the link after merge, and Level 2
in a real assistant.
