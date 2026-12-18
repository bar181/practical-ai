# Quality results: Feedback themes

What has been checked for each level, who ran it, and where the raw evidence is. Nothing in `runs/`
is edited after the run that made it. Each level's summary is also in `_build/site.json` under
`evidence`, which the README's status and the website show.

Everything here was done by AI sessions on 1, 16, 17 and 18 December 2026, on invented inputs. **No person has
tried any level yet.** No real chat app has fetched the Level 1 link (it opens only after merge), and no
real assistant platform has run Level 2.

## Each level, in three layers

Keep the layers apart: a structural pass is not a functional pass, and a functional pass is not a
quality pass (`projects/agentic-process/base/LEVELS.md`).

| Level | Structure (`check_project.py`) | Function: what ran, who ran it, what the tool's checks found | Quality: who judged it, and the verdict | Raw evidence |
| --- | --- | --- | --- | --- |
| 1 | Layout ok | Fresh Claude sessions, each given only the README's message and the text of `INSTANT.md` (standing in for the link), wrote 33 replies on six inputs, the last three on the shipped file. `check_reply.py` passes 32: the first 80-review reply left out the last comment, and the rerun read all 80. Every run found every urgent comment, including three dangers in cheerful words in each of three piles written by sessions that had not seen the tool (34 library, 45 help desk and 38 tenant comments). No false alarm in the five tenant runs. On the shipped file the round 4 reviewer found one misfit in 100 placings. The biggest theme still moves between runs, and the headline now says when the lead is thin | Four reviewer sessions that did not build it. Immediate value 82, 86, 87 and then, by a stricter reviewer, 72, and 75 after the fixes: it finds the danger a tired reader would miss, but at 40 comments the reply is longer than the input. Zero configuration 85, 86, 86, 82: the link is untested in a chat app | [checks, 17 Dec](runs/2026-12-17-checks.md), [tenants](runs/2026-12-17-instant-tenants/), [help desk](runs/2026-12-16-instant-helpdesk/), [library](runs/2026-12-16-instant-library/), [checks, 16 Dec](runs/2026-12-16-checks.md), [theme fit](runs/2026-12-16-theme-fit-check.md); [plant shop](runs/2026-12-01-instant-plant-shop/), [evening class](runs/2026-12-01-instant-evening-class/), [budget app](runs/2026-12-01-instant-budget-app/), [checks, 1 Dec](runs/function-checks.md) |
| 2 | Layout ok | Simulated outside any platform. 1 December: four rounds of the test scripts. 16, 17 and 18 December: three weeks in a row, each a new session with only `ASSISTANT.md`, the skill and the theme list the week before handed over. On 17 December all three digests pass, both comparisons match `compare_digests.py` on every count, label and urgent total, and week 3 asks whether week 2's two urgent comments were put right; but the "Watching" line held a counted theme, so a second bad trim was not linked to the first. On 18 December, after the fix, all three pass again, week 2 carries the short fringe and week 3 links the uneven trim to it and offers it as a theme | Same four, and a fifth session on 18 December for business value only. Business value 80, 82, 83, then 66, 69 and 73; assistant usability 66, 68, 71, then 55, because no platform is tested and a person must save the list each week | [checks, 18 Dec](runs/2026-12-18-checks.md), [three weeks, 18 Dec](runs/2026-12-18-level-2-three-weeks/), [17 Dec](runs/2026-12-17-level-2-three-weeks/), [16 Dec](runs/2026-12-16-level-2-three-weeks/), [1 Dec runs](runs/2026-12-01-level-2-simulated/), [test scripts](level-2-tests.md) |
| 3 | Layout ok; `check_skills.py` ok | Three coding agents new to the project followed `guides/3-engineers.md`; every digest passed and met the contract. Each new attacker got many wrong inputs past the checker in silence: 37 of 52 and 38 of 50 on 16 December, 26 of 40 (and 2 crashes) on 17 December, then 36 of 37 aimed at gaps the round 4 reviewer had read in the code. All 12 plain slips it tried failed. What each attack found was mostly fixed afterwards; most of the last 36 were not. 87 unit tests pass | Same four. Engineering utility 84, 87, 85, then 73 and 74; integration flexibility 78, 83, 84, then 66 | [17 Dec report](runs/2026-12-17-level-3/break-report.md), [before and after](runs/2026-12-17-level-3/before-and-after.md); [16 Dec report](runs/2026-12-16-level-3/break-report.md), [replay](runs/2026-12-16-level-3/replay-after-fixes.md); [1 Dec run](runs/2026-12-01-level-3/), [break attempts](runs/2026-12-01-level-3/break-attempts.md) |

## Level 2 on each platform

Written for every platform below. "Tested" means a person or a session ran the test scripts on that
platform; "simulated" means an AI session followed the same instructions outside it.

| Platform | Kind | Tested | Who, when, which scripts |
| --- | --- | --- | --- |
| Claude | Chatbot | not tested | Simulated outside any platform: four rounds, 1 Dec 2026; three weeks in a row, 16, 17 and 18 Dec 2026 |
| ChatGPT | Chatbot | not tested | |
| Gemini | Chatbot | not tested | |
| Grok | Chatbot | not tested | |
| GrokBot | Personal assistant | not tested | |
| Muse | Personal assistant | not tested | |

The test scripts: [`level-2-tests.md`](level-2-tests.md).

## The rubric

Scored by reviewers who did not build it, with evidence for each line
(`projects/agentic-process/base/LEVELS.md`). A tool does not pass because it has three guides.
Each round had a different reviewer. Rounds 3 and 4 have a recheck: the same reviewer looking again after its findings
were fixed, not fresh or blind. Round 4's reviewer fixed its scores before it opened the earlier rounds.

| Criterion | Target | Round 1 | Round 2 | Round 3 | Recheck | Round 4 | Recheck | 18 Dec, one criterion |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Level 1: immediate value | 95 | 82 | 86 | 87 | 89 | 72 | 75 | |
| Level 1: zero configuration | 100 | 85 | 86 | 86 | 86 | 82 | 82 | |
| Level 2: practical business value | 90 | 80 | 82 | 83 | 86 | 66 | 69 | 73 |
| Level 2: personal assistant usability | 90 | 66 | 68 | 71 | 73 | 55 | 55 | |
| Level 3: engineering utility | 90 | 84 | 87 | 85 | 87 | 73 | 74 | |
| Level 3: integration flexibility | 90 | 78 | 83 | 84 | 86 | 66 | 66 | |
| Differentiation between levels | 95 | 86 | 90 | 91 | 91 | 84 | 84 | |
| Consistency with the tool's purpose | 95 | 72 | 88 | 86 | 89 | 88 | 88 | |
| Overall | | 79 | 84 | 84 | 86 | 73 | 74 | |

**The drop in round 4 is a stricter reviewer, not a worse tool**, in its own words: it weighs more that nobody has used the
tool, that the replies are longer than short inputs, and that weekly labels were noise at small sizes. Read the lower
score as the current one. Seven of the eight criteria are more than 10 points below target, so the pull request is a draft. The
reviewer says more AI-only rounds are not worth doing: what is missing is a person, a real chat app and a real platform.

Reviews: [round 1](review-round-1.md) · [round 2](review-round-2.md) · [round 3 and its recheck](review-round-3.md) ·
[round 4 and its recheck](review-round-4.md).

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
| Fresh attacker, 17 Dec | 26 of 40 wrong inputs silent, 2 crashes; a correct "Since last time" table always failed `--strict` | Ties and thin leads, cuts that drop a "not", words in italics, Act today rows with no number, saved lists with no counts; `--block` checks the list and the comparison |
| Reviewer, round 4, 17 Dec | Replies longer than the comments; one comment made a trend; last week's urgent comments forgotten; claims past the evidence | Shorter replies, named ties, two comments' worth for a label, a "Watching" line, claims corrected. Run again on the shipped text |

## Not yet checked

- Any person, on any level.
- A real chat app fetching the Level 1 link, in Claude, ChatGPT, Gemini or Grok.
- Level 2 on any platform, and whether a person saves the new theme list each week. In the simulation the builder did.
- The script changes made after round 4, by anyone but their own tests.

## Known and left open

- With about 40 comments or fewer, the reply is longer than the comments.
- The biggest theme can move between runs, and one misplaced comment can decide it.
- The "Watching" line now holds signs with no theme, and linked a second bad trim to the first in one run (18 December). One run is not proof. `check_reply.py`'s W21 catches a counted theme named in its own words, not in others.
- The weekly replies grew about 10% on 18 December; week 3's digest is 986 words for 17 comments.
- **What counts as a trend** is the owner's choice. It is now 5 points and two comments' worth; `--least 0` brings back 5 points alone.
- The checker reads one reply layout, and quotes in double marks. Most of round 4's 36 silent inputs are still silent.
- More than 80 comments in one message.
- A plugin install by a person (`/plugin install feedback-themes@practical-ai`).
- Real feedback: every input here was invented.
