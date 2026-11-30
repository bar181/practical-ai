# Quality results: Plan my week

What has been checked for each level, who ran it, and where the raw evidence is. Nothing in `runs/`
is edited after the run that made it. Each level's summary is also in `_build/site.json` under
`evidence`, which the README's status and the website show. Every input is invented.

**In one line:** built, run and reviewed by AI sessions on 30 November 2026. No person has tried any
level, and no chat app has fetched the Level 1 link (it points to `main`, where the folder appears
only once the pull request is merged).

## Each level, in three layers

A structural pass is not a functional pass, and a functional pass is not a quality pass
(`projects/agentic-process/base/LEVELS.md`).

| Level | Structure | Function: what ran, who ran it, what the checks found | Quality: who judged it, and the verdict | Raw evidence |
| --- | --- | --- | --- | --- |
| 1 | `check_project.py`: layout ok | Three rounds on two invented inputs (a bakery owner, a developer), each by a fresh Claude subagent playing a chat app, given only the message and `INSTANT.md` as the link's content. Rounds 1 and 2: every task kept, none invented, every fixed commitment where the person put it; a separate session transcribed the round 2 replies into the plan format and the checker passed both (exit 0). Round 2 broke one rule (payroll moved off its given day) and showed the headline's spare two ways. Round 3, on the current text, checked by the second reviewer: both replies pass the checker (exit 0, also with `--strict`), every task kept, payroll on its given day, 4 of 5 acceptance lines on each (the first, a real chat fetching the link, is not proven) ([round 3 check](runs/2026-11-30-function-check/round-3/results.md)) | Round 1 review: 73/100 overall, Level 1 "partly": useful, not yet striking ([`review-round-1.md`](review-round-1.md)). The first screen was reworked (verdict, "does not fit" first, the estimate that matters most). Round 2 review: 78/100 overall, Level 1 "yes on two inputs, not yet striking" ([`review-round-2.md`](review-round-2.md)) | [`runs/2026-11-30-instant-bakery/`](runs/2026-11-30-instant-bakery/), [`runs/2026-11-30-instant-developer/`](runs/2026-11-30-instant-developer/), [`runs/2026-11-30-function-check/`](runs/2026-11-30-function-check/) |
| 2 | Layout ok; commands and platforms in `_build/site.json` | Simulated twice: a fresh Claude subagent, outside any app, set up with `ASSISTANT.md`, `SKILL.md` and the saved set-up, ran T1 to T7. Round 2 (it saw no pass criteria), judged by a separate session: 6 pass, 1 partial (T1 over-applied the estimate correction, since fixed in `SKILL.md`), 0 fail. Not re-run after that fix | Both reviews: Level 2 "partly": right commands, simulated only, saved set-up and carry-over not shown surviving a new chat | [`runs/2026-11-30-level-2-simulated/`](runs/2026-11-30-level-2-simulated/), [`level-2-tests.md`](level-2-tests.md) |
| 3 | Layout ok; capabilities' paths exist; the skill is in `marketplace.json` | 24 script tests pass. A coding-agent session followed the engineer guide: plan and JSON agreed, checker exit 0, calendar file valid, output contract 8 of 8 (self-checked). It broke the checker 3 times in 5 (a task deleted from the list, an estimate cut in the list, a block after a noon deadline); `--baseline`, `due_time`, `on`, `days`, `--strict` and stable event IDs were added, and all three are now caught ([`recheck-after-fixes.md`](runs/2026-11-30-level-3/recheck-after-fixes.md)) | Both reviews: Level 3 "yes": each part works alone | [`runs/2026-11-30-level-3/`](runs/2026-11-30-level-3/) |

## Level 2 on each platform

Written for every platform below. "Tested" means a person or a session ran the test scripts on that
platform; "simulated" means an AI session followed the same instructions outside it.

| Platform | Kind | Tested | Who, when, which scripts |
| --- | --- | --- | --- |
| Claude | Chatbot | simulated | A Claude subagent outside the app, T1 to T7, twice, 30 November 2026 |
| ChatGPT | Chatbot | not tested | |
| Gemini | Chatbot | not tested | |
| Grok | Chatbot | not tested | |
| GrokBot | Personal assistant | not tested | |
| Muse | Personal assistant | not tested | |

The test scripts: [`level-2-tests.md`](level-2-tests.md).

## The rubric

Scored by reviewer agents that did not build it, with evidence for each line, in
[`review-round-1.md`](review-round-1.md) and [`review-round-2.md`](review-round-2.md).

| Criterion | Target | Round 1 | Round 2 |
| --- | --- | --- | --- |
| Level 1: immediate value | 95 | 70 | 81 |
| Level 1: zero configuration | 100 | 75 | 80 |
| Level 2: practical business value | 90 | 78 | 77 |
| Level 2: personal assistant usability | 90 | 66 | 66 |
| Level 3: engineering utility | 90 | 80 | 86 |
| Level 3: integration flexibility | 90 | 76 | 79 |
| Differentiation between levels | 95 | 84 | 85 |
| Consistency with the tool's purpose | 95 | 72 | 75 |
| Overall | | 73 | 78 |

Every criterion is still below its target, most by more than 10 points, so the pull request is a
draft. The largest gaps need what no AI session can supply: a person, a real chat app fetching the
link after merge, and Level 2 run in a real Project.

## Not yet checked

- Any person, on any level.
- Any chat app fetching the Level 1 link, and the optional calendar drawing in a chat that can draw.
- Level 2 in a real Claude or ChatGPT Project, Gemini, Grok, GrokBot or Muse; the saved set-up and
  the carry-over surviving into a new chat.
- The last clarifications to `SKILL.md` and `ASSISTANT.md` (rounding, meetings keeping their
  length, saving only on yes) in a Level 2 run.
- Importing the calendar file into a calendar app.
- Inputs not written by the builder.
