# Quality results: Tool name

What has been checked for each level, who ran it, and where the raw evidence is. Nothing below is
edited after the run that made it. Each level's summary is also in `_build/site.json` under
`evidence`, which the README's status and the website show.

## Each level, in three layers

Keep the layers apart: a structural pass is not a functional pass, and a functional pass is not a
quality pass (`projects/agentic-process/base/LEVELS.md`).

| Level | Structure (`check_project.py`) | Function: what ran, who ran it, what the tool's checks found | Quality: who judged it, and the verdict | Raw evidence |
| --- | --- | --- | --- | --- |
| 1 | | not yet run | not yet judged | |
| 2 | | not yet run | not yet judged | |
| 3 | | not yet run | not yet judged | |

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

Scored by a reviewer who did not build it, with evidence for each line
(`projects/agentic-process/base/LEVELS.md`). A tool does not pass because it has three guides.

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

## Not yet checked

- [Every assistant, platform and kind of user not yet tried.]
