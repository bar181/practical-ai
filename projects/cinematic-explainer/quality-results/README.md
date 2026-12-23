# Quality results: Cinematic Explainer

What has been checked for each level, who ran it, and where the raw evidence is. Nothing in
[`runs/`](runs/) is edited after the run that made it. Each level's summary is also in
`_build/site.json` under `evidence`, which the README's status and the website show.

**Everything here was run by AI on 23 December 2026. No person has tried any level yet.**

## Why a chatbot alone falls short

The same request went to a plain chatbot with no instructions ([the baseline](runs/baseline-explainer.md))
and through Level 1 ([run 2](runs/level-1-run-2.md)).

| | Plain chatbot | Cinematic Explainer, Level 1 |
| --- | --- | --- |
| The page | A striking scroll page: chapters, a roast curve that draws itself, a quiz | A player: title screen, 15 stops, camera, controls, keys, a link per stop |
| Figures | About 48 sentences with figures; none names a source | 82 figures on screen, each backed by a fact that quotes an opened page |
| What checks them | Nothing | The page's own check at load; a reviewer opened 8 sources and found all 8 quotes exact |

A blind reviewer, given both unlabelled, chose the project's reply **slightly**: it could check every
number before training staff, while the plain page was more striking and taught better
([the verdict](runs/blind-review.md)). Not a clear choice, so the pull request is a draft.

## Each level, in three layers

| Level | Structure (`check_project.py`) | Function: what ran, who ran it, what the checks found | Quality: who judged it, and the verdict | Raw evidence |
| --- | --- | --- | --- | --- |
| 1 | Pass | Two fresh AI sessions, two inputs (invented notes; a real topic with web access), the guide's text pasted. No errors, no outside requests, phone and reduced motion fine; 55 of 55 and 82 of 82 figures backed. A third run had to open the link itself and could not: the test environment refused the fetch, so it is not counted | Blind reviewer: preferred, slightly. Rubric below | [run 1](runs/level-1-run-1.md), [run 2](runs/level-1-run-2.md), [blind](runs/blind-review.md) |
| 2 | Pass | Simulated: one fresh session as a Claude Project ran T1 to T6. Brand from memory, an unsourced $60 shown as not yet checked, a one-stop change. The checker on its journey file found the one right error: the handbook still says 10 minutes after T3 changed it to 15 | Rubric below | [run](runs/level-2-run.md) |
| 3 | Pass | 34 tests pass. A fresh agent loaded the skill, built a 10-stop explainer from its own invented source (32 of 32 figures traced), met the contract item by item and broke the gate in eight ways, all now refused with a test | Rubric below | [run](runs/level-3-run.md) |

## Level 2 on each platform

Written for every platform below. "Tested" means a person or a session ran the test scripts on that
platform; "simulated" means an AI session followed the same instructions outside it.

| Platform | Kind | Tested | Who, when, which scripts |
| --- | --- | --- | --- |
| Claude | Chatbot | simulated | A fresh AI session, 23 December 2026, T1 to T6 |
| ChatGPT | Chatbot | not tested | |
| Gemini | Chatbot | not tested | |
| Grok | Chatbot | not tested | |
| GrokBot | Personal assistant | not tested | |
| Muse | Personal assistant | not tested | |

The test scripts: [`level-2-tests.md`](level-2-tests.md).

## The rubric

Scored by reviewers who did not build it, with evidence for each line
(`projects/agentic-process/base/LEVELS.md`). Round 1 and round 2 are [here](runs/review-1.md) and
[here](runs/review-2.md), unedited. **No criterion reaches its target.** Two AI rounds are the limit
for a milestone; the rest needs a person, so the pull request is a draft.

| Criterion | Target | Round 1 | Round 2 |
| --- | --- | --- | --- |
| Level 1: immediate value | 95 | 80 | 82 |
| Level 1: zero configuration | 100 | 85 | 85 |
| Level 2: practical business value | 90 | 68 | 74 |
| Level 2: personal assistant usability | 90 | 62 | 68 |
| Level 3: engineering utility | 90 | 78 | 80 |
| Level 3: integration flexibility | 90 | 78 | 82 |
| Differentiation between levels | 95 | 80 | 85 |
| Consistency with the tool's purpose | 95 | 72 | 80 |

**Fixed after round 1:** the record (runs, this page, the evidence in `site.json`, the hero, the
example capture, the test count); four holes in the checker (numbers in the title, question and
closing; an accent that is not a hex colour; yardstick values with no fact; a page tally that
counted facts, not figures); the in-page check now requires a fact's number to be in its quote or be
its worked result; the facts button is 44 px on a phone; Level 2's setup adds the journey format and
SKILL.md holds the shape itself; all six Level 2 scripts were run; a JSON Schema and proper
command-line options were added.

**Fixed after round 2, not yet reviewed again:** a `javascript:` source link (the checker, the
schema and the page now accept http and https only); a calculation of units alone; figures that
lost their scale ("10 minutes" no longer backs "10 million" or "10%"); fractions and circled digits;
figures in the footer note, the yardstick name and a picture's title; Level 1's check now requires
a calculation's inputs to be quoted, one passage per quote, the frame kept in view on a phone and
every button 44 px; Level 2's setup is one list everywhere, with links that survive pasting, and its
evidence says the scripts ran in one conversation; the checker uses proper options; the format's
rules table matches the code; Level 1's demo is now a Level 1 run. 34 tests.

**Still short, and why:** Level 1's page is judged no more striking than a plain chatbot's (the
blind reviewer preferred it for trust, not impact); Level 2 has not run on a live platform or across
separate chats; the README's prompt has not been sent with its live link. Each needs a person or a
later milestone.

## Not yet checked

- Any person, on any level.
- ChatGPT, Gemini, Grok, GrokBot and Muse; a live Claude Project.
- The README's prompt sent word for word with its link: it can only be fetched from `main` after merge.
- Python 3.9: written for it, run on 3.13.
- Numbers written as words are not counted, and `url` sources are not opened by the checker. Both
  are documented limits.
