# Level 1 run: a dashboard, 30 November 2026

> Round 3 is running; until it lands, the links below open round 2.

**What was given.** One fresh AI session (Claude, run as a sub-agent in Claude Code, playing a chat
app) had an artifact it was told it had made earlier, [`before.html`](before.html): a plain crew operations dashboard with a crew filter that changes four figures and hides rows, a jobs table that sorts by any column, a revenue-by-day chart and a lakeshore photo embedded. The person then sent
[`message.txt`](message.txt), the Level 1 prompt, word for word. Its link was read as this branch's
`base/INSTANT.md`. The session read no other file, fetched nothing, could not render the page and
asked nothing. The business, its numbers and its people are invented; the picture is one the
repository owner made or took.

**What came back.** [`after.html`](round-2/after.html), unedited, in the Command direction, and
[`reply.md`](round-2/reply.md), the chat reply with its four-heading note. Its notes on where the guide was
unclear are in [`friction.md`](round-2/friction.md).

**Two rounds.** Round 1 ([`round-1/`](round-1/)) used the first `INSTANT.md`. Its results kept
everything, but the three sessions and a look at the pages found faults in the guide and its kit:
a reveal cancelled the cards' hover lift, big figures overflowed two-up cards, serif figures looked
uneven, the opening fought the Editorial and Command directions (a cropped picture on the training
page, the dashboard's figures pushed off the first screen), and moving a picture meant retyping the
page. The guide and kit were fixed, and round 2 ran fresh on the fixed guide. This folder's
top-level files are round 2.

**Function, checked by the coding session that set up the test, in Chrome:**

| Check | Result |
| --- | --- |
| Content preservation (`skills/artifact-studio/scripts/check_preservation.py`) | Kept: 64 of 64 pieces of text word for word, 1 of 1 picture with its alt text, every id, field name and function |
| Working parts (a browser test that clicks each control, run on the before and the after) | The same results: the Crew A filter shows 5 jobs, 118 hours, $9,830 and 80% and hides the other rows; sorting by value puts $480 first, as before |
| Output contract (`skills/artifact-studio/scripts/check_contract.py`, page and note) | Met: one self-contained file, a viewport, a language, a reduced-motion rule, nothing hidden until a script runs, the note's four headings in order |
| Script errors, sideways scrolling at 390 pixels | None |

**Quality.** Judged by a separate reviewer: see [`../../README.md`](../../README.md#three-levels-30-november-2026).

**Limits.** One run per artifact, by an AI session, with invented data. Not run in a chat app, in
ChatGPT or Gemini, or by a person. After round 2, the kit's table fade was limited to phone widths,
where the table scrolls; round 2's dashboard had fixed that in its own page.
