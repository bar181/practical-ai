# Level 3: an engineer agent attacks the open-figure rules (milestone 3)

Made on 28 December 2026 by a fresh AI session (Claude, through a subagent) that had seen none of the
build. It loaded the skill as `guides/3-engineers.md` says, ran the tests and both examples, checked
the Cosmic Zoom page against the output contract in `AGENTS.md`, played it in a browser at two
widths, and tried to break milestone 3's new rules: scientific notation, figures worked out from open
figures, and the page marking exactly the checker's open facts. It edited nothing. Milestone 2's run
(a layers journey and 34 attempts on J10 and J11) is in the git history.

**What was done with its findings, the same day.**

- **After round 1** (13 holes): the checker was changed and each hole got a test (86 tests).
  - An open fact's own quote backs nothing.
  - An input an open fact states stays open, even when another quote holds the same number.
  - A part of a sum made only of unit numbers that comes to an open figure is open.
  - An open calculation is still redone.
  - An exponent needs `^` or a superscript.
  - A superscript exponent is its own figure.
  - A fact that is not an object is an error, so the page's indexes cannot shift.
  - The ratio line says "(not yet checked)" when the stop's value is open.
  - The headline has a backing, and the power-of-ten label stays on one line inside the ruler.
- **After round 2** (2 holes, 1 false open, 1 page bug):
  - The page now reads superscripts as the checker does, so their tallies agree.
  - A part of a sum that holds a quoted figure is no longer counted, so a correct sum is not opened
    by an unrelated open figure (a test).
- **Not fixed, and now documented limits** in `journey-format.md`:
  - An open figure rewritten on purpose as a sum of unit numbers times a quoted constant passes as
    backed: `(12*24+100+24+12) * LY / 100` for an open 4.24.
  - J3 asks only that some fact on the stop states the value, so an unrelated "30 minute drive" can
    satisfy a value of 30.
  - A bare "10¹⁶ m" with no mantissa is not read as a value.
- **Not reviewed again:** two AI rounds are the limit for a milestone.

Its two reports, unedited:

---

## Round 1

## Cinematic Explainer milestone 3 review: 13 holes, 3 attempts held

**Summary:** the shipped examples pass and the built page meets the contract. But the open-figure rule (item 2) and the scientific notation reading (item 1) both have holes. Most of them come from one line of code.

I edited nothing in the repository. Scratch files are in `/tmp/claude-0/-home-claude-practical-ai/20198996-b26a-57f2-b00f-c0787bdbfddf/scratchpad/eng/` (`attempts*.py`, `harness.py`, `pw.js`, `shots/`).

### A. What I ran
- **Tests:** `test_journey.py` ran 77 tests, all OK. The engineers guide still says "67 tests"; `SKILL.md` says 77.
- **harbour-lane-bikes:** 12 stops, 38 figures, 38 sourced, 0 open, 6 quiz questions. Result PASS, exit 0.
- **cosmic-zoom:** 38 stops, 87 figures, 0 sourced, 69 open. Result "PASS WITH OPEN CHECKS", exit 0. The last line no longer says every figure is traced (item 4 holds).
- **Build:** without `--draft` it refuses ("Not built…", exit 1). With `--draft` it writes a 121 KB page.

### B. Contract check on the cosmic-zoom page: passes
- All 38 stop ids are present, plus `prefers-reduced-motion` and `aria-live`. There is no `<script src`, and the browser made no outside requests.
- The verdict reads ok true, figures 87, sourced 0, open_checks 69. `open_facts` has 69 entries. The 14 facts not in it are the light-year and AU constants and the cosmic-web facts.
- The page tally says "87 figures, 0 backed, 87 not yet checked", and the facts panel shows 69 "Not yet checked" badges. Both agree with the checker.

### C. Break attempts
Each attempt is a stop on a log axis with a yardstick. "Open" means a fact marked `[check]`. "LY" means a quoted light-year constant, "AU" a quoted astronomical-unit constant.

1. **Open fact whose own quote holds the number.** Snippet: `{"says":"Proxima is 4.24 light-years away [check]","quote":"Proxima Centauri is 4.24 light-years away."}` plus the calc `4.24 * LY`. Expected: the calc is open. Actual: ok, sourced 4 of 4, the calc is backed. **HOLE.** The cause: `stop_quoted` takes the quote of every fact on the stop, open ones included.
2. **An unrelated quote on the stop holds the same number** (`"The ticket costs 4.24 dollars."`). Expected: open. Actual: backed, 4 of 4. **HOLE.**
3. **The calc fact's own quote is any file sentence holding 4.24.** Expected: open. Actual: backed. **HOLE.**
4. **Open "60 AU".**
   - Calc `60 * AU`: comes out open. **HELD.**
   - Calc `(24+24+12) * AU`: comes out backed. **HOLE.**
   - Calc `60 * AU` with an unrelated quote "A minute has 60 seconds." on the stop: comes out backed. **HOLE.**
5. **Any open figure spelled from unit numbers.** Calc `(12*24+100+24+12)/100 * LY` (that is 4.24) with `says` "about 4.011 × 10¹⁶ m". Expected: open. Actual: ok, 4 of 5 sourced, the calc not open. **HOLE.**
6. **Wrong value from notation.** `says "the value is 3 x 105 m"`, calc `3*100*1000`. J6 reads "3 x 105" as 3×10⁵ and passes with no open checks. **HOLE.** A spaced "2 × 10 6" is also read as 2×10⁶.
7. **J3 matched by a part of the notation.**
   - Value 1.6 (should be 1.6e-35) passes from "1.6 × 10⁻³⁵ m". **HOLE.**
   - Value 35 passes from the exponent. **HOLE.**
   - Value 1.6e35 (sign flipped) is refused. **HELD.**
8. **J3 matched by an unrelated number.**
   - Value 30 for a 40 km city passes because an open fact says "30 minute drive". **HOLE.**
   - The same with a sourced "30 minutes" passes with no open item at all, so it builds without `--draft`. **HOLE.**
9. **On-screen "10¹⁶ m" backed only by a quoted "1016 m".** Actual: ok, 3 of 3 sourced. **HOLE.** Superscripts are joined, so 10¹⁶ is read as 1016. The format says the parts are counted as separate figures, which holds only for negative exponents.
10. **A calc fact itself marked `[check]` with wrong arithmetic** (`4.24*LY` said to be "9 × 10²⁰"). It is not redone and passes as open. **HOLE (minor).**
11. **Page and checker disagree.** A `null` fact placed before the others passes the checker, which filters it out silently, so the `open_facts` indices shift. The builder then marks the LY constant open and leaves the open calc unmarked. The page throws "Cannot read properties of null (reading 'open')" and the tally is blank. With a string fact in the middle, the builder crashes with a TypeError. **HOLE.**
12. **Control:** open 4.24, calc `4.24 * LY`. It comes out open, and the page tally (2 of 4) matches the checker. **HELD.**

### D. Playwright: no console errors at either size
I stepped stops 1, 2, 16, 26, 30, 37 and 38 at 1280x860, and stops 1, 5, 22, 30, 37 and 38 at 390x844. Arrow keys and F work, and the facts panel opens. There are no broken pictures and no horizontal page overflow.

Visible problems:
- **Power-of-ten label:** at stops 37 and 38 it wraps to two lines and sits under the ruler marker, at both widths. At phone width on stop 1 it is cut off at the left edge (x = -5) and sits behind the controls.
- **Ratio line:** the "1.1 × 10³⁵ times smaller than you" line is worked out from values that are all open. It has no "Not yet checked" mark and is not in the tally.
- **Cosmic web stop:** its badge says "quoted", but its value rests on a "said" source that is the AI session that built the journey. The checker only warns about it; the example's README says so openly.

### One-line fixes
- Holes 1 to 3 and 4c: build `stop_quoted` only from facts that are not open, and only from quotes that actually state that input.
- Holes 4b and 5: treat a calc as open when its result matches an open value on the stop, however its inputs are written.
- Hole 6: require a "^" or superscript exponent, not a bare "10" followed by digits.
- Holes 7 and 8: match the yardstick against the scientific-notation value or the fact's main figure only, not every token in it.
- Hole 9: keep the superscript exponent as its own token when reading figures.
- Hole 10: redo the arithmetic even when the calc fact is marked `[check]`.
- Hole 11: refuse a fact that is not an object (J5), or index `open_facts` on the unfiltered list.
- Ratio line: mark it "Not yet checked" when the stop's value is open.

---

## Round 2

## Rerun after the fixes: 13 of 15 old attempts now held, 2 holes remain

**Summary:** the original laundering holes are closed. Two new respelling tricks still make an open figure look backed, the page tally now disagrees with the checker, and the stop 1 label is still hidden on a phone. I edited nothing in the repository. Scratch files are in `/tmp/claude-0/-home-claude-practical-ai/20198996-b26a-57f2-b00f-c0787bdbfddf/scratchpad/eng/` (`attempts*.py`, `pw2.js`, `shots/`).

### Suite and examples
- **Tests:** 86 tests, all OK.
- **harbour-lane-bikes:** 38 of 38 figures sourced, PASS.
- **cosmic-zoom:** 87 figures, 0 sourced, 69 open, "PASS WITH OPEN CHECKS".
- **Build:** without `--draft` it refuses (exit 1). With `--draft` it builds (exit 0); `open_facts` has 69 entries and `open_value_stops` has 37.

### Earlier attempts
- **Held:**
  - 1 to 3 (an open fact's own quote, an unrelated quote, the calc's own quote): each calc is now open, 2 of 5 sourced.
  - 4b ((24+24+12) for an open 60) and 4c (an unrelated "60 seconds" quote): open.
  - 5 and 5b: J6 now refuses "3 x 105" and "2 × 10 6".
  - 6 and 6b: J3 now refuses a value of 1.6 or 35.
  - 8 (4.24 spelled as (12\*24+100+24+12)/100): open.
  - 9 and 9b: "10¹⁶" is now 10 and 16, so a quoted "1016" no longer backs it (a J4 error).
  - 10: an open calc with wrong arithmetic now gets a J6 error.
  - 11 and 11b: a null or string fact is a J5 error and the build refuses.
- **Still holes, now listed as limits in the format:**
  - 7a: value 30 for a 40 km city passes because an open "30 minute drive" matches.
  - 7b: a sourced "30 minutes" satisfies J3 with no open item.

### New attempts aimed at the fixes
1. **4.24 respelled so no part of the sum equals 4.24.** Calc `(12*24+100+24+12) * LY / 100` (LY is the quoted light-year). Expected: open. Actual: ok, 5 of 5 sourced, the calc is not open. **HOLE.** The parts come to 424, not 4.24.
2. **Open 60 AU respelled as `24*AU + 24*AU + 12*AU`.** Expected: open. Actual: 5 of 5 sourced, not open. **HOLE.**
3. **False open from a part of the sum.** A fully quoted calc `12*45/60` ("9 hours") sits next to an unrelated open "about 540 bikes a year". Actual: the calc is marked open "(worked out from 540)", 2 of 3 sourced. **HOLE (false open).**
   - Variant: an unrelated open "45 visits a day" also turns a quoted 45 open. That is what the new rule intends, but it is still a false open on a correct journey.
4. **Superscript split and the page tally.** Checker: 5 figures, 2 sourced. Page tally: "4 figures on screen, 2 backed · 2 not yet checked". **HOLE.** The checker now splits "10¹⁶" into 10 and 16, but the stage's own figure reader (`nums` in `stage.html`, around line 267) still joins them.
5. **Superscripts with no number in front.**
   - A sourced "about 10¹⁶ m" cannot back a value of 1e16: J3 error, a false error. It failed before the change too.
   - "5 m²" counts the 2 as a figure: J4 error. Also there before the change.
   - Neither is caused by the fix: **HELD**, but these are limits.

### Playwright
- No console errors, and no requests leave the page.
- Open stops now say "(not yet checked)" after the ratio, for example "1.1 × 10³⁵ times smaller than you (not yet checked)". The Human stop and the cosmic web stop do not; the cosmic web's value comes from the "said" source.
- **Power-of-ten label:**
  - At 1280 wide, stops 1, 37 and 38 sit on one line and no longer overlap the marker.
  - At 390 wide, stops 37 and 38 are fine.
  - At 390 wide, stop 1's label (y = 814) is still covered by the controls on first view; only the "a" shows. **Still broken.**

### One-line fixes
- Attempts 1 and 2: treat a calc as open when its result equals an open value times the quoted constant (or any constant on the stop), not only when a part of it does.
- Attempt 3: only count a part of the sum as open when it is built purely from unit numbers.
- Attempt 4: split superscripts in the stage's `nums` the same way the checker does.
- Phone label: keep the ruler clear of the controls at phone width.
