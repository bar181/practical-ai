# The journey file

One JSON file holds a cinematic explainer's content: the journey, its stops, and the facts behind
every figure. `scripts/check_journey.py` checks it; `scripts/build_explainer.py` turns it into one
page. The worked example is
[`base/examples/harbour-lane-bikes/journey.json`](../../base/examples/harbour-lane-bikes/journey.json).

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
| `facts[].calc` | Numbers and `+ - * / **` only. Its inputs must be quoted on the same stop, or be a unit (60, 24, 7, 12, 365, 100, 1000). The result must match the number in `says` |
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
| J6 | Every calculation is redone. It uses at least one quoted figure; its other inputs are quoted on the stop or are units (60, 24, 7, 12, 365, 100, 1000); its result matches |
| J7 | Every `[check]` is listed, never silent, and its figures are not counted as sourced |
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

Limits: numbers written as words ("ten minutes") are not counted; a unit number used as a real count
inside a calculation is not caught; and a `url` source is not opened by the checker: a person or an
agent opens it, records the day, and is trusted for the quote.

The same shape as JSON Schema: [`journey.schema.json`](journey.schema.json).
