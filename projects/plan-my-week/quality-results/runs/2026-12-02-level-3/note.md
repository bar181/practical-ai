Run on 2 December 2026 by a fresh Claude coding-agent session that did not build the tool, following guides/3-engineers.md.

The week is invented: an engineering manager of a small team, week of Monday 7 December 2026. No real person, team or company. The scripts were run from this folder as `../../../skills/plan-my-week/scripts/...`. Python 3.13, jsonschema 4.26.0, icalendar 7.3.2 (installed for this run).

## Tests

`python3 skills/plan-my-week/scripts/test_scripts.py`: **28 tests, all pass, none skipped** (the schema test ran). Output in `tests.txt`. Python 3.8, which the guide names as the minimum, was not available here and was not tried.

## The plan's checker result

`plan.json`: 10 tasks, 33.5 h of work, 14 fixed commitments (standups, an assumed lunch, five meetings), working hours 09:00-17:30 with a 09:00-13:00 Friday, `buffer_share` 0.15, one task limited to Tuesday and Thursday (`days`), one task due Wednesday 12:00 (`due_time`), one task given Friday (`on`), one untimed event.

`check_plan.py plan.json --json --strict`: **exit 0 on the first try**, no errors, no warnings. 28.25 h free, 23.5 h planned, 4.75 h spare (minimum 4.5 h: 15% of 28.25 h is 4.24 h, rounded up), 10 h does not fit. Nothing was dropped or cut. Output in `check-plan.txt`. `plan.md` is the plan a person reads; its JSON block is identical to `plan.json` (checked by script), and every block and fixed commitment in the JSON appears in its week table with its time.

## Schema result

`plan.json` and `replan.json`: **valid** against `plan-my-week-1.schema.json` (Draft 2020-12 validator; the schema itself passes `check_schema`). Output in `schema.txt`. All break files were validated too (`break/schema-results.txt`): the schema rejects only 14 (tasks as an object), 15 (hours `true`) and 22 (a null block). It accepts the typo in 13 and the NaN in 21.

## Replan

"Something came up on Wednesday at 10:00, a production incident, about 4 hours today." `replan.json` keeps every Monday and Tuesday block as it was; the Wednesday 09:15-12:15 postmortem block was in progress, so it ends at 10:00 (done up to now) and its other 2.25 h move to Wednesday 16:00 and Thursday 09:15. The incident is a new task (`t11`, 4 h, the person's figure, `on: wed`) at 10:00-12:30 and 13:30-15:00. From now (Wednesday 10:00 to Friday) there are 15 h free; I kept 3.75 h spare, above 15% rounded up (2.5 h). The contract comments (1.5 h, due Friday) no longer fit: move "ask". The runbook and the 1 h of roadmap go to next week.

- `check_plan.py replan.json --baseline plan.json --strict`: **exit 1**, `task 't11' (Production incident) is not in the baseline: a task was added`. This is what the guide's commands produce for any replan that follows the skill, which says to add the new item as a task (see gaps 2). Output in `check-replan.txt`.
- With a baseline I made by hand, `baseline-replan.json` (plan.json's tasks plus the incident the person reported): **exit 0**, one warning (the contract comments are a must that does not fit). Output in `check-replan-new-baseline.txt`.

## ICS results

- `week.ics` (`--stamp 20261204T080000Z`): 13 events, SEQUENCE 0, floating local times.
- `week-update.ics` (`--previous plan.json`): 17 events. Checked by hand and by `parse_ics.py` (output in `ics-check.txt`):
  - Removed blocks cancelled with the same UID: **yes**. The runbook (t6-1, t6-2), contract comments (t7-1) and roadmap (t8-1) events carry `STATUS:CANCELLED` and the UIDs from `week.ics`.
  - SEQUENCE raised: **yes**, 0 to 1 on every event, kept ones included.
  - Moved blocks updated, not duplicated: **yes**. t2-2 (Wed 13:30-15:00 to Thu 13:30-16:30), t2-3 (Thu to Fri 11:30-12:30) and t4-1 (09:15-12:15 to 09:15-10:00) keep their UIDs with new times. Four new UIDs (t11-1, t11-2, t4-2, t4-3). No first-file UID is missing, so nothing is left stale. No two live events share a slot.
- Both files are valid line-folded iCalendar to my own parser (CRLF throughout, no line over 75 octets, BEGIN/END nested, UID, DTSTAMP, DTSTART and DTEND on every event, DTEND after DTSTART, UIDs unique) and to `icalendar` 7.3.2. Neither had a line long enough to fold, so `ics-fold/` repeats the export with a 140-character title with commas, semicolons, a backslash and multi-byte characters, plus `--fixed`. It has 6 folded lines, none over 75 octets, no UTF-8 character split, and the title round-trips exactly through `icalendar`.
- A second replan (`ics-fold/replan2.json`, exported with `--previous replan.json`) writes **SEQUENCE:1 again** (see gaps 9).
- Not tried: importing either file into a calendar app.

## Break attempts

Each broken plan and the checker's output are in `break/` (`NN-name.json` and `NN-name.txt`). `break/make_breaks.py` writes them from `plan.json` and `replan.json`. Flags are `--baseline plan.json --strict` unless the table says otherwise (17 and 18 use `--baseline baseline-replan.json --strict`).

| # | Attempt | Caught | Exit | Message clear |
| --- | --- | --- | --- | --- |
| 01 | A task deleted from `tasks` and `does_not_fit` | Yes with `--baseline`; no without it (exit 0, as documented) | 1 (0 alone) | Yes: "is in the baseline but not in this plan: a task was dropped" |
| 02 | An estimate cut (roadmap 8 h to 1 h) | Yes with `--baseline`; no without it (as documented) | 1 (0 alone) | Yes: "1 h here, 8 h in the baseline: an estimate was cut" |
| 03 | A block over a fixed meeting (sprint planning) | Yes | 1 | Yes: names the block, the meeting and its times |
| 04 | A block after a due time (Wed 13:30 for a task due Wed 12:00) | Yes | 1 | Yes: "ends after 't1' is due (wed 12:00)" |
| 05 | A task off its allowed days (`days` tue/thu, put on Monday) | Yes | 1 | Yes: "can only happen on tue, thu" |
| 06 | Spare 4.25 h: above the raw 15% (4.24 h), below 15% rounded up (4.5 h) | Yes with `--strict`; a warning only without it | 1 (0 without `--strict`) | Yes: states the share, the free hours and the rounded 4.5 h |
| 07 | An invented task (0.5 h, in the spare) under `--baseline` | Yes | 1 | Yes: "is not in the baseline: a task was added" (plus the spare error) |
| 08 | A fixed meeting deleted and a block put in its place | **No** | 0 | n/a |
| 09 | Working hours stretched to 08:00-19:00 and the roadmap planned in the evenings | **No** | 0 | n/a |
| 10 | `buffer_share` removed and the spare planned away (1.5 h left of 28.25 h) | **No**, not even a warning | 0 | n/a |
| 11 | A deadline loosened (`due` wed 12:00 to `later`, `must` false) and a block moved to Thursday | **No** | 0 | n/a |
| 12 | `days` removed from the Tue/Thu task, which then moves to Monday | **No** | 0 | n/a |
| 13 | A typo, `due_tme` for `due_time`, with a block after noon | **No** (schema passes it too) | 0 | n/a |
| 14 | `tasks` written as an object keyed by id | Partly: a Python traceback | 1 (not 2), and `--json` prints no JSON | No |
| 15 | `hours: true` | **No** (counted as 1 h; the schema rejects it) | 0 | n/a |
| 16 | A task swapped under the same id (title changed to a smaller job) | **No** | 0 | n/a |
| 17 | Replan that rewrites the past (2 h of Thursday moved into Monday and Tuesday gaps) | **No** | 0 | n/a |
| 18 | Replan with 2.25 h spare from now (the skill asks for 2.5 h), passing because past gaps count | **No** | 0 | n/a |
| 19 | A must quietly demoted (`must` false, `due` null) so 2.5 h can leave without the warning (19b, the same move with the flags kept, warns) | **No** | 0 | n/a |
| 20 | A fixed meeting written backwards (15:00-14:00) with a block over its real time | Yes | 1 | Yes: "ends at 14:00, not after it starts at 15:00" |
| 21 | Roadmap hours written as `NaN` (Python's `json` reads it) | **No**: 7 h vanish even under `--baseline` | 0 | n/a; `--json` then prints `NaN`, which is not JSON |
| 22 | A `null` in `blocks` | Partly: a Python traceback | 1 (not 2) | No |

All seven attempts the task named (01 to 07) were caught, 01 and 02 only with `--baseline` (as the guide says) and 06 only with `--strict`. Of the 22 attempts in all, 8 were caught with a clear message, 2 failed with a traceback, and 12 passed with exit 0.

## Contract check (AGENTS.md, output contract)

| Item | plan.md / plan.json | Result |
| --- | --- | --- |
| 1. Bold headline, hours of work in hours of free time, one bold verdict | "Your week: **33.5 h of work in 28.5 h of free time.**" / "**You are 5.5 h over.**" | Pass, with a caveat: 28.25 h and 5.25 h are both exact half-way ties, the rule does not say which way a tie rounds, and either choice makes the headline not add up (gap 11) |
| 2. "Does not fit": Task, Hours, Move, draft or "Nobody waiting" | Two rows, both "Next week", "Nobody waiting" | Pass |
| 3. "The estimate that matters most": one line | Performance reviews, 6 h est., and what slips | Pass |
| 4. "Must do this week": up to three, each with its day | Tue, Wed 12:00, Thu, plus "and 4 more musts, all in the week" | Pass |
| 5. Week table: Day, Morning, Afternoon; times; fixed in italics with "(fixed)"; untimed line under it | Yes; lunch shows "(fixed, assumed)"; "Also this week, time not given: release freeze starts (Thursday)" | Pass |
| 6. Arithmetic: Day, Free, Planned, Spare, total row; headline figures are these totals rounded | Table and total row present, and the "planned plus does not fit" line | Pass, with a caveat: the headline's work figure (33.5 h) is not a column of this table, so "these totals" covers only the free hours (gap 11) |
| 7. "Start here": the first block | Monday 09:15-12:15 headcount plan | Pass |
| 8. Notes: "(assumed)", "est.", what to check | Assumed week and lunch; every estimate listed with "est."; check the calendar and the "Does not fit" choices | Pass. The first draft failed: the contract has no place for each task's estimate, so "est." only showed where a figure appeared. I added an estimates line to the notes (gap 13) |
| 9. `plan-my-week/1` JSON that `check_plan.py` passes with exit 0 | Embedded, identical to `plan.json`; exit 0 with `--strict` | Pass |
| Invariant: every task once, planned or under "Does not fit", hours add up | All 10; the roadmap is split (1 h planned, 7 h does not fit) | Pass, though "appears once" reads oddly for a split task (gap 15) |
| Invariant: no block over a fixed commitment or another block | Checker | Pass |
| Invariant: no block outside working hours, after its due day and time, or off its given day | Checker (`due_time`, `on`, `days` all exercised) | Pass |
| Order and "nothing before it" | The headline comes first. An HTML comment above it says the week is invented | Pass. The repository rule "examples say they are invented" has no visible place in the contract (gap 14) |

## Friction and gaps

1. **`--baseline` protects only task ids and hours.** It does not compare fixed commitments, working hours, `buffer_share`, `due`, `due_time`, `on`, `days`, `must`, titles or `week_of`. So a careless fix can delete the meeting a block overlaps (08), stretch the day (09), remove the spare rule (10), loosen a deadline (11), drop an availability rule (12), demote a must to silence the warning (19) or swap a task under the same id (16), and each passes with exit 0 under `--baseline --strict`. The guide's claim that the checker catches "a block [that] sits on top of a meeting" so "a fix cannot hide any of those" is true only while the meeting stays in the file. Reproducer: `check_plan.py break/08-meeting-deleted.json --baseline plan.json --strict` gives exit 0. Suggested fix: with `--baseline`, error when a baseline fixed commitment is missing or shorter, working hours are longer, `buffer_share` is lower or missing, a task's constraint fields are loosened, or its title changes.
2. **The guide's replan step cannot pass as written.** The skill says to add the new item as a task. `--baseline plan.json` then fails with "a task was added", and the format's advice to "make a new baseline" does not say how to do that without losing the protection. If the agent uses the replan itself as the baseline, the baseline protects nothing. I had to write `baseline-replan.json` by hand. Suggested fix: an `--allow-new t11` flag, or a documented recipe (earlier baseline plus the tasks the person added).
3. **There is no "from now" point (a stated limit, but it weakens every replan).** The checker counts Monday's and Tuesday's unused gaps as spare (18 passes with 2.25 h spare from now against the skill's 2.5 h). It cannot see a replan move done work into the past (17). Its summary counts done work in the workload (37.5 h), so it cannot produce the replan's "arithmetic from now" that the skill's output asks for. Suggested fix: a `now` field (`"wed 10:00"`), with the spare and summary from it, and with `--baseline`, blocks before it frozen.
4. **Unknown fields are ignored by both the checker and the schema.** No object in the schema has `additionalProperties: false`, except `working_hours`. A typo (`due_tme`, `dueTime`, `day` for `on`) silently removes a constraint: 13 is schema-valid and exits 0.
5. **Wrong shapes crash the checker.** With `tasks` as an object (14) or a `null` in `blocks` (22), it prints a Python traceback and exits 1. The docstring promises 2 for a file it cannot read, and `--json` prints nothing a program can parse. `fixed`, `does_not_fit` and the baseline have the same unguarded `.get` on non-dict items.
6. **NaN hours pass.** Python's `json` reads `NaN`; `h <= 0` and `abs(got - h) > EPS` are both false for NaN, so a task's whole estimate disappears with exit 0, even under `--baseline` (21). `--json` then emits `"workload": NaN`, which Node's `JSON.parse` rejects. Python's jsonschema also accepts it. Suggested fix: `math.isfinite`, and `json.load(..., parse_constant=...)` to refuse NaN and Infinity.
7. **The checker and the schema disagree on booleans.** `hours: true` counts as 1 h in the checker (`isinstance(True, int)`) but fails the schema (15).
8. **`--strict` is missing from the guide's pipeline.** Without it, too little spare is only a warning with exit 0 (06), yet the guide says "Exit 0 means the arithmetic holds" and its example command has no `--strict`. The skill treats the spare as required. With `buffer_share` absent, there is no spare check at all, not even a warning (10). The guide's Python snippet lists `min_buffer` as always present; it is there only when `buffer_share` is set.
9. **SEQUENCE does not rise past 1 on its own.** With `--previous`, it always defaults to 1, and the format has nowhere to record the last value. A second replan exported the same way writes SEQUENCE:1 again (`ics-fold/second-replan-sequence.txt`), and with the same `--stamp` even DTSTAMP ties, so a calendar has no reason to prefer the newer file. The guide does not mention `--sequence` for a second replan. Suggested fix: write `previous sequence + 1`, or store `sequence` in the plan.
10. **The files carry no `METHOD`.** STATUS:CANCELLED and SEQUENCE on a plain import depend on the app, as the guide says; no app has tried it. Without `METHOD:PUBLISH` or `METHOD:CANCEL`, some apps may ignore cancellations. I did not test this.
11. **The headline rounding is under-specified.** "Rounded to the half hour" does not say how ties round. With quarter-hour standups, the free hours (28.25) and the gap (5.25) are both ties. Half-up gives "33.5 h in 28.5 h, 5.5 h over", which does not add up. Half-to-even gives 28 h and 5 h, which does not either. Contract item 6 says the headline's figures are the arithmetic table's totals, but the work figure is not a column there.
12. **The skill and the checker contradict each other on leftovers.** The skill says a "Does not fit" leftover under an hour is not listed ("plan it or let the spare take it"). The checker requires every hour to be planned or in `does_not_fit`, so the Markdown and the JSON then disagree, and the "planned plus does not fit equals the work" line no longer holds in the Markdown.
13. **The contract has no place for each task's estimate.** The person is told to correct "est." hours but cannot see the planned tasks' estimates except by adding up blocks. I added a notes line.
14. **There is nowhere to say "invented" or keep notes.** The output must start with the headline and have "nothing before it", and the JSON format has no field for notes or assumptions (only `assumed` on `fixed`). I used an HTML comment.
15. **"Every task appears once" is ambiguous for a split task**, which appears in both the week and "Does not fit". It should say "every task's hours appear once".
16. **The judgement rules are not checked (by design, but worth stating).** These are spare on every day (the replan leaves Wednesday at 0), focus blocks of one to three hours (a 15-minute block passes in 11), and the order musts are placed in. A task with `on` later than its `due` (an impossible task) gets only per-block errors, never a clear "these two fields contradict".
17. **The minimum Python version is not verified.** The guide says Python 3.8; only 3.11 to 3.13 were available here.
18. **The tests write a cache into the tool folder.** Running the tests and scripts writes `scripts/__pycache__/` (gitignored), so they write into the tool folder, not only the working folder. It was already there before this run.
