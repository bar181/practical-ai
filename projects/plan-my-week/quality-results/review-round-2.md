Review round 2, 30 November 2026, by a Claude reviewer agent that did not build the tool.

# Quality review, round 2: Plan my week

The standard is `projects/agentic-process/base/LEVELS.md`. I read round 1's review, every file the
brief named, the round 3 Level 1 runs, the Level 2 round 2 simulation, the Level 3 runs and the
recheck, and both pictures at their last frame (`/tmp/claude-0/hero.png`, `/tmp/claude-0/gv.png`).
I transcribed the two round 3 replies and ran the checker on them
([`runs/2026-11-30-function-check/round-3/results.md`](runs/2026-11-30-function-check/round-3/results.md)).
I ran `test_scripts.py` (24 tests, OK), `check_project.py` (layout ok), `check_links.py` (its only
broken links were to this file, before I wrote it), and the checker and the calendar export on broken
copies of the bakery plan in `/tmp/claude-0/review2/`. I wrote only this file and the round 3
function-check folder. A person has the last word.

## The rubric

"AI cannot close" marks a limit no AI session can remove: no person has run it, no real chat app or
assistant has, the link resolves only after merge. Everything else is the builder's to fix.

| Criterion | Target | Score | Evidence |
| --- | --- | --- | --- |
| Level 1: immediate value | 95 | 81 | Round 3 is a real step up. Both replies open on the decision: "**It only fits if nothing goes wrong.** I kept 4 h spare for surprises and moved 1 h", then "Does not fit" with a move and a draft, then "The estimate that matters most" (`runs/2026-11-30-instant-bakery/round-3/reply.md`, `instant-developer/round-3/reply.md`). Both pass the checker with 0 errors and 0 warnings, also with `--strict`; every task is kept, "payroll thursday" stays on Thursday, the demo and talk sit under the table, the spare meets the rounded 15%, and the right verdict is chosen each time (`function-check/round-3/results.md`). What keeps it short of 95: the first screen is still text and a table, and the calendar view that would make someone sit up has never been produced in any run ("It ran no code and drew no artifact", both notes). The evidence rests on two inputs the builder wrote, run three times, and `INSTANT.md` now quotes their phrases as its examples ("on call, eats half the day", "demo Thursday", "payroll Thursday"), so round 3 shows these two weeks work, not that an unseen week does. Builder can fix: a third input it did not write, and a run in a session that can draw. AI cannot close: a person's reaction |
| Level 1: zero configuration | 100 | 80 | One message, no install, no account (`README.md`, Try it now). But the link still does not resolve: `projects/plan-my-week/` is untracked on `daily/plan-my-week`, absent from `main`, and every run was handed `INSTANT.md` as the link's content (`round-3/note.md`, both). AI cannot close: the link resolves only after merge, and a real chat app fetching it. Builder can fix: the "paste the file instead" fallback is still only in `guides/1-instant.md`; the README, where people copy the prompt, has none |
| Level 2: practical business value | 90 | 77 | The jobs are the right ones and the simulated replies remain good: T2 moves only what has to move, T4 draws one change from the person's own numbers, T5 flags the clash with the Wednesday call and asks (`level-2-simulated/round-2/T2.md`, `T4.md`, `T5.md`). Nothing new has run since round 1. The simulation is dated 06:57; `ASSISTANT.md` changed at 06:58 and `SKILL.md` at 07:14, so the T1 fixes (rounding, meetings keep their length) and the new headline and verdict are untested at Level 2. T1's reply still shows the old headline ("24 h of tasks, 32 h free ... 3 h more to spare"), which no longer matches the skill's output. Builder can fix: re-run T1 to T7 on the current text |
| Level 2: personal assistant usability | 90 | 66 | Unchanged. `ASSISTANT.md` fits an instruction box, but set-up is still three pieces (instructions, `SKILL.md` as a file, `templates/my-week.md`). Every platform is "simulated" (Claude, outside the app) or "not tested" (`_build/site.json`, `quality-results/README.md`). The two things that make Level 2 more than Level 1 repeated, a saved set-up and a carry-over that survives into next week's chat, are still not shown: T5's "Saved." has no memory behind it, and the session's friction 9 says the carry-over did not reach the new chat in T7. Nothing says how GrokBot or Muse keep instructions. AI cannot close: a person running it in a Claude or ChatGPT Project. Builder can fix: say per platform where the set-up and the carry-over live |
| Level 3: engineering utility | 90 | 86 | Clearly better. The format now holds `on`, `days`, `due_time` and untimed `events`; the checker enforces them, rejects a `week_of` that is not a Monday, reports an added task under `--baseline`, and makes too little spare an error under `--strict` (`check_plan.py`, `references/plan-format.md`). I confirmed each on broken copies: payroll moved off Thursday, Jess on Friday, an invented task, a crammed week, a Tuesday `week_of`, all exit 1. 24 tests pass. Left: no "from now" for a replan (`plan-format.md` says so); the checker compares the raw share while the skill rounds the spare up to the half hour, so a plan can pass `--strict` and still break the skill's own step 6; and the recheck of the fixes is by the builder session (`level-3/recheck-after-fixes.md`, which also still says "20 in all"), with no independent session re-running the engineer guide on the current scripts |
| Level 3: integration flexibility | 90 | 79 | Standard library, CLI plus `--json`, a pure `check()`, a plugin entry, a portable skill folder. Event IDs now come from the task and its block number, so a moved block keeps its ID (I checked: `t3-1` moves from Thursday to Wednesday). Still missing: a JSON Schema for programs in other languages; `check()` documented as an import; `SEQUENCE` in the export, which calendars use to accept an update, and a cancel for a block a replan removes, so a shorter replan leaves stale events; time zones (floating times, stated as a limit). No calendar app has imported the file (`quality-results/README.md`, "Not yet checked") |
| Differentiation between levels | 95 | 85 | Each level does something the others do not: one plan now; a standing planner with replan, what now, Friday review and memory; a format, checker and export for programs. The overlap is unchanged: Level 2 never runs the checker, so the only level that verifies the hours is the one a business user does not see. Level 2's distinct value, the memory, is the part never shown working |
| Consistency with the tool's purpose | 95 | 75 | The rules hold in every run, the evidence page is now real (`quality-results/README.md`), and the hero is redrawn from round 3's bakery run: 23 h against 26 h, "It only fits if nothing goes wrong", the tap handed off, every block where the run put it. Against that: `_build/site.json` still says `"status": "not yet tested"`, `"text": "Not yet run."` and `"runs": []` for all three levels, and `"demos": []`, while the README and the evidence page describe three rounds of runs; LEVELS.md says the website reads this file, so the website would say "Not yet run". The hero's to-do list shows 9 of the run's 11 lines (no flour call, no Q3 receipts) yet "Receipts" appears in its week, a picture of a tool whose rule is "every task appears once" showing a task from nowhere; the alt text says "nine lines". `AGENTS.md`'s contract says "the total spare is the headline's spare", but the headline now rounds and the developer run shows 4.5 h against 4.75 h. The tool is not in `llms.txt`, `docs/README.md` or the root `AGENTS.md` routing table. The project `AGENTS.md` says `quality-results/` holds "the paper", and `_build/img/gist-visual.svg` exists, but there is no paper. The README's "what it is" paragraph is 68 words; the rule is 40 to 60 |

## Does each level deliver distinct, demonstrable value?

**Level 1: yes, demonstrated on two inputs; not yet striking enough for the bar.** A rough list
becomes a checked week with the decision on top, twice, with no rule broken and a checker behind
it. "Demonstrable" now holds for these two inputs. It falls short because no run reached the link
the way a person will, no run drew the calendar, and the inputs are the ones the instructions were
tuned on.

**Level 2: partly.** The commands are the right recurring jobs, and the replan, what-now and Friday
replies are good. But it is simulated only, on text that has since changed, and the memory and
carry-over that make it a standing assistant are not shown working anywhere.

**Level 3: yes.** A format, a checker with exact behaviour that now covers the person's own
constraints, a baseline guard against dropped, added or cut tasks, and a calendar export, each
usable alone, with tests and break attempts. The limits (no replan point, spare rounding,
calendar updates) lower the score, not the value.

## Quality verdict on the round 3 Level 1 results

**A person would be glad of both, and would use them on Monday.** The bakery owner reads, in two
lines, that the week only fits if nothing goes wrong, that the tap is the thing to hand off, with
a message ready, and that the grant estimate is the one to watch. Then a week that keeps payroll on
Thursday, trains Jess on a day she is in, cleans the walk-in before the inspector and finishes the
grant on Thursday because Friday's desk time ends at 1. The developer gets the speculative spike,
not the flaky test, as the thing that gives, and the CSV export done two days before the demo. The
notes are honest and short: what was assumed, what to check, and "the tap went to 'Does not fit'
only because it came last on your list". That last line is the tool at its best.

**The first screen is better, but striking only in words.** Round 1's complaint, a dense table of
quarter hours, is fixed: the verdict and the decision now come first, and the headline is round
numbers. What the person does not see is the week as a picture, which is what the hero promises
and what would make the first screen land at a glance. The table cells still chain three or four
blocks with semicolons or dots, and blocks at noon fall in either column. Read as a person reads
it, this is a very good planning reply, not yet a "sit up" moment.

## What changed since round 1

| Round 1 fix | Done? | What I found |
| --- | --- | --- |
| 1. Run Level 1 and Level 2 on the current text, in real apps | Partly | Level 1 ran a third round, on the current text but for two later clarifications, by fresh sessions; not in a real app, and not via the link. Level 2 was not re-run after `ASSISTANT.md` (06:58) or `SKILL.md` (07:14) changed |
| 2. Make the hero true; add before and after to `demos` | Partly | The hero is redrawn from round 3's bakery run and its numbers match it. Its to-do list drops two of the eleven lines. `demos` is still empty |
| 3. Fill the evidence records | Partly | `quality-results/README.md` is real now: three layers per level, a platform table, "Not yet checked". `_build/site.json` `evidence` is unchanged: "not yet tested", "Not yet run.", no runs |
| 4. Rework the Level 1 first screen | Mostly | Done: verdict first, three verdicts, "Does not fit" before the week, the estimate that matters most, the headline to the half hour, untimed events under the table, a leftover under an hour folded into the spare. Not done: one block per line in the table cells |
| 5. Close the checker's honesty gaps | Mostly | Done: `--strict`, added tasks under `--baseline`, `week_of` must be Monday, stable event IDs, and new fields (`on`, `days`, `due_time`, `events`) with checks and tests. Not done: a `from` point for replans (documented as not yet), and the checker's spare still differs from the skill's rounded spare |

Also from round 1: the README still has no paste fallback for the link; there is still no JSON
Schema; the round 2 function check's defects 1, 2, 4 and 11 do not recur in round 3.

## Remaining fixes, most important first

1. **Bring `_build/site.json` in line with the evidence.** Set each level's `evidence` (status
   "partly tested", who ran what, function, quality, `runs` links) and fill Level 1's `demos` with
   the bakery before and after from round 3. Today the file the website reads says "Not yet run".
2. **Run Level 1 on an input the builder did not write, in a session that can draw.** A third,
   unseen week (a teacher, a student, a manager), sent as the README prompt, in a chat that draws
   artifacts, so the calendar view appears in a run at least once. Then function-check it. If the
   calendar is good, it becomes the first screen's picture.
3. **Re-run Level 2, T1 to T7, on the current `ASSISTANT.md` and `SKILL.md`,** ideally in a real
   Claude or ChatGPT Project (a person), and record whether the set-up and the carry-over reach a new
   chat. Until then, say in `guides/2-business.md` exactly where the carry-over lives on each
   platform, and what to paste when it does not.
4. **Make the hero's to-do list the run's eleven lines,** or at least include the Q3 receipts and
   the flour call that appear in its week, and update the alt text.
5. **Fix the small contradictions:** `AGENTS.md` contract line 6 ("the total spare is the
   headline's spare") against the headline's rounding; the README's "what it is" to 60 words; the
   README's Try it now gains the one-line "if the chat cannot open links, paste `INSTANT.md`";
   `recheck-after-fixes.md` says 20 tests; `AGENTS.md` mentions a paper that does not exist (write
   it, or drop the word); add the tool to `llms.txt` with `build_index.py`, and to `docs/README.md`
   and the root `AGENTS.md` table when the owner wants it listed.
6. **Level 3:** make the checker round the minimum spare up to the half hour, as the skill does,
   under `--strict`; add `SEQUENCE` and a cancel for removed blocks to `plan_to_ics.py`; publish a
   JSON Schema for `plan-my-week/1`; have a separate session re-run the engineer guide on the
   current scripts.
7. **Level 1 table polish in `INSTANT.md`:** one block per line in a cell, a block that starts at
   noon or later goes under Afternoon, and some spare on every day where the week allows it.

## Overall

**78 out of 100** (round 1: 73).

The Level 1 result is now correct and well judged on both inputs, and the checker covers the person's own constraints.
It is not yet striking: no run drew the week, the inputs are the builder's own, and the link has never been fetched.
`site.json` still says nothing has run, Level 2 is untested on its current text, and the memory that defines it is unshown.
