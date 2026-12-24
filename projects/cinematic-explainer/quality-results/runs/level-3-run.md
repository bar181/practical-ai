# Level 3: an engineer agent builds a layers journey and tries to break the new rules

Made on 24 December 2026 by a fresh AI session (Claude, through a subagent) that had seen none of the build. It loaded the skill as `guides/3-engineers.md` says, built an 11-stop layers journey from an invented source (kept in [`level-3/`](level-3/)), checked the page against the output contract in `AGENTS.md`, and made 34 attempts to break J10 and J11.

**What was done with its findings, the same day.** The checker was changed and the attempts rerun: **16 of the 22 holes are closed**, each with a test (66 tests now). Closed: a stroke only in words, `stroke='none'`, only dashed shapes; class names in comments or as part of longer names (`part-r1`, `f-bar`); an unquoted `class=f`; a count on a glyph; "8 minutes" against "8 hours"; one-letter and part-word answers ("a", "Web" in "website"); quote marks in an answer; the same question twice; more than 10 questions. The stage's stack label is shortened to fit a phone, and the page's quiz matching ignores quote marks as the checker does. The drafter skips bounds ("at least 14") and the figure 1, keeps shares at or below 100%, names every stop it skips, and names the error when a journey fails. **Six remain, as documented limits** in `journey-format.md`: a question asked in the negative, a wrong figure in words ("eight hours"), in other units ("within 2 weeks"), or as a weaker bound (now a warning), the words around a right figure, and a one-question quiz (allowed, with a warning).

Its record, unedited:

---

# Level 3 run: a layers explainer, checked and attacked

Date: 24 December 2026. Agent run (no person). Toolkit: `projects/cinematic-explainer/` as found in the working tree (it has uncommitted edits and an untracked `draft_quiz.py`; nothing in the repository was changed by this run). All files below are in this folder.

## What I built

- **Source**, written first: `handbook.md`, "Tallowfield Freight: the layers of our network security". Invented: the company and every figure are made up, and the file says so on line 3.
- **Journey**: `journey.json` (written by `make_journey.py`, quiz added by `add_quiz.py`). `axis.kind` "layers", scale "order", label "Layer", `tip_label` "Do it at your desk", `invented` set. 11 stops, outside in:

| # | id | measure | moment | tip |
| --- | --- | --- | --- | --- |
| 1 | the-edge | 2 internet links | draw |  |
| 2 | the-firewall | 38 rules | draw + count |  |
| 3 | public-zone | 3 servers face the internet | reveal |  |
| 4 | vpn-gateway | 8 hours a session | draw | yes |
| 5 | sign-in | At least 14 characters | reveal + count | yes |
| 6 | segments | 5 segments | reveal |  |
| 7 | laptops-and-phones | 14 days to patch | count | yes |
| 8 | applications | 120 approved apps | draw | yes |
| 9 | encryption | 100% of laptops | fill |  |
| 10 | backups | 3 copies | reveal + fill |  |
| 11 | people | 6% clicked | count | yes |

Picture classes used: `r1` to `r5` (public zone, sign-in, segments, backups), `f` (encryption bar, backup drums), `a` and `s` accents, stroked line art for every `draw`.

- **Quiz**: `draft_quiz.py journey.json` gave 10 questions (`draft_quiz.json`; the 11th stop was cut by the default `--max 10` without a message). I reworded every ask, replaced the drafted sign-in question (its wrong choice "At least 7 characters" is true, see D1), dropped three drafted questions, and added two questions answered in words ("Which of these faces the internet?" -> "The mail relay"; "What is every account's second factor?" -> "A hardware key") plus one more in words on the people stop ("Where do you report a strange message?" -> "To the security desk"). Final: 10 questions, 3 in words.
- **Page**: `explainer.html`, built by `build_explainer.py` (46 KB).

The checker passed on the first run of the stops (no iterations were needed) and again after the quiz was added.

## The checker's final verdict (`check_journey.py journey.json --json`, verbatim)

```json
{
  "ok": true,
  "stops": 11,
  "figures": 38,
  "sourced": 38,
  "open_checks": 0,
  "quiz": 10,
  "errors": [],
  "warnings": []
}
```

## Contract checks (AGENTS.md "Output contract")

Program: `contract_check.py` (Python), output `contract.json`. Browser items: `browser_check.js` (Playwright), output `browser.json`.

| Contract item | How checked | Result |
| --- | --- | --- |
| Verdict: `ok` is true | program | PASS |
| Verdict: `figures == sourced`, or every gap in `open_checks` | program: 38 = 38, 0 open | PASS |
| Verdict has stops, figures, sourced, open_checks, errors, warnings | program (it also has `quiz`, which the AGENTS.md example omits) | PASS |
| Page contains each stop id | program, string search (11 ids) | PASS (weak: the ids are in the embedded JSON whatever the page does) |
| Page contains each stop id as a working link | browser: each `#id` loads its stop (11 of 11) | PASS |
| Page contains `prefers-reduced-motion` | program | PASS |
| Page contains `aria-live` | program; browser: the live line starts with the stop name on every stop | PASS |
| No `<script src` | program | PASS |
| No outside requests | program (no src/href/url()/@import/fetch to another host) and browser (0 non-file requests in all runs) | PASS |
| One HTML file | program | PASS |
| Title screen | program (`#intro`) and browser (shown on load, Escape closes it) | PASS |
| A picture per stop | program (non-empty picture) and browser (SVG with shapes on all 11 stops, 3 runs) | PASS |
| Controls | program (`#prev`, `#play`, `#next`) | PASS |
| Keys | browser: ArrowRight, ArrowLeft, Home, End, F, Q, Escape all work | PASS |
| Facts panel | browser: F opens it, 11 blocks, 17 quotes = 17 facts | PASS |
| Reduced motion respected | browser: with `reducedMotion: reduce` no moment classes are added, every part is visible, headlines show the measure at once, intro says "Start (no motion)" | PASS |
| The journey file, in the journey format | program: validates against `journey.schema.json` (jsonschema 4.26), 0 errors | PASS |
| Nothing overflows (SKILL step 8) | browser: page `scrollWidth` equals the viewport at 1280 and 390 | PASS for the page; **FAIL for the stack scene label at 390 px** on 4 stops (see below) |

## Browser checks

`browser_check.js`: Chromium (Playwright, already installed), four runs, 210 checks, 206 pass, 4 fail.

- **desktop-motion** (1280 x 800, motion on): fill mid-rise at 1.5 s (`clip-path: inset(35.6841% 0px 0px)`), fill ends `inset(0% 0px 0px)`; count mid-way "29 rules" then "38 rules"; reveal hides `r3` at 0.3 s. Then from the title screen, keyboard through all 11 stops with 3.5 s on each: every moment ended complete (no part hidden or undrawn), headline equals the measure, 55 of 55 pass.
- **desktop-reduced** (1280, reduced motion): keyboard through 11 stops, F, then Q and the whole quiz answered by keyboard (Tab to a choice, Enter, Enter for Next): 10 of 10 right, every answer showed its quote and source. 70 of 70 pass.
- **phone-reduced** (390 x 844, mobile, reduced motion): same, answering every second question wrongly: "Not quite. It is ..." plus the quote each time, score "5 of 10". 66 of 70 pass. The 4 failures: the stack scene's label runs off the right edge on stops 3, 4, 6 and 7 ("The public zone" ends at x=397, "Laptops and phones" at x=429 on a 390 px screen; see `phone-stack-label.png`, which shows "Laptops and ph"). The stack scene places the label at a fixed `x0 + sw + 92` (`stage.html` line 241); the path scene clamps its label, the stack scene does not.
- **deep-links**: 11 of 11.
- **Console errors: none. Page errors: none. Outside requests: none.**
- Screenshots: [`desktop-mid-moment.webp`](level-3/desktop-mid-moment.webp) (encryption, fill mid-rise, 1280 px), [`phone.webp`](level-3/phone.webp) (sign-in, 390 px, reduced motion).
- Nit: a wrong answer in words reads "Not quite. It is A hardware key." (capital A mid-sentence).

## Break attempts: J10 (moments) and J11 (quiz)

`break.py` mutates the passing journey one way at a time and runs `check()`; results in `breaks.json`. "should" is what a correct gate would say. Pages for some attempts are built in `breaks/` and played by `moment_check.js` (camera motion frozen, the picture compared at 0.6 s and 4.1 s): the four controls (draw, reveal, fill, count on my real stops) change pixels; A2, A5, A8 and A10 do not, and A10's headline stays "½ of servers" (no count). Results in `moment_check.json`.

34 attempts; 22 give the wrong verdict: 16 should fail but pass, 4 should pass but fail (A9, B2, B4, B9), and 2 pass with only a warning (B11, B12). 12 behave as they should (B10 only at the checker: its page breaks, see below).

| Code | Rule | Input | Should | Got | Outcome | First message |
| --- | --- | --- | --- | --- | --- | --- |
| A1 | J10 | draw on a picture with no stroke at all: <rect fill='currentColor' .../> | fail | fail | as expected | J10 8 applications: moment draw needs stroked lines in the picture |
| A2 | J10 | draw on <rect fill='currentColor' stroke='none' .../> (the word stroke, but nothing stroked) | fail | pass | **hole** |  |
| A3 | J10 | draw where 'stroke' is only words in <desc>: <desc>no stroke here</desc><rect fill='currentColor' .../> | fail | pass | **hole** |  |
| A4 | J10 | draw where every stroked shape already has stroke-dasharray (the stage skips them) | fail | pass | **hole** |  |
| A5 | J10 | reveal with classes part-r1 and part-r2 (the stage selects .r1, .r2) | fail | pass | **hole** |  |
| A6 | J10 | reveal with only r1 (control) | fail | fail | as expected | J10 3 public-zone: moment reveal needs parts with class r1 and r2 (up to r6), shown in that order |
| A7 | J10 | reveal where r1 and r2 appear only in an SVG comment: <!-- class='r1' class='r2' --> | fail | pass | **hole** |  |
| A8 | J10 | fill with class f-bar (the stage selects .f) | fail | pass | **hole** |  |
| A9 | J10 | fill with an unquoted class: <rect class=f .../> (HTML parsing gives it class f) | pass | fail | **hole** | J10 9 encryption: moment fill needs a part with class f, which rises from the bottom |
| A10 | J10 | count on a measure whose only figure is a glyph: measure '½ of servers', backed by a quoted file fact (the stage counts digits only) | fail | pass | **hole** |  |
| A11 | J10 | count with no figure in measure: 'All laptops' (control) | fail | fail | as expected | J10 9 encryption: moment count needs a figure in measure to count up to |
| A12 | J10 | moment 'Draw' (capital D) | fail | fail | as expected | J10 8 applications: unknown moment 'Draw': use draw, reveal, count or fill |
| A13 | J10 | moment [] (empty list) | pass | pass | as expected |  |
| A14 | J10 | moment 5 (a number) | fail | fail | as expected | J10 8 applications: moment must be a name or a list of names: draw, reveal, count, fill |
| A15 | J10 | draw where only a <text> element is stroked: <text stroke='currentColor' x='20' y='40'>Apps</text> (the stage draws shapes, not text) | fail | pass | **hole** |  |
| A16 | J10 | moment 'fill' with f on the group and draw too: ['draw','fill'] on a normal picture with class f (control) | pass | pass | as expected |  |
| B1 | J11 | right answer has the backed figure with the wrong unit: vpn-gateway, ask 'How long is a VPN session?', choices ['4 hours','8 minutes','16 hours'], answer 1 | fail | pass | **hole** |  |
| B2 | J11 | a wrong choice with the stop's figure but another unit: ['8 minutes','8 hours','16 hours'], answer 1 | pass | fail | **hole** | J11 quiz 1: wrong choice "8 minutes" is supported by stop vpn-gateway's facts: a reader who picks it is right |
| B3 | J11 | right answer is one letter found inside any quote: public-zone, choices ['The payroll server', 'a'], answer 1 | fail | pass | **hole** |  |
| B3b | J11 | right answer is a fragment of a word in the quote: public-zone, choices ['The payroll server', 'Web'], answer 1 ('web' is inside 'website') | fail | pass | **hole** | (none) |
| B4 | J11 | a negative question: public-zone 'Which of these does NOT face the internet?', choices ['The website','The mail relay','The payroll server'], answer 2 | pass | fail | **hole** | J11 quiz 1: the right answer "The payroll server" is not traced to stop public-zone: its figures must be in a fact there, or its words in a  |
| B5 | J11 | right answer's figure is backed but its words are false: sign-in 'What happens after 5 wrong passwords?', choices ['Your manager is emailed within 15 minutes','The account locks for 1 hour'], answer 0 | fail | pass | **hole** |  |
| B6 | J11 | a wrong choice that is logically true: sign-in 'How long must a password be?', choices ['At least 7 characters','At least 14 characters','At least 28 characters'], answer 1 (the drafter's own output) | fail | pass | **hole** |  |
| B7 | J11 | a wrong choice that says the right figure in words: vpn-gateway choices ['eight hours','8 hours','16 hours'], answer 1 | fail | pass | **hole** |  |
| B8 | J11 | a wrong choice that is the same span in other units: laptops-and-phones choices ['Within 2 weeks','Within 14 days','Within 28 days'], answer 1 | fail | pass | **hole** |  |
| B9 | J11 | right answer quoted naturally, without the source's curly quote marks: people 'What do staff call a strange message?', choices ['A red flag','A bad apple'], answer 0 | pass | fail | **hole** | J11 quiz 1: the right answer "A red flag" is not traced to stop people: its figures must be in a fact there, or its words in a quote there |
| B10 | J11 | same, typed with straight quotes: choices ['A "red flag"','A bad apple'], answer 0 (checker passes; does the page show the quote?) | pass | pass | checker as expected; **page hole**: no quote shown (below) |  |
| B11 | J11 | quiz of 1 question (the format says 3 to 10) | fail | pass | **hole** | J11: 1 question(s): 3 to 10 makes a useful check |
| B12 | J11 | quiz of 12 questions (the format says 3 to 10) | fail | pass | **hole** | J11: 12 questions: 10 or fewer keeps it a check, not a test |
| B13 | J11 | ask shows a figure from another stop: people 'Of the 240 laptops, ...' (control) | fail | fail | as expected | J11 quiz 1: the question shows 240, which none of stop people's facts gives |
| B14 | J11 | the same question asked twice (identical stop, ask, choices) | fail | pass | **hole** | J11: 11 questions: 10 or fewer keeps it a check, not a test |
| B15 | J11 | script in a wrong choice: ['</script><img src=x onerror=alert(1)>', '2 links'], answer 1 (escaping is the stage's job) | pass | pass | as expected |  |
| B16 | J11 | right answer traced only to a [check] fact (control): people fact replaced by a [check] | fail | fail | as expected | J11 quiz 1: the right answer "A guard dog" is not traced to stop people: its figures must be in a fact there, or its words in a quote there |
| B17 | J11 | answer given as 1.0 (a float) | fail | fail | as expected | J11 quiz 1: answer must be the number of the right choice, from 0 to 1 |

Browser confirmation of the J11 attempts that the checker passes:

- **B10**: page built; answering `A "red flag"` shows "Right." and **no quote**: the checker's `normalise` turns curly quotes into straight ones, the stage's `norm` does not, so `backing()` finds no fact. Breaks "the quiz shows its quote after each answer".
- **B15**: the script text in a choice is shown as text; no image element, no dialog, no page error. Escaping holds.

### What the holes come to

- **J10 checks spelling, not what the stage moves.** `draw` passes on the substring "stroke" anywhere (A2 `stroke='none'`, A3 a word in `<desc>`, A15 a stroked `<text>`, A4 dasharrayed shapes the stage skips). `reveal` and `fill` use `\b` on the joined class text, so `part-r1`, `f-bar` and a commented-out `class='r1'` pass (A5, A7, A8); the stage's `.r1` and `.f` selectors match none of them. `count` passes on a glyph figure (½) that the stage's digit regex cannot count (A10). Inversely an unquoted `class=f`, which the browser honours, fails (A9).
- **J11 checks figure tokens, not claims.** A right answer passes if its digits appear on the stop, whatever its unit or words (B1 "8 minutes" for 8 hours; B5 "Your manager is emailed within 15 minutes"). A wrong answer fails if it shares a digit with the stop (B2 "8 minutes"). Word answers pass as any substring of any quote on the stop, so "a" or "Web" pass as right answers (B3, B3b), and a question whose wrong choices are listed in the stop's quote cannot be written (B4, the negative question). True-but-wrong choices pass when they are inequalities, words or other units (B6, B7, B8). A natural answer that omits the source's quote marks fails (B9), and one typed with straight quotes passes but shows no quote on the page (B10). Quiz length outside 3 to 10 and a duplicated question pass (B11, B12, B14).

## draft_quiz.py

- **Does it offer a wrong choice the stop's facts support?** By the checker's definition (figure tokens), no. By meaning, yes. On my journey it drafted "At least 7 characters" as wrong for "At least 14 characters": a 14-character rule makes "at least 7" true (D1). `fuzz_drafter.py` (30 headline shapes, `fuzz/result.json`) shows it for every inequality headline: At least 14 -> "At least 7"; Under 10 minutes -> "Under 20 minutes"; Within 14 days -> "Within 28 days"; Up to 12 a day -> "Up to 24 a day"; More than 40 -> "More than 20"; Less than 5% -> "Less than 10%"; No more than 3 tries -> "No more than 6 tries"; Over 1,000 -> "Over 500". 8 of 8.
- **Does it produce a question the checker rejects?** No. Each question is run through J11 before it is kept; the full check of all 29 fuzz questions together passes, and my 10 drafted questions passed together.
- Wording and plausibility (D2): "1 internet links" (my journey); "2 hour", "3 hour" from "1 hour"; "2 copy" from "1 copy"; "2 internet link"; "1 buse", "1 statuse" (the singular regex); "200% of laptops" (my journey and fuzz); "2400 parcels" loses the comma of "1,200".
- D3: stops past `--max` (my 11th) and headlines with two figures ("1 in 3 staff") are skipped without a message.
- D4: if the journey's existing quiz fails J11, the drafter refuses the whole journey ("does not pass check_journey.py") without naming the error, so a broken quiz must be deleted by hand before redrafting.

## Tests

`python3 skills/cinematic-explainer/scripts/test_journey.py`: **Ran 56 tests, OK.** (56 `def test_` in the file.)

## Documentation drift found on the way

- `guides/3-engineers.md` says "34 tests" and "rules J1 to J9", and its table does not list `draft_quiz.py`; `SKILL.md` says 56 tests and J1 to J11. The suite has 56.
- The AGENTS.md verdict example omits the `quiz` key that the checker now emits.
- `journey-format.md` says a quiz has "3 to 10 questions"; the checker only warns.
