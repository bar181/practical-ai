# Cinematic Explainer: instructions for agents

You are here because a person wants a big idea, a process or their own material turned into a
cinematic explainer: one page, played like a film, with every figure traced to a quoted source.
People start at the [README](README.md) and the [guides](guides/), one for each level. Send a person
there; do not paste this file to them.

## Three ways to use it

The levels are about who is using it. Their words, acceptance lines and evidence are in
[`_build/site.json`](_build/site.json); the standard is `projects/agentic-process/base/LEVELS.md`.

| Level | Who | The request looks like | Guide |
| --- | --- | --- | --- |
| 1. Instant cinematic explainer | Everyone | "Make a cinematic explainer about [topic], for [audience]" | [`guides/1-instant.md`](guides/1-instant.md) |
| 2. Explainers your assistant keeps | Business users, trainers, teachers | "Make an explainer of our onboarding steps", "change step 4" | [`guides/2-business.md`](guides/2-business.md) |
| 3. Checked explainer pipeline | Developers and coding agents | Generate explainers with a gate on every figure | [`guides/3-engineers.md`](guides/3-engineers.md) |

## The path

| You can | Do this |
| --- | --- |
| Load skills and run code | Load [`skills/cinematic-explainer/SKILL.md`](skills/cinematic-explainer/SKILL.md); write `journey.json`; run `scripts/check_journey.py` until it passes; run `scripts/build_explainer.py`; for a film, `scripts/record_video.py` |
| Load skills, no code | Follow the skill and build the stage from [`base/INSTANT.md`](base/INSTANT.md), with its in-page check; say the check was by reading |
| Neither | Read [`base/INSTANT.md`](base/INSTANT.md) as plain instructions |

## Output contract

Every run returns, in this order:

1. **The page:** one HTML file, no outside requests, with a title screen, a picture per stop, the
   controls, keys, a link per stop (`#id`), a facts panel, reduced motion respected and an
   `aria-live` line. A moment in each picture where it helps, the scene for the kind of journey, and
   a "Check yourself" quiz when there is one.
2. **The journey file**, `journey.json`, in [the journey format](skills/cinematic-explainer/journey-format.md),
   when the person will edit or rebuild it.
3. **The film, when one is asked for**, from `record_video.py`: the MP4 with captions burnt in, the
   captions and chapters as WebVTT, a poster, and `<name>.record.json`, whose `rules.ok` is true only
   when rules V1 to V8 pass. Never a film re-drawn by hand: it loses the "Not yet checked" marks.
4. **The verdict:** stops, figures on screen, figures traced to a quoted source, open `[check]`
   items by stop. From `check_journey.py --json` when code can run:

```json
{ "ok": true, "stops": 12, "figures": 38, "sourced": 38, "open_checks": 0, "quiz": 6,
  "open_facts": [], "open_value_stops": [], "open_figure_stops": [], "errors": [], "warnings": [] }
```

A program checks a run by: `ok` is true; `figures == sourced` or every gap is in `open_checks`
(a figure worked out from an open figure is open too, and `open_facts` names each open fact); the
page contains each stop id, `prefers-reduced-motion` and `aria-live`, and no `<script src`; with a
quiz, `quiz` counts its questions, each traced by J11. A film passes when
`record_video.py verify <record> journey.json` exits 0.

## Rules that never bend

1. No invented facts, numbers, sources or quotes. A figure without a source is shown as "Not yet checked".
2. Examples use invented data and say so. The one exception is [Cosmic Zoom](base/examples/cosmic-zoom/):
   public science with a named source on every fact, no company and no person.
3. Stop before anything is sent, posted, paid or published. A person decides.

## How the folder is laid out

| Folder | Holds |
| --- | --- |
| [`guides/`](guides/) | One guide per level: `1-instant.md`, `2-business.md`, `3-engineers.md` |
| [`skills/cinematic-explainer/`](skills/cinematic-explainer/) | The skill, the journey format, the scripts and their tests, and the stage |
| [`base/`](base/) | Stable public addresses: Level 1's `INSTANT.md`, Level 2's `ASSISTANT.md`, the worked example. Never move it |
| [`quality-results/`](quality-results/) | The evidence for each level, the baseline, and the paper |
| [`_build/`](_build/) | The level metadata, `site.json`, and the pictures in `img/` |
