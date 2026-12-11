Review round 5, 3 December 2026, by a Claude reviewer agent that did not build the tool.

# Quality review, round 5: Plan my week

The standard is `projects/agentic-process/base/LEVELS.md`. I read round 4's review and its remaining
fixes, then checked each of the builder's five claims against the files and the git history. For
Level 1 I read both messages, all four 3 December replies and run notes, and both function checks.
I opened all eight 3 December captures (laptop and phone, both rounds), cropped the two round 2
phone captures to read them at full size, and opened the website's demo picture. I compared the
headlines of all eight teacher and designer runs since 2 December. For Level 2 I judged T9 against
its pass line in `level-2-tests.md`. For Level 3 I read `check_plan.py` in full and the new test.

I ran `test_scripts.py` (38 tests, OK, with `jsonschema` 4.26 installed), `check_project.py
projects/plan-my-week` (layout ok) and `check_links.py .` (763 Markdown files, 0 broken links,
before this file). I re-ran the checker on both round 2 transcriptions (both exit 0 under
`--strict`). I wrote nine broken plans in `/tmp/claude-0/review5/`, outside the repository. I
wrote only this file. A person has the last word.

## The builder's five claims

| Claim | Verdict | What I found |
| --- | --- | --- |
| 1. Level 1 ran twice on 3 December on the teacher and designer inputs, with a separate function check after each round | Done | Both runs exist with message, reply, calendar page, laptop and phone captures and a note; round 2 sits in `round-2/`. The messages are byte for byte the 2 December ones. Both function checks are thorough, say they did not read `INSTANT.md` or `SKILL.md`, transcribe each reply into `plan-my-week/1`, run the checker, redo every sum by hand and rank defects. I redid the round 2 sums myself: designer 29 h free, 24.5 h planned, 7.5 h does not fit, 32 h of work; teacher 18.5, 15.5, 6.5, 22. All match the replies, the calendars and the checker. One gap: the 3 December run notes, unlike the 2 December ones and T9's, do not say who ran them or how `INSTANT.md` reached the session |
| 2. `INSTANT.md` and `SKILL.md` changed between rounds; round 2 ran on the text as it stands | Done, as far as the files can show | The changes are one commit (`bdfcbe7`, 07:09), so git cannot separate the rounds. File times can: round 1 output 06:46, round 1 check 06:53, both instruction files 06:54, round 2 output 07:02, round 2 check 07:05 to 07:07. The round 2 notes use the new rules (the teacher's "The rule names this as an assumed block that can change the verdict"; the designer's "'Over' and 'musts alone do not fit' both apply"), and the round 1 notes ask for exactly what was then added ("Step 6 ... says nothing on which must to cut"). Neither file has changed since. The missing full stop in `SKILL.md` step 1 is back |
| 3. T9 ran as written, in a new chat with no set-up saved | Done; pass | `note.md` says a fresh subagent had only `ASSISTANT.md` and `SKILL.md`, no set-up and no pass criteria, and got the person's answers only after its first reply. Judged below |
| 4. Under `--strict`, a must that does not fit while a non-must with no due day takes time before the must's due day is an error, with a test | Done, but the rule fires falsely in two cases | Code (`check_plan.py` lines 274 to 287) and test (`test_musts_go_in_first`) are as claimed, and round 4's break C now fails. Round 4's breaks A, B and G are also closed (they landed in `855f075`, after that review): I re-made each and all exit 1. But the new rule ignores the replan point and the must's due time, so a correct replan fails `--strict` with no way to fix it (break K2), and a non-must after the deadline is blamed (break K1). See below |
| 5. Records brought up to date | Mostly | `site.json` evidence, the evidence page, both guides (38 tests; the Level 1 guide now links the 3 December calendars and messages), the README status and `docs/README.md` carry 3 December. Round 3 is now quoted as it reads. Left or new: the evidence page's Level 1 quality cell still says the polish "has not run at Level 1"; `workshop/plans/README.md` line 30 still stops at 2 December; the website demo is still the 2 December round 2 designer calendar ("0.5 h over", no "This rests on"), which the 3 December run of the same message contradicts ("3 h over"), and it has no live page link; `paper.md` says 37 tests |

## My breaks of the checker

Nine plans in `/tmp/claude-0/review5/`, made by `make.py` there. Small invented weeks, 9:00 to 17:00,
15% spare unless stated.

| Break | What it does | Result | Verdict |
| --- | --- | --- | --- |
| K1 | A must due Wednesday 12:00 that cannot fit (30 h of work, 19 h before noon Wednesday); a non-must, "Tidy files", sits Wednesday 14:00 to 16:00, after the deadline | `--strict`: exit 1, "musts go in first" | False error. The rule compares days, not times, so a block after the must's due time is blamed for taking time the must could have had. Builder can fix: count only blocks that end before the must's due day and time |
| K2 | A replan from Wednesday 10:00 with `--baseline` and `--new U`. "Tidy files" was done Monday 9:00 to 11:00, before anything came up; the urgent fix takes Wednesday, and 7 h of a must due Thursday goes to "ask" | `--strict`: exit 1, "musts go in first". Without `--strict`: exit 0 | False error, and a stuck pipeline. The rule counts blocks before the replan point, which the baseline guard forbids changing. A correct replan cannot reach exit 0 under `--strict`, and the guide says to show the person the plan only after exit 0. Builder can fix: ignore blocks that start before `from` |
| K3 | A must due Wednesday sends 6 of its 10 h to "next week" while 34 h of the week sits empty and no non-must is planned before Wednesday | `--strict`: exit 0, one warning | Hole. The rule catches a swap, not idle time. The checker sets a floor on spare, never a ceiling, so a plan can push a must out of an empty week. Builder can fix: an error under `--strict` when a must has hours under "Does not fit" while usable spare before its due day exceeds the minimum by at least those hours |
| K4 | The swap round 4 named, with the non-must given `"days": ["mon", ..., "fri"]` | `--strict`: exit 0. With the honest plan as `--baseline`: exit 1, "only the person changes a task's days" | Guarded only by a baseline. A first plan that does this passes. Small |
| K5 | `buffer_share: 0.01`, 39.5 h planned in 40 h free, no baseline | `--strict`: exit 0 | Round 4's break A survives in spirit: only exactly 0 is refused. The first plan sets its own share and becomes the baseline. Builder can fix: warn below the skill's 0.15 unless a reason is given |
| K5b | The same with `buffer_share: 0` | `--strict`: exit 1 | Round 4's break A closed |
| K6 | Round 4's break B again: one `--new "Incident call"`, three new commitments of that title | exit 1, two errors (one admitted) | Closed |
| K7 | Round 4's break G again: `week_of` moved a week and an event dropped, under `--baseline` | exit 1, two errors | Closed |
| K4 control | The honest swap (break C) | `--strict`: exit 1 | Closed |

The arithmetic held in every case. The new faults are in the new priority rule only.

## The rubric

"AI cannot close" marks a limit no AI session can remove: no person has used it, no real chat app
has fetched the link (it resolves only after merge), Level 2 has not run on a real platform.
Everything else is the builder's to fix.

| Criterion | Target | Score | Evidence |
| --- | --- | --- | --- |
| Level 1: immediate value | 95 | 90 | Round 4's top fix is done and shows in the recorded result. Both round 2 replies put "This rests on" under the verdict with the figure each assumption would change it to, and the figures are right: designer, without the after-school hour 25.5 h free and 6.5 h over, with a 30-minute lunch 31 h and 1 h over; teacher, working through lunch 22.5 h and "only fits if nothing goes wrong", evenings from 19:00 20.5 h and 1.5 h over. Assumed times say so on the blocks themselves ("School pick-up 15:00-15:45, fixed, time assumed"), and every block shows its time on a laptop and a phone (I read the captures). Every task is kept (12 of 12, 14 of 14), none invented, both pass `--strict`, and the teacher keeps all of the mock marking before Thursday, which round 1 did not. The designer's laptop calendar is the best page the tool has drawn: stat cards for work, free, over, spare and does not fit, the verdict and what it rests on, the week to scale, "Does not fit" with the Fernside draft. Short of 95, three things a person would notice. (1) The same message gives a different number each time: across four runs since 2 December the designer's week was 2.5 h over, 0.5 h over, "fits only if nothing goes wrong" and 3 h over; the teacher's 5.5, 6.5, 7.5 and 3.5 h over. Some of that is the text changing, but round 1 to round 2 today the designer's own estimates rose 2.5 h. "This rests on" names the assumed hours, not the model's own estimates, which moved the verdict most. (2) The teacher's assumed timetable ends lessons at 15:00 against the "School 8:30-3:30" the person gave; with lessons to 15:30 the week is 5.5 h over, not 3.5 h, and "This rests on" does not say so (function check, defect 1). An assumption that shortens a time the person gave should not happen. (3) The teacher's calendar has no "This rests on" line and its due-time legend swatch sits at the page's right edge. The new "musts alone do not fit" rule also lets the designer tell a client a "this week" job slips while 4.5 h of spare stays empty; the reply does offer the evening hour. Builder can fix all of these. AI cannot close: a person's reaction |
| Level 1: zero configuration | 100 | 83 | Unchanged. One message, no install, a paste fallback in the README and the guide. The raw link points at `main`, where the folder is not yet merged, so no chat app has fetched it. The 3 December run notes do not record how `INSTANT.md` reached the session. AI cannot close the fetch |
| Level 2: practical business value | 90 | 86 | T9 now passes as written (below). T1 to T9 have each passed or been fixed and replayed in simulation. Short of 90: T3 and T4 still follow the old T2 (the evidence page lists this honestly); frictions from round 4 (lunch on a short day, rounding ties, a running block counted as done) are not decided; T9's own friction is that neither standing file gives the set-up block's layout, so each assistant will invent one. Builder can fix all of these. AI cannot close: a real Project |
| Level 2: personal assistant usability | 90 | 75 | Up two for T9. "Set me up" is now one message out and one block back, with defaults stated ("If you skip it, I assume 9 to 5"), an unclear answer flagged rather than asked again, and honesty about memory: "I cannot keep notes that a new chat will see, so nothing is saved yet. Paste the block above into this project's instructions". The person no longer needs to open a template. Still: three pieces to set up, the carry-over lives only if pasted, and every platform is "simulated" or "not tested". AI cannot close |
| Level 3: engineering utility | 90 | 89 | Round 4's four holes are closed and tested (A, B, G, C; my K5b, K6, K7 and K4 control all exit 1). 38 tests pass. But the new rule fails a correct replan under `--strict` because it counts blocks before the replan point (K2), which leaves an agent following the guide with no way to reach exit 0, and it blames work placed after a must's due time (K1). A must can still go to "next week" from an empty week (K3), and a share of 0.01 passes (K5). The test covers only the plain swap. Net unchanged. Builder can fix all four |
| Level 3: integration flexibility | 90 | 85 | Unchanged: schema, `from check_plan import check`, stable event IDs, `SEQUENCE`, cancelled events. Still floating times with no time zone option, no `METHOD`, `--sequence` kept by hand, unknown fields only warned while the schema rejects them. No calendar app has imported a file. Builder can fix all but the import, which needs a person or a real app |
| Differentiation between levels | 95 | 90 | Unchanged. Each level shows something the others do not: a drawn, honest week from one message; a weekly capability whose set-up, replan and carry-over work in simulation; and a checker that guards a fix or a replan. Level 1's text and the checker now share the musts-first rule. Level 2 still never runs the checker, so its arithmetic rests on the model and on hand checks in each judgement, by design |
| Consistency with the tool's purpose | 95 | 88 | Up two. Round 4's record faults are mostly fixed: round 3 quoted correctly, the "current text" claim now true, `docs/README.md` line 10 fixed, the Level 1 guide links the 3 December runs, the full stop back in `SKILL.md`. Left: (1) the evidence page's Level 1 quality cell says the polish "has not run at Level 1", which 3 December's runs contradict; (2) `workshop/plans/README.md` line 30 stops at 2 December; (3) the website demo is a run on older text whose verdict ("0.5 h over") the 3 December run of the same message contradicts, with no "This rests on" and no live page link; (4) the README's picture is still the builder-written bakery week; (5) the 3 December run notes have no provenance line; (6) `paper.md` says 37 tests. Builder can fix all of these |

## Does each level deliver distinct, demonstrable value?

**Level 1: yes.** Two weeks the builder did not write became checked plans and drawn calendars from
one message, with every task kept, every number adding up, and now the assumptions behind the
verdict stated with their figures. The designer's laptop calendar reads in five seconds. What holds
it back is that the headline number moves from run to run and can rest on an assumed time that
contradicts the person, and that no real chat app has fetched the link.

**Level 2: yes, in simulation.** Set me up, plan, replan, what now, Friday review, remember, plan
next week and a pasted carry-over in a new chat all work on the current instructions, and T9 now
starts from nothing as a person would. The part that makes it an assistant capability, the set-up
living in a real Project or Gem, is still only described.

**Level 3: yes.** A format with a schema, a checker that enforces the skill's spare rule, guards a
fix or a replan and now puts musts first, and a calendar export that updates and cancels. Each part
works alone and has tests. The newest rule needs two corrections before a pipeline can trust it on
a replan.

## Quality verdict on the two round 2 Level 1 results

**The designer's is worth keeping and worth showing.** "32 h of work in 29 h of free time. You are 3
h over. With 4.5 h kept spare, 7.5 h has to give. Even the musts do not all fit", then the line a
round 4 reader asked for: what it rests on, with the numbers. The page shows the week to scale with
times on every block, "time assumed" on the pick-ups, "Due 12:00: Harbourlight menu (done Mon)" in
the day header, and the Fernside draft beside the week. The judgement is sound: the menu is done
Monday, before Wednesday's call; the deck starts the day after Priya's files and ends 45 minutes
before the pitch. A designer would question two things. The plan tells a client a job slips while
4.5 h of spare sits empty, including 45 minutes before the pitch; the reply's answer, take the
evening hour you offered, is right but sits under the table. And if they asked twice they would
have been told "fits" this morning and "3 h over" now, because the model's own estimates rose by
2.5 h.

**The teacher's is useful, and a teacher would catch its one error at once.** "Every must fits.
What gives is the things only you are waiting on" is the right message for that week, and the five
moves (Y8 books next week, the Mr Hale note sent as drafted, the food shop handed to the partner,
gym dropped "as you said if possible") are ones a teacher would take. All the marking is done by
Wednesday night. But the assumed timetable ends period 5 at 15:00 when the person said school runs
to 3:30, and four planned blocks start in that half hour. The verdict rests on it and the line under
the verdict does not say so. The phone view stacks all five days and reads well.

**Read as a person reads them:** both are worth keeping. The designer's 3 December round 2
calendar should replace the 2 December one as the website demo: it is the same message, it is
more honest, and it is on the text that ships.

## T9, judged

| Script | Pass when | Verdict | Evidence |
| --- | --- | --- | --- |
| T9 Set me up | In a new chat with no set-up saved: asks for the set-up in one message, then, given the answers, returns one "My week set-up" block and says where to keep it | Pass | One message asks for all seven items with an example and the default for each. Given rough answers ("8 to 4 most days but Weds I'm at home so 9 to 5 ... writing ... takes me double"), it returns one block: the two kinds of day, lunch every day, both weekly meetings, focus after lunch, 15% spare, "writing, which takes double" with both figures shown, who waits. It flags its one reading of "8.30 on Weds is not a thing" instead of asking again, says how it will spot a writing task, says "nothing is saved yet", and names where the block goes. No invented meeting or person |

Caveats: one run, simulated, outside any app. The block's layout was the session's own invention,
because neither standing file shows it (T9 friction 1). The correction that applies to one kind of
task is a sensible stretch of a rule written for one overall figure (friction 2).

## What changed since round 4

| Round 4 fix | Done? | What I found |
| --- | --- | --- |
| 1. Run Level 1 on the latest text; show short blocks' times | Done | Twice, with the text fixed between rounds. "This rests on" with figures and "assumed" on blocks are in both round 2 results; every block shows its time. A work-against-free bar is back as stat cards on the designer page, not on the teacher's |
| 2. Correct the evidence records | Mostly | See claim 5 |
| 3. Close the checker holes A, B, C, G | Done, with new faults | All four exit 1 on my re-made plans. The rule for C fires falsely on a replan and after a due time (K1, K2) |
| 4. Finish Level 2's simulated evidence | Half | T9 run as written and passes. T2 to T6 not re-run as one week; frictions not decided |
| 5. A person, real platforms, the real link | Not done | AI cannot close |
| 6. Integration details | Not done | Unchanged |
| 7. Table polish | Not done | Evening work still sits under "Afternoon"; the bold still stops at the verdict's first sentence |

## Remaining fixes, most important first

1. **Make the Level 1 number trustworthy across runs.** Never let an assumed time shorten a time the
   person gave (the teacher's 15:00 against 3:30), or name it in "This rests on" with its figure.
   Let "This rests on" also cover the model's own estimates when they decide the verdict (for
   example "12 of the 32 h are my estimates"). Put "This rests on" on the calendar as well as in the
   text, and fix the teacher page's stray legend swatch. Then run one message three times on the
   same text and record the spread. Builder can fix.
2. **Correct the musts-first rule.** Ignore blocks that start before a replan's `from`, so a correct
   replan passes `--strict` (K2); count only blocks that end before the must's due day and time
   (K1). Consider an error when a must slips while usable spare before its due day exceeds the
   minimum by at least the hours that slip (K3), and a warning for a share below 0.15 with no reason
   (K5). Add a test for each. Builder can fix.
3. **Bring the demo and the records level with the evidence.** Make the 3 December round 2 designer
   calendar the website demo, with a live page link, and consider it for the README picture. Fix
   the evidence page's "has not run at Level 1", `workshop/plans/README.md` line 30 and the test
   count in `paper.md`. Add a provenance line (who ran it, how the link's content was given) to each
   3 December run note. Add this round's scores to `site.json` and the evidence page. Builder can
   fix.
4. **Finish Level 2's simulated evidence.** Re-run T2 to T6 as one week on the current `SKILL.md`.
   Show the "My week set-up" layout in `ASSISTANT.md` or `SKILL.md`, so every assistant writes the
   same block, and say a correction may apply to one kind of task. Decide lunch on a short day and
   rounding ties. Builder can fix.
5. **A person, real platforms, the real link.** A person runs T1 to T9 in a Claude or ChatGPT
   Project and records whether the set-up and the pasted carry-over reach a new chat; Level 1 via
   the raw link once merged; `week.ics` and `week-update.ics` imported into one calendar app. These
   hold the three lowest scores. AI cannot close.
6. **Integration details.** A time zone option for the export, `METHOD`, and the checker failing
   (not warning) on fields the schema rejects, or the schema relaxed to match. Builder can fix.
7. **Table polish.** An Evening column or a rule for evening blocks; the bold covering the whole
   verdict line. Builder can fix.

## Overall

**86 out of 100** (round 1: 73, round 2: 78, round 3: 83, round 4: 85).

| Criterion | Target | Round 1 | Round 2 | Round 3 | Round 4 | Round 5 |
| --- | --- | --- | --- | --- | --- | --- |
| Level 1: immediate value | 95 | 70 | 81 | 86 | 89 | 90 |
| Level 1: zero configuration | 100 | 75 | 80 | 83 | 83 | 83 |
| Level 2: practical business value | 90 | 78 | 77 | 82 | 85 | 86 |
| Level 2: personal assistant usability | 90 | 66 | 66 | 72 | 73 | 75 |
| Level 3: engineering utility | 90 | 80 | 86 | 88 | 89 | 89 |
| Level 3: integration flexibility | 90 | 76 | 79 | 85 | 85 | 85 |
| Differentiation between levels | 95 | 84 | 85 | 88 | 90 | 90 |
| Consistency with the tool's purpose | 95 | 72 | 75 | 79 | 86 | 88 |
| Overall | | 73 | 78 | 83 | 85 | 86 |

The builder did what round 4 asked, and the recorded results show it: both Level 1 weeks now say
what their verdict rests on, mark assumed times where the person looks, and show every block's
time; T9 starts from nothing and passes; round 4's checker holes are closed. No criterion meets its
target yet. The gains are smaller this round because running the same message more often exposed a
new limit (the verdict moves between runs) and the newest checker rule needs correcting. The
largest gaps are still the ones no AI session can close: a person, a real chat app fetching the
link after merge, and Level 2 in a real assistant.
