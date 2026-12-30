# Review, milestone 2, round 1

Unedited apart from its title line. By an independent AI reviewer that had not seen the build, 24 December 2026. What was fixed after it is listed in [the evidence page](../README.md).

---

An independent AI reviewer that did not build the project, 24 December 2026. Standard:
`projects/agentic-process/base/LEVELS.md` (its acceptance table and rubric). No file under
`/home/claude/practical-ai` was changed. My scripts, screenshots and contact sheets are in
`/tmp/claude-0/-home-claude-practical-ai/c4567fda-7656-5979-a8ef-833db6adc7b7/scratchpad/rev/`.

## What I did

- I read LEVELS.md, the plan's Milestones table, README.md, AGENTS.md, `_build/site.json`, `base/INSTANT.md`,
  `base/ASSISTANT.md`, the three guides, the engineers' parts, `quality-results/README.md` and every run in
  `quality-results/runs/` that the brief names. I looked at all eight PNG captures.
- `test_journey.py` ran **66 tests, OK**. `check_journey.py` on the worked example returned `ok: true`, 12
  stops, 38 of 38 figures sourced, 0 open, 6 quiz questions, exit 0. Rebuilding the example gives a file
  **byte for byte the same** as the committed `explainer.html`.
- `check_project.py projects/cinematic-explainer` **FAILS**: "README.md has 496 words above the Questions
  section ... 450 at most". `check_links.py .` passes: 696 files, 0 broken links.
- Playwright (Chromium) on the worked example and both Level 1 pages, at 1280 px, at 390 px and with
  reduced motion. I stepped every stop with the keys, captured each moment midway and at rest, opened the quiz
  with Q, and opened every coffee stop by its `#id`. I then ran three targeted tests: fast stepping,
  how the frame and card overlap at 1024, 1280 and 1440 px, and six attempts to get a bad journey past the checker.
  I also rendered the plain chatbot's baseline page to compare.

**Clean on all three pages:** no console errors, no outside requests, no sideways scroll at 390 px. Reduced
motion shows complete pictures. Every stop's link works, and the address updates. Every phone button is at least 44 px. The footer tallies are
38/38, 79/79 and 71/71.

**Defects I found that the record does not mention:**

1. **The project's own stage lets the frame cover the card.** `.stage` stretches its grid items
   (`align-items:stretch`), and `.frame` has `aspect-ratio:16/9`. A tall card therefore makes the frame
   taller, and so wider, than its column. On the worked example at **1024 px**, the frame
   runs 112 to 179 px over the card on **all 12 stops**: the step label, the stop's name and the start of
   every line are hidden (`sheet-1024.png`). At 1280 and 1440 px it happens on 2 of 12 stops ("The tag" and
   "Approval": "e tag" in `sheet-bikes-desk.png`, `sheet-bk.png`), with or without reduced motion. This is
   the component that Level 3 ships and the builder reuses. The milestone's own capture
   `captures/bikes-quiz.png` was taken at a width where it does not show.
2. **Level 1, run 1 (the coffee page, the one the blind reviewer judged) leaves the picture blank
   for good when the reader steps quickly.** Four ArrowRight presses 150 ms or 400 ms apart, then a 4-second
   wait, leave an empty frame at stop 5 with only "12–48 hours" showing. At 900 ms apart the picture is drawn
   (`sheet-fast.png`). Holding an arrow key does this. The worked example and run 2 recover. INSTANT.md
   says nothing about a camera move that is interrupted, so a fresh chatbot can repeat this bug.
3. On a 390 px phone, run 1's controls sit at y = 1031 in an 844 px viewport, below the first screen. The
   blind reviewer reported this, and INSTANT.md was changed afterwards. But the changed guide has not been run
   again on the coffee request, so the page the comparison judged still has the bug.
4. **The project's own quiz breaks its own quiz guidance.** INSTANT.md says to "put the right answer
   first, second and last in turn, never mostly in the middle", and to use wrong answers "a newcomer might believe
   ... never an impossible one". In the worked example, `answer` is 1, 1, 1, 2, 1, 2: the right answer is
   never first, and in the middle 4 times out of 6. The wrong answers are halves and doubles (5/10/20,
   7/14/28). `draft_quiz.py` on the example produces exactly this pattern (5/10/20, $42/$85/$170, 15/30/60),
   which is the "guessable" pattern the blind reviewer criticised. Run 2's wrong answers are mostly halves and
   doubles as well (10/20/40, 24/48/96).
5. **The evidence page is stale and now contradicts `site.json`.** `quality-results/README.md`
   still says "Everything here was run by AI on 23 December 2026". It gives milestone 1's figures
   (55 of 55 and 82 of 82 figures, 34 tests, Level 2 "T1 to T6"), milestone 1's rubric table, and a
   comparison table that cites run 2 as the coffee page with 82 figures and 15 stops. `site.json` and
   the guides say 79/79, 71/71, 66 tests and eight scripts. The repository rule "keep that true" is broken
   on the very page that LEVELS.md says holds the evidence.
6. The checker accepts these, all documented as limits but each a real way past the gate. A wrong quiz
   answer that is true when written in words ("ten minutes" beside the right "10 minutes"): `ok: true`. A
   negative question: `ok: true`. A false headline written in words (measure "Twenty minutes" against a
   10-minute fact): `ok: true`, and the figure shows on screen unchecked. The checker did catch an unquoted
   12 in the narration (J4), a wrong unit in a quiz answer (J11) and an `<image href>` in a picture (J9).
7. `guides/2-business.md` lists nine commands ("Add what to say at each step" is extra). `site.json`
   lists eight. LEVELS.md says the guides follow `site.json`.

## 1. The rubric

| Criterion | Target | Score | Gap |
| --- | --- | --- | --- |
| Level 1: immediate value | 95 | **80** | 15 |
| Level 1: zero configuration | 100 | **84** | 16 |
| Level 2: practical business value | 90 | **75** | 15 |
| Level 2: personal assistant usability | 90 | **70** | 20 |
| Level 3: engineering utility | 90 | **82** | 8 |
| Level 3: integration flexibility | 90 | **82** | 8 |
| Differentiation between levels | 95 | **86** | 9 |
| Consistency with the tool's purpose | 95 | **78** | 17 |

### Level 1: immediate value: 80 (target 95)

- **For:** Since milestone 1 this is a real step up. Both runs (`level-1-run-1.html`, `level-1-run-2.html`)
  are working players with moments I watched: the cherry is cut open, the cup fills, the calendar reveals,
  the figures count up. Run 1 picked a path scene and run 2 a timeline, each matching its kind of journey,
  as the guide says. The "At the counter" and "Try it" lines are useful, and the quiz quotes its source
  after each answer. Run 1's quotes were checked against four opened sources by the blind reviewer and
  matched exactly. Run 2 turned ten lines of notes into 10 stops and 71 traced figures. A
  manager would use that page as it is.
- **Against:** The milestone's stated aim was to answer "the plain page was more striking". It did not.
  The blind reviewer (`blind-review.md`) still prefers the project's page only "slightly", and still
  finds the plain page "more striking" and "deeper as teaching". There has been no blind review since the
  fixes that followed it. My own look agrees. The project's pages read as a well-made media-player dashboard
  (frame, card, path, controls, strip, key hints, tally), and the drawing is a modest line icon in
  the middle of the frame. Its stops carry one figure and two lines. The baseline (`sheet-base.png`) reads
  as an editorial film: large serif headlines, a colour change per chapter, figure grids, troubleshooting.
  On top of that, the page under review goes blank when stepped quickly (defect 2), hides its controls on a
  phone (defect 3), has a quiz anyone can game (defect 4) and calls 70 beans the content of an 18 g double.

### Level 1: zero configuration: 84 (target 100)

- **For:** One message with two brackets, no account, nothing to install (`README.md` "Try it now",
  `guides/1-instant.md`). The guide's "If something goes wrong" table covers "I cannot open links" and
  "code, but no page".
- **Against:** The real path has never run. Both runs "read the same file ... from disk in
  place of the link" (`level-1-run-1.md`, `level-1-run-2.md`), and an earlier attempt to fetch the link
  failed (`quality-results/README.md`). No run in ChatGPT or Gemini, though both are named in the
  prompt line. `INSTANT.md` is 13.7 KB and includes a dense, partly minified check function of about 45 lines that the
  chatbot must copy exactly. That is a heavy load for "one file built for that one job, small and decisive", and how
  faithfully other models copy it is unknown. The assistant must also be able to render a page, which
  the guide says.

### Level 2: practical business value: 75 (target 90)

- **For:** The commands cover the jobs that recur: a new explainer, a fact check, a one-stop change, a quiz,
  "come alive", brand, the journey file, "what would make this better" (`base/ASSISTANT.md`). Round 1 passed
  7 of 8 scripts. Round 2 passed T3, T6 and T8 after fixes, and the checker accepted the T8 file (29/29,
  7 questions). Changing one stop together with its quiz question and quoting a source said in chat
  is exactly what a trainer needs (`level-2-run.md`).
- **Against:** Everything was simulated, in one conversation, by AI playing both sides. No live Project, Gem or
  personal assistant. No person. Every Level 2 page inherits Level 1's stage quality, and so the
  "striking" gap above. `site.json` says Level 2 quality is "Not yet scored for this milestone".

### Level 2: personal assistant usability: 70 (target 90)

- **For:** Setup is one paste, three files and four remembered facts (`guides/2-business.md`). It is
  plain-language and needs no tool name. It has a fallback when the assistant keeps no files.
- **Against:** Memory across chats (T4) is untested, as the record says. Grok, GrokBot and Muse are "not
  tested", and nothing shows they can render an HTML page at all, so for a personal assistant the core
  deliverable is unproven. The setup asks a non-technical user to fetch three files from three
  GitHub `blob` addresses. The guide lists nine commands where `site.json` lists eight.

### Level 3: engineering utility: 82 (target 90)

- **For:** 66 tests pass. The checker gives the same verdict every run, with `--json` and exit 1, and it caught
  3 of my 6 attacks with clear messages that name the rule, stop and figure. The builder refuses a failing journey and
  rebuilds byte-identically. The schema and journey format are documented with rules J1 to J11 and their limits. A
  fresh agent built an 11-stop layers journey and made 34 attempts to break the rules, and 16 of the 22 holes are closed
  with tests (`level-3-run.md`). The quiz drafter is deterministic and says why it skips each stop.
- **Against:** The stage, the reusable component, has the frame-over-card layout bug at common laptop
  and tablet widths (defect 1). The drafter writes the halving and doubling wrong answers that the Level 1 guide
  now warns against (defect 4). Figures written in words pass the gate unchecked (defect 6). Python 3.9 is claimed
  but has not been run.

### Level 3: integration flexibility: 82 (target 90)

- **For:** It installs as a plugin (`.claude-plugin/plugin.json`, with an entry in `marketplace.json`) or as a copied folder.
  It uses only the standard library, and the checker, builder and drafter can each be used alone. The guide's "Where it fits in an agent" gives a
  gate loop.
- **Against:** There is one stage template, and changing it means editing a 35 KB HTML file. The scripts offer no
  importable function API (`check(journey) -> verdict`) and no documented hook to swap the scene or the picture
  renderer. There is no second agent (Codex or other) in the record.

### Differentiation between levels: 86 (target 95)

- **For:** The three levels do clearly different things. Level 1 is a free-form page made in the chat, with a check
  inside it. Level 2 keeps, updates and re-checks explainers in an assistant. Level 3 is a data contract, a gate and a builder. Each has
  its own runs.
- **Against:** Level 1 and Level 2 make the same page from the same `INSTANT.md`. Level 2's distinct value is
  the update and memory jobs, and the record does not yet show memory across chats. Level 1 pages are
  hand-written by the chatbot, so they do not inherit Level 3's tested stage, and defect 2 shows the
  difference matters.

### Consistency with the tool's purpose: 78 (target 95)

- **For:** Every part serves one job: a checked, playable explainer. The trust half of the promise ("a
  source behind every figure") holds everywhere I looked.
- **Against:** The other half of the promise, "played like a film", is the half the blind reviewer and I
  find weaker than a plain chatbot's page. The evidence page contradicts `site.json` (defect 5).
  `check_project.py` fails on the README's length, though AGENTS.md says it must pass. The worked example
  ignores the project's own quiz guidance (defect 4).

## 2. Does each level deliver distinct, demonstrable value?

- **Level 1: Yes, but not yet the wow the standard asks for.** It is demonstrable: two recorded inputs, a
  working player each time, every figure traced, quotes confirmed against opened sources. The "result that
  makes someone sit up" is still not shown. The one blind comparison found a plain chatbot more striking, and the
  page under review has defects a viewer would hit.
- **Level 2: Yes, in simulation only.** Its distinct value is updating one stop and its quiz question, re-checking,
  and returning a journey file that the gate accepts. Round 2 demonstrates that. It has not been shown on any live
  platform, across chats, or by a person.
- **Level 3: Yes.** It does what Level 2 cannot: a deterministic gate with tests, a byte-stable builder, a schema and
  a drafter, all exercised by a fresh agent that tried to break them. The stage's layout bug is the main thing
  that weakens it.

## 3. Quality apart from function

Would a café owner or a clinic manager be glad of it? **Yes.** Run 2 in particular is a page a manager would
send to a new hire before day one. It has their own notes as a timeline, a clear line to act on at each
step, a six-question check, and nothing invented. Run 1 is something an owner could defend line by line,
and that is rare.

Would they remember it and share it? **Less so.** The three pages look alike: the same dark
player, teal or coffee orange, one icon per stop, the same chrome. The moments are tasteful but small: a line
drawing for about 1.3 seconds in a frame where the picture fills perhaps 40%. Nothing in them is a surprise,
such as a scale that zooms, a container filling square by square, or a map. The baseline (`sheet-base.png`) has
the qualities people share: a typographic voice ("Ten minutes of fire."), a colour change per chapter,
dense figure grids, an espresso glass with a timer, troubleshooting lines. It is also wrong in places and
unsourced, and its quiz cannot be reset. Honestly: **the project wins on trust, control and
re-use, and loses on impact and teaching depth.** That is the same verdict as milestone 1, with a smaller
margin on impact. The milestone has narrowed the gap but not closed it, and no new blind comparison has
measured the fixes made since.

## 4. Fixes, most valuable first

Only for criteria more than 10 points short. Level 3 and differentiation are within 10 points; their top fixes
are noted at the end.

### Level 1: immediate value (80 → 95)

1. **Raise the ceiling of the picture, not the chrome.** Add to INSTANT.md (and the stage) one *hero
   moment* per journey: a picture that takes the whole frame and runs for 3 to 5 seconds on the stop that
   matters most (a cup filling to the line while the timer counts to 25 to 30 s; a calendar that fills day by day to
   90). Ask for larger pictures (the SVG filling about 80% of the frame, with headline type over a darkened lower
   third), a per-stop background tint, and headline copy written as a line ("Ten minutes, side by side"), not
   only a figure. Then rerun the coffee request and a new blind comparison. Make "the reviewer finds it at least as
   striking" the bar.
2. **Give each stop more to teach without losing the trace:** an optional `detail` list (2 or 3 sourced
   figures as a small grid, as the baseline does) and an optional "If it goes wrong" line. Both count in the
   tally.
3. **Make the camera safe to interrupt.** INSTANT.md should say: cancel the running transition and moment
   when a new stop is requested; always end with the current picture fully shown; test by holding the
   arrow key. Rerun run 1's request so the recorded page under review does not go blank (defect 2) and keeps its
   controls in reach (defect 3).
4. **Quiz quality:** forbid halving and doubling as the only wrong answers in INSTANT.md and in `draft_quiz.py`. Draw
   wrong answers from other stops' figures with the same unit, rotate the answer position deterministically,
   and fix the worked example to match (defect 4).

### Level 1: zero configuration (84 → 100)

1. Before merge, serve `INSTANT.md` from any public raw address (a branch or a gist) and send the README's
   prompt **word for word** in fresh Claude, ChatGPT and Gemini chats, recording whether each fetched the
   link and rendered a page.
2. Shrink what the chatbot must copy. Make the check function shorter and readable, or move the full rules into
   the page's facts panel and keep the essential tally logic in about 20 lines. Then record whether a
   non-Claude model copied it faithfully: the footer tally against a recount by `check_journey.py` on its data.
3. Add a one-line fallback inside the prompt itself ("if you cannot open the link, say so and ask me to paste
   it"), so a failed fetch never produces a page made without the guide.

### Level 2: practical business value (75 → 90)

1. Run T1 to T8 in a live Claude Project with separate chats per script. Then run at least T1, T3 and T5 in a ChatGPT
   Project and a Gemini Gem, and mark them tested.
2. Score Level 2's output for quality (it says "Not yet scored"). Have one reviewer judge the T1 page and the T3
   update, as the trainer would.
3. Add a "keep it current" job: "the handbook changed, update the explainer". It diffs the source, lists the
   stops and quiz questions whose quotes no longer match, and changes only those. This is the recurring job with the most
   business value, and the checker already finds stale quotes (J5).

### Level 2: personal assistant usability (70 → 90)

1. Ship one combined knowledge file (`ASSISTANT-KIT.md`: INSTANT plus the journey shape) at a raw address,
   so setup is one paste and one file, not three `blob` links.
2. Prove memory across chats: T4 in a new chat in a live Project, recorded.
3. For Grok, GrokBot and Muse, state whether they can render a page. If they cannot, give them a defined
   fallback (return the HTML file, or the journey file for Level 3) and a test script for it. Otherwise mark them
   "written for, cannot render" rather than imply parity.
4. Make `guides/2-business.md` list the same commands as `site.json`. Add the ninth there or drop it here.

### Consistency with the tool's purpose (78 → 95)

1. Rewrite `quality-results/README.md` for milestone 2: dates, figures (79/79, 71/71), 66 tests, eight scripts,
   two rounds. Replace the milestone 1 rubric table with this review's scores, and keep milestone 1's as history.
2. Get `check_project.py` passing: cut the README's text above Questions to 450 words or fewer (move "What you get" detail
   to a guide).
3. Fix the stage's layout (Level 3's top fix below), since the worked example is the tool's showcase.
4. Make the worked example obey the project's own quiz rules (defect 4).

### Within 10 points, top fix each

- **Level 3, engineering utility (82):** In `stage.html`, set `align-self:start` (or `height:auto;
  width:100%`) on `.frame`, or `align-items:start` on `.stage`. Add a Playwright test that fails when the frame's
  right edge passes the card's left edge at 900, 1024 and 1280 px. Next: count figures written in words (one to
  twenty, a dozen) in J4 and J11.
- **Level 3, integration flexibility (82):** Expose `check(journey: dict, base_dir) -> dict` and
  `build(journey, stage_path) -> str` as importable functions, with a three-line example in the guide. Document the
  stage's CSS variables and the scene hook for a brand or a custom scene.
- **Differentiation (86):** Let Level 1 and Level 2 pages use the tested stage. For example, the guide gives the
  chatbot a compact copy of the stage's player script, so only the data varies, and the levels differ by who drives
  them, not by how reliable the page is.
