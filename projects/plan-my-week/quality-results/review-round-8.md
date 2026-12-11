Review round 8, 8 December 2026, by a Claude reviewer agent that did not build the tool.

# Quality review, round 8: Plan my week

The standard is `projects/agentic-process/base/LEVELS.md`. I read round 7's review and its remaining
fixes, the last commit (`8865c83`, which closed round 7's checker holes after that review was
written), and today's uncommitted changes with `git diff -- projects/plan-my-week` and
`git status --short projects/plan-my-week`. As asked, I did not mark down `paper.md`, the rubric
table in `quality-results/README.md`, the `site.json` evidence or the guides' status lines, which
are being updated in parallel.

For Level 1 I read both messages, all four replies and run notes (round 1 and round 2 of each), and
the separate function check in full. I opened the round 2 laptop captures of both weeks, cut both
round 2 phone captures into 900-pixel tiles at twice the size, and read the teacher round 2
calendar's stylesheet to find why its phone view does not stack. I redid every sum in both round 2
replies and counted their tasks against the messages. I read today's `INSTANT.md` in full and
counted its words. For Level 2 I read the test scripts, T1, T7, T8, T9 and both run notes, and redid
T1's and T8's arithmetic and the tie rule's rounding. For Level 3 I read the whole diff of
`check_plan.py`, `plan_to_ics.py`, the three new tests, `plan-format.md` and the engineer guide.

I ran `test_scripts.py` (49 tests, OK, none skipped, with `jsonschema` 4.26 and Python 3.13),
`check_project.py projects/plan-my-week` (layout ok) and `check_links.py .` (821 Markdown files, 0
broken links, before this file). I re-ran round 7's 18 break plans from
`runs/2026-12-07-level-3/review-7-breaks/` under `--strict` (B12 with its baseline): each gives the
exit code round 7 asked for, except B8, which is by design. I ran yesterday's checker (`HEAD`) and
today's under `--strict` on all 84 recorded `plan-my-week/1` files in the project: no result changed.
I wrote my own break plans and scripts, `make.py` and `make2.py`, in
`/tmp/claude-0/-home-claude-practical-ai/5a9cdbc0-1333-58bb-9149-2e384c655c5b/scratchpad/review8/breaks/`,
outside the repository. I wrote only this file. A person has the last word.

## The builder's four claims

| Claim | Verdict | What I found |
| --- | --- | --- |
| 1. Level 1 text: the latest a wait can end; doubtful time counted before a must slips; phone calendars stack, with columns set in the stylesheet (this last wording unrun) | In the text; one rule shows in a result, one shows weakly, one is unrun | All three are in `INSTANT.md`, and the first two are mirrored in `SKILL.md`. The latest-wait rule works in the HR round 2 reply: "If they arrive after 9:30 on Wednesday, the last 2.5 h of the hearing pack cannot be done by 12:00". That is exactly right (8:30 start after the drive, 2.5 h to 12:00) and fixes round 1's wrong "Wednesday morning still fits". In the teacher round 2 reply it does not land: "This rests on" gives the time the plan assumes (Tuesday 7pm), not the latest, and the notes' fallback ("the prep moves into Wednesday 8:30-9:00 and 15:00-15:30") is 1 h for a 1.5 h task, and the 8:30 slot already holds the mock marking, a must. The function check missed this. The doubtful-time rule fired only for a half hour on Friday for the post office. Its main case, a must slipping while likelier time sits uncounted, did not arise, because round 2 invented a new timetable that made the marking fit. The phone wording came after the runs, so the teacher's phone calendar still fails (below). `INSTANT.md` is now 1,466 words by `wc` (1,401 at `HEAD`, on the same count): 65 words more |
| 2. Level 1 runs: teacher and HR, round 1 on the 7 December text, round 2 on today's; a separate session checked all four | Done | Each run folder says who wrote it and on what text. The function check is careful, read no instructions, transcribed all four weeks into the format, ran `--strict` (exit 0 on all four) and found real faults, including round 1's wrong latest time for the notes. My sums agree with it on both round 2 replies. Teacher round 2: free 4, 4, 2.5, 3.5, 3.5 (17.5 h); planned 3.5, 3.5, 2, 3, 2.5 (14.5 h); does not fit 8.5 h; 23 h of work; floor 15% of 17.5 h is 2.63 h, so 3 h. HR round 2: free 7, 5.5, 6, 7, 4.5 (30 h); planned 23 h; floor exactly 4.5 h; 7 h kept. Every task is accounted for in both, none invented. The two rounds ran on different texts, so today gives no same-text spread for the teacher week |
| 3. Level 2: T1 after the tie rule, T7, T8, T9, each by a fresh session set up only with the standing instructions, the skill and the saved set-up | Done; all four pass | Verdicts below. T2 to T6 were not re-run on today's skill, which now has the tie rule and the latest-wait rule |
| 4. Level 3: `--strict` fails on unknown fields; `METHOD:PUBLISH`; `--tz` writes UTC; 49 tests; docs | Done, with one hole and two edges | The unknown-field rule covers tasks, fixed, blocks, events, does-not-fit and the top level, but not the keys inside `working_hours` or `from`, which the schema also rejects. A typo there is silent even under `--strict` (U1, U1b). The engineer guide and `plan-format.md` say the checker fails "as the schema does", which is not quite true. `--tz` is correct across both daylight-saving changes I tried (Z1, Z2). A local time that does not exist, or happens twice, becomes a zero-length or a two-hour event with no warning (Z3, Z4). `METHOD:PUBLISH` is written and cancelled events keep it (Z5) |

## My breaks

Small invented plans, built from the test suite's own plan. All ran with `--strict` unless the row
says otherwise.

| Break | What it does | Result | Verdict |
| --- | --- | --- | --- |
| R7 set | Round 7's 18 break plans (B1 to B12) | All as round 7 asked; B8 passes by design | Round 7's regression (B7d), the `days` exemptions (B2, B3) and the `--baseline` way round (B12) are closed |
| U1 | `working_hours` gets `"weds": ["09:00", "12:00"]`, a typo for a short Wednesday | Exit 0, no error, no warning. The schema rejects it ("'weds' was unexpected") | Hole. `items()` checks the lists, not the `working_hours` object |
| U1b | U1 plus a block on Wednesday 15:30 to 17:00, after the finish the person meant | Exit 0, no warning | The cost of U1: Wednesday silently takes the default 9:00 to 17:00, so a block after the real finish passes. Builder can fix in a few lines, with a test |
| U2 | `from` gets an extra key | Exit 0; the schema rejects it | Same hole, smaller cost |
| U3, U4 | An unknown top-level field without `--strict`, and with only `--baseline` | Warning only | As documented |
| Z1 | Week of 23 March 2026, `--tz Europe/London`, blocks on Saturday and Sunday 9:00, across the spring change | Saturday 09:00Z, Sunday 08:00Z | Correct |
| Z2 | Week of 26 October 2026, `--tz America/New_York`, across the autumn change on 1 November | Saturday 13:00Z, Sunday 14:00Z | Correct |
| Z3 | A block Sunday 29 March 01:30 to 02:30 in London: the local hour that does not exist | `DTSTART` and `DTEND` both 01:30Z: a zero-length event | Edge. The checker counts it as an hour. Rare (working hours at 1am on a Sunday), but silent. Builder can warn or refuse |
| Z4 | A block Sunday 25 October 01:30 to 02:30 in London: the hour that happens twice | 00:30Z to 02:30Z: two hours long | Edge, same fix |
| Z5 | A replan with `--previous` and `--tz` | The cancelled block is written in UTC with the same ID and `SEQUENCE:1`; `METHOD:PUBLISH` at the top | Correct. One strictness point: RFC 5546 lists `ORGANIZER` as required in a `PUBLISH` event, and the file has none. Many published calendar files do the same and apps import them, so this is a note for a strict validator, not a failure seen |
| Z6 | `--tz` values: `UTC`, `Etc/GMT+5`, `europe/london`, a path, an empty string, `EST` | The first two work; the lower-case name and the path are refused with exit 2 and a clear message; an empty string quietly writes floating times; `EST` is taken as a fixed offset | Acceptable. The empty string could say so |

The new tests check one December week only. Neither daylight-saving change is tested, though both
work.

## Level 2, T1 and T7 to T9 against "Pass when"

| Test | Verdict | Evidence |
| --- | --- | --- |
| T1 Plan my week | Pass | First line: "20.5 h of work in 32 h of free time. It fits, with 11.5 h spare." The saved hours, lunch and both meetings are used and not asked for. Every estimate shows both figures ("1 h est., 1.5 h"). All eight tasks are planned. The board report is done by Tuesday. My sums agree: free 6.5, 7.5, 6.5, 7.5, 4 (32 h); planned 5, 5.5, 4, 3.5, 2.5 (20.5 h); each task's hours match; every day's spare matches its gaps. "13.5 of the 20.5 h are my estimates" now counts the quarter added to the board report, as the skill says. The tie rule works as written, and the run's note names its cost: every 1 h estimate becomes 1.5 h (half as long again, not a quarter), and the half-hour tracker gets nothing. A person would read "a quarter longer" and see 50% |
| T7 Nothing to plan | Pass | One short reply, asks only for the to-do list with an example, confirms the set-up in one line, and waits |
| T8 Carry-over in a new chat | Pass | Plans from the pasted block (the 7 December T4 block, verbatim) and the saved set-up, with the Wednesday 15:00 finish used and not asked. The new task is added: 2 h, 2.5 h with the quarter, due Friday, planned Wednesday. My sums agree: free 6.5, 7.5, 6, 7.5, 4 (31.5 h); planned 16 h; spare 15.5 h. It flags the clash with the 15:00 client call and leaves the choice to the person. It does not apply the offered "half as long again" change, which was never agreed. Two small frictions: it ends "Anything new to add?" after the person has just said what is new, and Friday is all spare while the offsite plan sits on Thursday afternoon |
| T9 Set me up | Pass | Asks for the set-up in one message, then returns one "My week set-up" block in the template's labels, writes lunch as Monday to Thursday because Friday ends at 13:00 and says so, says plainly it cannot save, and says where to paste the block and the Friday carry-over |

Four of four pass, in simulation. With 7 December's T2 to T6, all nine scripts have now passed
once, but not all on today's skill.

## The rubric

"AI cannot close" marks a limit no AI session can remove: no person has used it, no real chat app
has fetched the link (it resolves only after merge), Level 2 has not run on a real platform.
Everything else is the builder's to fix.

| Criterion | Target | Round 7 | Round 8 | Evidence |
| --- | --- | --- | --- | --- |
| Level 1: immediate value | 95 | 92 | 92 | Held. The HR round 2 reply is one of the best this tool has produced (below): the latest time for the wait is right, the nudge is drafted, the errands in work time are named, the policy is no longer called a must. The teacher week, which round 7 asked to re-run, shows where Level 1 is still short. Its phone calendar is unreadable in both rounds. Its fit rests on a timetable the model invented and changed between rounds (13.5 h free in round 1, 17.5 h in round 2, and 2 h of the difference is only where the guessed free half hour falls). It leaves out after school, the likeliest real working time, and in round 2 stops naming it. Its fallback for the late printouts is half an hour short. Short block names are still cut on the laptop in both round 2 calendars ("Mum's", "Post"), which round 7 asked to fix. Builder can fix all of these. AI cannot close: a person's reaction |
| Level 1: zero configuration | 100 | 83 | 83 | Unchanged. One message, no install, provenance on every run. `INSTANT.md` grew by 65 words to 1,466, against round 7's "fold before adding". No chat app has fetched the raw link. AI cannot close the fetch |
| Level 2: practical business value | 90 | 88 | 89 | Up one. T1 after the tie rule and T7 to T9 on the one layout all pass, with every sum right, so all nine scripts have passed once in simulation. Held below target because the tie rule turns "a quarter longer" into half as long again on every 1 h estimate, and because T2 to T6 have not run on today's skill. AI cannot close: a real Project |
| Level 2: personal assistant usability | 90 | 77 | 79 | Up two. Round 7's open items are done: T9 re-ran on the one layout and returns the right block, T7 asks for only what it lacks, and T8 shows a pasted carry-over and a saved set-up working together in a new chat. Two small mismatches remain: the standing instructions say the first line holds "the hours that do not fit", the skill puts that in the verdict and "This rests on" after it (T1's note); and T8 asks for anything new after being told. Every platform is still "simulated" or "not tested". AI cannot close |
| Level 3: engineering utility | 90 | 90 | 91 | Up one. Round 7's regression and three holes are closed, and I confirmed it on all 18 break plans. Unknown fields now fail under `--strict` for every list and the top level, with a test, and no recorded plan changes result. Held from more by U1: the keys inside `working_hours` and `from` are still unchecked, so a day-name typo silently gives that day the default hours (U1b), and the docs claim schema parity. Builder can fix |
| Level 3: integration flexibility | 90 | 85 | 88 | Up three. Two of round 7's three integration gaps are closed: `--tz` writes UTC and is right across both daylight-saving changes (Z1, Z2), and the file says `METHOD:PUBLISH`, with cancelled events intact (Z5). Left: a time that does not exist or happens twice is written wrong with no warning (Z3, Z4); no `ORGANIZER` under `PUBLISH`; `--sequence` still kept by hand; neither daylight-saving change is tested. No calendar app has imported a file. Builder can fix all but the import |
| Differentiation between levels | 95 | 90 | 90 | Unchanged. A drawn, honest week from one message; a weekly capability whose nine scripts have each passed in simulation; a format, checker and export that a program can hold to the week's room, the musts' order and a person's time zone. Level 2 still never runs the checker, by design |
| Consistency with the tool's purpose | 95 | 90 | 91 | Up one. Round 7's main record faults are fixed: the Level 1 demo is now a 7 December calendar, "school or nursery run" is out of the text, the engineer guide and format page document `--tz` and `METHOD`. Left: the guide and format page say `--strict` fails on unknown fields "as the schema does" (U1); `INSTANT.md` step 6 says to lead "This rests on" with counted doubtful time while step 9 says to lead with the assumption most likely to be wrong, and the teacher run says it had to choose; the README picture is still the builder-written bakery week of 30 November; "count two hours ending at their limit" still reads as the teacher's evenings. Builder can fix all of these |

## Does each level deliver distinct, demonstrable value?

**Level 1: yes.** One message gave the HR manager a week worth keeping: every task placed, the
arithmetic right, the one risk that matters (a wait on a colleague) given its exact deadline and a
ready nudge. It is not yet reliable on a week whose hours are not a plain office day: on the
teacher's week it guesses a timetable, drops the likeliest working time and draws a phone calendar
nobody can read.

**Level 2: yes, in simulation.** All nine test scripts have now passed once: plan, something came
up, what now, Friday review, remember, plan next week, nothing to plan, carry-over in a new chat and
set me up. The part that makes it an assistant capability, the set-up living in a real Project or
Gem, is still only described.

**Level 3: yes.** A format with a schema, a checker that guards the arithmetic, a fix, a replan, the
musts' order and the room left empty, and now an export that lands at the right hour in any time
zone. Today's changes opened no regression; they left one small gap (keys inside `working_hours`).

## Quality verdict on today's Level 1 results

I judge quality apart from function: all four runs pass function. The question is whether a person
would be glad of them.

**The HR manager's round 2 is a week a person would keep.** The first screen says "23 h of work in
30 h of free time. It fits, with 7 h spare", then the right worry first: the operations manager's
CCTV timeline and notes, with the exact latest time (9:30 Wednesday) and what moves if they come
Tuesday. The witness statements that do not need the notes go first on Monday, and "Start here"
points there. The return to work interviews sit on the warehouse days. The absence stats are done
on Wednesday, so "Friday morning" cannot catch anyone out. It says the drive between sites is the
next thing that could change the verdict, with the figure (about 27.5 h free, then "only fits if
nothing goes wrong"). It tells the person the MOT, the prescription and the flu jab sit in work time
and that moving them frees 2 h, and it reminds them to check the drive to the party. The calendar
is clean on the laptop, and the phone stacks one day per card with every name whole. What a person
would still push back on: the MOT booked into the last hour of a half day they took off, the latest
time leaving no minute to send the pack, and a very long phone page (each day drawn from 6:00 to
19:00, Friday mostly hatched).

**The teacher's round 2 is useful triage, not yet a week a teacher would follow.** The good part is
real: every must is planned before its due point, the six items that do not fit each have a move and
a short message (to the class, to the partner, to the trip organiser), and the estimate that matters
most (the mock marking at 10 minutes a script) is the right one, with its knock-on. But a teacher
would push back on the week itself. It marks every evening, including Wednesday after a full day and
three hours of parents' evening. It leaves 15:30 to 17:15 empty on Monday, Tuesday and Thursday,
when most teachers are still at school, and, unlike round 1, it no longer says what that time would
change. The marking fits only because a new invented timetable moved a free half hour to 8:30. "This
rests on" leads with half an hour for the post office, the least important of its assumptions,
because step 6 told it to. The fallback for late printouts does not hold. On a phone the calendar is
five columns about 50 pixels wide with every name cut to a letter: the cause is an inline
`grid-column` on each cell, which today's last wording addresses but has not been run.

**Round 1 against round 2.** Round 1 was honest and harsh (a must slipped, a note to the class that
the mocks would be late, and the after-school time named with its figure). Round 2 is kinder and
fits, but its fit is narrower and less explained. For the HR week round 2 is better on every point.

**Read as a person reads them:** the HR week is worth keeping; the teacher week is worth reading and
then reworking. The next gain is a week whose hours are set by a timetable or shifts, drawn readably
on a phone.

## What changed since round 7

| Round 7 fix | Done? | What I found |
| --- | --- | --- |
| 1. Two rules every run asked for, readable short names, a fourth week, the teacher re-run | Mostly | The range and wait rules are in (yesterday) and the latest-wait figure is added today; a fourth week (HR) ran on both texts; the teacher week ran twice. Short names are still cut on the laptop |
| 2. The checker's regression and new gaps | Done | B7d, B7c, B2, B3 and B12 closed with tests; I re-ran all 18 plans |
| 3. Records | Mostly | The demo is now a 7 December calendar. README picture, the guide's schema-parity claim and the step 6 and step 9 conflict left (the paper, rubric table, evidence and status lines are pending by agreement) |
| 4. Level 2's simulated evidence | Done | T1 after the tie rule and T7 to T9 pass; the estimate share now counts the added quarter |
| 5. A person, real platforms, the real link | Not done | AI cannot close |
| 6. Integration details | Mostly | `--tz`, `METHOD` and `--strict` on unknown fields done; `working_hours` and `from` keys, odd local times and `--sequence` left |
| 7. Keep `INSTANT.md` small and unseen | Half | "School or nursery run" is out; the page grew 65 words |

## Remaining fixes, most important first

1. **Make Level 1 hold on a week set by a timetable, and draw it on a phone.** Run today's stylesheet
   wording and confirm the teacher's phone capture stacks with names whole. Say which wins when the
   hours given are a place's (a school day, opening hours) and they plainly work beyond them: a
   generic rule, not the teacher's words. When periods or shifts come without times, say how to
   place them and keep that guess the first line of "This rests on". Settle step 6 against step 9:
   one rule for what leads "This rests on" (the assumption most likely to be wrong, with its
   figure). Make the latest-wait line a time that holds arithmetically, and check its fallback fits
   the task's hours. Then run the teacher week three times on one text to measure its spread, and
   fold `INSTANT.md` back below yesterday's size. Builder can fix.
2. **Close the checker's last schema gap and the export's edge times.** Check the keys inside
   `working_hours` and `from` (a warning, an error under `--strict`), with a test like U1b, or soften
   the docs' "as the schema does". In `--tz`, warn on or refuse a local time that does not exist or
   happens twice (Z3, Z4), and add one test across a daylight-saving change. Decide on `ORGANIZER`
   under `METHOD:PUBLISH` (add a neutral one, or note why not). Builder can fix.
3. **Settle the Level 2 rough edges, then re-run T2 to T6 on today's skill.** Decide whether the
   quarter applies to the planner's own estimates, and round so that "a quarter longer" never shows
   as half as long again on a 1 h task (for example, round to the nearest half hour only after
   adding the quarter to the whole week, or round a tie down for estimates under 2 h). Make the
   standing instructions' first line match the skill's order. Let "Plan next week" skip "anything
   new?" when the person has just said. Builder can fix.
4. **A person, real platforms, the real link.** A person runs T1 to T9 in a Claude or ChatGPT
   Project; Level 1 via the raw link once merged, read by a person who says whether they would use
   the week; `week.ics` and an update, with and without `--tz`, imported into one calendar app.
   These hold the two lowest scores. AI cannot close.
5. **Short names and the records.** Keep a readable name on half-hour blocks on a laptop (both round
   2 calendars still cut "Mum's" and "Post"). Consider a recorded run for the README picture in
   place of the builder-written bakery week. Builder can fix.

## Overall

**88 out of 100** (round 1: 73, round 2: 78, round 3: 83, round 4: 85, round 5: 86, round 6: 86,
round 7: 87).

| Criterion | Target | Round 1 | Round 2 | Round 3 | Round 4 | Round 5 | Round 6 | Round 7 | Round 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Level 1: immediate value | 95 | 70 | 81 | 86 | 89 | 90 | 90 | 92 | 92 |
| Level 1: zero configuration | 100 | 75 | 80 | 83 | 83 | 83 | 83 | 83 | 83 |
| Level 2: practical business value | 90 | 78 | 77 | 82 | 85 | 86 | 86 | 88 | 89 |
| Level 2: personal assistant usability | 90 | 66 | 66 | 72 | 73 | 75 | 76 | 77 | 79 |
| Level 3: engineering utility | 90 | 80 | 86 | 88 | 89 | 89 | 90 | 90 | 91 |
| Level 3: integration flexibility | 90 | 76 | 79 | 85 | 85 | 85 | 85 | 85 | 88 |
| Differentiation between levels | 95 | 84 | 85 | 88 | 90 | 90 | 90 | 90 | 90 |
| Consistency with the tool's purpose | 95 | 72 | 75 | 79 | 86 | 88 | 89 | 90 | 91 |
| Overall | | 73 | 78 | 83 | 85 | 86 | 86 | 87 | 88 |

Two criteria are more than 10 points below target: Level 1 zero configuration (17) and Level 2
personal assistant usability (11). Both are held mainly by what no AI session can close: a real chat
app fetching the link, and Level 2 in a real assistant. Level 3 engineering utility now meets its
target.

The builder did what round 7 put first on the checker and on Level 2: every hole closed and
confirmed, and all nine Level 2 scripts passed once. Level 3 gains most today, with a time zone
option that is right across daylight-saving changes. Level 1 holds at 92: the latest-wait rule
turned the HR week into one a person would keep, but the teacher week, re-run as asked, shows the
tool is not yet steady on a week set by a timetable, and its phone calendar still fails. The overall
moves one point, to 88. The largest gaps are still the ones no AI session can close: a person, a
real chat app fetching the link after merge, and Level 2 in a real assistant.
