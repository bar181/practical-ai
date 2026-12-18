# Contract check: Level 3 run, 2026-12-01

Invented data. `digest.md` compared, item by item, with the output contract in
`skills/feedback-themes/references/digest-format.md` (the seven parts), the contract in the
project's `AGENTS.md` (same seven parts, with the headline wording) and the output rules in
`SKILL.md`. `digest.md` is the output of `render_digest.py` with a Notes section added by hand
afterwards, because the renderer writes parts 1 to 6 only ("The notes are the writer's").

## The seven parts

| # | Contract item | Result | Evidence |
| --- | --- | --- | --- |
| 1 | Bold headline: comments read, how many need action today, biggest theme with count and share | Met | `**20 comments read. 1 needs action today. The biggest theme: Slower since 1.3, and slow on big folders (3 of 20, 15%).**` AGENTS.md's wording is "U need"; the renderer writes "1 needs", which is correct English and which `check_reply.py` accepts. Caveat: four themes tie at 3; the headline names one and does not say it is a tie (said in Notes instead) |
| 2 | Act today: each urgent comment, their words, why, suggested move; or "None found" with what was looked for | Met | One row: C5, its words, "Privacy and security: an API key is printed in plain text and the reporter's CI publishes these logs on a public page", and a move |
| 3a | What people are saying: one row per theme, largest first | Met | 8 theme rows, 3, 3, 3, 3, 2, 2, 2, 1, then Other (1) |
| 3b | A bar, count and share | Met for themes | `` `████████████████████` 3 (15%) `` down to `` `███████` 1 (5%) ``, longest 20 blocks, others in proportion. The Other row has a count and share but no bar |
| 3c | Mood | Met | unhappy, happy or asking on every theme row. Note: `SKILL.md` allows "asking"; `digest-format.md` lists only `unhappy \| happy \| mixed`. The checker does not check mood |
| 3d | One or two word-for-word quotes with comment numbers | Met | Two per theme (one for the one-comment theme), each with "(Cn)"; all 15 pass E7 and E8 in `check_digest.py`, and `check_reply.py` re-checks 17 quotes in the Markdown (15 in the table, plus Keep doing and Worth watching) |
| 3e | A next step, eight words or fewer (`SKILL.md`) | Met after one fix | Longest is 8 words ("Profile 1.3 against 1.2 on a large folder"). The first draft had a 9-word step ("Keep CSV export and colour output as they are"), found in this check, shortened to 7, then the checker and renderer were run again (`check-round-2.txt`). No script checks this rule |
| 4 | Keep doing: one line, with a quote | Met | `The output options save people time: "The --format csv option saved me an hour this week." (C2)` |
| 5 | Worth watching: one small theme or comment | Met | C20, the licence question, with its words |
| 6 | Every comment, sorted, with a tally equal to the total | Met | 9 lines (8 themes and Other), each id once, C1 to C20 all present; `Tally: 3 + 3 + 3 + 3 + 2 + 2 + 2 + 1 + 1 = 20. Every comment counted once, under its main theme.` |
| 7 | Notes: how the comments were split, what was assumed, what to check before acting | Met, by hand | Not written by `render_digest.py`; added after rendering. Covers the split (issue body, C1 = issue 101), the tie, the one-comment urgent theme, C20 and C8 judgements, invented data, and "check the quotes before you use them in public" |
| - | Order: 1 to 7 as listed | Met | Headings in order: headline, Act today, What people are saying, Keep doing, Worth watching, Every comment sorted, Notes |

## The rules in AGENTS.md

| Rule | Result | Evidence |
| --- | --- | --- |
| No invented comments, numbers, customers or quotes | Met | Comments come from `number_comments.py`; counts and shares are computed by the renderer from the coding; every quote passes the checker |
| Urgent outranks frequent | Met | C5 is one comment and sits first, in Act today, above every theme |
| Do not guess who wrote a comment | Met | No author details. "The reporter's CI" and "a user's legal team" restate what C5 and C20 say |
| Examples use invented data and say so | Met | First line of Notes |
| Stop before anything is sent | Met | Nothing sent, posted or replied to; the Notes say so |

## Result

All 7 parts and all 5 rules met, with two conditions: part 7 exists only because it was added by
hand (the renderer alone gives 6 of 7), and part 3e needed one fix that no script would have found.
`check_digest.py digest.json --strict` exits 0, and `check_reply.py comments.json digest.md` exits
0 on the final Markdown.
