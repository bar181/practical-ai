# Review, milestone 2, round 2

Unedited apart from its title line. By an independent AI reviewer that had not seen the build, 24 December 2026, after the fixes listed in [the evidence page](../README.md). It ran while the second blind comparison was running, so it judged run 3 itself. What was fixed after it is listed in the evidence page; it was not reviewed again (two AI rounds are the limit).

---

An independent AI reviewer that did not build the project, 24 December 2026. The standard is
`projects/agentic-process/base/LEVELS.md`: its acceptance table and its rubric. I changed no file under
`/home/claude/practical-ai`. My scripts and captures are in
`/tmp/claude-0/-home-claude-practical-ai/c4567fda-7656-5979-a8ef-833db6adc7b7/scratchpad/r2/`.

## What I did

- **Reading.** I read LEVELS.md, README.md, AGENTS.md, `_build/site.json`, `base/INSTANT.md`,
  `base/ASSISTANT.md`, the three guides, SKILL.md, `quality-results/README.md`, `level-2-tests.md`,
  `review-1.md`, `blind-review.md`, `level-1-run-3.md`, and the heads of the Level 2 and Level 3 runs.
- **Scripts.**
  - `test_journey.py`: **67 tests, OK**.
  - `check_journey.py` on the worked example: `ok: true`, 12 stops, 38 of 38 sourced, 0 open, 6 quiz
    questions, exit 0.
  - `check_project.py projects/cinematic-explainer`: **"layout ok"**, exit 0.
  - `check_links.py .`: **FAILS**, exit 1. It reports
    `BROKEN projects/cinematic-explainer/quality-results/README.md -> runs/review-2.md`.
- **Playwright (Chromium).** I tested the worked example and Level 1 runs 1, 2 and 3 at 390, 1024, 1280 and
  1440 px, each with and without reduced motion.
  - I stepped every stop with ArrowRight and measured the frame against the card on each one. I also checked
    the Play button's position against the viewport, sideways scroll, console errors and outside requests.
  - I held ArrowRight down: one keydown followed by six auto-repeat keydowns 33 ms apart. Then I pressed it
    four more times, 150 ms apart, and waited 4 s after each burst.
  - On run 3 I filmed the key moment ("The shot") at 0.2, 0.9, 1.8, 3.0 and 4.5 s. I answered a quiz question,
    opened the facts and captured reduced motion.
  - I rendered the baseline's page from `baseline-explainer.md` and scrolled through it.
- **Checker attacks.** I ran seven edits of the example journey through `check()` directly.

**Clean on all four pages:** no console errors, no outside requests, and no sideways scroll at any width.
Every stop's link updates the address. Reduced motion shows complete pictures. The footer tallies read 38/38,
79/79, 71/71 and 67/67.

## 1. The rubric

| Criterion | Target | Round 1 | **Round 2** | Gap |
| --- | --- | --- | --- | --- |
| Level 1: immediate value | 95 | 80 | **85** | 10 |
| Level 1: zero configuration | 100 | 84 | **86** | 14 |
| Level 2: practical business value | 90 | 75 | **76** | 14 |
| Level 2: personal assistant usability | 90 | 70 | **74** | 16 |
| Level 3: engineering utility | 90 | 82 | **86** | 4 |
| Level 3: integration flexibility | 90 | 82 | **83** | 7 |
| Differentiation between levels | 95 | 86 | **87** | 8 |
| Consistency with the tool's purpose | 95 | 78 | **81** | 14 |

### Level 1: immediate value: 85 (target 95)

**For.** Run 3 (`level-1-run-3.html`) is a clear step up from run 1, and I judged it myself.

- **It looks designed now, not like a dashboard.**
  - Serif display type: "From cherry to cup", "First crack at 196 °C".
  - Pictures that fill most of the frame: a roast curve with a burst at first crack, a branch of cherries
    above a basket.
  - A title screen whose line draws through a cherry, a bean and a cup.
  - A boustrophedon path, a snake-shaped map of all 13 stations (`run3-1280-no-preference-s7.png`,
    `run3-rm-title.png`).
- **It has a real key moment.** On "The shot" the espresso streams run and the cup fills to the line while
  the headline counts "0–30 → 10–30 → 22–30 → 25–30 seconds, 1:2" (`shot-sheet.png`).
- **It holds up under fast stepping.**
  - Holding ArrowRight left a full picture on "Roasting" (`hold-run3-1280.png`).
  - Four presses 150 ms apart left a full picture on "Filter coffee" (`fast-run3-390.png`).
- **It is usable on a phone.** At 390 px the controls stay pinned to the bottom: Play spans y = 792 to 836
  in an 844 px viewport on every stop (`run3-390-no-preference-s3.png`).
- **The quiz is better.** The answer's position rotates (0, 1, 2, 0, 1, 2). Most wrong answers are believable
  mix-ups: 3% is the roasted bean's moisture, 212 °F is boiling, and "10 to 15 minutes" is the roast time.
  After each answer it shows the quote and a link to its source (`run3-quiz-1.png`).
- **It teaches the job.** It has troubleshooting at the bar ("Sour and fast? Grind finer. Bitter and slow?
  Grind coarser."), a kettle tip, and a "washed" line for customers. The "70 beans" stop now says "one average
  cup".

**Against.**

- **No blind verdict yet.** The only blind verdict still on record (`blind-review.md`) is for run 1, and it
  found the plain page more striking.
- **Still thinner than the baseline as teaching.** My own comparison with the baseline (`base-sheet.png`)
  puts run 3 close on looks, but the baseline is still deeper. It has figure grids on every chapter (18 g,
  36 g, 25–30 s, 93 °C, 9 bar), processing methods, a moisture gauge, a container drawn square by square, and
  milk. Run 3 gives each stop one headline and three lines. Tips appear on only 5 of 13 stops.
- **Small flaws a café owner would notice:**
  - "195–205 °F water" is the only headline for filter coffee; no °C is shown.
  - "About 150 million bags" is the figure the blind reviewer called dated, and it is still there.
  - The stopwatch in the key moment does not move; only the headline counts.
  - "7 beans / 700 beans" are tenfold wrong answers that nobody would pick.
- **Figures in words escape the check (a new problem).** INSTANT.md now asks for headlines written as a line
  ("Ten minutes, side by side"). Run 3's own note says five figures are in words and not counted, including
  the headline "Every eight to ten days". The round-1 fix for impact therefore widens the hole in the
  promise "every figure checked".
- **The README's demo is not the best page.** It still shows run 2, whose quiz is halves and doubles
  (10/20/40, 24/48/96, 15/30/60).

### Level 1: zero configuration: 86 (target 100)

**For.**

- The prompt now ends "If you cannot open the link, say so and ask me to paste the guide" (README, guide 1),
  which closes the silent-failure path.
- The message is one paste with two brackets. There is no account and no install.
- Guide 1's "If something goes wrong" table covers a missing page and a blocked link.

**Against.**

- **The real path has still never run.** All three runs read `INSTANT.md` from disk (`level-1-run-3.md`
  line 3). There is no run in ChatGPT or Gemini, though the prompt line names both.
- **The file the chatbot must follow has grown, not shrunk.** `INSTANT.md` went from 13.7 KB to 14.3 KB. The
  35-line check function, with one 1,000-character line, is unchanged, and the chatbot must copy it exactly.
  No non-Claude model has been shown copying it faithfully.

### Level 2: practical business value: 76 (target 90)

**For.**

- Nine commands cover the recurring jobs (`ASSISTANT.md`, `site.json`).
- The round-2 record shows a one-stop change that carries its quiz question with it, a source said in chat,
  and a journey file the gate accepts (29/29, 7 questions) (`level-2-run.md`).

**Against.**

- **Nothing new has run since round 1.** No live Project, no separate chats, no person.
- **Level 2 was not rerun after the Level 1 fixes.** It builds from `INSTANT.md`, which changed after its
  runs: bigger pictures, a camera safe to interrupt, phone controls.
- **Two commands have no test script.** "Add what to say at each step" and "What would make this better?" are
  not covered by `level-2-tests.md` (T1 to T8).
- **The most valuable recurring job is missing.** There is still no "the handbook changed, update the
  explainer" job.
- **Quality is unscored.** `site.json` still says Level 2 quality is "Not yet scored for this milestone".

### Level 2: personal assistant usability: 74 (target 90)

**For.**

- Grok, GrokBot and Muse now have a stated fallback: return an HTML file, or else the journey file
  (`ASSISTANT.md` "Every result", `site.json` platforms).
- The guide's nine commands match `site.json`'s nine.

**Against.**

- Setup still asks for three files from three GitHub `blob` addresses.
- Memory across chats (T4) is unproven.
- No personal assistant has been shown to render a page.
- The fallback says "whether it shows a web page is not yet known". That is honest, but it is a guess.

### Level 3: engineering utility: 86 (target 90)

**For.**

- **The stage's frame-over-card bug is fixed.** `.stage{...align-items:start}`. I measured the frame
  against the card on every stop of the worked example at 1024, 1280 and 1440 px, with and without reduced
  motion: **0 overlaps** (`bikes-1024-no-preference-s3.png` shows the full "Step 4 of 12 / Inspection").
- **The camera is safe to interrupt.** The stage cancels its timers and animation frames. Holding the key or
  stepping fast leaves a full picture.
- **The tests and the checker hold.**
  - 67 tests pass.
  - The checker caught an unquoted 15 in the narration with a clear message.
  - `check()` and `build()` are importable.
- **The worked example follows its own quiz rules.** Answers sit at 0, 1, 2, 0, 1, 2, with wrong answers from
  other stops (5 or 45 minutes; $20 or $60 against $40).
- **The drafter is more careful.** It rotates the answer's position and skips bounds with a reason.

**Against.**

- **No regression test for the layout.** The fix has no test that would catch the bug coming back. The
  evidence says it was "checked" at four widths, but `test_journey.py` has no layout test.
- **The drafter's fallback is still the guessable pattern.** When no other stop shares the unit, it falls
  back to halves and doubles with the right answer in the middle value: $42/$85/$170, 15/60/30 parts,
  19/38/76 rules, 4/8/16 hours. Its asks are generic ("Check-in: which is right?").
- **Figures written in words pass unchecked.** All of these return `ok: true`:
  - a measure of "Twenty minutes" against a 10-minute fact
  - "ten minutes" offered as a wrong quiz answer
  - a question asked in the negative
  - "a quarter of an hour" in the plain line

  Each is a documented limit, but the Level 1 guide now pushes headlines toward words.

### Level 3: integration flexibility: 83 (target 90)

**For.**

- It installs as a plugin or a copied folder and uses only the standard library.
- The checker, builder and drafter each work alone, and `check(journey, base)` and
  `build(journey, base, draft)` can be imported.

**Against.**

- Neither function is documented in `guides/3-engineers.md`.
- There is one stage, a 35 KB file, with no documented CSS variables and no hook for a custom scene.
- No agent other than Claude appears in the record.
- Python 3.9 is still claimed but has only been run on 3.13.

### Differentiation between levels: 87 (target 95)

**For.**

- **Level 1:** a free-form page made in the chat, with its own check inside.
- **Level 2:** keeps and updates explainers.
- **Level 3:** a contract, a gate and a builder.

Each has its own runs.

**Against.**

- **How reliable a Level 1 page is still depends on the run.** Level 1 pages are still hand-written, so they
  do not inherit the tested stage. Run 1 still goes blank when the key is held: an empty frame with only
  "3,621 miles" (`hold-run1-1280.png`), and its Play button sits at y = 907 to 1102 below an 844 px phone
  screen. Run 3 does neither.
- **Level 2's distinct value is still shown only in simulation.** That value is the update and memory jobs.

### Consistency with the tool's purpose: 81 (target 95)

**For.**

- Every part serves one job.
- The worked example now follows its own quiz guidance.
- `check_project.py` passes, and the README fits its length.
- The command lists match.
- The trust half of the promise holds on every page I opened.

**Against.**

- **The link check fails right now.** `check_links.py .` exits 1 on the link to `runs/review-2.md`, and
  AGENTS.md says it must pass.
- **The evidence page is unfinished.** `quality-results/README.md` still has the placeholders `ROUND2_L1A`
  to `ROUND2_C` in its rubric table.
- **A dead anchor.** `level-1-run-3.md` links to `blind-review.md#round-2`, which does not exist.
- **The evidence lags behind run 3.**
  - `site.json` Level 1 `evidence` lists runs 1 and 2 only. Its `function` and `quality` text speak only of
    run 1 (79/79) and the round-1 verdict, and do not mention run 3.
  - `guides/1-instant.md` still offers run 1 as the example of "a topic with real figures". That is the page
    that goes blank and hides its controls on a phone.
- **The guide works against the promise.** It now encourages figures in words, which neither check counts
  (see Level 1).

## 2. Does each level deliver distinct, demonstrable value?

- **Level 1: Yes, and now close to the bar, though not yet proven against it.** Run 3 is a page I would call
  striking. It has editorial type, big pictures, a real key moment, an interrupt-safe camera, phone controls,
  bar troubleshooting and a fair quiz, with 67 of 67 counted figures quoted. It has only ever been shown by
  disk, not by the live link, and only in Claude. The blind verdict on run 3 is not in.
- **Level 2: Yes, in simulation only.** Its distinct value is a one-stop change that carries its quiz question,
  a re-check, a journey file the gate accepts, and a remembered brand. Nothing on a live platform, across
  chats, or by a person. Nothing has run since the Level 1 guide changed.
- **Level 3: Yes.** It has a deterministic gate with 67 tests, a byte-stable builder, a schema, a drafter, and a
  stage whose round-1 layout bug is now fixed. It is the strongest level.

## 3. Quality apart from function

**Would a café owner be glad of run 3?** Yes, and more than of run 1.

- It opens on a title that looks made for them.
- The roast stop shows the curve with first crack marked.
- The shot stop fills a cup while the time counts, under "Try it at the bar: Sour and fast? Grind finer."
- Every number has its quote a key press away.

**Would they remember and share it?** More likely than before. The look has moved from a media-player
dashboard to something with a voice, and the key moment is the kind of thing people show each other.

**Compared honestly with the plain chatbot's page:**

- **Looks:** run 3 is now about level. The baseline still has the edge in variety: a colour change per chapter
  and a running When/Distance/Heat bar.
- **Teaching depth:** the baseline is still ahead, with figure grids, processing methods, grind sizes, milk and
  a recipe tile.
- **Trust, control and reuse:** run 3 is far ahead. The baseline has wrong claims ("ten minutes at over
  200 °C"), no sources, and a quiz that cannot be reset.

My verdict as the owner would be "the project's page, clearly" for training. A viewer judging only on first
impression might still split. That is a real change from round 1's "slightly". It rests on one run of one
request, and the blind comparison now running should confirm or overturn it.

## 4. Round-1 defects: fixed, not fixed, new

| # | Round-1 defect | Now | Evidence |
| --- | --- | --- | --- |
| 1 | Frame covers the card at 1024 px (all stops), 1280 and 1440 (2 stops) | **Fixed**, but no regression test | `align-items:start`; 0 overlaps on 12 stops × 4 widths × 2 motion settings |
| 2 | Run 1 goes blank when stepped fast | **Fixed in the guide and in run 3; still present in run 1**, which guide 1 and `site.json` still cite | `hold-run3-1280.png` full; `hold-run1-1280.png` empty |
| 3 | Run 1's controls below the phone's first screen | **Fixed in run 3** (pinned, y = 792 to 836 of 844); run 1 unchanged | probe at 390 px |
| 4 | Worked example and drafter break the quiz guidance | **Example fixed. Drafter partly fixed**: positions rotate, same-unit wrong answers come first, but it falls back to halves and doubles ($42/$85/$170). Run 2, the README demo, keeps halves and doubles | `draft_quiz.py` on the example and on `level-3/journey.json` |
| 5 | Evidence page stale and contradicting `site.json` | **Mostly fixed**: milestone 2 dates, 67 tests, three runs. But it holds the `ROUND2_*` placeholders and a broken link, and `site.json` L1 evidence omits run 3 | `quality-results/README.md` lines 55 to 67 |
| 6 | Figures in words pass the gate | **Not fixed** (documented limit); now made more likely by the guide | 4 of my 7 attacks pass |
| 7 | Guide lists 9 commands, `site.json` 8 | **Fixed**: both list 9 | `site.json`, `guides/2-business.md` |
| – | `check_project.py` failed on README length | **Fixed** | "layout ok" |
| – | No fallback in the prompt for a failed fetch | **Fixed** | README, guide 1 |
| – | Grok, GrokBot, Muse with no fallback | **Fixed** (stated fallback, still untested) | `ASSISTANT.md` |

**New defects.**

1. **`check_links.py` fails.** It reports `runs/review-2.md`, and the AGENTS.md rule requires a pass.
2. **Placeholders in the evidence page.** The rubric table holds `ROUND2_L1A` … `ROUND2_C`, and
   `level-1-run-3.md` links to `blind-review.md#round-2`, which does not exist. They are expected while the
   round is in progress, but they ship broken if merged as they are.
3. **Run 3 has no record in `site.json` or guide 1.** `site.json` Level 1 `evidence.runs` and its text omit
   run 3, and guide 1 offers run 1 as the real-figures example.
4. **The "headline as a line" guidance hides figures from the check.** In run 3, "Every eight to ten days" and
   four other figures in words are uncounted, so the tally's 67/67 is not every figure on screen.
5. **The drafter's asks are generic.** "Check-in: which is right?" is not a question a trainer would keep;
   SKILL.md says to reword them, but the drafter could do better.
6. **Two Level 2 commands have no test script.** "Add what to say at each step" and "What would make this
   better?" are untested.
7. **Small content issues in run 3:**
   - the filter headline is in °F only
   - "150 million bags" is the dated figure the blind reviewer flagged
   - the key moment's stopwatch is static
   - "7 / 700 beans" are implausible wrong answers
   - the tip "These cherries were picked by hand" is a claim about the café's own coffee that no fact backs:
     tips without digits are not checked

## 5. Fixes for each score more than 10 points below target, most valuable first

### Level 1: zero configuration (86 → 100)

1. **Run the real path.** Serve `INSTANT.md` from any public raw address before merge, such as a branch or a
   gist, and send the README prompt word for word in fresh Claude, ChatGPT and Gemini chats. Record whether
   each fetched the link and showed a page. Then recount each page's data with `check_journey.py` to see
   whether the copied check function gave the same tally.
2. **Shrink what must be copied.** Cut the check function to about 20 readable lines: digits, units, quote
   match and quiz match. Move the long tail (superscripts, fraction glyphs, circled numbers) into the
   Level 3 checker. Get `INSTANT.md` under 10 KB.

### Level 2: personal assistant usability (74 → 90)

1. **One file, one paste.** Ship a single knowledge file at a raw address (INSTANT plus the journey shape) in
   place of three `blob` links.
2. **Show memory across chats.** Run T4 in a new chat of a live Claude Project and record it.
3. **Settle the unknown platforms.** Run T1 on Grok or one personal assistant, or mark them "written for, not
   shown to render a page".

### Level 2: practical business value (76 → 90)

1. **Run on live platforms.** Run T1 to T8 in a live Claude Project with one chat per script, after the
   Level 1 guide changes. Then run at least T1, T3 and T5 in ChatGPT and Gemini.
2. **Add the "keep it current" job.** "The handbook changed: update the explainer." It lists the stops and
   quiz questions whose quotes no longer match (J5 already finds them) and changes only those. Give it a test
   script.
3. **Close the gaps in the record.** Add test scripts for "Add what to say at each step" and "What would make
   this better?". Have a reviewer score the T1 page and the T3 update, so Level 2 quality is no longer
   "Not yet scored".

### Consistency with the tool's purpose (81 → 95)

1. **Finish the evidence before merge.** Replace the `ROUND2_*` placeholders and add `review-2.md`, so that
   `check_links.py` passes. Add the round-2 heading to `blind-review.md` that run 3 links to.
2. **Make run 3 the Level 1 record.** Add it to `site.json` `evidence.runs` and rewrite `function` and
   `quality` to include it. In `guides/1-instant.md`, link run 3 as "a topic with real figures" instead of
   run 1.
3. **Stop the guide from hiding figures.** Either count number words (one to twenty, a dozen, "a quarter
   of") in the page check and in J4 and J11, or tell `INSTANT.md` to keep the headline's figure in digits
   ("10 minutes, side by side").

### Within 10 points: the top fix for each

- **Level 1, immediate value (85, gap 10):** depth per stop without losing the trace. Add an optional
  `detail` grid of two or three sourced figures, like the baseline's recipe tile, and ask for a tip on every
  stop where staff act. Then wait for the blind verdict on run 3. If it is still "the plain page is more
  striking", the next change is the per-stop background tint and a running measure bar.
- **Level 3, engineering utility (86):** add a Playwright layout test, skipped when Playwright is missing, that
  fails when the frame passes the card at 900, 1024, 1280 and 1440 px. Make the drafter's fallback wrong
  answers come from common mix-ups or other units rather than ×0.5 and ×2, and phrase the ask from the stop's
  name ("How long does check-in take?").
- **Level 3, integration flexibility (83):** document `check()` and `build()` with a three-line example in
  guide 3, and document the stage's CSS variables and a scene hook.
- **Differentiation (87):** give Level 1 a compact copy of the stage's tested player script, so that Level 1
  and Level 2 pages differ by who drives them, not by how reliable the run was.
