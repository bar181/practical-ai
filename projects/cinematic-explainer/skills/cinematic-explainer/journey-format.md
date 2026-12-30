# The journey file

One JSON file holds a cinematic explainer's content: the journey, its stops, and the facts behind
every figure. `scripts/check_journey.py` checks it; `scripts/build_explainer.py` turns it into one
page. The worked example is
[`base/examples/harbour-lane-bikes/journey.json`](../../base/examples/harbour-lane-bikes/journey.json).
A real one with open checks, 38 stops on a log axis with a yardstick, is
[`base/examples/cosmic-zoom/journey.json`](../../base/examples/cosmic-zoom/journey.json).

```json
{
  "title": "A bike's day at Harbour Lane",
  "question": "What happens to a customer's bike between the booking and the thank-you?",
  "audience": "New staff",
  "invented": "Shown in the footer when the example is invented. Leave out for real content.",
  "axis": { "kind": "steps", "scale": "order", "label": "Step", "scene": "path" },
  "yardstick": { "name": "You", "value": 1.7 },
  "theme": { "accent": "#3fd0b6" },
  "closing": "A last line, added to the final stop's narration.",
  "tip_label": "Say it at the counter",
  "sources": {
    "H": { "title": "Service handbook", "file": "handbook.md" },
    "N": { "title": "Sun: Facts (NASA)", "url": "https://science.nasa.gov/sun/facts", "opened": "2026-12-23" }
  },
  "stops": [
    {
      "id": "check-in",
      "name": "Check-in",
      "value": 600,
      "measure": "10 minutes",
      "plain": "Walk round the bike with the customer.",
      "comparison": "About as long as it takes to drink a coffee.",
      "narration": "One or two sentences, at most 40 words.",
      "tip": "“It takes 10 minutes, side by side with you.”",
      "moment": ["reveal", "count"],
      "facts": [
        { "says": "check-in takes 10 minutes", "source": "H", "quote": "Check-in takes 10 minutes." },
        { "says": "9 hours of stand time", "source": "H", "quote": "...", "calc": "12 * 45 / 60" }
      ],
      "picture": "<g class='r1' fill='none' stroke='currentColor' stroke-width='3'>...</g><circle class='a r2' .../>"
    }
  ],
  "quiz": [
    { "stop": "check-in", "ask": "How long does check-in take?",
      "choices": ["5 minutes", "10 minutes", "20 minutes"], "answer": 1 }
  ]
}
```

| Field | Rule |
| --- | --- |
| `axis.kind` | `size`, `time`, `steps`, `layers` or `other` |
| `axis.scene` | Optional: the scene under the frame. `path` (stations along a route, lit as you pass), `timeline` (a line that fills to the current stop), `stack` (slabs, the current one slid out) or `ruler`. Left out, it follows the kind: steps a path, time a timeline, layers a stack, size and other a ruler. The stage draws it from the stops; nobody draws it by hand |
| `axis.scale` | `log` or `linear`: every stop has a numeric `value`, and the values run one way. `order`: stops are evenly spaced |
| `yardstick` | Optional, for a measured axis: the page computes "N times larger than you" from the values. Nobody types a ratio |
| `sources` | Each has a `title` and a `url` or a `file` (relative to the journey file). A `url` source records the day it was `opened`. Words the person gave in conversation ("the handbook now says 15 minutes") are a `said` source: who said it and when. The checker warns that it is trusted, not checked |
| `stops[].id` | Lowercase words joined by hyphens, unique: it is the stop's link |
| `stops[].facts` | Every number in `name`, `measure`, `plain`, `comparison` and `narration` must appear in one fact's `says` on the same stop |
| `facts[].quote` | The source's own words, holding the fact's numbers. From a `file` source it must appear in the file word for word (case, spacing and quote marks are ignored) |
| `facts[].found` | Written by `open_sources.py`, never by hand: on a fact that stays open after its page was opened, what the page gave instead (`differs`) or that it gave nothing (`not-found`), the day, and the page's own `words`. The facts panel shows it, and the tally counts the facts the source states differently |
| `facts[].calc` | Numbers and `+ - * / **` only. Its inputs must be quoted on the same stop, or be a unit (60, 24, 7, 12, 365, 100, 1000). The result must match the number in `says`, written plainly or in scientific notation ("about 4.011 × 10¹⁶ m"). An input stated only by a fact marked `[check]` is allowed, and makes the result open too |
| `[check]` | In `source`, `says` or `quote`: an open item. The check lists it; the build refuses it unless `--draft`, and the page shows "Not yet checked" |
| `tip` | Optional: one practical line the viewer can use, such as words to say or a thing to do. Its figures are checked like any other (J4). `tip_label` names it on every card; default "Try it" |
| `moment` | Optional: what moves inside the picture when the stop arrives. `draw`: the lines draw themselves. `reveal`: parts with class `r1` to `r6` appear in that order. `count`: the headline counts up to its figure, then shows the measure exactly. `fill`: a part with class `f` rises from the bottom, like a glass filling. One name or a list. With reduced motion none of them run |
| `quiz` | Optional: up to 10 questions for "Check yourself" (3 or more reads best). Each names a `stop`, an `ask`, 2 to 4 `choices` and the `answer` (counted from 0). After each answer the page shows the quote behind it |
| `picture` | SVG shapes for a 320 by 180 box. `currentColor` for lines; class `a` fills with the accent, class `s` with a soft accent. No script, event handler, link, image or embed |

## The rules, as the checker applies them

| Rule | Checks |
| --- | --- |
| J1 | A title, a question, a known axis, at least 3 stops (10 to 40 reads best), and the right shapes: `axis`, `sources` and each stop are objects |
| J2 | Every stop id is a unique link-safe slug |
| J3 | On a `log` or `linear` axis, every value is numeric (above zero for `log`) and the values run one way. With a `yardstick`, a fact on each stop states its value, because the page computes ratios from it |
| J4 | No figure on screen without a fact on its stop: name, measure, plain, comparison, narration, tip and any text drawn in the picture. The title, question, closing, `invented` note, `tip_label` and yardstick name hold no figures. A figure keeps its scale: "10 million" and "10%" are not "10" |
| J5 | Every fact names a known source and quotes it; the quote holds the fact's figures; a file quote is found word for word |
| J6 | Every calculation is redone. It uses at least one quoted figure; its other inputs are quoted on the stop, are units (60, 24, 7, 12, 365, 100, 1000), or are stated by an open fact on the stop; its result matches, plainly or in scientific notation |
| J7 | Every `[check]` is listed, never silent, and its figures are not counted as sourced. A figure worked out from an open figure is open too, even when its other inputs are quoted: "4.24 light-years is about 4.011 × 10¹⁶ m" stays open until 4.24 is quoted. A unit such as 60 or 1000 counts as an open figure when an open fact on the stop states it ("60 AU", "1,000 light-years"). On a measured axis, a value stated only by an open fact is listed, not an error. The verdict's `open_facts` names each open fact by stop and place, and the builder marks exactly those on the page, so the page never claims more than the checker |
| J8 | Narration of 40 words or fewer |
| J9 | Pictures are plain SVG drawing (no script, style, event handler, link, `url()` or embed), `theme.accent` is a hex colour, and a source `url` starts with http or https |
| J10 | A `moment` is `draw`, `reveal`, `count` or `fill`, and the stop has what it moves: stroked lines, parts `r1` and `r2`, a part `f`, a figure in `measure` |
| J11 | At most 10 questions, none asked twice. Each names a stop; its ask shows no figure that stop does not back; its right answer is traced to that stop (its figures are in a sourced fact and the word after each figure is in those facts, so "8 minutes" is not "8 hours"; or, with no figures, its words are in a quote as whole words); no wrong answer is one the stop's facts support; 2 to 4 different choices. A choice with a bound ("at least", "under", "within") warns: a weaker bound can also be true |

`scripts/draft_quiz.py journey.json` drafts a quiz from the stops' own headlines: the right answer
is the headline, and the wrong ones are its figure halved and doubled, replaced when the stop's
facts happen to support them. It keeps only questions that pass J11. Reword the asks, then check.

Limits of J10 and J11, found by an engineer agent trying to break them on 24 December 2026: they
match figures, words and class names, not meaning. A question asked in the negative ("Which does
NOT...?") fails, so ask what is true. A wrong choice that says the right figure in words ("eight
hours"), in other units ("within 2 weeks" for 14 days), or as a weaker bound passes or only warns.
The words around a right figure are not checked ("emailed within 15 minutes" when the stop says
"texted"). A person reads the quiz and watches each moment before sharing.

Scientific notation ("1.6 × 10⁻³⁵ m", "4.3 x 10^-19 m") is read as one value for the yardstick (J3)
and for a calculation's result (J6). On screen its parts are still figures that a fact must give:
1.6, 10 and 35.

Since 28 December 2026 an engineer agent's attempts to launder an open figure are closed with tests:
an open fact's own quote backs nothing; an input an open fact states stays open even when another
quote on the stop holds the same number; a part of a sum that comes to an open figure
("(24 + 24 + 12)" for an open 60) is open; an open calculation is still redone; an exponent needs
`^` or a superscript ("3 x 105" is not 3 × 10⁵); a superscript exponent is its own figure ("10¹⁶" is
10 and 16, not 1016); a fact that is not an object is an error. The "times larger than you" line is
marked "not yet checked" when only an open fact states the stop's value (`open_value_stops`).

Limits: numbers written as words ("ten minutes") are not counted; a unit number used as a real count
inside a calculation is caught only when an open fact on the stop states it, or a part of the sum made only of units comes to one; J3 asks that some fact
on the stop states the value, not that it states it as the stop's size ("a 30 minute drive" can
satisfy a value of 30); an open figure rewritten on purpose as a sum of units times a quoted constant
(`(12*24+100+24+12) * LY / 100` for an open 4.24) passes as backed, so the rule stops mistakes, not a
determined forger; a bare "10¹⁶ m" with no figure before it is not read as a value; and a `url` source is not opened by the checker: a person or an
agent opens it, records the day, and is trusted for the quote, unless the pages are saved and
`open_sources.py apply --pages` matches each quote against them (below).

## Opening the sources: the record

`scripts/open_sources.py worklist journey.json` lists every open fact that cites a `url` source,
grouped by page, with the figures its quote must hold (`--prompt` prints it as instructions for a
web-reading agent). The agent's answer is a record, one entry per page:

```json
{ "opened_by": "who opened the pages", "method": "how they were opened",
  "pages": [
    { "source": "S22", "url": "https://nssdc.gsfc.nasa.gov/planetary/factsheet/ves.html",
      "opened": "2026-12-29", "status": "opened", "title": "Venus-Earth-Sun Fact Sheet",
      "sentences": ["Diameter (km) | 12,104 | 12,742 | 1,392,000"],
      "facts": [
        { "stop": "earth", "fact": 0, "result": "quoted",
          "replace": [ { "says": "Earth is 12,742 km wide", "quote": "Diameter (km) | 12,104 | 12,742 | 1,392,000" },
                       { "says": "12,742 km is 1.2742 × 10⁷ m", "quote": "Diameter (km) | 12,104 | 12,742 | 1,392,000", "calc": "12742 * 1000" } ] },
        { "stop": "earth", "fact": 1, "result": "not-found", "note": "the drive time is worked out, not stated" } ] },
    { "source": "S5", "url": "https://...", "status": "failed", "error": "the site refused the agent" } ] }
```

| `result` | Means | `replace` |
| --- | --- | --- |
| `quoted` | Every figure of the open fact now has a quote from this page | Quoted facts that take its place, together stating all its figures |
| `partly` | Some figures are on the page, the rest are not | At least one quoted fact and at least one still marked `[check]` |
| `differs` | The page gives another figure. `note` says what, in the page's words | None: the fact stays open, and a person decides |
| `not-found` | The page does not give the figure. `note` says so | None |

`scripts/open_sources.py apply journey.json record.json` writes the record into the journey, and
writes nothing at all unless every rule holds:

| Rule | Checks |
| --- | --- |
| O1 | Every page names a `url` source of the journey, once; an opened page has a day, `YYYY-MM-DD`, from 1990 and not after today; a failed page closes nothing |
| O2 | An opened page's address is http or https. If it is not the source's address (a page that moved), the source takes the new one and the report says so, unless facts already quote the source at its old address: then the new page needs its own source |
| O3 | Every entry names a stop and a fact that exist, that is still open, and that cites this page |
| O4 | `quoted`, `partly`, `differs` and `not-found` as in the table above; `differs` and `not-found` need a `note` |
| O5 | Every quoted replacement cites this page, and its quote is one of this page's `sentences`, or a part of one that starts and ends on a word, never inside a figure ("stands 12" is not in "stands 125 m"). With `--pages DIR`, it must also be found the same way in the page `fetch` saved from this address (`DIR/<source>.html`, with `<source>.json` holding the address and a hash) |
| O6 | A quoted fact's quote holds every figure in its `says` (or its `calc` is redone by J6) |
| O7 | Every figure the open fact stated is stated again by a replacement, with the same word after it or at the end of its sentence: nothing quietly disappears, and 30 km does not become 30 m |
| O8 | The journey still passes J1 to J11, and no figure that was traced becomes untraced |

A `differs`, `not-found` or `partly` entry may also carry `words`: the page's own sentence, one of
its `sentences`. The fact that stays open keeps it as `found`, so the page shows the reader what the
source said instead of only "Not yet checked".

When the shell can reach the web, `open_sources.py fetch record.json --pages DIR` saves each opened
page (http and https only) with a note of its address, the time and a hash, and `apply --pages DIR`
matches every quote against the page itself, refusing a page edited after it was fetched. Without saved pages, the
report counts the quotes matched only against the sentences in the record: the agent is trusted to
copy them. A source keeps its `opened` day only when a quote was taken from it.

Limits, found by an engineer agent on 29 December 2026 and left open: a part of a sentence can drop
its meaning ("not 125 m" quoted as "125 m"); text a page hides counts as on the page; O8 counts
traced figures, so one traced figure can be traded for another; an exponent written `1e12` in a
calculation reads as 1 and 12; a worked-out result with a percent sign is not checked against a
scale; and `fetch` writes a saved page's hash itself, so whoever can write that folder can forge it. A person reads the record before the explainer is shared.

A calculation's input may be written plainly where its quote uses a scale word: `10000000` in a
`calc` is the "10 million" a quote on the stop gives. The match is by exact value, so `10000001`
is not, and a percentage ("10%") never matches a plain 10. A calculated result keeps its scale word:
`10 * 2` does not make "20 million".

The same shape as JSON Schema: [`journey.schema.json`](journey.schema.json).

## Recording a film: the record

`scripts/record_video.py` plays the built page in Chromium, with its own player, and records it. The
player's buttons are hidden; everything a viewer reads stays, including the facts button with its
"not yet checked" pill, the ratio line and the footer. The footer's tally drops its quiz count, since
a film has no quiz to take. A journey with open facts is recorded only with `--draft`, and then a
stamp, "DRAFT: N facts not yet checked", sits on every frame (N counts open facts, as the checker
does; the tally counts figures). The film opens on the title card for 3 seconds and ends on credits
that list every source a fact cites, with the page's tally: one card for 6 seconds, or pages of 4
seconds each when the list does not fit, each page listing only the entries measured in view.

While the page plays, it logs each stop as it arrives: the time, the stop's id, the pill's words, the
ratio line, and the stamp's words when the stamp is in view and on top. The captions are each stop's
narration (and the closing line on the last stop), in cues of at most 14 words spread over the stop's
time by words. They are burnt into the picture from the same WebVTT file the rules read, unless
`--no-burn`; the card's typed caption is hidden then, so the words are not on screen twice. Do not
also upload the caption file to a player that shows it, or viewers see the words twice.

The record (`<name>.record.json`) holds the film's length and speed, the checker's counts, each stop's
start and end in seconds, the credits pages, and SHA-256 hashes of the journey, the built page, the
video and the captions.

| Rule | The record must show |
| --- | --- |
| V1 | Every stop of the journey, once each, in the journey's order |
| V2 | Stops that run on from the title card with no gap or overlap of more than 0.75 seconds, inside the film |
| V3 | A speed the stage offers (1, 1.5, 2 or 0.75), and no stop rushed: each on screen for at least 80% of the stage's own time for it at that speed |
| V4 | The stage's pill ("N figures not yet checked") on exactly the stops where the checker holds a figure on screen open (`open_figure_stops`), and "not yet checked" in the ratio line on exactly the stops whose value is open (`open_value_stops`), except the yardstick's own stop, whose line ("About the same as you") claims nothing |
| V5 | With open facts, a draft with the stamp's exact words in view on every stop; with none, no stamp |
| V6 | Credits after the last stop and inside the film, every page on screen for at least 3 seconds, that together list every source a fact cites |
| V7 | The checker's `ok`, figures, sourced, open and quiz counts as the checker gives them now, and the journey's hash; with the journey's folder, the hash of the page the builder makes now. A film of an older journey or stage fails |
| V8 | The film, the captions and the chapters on disk, the film and the caption file matching the hashes in the record (burnt in or not); the film's length within 1.5 seconds of the record, measured by `ffprobe` (missing `ffprobe` fails); every caption inside a stop, each stop's captions word for word its narration; the chapters named and timed as the stops |

`python3 scripts/record_video.py verify film/<name>.record.json journey.json` re-checks a record at any
time, without a browser. Times come from the page's clock and the start of the raw video; they are
accurate to about a tenth of a second.

**What the rules cannot see.** The record is the recorder's report of the page as it played, not of the
pixels. The hashes tie that report to one journey, one page and one video file, so a stale film or a
swapped file fails. But a recorder that lies, or an edit to the record that recomputes the hashes,
passes: run the recorder yourself, or keep the record where the agent cannot write it. No rule looks at the frames, so something drawn over a mark would
pass; the stamp's check is the one place the page is asked what is on top. Reading speed is not
checked: at speed 2 a caption can run past six words a second.

**A limit V4 found on its first run, 30 December 2026.** The checker and the page match a figure to a
fact by its digits on the same stop. On Cosmic Zoom's DNA stop, "2 nanometres wide" is open, but the
digit 2 is also in a quoted fact, "about 2 meters of DNA", so the stop counts the headline as backed and
shows no pill. The ratio line still says "not yet checked", because the stop's value is open, and V4
checks that line. Matching a figure with its unit is the fix; it is not built yet.
