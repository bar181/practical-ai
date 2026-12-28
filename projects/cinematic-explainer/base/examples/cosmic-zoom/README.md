# Cosmic Zoom, as a checked journey

[Cosmic Zoom](https://bradley.academy/featured/cosmic-zoom.html#planck-length) zooms from the Planck
length to the edge of the observable universe in 38 stops. It was made as a Claude artifact. This
folder rebuilds it on the Cinematic Explainer stage from one data file, so every figure on screen can
be traced, and every figure that cannot be traced yet says so.

This example is real science, not invented data. It names no company or person.

| File | What it is |
| --- | --- |
| [`journey.json`](journey.json) | The 38 stops: name, size in metres, headline, comparison, narration, the facts behind every figure, and a picture drawn in SVG |
| [`explainer.html`](explainer.html) | The page the builder made from it, as a draft. Open it, press **F** for the facts |

## Where it stands, 28 December 2026

```
38 stops, 87 figures on screen, 0 traced to a quoted source, 69 marked [check].
PASS WITH OPEN CHECKS: no errors, but 69 fact(s) are marked [check].
```

**No figure on screen is backed by a quote yet, and the page says so on every stop.** The figures
come from [`sources.md`](../../../../../workshop/plans/cinematic-explainer/example/sources.md): an AI
session checked each one against a source on 23 December 2026, but it wrote down what each source
says, not the source's own words. A journey needs the words. So each of those facts names its source
and is marked `[check]` until someone opens the page and copies the sentence.

This run tried to open the 38 pages on 28 December 2026. The pages were refused (a permission
request that nobody was present to answer), so none was quoted. Two pages did come back, and they are
quoted exactly:

- A light-year is 9,460,730,472,580,800 m ([Light-year, Wikipedia](https://en.wikipedia.org/wiki/Light-year)).
- An astronomical unit is 149,597,870,700 m ([NASA JPL glossary](https://ssd.jpl.nasa.gov/glossary/au.html)).

They turn light-years and astronomical units into metres for the size axis. The checker redoes each
of those sums. A size worked out from a quoted constant and an unchecked distance stays unchecked:
"4.24 light-years is about 4.011 × 10¹⁶ m" shows "Not yet checked" until 4.24 is quoted.

One stop has no measured size: the cosmic web. Its frame width, 3 billion light-years, is a choice
for the picture, recorded as said by the builder and flagged by the checker as trusted, not checked.

## What is the same as Cosmic Zoom, and what is not

| | Cosmic Zoom | This journey |
| --- | --- | --- |
| Stops, names, headlines, comparisons, narration | 38 | The same words, with one headline split: "1.6 × 10⁻³⁵ m" and "Where known physics runs out" |
| Where the data lives | Inside the page's script | One JSON file a person can read and edit |
| Pictures | Drawn by the page's code, with a camera zoom between stops | One SVG picture per stop, with a moment on 23 of them; no continuous zoom |
| The reader as a yardstick | "You", 1.7 m | The same: the page works out "times smaller" and "times larger" from each stop's value |
| Sources | A table in `sources.md` | Named on every fact, linked in the facts panel |
| Narration voice and music | Yes | No: the stage has neither |
| Quiz | None | None yet: a quiz answer must come from a quoted fact, and none is quoted |

## Close the open checks

1. Open each source in `journey.json` and find the sentence that gives the figure.
2. Copy that sentence into the fact's `quote`, take `[check]` out of `says`, and add
   `"opened": "<the day>"` to the source.
3. Run the checker. The count of open checks falls, and the page stops saying "Not yet checked" for
   that figure.
4. When none is left, build without `--draft`, and draft a quiz with `draft_quiz.py`.

Milestone 4 of [the plan](../../../../../workshop/plans/cinematic-explainer/README.md#milestones)
gives steps 1 and 2 to an agent with web access, with a dated record of every page it opened.

## Rebuild it

```bash
cd projects/cinematic-explainer/skills/cinematic-explainer
python3 scripts/check_journey.py ../../base/examples/cosmic-zoom/journey.json
python3 scripts/build_explainer.py ../../base/examples/cosmic-zoom/journey.json -o ../../base/examples/cosmic-zoom/explainer.html --draft
```

Without `--draft` the builder refuses, because facts are open. That refusal is the point.
