# The digest format: `feedback-themes/1`

One JSON file per digest. A program writes it, `scripts/check_digest.py` checks it against its own
comments, `scripts/render_digest.py` writes the same Markdown as the Level 1 reply, and
`scripts/compare_digests.py` sets two periods side by side. Standard library only.

## Contents

- [The fields](#the-fields)
- [What the checker reports](#what-the-checker-reports)
- [The output contract](#the-output-contract)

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
      "saved": true,
      "quotes": [ { "comment": "C4", "text": "Words copied exactly from C4" } ]
    }
  ],
  "coding": {
    "C1": { "theme": "T1", "also": ["T3"] },
    "C2": { "theme": "OTHER" },
    "C7": { "theme": "URGENT" }
  },
  "urgent": [
    { "comment": "C7", "why": "Safety: an allergic reaction", "quote": "Words from C7", "move": "What to do today: a warning if left out" }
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
| `saved` | Optional, on a theme: it came from the person's saved list, so one comment or none this time is not a warning |
| `other_quotes` | Optional: one or two quotes for the Other row, from comments coded `OTHER` |
| `other_next_step` | Optional: a next step for the Other row |
| `looked_at` | Optional: comment ids a person has read and judged not urgent, each with why: `{"C6": "a moan about password rules"}`. It answers W1 for that comment |
| `headline` | Optional. When present, `total` is the number of comments, `top_theme` the largest theme (any of them, if tied), `urgent` the length of the urgent list |
| `notes` | Optional list of lines; `render_digest.py` writes them last |

Quotes are compared after making quotes, dashes, ellipses and white space uniform. Case and every
letter must match.

## What the checker reports

Errors E1 to E13 make the digest fail (exit 1): a missing or doubled comment, a comment without a
theme, a count or percent that does not match, a theme with comments but no quote, a quote that is
not in its comment or comes from a comment in another theme, an urgent entry that does not hold, a
wrong headline, a key repeated inside one JSON object (a comment coded twice), a field of the wrong
type or not in this format (your own may start with `x_`). With `--comments comments.json` it also fails when a comment was dropped, added or reworded since
it was collected (E13): run it that way in a pipeline, because the digest carries its own copy.

Warnings ask a person to look, and fail only with `--strict`: a comment with words that
often need action today but not in the urgent list (W1), more than one comment in eight, and more than
two, coded `OTHER` (W2), two comments that are word for word the same (W3), a theme with no comments this time
(W4), a next step over eight words (W5), a theme with one comment (W6), a quote that starts straight
after "not", "nobody" or "if", or whose "..." leaves one out (W8), a mood outside the four (W9), an urgent
entry with no suggested move (W13), and a theme named for a kind of comment, such as "General comments" or
"Complaints" (W19). W4 and W6 do not apply to a theme marked
`saved`. An urgent comment counted under a happy theme is a warning too (W16). `check_reply.py` adds its own: no bold
headline, a saved list whose "Last time" line is missing or does not hold this digest's counts (E14), a count or a quote it
cannot read, and an Act today row with no quote or no comment number are errors; a missing part (W7), a bar out
of proportion (W11), parts or themes out of order (W14), a headline that hides a tie or a lead of one or two
(W17), a saved list that still says "(new)" (W18) and words outside the quotation marks in Act today (W20)
are warnings. With `--block LAST.md`, last time's saved list, it also fails when a line the person keeps was
lost, a theme is neither saved nor marked "(new)" (E15), or a "Since last time" table has a wrong count or
label (E16); without `--block` that table is a warning (W12). In both scripts, words in double quotation marks that carry no number and are in no comment
are an error in a reply's themes table; elsewhere three words or more (two in an urgent entry's `why`) are a
warning (W10), and so are words in italics beside the number of a comment that does not hold them. Words in single marks or italics with no number are not read. A line that names a
comment not in this digest is a warning (W15): it may be last week's.

All the scripts that read a file take `-` for standard input. Exit 0 is a pass, 1 is a fault found, and
2 is an input that could not be read, with one line on standard error.

What no checker can catch: a quote that is word for word but cut with "..." so it means something
else (a "not" or "if" right beside the cut is a warning), a quote of the wrong sentence, an invented quote of two words
in prose, a false source, sarcasm quoted as praise, a claim written without quotation marks, a comment coded to the wrong
theme, and **an urgent comment in quiet words that the digest leaves out**. A person reads the
comments behind a "None found"; the checker proves the arithmetic and the words.

The urgent words are a short list in `scripts/fb_common.py`. They are a prompt for a person to look,
not a decision. A comment can be urgent with none of them, and harmless with several.

## The output contract

`digest.schema.json` holds the shape as JSON Schema (draft 2020-12), and `sample-digest.json` is a
digest of 20 invented issues that passes the checker.

Every digest, in a chat or from `render_digest.py`, has these parts in this order:

1. A bold headline: the number of comments read, how many need action today, and the biggest theme
   with its count and share. A tie is named ("tied with ..."), and so is a lead of only one or two comments
   ("just ahead of ..."), because another reading could reverse it.
2. **Act today**: each urgent comment with its words, why, and a suggested move; or "None found",
   with what was looked for.
3. **What people are saying**: one row per theme, largest first: the count and share with a bar,
   the mood, one or two quotes with their comment numbers, and a next step.
4. **Keep doing**: one line on what customers like most, with a quote.
5. **Worth watching**: one small theme or comment that may be an early sign. With a saved list, a comment that fits no saved theme;
   a saved theme's rise or fall is in its count. A sign on the list's "Watching" line that comes back is named first.
6. **Every comment, sorted**: each theme's comment numbers, then "Act today only" and "Other", and the
   tally, which adds up to the total.
7. **Notes**: three short bullets at most (the checker warns above four): what was assumed, and what to check
   before acting.

`render_digest.py` writes every part from the JSON; parts 4, 5 and 7 only when `keep_doing`,
`quiet_signal` and `notes` are given.
