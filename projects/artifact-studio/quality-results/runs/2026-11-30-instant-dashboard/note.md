# Level 1 run: a dashboard, 30 November 2026

**What was given.** One fresh AI session (Claude, run as a sub-agent in Claude Code, playing a chat
app) had an artifact it was told it had made earlier, [`before.html`](before.html): a plain crew operations dashboard with a crew filter that changes four figures and hides rows, a jobs table that sorts by any column, a revenue-by-day chart and a lakeshore photo embedded. The person then sent
[`message.txt`](message.txt), the Level 1 prompt, word for word. Its link was read as this branch's
`base/INSTANT.md`. The session read no other file, fetched nothing, could not render the page and
asked nothing. The business, its numbers and its people are invented; the picture is one the
repository owner made or took.

**What came back.** [`after.html`](after.html), unedited, in the Command direction, and
[`reply.md`](reply.md), the chat reply with its four-heading note. Its notes on where the guide was
unclear are in [`friction.md`](friction.md).

**Three rounds.** Round 1 ([`round-1/`](round-1/)) kept everything, but its sessions and a look at the pages found faults in the guide and its kit: a reveal cancelled the cards' hover lift, big figures overflowed two-up cards, serif figures looked uneven, the opening fought the Editorial and Command directions, and moving a picture meant retyping the page. Round 2 ([`round-2/`](round-2/)) fixed those; an independent reviewer scored it 58 (modest) and found openings too tall on a phone, figures too small, tables that scrolled sideways, a web font that never loaded and, on the dashboard, an empty opening and a count-up that briefly showed wrong figures. The guide and kit were fixed again, and round 3 ran fresh. This folder's top-level files are round 3.

**Function, checked by the coding session that set up the test, in Chrome:**

| Check | Result |
| --- | --- |
| Content preservation (`skills/artifact-studio/scripts/check_preservation.py`) | Kept: 64 of 64 pieces of text word for word, 1 of 1 picture with its alt text, every id, field name and function |
| Working parts (a browser test that clicks each control, run on the before and the after) | The same results: the Crew A filter shows 5 jobs, 118 hours, $9,830 and 80% and hides the other rows; sorting by value puts $480 first, as before |
| Output contract (`skills/artifact-studio/scripts/check_contract.py`, page and note) | Met: one self-contained file, a viewport, a language, a reduced-motion rule, nothing hidden until a script runs, the note's four headings in order |
| Script errors, sideways scrolling at 390 pixels | None |

**Quality.** A separate AI reviewer rendered the before and the after at phone and desktop size: **62, modest**. Glad to share? no: it is tidier (better bar chart, status pills, glass KPI tiles), but at a glance it is the same dark-header dashboard as before. On a phone the job list became a long scroll. The shoreline photo, the one picture of the crews' work, is pushed to the bottom and made smaller. The full review: [`../2026-11-30-instant-quality/round-3.md`](../2026-11-30-instant-quality/round-3.md).

**Limits.** One run per artifact in each round, by an AI session, with invented data. Not run in a chat app, in
ChatGPT or Gemini, or by a person. After round 2, the kit's table fade was limited to phone widths,
where the table scrolls; round 2's dashboard had fixed that in its own page.
