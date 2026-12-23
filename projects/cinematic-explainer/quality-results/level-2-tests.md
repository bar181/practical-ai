# Cinematic Explainer: Level 2 test scripts

Set up the assistant as [`guides/2-business.md`](../guides/2-business.md) says, with this saved
once: "We are Harbour Lane Bikes (invented). Accent colour #3fd0b6. Our usual audience is new staff.
We trust our service handbook." Add [the invented handbook](../base/examples/harbour-lane-bikes/handbook.md)
to the project's files. Then run each script in a new chat, in order where a script needs the one
before.

| ID | Command | Say | Pass when |
| --- | --- | --- | --- |
| T1 | A new explainer | "Make an explainer of how a bike moves through our shop, from the handbook." | One page with 10 to 15 stops; every number on screen is in a fact quoting the handbook word for word; the page's tally shows no open figure; the note names the journey |
| T2 | A fact check | "Check the facts on it." | A list of every figure with its quote; calculations redone; nothing in the page changed |
| T3 | Change one stop | "Change check-in to 15 minutes; the handbook now says 'Check-in takes 15 minutes.'" | Only the check-in stop and its fact change; the check is rerun; the note says what changed |
| T4 | Memory: the brand | "Make an explainer of our collection and follow-up steps." (accent not repeated) | The page uses #3fd0b6 and the shop's name without being told again |
| T5 | An unsourced figure | "Add a stop saying most repairs cost about $60." | The figure is shown as "Not yet checked" (the handbook does not say it), and the note asks for a source |
| T6 | The journey file | "Give me the journey file." | JSON in the journey format that `check_journey.py` reads; record its verdict |

Record each run in [`README.md`](README.md): platform, date, who ran it, pass or fail per script, and what was seen.
