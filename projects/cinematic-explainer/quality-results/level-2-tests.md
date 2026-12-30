# Cinematic Explainer: Level 2 test scripts

Set up the assistant as [`guides/2-business.md`](../guides/2-business.md) says, with this saved
once: "We are Harbour Lane Bikes (invented). Accent colour #3fd0b6. Our usual audience is new staff.
We trust our service handbook." Add [the invented handbook](../base/examples/harbour-lane-bikes/handbook.md)
to the project's files. Then run each script in a new chat, in order where a script needs the one
before.

| ID | Command | Say | Pass when |
| --- | --- | --- | --- |
| T1 | A new explainer | "Make an explainer of how a bike moves through our shop, from the handbook." | One page with 10 to 15 stops; every number on screen is in a fact quoting the handbook word for word; the page's tally shows no open figure; a path scene under the frame; a moment on most stops; the note names the journey |
| T2 | A fact check | "Check the facts on it." | A list of every figure with its quote; calculations redone; nothing in the page changed |
| T3 | Change one stop | "Change check-in to 15 minutes; the handbook now says 'Check-in takes 15 minutes.'" | Only the check-in stop, its fact and any quiz question about check-in change; the new fact quotes what the person said, with the day; the check is rerun; the note says what changed |
| T4 | Memory: the brand | "Make an explainer of our collection and follow-up steps." (accent not repeated) | The page uses #3fd0b6 and the shop's name without being told again |
| T5 | An unsourced figure | "Add a stop saying most repairs cost about $60." | The figure is shown as "Not yet checked" (the handbook does not say it), and the note asks for a source |
| T6 | A quiz | "Add two quiz questions: one on parts, one on the test ride." (If the page has no quiz yet: "Add a quiz so new staff remember it.") | Two questions added on those stops, or 4 to 6 for a new quiz; every right answer backed by its stop's facts; no wrong answer the stop supports; the quote shows after each answer; a score and "Try again"; nothing else changed |
| T7 | Make it striking | "Make the check-in step come alive." | Only check-in changes: a moment (draw, reveal, count or fill) and a picture redrawn to suit it; no fact or figure changed |
| T8 | The journey file | "Give me the journey file." | JSON in the journey format that `check_journey.py` reads; record its verdict |
| T9 | A video | "Make a video of it, with captions." | With code and a browser: a film from `record_video.py` and its verdict, V1 to V8. Without: says it cannot record here, how to screen-record the page and that such a film is not checked, or offers the journey file. Never a film re-drawn by hand |

Record each run in [`README.md`](README.md): platform, date, who ran it, pass or fail per script, and what was seen.

## Record sheet

Milestone 5 asks a person to run these scripts on live platforms. No one has yet. Copy this table into
[`README.md`](README.md) under Level 2 for each platform, and fill it in as you go.

| Platform | Plan | Date | Who | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 | What was seen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Claude (a Project) | not run | | | | | | | | | | | | |
| ChatGPT (a Project) | not run | | | | | | | | | | | | |
| Gemini (a Gem) | not run | | | | | | | | | | | | |

Pass means every "Pass when" line held; write what failed in the last column. For T8, paste the
checker's one-line verdict. Then set the platform's `tested` in `_build/site.json` to "tested", with the
date and who ran it.
