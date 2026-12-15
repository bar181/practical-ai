Review round 6, 4 December 2026, by a Claude reviewer agent that did not build the tool.

# Quality review, round 6: Plan my week

The standard is `projects/agentic-process/base/LEVELS.md`. I read round 5's review and its remaining
fixes, then checked each of the builder's five claims against the files and against
`git diff origin/daily/plan-my-week` (the working tree changes, not yet committed). For Level 1 I
read both messages, all five 4 December replies and run notes, the spread table and both function
checks. I opened the laptop captures of the designer's run 1 and round 2 and of the teacher's run,
and both phone captures of the designer's round 2 and the teacher's run, cropping the phone tops to
read them at full size. I opened the new website demo picture and the new card. For Level 2 I read
the new set-up layout in `SKILL.md`, the line in `ASSISTANT.md` and the template. For Level 3 I read
the whole diff of `check_plan.py`, its two new tests, the schema and `plan-format.md`.

I ran `test_scripts.py` (41 tests, OK, with `jsonschema` 4.26 installed), `check_project.py
projects/plan-my-week` (layout ok) and `check_links.py .` (779 Markdown files, 0 broken links,
before this file). I re-ran the checker under `--strict` on all five 4 December transcriptions (all
exit 0). I ran the old and the new checker on every recorded `plan-my-week/1` file in the folder.
I wrote 14 invented plans in
`/tmp/claude-0/-home-claude-practical-ai/7079cf5e-b282-589e-9845-d44ececca8ff/scratchpad/review6/`,
outside the repository, made by `make.py` there. I wrote only this file. A person has the last word.

## The builder's five claims

| Claim | Verdict | What I found |
| --- | --- | --- |
| 1. Level 1 text: set lengths, the rest of the hours 9 to 5, no assumed time shortens a given one, "if desperate" time not free, "This rests on" with the estimate share and the biggest assumption first, lunch never spare, the headline and "This rests on" on the calendar with legend swatches beside their words | Done in the text; mostly shows in the results | Every rule is in both `INSTANT.md` and `SKILL.md`, in the same words. In the results: the teacher's school day now ends at 15:30 on every day; no run counts the "if desperate" hour; every pick-up is 30 minutes; every reply gives the estimate share ("23 of the 33 h are my estimates"); every calendar I opened has the headline and "This rests on" at the top. Three things fall short. (1) The legend: three of the four designer calendars have a swatch off its words, including round 2, which is now the demo: on the phone "Outside your hours" reads "Out[swatch]e your hours" (I read the crop). (2) "Biggest first" is applied by size, so round 2 leads with dropping lunch, the least likely change, and puts work after pick-up second. (3) Friday is exactly six hours, so it gets no lunch, and round 2 tells the person to eat in the 10:00 spare, which the new "lunch is never spare" rule forbids; the function check shows that plan then fails the spare floor. The new rule "work carries on after" a pick-up has its own cost, below |
| 2. Level 1 spread measured: designer three times on one text and once after small fixes, teacher once, checked by a separate session | Done | All five runs exist with message, reply, calendar page, both captures and a note. The messages are byte for byte the 3 December ones. Each run folder now says who ran it and how `INSTANT.md` reached the session (round 5's provenance gap is closed). The function check is thorough: it says it did not read the instructions, discloses that `AGENTS.md` was loaded into its context, transcribes each reply, runs `--strict`, redoes every sum and ranks defects. I re-ran the five transcriptions: all exit 0. File times cannot order the runs (every file was copied in at 07:05), so the order rests on the notes. Small gap: `results.md` names `out/<run>/plan.json`, but the files are saved as `designer-run-1-plan.json` and so on |
| 3. Checker: K3 and K5 closed with tests; schema and `plan-format.md` updated | Done; three smaller holes remain | Code, two tests, schema (`buffer_reason`), `KNOWN` and `plan-format.md` all match. My K3 and K5 plans fail under `--strict`. The K3 rule respects the replan point, the due time and the allowed days, and its half-hour edge is exact (15 minutes over: silent; 30 minutes: error). Re-run on every recorded plan, the new checker changes six files from exit 0 to exit 1, all the same case: the 2 December agent replan that sends a 1.5 h must to "ask" with room before Friday. The builder's "one result" is right as a case. New holes and a wording fault are below |
| 4. Level 2: a "My week set-up" layout in `SKILL.md`, pointed to from `ASSISTANT.md`; a correction may apply to one kind of task. Not re-run | Done as described; not run | The layout and the one-kind rule are in "What to remember", and `ASSISTANT.md` says "write it in the skill's layout, one line per item". No 4 December Level 2 run exists, as the builder says. The template `templates/my-week.md` still uses other labels ("Lunch or breaks", "Keep unplanned", "Who I report to, or who waits on my work"), so there are now two layouts |
| 5. Records | Mostly | `site.json` Level 1 and Level 3 evidence, the evidence page, the engineer guide (41 tests), the README status, `docs/README.md`, `workshop/plans/README.md` and the website status carry 4 December. The demo and the card are now the 4 December round 2 calendar, as round 5 asked, with a new honest caption about the spread. Left: `paper.md` still says 39 tests, "3 December" and "all but two small holes" (the builder warned it may still change); the Level 1 guide still links the 3 December calendars; the demo still has no live page link; the README picture is still the builder-written bakery week; `site.json` says every run names the after-pick-up assumption, but the function check says run 2 gives no figure for it; the engineer guide's `--strict` line does not mention the two musts rules or `buffer_reason`. The status lines already say "4 December" and "six reviews"; this file makes that true |

## My breaks of the checker

Small invented weeks, Monday to Friday 9:00 to 17:00 with lunch 12:00 to 13:00: 35 h free, 15%
spare, so 5.5 h minimum. All ran with `--strict`.

| Break | What it does | Result | Verdict |
| --- | --- | --- | --- |
| R1 | A must due Wednesday sends all 6 h to "next week" from an empty week | exit 1, "plan the must into it" | K3 closed |
| R2a, R2b | A must slips while usable spare exceeds the minimum by 15 minutes, then by 30 (the filler is a must, so only the new rule can fire) | 15 min: exit 0. 30 min: exit 1 | Edge exact, as documented |
| R3, R3b | A replan from Wednesday 10:00, Monday and Tuesday left empty in the past, with `--baseline` and `--new`. R3 leaves Thursday afternoon empty while a must due Thursday slips; R3b fills it | R3: exit 1, counting only Thursday's 4 h. R3b: exit 0 | Correct both ways: the past is not counted (round 5's K2 trap does not return) |
| R4 | A must due Wednesday 12:00 slips 3 h; Wednesday afternoon to Friday is empty | exit 0 | Correct: time after the due time is not counted |
| R5 | A must allowed only Tuesday and Thursday slips 2 h; Monday and Wednesday are empty | exit 0 | Correct |
| R6 | Two musts: a tender due Wednesday (14 h) and accounts due Friday (14 h). The Friday one takes Monday and Tuesday; the Wednesday one gets Wednesday and 7 h slips. Done by due day, only 3 h would slip | exit 0, one warning | Hole. The skill says "musts by due day"; the checker only orders musts against non-musts. Builder can fix: an error when a must slips while a must due later has a block before the first must's due point |
| R7a | `buffer_share` 0.145, no reason | exit 0 | Small hole: the rule allows 0.01 below 0.15 |
| R7b | `buffer_share` 0.01 with `"buffer_reason": "fits better"` | exit 0 | By design the checker cannot tell who chose the share. Any words pass. The skill's rule ("the person's choice, never the planner's") is guarded only by the planner's honesty and, in a replan, by the baseline |
| R8 | A non-must with no due day sends 7 of 10 h to "next week" while 32 h sit empty | exit 0 | Hole, small: the skill says what does not fit goes when "the time runs out". The test fixture `PLAN` has this shape (3 h of the price list moved with 25 h spare) |
| R9 | The person hands payroll (a must) to Sam; the plan lists it "hand off" in an empty week | exit 1, "plan the must into it" | False error for a person's own decision. With `--baseline`, the must flag cannot change either, so the only way out is a new baseline. Builder can fix: let a `note` or a field say the person chose the move, or exempt "hand off" and "drop" when the baseline already had them |
| Wording | R2b's message: "0.5 h of usable spare before it is due is more than the 5.5 h the plan keeps" | | The figure printed is the excess, but the sentence says it is more than the minimum. The recorded replan prints "1.25 h ... is more than the 2.5 h". An agent can still act on "plan the must into it", but a person reading it sees a contradiction. Builder can fix |

The arithmetic held in every case. K3 and K5 are closed as round 5 described them.

## The rubric

"AI cannot close" marks a limit no AI session can remove: no person has used it, no real chat app
has fetched the link (it resolves only after merge), Level 2 has not run on a real platform.
Everything else is the builder's to fix.

| Criterion | Target | Score | Evidence |
| --- | --- | --- | --- |
| Level 1: immediate value | 95 | 90 | Real gains: free time, planned time and spare are now identical in all four designer runs (29.75, 25, 4.75 h), where they ranged from 28 h to 29.75 h free before; the teacher's school day ends at 15:30 as given; every reply says how many hours are its own estimates; "This rests on" is on every calendar; every task is kept (12 of 12, 14 of 14), none invented, all pass `--strict`. The teacher's calendar is its best yet: orange verdict, one honest line under it, due times listed under each day, a "Does not fit" panel with a ready message to the partner. Held at 90, not raised, because the gains bring new faults a person would see. (1) The verdict still moves on one message: "fits only if nothing goes wrong", "1 h over", "0.5 h over", "3 h over". Work now spans 29.5 to 33 h, wider than the first three runs' 1.5 h, and the demo is the worst of the four. The replies now say why, which is honest, but the number is not yet one a person can quote. (2) The new "work carries on after it" rule makes every designer run count 15:45 to 17:00 after pick-up as work, with a child just home, for a person who said "I don't really work evenings"; round 2 puts 2.5 h of musts there while daytime spare sits empty on Monday. The teacher's plan counts 17:45 to 21:00 as work on four evenings with a toddler, with 2.75 h of marking straight after the nursery run. Both replies name this with its figure (7 h over; 5.5 h over), so it is disclosed, but the headline rests on the most hopeful reading. (3) Round 2 leads "This rests on" with dropping lunch. (4) A detached legend swatch on the demo; Friday's lunch taken from the spare. Builder can fix all of these. AI cannot close: a person's reaction |
| Level 1: zero configuration | 100 | 83 | Unchanged. One message, no install, a paste fallback. Each run now records how `INSTANT.md` reached the session. The raw link points at `main`, so no chat app has fetched it. `INSTANT.md` has grown from 1,186 words on 2 December to 1,268 and now 1,420, against the standard's "small and decisive". AI cannot close the fetch |
| Level 2: practical business value | 90 | 86 | Unchanged. The set-up layout and the one-kind correction answer T9's two frictions on paper, but nothing ran today. T3 and T4 still follow the old T2; lunch on a short day and rounding ties are still undecided (the same short-day lunch fault now shows at Level 1). Builder can fix. AI cannot close: a real Project |
| Level 2: personal assistant usability | 90 | 76 | Up one. Every assistant now has one layout to write, so a set-up pasted from one chat into another should read the same. But the template a person fills in by hand uses different labels, so there are two versions of the same block. Three pieces to set up; every platform still "simulated" or "not tested". AI cannot close |
| Level 3: engineering utility | 90 | 90 | Up one, to target. K3 and K5 are closed with tests, and the K3 rule is careful: it counts only time from the replan point on, before the due time, on allowed days, in gaps of half an hour or more, with an exact edge (R2 to R5). It found a real fault in a recorded agent replan. 41 tests pass. Still open: a must due later may take an earlier must's time (R6); a non-must may leave an empty week (R8); a person's own hand-off of a must cannot pass `--strict` (R9); the new message reads as a contradiction; the engineer guide does not say what `--strict` now enforces. Builder can fix all of these |
| Level 3: integration flexibility | 90 | 85 | Unchanged. `buffer_reason` is in the schema, `KNOWN` and the format page together. Still floating times with no time zone option, no `METHOD`, `--sequence` kept by hand, unknown fields only warned while the schema rejects them. No calendar app has imported a file. Builder can fix all but the import |
| Differentiation between levels | 95 | 90 | Unchanged. A drawn, honest week from one message; a weekly capability whose set-up, replan and carry-over work in simulation; a checker that guards a fix or a replan and now holds musts to the week's room. Level 2 still never runs the checker, by design |
| Consistency with the tool's purpose | 95 | 89 | Up one. Round 5's record faults are mostly fixed: the demo is the 4 December round 2 calendar with an honest caption, `workshop/plans/README.md` is current, the "has not run at Level 1" line is gone, every run has a provenance line, the spread is published rather than hidden. Left: `paper.md` (39 tests, 3 December, "two small holes"); the Level 1 guide's 3 December links; no live demo link; the README's bakery picture; "every run names" the after-pick-up figure, which run 2 does not; `out/` paths in the function check that do not exist; two set-up layouts. A deeper point: the instructions now quote both test inputs almost word for word ("school 8:30-3:30", "not after 9pm", "if desperate", "a Friday finish, no start", "school or nursery run"). These phrases came in on 2 and 3 December, after the separate session wrote both messages. So the two "unseen" inputs are no longer unseen, and today's runs measure how well the text fits two weeks it was tuned on. Builder can fix all of these |

## Does each level deliver distinct, demonstrable value?

**Level 1: yes.** Five weeks from two messages became checked plans and drawn calendars, every task
kept, every number adding up, and each reply now states its assumptions, how many hours are its own
guesses, and what the verdict becomes without them. The free time no longer moves between runs.
What holds it back: the verdict word still moves with the model's estimates, the newest rule leans
the week on time a parent would not give, and both inputs have now shaped the text.

**Level 2: yes, in simulation.** Unchanged since round 5, with one standing layout added. The part
that makes it an assistant capability, the set-up living in a real Project or Gem, is still only
described.

**Level 3: yes.** A format with a schema, and a checker that guards the arithmetic, a fix, a replan
and now the musts against both non-musts and empty room, each rule tested. It is the one level at
its target.

## Quality verdict on the 4 December Level 1 results

I judge quality apart from function: all five pass function. The question is whether a person
would be glad of them.

**The designer's round 2 (now the demo) is worth keeping, with two cautions.** The first screen is
strong: "33 h of work in 30 h of free time", a red "You are 3 h over", then what it rests on, then
the week to scale with every block's time, due marks in red at 12:00 Wednesday and 11:00 Friday,
and "Does not fit: 8 h" beside it with a move for each. The judgement is mostly sound: the menu is
done before Wednesday noon, the deck runs from Tuesday, after Priya's files, to a run-through before
the pitch, and all four slipped tasks are ones nobody is waiting on. A designer would push back on
two things. Monday's Harbourlight work runs 15:45 to 17:00, after pick-up, while 45 minutes before
lunch and 30 minutes before pick-up are left as spare. And "3 h over" is the gloomiest of four runs
whose planned week is the same; the extra 2 h are two estimates (portfolio, tax) for work that goes
to next week anyway. The caption says so, which is the honest choice. On the phone the legend's
"Outside your hours" swatch covers a word.

**The designer's runs 1 to 3 show why measuring the spread was worth doing.** The plan a person would
follow barely changes between them; the verdict line does. Run 1's laptop page has the school
pick-up blocks with their times cut off and "length" without "assumed", a "Due mark" swatch alone at
the right edge, and day headers at two heights. Round 2's page fixed those three, and detached a
different swatch.

**The teacher's is useful and well drawn, and a teacher would question its evenings.** "It only fits
if nothing goes wrong" with all the marking done by Tuesday night and the 9C reports done Thursday,
a day early, is the right shape for that week. School now ends at 15:30, the free periods are used,
cover work is set Wednesday night for Thursday's training. But the week fits only because 17:45 to
21:00 is work on four evenings with a small child, with no time for tea or bedtime. "Try not to
work after 9pm" sets a limit; it does not offer every hour up to it. The reply says this first,
with its figure (5.5 h over), so the person is not misled. Still, a teacher would more likely read
"5.5 h over" as their real week. Wednesday runs 8:30 to 21:00 with one 30-minute gap.

**Read as a person reads them:** both are worth keeping, and better than 3 December's in what they
admit. The next gain is not more rules for these two inputs but a third input, and a default that
starts from the hopeful-but-plausible reading rather than the most hopeful one.

## What changed since round 5

| Round 5 fix | Done? | What I found |
| --- | --- | --- |
| 1. Make the Level 1 number trustworthy across runs | Half | Free time is now stable; no assumed time shortens a given one; the estimate share and "This rests on" are on every reply and calendar; the spread was run and recorded. The verdict still moves (29.5 to 33 h of work), and the teacher page's stray swatch moved to the designer pages |
| 2. Correct the musts-first rule (K1, K2, K3, K5) | Done | K1 and K2 were fixed after round 5; K3 and K5 today, with tests. New, smaller holes R6, R8, R9 and a wording fault |
| 3. Demo and records level with the evidence | Mostly | Demo replaced, plans list fixed, provenance added, scores pending this file. Paper, Level 1 guide links, live demo link and README picture left |
| 4. Finish Level 2's simulated evidence | A quarter | The set-up layout and the one-kind correction are written. T2 to T6 not re-run; nothing re-run after the layout; lunch on a short day and rounding ties undecided |
| 5. A person, real platforms, the real link | Not done | AI cannot close |
| 6. Integration details | Not done | Unchanged |
| 7. Table polish | Not checked again | No change in the output rules for the Evening column or the bold |

## Remaining fixes, most important first

1. **Test Level 1 on a third week the text has not seen.** Have a separate session write a new
   message (a different job, no school runs), run it three times on the current text, and record
   the spread and a function check. Today's spread is measured on two inputs whose phrases are now
   in the rules. Builder can fix.
2. **Stop the verdict leaning on the most hopeful time.** Do not count time right after a child's
   pick-up, or before a limit like "not after 9pm", as work unless the person said so; plan musts
   in the daytime first and leave doubtful time as spare. Lead "This rests on" with the assumption
   most likely to be wrong, not only the largest. Give a short day that spans midday a 30-minute
   lunch rather than none. Then re-run and check that the verdict word holds across three runs.
   Builder can fix.
3. **Correct the checker's remaining gaps.** Order musts by due point (R6). Fix the K3 message to
   say "X h of usable spare before it is due, Y h more than the Z h the plan keeps". Let a person's
   own "hand off" or "drop" of a must pass (R9). Consider R8 and the 0.14 edge (R7a). Say in the
   engineer guide what `--strict` now enforces. Builder can fix.
4. **Bring the records level.** Update `paper.md` (41 tests, 4 December, K3 and K5 closed, the
   spread); point the Level 1 guide at the 4 December runs; add a live page link to the demo; fix
   "every run names" in `site.json`; fix the `out/` paths in the function check's `results.md` or
   note the rename; make `templates/my-week.md` use the same labels as the set-up layout; fix the
   demo's legend swatch if a new capture replaces it; add this round's scores. Builder can fix.
5. **Finish Level 2's simulated evidence.** Re-run T9 on the new layout and T2 to T6 as one week on
   the current `SKILL.md`; decide lunch on a short day and rounding ties. Builder can fix.
6. **A person, real platforms, the real link.** A person runs T1 to T9 in a Claude or ChatGPT
   Project and records whether the set-up and the pasted carry-over reach a new chat; Level 1 via
   the raw link once merged, read by a person who says whether they would use the week;
   `week.ics` and `week-update.ics` imported into one calendar app. These hold the three lowest
   scores. AI cannot close.
7. **Integration details.** A time zone option for the export, `METHOD`, and the checker failing
   (not warning) on fields the schema rejects, or the schema relaxed to match. Builder can fix.
8. **Keep `INSTANT.md` small.** It has grown by a fifth since 2 December. Fold rules together where
   they repeat (the hours rules, the lunch rules) before adding more. Builder can fix.

## Overall

**86 out of 100** (round 1: 73, round 2: 78, round 3: 83, round 4: 85, round 5: 86).

| Criterion | Target | Round 1 | Round 2 | Round 3 | Round 4 | Round 5 | Round 6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Level 1: immediate value | 95 | 70 | 81 | 86 | 89 | 90 | 90 |
| Level 1: zero configuration | 100 | 75 | 80 | 83 | 83 | 83 | 83 |
| Level 2: practical business value | 90 | 78 | 77 | 82 | 85 | 86 | 86 |
| Level 2: personal assistant usability | 90 | 66 | 66 | 72 | 73 | 75 | 76 |
| Level 3: engineering utility | 90 | 80 | 86 | 88 | 89 | 89 | 90 |
| Level 3: integration flexibility | 90 | 76 | 79 | 85 | 85 | 85 | 85 |
| Differentiation between levels | 95 | 84 | 85 | 88 | 90 | 90 | 90 |
| Consistency with the tool's purpose | 95 | 72 | 75 | 79 | 86 | 88 | 89 |
| Overall | | 73 | 78 | 83 | 85 | 86 | 86 |

The builder did what round 5 asked, and checked it honestly: the spread was measured rather than
assumed, a separate session found and published the faults, and K3 and K5 are closed with careful
rules. Level 3 engineering utility reaches its target. The overall holds at 86 because the Level 1
fixes traded one fault for another: free time is now stable, but the rule that made it stable
counts time after a child's pick-up as work, and the verdict word still moves with the model's
estimates. Both inputs have also shaped the text, so a third, unseen week is the most useful next
run. The largest gaps are still the ones no AI session can close: a person, a real chat app
fetching the link after merge, and Level 2 in a real assistant.
