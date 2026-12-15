Review round 3, 2 December 2026, by a Claude reviewer agent that did not build the tool.

# Quality review, round 3: Plan my week

The standard is `projects/agentic-process/base/LEVELS.md`. I read round 2's review and its remaining
fixes, the README, `AGENTS.md`, `_build/site.json`, `base/INSTANT.md`, `base/ASSISTANT.md`, the three
guides, the skill, the plan format, the schema, both scripts, the paper and the hero's text. For the
new evidence I read both Level 1 runs (message, reply, note) and looked at all four screenshots, the
function check, the Level 2 round 3 replies with their judgement and the T2 and T6 replay, and the
Level 3 note and the builder's recheck. I compared file times with `git diff` to see which text
changed after which run.

I ran `test_scripts.py` (33 tests, OK), `check_project.py` (layout ok) and `check_links.py` (0 broken
links before this file). I re-ran all 22 Level 3 break files on the current checker myself, and wrote
eight more broken copies in `/tmp/claude-0/review3/`. I wrote only this file. A person has the last
word.

## What changed after the runs

The Level 1 runs finished at 06:53 to 06:54; `INSTANT.md`, `SKILL.md` and `ASSISTANT.md` changed at
07:03. The diff against the commit shows more changed than the five items in the brief. Besides the
headline rounding, the over verdict that names the moved hours, spare only in gaps of half an hour
or more, stacked days on a phone, and inferred musts marked assumed, these also changed after the
runs: hours given two ways ("school 8:30-3:30", "not after 9pm"), a commitment with a start but no
length, day names read as days of the planned week, and a leftover under an hour now listed. Each
answers a friction the two Level 1 sessions reported. None has run at Level 1. So the Level 1
evidence is for the text before these fixes, and the fixes are untested promises. I weigh that
below.

## The rubric

"AI cannot close" marks a limit no AI session can remove: no person has run it, no real chat app or
assistant has, the link resolves only after merge. Everything else is the builder's to fix.

| Criterion | Target | Score | Evidence |
| --- | --- | --- | --- |
| Level 1: immediate value | 95 | 86 | Round 2's main fix is done. Two new weeks, written by a session that never saw the instructions, gave full plans and drawn calendars. Both pass the checker with exit 0, also with `--strict`. Every task is kept once: 14 of 14 for the teacher and 12 of 12 for the designer, none invented, every given deadline kept ([function check](runs/2026-12-02-function-check/results.md), checks 1 and 2). The designer's laptop calendar is the first result in three rounds that makes someone sit up: a work-against-free bar, due-time lines, the week to scale and a "Does not fit: 7 h" panel. Short of 95: the designer headline does not add up. It says "30.5 h of work in 28 h", "2.5 h over" and "7 h moves out", but the table says 28.25 h (results, check 3). The teacher's phone calendar hides Thursday and Friday behind a sideways scroll. A quarter of the spare in both plans is 15-minute slivers. The teacher reply never states five of its estimates. The text now addresses each of these, but no run has shown it working. Builder can fix: re-run both inputs on the current text. AI cannot close: a person's reaction |
| Level 1: zero configuration | 100 | 83 | The README now has the fallback: "Your chatbot cannot open links? Paste `base/INSTANT.md` in place of the link" (`README.md`, Try it now). One message, no install, no account. Both runs still had `INSTANT.md` handed over as the link's content ("given only message.txt, and INSTANT.md as the content of the link", both `note.md`). The folder is committed on `daily/plan-my-week` but not on `main`, so the raw link still returns nothing. AI cannot close: the link resolves only after merge, and a real chat app fetching it |
| Level 2: practical business value | 90 | 82 | Round 2's fix 3 is done: T1 to T9 re-ran on the current text, judged by a separate session ([`judgement.md`](runs/2026-12-02-level-2-simulated/judgement.md)): 6 pass, 3 partial, 0 fail, "No arithmetic error found". The builder then changed the replan and "Plan next week" rules and replayed T2 and T6 ([`round-2/`](runs/2026-12-02-level-2-simulated/round-2/)). The replayed T2 is what a person wants: "I used today's spare first, then moved only what the fix sat on top of", with a draft line for the moved interview's candidate. The replayed T6 plans at once, with Wednesday to 15:00 and the 15:00 call "left where it is". Short of 90: the replay was not judged by a separate session. T9 did not run under its own start condition ("with no set-up saved"). The judgement lists 18 of 23 frictions as not addressed, among them lunch on a short day, rounding ties per task, and whether interviews are musts. Builder can fix: have a separate session judge the replay, and re-run T9 as written. AI cannot close: a real Project |
| Level 2: personal assistant usability | 90 | 72 | Clearly better than round 2's 66. The assistant is now honest about memory: T5 says "a new chat will not see it", and T9 says "I cannot change your project instructions from here". `guides/2-business.md` has a new section, "Where your set-up and carry-over live", with a test ("open a new chat and ask 'what is my week set-up?'"). T8 shows a pasted carry-over planned in a new chat without counting the quarter twice: "The carry-over hours already include your quarter". Still: set-up is three pieces. The carry-over survives only because the person pastes it, and a set-up change made after Friday is lost (T8 planned Wednesday to 16:30 against the person's wish, `note.md` friction 19). Every platform is "simulated" or "not tested". `_build/site.json` still says "Remember: ... Updates the saved set-up and shows it", the wording the instructions moved away from. AI cannot close: a person in a Claude or ChatGPT Project, and GrokBot or Muse at all |
| Level 3: engineering utility | 90 | 88 | Strong progress. A fresh coding-agent session followed the engineer guide and broke the checker 12 times out of 22 ([`level-3/note.md`](runs/2026-12-02-level-3/note.md)). The builder then made `--baseline` guard fixed commitments, hours, the spare share and every task rule. It added `--new` and a replan point `from`, and rejected NaN, `true` and bad shapes without a traceback. The recheck is the builder's, but I re-ran all 22 break files myself: every broken plan exits 1 and the control 19b exits 0. 33 tests pass. Three gaps I found on my own copies: (1) the skill now says spare counts only "as gaps ... of at least half an hour each (quarter-hour slivers do not count)" (`SKILL.md` step 6), but the checker counts slivers, so the two Level 1 plans still pass `--strict` though only 2 h of the teacher's 3 h minimum is usable. (2) With `--strict` and no baseline, a plan with no `buffer_share`, or `buffer_share: 0`, exits 0, while the guide says "Exit 0 means the arithmetic holds and the spare is kept" (my copies A and B). (3) Under `--baseline`, a replan can add a fixed commitment nobody reported and shed an hour of a must into "Does not fit": exit 0 with only a warning (copy C2). A replan that leaves out `from` can also rewrite the past: exit 0 (copy D3; with `from`, exit 1) |
| Level 3: integration flexibility | 90 | 85 | Round 2's gaps are mostly closed: a JSON Schema (draft 2020-12, `additionalProperties: false` on every object), `from check_plan import check` documented in the guide, `SEQUENCE` and `STATUS:CANCELLED` with `--previous`, and stable event IDs. The fresh session checked line folding and multi-byte titles with `icalendar` ([`level-3/note.md`](runs/2026-12-02-level-3/note.md), ICS results). Left: times are floating, with no time zone. The export keeps no state, so a second replan needs `--sequence 2` by hand. It writes no `METHOD`. The checker only warns on unknown fields where the schema rejects them, so the two disagree. No calendar app has imported a file. Builder can fix all but the last, which needs a person or a real app |
| Differentiation between levels | 95 | 88 | Each level now shows something the others do not. Level 1 gives the week as a picture in one message. Level 2 gives the standing jobs (replan, what now, Friday review, carry-over), each shown working in a simulation. Level 3 gives a format, a checker that a fresh session could not break after the fixes, and a calendar export. The overlap from round 2 remains: Level 2 never runs the checker, and Level 1's sliver rule is now one the checker does not know, so the levels disagree on what counts as spare |
| Consistency with the tool's purpose | 95 | 79 | Done since round 2: the hero's to-do list now has the run's eleven lines, Q3 receipts and the flour call included. `AGENTS.md` contract line 6 now matches the rounding. The README's "what it is" is 60 words. `paper.md` exists. The tool is in `llms.txt`, `docs/README.md` and the root `AGENTS.md`. Against that, the evidence records stop at 30 November. `_build/site.json` has no 2 December run, its Level 1 `demos` is still `[]`, and its Level 3 capability and evidence say "24 tests" (the guide says 33). `quality-results/README.md` still lists "Inputs not written by the builder" and "the optional calendar drawing" as not checked, both now done. The README status and `docs/README.md` say "30 November 2026". `paper.md` says "24 tests". The guide's simulated-run links point at the 30 November replies. The project `AGENTS.md` contract has no line for the half-hour spare rule that `INSTANT.md` and `SKILL.md` now carry. The website reads `site.json`, so today it would not show the tool's best result |

## Does each level deliver distinct, demonstrable value?

**Level 1: yes, now on weeks the builder did not write.** A teacher's chaotic, period-based week
and a freelance designer's client week each became a checked plan and a drawn calendar from one
message, with every task kept and nothing invented. The designer's laptop calendar is the striking
first screen that rounds 1 and 2 lacked. Two things hold it back. The fixes made after these runs
are unproven, and no real chat app has fetched the link.

**Level 2: yes, in simulation.** The weekly jobs now work end to end on the current text. Plan,
replan, what now, Friday review, a pasted carry-over in a new chat and set-up all ran, and no reply
claims a save it cannot make. What makes it a capability rather than a prompt, the set-up living in
the assistant, is still only described. No real Project has run it.

**Level 3: yes.** A format with a schema, a checker that survived 22 break attempts after its
fixes, a replan point, and a calendar export that updates and cancels. Each part works alone and
has tests. The gaps above are about the checker lagging the skill's newest rule and trusting the
caller, not about missing parts.

## Quality verdict on the two new Level 1 results

**The teacher would be glad of it, and would believe it.** The first two lines say what every
teacher suspects: "22.5 h of work in 17 h of free time. You are 5.5 h over." The plan is honest
about the cost. It marks evenings to 21:00, puts mock marking straight after parents' evening, and
says so plainly: "It is the hardest block in the week, and there is no spare that day." The
choices are sensible: mocks finished Wednesday night because Thursday morning is off site, prep on
Tuesday evening after Dev's printouts, the food shop handed to the partner with a message ready.
Its weak points are a person's weak points too. The whole week rests on an assumed timetable of
period times. The nursery evening, assumed at 17:15 to 19:30, shows as "(fixed)" in the table. The
top three musts are the small tasks (agenda, prep, cover) while the mocks, the real risk, sit in
"and 5 more". Five of the estimates (the agenda, cover work, prep, card and post office) appear
nowhere, so the person cannot correct them.

**The teacher's calendar works on a laptop and fails on a phone.** On a laptop it is clear: grey
fixed time, blue musts, red due lines ("Agenda due 15:30", "Mocks back 11:30"), dashed spare and the
"Does not fit" panel with drafts. Small faults: the "Prep due 16:00" and "Reports due 17:00" labels
cover two block names, and the legend's "Due" swatch sits as a stray orange dash at the page's left
edge. On a phone (`calendar-phone.png`) only Monday, Tuesday and part of Wednesday show. Thursday
and Friday, the mocks and reports days, are off screen with no cue. A teacher checking this on a
phone between lessons would miss the two days that matter most.

**The designer's is the best result the tool has produced.** The laptop page reads in five
seconds. It shows "30.5 h of work in 28 h", two bars (planned against "Does not fit 7 h", planned
against "Spare 4.75 h"), Priya's files on Monday, "Harbourlight due 12:00" on Wednesday, "DECK DUE
11:00" on Friday, and the five tasks that move. The judgement is good: the pitch deck keeps the
person's 10 h, starts the day after the brand files arrive, and has a nudge to Priya ready. The tax
estimate goes to Monday 14 December, before it is due on the 15th. The software renewal says
"check the lapse date now". On a phone the days stack and read well. What a person would notice:
the headline's 28 h sits above a bar that says 28.25 h, and "2.5 h over" plus "4.75 h spare" makes
7.25 h, not the 7 h moved. Short fixed blocks lose their text on a laptop ("Nursery run (fixed)" is
cut). On the phone the bars cut "Does not fit 7 h" to "Does not f". Friday's only lunch is "spare,
eat", which spends spare on lunch.

**Read as a person reads them:** both are worth keeping, and the designer's is worth showing. The
numbers problem in the designer headline and the teacher's phone calendar are exactly what the
07:03 text changes target. Until a run shows those changes working, they are still faults in the
recorded result.

## What changed since round 2

| Round 2 fix | Done? | What I found |
| --- | --- | --- |
| 1. Bring `_build/site.json` in line with the evidence | Partly | `evidence` is filled for 30 November ("partly tested", who ran what, function, quality, runs). `demos` is still empty, and nothing from 2 December is in it |
| 2. Run Level 1 on an unseen input, in a session that can draw | Done, simulated | Two inputs written by a separate session, two drawn calendars with laptop and phone captures, function-checked by another session. Not a real app, not via the link |
| 3. Re-run Level 2 on the current text; say where the carry-over lives | Mostly | T1 to T9 ran and were judged. T8 shows the carry-over in a new chat. The guide has "Where your set-up and carry-over live". The T2 and T6 replay is not independently judged, and not in a real Project |
| 4. Make the hero's to-do list the run's eleven lines | Done | The hero lists all eleven, with "Q3 receipts" and "call the flour supplier"; the alt text says "eleven lines" |
| 5. Fix the small contradictions | Mostly | `AGENTS.md` rounding line, README word count, the paste fallback, `paper.md` and `llms.txt` are done. New stale lines appeared: "24 tests" in `site.json` and `paper.md` |
| 6. Level 3: spare rounding, `SEQUENCE` and cancel, a schema, an independent re-run | Mostly | All four are done; the re-run found 12 more holes, which the builder fixed. The recheck after the fixes was the builder's own; I re-ran it and it holds |
| 7. Level 1 table polish | Done in the text | One block per line and the noon rule appear in both replies. "Some spare every day" is in the text, but both replies left Monday and Tuesday a 15-minute sliver |

## Remaining fixes, most important first

1. **Re-run Level 1 on the teacher and designer inputs, on the current `INSTANT.md`.** Use fresh
   sessions that can draw, with laptop and phone captures and a separate function check. Confirm
   five things. The designer headline adds up (28.5 h, 2 h over, with the moved hours named). The
   teacher's calendar stacks on a phone. No 15-minute spare is counted. Every task's hours appear in
   the notes. Inferred musts are marked assumed. This turns nine untested text changes into
   evidence. Builder can fix.
2. **Bring the evidence records up to 2 December.** In `_build/site.json`, add the new runs to each
   level's `evidence`. Fill Level 1's `demos` with the designer's message and its laptop calendar
   (or the re-run's), with alt text. Change "24 tests" to 33, and change the "Remember" command to
   "shows your whole set-up as one block to paste where the instructions live". Do the same in
   `quality-results/README.md` (remove the two "not yet checked" items that are now done, add round
   3), in `paper.md`, in the README status and `docs/README.md` dates, and in the guide's run links.
   Today the file the website reads hides the tool's best result. Builder can fix.
3. **Make the checker match the skill's spare rule.** Under `--strict`, count only gaps of at least
   half an hour toward the minimum spare (report slivers separately), and treat a missing or zero
   `buffer_share` as the skill's 0.15. Otherwise the guide's "exit 0 means ... the spare is kept"
   is not true. Add the half-hour rule to the `AGENTS.md` contract and `plan-format.md`. Builder
   can fix.
4. **Close the two replan holes.** Under `--baseline` with `--new`, make a fixed commitment that is
   not in the baseline an error unless it is named (for example `--new-fixed`), so a replan cannot
   invent a meeting to shed a must. Make `from` required when `--new` is given, or warn when a
   replan under `--baseline` has no `from`. Builder can fix.
5. **Have a separate session judge the Level 2 replay and run T9 as written**, in a new chat with
   no set-up saved. Then decide two frictions the judgement lists as open: lunch on a short day when
   the set-up says "every day", and rounding ties in per-task estimates. Builder can fix.
6. **Run Level 2 in a real Claude or ChatGPT Project, and Level 1 via the real link after merge.** A
   person, T1 to T9 from `level-2-tests.md`, recording whether the set-up and the pasted carry-over
   reach a new chat. Then import `week.ics` and `week-update.ics` into one calendar app. AI cannot
   close.
7. **Polish the calendar.** Keep due labels off block names. Give the legend swatch its own class.
   Let short blocks show at least their name. Mark assumed fixed time "(assumed)" in the table, not
   only in the notes. Rank "Must do this week" by risk when a large must sits behind small ones.
   Builder can fix.

## Overall

**83 out of 100** (round 1: 73, round 2: 78).

| Criterion | Target | Round 1 | Round 2 | Round 3 |
| --- | --- | --- | --- | --- |
| Level 1: immediate value | 95 | 70 | 81 | 86 |
| Level 1: zero configuration | 100 | 75 | 80 | 83 |
| Level 2: practical business value | 90 | 78 | 77 | 82 |
| Level 2: personal assistant usability | 90 | 66 | 66 | 72 |
| Level 3: engineering utility | 90 | 80 | 86 | 88 |
| Level 3: integration flexibility | 90 | 76 | 79 | 85 |
| Differentiation between levels | 95 | 84 | 85 | 88 |
| Consistency with the tool's purpose | 95 | 72 | 75 | 79 |
| Overall | | 73 | 78 | 83 |

Every criterion rose, and Level 1 now has a result worth showing: unseen weeks, drawn calendars,
every task kept. No criterion yet meets its target. The biggest builder gaps are proving the 07:03
text changes at Level 1, and updating the records the website reads. The gaps no AI session can
close are unchanged: a person, a real chat app fetching the link after merge, and Level 2 in a
real assistant.
