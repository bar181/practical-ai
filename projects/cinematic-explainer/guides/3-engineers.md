# Cinematic Explainer: Checked explainer pipeline

> A journey format, a checker that gives the same verdict every time, and a builder that writes one page.

- **For:** agentic developers and coding agents.
- **You need:** Python 3.9 or later (standard library only), and an agent that reads Agent Skills, or none.
- **Tested:** 28 December 2026, by AI. The 87 tests pass and both examples check and build. A fresh agent loaded the skill, checked the 38-stop Cosmic Zoom page against the contract, and attacked the open-figure rules in two rounds: 13 holes closed with tests, two deliberate respellings left as documented limits. On 24 December another agent built a layers journey and closed 16 of 22 holes in the moment and quiz rules. Written for Python 3.9 or later; run on 3.13. Not yet used by a person. [The evidence](../quality-results/README.md).

## What you get

| Part | Where | What it gives you |
| --- | --- | --- |
| Agent skill | [`SKILL.md`](../skills/cinematic-explainer/SKILL.md) | The procedure, portable to any agent that reads skills |
| Journey format | [`journey-format.md`](../skills/cinematic-explainer/journey-format.md) | The data contract: stops, facts, quotes, calculations, tips, moments, the quiz, rules J1 to J11, and their limits |
| Journey schema | [`journey.schema.json`](../skills/cinematic-explainer/journey.schema.json) | JSON Schema for the shape; the checker covers what a schema cannot |
| Journey checker | [`check_journey.py`](../skills/cinematic-explainer/scripts/check_journey.py) | A report or `--json`; exit 1 on any error. Use it as a gate |
| Explainer builder | [`build_explainer.py`](../skills/cinematic-explainer/scripts/build_explainer.py) | Refuses a failing journey, then writes one self-contained page |
| Quiz drafter | [`draft_quiz.py`](../skills/cinematic-explainer/scripts/draft_quiz.py) | Drafts questions from the stops' own headlines, the same every time; keeps only those the checker passes; names every stop it skips |
| Stage | [`stage.html`](../skills/cinematic-explainer/assets/stage.html) | The player the builder fills: camera, moments, a scene per kind of journey, tips, quiz, facts panel. Restyle it once for a brand |
| Tests | [`test_journey.py`](../skills/cinematic-explainer/scripts/test_journey.py) | 87 tests: open figures carried through arithmetic, scientific notation, the Cosmic Zoom journey, numbers, arithmetic, quotes, ids, axis order, yardstick values, unsafe pictures and colours, moments, tips, the quiz and its drafter, spoken sources, bad shapes, the build |

## Use it

```bash
cd skills/cinematic-explainer
python3 scripts/check_journey.py ../../base/examples/harbour-lane-bikes/journey.json
python3 scripts/check_journey.py my-journey.json --json        # for a program
python3 scripts/draft_quiz.py my-journey.json --write             # a quiz draft; reword, then check
python3 scripts/build_explainer.py my-journey.json -o explainer.html
python3 scripts/test_journey.py
```

From Python, the same parts are functions:

```python
from check_journey import check          # check(journey: dict, base_dir) -> verdict dict
from build_explainer import build        # build(journey, base_dir, draft=False) -> (page or None, verdict)
page, verdict = build(json.load(open("journey.json")), Path("."))
```

The checker's verdict for the worked example:

```
12 stops, 38 figures on screen, 38 traced to a quoted source, 0 marked [check], 6 quiz question(s) traced.
PASS: every figure is traced to its source.
```

And for [Cosmic Zoom](../base/examples/cosmic-zoom/), 38 stops on a log axis whose sources have not
yet been quoted:

```
38 stops, 87 figures on screen, 0 traced to a quoted source, 69 marked [check].
PASS WITH OPEN CHECKS: no errors, but 69 fact(s) are marked [check]. ...
```

## Open figures carry through arithmetic

A calculation may use a figure that a `[check]` fact states. The checker still redoes the sum, and
the result is open too: "4.24 light-years is about 4.011 × 10¹⁶ m" stays "Not yet checked" until 4.24
is quoted, even though the light-year is. The verdict lists every open fact in `open_facts`
(`[stop, fact]`, from 0) and every stop whose axis value only an open fact states in
`open_value_stops`; the builder marks exactly those on the page, so the page's tally always agrees
with the checker. Scientific notation (`1.6 × 10⁻³⁵ m`, `4.3 x 10^-19 m`) is read whole for the
axis value and a sum's result. What still gets through is listed in the format's limits: the rule
stops mistakes, not a determined forger.

## Where it fits in an agent

1. A drafting agent writes `journey.json` from the person's material or opened sources, and gives
   each stop a moment; `draft_quiz.py` drafts the quiz for it to reword.
2. `check_journey.py --json` is the gate: on `"ok": false`, hand the errors back to the drafting
   agent; they name the stop, the rule and the figure. Open `[check]` items (`open_facts`) go to a
   person, or to an agent with web access that opens each source and copies the sentence.
3. `build_explainer.py` writes the page. A browser check (Playwright) can play it at phone width and
   with reduced motion.
4. A reviewer agent or the [Rubric reviewer](../../rubric-reviewer/) scores the page.

J10 and J11 match class names, figures and words, not meaning: a person still watches each moment
and reads the quiz (the limits are listed in the format). The checker opens local `file` sources and finds each quote word for word. It does not fetch `url`
sources: give that step to an agent with web access, and record the day in `opened`.

## Install the skill

In Claude Code, inside a session:

```claude-code
/plugin marketplace add bar181/practical-ai
/plugin install cinematic-explainer@practical-ai
```

In any agent that reads skill folders, copy [`skills/cinematic-explainer/`](../skills/cinematic-explainer/) into its skills folder.

## The output contract

See [AGENTS.md](../AGENTS.md#output-contract): the page, the journey file and the checker's verdict.

---

**Cinematic Explainer guides:** [Level 1, instant](1-instant.md) · [Level 2, business](2-business.md) · Level 3, engineers ·
[Back to the README](../README.md)
