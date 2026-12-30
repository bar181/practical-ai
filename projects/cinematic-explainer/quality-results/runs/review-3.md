# Review, milestone 3: Cosmic Zoom as a checked journey

Made on 28 December 2026 by an independent AI reviewer (Claude, through a subagent) that had not
seen the build. It read `LEVELS.md`, the project folder and captures of the built page, ran the
checker, the tests, `check_project.py` and `check_links.py`, and took its own browser captures.
It scored the project as it stood before the engineer agent's two rounds and the fixes recorded in
[`level-3-run.md`](level-3-run.md). As it notes, eight of the captures it was given came from an
earlier build; the captures kept with this record are from the final build:
[desktop](cosmic-zoom-desktop.webp), [a stop with a worked-out size](cosmic-zoom-nearest-star.webp),
[the facts panel](cosmic-zoom-facts.webp), [phone](cosmic-zoom-phone.webp).

**What was done with its findings, the same day.**

- **Fixed:**
  - The README, `_build/site.json`, this folder's README and the plan now record milestone 3, and
    the README links the example.
  - Headlines now sit on a backing, so they no longer cover the drawings.
  - The power-of-ten label stays on one line, inside the ruler.
  - The "times larger than you" line says "(not yet checked)" when the stop's value is open.
  - The Greater London address now points at en.wikipedia.org.
- **Not fixed, and why:**
  - The figures still need quoting (milestone 4, which needs web access).
  - The continuous zoom, the voice and the music are not on the stage. The stage would need a
    camera scene for size: a later step, named in the plan.
  - Scientific notation still counts as three figures on screen, by design: each part is a figure a
    fact must give.
  - Level 2 has not been run live (a person).

Its report, unedited:

---

Independent review: Cinematic Explainer after milestone 3 (Cosmic Zoom as a journey)

What I ran: the checker on the Cosmic Zoom journey (ok, 38 stops, 87 figures, 0 sourced, 69 open checks). The test suite passed all 77 tests. `check_project.py` reported layout ok. `check_links.py` found 0 broken links. I also took my own Playwright captures of the final page: no console errors, no `<script src`, and the tally reads "87 figures on screen, 0 backed by a quoted fact · 87 not yet checked".

One caution about the evidence. Eight of the ten captures you gave me (planck, proton, dna, human, earths-orbit, milky-way, observable-universe) are from an earlier build, timestamped 06:51, before the final page at 06:52:58. They show "12 backed · 75 not yet checked" and caret notation ("1.1 × 10^35"). Only shot-nearest, shot-facts and shot-phone match the final page. Do not record the older ones as evidence.

## 1. Rubric (score / target)

- **Level 1, immediate value: 84 / 95.** Nothing changed for Level 1. The live link is still unsent. `base/INSTANT.md` still holds up the original Cosmic Zoom as the model, not this checked version.
- **Level 1, zero configuration: 86 / 100.** No change. The prompt is one message, and the in-page check is still long to copy.
- **Level 2, practical business value: 75 / 90.** Nothing new. It is still simulated in one Claude conversation, and there is no "keep it current" job.
- **Level 2, personal assistant usability: 73 / 90.** No live platform yet. Three files to set up.
- **Level 3, engineering utility: 87 / 90.** This is the real gain.
  - The checker now reads scientific notation.
  - A figure worked out from an unchecked figure stays unchecked. The test on `check_journey.py` lines 369 to 398 shows this.
  - The checker emits `open_facts`, and the builder marks exactly those facts on the page.
  - Without `--draft`, the builder refuses to build.
  - A 38-stop real-science fixture is now covered by the tests.
- **Level 3, integration flexibility: 83 / 90.** `open_facts` is a useful machine contract. It is still a Python command line only, and nothing opens sources yet; that is milestone 4.
- **Differentiation between levels: 86 / 95.** This milestone sharpens Level 3 only.
- **Consistency with the tool's purpose: 78 / 95.**
  - The promise is "a source behind every figure", and the flagship example has none quoted.
  - The README, `_build/site.json`, `quality-results/README.md` and the plan's milestone row still say milestone 2 or "Not started".
  - The README never links the new example.

## 2. Distinct value per level

- **Level 1:** yes, from earlier runs (a striking page from one message). This milestone adds nothing a Level 1 user sees.
- **Level 2:** plausible but not shown. The only evidence is a simulation, so this is still the weakest level.
- **Level 3:** yes, and clearer now. A checker that stops unchecked numbers spreading through arithmetic is something neither a chatbot nor Level 2 gives.

## 3. Milestone 3

**Delivered as promised?** Mostly.
- You can play it, open the facts panel, run the checker, and see the yardstick: every stop shows "times smaller/larger than you".
- "Checked journey" overstates it. It is a *checkable* journey with 0 of 87 figures backed.
- The sources are named and linked on every fact, but none is quoted apart from the two constants.

**Honest about what is unchecked?** Yes, very.
- Every stop has an orange "n figures not yet checked" badge, there is a DRAFT line, and the tally says 0 backed.
- `base/examples/cosmic-zoom/README.md` says plainly that the sources were refused and why.
- Small flaws:
  - "1.6 × 10⁻³⁵" counts as three figures (1.6, 10, 35), which inflates the 87.
  - The cosmic web's frame width is a builder's choice. It is flagged, but a casual reader will not see it.
  - One source URL is `https://EN.wikipedia.com/wiki/Greater_London`, carried over from `sources.md`.

**What is lost compared with the original, and does it matter?** It matters a lot. The original (`workshop/plans/cinematic-explainer/example/cosmic-zoom.html`) has:
- a continuous zoom along a log scale, with the old picture fading as the new one arrives;
- a narrator's voice (speechSynthesis);
- music (AudioContext);
- a typed caption at each stop.

The new page has none of these. It is a 38-slide player with simple line icons: a stick-figure human, and an ellipse with a spiral for the Milky Way. The zoom is the reason the piece is called Cosmic Zoom.

Layout faults in the final build:
- Long headlines sit on top of the drawings: Planck length, Earth's orbit, Milky Way, observable universe.
- The "about 10ⁿ" label on the scale bar collides with "Observable universe" at stop 38 and on the phone.

The trade is real trust for less wonder. Right now the trust half is a promise, not a fact.

**Memorable?** The idea is, and the scale bar with the "times larger than you" line helps. But a first-time viewer will mostly remember 38 orange "not yet checked" badges, not the journey. It is less memorable than the original.

## 4. Three changes that would raise the lowest scores most

1. **Run Level 2 live (the lowest scores, 75 and 73).** A person runs test scripts T1 to T8 in a real Claude Project and in ChatGPT, across separate chats, including an "update one stop" job, and records the results.
2. **Close the open checks (raises consistency, Level 1 value and Level 3 evidence).**
   - Do milestone 4, or have a person with web access quote the sources.
   - Rebuild without `--draft` and draft a quiz.
   - Then point `INSTANT.md` at the checked journey.
   - Count scientific notation as one figure on screen.
   - Before merge, update the README status, `site.json` evidence, `quality-results/` and the plan's row for milestone 3.
3. **Bring back the zoom (raises Level 1 immediate value and memorability).**
   - Add a log-scale "size" scene to the stage that scales the camera between stops and carries the previous picture into the next.
   - Move the headline off the drawing (or give it a backing).
   - Keep the scale-bar label inside the frame.
   - Optionally restore the typed caption.

No memory was used in this review.
