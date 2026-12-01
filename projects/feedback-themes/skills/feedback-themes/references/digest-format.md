# The digest format: `feedback-themes/1`

One JSON file per digest. A program writes it, `scripts/check_digest.py` checks it against its own
comments, `scripts/render_digest.py` writes the same Markdown as the Level 1 reply, and
`scripts/compare_digests.py` sets two periods side by side. Standard library only.

## The fields

```json
{
  "format": "feedback-themes/1",
  "source": "Where the comments came from, and the period, in words",
  "comments": [
    { "id": "C1", "text": "The comment, exactly as given" }
  ],
  "themes": [
    {
      "id": "T1",
      "name": "A short name, in the customer's terms",
      "definition": "Optional: what belongs in it, one line",
      "mood": "unhappy | happy | mixed | asking",
      "count": 12,
      "percent": 30,
      "next_step": "Optional: one action a person could take",
      "quotes": [ { "comment": "C4", "text": "Words copied exactly from C4" } ]
    }
  ],
  "coding": {
    "C1": { "theme": "T1", "also": ["T3"] },
    "C2": { "theme": "OTHER" },
    "C7": { "theme": "URGENT" }
  },
  "urgent": [
    { "comment": "C7", "why": "Safety: an allergic reaction", "quote": "Words from C7", "move": "Optional: what to do today" }
  ],
  "keep_doing": "Optional: one line on what customers like most, with a quote",
  "quiet_signal": "Optional: one line on a small theme or single comment worth watching",
  "headline": { "total": 40, "top_theme": "T1", "top_count": 12, "urgent": 1 },
  "notes": ["Optional: how the comments were split, what was assumed"]
}
```

| Field | Rule |
| --- | --- |
| `comments` | Numbered `C1`, `C2`, ... in the order given. `scripts/number_comments.py` makes them from a CSV or text. The text is never edited |
| `coding` | Every comment has exactly one main `theme`: a theme id, `OTHER` when it fits none, or `URGENT` for an urgent comment that fits no theme (it must be in `urgent`; it is shown once, in Act today, and counted in the tally). `also` lists other themes it touches; they do not add to counts |
| `count`, `percent` | Optional. When present they must equal the coding: comments, not mentions, and the percent of all comments rounded half up to a whole number (2 of 16 is 13) |
| `quotes` | One to three per theme. Each is word for word from the comment it names; `...` may drop words in the middle. The comment must be coded to that theme, as its main theme or in `also` |
| `urgent` | Comments that need action today whatever their count: safety, legal action, money taken, privacy, someone leaving or a person at risk. Its quote, if any, is word for word |
| `themes` | A theme kept from a saved list may have no comments this time (a warning, not an error). Any theme with comments has at least one quote and, by the skill's rule, two or more comments |
| `other_quotes` | Optional: one or two quotes for the Other row |
| `headline` | Optional. When present, `total` is the number of comments, `top_theme` the largest theme (any of them, if tied), `urgent` the length of the urgent list |
| `notes` | Optional list of lines; `render_digest.py` writes them last |

Quotes are compared after making quotes, dashes, ellipses and white space uniform. Case and every
letter must match.

## What the checker reports

Errors E1 to E12 make the digest fail (exit 1): a missing or doubled comment, a comment without a
theme, a count or percent that does not match, a theme with comments but no quote, a quote that is
not in its comment or comes from a comment in another theme, an urgent entry that does not hold, a
wrong headline, a key repeated inside one JSON object (a comment coded twice).

Warnings W1 to W5 ask a person to look, and fail only with `--strict`: a comment with words that
often need action today but not in the urgent list (W1), more than a quarter of comments coded
`OTHER` (W2), two comments that are word for word the same (W3), a theme with no comments this time
(W4), and a next step over eight words (W5).

What no checker can catch: a quote that is word for word but cut with "..." so it means something
else, and a comment coded to the wrong theme. A person reads the themes; the checker proves the
arithmetic and the words.

The urgent words are a short list in `scripts/fb_common.py`. They are a prompt for a person to look,
not a decision. A comment can be urgent with none of them, and harmless with several.

## The output contract

`digest.schema.json` holds the shape as JSON Schema (draft 2020-12), and `sample-digest.json` is a
digest of 20 invented issues that passes the checker.

Every digest, in a chat or from `render_digest.py`, has these parts in this order:

1. A bold headline: the number of comments read, how many need action today, and the biggest theme
   with its count and share.
2. **Act today**: each urgent comment with its words, why, and a suggested move; or "None found",
   with what was looked for.
3. **What people are saying**: one row per theme, largest first: the count and share with a bar,
   the mood, one or two quotes with their comment numbers, and a next step.
4. **Keep doing**: one line on what customers like most, with a quote.
5. **Worth watching**: one small theme or comment that may be an early sign.
6. **Every comment, sorted**: each theme's comment numbers, then "Act today" and "Other", and the
   tally, which adds up to the total.
7. **Notes**: four short bullets at most: how the comments were split, what was assumed, and what to
   check before acting.

`render_digest.py` writes every part from the JSON; parts 4, 5 and 7 only when `keep_doing`,
`quiet_signal` and `notes` are given.
