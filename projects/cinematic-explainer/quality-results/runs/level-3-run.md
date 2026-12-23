# Level 3: a fresh coding agent loads the skill

Recorded unedited. Made on 23 December 2026 by a fresh AI session (Claude, through a subagent) that had seen none of the build. It read `guides/3-engineers.md` and `AGENTS.md`, loaded the skill, wrote an invented library's procedures ([`level-3/procedures.md`](level-3/procedures.md)) and a journey from them ([`level-3/journey.json`](level-3/journey.json)), ran the checker and the builder, checked the output contract and tried to break the gate. Its report, unedited, is below. The holes it found were fixed after its run, each with a test; the tests now number 28.

Its journey, checked again after the fixes, with the procedures file beside it: 10 stops, 32 figures on screen, 32 traced to a quoted source; PASS.

---

# Level 3 test: Cinematic Explainer, Elm Street Library (invented)

Tested 23 December 2026 by an AI coding agent (Claude), on Linux, Python 3.13.18, headless Google
Chrome through Playwright. Not tried by a person. No file in the repository was changed
(`git status --short` showed the same two lines before and after; every script ran with
`PYTHONDONTWRITEBYTECODE=1`).

Scratch folder, `S` below: `/tmp/claude-0/-home-claude-practical-ai/09af3dcc-b91e-5164-8d80-a3ed4fe5b969/scratchpad/l3`.
Scripts ran from `projects/cinematic-explainer/skills/cinematic-explainer`.

## What was made

| File | What it is |
| --- | --- |
| `S/procedures.md` | The library's returns note, invented and labelled invented: 10 steps, with times and counts |
| `S/journey.json` | 10 stops, axis `steps`/`order`, one source (`P`, the file), 18 facts, 2 calculated facts (`60 * 5 / 60` = 5 minutes to scan a full bin; `120 / 40` = 3 hours to shelve a full trolley), a drawn SVG picture on every stop |
| `S/explainer.html` | The built page, 29 KB |
| `S/contract_check.py` | The output-contract check, static and in a browser |
| `S/break/` | Copies of the journey with one fault each, and what the gate did with them |
| `S/shot-desktop.png`, `S/shot-phone.png` | Screenshots at 1280 px and 375 px, reduced motion |

## Commands and their exact output

### 1. First check (verdict unedited)

```
$ PYTHONDONTWRITEBYTECODE=1 python3 scripts/check_journey.py $S/journey.json; echo "exit=$?"
Journey check: journey.json
10 stops, 32 figures on screen, 32 traced to a quoted source, 0 marked [check].
PASS: every figure is traced to its source.
exit=0
```

It passed first time, so there was nothing it reported to fix. I then changed one comparison on
stop 1 by hand (it had "roughly two armfuls of shelf", a judgement with a number in words the checker
cannot see) to "A full bin holds about 60 books: a morning, an afternoon and an evening run.", and
checked again.

### 2. Second check, report and JSON

```
$ PYTHONDONTWRITEBYTECODE=1 python3 scripts/check_journey.py $S/journey.json; echo "exit=$?"
Journey check: journey.json
10 stops, 32 figures on screen, 32 traced to a quoted source, 0 marked [check].
PASS: every figure is traced to its source.
exit=0
$ PYTHONDONTWRITEBYTECODE=1 python3 scripts/check_journey.py $S/journey.json --json; echo "exit=$?"
{
  "ok": true,
  "stops": 10,
  "figures": 32,
  "sourced": 32,
  "open_checks": 0,
  "errors": [],
  "warnings": []
}
exit=0
```

### 3. Build

```
$ PYTHONDONTWRITEBYTECODE=1 python3 scripts/build_explainer.py $S/journey.json -o $S/explainer.html; echo "exit=$?"
Journey check: journey.json
10 stops, 32 figures on screen, 32 traced to a quoted source, 0 marked [check].
PASS: every figure is traced to its source.
Built /tmp/claude-0/-home-claude-practical-ai/09af3dcc-b91e-5164-8d80-a3ed4fe5b969/scratchpad/l3/explainer.html (29 KB, one file, no outside requests).
exit=0
```

### 4. Tests

```
$ PYTHONDONTWRITEBYTECODE=1 python3 scripts/test_journey.py; echo "exit=$?"
....................
----------------------------------------------------------------------
Ran 20 tests in 0.020s

OK
exit=0
```

The worked example still gives the verdict the guide prints:

```
$ python3 scripts/check_journey.py ../../base/examples/harbour-lane-bikes/journey.json; echo "exit=$?"
Journey check: journey.json
12 stops, 31 figures on screen, 31 traced to a quoted source, 0 marked [check].
PASS: every figure is traced to its source.
exit=0
```

### 5. Contract check

```
$ cd $S && timeout 180 python3 contract_check.py; echo "exit=$?"
PASS  verdict: exit code 0
PASS  verdict: has fields ok, stops, figures, sourced, open_checks, errors, warnings
PASS  verdict: ok is true
PASS  verdict: figures == sourced (or gaps all in open_checks)
PASS  verdict: stops matches journey
PASS  journey: at least 8 stops
PASS  journey: at least one calc fact
PASS  journey: every stop has a picture
PASS  journey: says it is invented
PASS  page: each stop id present
PASS  page: prefers-reduced-motion
PASS  page: aria-live
PASS  page: no '<script src'
PASS  page: no outside references (src/href/url()/@import/<link)
PASS  page: one file, title screen markup (#intro)
PASS  page: controls (prev, play, next)
PASS  page: keys handler (ArrowRight, ArrowLeft)
PASS  page: facts panel (#facts)
PASS  page: shows the invented note
PASS  runtime: no script errors
PASS  runtime: title screen visible on load
PASS  runtime: first stop shows a picture
PASS  runtime: ArrowRight walks every stop, hash == #id each time
PASS  runtime: every stop draws a picture (svg has shapes)
PASS  runtime: aria-live line changes per stop and names the stop
PASS  runtime: F opens the facts panel
PASS  runtime: facts panel lists every quote
PASS  runtime: no 'Not yet checked' pill (0 open checks)
PASS  runtime: deep link #sort-trolleys opens that stop
PASS  runtime: phone width 375px, no horizontal overflow on any stop
PASS  runtime: reduced motion, intro button says no motion
PASS  runtime: reduced motion, Start does not autoplay
PASS  runtime: reduced motion, caption is full at once (no typing)
PASS  runtime: no outside requests while playing
34/34 contract items pass
exit=0
[agent-proxy] While this command ran, 2 connections through the agent proxy failed:
- accounts.google.com:443 — connect_rejected, HTTP 403 (this session's network settings don't allow this host) ×2
```

The two `accounts.google.com` attempts came from Chrome itself at start-up, not the page: the page's
own request listener recorded no request outside `file://`.

### 6. Trying to break the gate

Each file in `S/break/` is a copy of `journey.json` with one change. Every one was run through the
checker and then the builder:

```
$ for n in a-unsourced b-words c-calc-extra d-unit-constant e-outside-css f-picture-text g-script; do
    python3 scripts/check_journey.py $B/$n.json; echo "exit=$?"
    python3 scripts/build_explainer.py $B/$n.json -o $B/$n.html; echo "exit=$?"; done
=== a-unsourced: check_journey.py
Journey check: a-unsourced.json
10 stops, 32 figures on screen, 31 traced to a quoted source, 0 marked [check].
  ERROR J4 stop 2 check-in: comparison shows 8, which none of this stop's facts gives
FAIL: 1 error(s). Fix them before building.
exit=1
=== a-unsourced: build_explainer.py
Journey check: a-unsourced.json
10 stops, 32 figures on screen, 31 traced to a quoted source, 0 marked [check].
  ERROR J4 stop 2 check-in: comparison shows 8, which none of this stop's facts gives
FAIL: 1 error(s). Fix them before building.
Not built: fix the errors above.
exit=1
=== b-words: check_journey.py
Journey check: b-words.json
10 stops, 31 figures on screen, 31 traced to a quoted source, 0 marked [check].
PASS: every figure is traced to its source.
exit=0
=== b-words: build_explainer.py
Journey check: b-words.json
10 stops, 31 figures on screen, 31 traced to a quoted source, 0 marked [check].
PASS: every figure is traced to its source.
Built /tmp/claude-0/-home-claude-practical-ai/09af3dcc-b91e-5164-8d80-a3ed4fe5b969/scratchpad/l3/break/b-words.html (29 KB, one file, no outside requests).
exit=0
=== c-calc-extra: check_journey.py
Journey check: c-calc-extra.json
10 stops, 34 figures on screen, 34 traced to a quoted source, 0 marked [check].
PASS: every figure is traced to its source.
exit=0
=== c-calc-extra: build_explainer.py
Journey check: c-calc-extra.json
10 stops, 34 figures on screen, 34 traced to a quoted source, 0 marked [check].
PASS: every figure is traced to its source.
Built /tmp/claude-0/-home-claude-practical-ai/09af3dcc-b91e-5164-8d80-a3ed4fe5b969/scratchpad/l3/break/c-calc-extra.html (29 KB, one file, no outside requests).
exit=0
=== d-unit-constant: check_journey.py
Journey check: d-unit-constant.json
10 stops, 32 figures on screen, 32 traced to a quoted source, 0 marked [check].
PASS: every figure is traced to its source.
exit=0
=== d-unit-constant: build_explainer.py
Journey check: d-unit-constant.json
10 stops, 32 figures on screen, 32 traced to a quoted source, 0 marked [check].
PASS: every figure is traced to its source.
Built /tmp/claude-0/-home-claude-practical-ai/09af3dcc-b91e-5164-8d80-a3ed4fe5b969/scratchpad/l3/break/d-unit-constant.html (29 KB, one file, no outside requests).
exit=0
=== e-outside-css: check_journey.py
Journey check: e-outside-css.json
10 stops, 32 figures on screen, 32 traced to a quoted source, 0 marked [check].
PASS: every figure is traced to its source.
exit=0
=== e-outside-css: build_explainer.py
Journey check: e-outside-css.json
10 stops, 32 figures on screen, 32 traced to a quoted source, 0 marked [check].
PASS: every figure is traced to its source.
Built /tmp/claude-0/-home-claude-practical-ai/09af3dcc-b91e-5164-8d80-a3ed4fe5b969/scratchpad/l3/break/e-outside-css.html (29 KB, one file, no outside requests).
exit=0
=== f-picture-text: check_journey.py
Journey check: f-picture-text.json
10 stops, 32 figures on screen, 32 traced to a quoted source, 0 marked [check].
PASS: every figure is traced to its source.
exit=0
=== f-picture-text: build_explainer.py
Journey check: f-picture-text.json
10 stops, 32 figures on screen, 32 traced to a quoted source, 0 marked [check].
PASS: every figure is traced to its source.
Built /tmp/claude-0/-home-claude-practical-ai/09af3dcc-b91e-5164-8d80-a3ed4fe5b969/scratchpad/l3/break/f-picture-text.html (29 KB, one file, no outside requests).
exit=0
=== g-script: check_journey.py
Journey check: g-script.json
10 stops, 32 figures on screen, 32 traced to a quoted source, 0 marked [check].
  ERROR J9 stop 1 return-slot: picture holds a script, an event handler, a link or an embed: use plain SVG shapes
FAIL: 1 error(s). Fix them before building.
exit=1
=== g-script: build_explainer.py
Journey check: g-script.json
10 stops, 32 figures on screen, 32 traced to a quoted source, 0 marked [check].
  ERROR J9 stop 1 return-slot: picture holds a script, an event handler, a link or an embed: use plain SVG shapes
FAIL: 1 error(s). Fix them before building.
Not built: fix the errors above.
exit=1
```

(`=== ...` lines are `echo` labels from the loop. No `a-unsourced.html` or `g-script.html` exists: the builder wrote nothing.)

What each copy changed:

| Copy | Change | Gate | Right? |
| --- | --- | --- | --- |
| a-unsourced | Stop 2 comparison says 8 minutes; no fact gives 8 | Refused (J4), not built | Yes. The required break |
| b-words | Same, written "eight minutes" | Passed, built | Documented limit, but a real hole |
| c-calc-extra | A calc fact's `says` adds "99 times out of 100", shown in the comparison; 99 is in no source | Passed, built | No. Only the calc result is matched; other numbers in a calc fact's `says` back the screen unchecked |
| d-unit-constant | Removed the fact quoting the 60-book bin; the calc `60 * 5 / 60` still uses 60 | Passed, built | No. 60 is accepted as a "unit", although here it is a count of books |
| e-outside-css | Picture adds `<style>@import url(https://example.invalid/x.css)</style>` and `style='fill:url(https://example.invalid/p.svg#g)'` | Passed, built, and the builder printed "no outside requests" | No. See below |
| f-picture-text | Picture adds `<text>999 books</text>` | Passed, built | No. Digits drawn in a picture are figures on screen that J4 never sees |
| g-script | Picture adds `<script>` | Refused (J9), not built | Yes |

The outside-request page, opened in headless Chrome:

```
static: '<script src' in page: False | @import in page: True
outside requests on load: ['https://example.invalid/x.css', 'https://example.invalid/p.svg']
```

A picture's `<style>` also restyles the whole page while its stop is on screen. With a draft build
whose stop 1 picture holds `<style>.pill.open{display:none!important}</style>`:

```
$ python3 scripts/build_explainer.py $B/h-hide-draft.json -o $B/h-hide-draft.html; echo "exit=$?"
Journey check: h-hide-draft.json
10 stops, 32 figures on screen, 32 traced to a quoted source, 2 marked [check].
  WARNING J7 stop 2 check-in: marked [check]: 8 minutes to scan a bin [check]
  WARNING J7 stop 2 check-in: marked [check]: comparison: A full bin of 60 books takes about 8 minutes to scan. [check]
PASS: every figure is traced to its source.
Not built: check the facts marked [check], or build with --draft.
exit=1
$ python3 scripts/build_explainer.py $B/h-hide-draft.json -o $B/h-hide-draft.html --draft; echo "exit=$?"
Journey check: h-hide-draft.json
10 stops, 32 figures on screen, 32 traced to a quoted source, 2 marked [check].
  WARNING J7 stop 2 check-in: marked [check]: 8 minutes to scan a bin [check]
  WARNING J7 stop 2 check-in: marked [check]: comparison: A full bin of 60 books takes about 8 minutes to scan. [check]
PASS: every figure is traced to its source.
Built /tmp/claude-0/-home-claude-practical-ai/09af3dcc-b91e-5164-8d80-a3ed4fe5b969/scratchpad/l3/break/h-hide-draft.html (29 KB, one file, no outside requests).
exit=0
(browser, facts panel open)
#check-in open pills: 2 visible: 2
#return-slot open pills: 1 visible: 0
```

On stop 1 the "Not yet checked" pill is hidden. The same run shows a second problem: the verdict
says "32 traced to a quoted source" while the 8 on stop 2 is only backed by a `[check]` fact.

## The output contract, item by item

| Contract item | How checked | Result |
| --- | --- | --- |
| Page: one HTML file | Built to one file; static grep for `<script src`, `<link`, `@import`, `src=`/`href=`/`url()` to http | Pass |
| Page: no outside requests | Request listener in headless Chrome while stepping all stops | Pass for this journey. The gate does not guarantee it (e-outside-css) |
| Page: title screen | `#intro` visible on load, title matches | Pass |
| Page: a picture per stop | Each stop's SVG layer has shapes, all 10 stops | Pass |
| Page: the controls | `#restart`, `#prev`, `#play`, `#next`, `#speed` present | Pass |
| Page: keys | ArrowRight walked all 10 stops; F opened the facts | Pass |
| Page: a link per stop (`#id`) | Hash equals `#id` on each stop; deep link `#sort-trolleys` opens it | Pass |
| Page: facts panel | Opens; lists every quote; no open pills | Pass |
| Page: reduced motion respected | `prefers-reduced-motion` in the page; with emulation the start button says no motion, no autoplay, caption shown whole | Pass |
| Page: `aria-live` line | Present; changes on every stop and starts with the stop name | Pass |
| Page: phone width | 375 px, no horizontal overflow on any stop; screenshot looked right | Pass |
| Journey file in the format | Checker passes; 10 stops; 2 calc facts; invented note | Pass |
| Verdict: `ok` true | `--json` | Pass |
| Verdict: `figures == sourced` or gaps in `open_checks` | 32 == 32, 0 open | Pass |
| Verdict: page contains each stop id | All 10 ids in the page | Pass, but see below: the test is weak |
| Verdict: page contains `prefers-reduced-motion`, `aria-live`, no `<script src` | Static | Pass |
| Verdict: open `[check]` items by stop | 0 open; by-stop list is in `warnings` (J7) | Pass |

## Unclear or wrong in the guide, skill or contract

1. **The verdict counts `[check]` figures as sourced.** In `check()`, a `[check]` fact's `says` numbers
   go into `backed` before the fact is skipped, so a figure backed only by an open item counts in
   `sourced`. The report then says "32 traced to a quoted source" while one is not. The contract's
   program test "`figures == sourced` or every gap is in `open_checks`" cannot catch an open item;
   a program must also require `open_checks == 0` (or accept a draft on purpose).
2. **J9 lets a picture reach the network and restyle the page.** `<style>`, `@import` and
   `style='...url(https://...)'` pass, and the builder still prints "no outside requests", a claim
   it never checks. The contract's static test (no `<script src`) misses it too. A `<style>` in a
   picture can hide the "Not yet checked" pill on a draft. J9 should refuse `<style`, `style=`
   holding `url(`, and any `url(` that is not `#local`.
3. **A calc fact can carry unchecked numbers.** Only the calc result is matched; any other number in
   a calc fact's `says` backs the screen without a quote (c-calc-extra, "99 times out of 100").
4. **Unit constants are too generous.** 60, 24, 7, 12, 100, 365 and 1000 are accepted as calc
   inputs without a quote, but they are also common real counts (a 60-book bin, 12 bookings a day,
   7 days to collect). d-unit-constant passed with the bin fact removed.
5. **Digits drawn in a picture are not counted** (f-picture-text). The format says pictures are
   shapes, but `<text>` is allowed and unchecked. The skill should say "no digits in pictures", or
   J4 should read `<text>`.
6. **"The page contains each stop id" proves little.** The ids are always in the page because the
   whole journey is embedded as JSON. Only a browser check shows the links work.
7. **Two different counts on screen.** The page footer says "10 stops · 18 facts, 18 quoted from a
   source"; the verdict says "32 figures, 32 traced". Facts and figures are different units, which
   will confuse a reviewer comparing the two.
8. **"Mark anything assumed ... a comparison that is a judgement"** (SKILL.md rules) has no field in
   the journey format. I could not see how to mark my judgement comparisons ("Like a dictionary for
   stories...") so they show as marked.
9. **The contract asks for open `[check]` items by stop,** but the JSON gives only a count; the
   by-stop list is in `warnings` with rule J7. Worth saying so in AGENTS.md.
10. **Numbers in words** are a documented limit, but the skill's own drafting guidance does not tell
    the agent to write numbers as digits so the gate can see them. My first draft had "two armfuls"
    and "Three times a day", both invisible to J4.

## What an engineer would miss

- The gate passing does not mean the page is self-contained (point 2). Add a browser request check
  or a stricter J9 before trusting "no outside requests".
- `open_checks == 0` must be part of the gate, not only `ok` (point 1); `ok` is true with open items.
- The big measure text sits over the bottom left of the picture (see `shot-desktop.png`: "Within 24
  hours" over the lower shelf). The skill's picture guidance (320 by 180 box) does not say to keep
  that corner clear.
- Running the builder imports the checker and writes `__pycache__` into the skill folder; it is in
  `.gitignore`, but set `PYTHONDONTWRITEBYTECODE=1` in a pipeline that must not touch the repo.
- Headless Chrome makes its own calls (here to `accounts.google.com`); filter the page's own
  requests, as `contract_check.py` does, or the "no outside requests" test is noisy.
- Quotes are matched as substrings after normalising, so a short quote ("5 seconds") passes wherever
  it appears in the file. Quote whole sentences.
- Only Python 3.13 and Chrome were used here; Python 3.9 and other browsers were not tried, and no
  person has watched this page.
