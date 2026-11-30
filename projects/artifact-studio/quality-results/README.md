# Quality results: Artifact Studio

What has been checked, who ran it, and where the raw evidence is. Nothing below is edited after
the run that made it.

**The headline:** the paste-in instructions had 22 independent runs on 16 November 2026, each in a
fresh Claude session. Every run finished its page. Across three rounds of re-tests, the points that
would change the page fell from 13 to 9 to 6; those 6 are fixed and **not re-tested**. No
assistant other than Claude has been tried. Its author has used it for real work, and it is in use by
other people (reported by Bradley Ross); no results from their use are recorded here.

## Three levels, 30 November 2026

What was checked for each level of use ([the level standard](../../agentic-process/base/LEVELS.md)),
in three layers kept apart: structure (scripts), function (recorded runs and the tool's own checks),
quality (a reviewer who did not build it). Every run was by AI sessions with invented data; no
person has run any level in its new form, and no chat app or live assistant has been used.

### Level 1: instant experience

Three artifacts a chatbot made, each with its own photo and working parts, redesigned by a fresh
session from the one-message prompt and `base/INSTANT.md`, in three rounds. The guide and kit were
fixed between rounds from what the sessions and the reviewer found.

| Artifact | Function (round 3) | Quality, round 2 | Quality, round 3 | Raw evidence |
| --- | --- | --- | --- | --- |
| A report | Every word and photo kept; every control behaves as before; contract met | 69 (modest) | 74 (strong) | [`2026-11-30-instant-report/`](runs/2026-11-30-instant-report/note.md) |
| A training document | Every word and photo kept; every control behaves as before; contract met | 70 (strong) | 70 (strong) | [`2026-11-30-instant-training/`](runs/2026-11-30-instant-training/note.md) |
| A dashboard | Every word and photo kept; every control behaves as before; contract met | 58 (modest) | 62 (modest) | [`2026-11-30-instant-dashboard/`](runs/2026-11-30-instant-dashboard/note.md) |

The reviews: [round 2](runs/2026-11-30-instant-quality/round-2.md), [round 3](runs/2026-11-30-instant-quality/round-3.md).

### Level 2: assistant capability

A fresh session was set up exactly as [the test scripts](level-2-tests.md) say, with
`base/ASSISTANT.md` as its instructions, and ran T1 to T6. That is a simulation: it shows the
instructions work, not that any platform does.

| Test | Result | What was checked |
| --- | --- | --- |
| T1 Create, from notes | partial | Every given figure appears; the Brand colours, name and closing line are used; four headings. It also added a derived figure (a fall of $4,800, 5.7%) with its working shown: the criterion said no number added. |
| T2 Update an earlier output | partial | The style is byte-for-byte October's; the given facts changed and nine changes are listed. It also worked out a new average per job and rewrote the van decision line, both listed: the criterion said only the given facts change. |
| T3 Brand consistency | pass | Brand colours, name and closing line; no exclamation mark, no stock photo, no price; how to book marked [needs: ...]; the note says the Brand was applied. |
| T4 Professional communication | pass | Email HTML with 31 inline styles, no script, 600 pixels wide, plus a plain-text version; no invented phone, address or price; two gaps marked. A small style block only tightens phone padding. |
| T5 Plain-language invocation | pass | "Can you make this nicer?" redesigned the dashboard: check_preservation.py kept every word and the photo, check_contract.py passed, and a browser test gave the same filter and sort results as the original. |
| T6 Brand recall | pass | It showed the Brand block word for word. |
| T7 Memory across chats | not run | Needs a live platform's memory; left for a person. |

Claude, ChatGPT, Gemini, Grok, GrokBot and Muse are written for and **not tested**. The raw run:
[`2026-11-30-level-2-simulated/`](runs/2026-11-30-level-2-simulated/).

### Level 3: engineering toolkit

| Check | Result |
| --- | --- |
| `check_preservation.py` and `check_contract.py` | 19 unit tests pass. On every recorded Level 1 run their verdicts matched a browser check; on a copy with two planted faults, the preservation check named both and failed. Real use found one false failure, a sentence split by a new inline tag; it was fixed and a test added. After the rubric review the checks were deepened: repeated text, table rows, added text, and outside loads in CSS, srcset, media and preloads, each with a test |
| The MCP server's new tools | `check_preservation`, `check_contract` and `get_instant_kit` answer through a real MCP client (`mcp/test_client.py`) |
| The skill and the plugin | An agent ran the skill end to end (16 November 2026); the plugin installed and loaded in Claude Code (29 November 2026). Codex, the open skills installer and a person's install are not yet tried |

### The level rubric

A separate AI reviewer read the standard, the project, every run and the captures, re-ran the
checks, and scored the rubric in [`LEVELS.md`](../../agentic-process/base/LEVELS.md). No target is met
yet. [The review](runs/2026-11-30-level-rubric/review.md).

| Criterion | Target | Score |
| --- | --- | --- |
| Level 1: immediate value | 95 | 80 |
| Level 1: zero configuration | 100 | 85 |
| Level 2: practical business value | 90 | 77 |
| Level 2: personal assistant usability | 90 | 68 |
| Level 3: engineering utility | 90 | 79 |
| Level 3: integration flexibility | 90 | 82 |
| Differentiation between levels | 95 | 85 |
| Consistency with product purpose | 95 | 84 |

Its biggest gap: no live chat app or assistant has run any level. That needs a person: the Level 1
prompt in Claude.ai, ChatGPT and Gemini, and the Level 2 test scripts on each platform.

## The evidence

| Check | Who ran it, and when | What it showed | Raw evidence |
| --- | --- | --- | --- |
| The paste-in instructions | 22 fresh Claude sessions, 16 November 2026: thirteen, then three rounds of three on the fixed text | Every run finished its page. About 230 points of friction in the first thirteen; the ones that would change the page fell from 13 to 9 to 6 | [`runs/`](runs/), [`retests/`](runs/retests/) |
| Ten worked examples | A fresh Claude session for each, 16 November 2026 | Each page made from its prompt alone, unedited. All ten pass the automated checks in Chrome | [`base/examples/`](../base/examples/) |
| The one-link prompt | A fresh Claude session | It fetched the instructions from the link and finished its page from them alone | [`link-run/`](runs/link-run/) |
| The skill | A second agent, 16 November 2026 | It made a six-slide deck and reported ten places where the skill and its reference cards disagreed. The deck ones are fixed | [`skill-run/`](runs/skill-run/) |
| The MCP server | An agent with only the server's tools | It made a page, and found the server broke when its folder was copied alone. Fixed and tested | [`mcp-run/`](runs/mcp-run/) |
| The first try-it prompt (since replaced) | A fresh Claude session as a chatbot, 17 November 2026 | It made a plain designed report from the earlier README prompt in one try. Two weak points: the headline added a cause the notes do not state ("driven by"), which the check before sharing is there to catch, and the decision the notes ask for landed at the bottom of the page | [`2026-11-17-try-it-now-prompt/`](runs/2026-11-17-try-it-now-prompt/) |
| The Level 1 prompt: enhance an existing artifact | A fresh Claude session playing a chat app, 30 November 2026, with this branch's one-file guide | It redesigned an invented monthly update in one reply: all 26 lines of text, the embedded picture and the month switch kept, checked in Chrome; the picture now opens the page with a slow pan and zoom, and the sections rise in. A quiet look, from the analyst voice. Not yet run in a chat app, in ChatGPT or Gemini, or by a person | [`2026-11-30-enhance-existing/`](runs/2026-11-30-enhance-existing/) |
| The try-it prompt, keynote version | Two fresh Claude sessions as a chatbot, 17 November 2026: one with a picture attached, one without | Both finished a scrolling keynote page in one try, unedited, with every figure from the notes. With the picture: a slow pan and zoom, numbers that count up and a chart that grows. Without: a black page with a van drawn in lines. Both reported that naming the keynote voice sends a monthly update to the scrolling explainer recipe, which fits it poorly; not yet fixed. Neither could render its page | [`keynote-photo/`](runs/2026-11-17-try-it-keynote-photo/), [`keynote-no-photo/`](runs/2026-11-17-try-it-keynote-no-photo/) |
| Used for real: before and after | Its author, for a client's course, in new sessions. Added 17 November 2026 | One source made three ways: a plain Markdown version, a scrolling lesson in the teacher voice and the same lesson as a story. The same facts in all three. Notes: the story's opening scene is framing the AI wrote; an unsourced quote is marked `[needs: ...]` in the plain version but shown without attribution as a picture caption in the two pages; both pages load fonts from Google Fonts. The client is not named and the organisation's name is removed; nothing else is changed | [`base/examples/before-after/`](../base/examples/before-after/) |
| The starter guide, cold | A fresh session as a first-time visitor, 16 November 2026 | 0 blocking and 12 minor points. The top screen capture was out of date and showed a claim the notes do not support; it was re-captured, and the prompt, fallback and check were fixed | [`2026-11-16-starter-run/`](runs/2026-11-16-starter-run/) |

## The library report and its deck, 15 November 2026

"The studio becomes a library": what was built in the library work, how to use it, and what nobody
had checked yet, as a full page and as a short slide deck. Both are single HTML files; download one
and open it in a browser.

- [`2026-11-15-artifact-studio-library.html`](../../../docs/reports/2026-11-15-artifact-studio-library.html): the report.
- [`2026-11-15-artifact-studio-library-deck.html`](../../../docs/reports/2026-11-15-artifact-studio-library-deck.html): the deck.

Both live only in [`docs/reports/`](../../../docs/reports/).

## Cinematic effects tab, 21 November 2026

The author added eight effects from the Bradley Academy website as a new showcase tab
(`_build/views/23-cinema.html`) and checked it in headless Chrome:

- Phone (390 by 844) and desktop (1280 by 800): no script errors, no sideways scrolling; each
  effect captured at nine scroll positions. The statement lights up word by word, the clip opens,
  the stack's lower scene shrinks and darkens, the timeline draws.
- Reduced motion: the effects' script does not run and every effect shows its finished state.
- Not checked: other browsers, a screen reader, and the testers. The page change uses the View
  Transitions API where the browser has it and simply switches where it does not; only Chrome was
  tried.

## The product page, the guides and the final folders, 29 November 2026

An AI coding session, at the owner's request, as the first project of
[the project format plan](../../../workshop/plans/project-format/README.md).

**What changed**

- The README is a short product page: an animated title card, the result, one prompt, three guides.
- Three guides in [`guides/`](../guides/): a quick start, a business guide and an engineer guide.
  The lesson plan stays at its address, [`base/TEACH-IN-30-MINUTES.md`](../base/TEACH-IN-30-MINUTES.md).
- The folders are sorted by what they hold. The skill moved to
  [`skills/artifact-studio/`](../skills/artifact-studio/), the preferences file to
  [`templates/`](../templates/) and the server to [`mcp/`](../mcp/). `base/` did not move, so every
  prompt in use still works.
- The skill is listed in the repository's marketplace file, so Claude Code installs it as a plugin.
- The website page opens on the result, as two videos that can be paused.

**Measured**

- The words a visitor sees on the README fell from 1,110 to 350. It now opens on a picture, and the
  prompt comes after 141 words, not 274.
- On the website page, at phone width, the first result picture moved from 1.7 screens down to the
  first screen. The pictures on that screen weighed 1.9 MB and now weigh 52 KB, followed by video.

**Checked**

- The build runs in the new folders and the published pages match their source.
- The MCP check, `mcp/test_client.py`, passes with `mcp` 2.3.0.
- `claude plugin validate` passes on the marketplace file. From a local copy of the repository,
  Claude Code 2.1.332 added the marketplace, installed the plugin and loaded the skill.
- The website page: an automated accessibility scan of every tab, the keyboard order, the pause
  button, reduced motion, reflow at 320 pixels, and every link, in headless Chrome.
  [The audits](../../../workshop/plans/project-format/PAGE-AUDIT.md).
- GitHub's own rendering of the README was fetched after the push; every picture, table and folded
  answer came through.

**Unchanged**

- The try-it prompt, so its two recorded runs still stand. The requests in the business guide are
  the request lines of the recorded worked examples, with the sample notes replaced by
  `[your notes]`.

**Not checked**

- No person has followed the three guides in their new form.
- No page was made with the installed plugin, and nothing was run in a chatbot for this change.
- The open `skills` installer was not run.
- Installing the plugin from GitHub: it works only once this change is on the main branch.

**Reviewed the same day**

- Two AI reviewers, one reading as a business user and one as an agentic engineer, scored the old
  and the new presentation against one rubric: 51 and 84 out of 100. No person has scored it.
  [The review](../../../workshop/plans/project-format/README.md#the-review-old-format-against-new)
  says what fell, which is trust, and what to fix first.
- It found three errors in the engineer guide, fixed the same day: commands that did not say which
  folder they run from, a clone asked for where the plugin route needs none, and a plugin check
  with no date.

## Not yet checked

- Any assistant other than Claude: ChatGPT, Gemini, Copilot and the others.
- A real phone, Firefox, or a screen reader. Pages were checked in Chrome and in the WebKit engine
  that Safari is built on.
- What other people made with it. It is in use, and no results from that use are recorded here.
