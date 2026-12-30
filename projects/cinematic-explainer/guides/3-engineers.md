# Cinematic Explainer: Checked explainer pipeline

> A journey format, a checker that gives the same verdict every time, and a builder that writes one page.

- **For:** agentic developers and coding agents.
- **You need:** Python 3.9 or later (standard library only), and an agent that reads Agent Skills, or none.
- **Tested:** 30 December 2026, by AI. 125 tests pass. `record_video.py` recorded both examples and their records pass V1 to V8; an engineer agent attacked the rules and 10 of its 11 successful attacks are now caught, with tests (the one left: a record edited and re-hashed by whoever runs the recorder). On 29 December the tests passed. Six web-reading agents opened Cosmic Zoom's sources and `open_sources.py` wrote back 25 quotes: 30 of its 87 figures are now traced, and 24 open facts carry a page that gives another figure. Fresh agents re-read 10 of those pages with the same reading tool: all 10 quotes were there word for word, which shows faithful copying, not independent retrieval. An engineer agent attacked `apply`: 9 holes, 6 closed with tests, 2 narrowed and 1 documented; a second reviewer's bug fixed with a test. On 28 December the 87 tests passed and both examples check and build. A fresh agent loaded the skill, checked the 38-stop Cosmic Zoom page against the contract, and attacked the open-figure rules in two rounds: 13 holes closed with tests, two deliberate respellings left as documented limits. On 24 December another agent built a layers journey and closed 16 of 22 holes in the moment and quiz rules. Written for Python 3.9 or later; run on 3.13. Not yet used by a person. [The evidence](../quality-results/README.md).

## What you get

| Part | Where | What it gives you |
| --- | --- | --- |
| Agent skill | [`SKILL.md`](../skills/cinematic-explainer/SKILL.md) | The procedure, portable to any agent that reads skills |
| Journey format | [`journey-format.md`](../skills/cinematic-explainer/journey-format.md) | The data contract: stops, facts, quotes, calculations, tips, moments, the quiz, rules J1 to J11, and their limits |
| Journey schema | [`journey.schema.json`](../skills/cinematic-explainer/journey.schema.json) | JSON Schema for the shape; the checker covers what a schema cannot |
| Journey checker | [`check_journey.py`](../skills/cinematic-explainer/scripts/check_journey.py) | A report or `--json`; exit 1 on any error. Use it as a gate |
| Explainer builder | [`build_explainer.py`](../skills/cinematic-explainer/scripts/build_explainer.py) | Refuses a failing journey, then writes one self-contained page |
| Source opener | [`open_sources.py`](../skills/cinematic-explainer/scripts/open_sources.py) | `worklist`: the pages to open and the figures to find, as JSON or as an agent's instructions. `apply`: writes a dated record of quotes back, all or nothing, under rules O1 to O8, and keeps what a disagreeing page said on the open fact. `fetch`: saves each page with its address and a hash, so `apply --pages` matches every quote against the page itself |
| Quiz drafter | [`draft_quiz.py`](../skills/cinematic-explainer/scripts/draft_quiz.py) | Drafts questions from the stops' own headlines, the same every time; keeps only those the checker passes; names every stop it skips |
| Film recorder | [`record_video.py`](../skills/cinematic-explainer/scripts/record_video.py) | Plays the real page in Chromium and writes the film (MP4, captions burnt in), captions and chapters (WebVTT), a poster and a record; checks the record against rules V1 to V8 and exits 1 on any failure. `verify` re-checks a record later, without a browser. Needs Playwright and ffmpeg |
| Stage | [`stage.html`](../skills/cinematic-explainer/assets/stage.html) | The player the builder fills: camera, moments, a scene per kind of journey, tips, quiz, facts panel. Restyle it once for a brand |
| Tests | [`test_journey.py`](../skills/cinematic-explainer/scripts/test_journey.py) | 125 tests: the film rules V1 to V8 and each attack an engineer agent made on them, the source opener's rules O1 to O8 and the Cosmic Zoom record, open figures carried through arithmetic, scientific notation, the Cosmic Zoom journey, numbers, arithmetic, quotes, ids, axis order, yardstick values, unsafe pictures and colours, moments, tips, the quiz and its drafter, spoken sources, bad shapes, the build |

## Use it

```bash
cd skills/cinematic-explainer
python3 scripts/check_journey.py ../../base/examples/harbour-lane-bikes/journey.json
python3 scripts/check_journey.py my-journey.json --json        # for a program
python3 scripts/draft_quiz.py my-journey.json --write             # a quiz draft; reword, then check
python3 scripts/open_sources.py worklist my-journey.json --prompt  # what an agent must open and find
python3 scripts/open_sources.py apply my-journey.json record.json  # write the record's quotes back, all or nothing
python3 scripts/build_explainer.py my-journey.json -o explainer.html
python3 scripts/record_video.py my-journey.json -o film/             # the film, captions, chapters, poster, record
python3 scripts/record_video.py verify film/my-journey.record.json my-journey.json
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

And for [Cosmic Zoom](../base/examples/cosmic-zoom/), 38 stops on a log axis, after an agent opened
its sources on 29 December 2026:

```
38 stops, 87 figures on screen, 30 traced to a quoted source, 55 marked [check], 10 quiz question(s) traced.
PASS WITH OPEN CHECKS: no errors, but 55 fact(s) are marked [check]. ...
```

## Open the sources, with a dated record

The checker does not fetch a `url` source. [`open_sources.py`](../skills/cinematic-explainer/scripts/open_sources.py)
splits that step so an agent does the reading and a program does the judging:

1. `worklist journey.json --prompt` lists every open fact by page, with the figures its quote must
   hold, as instructions for a web-reading agent.
2. The agent opens each page and copies sentences into a record: the page, the day, its title, the
   sentences, and for each fact `quoted`, `partly`, `differs` or `not-found` with a note, and the
   page's own `words` where it gives another figure.
   [Cosmic Zoom's record](../base/examples/cosmic-zoom/sources-opened.json) is a real one.
3. `apply journey.json record.json` writes it back only if every rule holds. **O1** a known page,
   once, opened on a real day; **O2** a moved page moves the source and says so, unless the source
   is already quoted; **O3** only an open fact that cites this page; **O4** `quoted` and `partly`
   replace the fact, `differs` and `not-found` keep it open, with what the page said; **O5** every
   quote cites this page, is one of its sentences, starts and ends on a word (never inside a
   figure), and with `--pages` is found on the page `fetch` saved; **O6** the quote holds every
   figure; **O7** no figure is dropped or changes its unit; **O8** the journey still passes the
   checker, and the count of traced figures does not fall. One broken rule, and nothing is written.

`differs` is the finding worth having: the agent found the page but it gives another figure. On
Cosmic Zoom some are real disagreements (NASA gives the Sun as 1.4 million kilometers, not 1.39;
Wikipedia gives the Virgo Supercluster as 147 million light-years, not 110), and some are units or
wording the checker cannot match (55 angstrom for 5.5 nm, "eight minutes"). The tool keeps each
open and writes the page's own words onto the fact as `found`; the facts panel shows them with the
day, and a person decides whether the stop changes.

Limits left open after an engineer agent's attack: a part of a sentence can drop its meaning ("not
125 m" quoted as "125 m"); hidden text on a saved page counts; O8 counts figures, so one traced
figure can be traded for another. A person reads the record.

Without `--pages`, a quote is checked against the sentences the agent reported, not the page: the
agent is trusted to copy, and the report counts those quotes apart. In a run whose shell can reach
the web, `fetch record.json --pages DIR` saves the pages and `apply --pages DIR` narrows that gap: the quote must be on the saved page, and `fetch` notes its
address and hash. Whoever can write that folder can still forge both files.
In a sandbox whose shell cannot reach the web, an agent can often open a page only after a web
search has returned its address: search first, then open.

## Record it as a film

A video of a checked page is easy to make and easy to get wrong: re-draw the page as a film, as a capable
agent does when asked, and the facts panel goes, and with it every "Not yet checked". The film then
claims more than the checker does. `record_video.py` films the real page with its own player instead,
so every mark the page shows stays on screen, and it writes a record a program can check.

```bash
python3 scripts/record_video.py ../../base/examples/cosmic-zoom/journey.json -o film/ --draft --speed 2
```

```
Recording 38 stops, about 197 s of film.
Film: cosmic-zoom.mp4, 199.4 s, 38 stops, DRAFT
Stops shown with a 'not yet checked' mark: 32
Credits: 40 sources, 2 page(s)
Rules V1 to V8: pass
```

The rules: every stop once, in order (V1), with no gaps (V2), none rushed (V3); the "not yet checked"
pill and ratio line exactly where the checker holds a figure or value open (V4); the draft stamp's exact
words on every stop when anything is open (V5); credits after the last stop that list every cited source
(V6); the checker's counts and the hashes of this journey and page (V7); the files, their hashes, the
length, captions word for word in each stop, and chapters (V8). The field-by-field rules and their limits
are in [the format](../skills/cinematic-explainer/journey-format.md#recording-a-film-the-record).

The worked example's film is in [`base/examples/harbour-lane-bikes/film/`](../base/examples/harbour-lane-bikes/film/).
Its record, with the hashes, is what `verify` reads:

```bash
python3 scripts/record_video.py verify ../../base/examples/harbour-lane-bikes/film/harbour-lane-bikes.record.json ../../base/examples/harbour-lane-bikes/journey.json
```

What the rules trust: the record is the recorder's report of the page as it played. They catch a
careless agent, a stale film and a swapped file; they do not catch a recorder that lies or a record
rewritten with fresh hashes. Run the recorder in your own pipeline, not an agent's word for it.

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
   person, or to an agent with web access: `open_sources.py worklist` says what to open, and
   `apply` takes its record back.
3. `build_explainer.py` writes the page. A browser check (Playwright) can play it at phone width and
   with reduced motion. When a video is wanted, `record_video.py` films it and gates the film on V1 to V8.
4. A reviewer agent or the [Rubric reviewer](../../rubric-reviewer/) scores the page.

J10 and J11 match class names, figures and words, not meaning: a person still watches each moment
and reads the quiz (the limits are listed in the format). The checker opens local `file` sources and finds each quote word for word. It does not fetch `url`
sources: `open_sources.py` gives that step to an agent and checks what comes back.

## Install the skill

In Claude Code, inside a session:

```claude-code
/plugin marketplace add bar181/practical-ai
/plugin install cinematic-explainer@practical-ai
```

In any agent that reads skill folders, copy [`skills/cinematic-explainer/`](../skills/cinematic-explainer/) into its skills folder.

## The output contract

See [AGENTS.md](../AGENTS.md#output-contract): the page, the journey file and the checker's verdict, and, when a film is asked for, the film, its captions, chapters and record.

---

**Cinematic Explainer guides:** [Level 1, instant](1-instant.md) · [Level 2, business](2-business.md) · Level 3, engineers ·
[Back to the README](../README.md)
