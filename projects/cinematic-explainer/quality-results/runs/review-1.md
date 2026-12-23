# Review round 1: an independent reviewer

Made on 23 December 2026 by a fresh AI session that did not build the project. Unedited. The fixes it led to are listed in [the evidence page](../README.md).

---

# Review 1: Cinematic Explainer against the level standard

Independent reviewer: an AI session that did not build the project. 23 December 2026. Standard:
`projects/agentic-process/base/LEVELS.md` (the rubric, and "Acceptance, for every tool"). No file in
the repository was changed. My own captures and test files are in
`/tmp/claude-0/-home-claude-practical-ai/09af3dcc-b91e-5164-8d80-a3ed4fe5b969/scratchpad/rev1/`.

## What I did

- Read LEVELS.md, the README, AGENTS.md, `_build/site.json`, the three guides, `base/INSTANT.md`,
  `base/ASSISTANT.md`, the skill, the journey format, the scripts and the stage.
- Ran `check_project.py` (passes: "layout ok"), `check_links.py` (fails: 5 broken links in this
  project), `test_journey.py` (25 tests, OK) and the checker on the worked example (ok, 12 stops,
  31 figures, 31 sourced, 0 open).
- Opened all six result pages (worked example, L1 run 1, L1 run 2, L2 T1, L2 T5, L3 page) in
  Chromium at 1440 px, at 390 px and with reduced motion: stepped with the keys, opened the facts
  panel, followed deep links, logged outside requests and script errors. None had a script error or
  an outside request. None overflowed at 390 px. Camera move confirmed on the example (old layer
  blurs and fades while the new one enters); with reduced motion the button reads "Start (no
  motion)", nothing autoplays and the caption is shown whole.
- Checked 8 quotes from L1 run 2 against the live pages (Sustainable Harvest: 5 of 5; Wikipedia
  "Coffee production": 3 of 3, including "published figures run from about twelve hours to
  thirty-six" and "Pickers rotate among the trees every eight to ten days"). All were word for word.
- Re-ran the L3 agent's eight break files against the current checker: the four fixes hold
  (c-calc-extra, d-unit-constant, e-outside-css, f-picture-text, h-hide-draft now fail; a and g
  still fail). b-words still passes, as documented.
- Tried four breaks of my own against the current checker and builder (all in `rev1/`):
  1. `adv-text.json`: title "12 steps, 1 day", question "Why do 97% of bikes come back within 3
     days?", closing "We fixed 4,000 bikes last year." **Passes and builds.** The closing is typed out
     on the last stop. Title, question, closing and `axis.label` are never scanned for numbers.
  2. `adv-accent.json`: `theme.accent` = `url(https://example.invalid/leak.png)`. **Passes and
     builds;** the builder prints "no outside requests", and in Chromium the page requests
     `https://example.invalid/leak.png` twice. The accent goes straight into a CSS custom property.
  3. `adv-yard.json`: a log axis with a `yardstick` and stop values that no fact gives. **Passes
     with "0 figures on screen"**, yet the page shows computed ratios ("... times smaller than you")
     from those unsourced values.
  4. `adv-label.json`: `axis.label` "Step 1 of 99". Passes.

## Scores

| Criterion | Target | Score | Evidence |
| --- | --- | --- | --- |
| Level 1: immediate value | 95 | **80** | Two fresh runs on different inputs both gave a working, good-looking page: café notes (11 stops, 57 of 57 figures backed, with an honest list of what is inferred) and a web-sourced topic (15 stops, 82 of 82, 12 sources named, 8 of 8 spot-checked quotes exact). The facts panel is the real value. But the look is no more striking than the plain-chatbot baseline (`blind/Y.html`: a scrolling page with chapters and a live stats bar). The wow is matched there; what is better here is that the sources can be checked. Weak points: the in-page check is graded by the same model that wrote the facts. It tests only that a fact's `says` holds the digit, never that the quote does. L2 T1's page reported "25 backed" while the strict checker found a quote that did not hold its number. L1 run 2 shows "1 facts behind this stop", and its headline "12–36 hours" sits over the beaker. On a phone, L1 run 1's card falls below the fold. No reviewer verdict is recorded, and `demos` is empty |
| Level 1: zero configuration | 100 | **85** | One message, no account, no install, plus a paste-it fallback in the guide. But the prompt's raw GitHub address points at a project that is still untracked, so it returns 404 today. `scratchpad/INSTANT.txt` suggests both runs got the file's text, not the link, so the actual one-message prompt, link and all, has not been run. Not yet tried in ChatGPT or Gemini, though the README names them |
| Level 2: practical business value | 90 | **68** | The commands are the right recurring jobs, and the simulated replies are careful. In T3 the assistant quoted the new 15 minutes but warned that the handbook still says 10. In T5 the $60 shows "Not yet checked" on the card, the chip and the footer (captured in `rev1/t5-cost.png`). But T2 (fact check) and T4 (brand from memory) were never run. T6's journey file failed the checker with 4 errors. SKILL.md was changed after that, but T6 was not run again. "I haven't opened the page myself" (T1): nobody looked at the page inside an assistant |
| Level 2: personal assistant usability | 90 | **62** | `ASSISTANT.md` is short (2.6 KB) and fits an instruction box; the command table is plain words. But it relies on uploading `INSTANT.md` and `SKILL.md` too. SKILL.md links to `journey-format.md` and `../../base/INSTANT.md`, which are not uploaded, so they break (T6: "journey-format.md isn't in this project's files"). No platform was tested. `site.json` marks all six "not tested", while `guides/2-business.md` says Claude was "simulated": the standard wants Claude marked `simulated` in site.json |
| Level 3: engineering utility | 90 | **78** | Strong core. The checker is deterministic, has `--json` and exits 1 on failure. 25 tests pass. The builder refuses a failing or open journey unless `--draft`. The L3 agent's contract check passed 34 of 34, and the four gaps it found are fixed (I re-ran them). Remaining holes I reproduced: numbers in title, question, closing and axis label are unchecked; `theme.accent` can make an outside request while the builder prints "no outside requests"; yardstick ratios come from unsourced `value`s; the built page's tally counts facts ("24 facts, 24 quoted"), not figures (the verdict's "31 figures"), so page and verdict disagree; and the fact button is 37 px high on a phone, under the 44 px the stage spec sets |
| Level 3: integration flexibility | 90 | **78** | Standard library only, a plugin manifest and a marketplace entry, `check()` and `build()` importable, the stage swappable, and a clear pipeline in the guide. Limits: hand-rolled argument parsing in the builder, `url` sources never verified (stated), only Python 3.13 run while 3.9 is claimed, the journey JSON has no machine-readable schema, and the gate needs a separate `open_checks == 0` rule (now said in AGENTS.md) |
| Differentiation between levels | 95 | **80** | Each level does something different. L1 is one page from one message with a self-check. L2 adds memory, edits to one stop, a fact-check command and the journey file handed to L3. L3 is the deterministic gate and builder that the other two lack. But L2's value over L1 is mostly memory and editing, and it uses the same weak in-page check ("check by reading"). The L2 evidence for memory (T4) and the fact check (T2) is missing, so its separate value is claimed, not seen |
| Consistency with the tool's purpose | 95 | **72** | Every level serves the one job: an explainer whose figures carry their source. Rules hold throughout: invented examples say so, and nothing is published. But the project's own claims don't match its files. The README hero is the template placeholder, whose alt text describes a picture that does not exist. `example.webp` and `quality-results/runs/` are missing (`check_links.py` fails). `quality-results/README.md` is still the template ("Quality results: Tool name", all blank). `site.json` says every level is "not yet tested", while the README status and the guides describe runs. "20 tests" appears in site.json, SKILL.md and guide 3, but 25 exist. `base/examples/example.md` is a leftover template with a broken link. The page tally counts facts but the verdict counts figures |

Average: 75 against targets of 90 to 100. No criterion meets its target.

## Does each level deliver distinct, demonstrable value that someone has seen?

- **Level 1: yes, partly.** Two fresh AI runs produced pages I opened and used, and the second
  one's quotes are real (8 of 8 checked live). No person has seen them, no review verdict is
  recorded in the project, and the exact one-message prompt with its link has not been run.
- **Level 2: not yet.** Three of six test scripts were simulated outside any platform, and their
  replies show the right judgement. The one script that tests the hand-off to Level 3 (T6) failed
  and was not re-run, and memory (T4) and the fact check (T2) were never tried.
- **Level 3: yes.** A fresh coding agent loaded the skill and built a page from its own invented
  material. It broke the gate in four ways; those are fixed and the fixes hold. I found four more
  holes (above), so "every figure is traced" is not yet airtight.

## The three changes that would raise the lowest scores most

1. **Run Level 2 for real, after fixing its setup (raises L2 usability 62 and L2 value 68).**
   In a live Claude Project, set it up exactly as `guides/2-business.md` says. Add
   `journey-format.md` to the setup files, or make SKILL.md self-contained with no relative links,
   since a Project flattens files. Run all six scripts, T1 to T6, in order. Run `check_journey.py`
   on the T6 file and record its verdict. Record pass or fail per script in `quality-results/`,
   mark Claude `simulated` or `tested` in `site.json` to match, and run at least T1 and T5 in one
   more platform (ChatGPT).
2. **Make the project's record match its files (raises consistency 72, and L1 value and L1
   configuration).** Add the raw runs under `quality-results/runs/`: L1 runs 1 and 2, the L2
   replies, the L3 report and this review. Fill `quality-results/README.md` and every `evidence`
   block in `site.json`, add `demos` with before and after pictures, and replace the placeholder
   `hero.svg`. Add `example.webp` or remove its reference. Delete `base/examples/example.md`, change
   "20 tests" to 25, and get `check_links.py` to pass. Once merged, run the README's prompt word for
   word, with the live raw link, in a fresh chat.
3. **Close the remaining holes in the check, at both ends (raises L3 utility and L1 value).**
   - In the checker, scan `title`, `question`, `closing` and `axis.label` for figures (J4). Accept
     `theme.accent` only as a hex colour. When a yardstick is shown, require each stop's `value` to
     appear in one of its facts. Count figures in the stage's footer tally, so the page and the
     verdict agree. Fix the fact button's height on a phone.
   - In `base/INSTANT.md`'s `checkStops`, also require every backed number to appear in its fact's
     `quote`, or to be the result of a `calc`. Today a model can back "$60" with any quote at all,
     and L2 T1 shows it passing in the page while failing the strict checker.
