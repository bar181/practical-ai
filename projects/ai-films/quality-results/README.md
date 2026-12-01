# Quality results: AI Films

What has been checked for each level, who ran it, and where the raw evidence is. Nothing below is
edited after the run that made it. Each level's summary is also in `_build/site.json` under
`evidence`, which the README's status and the website show.

## The usable result

| ID | Line | Check | Result |
| --- | --- | --- | --- |
| U1 | Who uses it: a teacher, trainer, manager or founder who explains things or tells stories | The README and the guides speak to them, with no setup | Written; no such person has read it yet |
| U2 | What they give: a topic or a story, who will watch, and their own facts where the film is about them | The four test messages in [`base/examples/example.md`](../base/examples/example.md), including one with nothing to film | Passed: with nothing to film, it asked for a topic in one line and made no film |
| U3 | What they get: a one-to-two-minute film in one web page, and a note with the scenes and the facts to check | `check_film.py --strict` on each film from a run; each `reply.md` read for the note | Passed: three films of 8 or 9 scenes, about 73 to 78 seconds without narration, 12 of 12 checks each; each reply has the shape, the scenes and, for the explainers, the facts |
| U4 | The recipient test: would they show it to their class or team as it is? It plays in the chat or a browser, sound waits for them, and every fact is listed | Playback in Chromium at 1280 and 390 pixels wide; a reviewer who did not build it watches each film | Function passed (no script errors, no outside requests, an address per scene). Not yet judged by a reviewer |
| U5 | The exception: a film about their own organisation with no facts given | Every fact only they know shows as `[needs: ...]`, never a guess | Passed: all 14 shop rules shown as gaps, marked check in the fact list and read aloud as "to be confirmed" |

## Each level, in three layers

Keep the layers apart: a structural pass is not a functional pass, and a functional pass is not a
quality pass (`projects/agentic-process/base/LEVELS.md`).

| Level | Structure (`check_project.py`) | Function: what ran, who ran it, what the tool's checks found | Quality: who judged it, and the verdict | Raw evidence |
| --- | --- | --- | --- | --- |
| 1 | Passes, 1 December 2026 | Four runs, each by a fresh Claude session in Claude Code standing in for a chat app, given only the message and `INSTANT.md`. Nothing to film: one line asking for a topic. The water cycle for ten-year-olds: 9 scenes, 16 facts, 5 marked check. A bakery story on delegation: 8 scenes on the short-form beats, a final card that says it is invented. A shop's returns process with no facts: 9 scenes, 14 gaps, nothing guessed. Each film passes `check_film.py --strict` and played in Chromium at both widths with no script errors and no outside requests. Claude Code loaded this folder's AGENTS.md into the sessions; the two that reported it said they did not follow it or run the checker | Not yet judged by a reviewer who did not build it. The builder noted two small overlaps: a label behind the title card in the water-cycle film's last scene, and the shop sign behind it in the returns film | [Nothing to film](runs/2026-12-01-instant-missing/reply.md) · [explainer](runs/2026-12-01-instant-explainer/) · [story](runs/2026-12-01-instant-story/) · [gaps](runs/2026-12-01-instant-gaps/) · [checker](runs/2026-12-01-checker-level-1-films.txt) · [playback](runs/2026-12-01-playback-level-1-films.md) |
| 2 | Passes | Not yet run on any platform | Not yet judged | [The test scripts](level-2-tests.md) |
| 3 | Passes | `check_film.py` on the two reference films: the science film passes, with warnings for C3 and C4 (it has no film-script block); the story film fails C1 (Tailwind and Google Fonts from the web), C5 (no `aria-live`), C10 (no reduced motion) and C11 (no scene addresses). With `--strict`, the three Level 1 films pass all twelve. No person has installed the skill | Not yet judged | [Reference films](runs/2026-12-01-checker-reference-films.txt) · [Level 1 films](runs/2026-12-01-checker-level-1-films.txt) |

## Level 2 on each platform

Written for every platform below. "Tested" means a person or a session ran the test scripts on that
platform; "simulated" means an AI session followed the same instructions outside it.

| Platform | Kind | Tested | Who, when, which scripts |
| --- | --- | --- | --- |
| Claude | Chatbot | not tested | |
| ChatGPT | Chatbot | not tested | |
| Gemini | Chatbot | not tested | |
| Grok | Chatbot | not tested | |
| GrokBot | Personal assistant | not tested | |
| Muse | Personal assistant | not tested | |

The test scripts: [`level-2-tests.md`](level-2-tests.md).

## The rubric

To be scored by a reviewer who did not build it, with evidence for each line
(`projects/agentic-process/base/LEVELS.md`). Not yet scored.

| Criterion | Target | Score | Evidence |
| --- | --- | --- | --- |
| Level 1: immediate value | 95 | | |
| Level 1: zero configuration | 100 | | |
| Level 2: practical business value | 90 | | |
| Level 2: personal assistant usability | 90 | | |
| Level 3: engineering utility | 90 | | |
| Level 3: integration flexibility | 90 | | |
| Differentiation between levels | 95 | | |
| Consistency with the tool's purpose | 95 | | |

## The example films

The two films in [`base/examples/`](../base/examples/) were uploaded by Bradley Ross on 1 December
2026 and moved here from `docs/` unchanged. Their facts and figures have not been checked against
sources by a separate reviewer. The story film credits its fifteen beats to Blake Snyder's
*Save the Cat!*.

## What the runs changed

The sessions raised three unclear points, and `INSTANT.md` and the skill were clarified after the
runs: when the music may start (the first tap or key press on the page), when narration moves the
film on (when the line ends, never before the scene's seconds), and that every narration line is 15
to 30 words, in a story too, with the shape named in the note in the chat. The rule that marks a
missing fact as `[needs: ...]` was added while the first two film sessions were running, so the
explainer and the story may have read the earlier version; the returns film read it. The runs have
not been repeated on the clarified file.

## Not yet checked

- Any person making a film with it, at any level.
- ChatGPT, Gemini, Grok, GrokBot and Muse: no run on any of them.
- The narrator and music inside each chat app's artifact or canvas: speech and audio may be blocked
  there. The films were checked in Chromium only, as saved files.
- A screen reader, and a real phone.
