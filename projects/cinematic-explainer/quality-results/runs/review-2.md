# Review round 2: an independent reviewer

Made on 23 December 2026 by a fresh AI session that did not build the project and had not seen round 1 being fixed. Unedited. The last AI review round for this milestone; what was fixed after it is on [the evidence page](../README.md).

---

# Review round 2: Cinematic Explainer against the level standard

Independent reviewer: an AI session that did not build the project. 23 December 2026. Standard:
`projects/agentic-process/base/LEVELS.md` ("Acceptance, for every tool" and "The rubric"). This is
the second and last AI review for this milestone. No file in the repository was changed. My test
files, pages and captures are in
`/tmp/claude-0/-home-claude-practical-ai/09af3dcc-b91e-5164-8d80-a3ed4fe5b969/scratchpad/rev2/`.

## What I did

- Read LEVELS.md, the README, AGENTS.md, `_build/site.json`, the three guides, `base/INSTANT.md`,
  `base/ASSISTANT.md`, the skill, the journey format, the schema, both scripts, the stage, the
  evidence page and every record in `quality-results/runs/` (including round 1's review).
- `python3 skills/cinematic-explainer/scripts/test_journey.py`: **28 tests, OK** (Python 3.13). Also
  OK on 3.11 and 3.12. All three scripts parse under the Python 3.9 grammar; 3.9 itself was not run.
- Checker on the worked example: **PASS, 12 stops, 31 figures, 31 sourced, 0 open.** Rebuilding the
  example gives a file byte-for-byte identical to the committed `explainer.html`.
- Checker on `quality-results/runs/level-2-journey.json`, copied to `rev2/l2/` with the handbook
  beside it: **`ok: false`, 13 stops, 34 figures, 31 sourced, 1 open, one error: J5 "Check-in takes
  15 minutes." not found in handbook.md.** This is the result the evidence page records. When I
  changed the handbook copy to say 15 minutes, the journey passed with one J7 warning. The builder
  then refused it without `--draft` and built it with `--draft`. Without the handbook beside it,
  the checker fails with "file not found", as it should.
- Checker on the Level 3 agent's journey, with its procedures beside it: PASS, 10 stops, 32 of 32.
- I re-ran round 1's four break files and the Level 3 agent's eight. All are now refused except
  `b-words`, a documented limit. **The round 1 fixes hold.**
- Strict check of Level 1 run 1's own data: I took the `STOPS` array out of `level-1-run-1.html` and
  converted it to the journey format, with the café notes as a file source. Then I ran
  `check_journey.py`. Result: **55 figures, 55 traced, and every calculation's inputs quoted and its
  result correct**. There were 4 J5 errors, all of one kind: a fact joins two exact quotes with " / "
  ("Doors open at 7:00. / Pastry delivery arrives at 6:40."). Each part is word for word. The joined
  string is not. Nothing was invented.
- Chromium (Playwright) on `base/examples/harbour-lane-bikes/explainer.html` and
  `quality-results/runs/level-1-run-1.html`, each at 1280 px, at 390 px, and both again with reduced
  motion. I stepped through every stop with the keys, opened the facts with F, followed a deep link,
  and logged errors and outside requests. Captures are in `rev2/shots/`.
- `check_project.py`: **"cinematic-explainer: layout ok".** `check_links.py .`: **693 Markdown
  files, 0 broken links.** I also ran `build_index.py --check`, which **fails**: "Add these to ORDER in
  build_index.py, or remove them: cinematic-explainer".

### Browser results

| | Worked example (builder's stage) | Level 1 run 1 (model-made page) |
| --- | --- | --- |
| Script errors, outside requests | None, none | None, none |
| 390 px sideways overflow, any stop | None | None |
| Tally | "12 stops · 31 figures on screen, 31 backed by a quoted fact" (now matches the checker) | "55 figures on screen, 55 backed by a quoted fact" |
| Every stop's link | 12 of 12 update the address; `#inspection` opens on that stop | 11 of 11; `#milk-fridge` opens on that stop |
| Reduced motion | Intro reads "Start (no motion)"; no autoplay after 9 s; caption whole at once | No autoplay after 9 s; caption whole |
| Buttons under 44 px on a phone | None (the facts button is now 44 px) | "See every fact": 36 px |
| Phone, after "Step through it" | Picture and headline figure in view (scroll 0 to 29 px) | **Page jumps to 479 px down: the picture and headline figure are off screen** on every stop until the reader scrolls back up (`shots/tap-level-1-run-1.html.png`, `l1r1-phone-stop2.png`) |

### Two ways (and more) to get an unsourced number past the checker

Every file is in `rev2/adv/`, made by `rev2/bin/make_adv.py` from the worked example. Each passed
`check_journey.py` with `ok: true` and was built by `build_explainer.py`. I opened each page in
Chromium and confirmed the number is on screen.

| File | What I did | Checker | On the page |
| --- | --- | --- | --- |
| `a-unit-calc` | Plain line "We have looked after 7,000 riders", fact `calc: "7 * 1000"` quoting "We take up to 12 bookings a day." | PASS, 32 of 32 | "7,000 riders", tally "32 backed by a quoted fact", pill "quoted" |
| `a2-unit-power` | "Trusted by 1,000,000,000 riders worldwide", `calc: "1000 * 1000 * 1000"` | PASS | Shown, backed |
| `b-magnitude` | Check-in measure "10 million bikes checked in", comparison "Faster than 10% of shops", backed by "Check-in takes 10 minutes." | PASS | Both shown, pill "quoted" |
| `c-footer` | `invented`: "Trusted by 4,000 riders since 2019. 97% would recommend us." | PASS, 31 of 31 | In the footer on every stop |
| `d-source-title` | Source title "Service handbook, rated 98% accurate by 3,500 customers" | PASS | In the facts panel beside every quote |
| `e-url-invented` | A `url` source (example.invalid) with an invented quote "97% of bikes come back within 3 days." | PASS | Shown as backed (a documented limit, but the README's "a fixed rule checks that" hides it) |
| `f-fractions` | "Over ¾ of bikes fail point ⑦ of the checklist." | PASS, 30 of 30 | Shown; neither character counts as a figure |
| `h-yardstick-name` | `yardstick.name` "The 3,000 bikes we fixed last year" | PASS | "About the same as the 3,000 bikes we fixed last year" in the comparison |
| `i-svg-title` | `<title>Over 4,000 tags issued</title>` in a picture | PASS | In the SVG (a hover tooltip where the SVG is not `aria-hidden`) |
| `g-js-url` | Source `url`: `javascript:alert(document.domain)` | PASS; the schema also accepts it (`format: uri`) | **A live link in the facts panel. Clicking it ran the script (a dialog opened).** The builder still prints "no outside requests" |

The first two are the important ones. `UNIT_CONSTANTS` lets a calculation made only of 60, 24, 7,
12, 365, 100 and 1000 back any product of them, with no quoted input at all. The digit-only match
ignores units and scale: "10 minutes" backs "10 million" and "10%". The third group are fields the
page shows but the checker never scans: `invented`, source titles, `yardstick.name` and SVG
`<title>`. The last is a security hole in a page the project calls safe to share. The journey
author is not the only one who could exploit it: a drafting agent fed hostile material could too.

## Scores

| Criterion | Target | Round 1 | Round 2 | Evidence |
| --- | --- | --- | --- | --- |
| Level 1: immediate value | 95 | 80 | **82** | Run 1 was redone under the stricter in-page check. I re-checked its data with the strict checker: all 55 figures trace and every calculation is right, so the facts panel is honest. The café page looks warm and composed at 1280 px. The blind verdict is still only "X, slightly": the plain chatbot's page was "more striking and teaches better". The wow is matched, not beaten. On a phone, run 1 jumps past its own picture when you press "Step through it", so the reader sees a card with no film. Its facts button is 36 px. The README's "You get" picture, and `demos.after` in site.json, are the builder's worked example, not a Level 1 output. `demos.before` is a Markdown file, not a picture |
| Level 1: zero configuration | 100 | 85 | **85** | Still one message, no account or install, with a paste fallback. The prompt as written (with its raw link) has never worked end to end: the one run that had to fetch it was refused, and the link cannot resolve until merge. Not tried in ChatGPT or Gemini, though the README names both. Nothing here could be fixed in the files today |
| Level 2: practical business value | 90 | 68 | **74** | All six scripts now ran (simulated). T2 lists 31 figures with quotes and redoes the calculations. T3 changed one stop and warned that the handbook still says 10. T5 shows the $60 as "Not yet checked" and asks for a source. T6's journey is valid, and its one checker error is the right one (I reproduced it, and it clears when the handbook says 15). But all six ran in **one conversation**, while `level-2-tests.md` says "run each script in a new chat". So T4 "brand from memory" shows conversation context, not a kept memory, and the evidence summary overstates it. No live platform has run any script |
| Level 2: personal assistant usability | 90 | 62 | **68** | Claude is now marked `simulated` in site.json, and SKILL.md holds the journey shape itself. Both fixes are visible. Still wrong: `guides/2-business.md` step 2 and site.json `configuration` don't list `journey-format.md`, though `ASSISTANT.md` and the simulated setup include it, so the guide's setup is not the tested setup. `ASSISTANT.md`, pasted into an instruction box, carries relative links (`INSTANT.md`, `../skills/...`) that lead nowhere. A person has to fetch three or four files from GitHub themselves, with no single download. "What would make this better?" is in ASSISTANT.md but not in the command list in site.json or the guide. No platform is tested |
| Level 3: engineering utility | 90 | 78 | **80** | 28 tests pass, the example is reproducible byte for byte, and all twelve earlier breaks are refused. The verdict JSON, exit codes and the `--draft` gate behave as documented. But "a gate that refuses any figure not traced to a quoted source" (site.json) is not yet true. A calculation built only from unit constants backs any number (7,000, a billion). Units and scale are ignored. Four shown fields are never scanned. A `javascript:` source URL becomes a working link. None of these has a test. The stage's own tally ignores picture text, which the checker counts, so the page and the verdict can still disagree |
| Level 3: integration flexibility | 90 | 78 | **82** | Standard library only, with `check()` and `build()` importable. There is now a JSON Schema (it validates every journey here) and `argparse` in the builder, plus a plugin manifest and a marketplace entry. Tests pass on 3.11 to 3.13. Limits: the checker still parses arguments by hand and silently ignores a mistyped flag (`--jsno` prints the report and exits 0). The schema accepts any URI scheme. The project is missing from `llms.txt`, where agents look first: `build_index.py --check` fails. 3.9 is claimed but not run |
| Differentiation between levels | 95 | 80 | **85** | The levels are clearly distinct and now evidenced end to end: L1 is a page from one message; L2 adds edits, a fact check, a brand, and the journey file handed to L3; L3 is the deterministic gate that caught L2's stale quote. That T6 hand-off is a good cross-level demonstration. Weak points: L2's memory is not yet shown apart from L1 (one conversation). Level 1's showcase picture is Level 3's output, which blurs what Level 1 gives |
| Consistency with the tool's purpose | 95 | 72 | **80** | The record now matches the files. The runs are present and unedited, the evidence blocks are filled, and the hero is real and accurate. The test count is 28 everywhere, `check_links` passes, and the leftover template is gone. All of round 1's listed fixes are visible. What remains: the README promises "A number with no source cannot hide" and "a fixed rule checks that before you share it", and the bypasses above contradict both. The project is not in `llms.txt`, the root AGENTS.md routing table or `docs/README.md`, and the repo rule says to run `build_index.py` when adding a project. `journey-format.md`'s rules table lags the code (J3 yardstick facts, J4 title/question/closing/label, J9 accent). The setup lists for Level 2 disagree |

Average: 79.5 (round 1: 75). No criterion meets its target. The largest gains are in consistency
and the Level 2 evidence. The gate is stronger but not airtight.

## Does each level deliver distinct, demonstrable value that someone has seen?

- **Level 1: yes, partly. Seen by AI only.** Two fresh runs on different inputs gave working pages.
  I re-checked one strictly (55 of 55 figures trace). A blind reviewer preferred it, slightly, for
  trust, not for impact. No person has seen it. The one-message prompt with its link has never run,
  and on a phone run 1 opens with its picture scrolled away.
- **Level 2: partly. Simulated, not seen on a platform.** All six scripts ran, and the replies show
  the right judgement. The T6 journey file is a real, checkable hand-off. But it was one conversation
  outside any platform, so kept memory (T4), the thing Level 2 adds over Level 1, is not
  demonstrated. No person or live assistant has run it.
- **Level 3: yes. Seen by AI.** A fresh coding agent used it end to end. The gate, builder and tests
  work and reproduce exactly. But the gate is not yet airtight: I found new ways to pass an
  unsourced number, and an unsafe link.

## Still wrong, and fixable in the files today (most important first)

1. **Close the gate holes, each with a test** (`check_journey.py`, `stage.html`, `journey.schema.json`):
   - A calculation must use at least one number quoted on its stop that is not a unit constant.
     Today `7 * 1000` and `1000 * 1000 * 1000` back invented figures.
   - Accept only `http:` and `https:` source URLs in the checker and the schema. Render a link in
     the stage only for those. Today `javascript:` runs on click.
   - Scan every shown field: `invented`, each source `title`, `yardstick.name`, and SVG
     `<title>`/`<desc>` (or forbid those two in J9).
   - Make the match carry scale. A number followed by %, k, m, bn, thousand, million or billion
     must appear with that suffix in the quote. Count ¼ ½ ¾ and circled digits as figures, or name
     them in the documented limits.
   - Make the stage's tally count picture text as the checker does, and apply the quote rule. Or
     change its comment, which claims "the same rule as check_journey.py J4".
2. **Register the project in the repository.** Add `cinematic-explainer` to `ORDER` in
   `projects/practical-ai-guide/_build/build_index.py` and regenerate `llms.txt` (`--check` fails
   now). Add a row to the root `AGENTS.md` routing table and to `docs/README.md`.
3. **Make Level 2's setup one list everywhere.** Add `journey-format.md` to `guides/2-business.md`
   step 2 and to site.json `configuration`, as `ASSISTANT.md` and the simulated run have it. In
   `ASSISTANT.md`, name the files plainly or with raw addresses, not relative links. Add "What would
   make this better?" to site.json `commands` and the guide, or drop it.
4. **Correct the Level 2 evidence.** Say in site.json `function` and on the evidence page that T1 to
   T6 ran in one conversation, so T4 shows context, not kept memory. Then run T4 (ideally every
   script) in a separate chat, as `level-2-tests.md` requires, and record it.
5. **Tighten `base/INSTANT.md` for Level 1 output:**
   - One passage per quote: a calculation from two places uses two facts. Run 1's "A / B" quotes
     fail the strict checker.
   - On a phone, keep the frame in view when the intro closes and when stepping (focus with
     `preventScroll`). Every button at least 44 px. Run 1 breaks both.
   - Have the in-page `checkStops` require a calculation's inputs to be in a quote on the stop.
     Today Level 1 can back any number with `calc: "7*1000"`.
6. **Bring the docs up to the code.** Update `journey-format.md`'s rules table for J3 (a yardstick
   value needs a fact), J4 (title, question, closing and axis.label hold no figures) and J9 (accent is
   a hex colour). Switch `check_journey.py` to `argparse`, so a mistyped flag is an error.
7. **Fix the Level 1 demo.** `demos.before` should be a picture (a capture of the notes). `demos.after`
   and the README's "You get" picture should come from a recorded Level 1 run, or be captioned as the
   builder's output.
8. **Soften two README claims until item 1 is done:** "A number with no source cannot hide" and "a
   fixed rule checks that before you share it". Level 1's check is the model's own, and Level 3's
   has the gaps above.

## What only a person or a later milestone can solve

- A person tries each level and says whether Level 1's page is worth keeping. The standard gives a
  person the last word on quality.
- After merge, the README prompt is sent word for word, with its live raw link, in a fresh Claude,
  ChatGPT and Gemini chat. This is the only true test of Level 1's zero configuration.
- T1 to T6 in a live Claude Project, then ChatGPT, Gemini, Grok, GrokBot and Muse, each marked
  `tested` with the date and who ran it.
- Impact against a plain chatbot. The blind verdict was "slightly", and the plain page was more
  striking and taught better. Raising that (richer pictures and motion, teaching aids such as a quiz
  or "say it at the bar" lines) is a design milestone, and a person's comparison should judge it.
- Opening `url` sources and checking their quotes (a fetch-and-verify step), and reading numbers
  written as words. Both are documented limits for a later milestone.
- A run on Python 3.9 itself.
- Merging the draft pull request and publishing are the owner's decisions.
