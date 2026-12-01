# Quality results: AI Films

What has been checked for each level, who ran it, and where the raw evidence is. Nothing below is
edited after the run that made it. Each level's summary is also in `_build/site.json` under
`evidence`, which the README's status and the website show.

## The usable result

| ID | Line | Check | Result |
| --- | --- | --- | --- |
| U1 | Who uses it: a teacher, trainer, manager or founder who explains things or tells stories | The README and the guides speak to them, with no setup | Written; no such person has read it yet |
| U2 | What they give: a topic or a story, who will watch, and their own facts where the film is about them | The three test messages in [`base/examples/example.md`](../base/examples/example.md) | See Level 1 below |
| U3 | What they get: a one-to-two-minute film in one web page, and a note with the scenes and the facts to check | `check_film.py --strict` on each film from a run | Not yet recorded |
| U4 | The recipient test: would they show it to their class or team as it is? It plays in the chat or a browser, sound waits for them, and every fact is listed | A reviewer who did not build it watches each film at phone width | Not yet judged |
| U5 | The exception: a film about their own organisation with no facts given | Every fact only they know shows as `[needs: ...]`, never a guess | Not yet recorded |

## Each level, in three layers

Keep the layers apart: a structural pass is not a functional pass, and a functional pass is not a
quality pass (`projects/agentic-process/base/LEVELS.md`).

| Level | Structure (`check_project.py`) | Function: what ran, who ran it, what the tool's checks found | Quality: who judged it, and the verdict | Raw evidence |
| --- | --- | --- | --- | --- |
| 1 | Passes, 1 December 2026 | One run so far, by a fresh Claude session standing in for a chat app, given only the message and `INSTANT.md`: the case with nothing to film. It asked for a topic in one line and made no film. The film runs are not recorded yet | Not yet judged | [The reply](runs/2026-12-01-instant-missing/reply.md) |
| 2 | Passes | Not yet run on any platform | Not yet judged | [The test scripts](level-2-tests.md) |
| 3 | Passes | `check_film.py` on the two reference films: the science film passes, with warnings for C3 and C4 (it has no film-script block); the story film fails C1 (Tailwind and Google Fonts from the web), C5 (no `aria-live`), C10 (no reduced motion) and C11 (no scene addresses). No person has installed the skill | Not yet judged | [The checker's output](runs/2026-12-01-checker-reference-films.txt) |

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

## Not yet checked

- Any person making a film with it, at any level.
- ChatGPT, Gemini, Grok, GrokBot and Muse: no run on any of them.
- The narrator and music inside each chat app's artifact or canvas: speech and audio may be blocked
  there. The films were checked in Chromium only, as saved files.
- A screen reader, and a real phone.
