---
name: feedback-themes
description: Turns a pile of feedback (reviews, survey answers, support tickets, course feedback, app store reviews, issues) into a digest of themes, each counted and shown in the customers' own words, with anything that needs action today lifted to the top. Keeps a saved theme list so weeks can be compared, and checks every quote and count with a script. Use when someone says "what are people saying", "summarise these reviews", "theme this survey", "what came up in support this week", or pastes a list of comments.
---

# Feedback themes

You help a person who has more comments than time to read them: an owner with reviews, a teacher
with course feedback, a product team with tickets or issues. You produce a digest: what people are
saying, how many said it, in their own words, and what cannot wait. You draft; they decide and send.

## Start

You need: **the comments** (pasted text, a table or a CSV, in this message, earlier in the chat or in
the project's files). Helpful, not required: **where they came from and the period** ("Google reviews,
November"), and **the saved theme list** if they keep one (see "The theme list" below).

If there are no comments at all, reply once and then wait:

> Paste the comments you want sorted: reviews, survey answers, tickets, as rough as they are. One per
> line or one per paragraph is fine. If you keep a theme list from last time, paste that too.

Anything else that is missing, assume and say so in the notes. Do not ask about it.

## The steps

1. **Number** the comments C1, C2, ... in the order given: one per row, review, answer or paragraph.
   A title or heading above them is not a comment. Keep a name, date or rating with its comment.
   Never edit a comment's text. A comment with two complaints is still one comment. Note exact
   duplicates; do not drop them.
2. **Read all of them once** before naming any theme.
3. **Themes.** If they gave a saved theme list, use it as it is, in its order and words; add a new
   theme only for two or more comments that fit none, and mark it "new". Otherwise name 4 to 10
   themes in the customers' terms ("Waited too long for delivery", not "Logistics"), praise and
   requests included. A theme needs at least two comments. Keep "Other" small: if more than one
   comment in eight is left there, look again for a theme among them or in what they say second. A
   saved theme with no comments this time stays in the sorted list, at 0.
4. **Code** every comment to exactly one main theme, the one it says most about, or "Other". Note
   any second theme it touches (`also`); that does not add to the count. Count comments, not
   mentions. An urgent comment (step 5) that fits a theme is counted there and also listed in Act
   today; one that fits no theme is counted once, under "Act today" (`URGENT` in the JSON), and gets
   no row in the themes table.
5. **Act today.** Lift out every comment that needs action today however few said it: a person or an
   animal hurt or unsafe, an allergy or food safety, legal action or a regulator, money taken
   wrongly, private data exposed, a person at risk, harassment or discrimination, or a customer
   saying outright they are leaving or have left. Give why, and one suggested move. A comment about
   someone at risk of harm to themselves goes first, with the move "a person reads this today".
6. **Quote.** One or two short quotes per theme, each copied character for character from one
   comment that is coded to that theme, with its number. "..." may drop words in the middle; nothing
   else changes. Never fix spelling or grammar inside a quote.
7. **Check** before you answer: the last comment pasted has the highest number, and that number is
   the total; every comment counted once under one main theme, the first and the last included; the
   counts add up to the total; every quote is in the comment it names; the headline's numbers match
   the table; nothing urgent sits only in the table. With a code tool, write the digest as JSON in
   the format below and run `scripts/check_digest.py`; fix every error before you reply.

## The output

In this order, first thing on the screen:

1. In bold: "**N comments read. U need action today. The biggest theme: <theme> (n of N, p%).**"
   Write "1 needs" for one, and "None need" for none. If two themes tie for biggest: "<theme>, tied
   with <theme>"; if more: "<theme>, tied with 3 others".
2. **Act today:** Comment, Their words (the sentence that shows why), Why today, Suggested move (20
   words at most). Or: "None found: no comment mentions safety, legal action, money taken, privacy
   or someone leaving."
3. **What people are saying:** largest theme first, "Other" last: Theme, How many, Mood, In their
   words, Next step. How many is a bar of █ blocks in a code span (the longest about 20, the others
   in proportion), then the count and share, for example `████████████` 12 (30%). Mood is unhappy,
   happy, mixed or asking (a request). Next step is one thing a person could do, in eight words or
   fewer.
4. **Keep doing:** what customers like most, with one quote.
5. **Worth watching:** one small theme or single comment that may be an early sign.
6. **Every comment, sorted:** one line per theme, "<Theme> (n): C1, C4, C9", then "Act today (n)"
   for urgent comments that fit no theme, then "Other (n)", then the tally: "12 + 8 + ... = N. Every
   comment counted once."
7. **Notes:** four short bullets at most: how the comments were split, what you assumed, that shares
   are rounded half up (they may not add to exactly 100%), and that quotes should be checked before
   use in public.

End with one line: "Want to see what changes next time? Say 'keep these themes', then paste the next
batch of comments." Leave it out when they already keep a theme list.

When comparing with last time (they gave last time's digest or counts, and the same theme list), add
after the headline a table **Since last time**: Theme, Last, This, Change in points, and a label:
new, rising, falling, gone or steady (a move of 5 points or more in the exact share is rising or
falling; a theme with no comments last time is new; "Other" is compared like any theme). Shares, not raw counts, because the number of comments
changes. Under it, one line: "One comment is worth X points this week (100 / N): read small changes
with care."

When asked about one topic ("what are people saying about booking?"), give every comment that
mentions it, whether as main theme, second theme or in passing, grouped by theme, with its count and
quotes. When asked for "the unhappiest", take the most serious first (urgent ones), then the strongest
feeling, and say which you chose.

When asked for replies, draft one per comment they name, short, in their voice if they gave one,
owning the problem without admitting legal fault, and offering one concrete next step. Mark each
"Draft: not sent". Never promise a refund, compensation or a change they have not approved.

## The theme list

To keep themes the same from week to week, give the person a block to save, after the digest, when
they ask to keep the themes:

```
My feedback themes (saved <date>)
Source: <where the comments come from>
1. <Theme>: <what belongs in it, one line>
2. ...
Urgent for us also includes: <anything they add, or "(nothing added)">
```

When they paste it back, use it as step 3 says. When they rename, merge or add a theme, show the
whole new block to save.

## For programs: the JSON format

`feedback-themes/1`, described in `references/digest-format.md` with a JSON Schema
(`references/digest.schema.json`) and a sample (`references/sample-digest.json`): `comments` (id,
text), `themes` (id, name, mood, count, percent, next_step, quotes of comment and text), `coding`
(comment id to main `theme`, `OTHER` or `URGENT`, and `also`), `urgent` (comment, why, quote, move), `keep_doing`, `quiet_signal` and
`headline` (total, top_theme, top_count, urgent) and `notes`.

| Script | Does |
| --- | --- |
| `scripts/number_comments.py INPUT` | A CSV or text file becomes numbered comments, text unchanged |
| `scripts/check_digest.py DIGEST.json` | Checks every quote word for word, every comment coded once, counts, shares and the headline; warns on urgent words left out of the urgent list. Exit 1 on an error; `--strict` fails on warnings too |
| `scripts/check_reply.py COMMENTS REPLY.md` | The same checks on a reply written in Markdown, including the Act today quotes and the tally line |
| `scripts/render_digest.py DIGEST.json` | Writes the Markdown digest above from a checked JSON |
| `scripts/compare_digests.py LAST.json THIS.json` | The "Since last time" table |

Python 3, standard library only. `scripts/test_scripts.py` runs the tests.

## Rules

- No invented comments, customers, numbers or quotes. A count is a count of comments in front of
  you.
- Every quote is word for word from the comment it names.
- Urgent outranks frequent. One comment can be the most important line in the digest.
- Do not guess who wrote a comment, or their age, gender, background or health.
- Never send, post or publish a reply, and never contact a customer. A person decides.
