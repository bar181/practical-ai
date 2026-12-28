# Quality results: Cinematic Explainer

What has been checked for each level, who ran it, and where the raw evidence is. Nothing in
[`runs/`](runs/) is edited after the run that made it. Each level's summary is also in
`_build/site.json` under `evidence`, which the README's status and the website show.

**Milestone 1 was run by AI on 23 December 2026, milestone 2 on 24 December 2026, milestone 3 on
28 December 2026. No person has tried any level yet.** Milestone 1's runs and reviews, and milestone
2's Level 3 run, are in the git history.

## Milestone 3: Cosmic Zoom as a journey file

[`base/examples/cosmic-zoom/`](../base/examples/cosmic-zoom/): the 38 stops of Cosmic Zoom in the
journey format, on a log axis with "You" as the yardstick, built on the stage as a draft.

| What | Result |
| --- | --- |
| The checker | `38 stops, 87 figures on screen, 0 traced to a quoted source, 69 marked [check].` No errors. The build refuses without `--draft` |
| Why nothing is quoted | The run could not open the 38 source pages: a permission request went unanswered in an unattended run. Two pages came back and are quoted exactly: the light-year and the astronomical unit |
| What the page says | "87 figures on screen, 0 backed by a quoted fact · 87 not yet checked", a badge on every stop, "(not yet checked)" on 37 ratio lines, DRAFT in the footer |
| New rules | Scientific notation read whole; a figure worked out from an open figure stays open; the page marks exactly the checker's open facts and open values |
| Attacked | An engineer agent, two rounds: 13 holes in round 1, all closed with tests; round 2 found 2 deliberate respellings that still pass (documented limits), 1 false open and 1 page-tally mismatch (both fixed). [The record](runs/level-3-run.md) |
| Quality | An independent reviewer: honest about what is unchecked, "very"; less memorable than the original, which has a continuous zoom, a voice and music the stage lacks. [The review](runs/review-3.md) |
| Captures | [Desktop](runs/cosmic-zoom-desktop.webp), [a worked-out size](runs/cosmic-zoom-nearest-star.webp), [the facts panel](runs/cosmic-zoom-facts.webp), [phone](runs/cosmic-zoom-phone.webp) |

No blind comparison was run for this milestone: Level 1's guide did not change, and the baseline's
request was about coffee, not scale.

## Why a chatbot alone falls short

The same request went to a plain chatbot with no instructions ([the baseline](runs/baseline-explainer.md))
and through Level 1 ([run 1](runs/level-1-run-1.md), and [run 3](runs/level-1-run-3.md) after the
review fixes).

| | Plain chatbot | Cinematic Explainer, Level 1 |
| --- | --- | --- |
| The page | A striking scroll page: chapters, a roast curve that draws itself, a quiz with no reset | A player: title screen, moving pictures, a path scene, controls, keys, a link per stop, a quiz that quotes its source, with "Try again" |
| Figures | About 48 sentences with figures; none names a source | 79 (run 1) and 67 (run 3) figures on screen, each backed by a fact that quotes an opened page |
| What checks them | Nothing | The page's own check at load; the blind reviewer opened four of run 1's sources and found the quotes exact |

**Blind comparisons.** Milestone 1: the project's page, slightly, for trust alone. Milestone 2,
round 1 (run 1): the project's page, slightly, now also for its playback, quiz and counter tips; the
plain page still judged more striking and deeper as teaching. Round 2 (run 3, after the fixes): the
project's page, slightly, and now judged **more striking**; the plain page wins only on teaching
depth ([the verdicts](runs/blind-review.md)). Not a clear choice, so the pull request is a draft.

## Each level, in three layers

| Level | Structure (`check_project.py`) | Function: what ran, who ran it, what the checks found | Quality: who judged it, and the verdict | Raw evidence |
| --- | --- | --- | --- | --- |
| 1 | Pass | Three fresh AI sessions, two inputs, each reading the guide in place of the link: the baseline's coffee request with web access (twice: before and after the review fixes) and an invented clinic's notes. No errors, no outside requests, phone and reduced motion fine; 79 of 79, 71 of 71 and 67 of 67 figures backed, 6 quiz questions each. Path and timeline scenes chosen by kind | Blind reviewers: preferred, slightly, twice; the second found it more striking. Rubric below | [run 1](runs/level-1-run-1.md), [run 2](runs/level-1-run-2.md), [run 3](runs/level-1-run-3.md), [blind](runs/blind-review.md) |
| 2 | Pass | Simulated: fresh sessions set up as a Claude Project. Round 1, T1 to T8: 7 pass, T3 failed strictly. After fixes, round 2, T3, T6 and T8: all pass; the checker on the T8 file: ok, 29 of 29, 7 quiz questions | Rubric below | [runs](runs/level-2-run.md) |
| 3 | Pass | 87 tests pass. Milestone 3: a fresh agent checked the Cosmic Zoom page against the contract (met) and attacked the open-figure rules in two rounds: 13 holes closed with tests, 2 deliberate respellings left as documented limits. Milestone 2's agent (in the git history) built an 11-stop layers journey and closed 16 of 22 holes in J10 and J11 | Rubric below | [run](runs/level-3-run.md) |

## Level 2 on each platform

Written for every platform below. "Tested" means a person or a session ran the test scripts on that
platform; "simulated" means an AI session followed the same instructions outside it.

| Platform | Kind | Tested | Who, when, which scripts |
| --- | --- | --- | --- |
| Claude | Chatbot | simulated | Fresh AI sessions, 24 December 2026, T1 to T8, then T3, T6 and T8 |
| ChatGPT | Chatbot | not tested | |
| Gemini | Chatbot | not tested | |
| Grok | Chatbot | not tested | Whether it shows a page is unknown; the instructions fall back to an HTML file |
| GrokBot | Personal assistant | not tested | As Grok |
| Muse | Personal assistant | not tested | As Grok |

The test scripts: [`level-2-tests.md`](level-2-tests.md).

## The rubric

Scored by reviewers who did not build it, with evidence for each line
(`projects/agentic-process/base/LEVELS.md`). Milestone 2's rounds are [here](runs/review-1.md) and
[here](runs/review-2.md), milestone 3's [here](runs/review-3.md), unedited. Two AI rounds are the limit for a milestone; the rest needs a
person.

| Criterion | Target | Milestone 1, round 2 | Milestone 2, round 1 | Milestone 2, round 2 | Milestone 3 |
| --- | --- | --- | --- | --- | --- |
| Level 1: immediate value | 95 | 82 | 80 | 85 | 84 |
| Level 1: zero configuration | 100 | 85 | 84 | 86 | 86 |
| Level 2: practical business value | 90 | 74 | 75 | 76 | 75 |
| Level 2: personal assistant usability | 90 | 68 | 70 | 74 | 73 |
| Level 3: engineering utility | 90 | 80 | 82 | 86 | 87 |
| Level 3: integration flexibility | 90 | 82 | 82 | 83 | 83 |
| Differentiation between levels | 95 | 85 | 86 | 87 | 86 |
| Consistency with the tool's purpose | 95 | 80 | 78 | 81 | 78 |

Milestone 3's scores were given before the fixes in its review record; its rounds were spent on the
engineer agent's attacks on Level 3, so the quality review was not run a second time. Consistency
was marked down for the status files not yet updated (now fixed) and for a flagship example with no
figure quoted (milestone 4).

**Fixed after round 1:** the stage let the frame cover the card at laptop widths (now checked at
900, 1024, 1280 and 1440 px on every stop, no overlap); the worked example's quiz broke its own
guidance (answers now first, second and last in turn, wrong answers taken from other stops); the
quiz drafter now takes wrong answers from other stops in the same unit first and turns the answer's
position; Level 1's guide asks for bigger pictures, one longer key moment, a camera safe to
interrupt and controls in reach on a phone, and the prompt says what to do if the link will not
open; the README fits its length; this page; the command lists match; Grok, GrokBot and Muse get a
fallback when they cannot show a page. Level 1 was run again on the coffee request (run 3).

**Fixed after round 2, not reviewed again:** the record (this table, the second review and blind
verdict, Level 1's evidence now led by run 3); Level 1's guide now keeps a headline's figure in
digits, since figures in words are not counted; the engineers' guide documents `check()` and
`build()` as functions.

**Still short after round 2, and why:** Level 1 immediate value 85 (95) and zero configuration 86
(100): the live link has not been sent, and the guide's check function is long to copy. Level 2, 76
and 74 (90): simulated only, in one conversation, with three files to set up and no "keep it current"
job yet. Consistency 81 (95): the README's demo and run 2 still use halved and doubled wrong
answers, and figures in words escape the count. Each needs a person, a live platform or a later
milestone.

**Not fixed, and why:** the README's prompt has not been sent with its live link, which exists only
after merge; Level 2 has run on no live platform and across no separate chats; figures written as
words are not counted. Each needs a person or a later milestone.

## Not yet checked

- Any person, on any level.
- ChatGPT, Gemini, Grok, GrokBot and Muse; a live Claude Project.
- The README's prompt sent word for word with its link: it can only be fetched from `main` after merge.
- Python 3.9: written for it, run on 3.13.
- Cosmic Zoom's 38 source pages: not opened in this run, so none of its figures is quoted yet.
- At phone width the ruler starts below the first screen, under the controls; it shows on scroll.
- Numbers written as words are not counted, and `url` and `said` sources are not opened by the
  checker. A figure deliberately respelled as a sum of units can pass as backed. J10 and J11 match class names, figures and words, not meaning. All documented limits.
