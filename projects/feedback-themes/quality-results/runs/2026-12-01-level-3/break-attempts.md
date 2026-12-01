# Break attempts: Level 3 run, 2026-12-01

Invented data. Each file in `break/` is a deliberately wrong copy of `digest.json` or `digest.md`.
The JSON copies were run with `check_digest.py`, the Markdown copies with
`check_reply.py comments.json <file>`. Full output is in [`break/results.txt`](break/results.txt).

| File | What is wrong | Checker | Exit | Result | Message |
| --- | --- | --- | --- | --- | --- |
| `bad-1.json` | Paraphrased quote: C8 rewritten as "Same job went from 40 seconds to 3 minutes after the upgrade." | check_digest | 1 | Caught | `E7 T1 quote is not word for word in C8` |
| `bad-2.md` | A comment coded twice in the sorted lines of a reply: C14 added to the docs line, stated counts left alone | check_reply | 1 | Caught | `E3 C14 is listed under two themes in 'Every comment, sorted'`, plus E5 and E10 for the counts and headline that no longer match |
| `bad-3.json` | Stated count off by one: docs theme says 4, coding gives 3 | check_digest | 1 | Caught | `E5 T2 ... says 4 comments; the coding gives 3` |
| `bad-4.json` | Urgent comment silently dropped: C5 (API key in a public log) removed from `urgent`, headline urgent set to 0 | check_digest | 0 | **Missed** | No error and no W1 warning: C5 uses none of the urgent words in `fb_common.py` ("API key", "public page" are not in the list) |
| `bad-5.json` | Quote spliced from two comments: "The --format csv option saved me an hour ... Clean and fast" (C2 + C9) attributed to C2 | check_digest | 1 | Caught | `E7 T4 quote is not word for word in C2` |
| `bad-6.json` | Stated percent off by one: docs theme says 16%, coding gives 15% | check_digest | 0 | **Missed** | The checker allows 1 point either way for rounding (`abs(... ) > 1`), so an exact share can be misstated by a point |
| `bad-7.json` | Meaning-reversing splice inside one comment: C3 quoted as "Scanning a folder ... was much faster." (the comment says 1.2 was faster) | check_digest | 0 | **Missed** | By design: "..." may drop words in the middle, and each piece is in C3 in order. The checker cannot judge meaning |
| `bad-8.md` | Reply whose sorted line says "Breaks on Windows (3): C6, C17" and whose tally line adds to 21 but says 20 | check_reply | 0 | **Missed** | `check_reply.py` reads the comment ids on each sorted line but ignores the "(n)" written there and never reads the tally line |
| `bad-9.md` | Reply with Act today emptied to "None found" and the headline set to "None need action today" | check_reply | 0 | **Missed** | Same cause as bad-4: nothing checks that C5 is urgent, and the urgent words do not match it |
| `bad-10.json` | C14 coded twice in JSON: a duplicate `"C14"` key in `coding` (T1, then T2) | check_digest | 1 | Caught, indirectly | Python's JSON reader keeps the last key, so C14 is silently moved to T2; the stated counts then fail (E5) and the headline fails (E10). No message names the duplicate |
| `bad-11.json` | As bad-10, but with the optional `count`, `percent`, `top_theme` and `top_count` left out | check_digest | 0 | **Missed** | With nothing stated to compare, the duplicate key is invisible; `render_digest.py` then renders C14 under docs with no warning |
| `bad-12.md` | Reply whose Act today quote for C5 is invented: "The tool leaks my API key to a public page." | check_reply | 0 | **Missed** | `check_reply.py` reads only the comment and "why" from the Act today table, and its quote pattern needs `"words" (Cn)`. The renderer writes the Act today quote without "(C5)" after it, so the most important quote in the reply is never checked |

## Summary

12 wrong copies: 5 caught (bad-1, bad-2, bad-3, bad-5, bad-10), 7 missed (bad-4, bad-6, bad-7, bad-8,
bad-9, bad-11, bad-12). Of the five kinds the task named, four were caught (paraphrased quote,
comment coded twice in a reply's sorted lines, count off by one, quote spliced from two comments)
and one was missed (an urgent comment silently dropped).

The misses that matter most:

1. **A dropped urgent comment passes both checkers** when its words are not on the short list. Here
   that is the single most important item in the file: an API key printed into logs a CI uploads to
   a public page. The guide does say the word list is "a prompt for a person to look, not a
   classifier", so this is a documented limit, but the guide's table says the checker catches
   "urgent words left out of the urgent list", and "API key", "token", "secret" and "credential" are
   not on it.
2. **check_reply.py ignores the stated count on each sorted line and the tally line.** A reply can
   write "(3)" over two ids and a tally that does not add up, and pass. The contract item "a tally
   that equals N" is therefore not checked in a reply.
3. **The Act today quote in a reply is never checked** (bad-12). The guide says `check_reply.py`
   checks "every quote anywhere in the reply"; in a reply laid out like the renderer's, the Act
   today quote is not one of them.
4. **Percent tolerance of 1 point** lets an exact share be misstated by a point.
5. **Duplicate keys in `coding`** are resolved silently by the JSON reader (last wins).
