# Cinematic Explainer: Checked explainer pipeline

> A journey format, a checker that gives the same verdict every time, and a builder that writes one page.

- **For:** agentic developers and coding agents.
- **You need:** Python 3.9 or later (standard library only), and an agent that reads Agent Skills, or none.
- **Tested:** 23 December 2026, by AI. The 34 tests pass and the worked example checks and builds. A fresh agent loaded the skill, built an explainer, checked the contract and tried to break the gate; the holes it and two reviewers found are closed, each with a test, except two documented limits. Written for Python 3.9 or later; run on 3.13. Not yet used by a person. [The evidence](../quality-results/README.md).

## What you get

| Part | Where | What it gives you |
| --- | --- | --- |
| Agent skill | [`SKILL.md`](../skills/cinematic-explainer/SKILL.md) | The procedure, portable to any agent that reads skills |
| Journey format | [`journey-format.md`](../skills/cinematic-explainer/journey-format.md) | The data contract: stops, facts, quotes, calculations, rules J1 to J9 |
| Journey schema | [`journey.schema.json`](../skills/cinematic-explainer/journey.schema.json) | JSON Schema for the shape; the checker covers what a schema cannot |
| Journey checker | [`check_journey.py`](../skills/cinematic-explainer/scripts/check_journey.py) | A report or `--json`; exit 1 on any error. Use it as a gate |
| Explainer builder | [`build_explainer.py`](../skills/cinematic-explainer/scripts/build_explainer.py) | Refuses a failing journey, then writes one self-contained page |
| Stage | [`stage.html`](../skills/cinematic-explainer/assets/stage.html) | The player the builder fills; restyle it once for a brand |
| Tests | [`test_journey.py`](../skills/cinematic-explainer/scripts/test_journey.py) | 34 tests: numbers, arithmetic, quotes, ids, axis order, yardstick values, unsafe pictures and colours, bad shapes, the build |

## Use it

```bash
cd skills/cinematic-explainer
python3 scripts/check_journey.py ../../base/examples/harbour-lane-bikes/journey.json
python3 scripts/check_journey.py my-journey.json --json        # for a program
python3 scripts/build_explainer.py my-journey.json -o explainer.html
python3 scripts/test_journey.py
```

The checker's verdict for the worked example:

```
12 stops, 31 figures on screen, 31 traced to a quoted source, 0 marked [check].
PASS: every figure is traced to its source.
```

## Where it fits in an agent

1. A drafting agent writes `journey.json` from the person's material or opened sources.
2. `check_journey.py --json` is the gate: on `"ok": false`, hand the errors back to the drafting
   agent; they name the stop, the rule and the figure. Open `[check]` items go to a person.
3. `build_explainer.py` writes the page. A browser check (Playwright) can play it at phone width and
   with reduced motion.
4. A reviewer agent or the [Rubric reviewer](../../rubric-reviewer/) scores the page.

The checker opens local `file` sources and finds each quote word for word. It does not fetch `url`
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
