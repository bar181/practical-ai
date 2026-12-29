# Cosmic Zoom, as a checked journey

[Cosmic Zoom](https://bradley.academy/featured/cosmic-zoom.html#planck-length) zooms from the Planck
length to the edge of the observable universe in 38 stops. It was made as a Claude artifact. This
folder rebuilds it on the Cinematic Explainer stage from one data file, so every figure on screen can
be traced, and every figure that cannot be traced yet says so.

This example is real science, not invented data. It names no company or person.

| File | What it is |
| --- | --- |
| [`journey.json`](journey.json) | The 38 stops: name, size in metres, headline, comparison, narration, the facts behind every figure, and a picture drawn in SVG |
| [`explainer.html`](explainer.html) | The page the builder made from it, as a draft. Open it, press **F** for the facts, **Q** for the quiz |
| [`sources-opened.json`](sources-opened.json) | The dated record of 37 source pages opened by AI agents on 29 December 2026: what each page says, word for word, and what it does not |

## Where it stands, 29 December 2026

```
38 stops, 87 figures on screen, 30 traced to a quoted source, 55 marked [check], 10 quiz question(s) traced.
PASS WITH OPEN CHECKS: no errors, but 55 fact(s) are marked [check].
```

**30 of the 87 figures on screen are now quoted from the page they cite. The other 57 say "Not yet
checked".** On 29 December 2026 six web-reading AI agents opened the 37 source pages, one search
and one visit per page, and copied each sentence that gives a figure. Two pages refused the agents
(Big Think and the Smithsonian). `open_sources.py` wrote 25 quotes back; it refused the first
attempt whole, which led to a fix in the checker ([the run](../../../quality-results/runs/sources-run.md)).
Fresh agents then re-read 10 of those pages with the same reading tool: all 10 quotes were there
word for word.

| Of 58 open facts that cite a page | Facts | What it means |
| --- | --- | --- |
| Quoted | 12 | Every figure is now in the page's own words |
| Partly quoted | 7 | Some figures are; the rest stay open |
| The page gives another figure | 20 | Kept open, with the page's words in the record |
| Not on the page | 16 | Kept open |
| Page would not open | 3 | Kept open |

**What the pages actually say.** 24 open facts cite a page that gives another figure:
the 20 facts that differ, and the open part of 4 partly quoted ones. Press **F**: under each, the
facts panel shows the page's own words and the day it was opened. Nothing on screen was changed to
match; a person decides. The clearest:

| Stop | On screen | The cited page says |
| --- | --- | --- |
| The Sun | 1.39 million km wide, about 109 Earths | "about 865,000 miles (1.4 million kilometers)"; "about 100 times wider than Earth" (NASA) |
| The Moon | 3,474 km wide | "the moon's equatorial diameter is 3,476 km" (Snopes, quoting NASA) |
| Nearest star | 4.24 light-years; Voyager about 75,000 years | "4.25 light years"; "over 73,000 years" (NASA Imagine the Universe) |
| The Milky Way | About 100,000 light-years across | "Approximately 87,000 light years wide (isophotal diameter)" (Royal Museums Greenwich) |
| Virgo Supercluster | About 110 million light-years across | "45 megaparsecs (147 million light-years; 1.39×1021 kilometres)" (Wikipedia) |
| Blue whale | Around 30 metres long | "measures up to about 29 metres" (Natural History Museum) |
| Human hair | About 70 micrometres wide | "objects 0.04mm wide (the width of a fine human hair)" (BBC Science Focus) |
| Carbon nucleus | About 5.5 femtometres | a root-mean-square charge radius of "2.471 fm" (NNDC) |
| Eiffel Tower | The tallest structure for about 40 years | "The world's tallest tower for 42 years" (official site) |

Many of the rest are units the checker cannot match on its own (55 angstrom for 5.5 nm, centimetres for
metres, eight written as a word), a range given for a single figure (a flu virus, "80 to 120 nm"),
or a distance where the stop shows twice it, across an orbit. [The full record](sources-opened.json)
has every page's words and every note.

**Limits.** AI agents opened the pages and copied the words; no person has. Several pages were
served from a stored copy a few days old, and eight were read word for word only in their first
40,000 characters, so a figure further down could be missed. Without saved pages, each quote is
checked against the sentences the agent reported, not the page itself: the second agents' re-check
of 10 pages is the evidence that they copied faithfully, and it used the same reading tool.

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
| Quiz | None | 10 questions, each answer traced to a quoted fact (J11). Press **Q** |

## Close the open checks

1. `python3 scripts/open_sources.py worklist ../../base/examples/cosmic-zoom/journey.json --prompt`
   lists the 55 open facts by page, as instructions for an agent or a person.
2. Open each page, copy the sentence that gives the figure, and add it to the record.
3. `python3 scripts/open_sources.py apply ../../base/examples/cosmic-zoom/journey.json record.json`
   writes the quotes back, or refuses and writes nothing.
4. For each `differs`, decide whether the stop should show the page's figure, or cite a page that
   gives the one shown. Then run the checker. When nothing is open, build without `--draft`.

## Rebuild it

```bash
cd projects/cinematic-explainer/skills/cinematic-explainer
python3 scripts/check_journey.py ../../base/examples/cosmic-zoom/journey.json
python3 scripts/build_explainer.py ../../base/examples/cosmic-zoom/journey.json -o ../../base/examples/cosmic-zoom/explainer.html --draft
```

Without `--draft` the builder refuses, because facts are open. That refusal is the point.
