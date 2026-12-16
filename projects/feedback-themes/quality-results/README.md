# Quality results: Feedback themes

What has been checked for each level, who ran it, and where the raw evidence is. Nothing in `runs/`
is edited after the run that made it. Each level's summary is also in `_build/site.json` under
`evidence`, which the README's status and the website show.

Everything here was done by AI sessions on 1 and 16 December 2026, on invented inputs. **No person has
tried any level yet.** No real chat app has fetched the Level 1 link (it opens only after merge), and no
real assistant platform has run Level 2.

## Each level, in three layers

Keep the layers apart: a structural pass is not a functional pass, and a functional pass is not a
quality pass (`projects/agentic-process/base/LEVELS.md`).

| Level | Structure (`check_project.py`) | Function: what ran, who ran it, what the tool's checks found | Quality: who judged it, and the verdict | Raw evidence |
| --- | --- | --- | --- | --- |
| 1 | Layout ok | Fresh Claude sessions, each given only the README's message and the text of `INSTANT.md` (standing in for the link), wrote 26 replies on five inputs, the last four on the shipped file. `check_reply.py` passes 25: the first 80-review reply left out the last comment, and the rerun read all 80. Every run found every urgent comment. On 16 December the two new piles, 34 library and 45 help desk comments, were written by a session that had not seen the tool, with three dangers each in cheerful words. Three runs on the same pile gave the same urgent list, not the same biggest theme. A separate session judged six earlier replies: one comment in 208 under a theme that did not fit. The round 3 reviewer found none in 169 in the last four | Three reviewer sessions that did not build it. Immediate value 82, 86, 87, then 89 at the recheck: worth keeping, but the biggest theme moves between runs. Zero configuration 85, 86, 86: the link is untested | [checks, 16 Dec](runs/2026-12-16-checks.md), [library](runs/2026-12-16-instant-library/), [help desk](runs/2026-12-16-instant-helpdesk/), [theme fit](runs/2026-12-16-theme-fit-check.md); [plant shop](runs/2026-12-01-instant-plant-shop/), [evening class](runs/2026-12-01-instant-evening-class/), [budget app](runs/2026-12-01-instant-budget-app/), [checks, 1 Dec](runs/function-checks.md) |
| 2 | Layout ok | Simulated outside any platform. 1 December: four rounds of the test scripts. 16 December: three weeks in a row, each a new session with only `ASSISTANT.md` and the theme list the week before handed over. On the shipped file all three digests pass, and both comparisons, made from the saved list alone, match `compare_digests.py` on every count, label and urgent total | Same reviewers. Business value 80, 82, 83, then 86; assistant usability 66, 68, 71, then 73, because no platform is tested and a person must save the list each week | [three weeks](runs/2026-12-16-level-2-three-weeks/), [1 Dec runs](runs/2026-12-01-level-2-simulated/), [test scripts](level-2-tests.md) |
| 3 | Layout ok; `check_skills.py` ok | Two coding agents new to the project followed `guides/3-engineers.md`; both digests passed and met the contract. Wrong digests and replies that passed in silence: the second agent's, 37 of 52 before the fixes and 9 after; the round 3 reviewer's, 38 of 50 before and 11 after, then 17 of 21 new ones. The worst of those are fixed. 70 unit tests pass. The last version has had no fresh attack | Same reviewers. Engineering utility 84, 87, 85, then 87; integration flexibility 78, 83, 84, then 86 | [16 Dec report](runs/2026-12-16-level-3/break-report.md), [replay](runs/2026-12-16-level-3/replay-after-fixes.md); [1 Dec run](runs/2026-12-01-level-3/), [break attempts](runs/2026-12-01-level-3/break-attempts.md) |

## Level 2 on each platform

Written for every platform below. "Tested" means a person or a session ran the test scripts on that
platform; "simulated" means an AI session followed the same instructions outside it.

| Platform | Kind | Tested | Who, when, which scripts |
| --- | --- | --- | --- |
| Claude | Chatbot | not tested | Simulated outside any platform: four rounds, 1 Dec 2026; three weeks in a row, 16 Dec 2026 |
| ChatGPT | Chatbot | not tested | |
| Gemini | Chatbot | not tested | |
| Grok | Chatbot | not tested | |
| GrokBot | Personal assistant | not tested | |
| Muse | Personal assistant | not tested | |

The test scripts: [`level-2-tests.md`](level-2-tests.md).

## The rubric

Scored by reviewers who did not build it, with evidence for each line
(`projects/agentic-process/base/LEVELS.md`). A tool does not pass because it has three guides.
Round 1 scored the files after the first fixes, and rounds 2 and 3, each by a different reviewer, after the
fixes before them. The last column is round 3's reviewer looking again after its own findings were fixed:
not a fresh or blind review.

| Criterion | Target | Round 1 | Round 2 | Round 3 | Recheck |
| --- | --- | --- | --- | --- | --- |
| Level 1: immediate value | 95 | 82 | 86 | 87 | 89 |
| Level 1: zero configuration | 100 | 85 | 86 | 86 | 86 |
| Level 2: practical business value | 90 | 80 | 82 | 83 | 86 |
| Level 2: personal assistant usability | 90 | 66 | 68 | 71 | 73 |
| Level 3: engineering utility | 90 | 84 | 87 | 85 | 87 |
| Level 3: integration flexibility | 90 | 78 | 83 | 84 | 86 |
| Differentiation between levels | 95 | 86 | 90 | 91 | 91 |
| Consistency with the tool's purpose | 95 | 72 | 88 | 86 | 89 |
| Overall | | 79 | 84 | 84 | 86 |

Two criteria stay more than 10 points below target, so the pull request is a draft: **zero configuration**
(86 of 100), because no chat app has yet opened the link, which works only after merge; and **personal
assistant usability** (73 of 90), because no assistant platform has run Level 2. Both need a person or a
real platform.

Reviews: [round 1](review-round-1.md) · [round 2](review-round-2.md) · [round 3 and its recheck](review-round-3.md).

## What changed after each check

| Found by | What | Fixed by |
| --- | --- | --- |
| Level 1 runs, rounds 1 to 3 | Heading lines, ties, where "Other" goes, moods for requests, rounding | Wording in `INSTANT.md` and the skill |
| Level 3 agent | The checker missed a dropped urgent comment, a repeated JSON key, a share off by a point, the Act today quote and the tally line in a reply | New checks E12, W1 security words, exact rounding, Act today quotes, sorted-line counts and the tally |
| Reviewer, round 1 | Urgent comments shown twice; "Other" too big; long cells and notes; empty evidence pages; no schema or sample | An "Act today" group counted once; a limit on "Other"; 20-word moves and four notes; this page; `digest.schema.json` and `sample-digest.json` |
| The 80-review run | The last comment left out | A check that the last comment's number is the total |
| Reviewer, round 2 | `ASSISTANT.md` alone drifted in form; set-up was generic; the sample broke the skill's rule; no standard input; quotes run together | Moods, bar scale and tie wording in `ASSISTANT.md`; where each part goes per platform in the business guide; the sample's urgent comment under Act today, with notes; W6 for a one-comment theme; `-` for standard input; quotes separated |
| Builder, reading the scripts, 16 Dec | A reply with no headline passed; `-` did not work for `check_digest.py`; `--save` lost the Act today quotes and notes; a `|` in a comment broke the table | Fixed, each with a test that failed first |
| Fresh runs, 16 Dec | An urgent comment counted in different places from run to run; an extra row for it at Level 2; a theme's name that did not fit its comments; people long gone in Act today | One rule for where an urgent comment is counted; names must be true of every comment; "would waiting until tomorrow make it worse?" |
| Level 2, 16 Dec | A new chat could not compare without the old digest | The saved theme list carries last week's counts |
| Engineer agent, 16 Dec | 37 of 52 wrong digests passed, most often because a quote the checker could not read was skipped in silence; 16 of 30 legitimate layouts were refused | What cannot be read is an error; `--comments`, `looked_at`, `--strict` for replies; a failed reply is never saved |

| Reviewer, round 3, 16 Dec | The saved list lost some of the urgent comments; a quote cut so it read backwards; the biggest theme moves between runs; "Other" left large; unnumbered invented quotes passed; the documents claimed more than the checker does | The list holds the urgent total and the person's reply rules; cuts keep the "not" or "if"; every reply says close themes are level; the one in eight rule at Level 2; more checks; claims corrected. Then run again on the shipped text |

## Not yet checked

- Any person, on any level.
- A real chat app fetching the Level 1 link, in Claude, ChatGPT, Gemini or Grok.
- Level 2 on any platform, and whether a person saves the new theme list each week. In the simulation the builder did.
- The last version of the checker, by an agent that has not attacked it before.
- The script changes made after the recheck, by anyone but their own tests.

## Known and left open

- **"Falling" for one comment.** In a week of 14 to 17 comments, one comment is worth 6 or 7 points and the step is
  5, so any single comment earns a label, while the notes call themes one or two apart level. Whether a
  label should also need a move of two comments is the owner's choice.
- The saved list keeps "(new)" in a new theme's name, and may date itself without saying the date is assumed.
- The bold first line names one biggest theme even when the next is a comment behind.
- "Other" can still be the longest bar in a small week.
- More than 80 comments in one message.
- A plugin install by a person (`/plugin install feedback-themes@practical-ai`).
- Real feedback: every input here was invented.
