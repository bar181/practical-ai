# Level 1 run: enhance an existing artifact, 30 November 2026

**What was given.** One fresh AI session (Claude, run as a sub-agent in Claude Code, playing a chat
app) had an artifact it was told it had made earlier, [`before.html`](before.html): a plain October
update for an invented landscaping company, with the owner's garden picture embedded, four number
boxes, an October and September switch, a table, two bars and a note about a second van. The person
then sent [`message.txt`](message.txt), the Level 1 prompt, word for word. The link in it was read as
this branch's `base/AI-INSTRUCTIONS.md`, which holds the new section "Enhance something already
made". The session read no other file, fetched nothing, could not render the page and asked nothing.
The garden picture is one the repository owner made with AI image tools; the company and its numbers
are invented.

**What came back.** [`after.html`](after.html), unedited, and [`reply.md`](reply.md), its chat reply
with the four-heading note. Its own notes on where the guide was unclear are in
[`friction.md`](friction.md).

**Checked afterwards by the coding session that set up the test, in Chrome at 390 by 844:**

| Acceptance line (from `_build/site.json`) | Result |
| --- | --- |
| One message, no setup, no questions first | Pass. One reply, no question asked |
| Every heading, sentence, number, name, date, link and picture kept | Pass. All 26 lines of text on the original page appear on the new one, word for word. The picture's data is identical, with the same alt text |
| Every working part still works | Pass. The October and September switch changes the four numbers with scripts on, and now also with scripts off |
| Visible craft added | Pass. The picture opens the page full width with one warm grade and a slow pan and zoom as you scroll; the cards are layered; sections rise in and the bars draw themselves. With reduced motion every part shows at once; with scripts off the sections fade in as you scroll and end fully shown |
| The whole artifact comes back, with the note | Pass. One complete file and the four headings. The note names what moved (the chart now comes before the table, the picture sits behind the title) and that the switch was rebuilt |

No script errors and no sideways scrolling, before or after.

**Limits.** One run, by an AI session, with invented data. It was not run in a chat app, in ChatGPT
or Gemini, or by a person. The look is quiet: the guide sent it to the analyst voice, so the change is
clear but restrained. The session's two main friction points (it could not retype the embedded
picture in a full reply, and "do not reword" clashed with rules that ask for new words) were written
into the guide afterwards as the choices this run made; the rest are listed in `friction.md` and not
yet fixed.
