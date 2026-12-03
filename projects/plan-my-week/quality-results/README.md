# Quality results: Plan my week

What has been checked for each level, who ran it, and where the raw evidence is. Nothing in `runs/`
is edited after the run that made it. Each level's summary is also in `_build/site.json` under
`evidence`, which the README's status and the website show. Every input is invented.

**In one line:** built by AI on 30 November 2026, run and reviewed by AI sessions on 30 November,
2 December and 3 December 2026. No person has tried any level, and no chat app has fetched the Level 1 link (it
points to `main`, where the folder appears only once the pull request is merged).

## Each level, in three layers

A structural pass is not a functional pass, and a functional pass is not a quality pass
(`projects/agentic-process/base/LEVELS.md`).

| Level | Structure | Function: what ran, who ran it, what the checks found | Quality: who judged it, and the verdict | Raw evidence |
| --- | --- | --- | --- | --- |
| 1 | `check_project.py`: layout ok | **30 November:** three rounds on two inputs the builder wrote (a bakery owner, a developer), each by a fresh Claude subagent playing a chat app, given only the message and `INSTANT.md` as the link's content; round 3 passed the checker with `--strict` and kept every task. **2 December:** two inputs written by a separate session that never saw the instructions (a teacher, a designer), run twice by fresh sessions playing a chat that can draw, so each run also drew the week as a calendar (laptop and phone captures saved). Round 1 kept every task, but a separate check found the designer's headline did not add up, the teacher's phone calendar hid Thursday and Friday, and some spare was quarter-hour slivers. The instructions were fixed and round 2 re-ran on them: both replies keep every task (14 of 14, 12 of 12), invent none, keep given days and times, pass the checker with `--strict`, add up by hand, and both calendars match their replies and stack the days on a phone. 4 of 5 acceptance lines pass on each; the first (a real chat fetching the link) is not proven ([round 1 check](runs/2026-12-02-function-check/results.md), [round 2 check](runs/2026-12-02-function-check/round-2/results.md)). **3 December:** the same two inputs on the final text, two rounds. Round 1 kept every task and passed `--strict`, but a separate check found the teacher's reply had no "This rests on" line though an assumed evening block drove most of its 7.5 h over, the calendars marked assumed times only in a caption, and short blocks showed no time. The text was fixed and round 2 re-ran on it, checked by another separate session: every task kept (12 of 12, 14 of 14), none invented, `--strict` passes, both "This rests on" lines name the assumptions with the figure each would change the verdict to, assumed times are marked on the blocks, every block shows its time. Limits it found: the designer's verdict moved from "fits" to "3 h over" between rounds on the same message, because the model's estimates and assumed pick-up moved, and the teacher's assumed timetable ends lessons at 15:00 against the 3:30 the person gave ([round 1 check](runs/2026-12-03-function-check/results.md), [round 2 check](runs/2026-12-03-function-check/round-2/results.md)) | Round 1 review 73/100, round 2 78, round 3 83. Round 3 (on the round 1 calendars): Level 1 "yes", the designer's calendar "the striking first screen that rounds 1 and 2 lacked". Round 4 (on the 2 December round 2): 89 of 95 for immediate value. Round 5 (on the 3 December runs, which use the final text): 90, Level 1 "yes"; it confirmed the round 2 sums and captures, and named the limit that the headline number moves between runs of the same message ([`review-round-3.md`](review-round-3.md), [`review-round-5.md`](review-round-5.md)) | [`runs/2026-12-03-instant-designer/`](runs/2026-12-03-instant-designer/), [`runs/2026-12-03-instant-teacher/`](runs/2026-12-03-instant-teacher/), [`runs/2026-12-03-function-check/`](runs/2026-12-03-function-check/), [`runs/2026-12-02-instant-designer/`](runs/2026-12-02-instant-designer/), [`runs/2026-12-02-instant-teacher/`](runs/2026-12-02-instant-teacher/), [`runs/2026-12-02-function-check/`](runs/2026-12-02-function-check/), and the 30 November runs |
| 2 | Layout ok; commands and platforms in `_build/site.json` | Simulated three times by fresh Claude subagents outside any app, set up with `ASSISTANT.md`, `SKILL.md` and the saved set-up, seeing no pass criteria. **2 December, T1 to T9** (T8, the carry-over pasted into a new chat, and T9, "set me up", are new), judged by a separate session: 6 pass, 3 partial, 0 fail; no arithmetic error; no fixed meeting moved, no task lost or invented, nothing sent, nothing claimed as saved ([`judgement.md`](runs/2026-12-02-level-2-simulated/judgement.md)). The replan and "plan next week" rules were then changed, and T2 and T6 replayed ([`round-2/`](runs/2026-12-02-level-2-simulated/round-2/)); the round 4 reviewer judged both a pass. T9 ran with a set-up already saved, not as written. **3 December:** T9 ran as written, in a new chat with only `ASSISTANT.md` and `SKILL.md` and no set-up saved, the person's answers sent only after the first reply: one message asking for the whole set-up, then one "My week set-up" block, where to keep it, and "nothing is saved yet" ([`T9.md`](runs/2026-12-03-level-2-simulated/T9.md)) | Round 3: practical business value 82, assistant usability 72; round 4: 85 and 73; round 5: 86 and 75, T9 judged a pass. Honest about memory now ("a new chat will not see it"), but the saved set-up and the carry-over are only shown as blocks to paste, never in a real assistant | [`runs/2026-12-03-level-2-simulated/`](runs/2026-12-03-level-2-simulated/), [`runs/2026-12-02-level-2-simulated/`](runs/2026-12-02-level-2-simulated/), [`runs/2026-11-30-level-2-simulated/`](runs/2026-11-30-level-2-simulated/), [`level-2-tests.md`](level-2-tests.md) |
| 3 | Layout ok; capabilities' paths exist; the skill is in `marketplace.json` | 39 script tests pass (the schema test with `jsonschema` installed). **2 December:** a fresh coding-agent session followed the engineer guide on a new invented week: plan, replan, schema, both calendar files and a cancelled event on replan all correct, contract 9 of 9. It wrote 22 broken plans; the checker caught 8 cleanly, crashed on 2 and missed 12 (a deleted meeting, stretched hours, a loosened deadline, a demoted must, a typo'd field, NaN hours, a replan that rewrote the past, and more). The builder then hardened the checker (a stricter `--baseline`, `--new`, a replan point `from`, unknown-field warnings, no crashes, spare counted only in gaps of half an hour); all 22 now fail and the control passes ([`recheck-after-fixes.md`](runs/2026-12-02-level-3/recheck-after-fixes.md), by the builder; the round 3 reviewer re-ran them and agreed) | Round 3: engineering utility 88, integration flexibility 85; round 4: 89 and 85; round 5: 89 and 85. Level 3 "yes". Round 4 found four more holes (a title named with `--new` admitting many meetings, a spare share of 0, a changed `week_of`, a dropped event); all four were then closed, with tests. On 3 December the last named hole was closed: under `--strict`, a must that does not fit while a non-must with no due day takes time before the must's due day is an error (a new test). The round 5 reviewer found that rule fired falsely on a correct replan (a block done before the replan point) and on a block after a must's due time; the builder fixed both the same day, with a test (39 tests). Two small holes it found stay open: a must pushed out of a week with room (K3), and a spare share near zero (K5) | [`runs/2026-12-02-level-3/`](runs/2026-12-02-level-3/), [`runs/2026-11-30-level-3/`](runs/2026-11-30-level-3/) |

## Level 2 on each platform

Written for every platform below. "Tested" means a person or a session ran the test scripts on that
platform; "simulated" means an AI session followed the same instructions outside it.

| Platform | Kind | Tested | Who, when, which scripts |
| --- | --- | --- | --- |
| Claude | Chatbot | simulated | Claude subagents outside the app: T1 to T7 twice on 30 November, T1 to T9 on 2 December, T9 with no set-up saved on 3 December |
| ChatGPT | Chatbot | not tested | |
| Gemini | Chatbot | not tested | |
| Grok | Chatbot | not tested | |
| GrokBot | Personal assistant | not tested | |
| Muse | Personal assistant | not tested | |

The test scripts: [`level-2-tests.md`](level-2-tests.md).

## The rubric

Scored by reviewer agents that did not build it, with evidence for each line, in
[`review-round-1.md`](review-round-1.md), [`review-round-2.md`](review-round-2.md), [`review-round-3.md`](review-round-3.md),
[`review-round-4.md`](review-round-4.md) and [`review-round-5.md`](review-round-5.md).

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

No criterion meets its target yet, and two are still more than 10 points short (zero configuration
and assistant usability), so the pull request
stays a draft. The largest gaps need what no AI session can supply: a person, a real chat app
fetching the link after merge, and Level 2 run in a real Project.

## Not yet checked

- Any person, on any level.
- Any chat app fetching the Level 1 link (it resolves only after merge).
- Level 2 in a real Claude or ChatGPT Project, Gemini, Grok, GrokBot or Muse; whether the set-up and
  the pasted carry-over reach a new chat there.
- T3 and T4 after the new T2.
- Level 1 run more than twice on the same message, to measure how far the verdict moves between runs.
- Importing the calendar files into a calendar app, including whether an app applies a cancelled
  event or a raised `SEQUENCE` on import.
- The checker fixes made after round 5 (K1, K2) are covered by the script tests only. Two holes
  round 5 found are open: a must pushed out of a week with room (K3) and a spare share near zero
  (K5); the second may be the person's choice, which the format cannot tell apart.
- How far Level 1's verdict moves between runs of one message on one text: not yet measured.
