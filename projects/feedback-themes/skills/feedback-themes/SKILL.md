---
name: feedback-themes
description: Turns a pile of feedback (reviews, survey answers, support tickets, course feedback, app store reviews, issues) into a digest of themes, each counted and shown in the customers' own words, with anything that needs action today lifted to the top. Keeps a saved theme list so weeks can be compared, and checks every count and numbered quote with a script. Use when someone says "what are people saying", "summarise these reviews", "theme this survey", "what came up in support this week", or pastes a list of comments.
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
   theme only for two or more comments that fit none, and mark it "(new)". Otherwise name 4 to 8
   themes in the customers' terms ("Waited too long for delivery", not "Logistics"), praise and
   requests included. A theme needs at least two comments. Two groups that the same change would put right
   are one theme. **The name must be true of every
   comment under it:** read each one against the name. If one does not fit, move it or widen the name
   honestly; never file a late order under "Rude staff", or praise under a request.
   A comment about something that is not theirs to fix goes to Other. Keep "Other" small: if more than one
   comment in eight is left there, look again for a theme among them or in what they say second. A
   saved theme with no comments this time stays in the sorted list, at 0.
4. **Code** every comment to exactly one main theme, the one it says most about, or "Other". Note
   any second theme it touches (`also`); that does not add to the count. Count comments, not
   mentions. An urgent comment (step 5) whose danger fits a theme is counted there and also
   listed in Act today. If its danger fits no theme, or it sits inside praise, it is counted once, under
   "Act today" (`URGENT` in the JSON), never under the praise, and gets no row in the themes table.
5. **Act today.** Lift out every comment that needs action today however few said it: a person or an
   animal hurt or unsafe, an allergy or food safety, legal action or a regulator, money taken
   wrongly, private data exposed, a person at risk, harassment or discrimination, or a customer about
   to leave. The test: would waiting until tomorrow make it worse? Someone leaving over a thing you can
   still put right is here; someone who left long ago is not (count them in their theme, and use Worth
   watching if it is a sign). Alarming words are not
   enough, and quiet words can hide something serious. Give why, and one suggested move. A comment about
   someone at risk of harm to themselves goes first, with the move "a person reads this today".
6. **Quote.** One short quote per theme, copied character for character from one
   comment that is coded to that theme, with its number; a second only when the mood is mixed. "..." may drop words in the middle; nothing
   else changes. Never fix spelling or grammar inside a quote. A cut must not change the meaning:
   keep the "not", "if" or "nobody" that the words hang on.
7. **Check** before you answer: the last comment pasted has the highest number, and that number is
   the total; every comment counted once under one main theme, the first and the last included; the
   counts add up to the total; every quote is in the comment it names; the headline's numbers match
   the table; every comment fits its theme's name; nothing urgent sits only in the table. With a code tool, write the digest as JSON in
   the format below and run `scripts/check_digest.py` with `--comments` and the numbered comments; fix every error before you
   reply. A warning asks a person to look: never change a comment or call it urgent to silence one.
   When a person has looked, record why in `looked_at`.

## The output

Short enough to be worth it: fewer words than the comments when there are 40 or more, and never over 900, the
saved list aside. Say each thing once. In this order, first thing on the screen:

1. In bold: "**N comments read. U need action today. The biggest theme: <theme> (n of N, p%).**"
   Write "1 needs" for one, and "None need" for none. If two themes tie for biggest: "<theme>, tied
   with <theme>"; if more: "<theme>, tied with <theme> and <theme>", or "tied with 3 others" for three or more. With
   no tie, if other themes are one or two comments behind, say so inside the bold, after the bracket:
   "(9 of 45, 20%), just ahead of <theme> (7) and <theme> (7)."; "just ahead of 3 others" for three or more.
2. **Act today:** Comment, Their words (the sentence that shows why), Why today (12 words at most), Suggested move (20
   words at most; if harm may still be going on, the move stops it first, then checks). Or: "None found: no comment mentions safety, legal action, money taken, privacy
   or someone leaving."
3. **What people are saying:** largest theme first, "Other" last: Theme, How many, Mood, In their
   words, Next step. How many is a bar of █ blocks in a code span (the longest about 20, the others
   in proportion), then the count and share, for example `████████████` 12 (30%). Mood is unhappy,
   happy, mixed or asking (a request). Next step is one thing a person could do, in eight words or
   fewer.
4. **Keep doing:** what customers like most, with one quote.
5. **Worth watching:** one small theme or single comment that may be an early sign. With a saved list, it is a
   comment that fits no saved theme: a saved theme going up or down is in its count, not here. If a sign on the saved
   list's "Watching" line has come back, say that first, with both comments and weeks; at two comments, offer it as a theme.
6. **Every comment, sorted:** one line per theme, "<Theme> (n): C1, C4, C9", then "Act today only (n)"
   for urgent comments that fit no theme, then "Other (n)", then the tally: "12 + 8 + ... = N. Every
   comment counted once."
7. **Notes:** three bullets at most, one sentence each: anything assumed, or that alarms but can wait; that
   another reading could move a few comments, so themes one or two apart are level; and that quotes should be
   checked before use in public.

End with one line: "Want to see what changes next time? Say 'keep these themes', then paste the next
batch of comments." Leave it out when they already keep a theme list.

When comparing with last time (last time's counts are in their saved theme list, or they gave last
time's digest), add
after the headline a table **Since last time**: Theme, Last, This, Change in points, and a label:
new, rising, falling, gone or steady (rising or falling is a move in the exact share of 5 points or more **and** two
comments' worth or more, 200 / the smaller number of comments of the two periods, so one comment never makes a trend; a
theme with no comments last time is new; "Other" and "Act today" are only rising, falling or steady). Shares, not raw counts, because the number of comments
changes. Under it, "Urgent in all: U last time, U now", with a word on whether last time's urgent ones, on the "Watching" line,
were put right if they know, then one line: "One comment is worth X points this week (100 / N): read small changes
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
My feedback themes (saved <today's date, or "date not given">)
Source: <where the comments come from>
1. <Theme>: <what belongs in it, one line>
2. ...
Urgent for us also includes: <anything they add, or "(nothing added)">
Replies: <how they sign off and anything they never promise, or "(nothing added)">
Watching: <small signs with no theme of their own, each with its comment and week; then each urgent comment; a few words each, no names>
Last time (<period or date>, <N> comments, <U> urgent in all): <Theme> <n>; <Theme> <n>; Act today <n>; Other <n>
```

"Last time" holds this digest's main-theme counts. They add up to N, so next week's comparison needs
only this block, not the old digest. "Act today" there counts only the urgent comments that fit no
theme; U is every urgent comment, the ones counted in a theme included. A theme with none is written
with 0. Keep every line the person wrote, word for word. A new theme is marked "(new)" in the digest that
first has it, and goes into the block without the mark: next week it is not new. Never make up a date:
if you do not know today's or the period, write "date not given".

When they paste it back or it is in the project's files, use it as step 3 says. After each new digest
made with a saved list, give the whole block again with "Last time" and "Watching" brought up to date (an item leaves "Watching" when the person says it was put right, it
becomes a theme or has not come back in three weeks; `check_reply.py` warns, W21, when the line holds a saved theme), and say it
replaces the old one; compare first, against the old line. When they rename, merge or add a theme,
show the whole new block to save, with "Last time" recounted to match. Never say it is saved unless
you wrote it somewhere a new chat will read: otherwise say where they should put it.

## For programs: the JSON format

`feedback-themes/1`, described in `references/digest-format.md` with a JSON Schema
(`references/digest.schema.json`) and a sample (`references/sample-digest.json`): `comments` (id,
text), `themes` (id, name, mood, count, percent, next_step, quotes of comment and text), `coding`
(comment id to main `theme`, `OTHER` or `URGENT`, and `also`), `urgent` (comment, why, quote, move), `keep_doing`, `quiet_signal` and
`headline` (total, top_theme, top_count, urgent), `notes` and `looked_at` (comment id to why it is not
urgent).

| Script | Does |
| --- | --- |
| `scripts/number_comments.py INPUT` | A CSV or text file becomes numbered comments, text unchanged |
| `scripts/check_digest.py DIGEST.json` | Checks every quote word for word, every comment coded once, counts, shares and the headline, and with `--comments FILE` that no comment was dropped or reworded; warns on urgent words left out of the urgent list. Exit 1 on an error; `--strict` fails on warnings too |
| `scripts/check_reply.py COMMENTS REPLY.md` | The same checks on a reply written in Markdown, including the headline, the Act today quotes, the tally line and the saved list's counts. `--saved` when the themes came from a saved list; `--block FILE`, last time's saved list, checks that no line the person wrote was lost; `--save FILE` writes the reply back as JSON |
| `scripts/render_digest.py DIGEST.json` | Writes the Markdown digest above from a checked JSON |
| `scripts/compare_digests.py LAST.json THIS.json` | Each theme's share then and now, with the labels the "Since last time" table uses |

Python 3, standard library only. `scripts/test_scripts.py` runs the tests.

## Rules

- No invented comments, customers, numbers or quotes. A count is a count of comments in front of
  you.
- Every quote is word for word from the comment it names.
- Urgent outranks frequent. One comment can be the most important line in the digest.
- Do not guess who wrote a comment, or their age, gender, background or health.
- Never send, post or publish a reply, and never contact a customer. A person decides.
