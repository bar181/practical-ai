Review, 30 November 2026, by a Claude reviewer agent that did not build the tool.

# Quality review: Plan my week

The standard is `projects/agentic-process/base/LEVELS.md`. I read every file the brief named, every
run record, the function check, and both README pictures at their last frame. I ran
`test_scripts.py` (21 tests, OK), `check_project.py` (layout ok), `check_links.py` (0 broken) and
the checker and export on scratch plans of my own in `/tmp/claude-0/review/`. I changed no file but
this one. A person has the last word.

## The rubric

| Criterion | Target | Score | Evidence |
| --- | --- | --- | --- |
| Level 1: immediate value | 95 | 70 | A real transformation, not a restatement: `runs/2026-11-30-instant-developer/round-2/reply.md` turns nine rough lines into a blocked week around standup, sprint planning and on call, and the checker passes it (`function-check/developer-check.json`, exit 0). But the first screen is a dense Markdown table of `<br>` cells and quarter hours ("27.25 h free ... 4.25 h spare"); no run drew the calendar `INSTANT.md` asks for when the chat can draw one. The headline swings with the chatbot's own guesses: the same bakery message gave "3 h do not fit" in round 1 (`instant-bakery/reply.md`) and "Everything fits" in round 2 (`instant-bakery/round-2/reply.md`). In 4 of the 5 single-week plans on record (bakery round 1, developer rounds 1 and 2, the Level 3 plan; the fifth, bakery round 2, fits) the tasks are fewer than the free hours and the overflow comes only from the 15% spare; two replies had to add a sentence explaining why the headline is not a contradiction. Bakery round 2 moved "payroll thursday" to Wednesday. The developer's "Does not fit" lists 0.5 h of a speculative spike while the flaky test that may block the team is pushed out |
| Level 1: zero configuration | 100 | 75 | The prompt is one message with no install (`README.md`, Try it now). But the link does not work today: `projects/plan-my-week/` is untracked on branch `daily/plan-my-week` and absent from `origin/main`, so the raw address returns nothing. No run fetched it: every note says the session was "given ... INSTANT.md as the content of the link" (`instant-*/note.md`; `function-check/results.md`, acceptance line 1 "not proven"). The fallback (paste the file) is in `guides/1-instant.md` only, not the README |
| Level 2: practical business value | 90 | 78 | The recurring jobs are the right ones and the simulated replies are good: T2 shows only what moved with arithmetic from now, T4 proposes one change from the person's own numbers and asks before saving, T5 flags the clash with the Wednesday call instead of moving it (`level-2-simulated/round-2/T2.md`, `T4.md`, `T5.md`). Against that: T1 inflated the "quarter longer" correction to 37% and stretched one-hour interviews to 1.5 h (`function-check/results.md`, defect 9); T4 miscounts "4 of 9 tasks" done. The rules were fixed in `SKILL.md` afterwards, but no run uses the current text |
| Level 2: personal assistant usability | 90 | 66 | `base/ASSISTANT.md` is short enough for an instruction box and answers plain words. But the set-up asks for three things (the instructions, `SKILL.md` as a file, `templates/my-week.md`), and nothing has run on any platform: every row in `_build/site.json` is "simulated" (Claude, outside the app) or "not tested". The parts that make Level 2 worth having, a saved set-up and a carry-over that survives into next week's chat, are the parts a simulation cannot show: T5 says "Saved." with no memory behind it, and round 2's friction 9 says the carry-over did not reach the new chat in T7. GrokBot and Muse are named with no word on how each keeps instructions |
| Level 3: engineering utility | 90 | 80 | A real, separate toolkit: `plan-format.md`, `check_plan.py` with exact errors and `--json`, `--baseline` and `due_time` added after the break attempts (`level-3/break-attempts.md`, `recheck-after-fixes.md`), `plan_to_ics.py`, 21 passing tests. Gaps I confirmed: a plan with 0% spare, the exact "crammed" week `INSTANT.md` calls a failure, exits 0 with only a warning; a task added after the baseline (an invented one) passes `--baseline` with exit 0; the checker has no "now", so a midweek replan's "arithmetic from now" cannot be checked; the format cannot hold an untimed event (the demo), a task fixed to a day beyond `on`, or a person's available days (Jess, Tue and Thu), so bakery round 2's moved payroll passed |
| Level 3: integration flexibility | 90 | 76 | Standard library only, CLI plus `--json`, a pure `check()` function, a plugin entry in `.claude-plugin/marketplace.json` and a portable skill folder. But there is no JSON Schema for programs in other languages; `check()` is not documented as an import; `plan_to_ics.py` builds each UID from date and start time, so re-exporting after a replan adds duplicate events instead of updating the moved ones; times are floating with no time zone; the checker accepts a `week_of` that is not a Monday, which the export then rejects |
| Differentiation between levels | 95 | 84 | Each level does something the others do not: one plan now; a standing planner with replan, what now, Friday review and memory; a format, checker and export for programs. The overlap: Level 1 and Level 2 give the same plan output, and Level 2 never uses the checker, so the only level that verifies the arithmetic is the one a business user will not see |
| Consistency with the tool's purpose | 95 | 72 | All three serve one job, and the rules (nothing invented, nothing sent, estimates never cut) hold in every run. But the records disagree with the runs: `_build/site.json` says "not yet tested" and "Not yet run" for every level while runs exist; `quality-results/README.md` is still the template titled "Quality results: Tool name" with every level "not yet run"; `guides/3-engineers.md` says "See the evidence" and links to that empty page; `demos` is empty. The hero (`_build/img/hero.svg`, `/tmp/claude-0/hero.png`) shows the bakery week at 31 h of tasks against 24 h free with 10.5 h not fitting: no run produced those numbers, and the two recorded bakery runs on the same list say 3 h and 0 h |

## Does each level deliver distinct, demonstrable value?

**Level 1: partly.** The value is real and was shown twice with a checker behind it: a rough list
becomes a week blocked around real meetings, with every task accounted for and nothing invented.
It falls short on "demonstrable" and "striking": the link has never been fetched by a chat app and
does not resolve today, the current `INSTANT.md` has had no run at all, and the result on screen is
a careful table rather than the visual week the hero promises.

**Level 2: partly.** The commands are the right recurring jobs, and the simulated replies to
"something came up", "what now" and "Friday review" are the best writing in the project. But it is
simulated only, the run used an earlier text, and the memory and carry-over that make it a standing
assistant rather than Level 1 repeated are not shown working anywhere.

**Level 3: yes.** A plan format, a checker with exact behaviour, a baseline guard and a calendar
export, each usable alone, with tests, a recorded run, five break attempts and a recheck after
fixes. Its limits (spare only warned, invented tasks not caught, no replan support) lower the score
but do not remove the value.

## Quality verdict on the Level 1 results

**Worth keeping, but not yet at the Level 1 bar.** The result is not a restatement of the input: a
person gets their week laid out around standups and on-call afternoons, a must list, and a draft
message for what slips, which takes most people twenty minutes and a calendar. The developer
example (`base/examples/developer-week.md`) is one a developer could follow on Monday with a few
edits, and the arithmetic checks out to the quarter hour.

It is not striking. Read as the person reads it, the first screen is: a two-line headline in
quarter hours, a must list, then a table whose cells hold four or five blocks joined by line breaks,
with untimed events ("Demo to product (fixed, time not given)") sitting in a Morning column. The
"number most people never see" is mostly the chatbot's own estimate: the same bakery list went from
"3 h do not fit" to "everything fits" between rounds because of a lunch assumption and changed
guesses. In most runs what "does not fit" is the 15% spare the tool itself keeps, so the honest
reading is "you have about enough time", which the headline makes look like an overload. The
visual calendar, the one thing that would make someone sit up, has never been produced in a run;
it exists only in the hero, with numbers no run made.

## The top five things to fix

1. **Run Level 1 and Level 2 on the current text, in real apps.** The last edits to
   `base/INSTANT.md`, `base/ASSISTANT.md` and `SKILL.md` came after every run. Once the folder is
   on `main`, send the README prompt, as written, in at least two chat apps that fetch the link
   (both recorded inputs), with one run where the chat draws the calendar. Run T1 to T7 from
   `level-2-tests.md` in a Claude Project and a ChatGPT Project, and record whether the set-up and
   the carry-over survive into a new chat. Put the runs and a new function check in
   `quality-results/runs/`, and replace `base/examples/developer-week.md` if the result changes.
2. **Make the hero true.** Redraw `_build/img/hero.svg` (and the README's alt text) from a recorded
   run: for example the developer week, 25.5 h of tasks, 27.25 h free, 2.5 h not fitting, or the
   bakery week as a run actually planned it. Today it shows 31 h against 24 h and 10.5 h not
   fitting, which no run produced. Add the before and after to `demos` in `_build/site.json`.
3. **Fill the evidence records.** Replace the template in `quality-results/README.md` ("Tool name",
   every level "not yet run") with the three layers per level and the platform table, and set each
   level's `evidence` in `_build/site.json` to what ran ("partly tested", who ran it, function,
   quality, links to the runs). `guides/3-engineers.md` already points readers there.
4. **Rework the Level 1 first screen in `base/INSTANT.md`.** Round every displayed hour to the half
   hour. Put "Does not fit", the decision, straight after the headline and before the week table.
   When tasks are fewer than free hours, say so in the headline ("You have time for it all, with
   less spare than you would like") rather than reporting an overload made by the spare. Fold a
   leftover under an hour into the spare instead of listing it (the developer's "0.5 of 4" spike).
   Name, in one line, the one estimate that would change the answer most, since the headline rests
   on guesses. Show untimed events under the table, not in a Morning or Afternoon cell. One block
   per line in the table.
5. **Close the checker's honesty gaps.** In `check_plan.py`: make spare below `buffer_share`,
   rounded up to the half hour as the skill does, an error (or an error under `--strict`); with
   `--baseline`, report tasks that are new unless marked `"added": true`; accept a `from` day and
   time so a replan is checked from now; reject a `week_of` that is not a Monday. In
   `plan_to_ics.py`, build UIDs from the task id and its block number, not the time, so a
   re-exported replan updates events. Add the fields to `references/plan-format.md` (an untimed
   event, a person's available days) and tests to `test_scripts.py`.

## Overall

**73 out of 100.**

A well-made planner whose engineering toolkit is solid and whose arithmetic holds in every run.
The Level 1 result is useful but not striking, the link has never worked, and the current text is untested.
The records and the hero claim less and more than the runs show; fix those before a person approves it.
