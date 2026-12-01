# Quality results: Feedback themes

What has been checked for each level, who ran it, and where the raw evidence is. Nothing in `runs/`
is edited after the run that made it. Each level's summary is also in `_build/site.json` under
`evidence`, which the README's status and the website show.

Everything here was done by AI sessions on 1 December 2026, on invented inputs: a plant shop's 26
reviews, a class survey's 24 answers, a budgeting app's 80 reviews, a dog groomer's two weeks of
reviews and 20 issues for a command-line tool. **No person has tried any level yet.** No real chat
app fetched the Level 1 link (it opens only after merge), and no real assistant platform has run
Level 2.

## Each level, in three layers

Keep the layers apart: a structural pass is not a functional pass, and a functional pass is not a
quality pass (`projects/agentic-process/base/LEVELS.md`).

| Level | Structure (`check_project.py`) | Function: what ran, who ran it, what the tool's checks found | Quality: who judged it, and the verdict | Raw evidence |
| --- | --- | --- | --- | --- |
| 1 | Layout ok | Fresh Claude sessions, each given only the README's message and the text of `INSTANT.md` (standing in for the link), wrote 14 replies on three inputs as the instructions improved, the last two on the shipped file. `check_reply.py` passed 13 of 14: every comment counted once, the tally equal to the total, every quote word for word. The first 80-review reply left out the last comment; the checker caught it, the instructions gained a check, and the rerun read all 80. Every run found every buried urgent comment: the cat at the vet, the double charge, the harassment in class, another person's account shown after an update, a charge after cancelling | Two reviewer sessions that did not build it. Immediate value 82, then 86: real and worth keeping; held back by the untested link. Zero configuration 85, then 86 | [plant shop](runs/2026-12-01-instant-plant-shop/), [evening class](runs/2026-12-01-instant-evening-class/), [budget app](runs/2026-12-01-instant-budget-app/), [function checks](runs/function-checks.md) |
| 2 | Layout ok | Simulated four times outside any platform: a fresh session set up with `ASSISTANT.md` (and the skill, in rounds 1 and 2; instructions only in rounds 3 and 4, round 4 on the shipped file) ran the test scripts. The weekly digests in every round pass `check_reply.py`; in round 4 the comparison matches `compare_digests.py` on every label | Same reviewers. Business value 80, then 82; assistant usability 66, then 68, because no platform is tested | [Level 2 runs](runs/2026-12-01-level-2-simulated/), [test scripts](level-2-tests.md) |
| 3 | Layout ok; `check_skills.py` ok | A coding agent new to the project followed `guides/3-engineers.md` on 20 invented issues: tests passed, its digest passed the checker on the first run, the contract was met. It then broke the checker 12 ways and 7 got through. After the fixes, 9 are errors, 2 are warnings that fail with `--strict`, and 1 (a "..." cut that changes the meaning) is a documented limit. 45 unit tests pass | Same reviewers. Engineering utility 84, then 87; integration flexibility 78, then 83 | [Level 3 run](runs/2026-12-01-level-3/), [break attempts](runs/2026-12-01-level-3/break-attempts.md), [after the fixes](runs/2026-12-01-level-3/recheck-after-fixes.md) |

## Level 2 on each platform

Written for every platform below. "Tested" means a person or a session ran the test scripts on that
platform; "simulated" means an AI session followed the same instructions outside it.

| Platform | Kind | Tested | Who, when, which scripts |
| --- | --- | --- | --- |
| Claude | Chatbot | not tested | Simulated outside any platform, four rounds, 1 Dec 2026 |
| ChatGPT | Chatbot | not tested | |
| Gemini | Chatbot | not tested | |
| Grok | Chatbot | not tested | |
| GrokBot | Personal assistant | not tested | |
| Muse | Personal assistant | not tested | |

The test scripts: [`level-2-tests.md`](level-2-tests.md).

## The rubric

Scored by reviewers who did not build it, with evidence for each line
(`projects/agentic-process/base/LEVELS.md`). A tool does not pass because it has three guides.
Round 1 scored the files after the first fixes; round 2, by a different reviewer, scored them after
the second fixes. Two criteria stay more than 10 points below target, so the pull request is a
draft: **zero configuration** (86 of 100), because no chat app has yet opened the link, which works
only after merge; and **personal assistant usability** (68 of 90), because no assistant platform has
run Level 2. Both need a person or a real platform. The fixes round 2 asked of an agent were made
after it and checked by the final runs below, not by a third review.

| Criterion | Target | Round 1 | Round 2 |
| --- | --- | --- | --- |
| Level 1: immediate value | 95 | 82 | 86 |
| Level 1: zero configuration | 100 | 85 | 86 |
| Level 2: practical business value | 90 | 80 | 82 |
| Level 2: personal assistant usability | 90 | 66 | 68 |
| Level 3: engineering utility | 90 | 84 | 87 |
| Level 3: integration flexibility | 90 | 78 | 83 |
| Differentiation between levels | 95 | 86 | 90 |
| Consistency with the tool's purpose | 95 | 72 | 88 |
| Overall | | 79 | 84 |

Reviews: [round 1](review-round-1.md) · [round 2](review-round-2.md).

## What changed after each check

| Found by | What | Fixed by |
| --- | --- | --- |
| Level 1 runs, rounds 1 to 3 | Heading lines, ties, where "Other" goes, moods for requests, rounding | Wording in `INSTANT.md` and the skill |
| Level 3 agent | The checker missed a dropped urgent comment, a repeated JSON key, a share off by a point, the Act today quote and the tally line in a reply | New checks E12, W1 security words, exact rounding, Act today quotes, sorted-line counts and the tally |
| Reviewer, round 1 | Urgent comments shown twice; "Other" too big; long cells and notes; empty evidence pages; no schema or sample | An "Act today" group counted once; a limit on "Other"; 20-word moves and four notes; this page; `digest.schema.json` and `sample-digest.json` |
| The 80-review run | The last comment left out | A check that the last comment's number is the total |
| Reviewer, round 2 | `ASSISTANT.md` alone drifted in form; set-up was generic; the sample broke the skill's rule; no standard input; quotes run together | Moods, bar scale and tie wording in `ASSISTANT.md`; where each part goes per platform in the business guide; the sample's urgent comment under Act today, with notes; W6 for a one-comment theme; `-` for standard input; quotes separated |

## Not yet checked

- Any person, on any level.
- A real chat app fetching the Level 1 link, in Claude, ChatGPT, Gemini or Grok.
- Level 2 on any platform, and whether a Project keeps the theme list from week to week without it being pasted.
- More than 80 comments in one message.
- A plugin install by a person (`/plugin install feedback-themes@practical-ai`).
- Real feedback: every input here was invented.
