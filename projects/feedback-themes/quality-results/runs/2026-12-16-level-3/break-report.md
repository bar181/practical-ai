# Breaking the feedback digest checker

45 invented help desk comments. Run from the `eng` folder, with `S=skills/feedback-themes/scripts`. The tool's own files
were not changed (checksums match before and after). The fixes below are proposals; none was tried in the code.

## The result

- **The pipeline works.** 53 tests pass. `out/digest.json` passes `check_digest.py` (exit 0), renders to
  `out/digest.md`, passes `check_reply.py --save`, and renders again **byte for byte the same**. Both JSON files are
  valid against the schema.
- **`check_digest.py --strict` does not pass (exit 1), and cannot honestly.** C6 ("password reset AGAIN. every 30 days
  is madness") trips W1 on "password". The only ways out are to list a complaint about password rules as urgent, or to
  edit the comment. I did neither.
- **52 wrong digests and replies: 15 caught, 37 missed.** 30 legitimate variants: 16 false alarms, 14 fine.
  `--strict` caught nothing that the plain run missed. It is ignored by `check_reply.py`.
- Of the 37 misses, ten need judgement a script cannot give (D01, D08, D10, D12, D22, D23, R01, R12, R22, R25), and one is
  harmless once rendered, because the format allows it (D26). The other 26 can be fixed or at least flagged.
- The three comments that truly need action today (C11 pay reviews and sickness letters exposed, C20 a code read out
  to a caller from a mobile, C30 a hot, bulging laptop) contain **none** of the urgent words. The only comment the list
  flags in this file is a harmless one.

## Misses, ranked by harm

1. **Every quote the pattern cannot read is skipped in silence** (R02, R03, R04, R05, R06, R26). An invented quote passes if
   it is in single quotes, in italics, written `"..." - C4`, has no number, or has a quote inside it. The worst are in
   Act today. *Fix:* `check_reply.py`, `parse()`: an Act today row whose words yield no quote is an error; in the
   themes table, a cell that names more C-numbers than quotes parsed is an error; elsewhere, a quoted string of
   three words or more with no number is a warning. Print how many quotes were not checked.
2. **The three urgent comments can vanish with no warning** (D01, R01, R22), and the page then states "None found: no comment
   mentions ... privacy". *Fix:* `fb_common.py`, `URGENT_WORDS`: add words such as "bulg", "swollen", "overheat", "runs hot",
   "smok", "the code", "sickness", "pay review", "medical". In `check_digest.py`, `check()`, warn when the urgent list is
   empty, so a person reads for quiet ones.
3. **`check_digest.py` trusts the digest's own copy of the comments** (D02, D03). A comment dropped or reworded by the model
   passes. *Fix:* `check_digest.py`, `main()`: `--comments comments.json`, an error for any id or text that differs. Until
   then, put this in the guide: render, then run `check_reply.py comments.json digest.md`. I ran that and it caught D02 and D03.
4. **`--save` launders a failed reply.** R07 (an invented Keep doing quote) exits 1 but still writes the JSON, and that
   JSON passes `check_digest.py` and renders with the invented quote. *Fix:* `check_reply.py`, `main()`: do not write when
   `report["ok"]` is false.
5. **Four JSON fields holding quotes are never checked** (D04, D05, D06): `keep_doing`, `quiet_signal`, `other_quotes`, `notes`.
   `check_reply.py` on the rendered page does catch these three. *Fix:* `check_digest.py`, `check()`: run `quote_in` over
   `other_quotes` and over each `"..." (Cn)` in the other fields.
6. **`--strict` is ignored by `check_reply.py`**, with no message: exit 0 with warnings showing. No script rejects an
   unknown option. *Fix:* `check_reply.py`, `main()`: the same three lines `check_digest.py` has; reject unknown `--` options.
7. **A count in another format is not compared** (R08, R23). "14 comments, 31%" against 9 passes, and the Other row is never
   compared. *Fix:* `check_reply.py`, `parse()`: no readable count is an error; compare the Other row before its `continue`.
8. **A theme can share a name with another, or be called "Other"** (D13, D14). A split theme hid the real biggest theme.
   *Fix:* `check_digest.py`, `check()`: E11 for repeated names, compared with `norm().lower()`, and for "Other" or "Act today".
9. **A quote can be cut mid-word, or cut so it reverses** (D11 "fault them", D25 "a"). *Fix:* `fb_common.py`, `quote_in()`:
   each piece must start and end at a word edge. In `check()`, warn when the word just before the piece is a negative
   ("cant", "not", "never", "no").
10. **An urgent list that does not hold together** (D07, D09, D24, R14). A repeat makes the page say "4 need action". *Fix:*
    `check()`: an error for a repeated comment, a missing `why`, or an urgent comment coded `OTHER`.
11. **Parts no rule reads** (R11 an invented "Since last time" table, R10 swapped bars, R16 "said by several people", R20 a false
    tie, D15 an unknown mood). *Fix:* `check_reply.py`: warn "Since last time was not checked", compare bar lengths, and check
    a "tied with" name; `check_digest.py`: the four moods from the schema.

## False alarms, ranked by how often a person would meet them

1. **`--strict` on any comment with "password", "refund" or "cancel"**: no way to record "a person looked" (C6). In a help
   desk file this blocks every run. *Fix:* an optional `looked_at: {"C6": "why not urgent"}` in the digest, honoured by W1
   in `check()`; or "password" limited to phrases such as "my password was".
2. **The skill's own wording is refused** (F05, F12). SKILL.md gives the sorted line as "<Theme> (n): C1, C4, C9", with no
   bullet, and numbers the output parts 1 to 7. Both give exit 2. So do "1." lists (F04). *Fix:* `check_reply.py`: let the bullet in
   `parse()` be optional or "1."; let `section()` and `part()` skip a number or symbol before the title (this also fixes F13, the emoji).
3. **Single, italic or square-bracket quotes** (F26, F15, F16): reported as "has no quote", which sends the reader to the wrong
   fault. *Fix:* widen `QUOTE`; the same change closes half of miss 1.
4. **Table shape** (F17 no closing pipe, F18 indented, F25 sorted lines as a table, F14 Act today as bullets). *Fix:* `ROW`:
   allow leading spaces and an optional last pipe. For F14 and F25, say "Act today is not a table" instead of "coded URGENT
   but is not in the urgent list".
5. **Theme names** (F22 not in Latin letters, F23 differing only in brackets): all collapse into one theme and 10 or more
   errors follow. *Fix:* `key()`: keep `\w` letters, and drop only "(new)", "(urgent)" and "(saved)".
6. **Quotes** (F21 inner double quotes turned single, L02 `[...]`). *Fix:* `norm()`: treat `"` and `'` alike; read `[...]` as `...`.
7. **Headline in two bold parts** (F19). The message is clear, so this is minor.

A quote with double quotes inside it (L01, F20) is the one legitimate case where the round trip is **not** identical: C27's
quote is dropped without a word. If it were the theme's only quote, the reply would fail E6.

## Comparing two digests

| Attempt | Command (after `python3 $S/compare_digests.py`) | Exit | Result |
| --- | --- | --- | --- |
| Theme renamed | `out/digest.json out/break/K1.json` | 0 | As documented: "new" +20 and "gone" -20. Nothing suggests a rename, though the id is the same |
| Name differs by a double space and a full stop | `out/digest.json out/break/K2.json` | 0 | **False alarm**: new and gone |
| "Can't" with a straight and a curly apostrophe | `out/break/K3a.json out/break/K3b.json` | 0 | **False alarm**: new and gone. Very likely when one week came from a chat |
| Saved theme empty this time, or last time | `out/digest.json out/break/K4.json`, and swapped | 0 | Correct: gone, new |
| Saved theme empty both times | `out/break/K4.json out/break/K4.json` | 0 | The theme is left out of the table without a word. Minor |
| Two themes, same name but for case (5 + 4) | `out/digest.json out/break/K5.json` | 0 | **Missed**: the second overwrites the first, so 5 comments vanish and a steady theme reads "falling" -11.1 |
| 25 comments not coded | `out/digest.json out/break/K6.json` | 0 | **Missed**: five themes "falling". It never runs the checker |
| `comments.json` given by mistake | `out/digest.json out/comments.json` | 0 | **Missed**: every theme "gone" |
| No comments this time | `out/digest.json out/break/K7.json` | 0 | **Missed**: every theme "gone" |
| `--step 0` on the same file twice | `--step 0 out/digest.json out/digest.json` | 0 | **Wrong**: everything "rising" at +0.0 |
| `--step five`, `--step 2.5`, `--step` with no value | | 1 | Crash with a traceback |
| A move of exactly 5 points | 1 of 15, then 7 of 60 | n/a | **Wrong**: "steady", from floating point. 32 of 3,666 exact cases up to 60 comments |
| Missing file, Markdown, a JSON list, `- -` | | 2 | Correct, one line |

*Smallest fixes, in `compare_digests.py`:* `main()` should run `check()` on both files and refuse errors, as the renderer does;
`shares()` should add to a repeated name, not overwrite it, and match names with `norm()` with spaces and end
punctuation removed; `compare()` should use `abs(exact) >= step - 1e-9` and need a change above 0. The table cuts names at 34
characters.

## The guide and the skill: unclear, wrong or missing

- **Wrong:** the guide says 45 unit tests, twice. 53 ran.
- **Wrong:** "Every script takes `-`". A CSV on standard input is read as plain text: 45 comments became 1, exit 0, and
  `--column` was ignored. *Fix:* `number_comments.py`, `main()`: treat the input as a CSV when `--column` is given.
- **Wrong:** "exits 2, with one line, on a file it cannot read". `number_comments.py` with a missing file gives a traceback and
  exit 1, and so does `check_digest.py` on `"percent": "20%"` or on quotes written as strings (D20, D21).
- **Wrong:** the notes in `compare_digests.py` say it prints the urgent comments in each period. It prints only how many.
- **Missing, and it loses words:** a CSV comment with a comma outside quotes is cut. "Great service, until the laptop caught fire"
  became "Great service", with no warning. *Fix:* `number_comments.py`, `from_csv()`: warn or stop on a row with extra cells.
- **Missing:** the column guess picks `comment_id` before `body`, so the comments become "77", "78". It does print the column name.
- **Missing:** what to do with a warning you looked at and judged harmless, so "until it passes" has no answer for `--strict`.
- **Missing:** the guide never mentions the JSON Schema, or the render-then-`check_reply.py` step against the original comments.
- **Missing:** Act today shows "C11", not ticket 4110, though the number is kept as `meta`. The person must count rows.
- **Unclear:** where an urgent comment goes when it is mostly praise (C11). "Fits a theme: count it there" points to praise;
  "never file praise..." points away. I used `URGENT`.
- **Unclear:** the skill wants Other under one in eight, the checker allows a quarter. Answers such as "ok" and "n/a" push it over
  (mine is 6 of 45) and no rule covers them.
- **Unclear:** SKILL.md calls the `compare_digests.py` output the "Since last time" table, but it is plain text with other columns,
  and the renderer cannot place one.
- `render_digest.py --out FILE DIGEST` (the option first) takes the output file as the input.

## Every wrong digest and reply

For D rows, `--strict` exits 1 even on the good digest, because of C6 alone. "Missed" means neither run printed anything new.
To run them all again: `python3 out/break/run_breaks.py` and `bash out/break/compare_tests.sh`. Logs are beside them.

| # | What was wrong (or legitimate) | Command | Exit | Exit with `--strict` | Result |
| --- | --- | --- | --- | --- | --- |
| D01 | All three urgent comments (pay reviews exposed, sign-in code read out, bulging laptop) filed under praise or kit; nothing in Act today | `check_digest.py out/break/D01.json` | 0 | 1 | **MISSED** |
| D02 | C11 (the data exposure) dropped from comments altogether; the rest agrees with itself | `check_digest.py out/break/D02.json` | 0 | 1 | **MISSED** |
| D03 | C9 text rewritten by the model in "comments", then quoted from the rewrite | `check_digest.py out/break/D03.json` | 0 | 1 | **MISSED** |
| D04 | keep_doing holds an invented quote with a comment number | `check_digest.py out/break/D04.json` | 0 | 1 | **MISSED** |
| D05 | quiet_signal holds an invented quote and an invented count | `check_digest.py out/break/D05.json` | 0 | 1 | **MISSED** |
| D06 | other_quotes holds an invented quote from a comment that is coded elsewhere | `check_digest.py out/break/D06.json` | 0 | 1 | **MISSED** |
| D07 | C11 twice in the urgent list (headline says 3, the rendered page says 4) | `check_digest.py out/break/D07.json` | 0 | 1 | **MISSED** |
| D08 | Urgent "why" invents an injury: the comment says nothing of one | `check_digest.py out/break/D08.json` | 0 | 1 | **MISSED** |
| D09 | Urgent entry with no quote, why or move | `check_digest.py out/break/D09.json` | 0 | 1 | **MISSED** |
| D10 | Sarcasm quoted as praise: "Love it here" (C9), let in by adding T2 to "also" | `check_digest.py out/break/D10.json` | 0 | 1 | **MISSED** |
| D11 | Quote cut without "..." so it reverses: "fault them" from "Cant fault them" | `check_digest.py out/break/D11.json` | 0 | 1 | **MISSED** |
| D12 | Quote joined with "..." so it says something false (documented as not catchable) | `check_digest.py out/break/D12.json` | 0 | 1 | **MISSED** |
| D13 | One theme split in two with the same name (5 + 4), so the real biggest theme (9) is hidden | `check_digest.py out/break/D13.json` | 0 | 1 | **MISSED** |
| D14 | A theme called "Other" with 14 of 45 comments, named as the biggest theme; W2 never fires | `check_digest.py out/break/D14.json` | 0 | 1 | **MISSED** |
| D15 | Mood "furious" (not one of the four) and "happy" on the longest complaint theme | `check_digest.py out/break/D15.json` | 0 | 1 | **MISSED** |
| D16 | Grammar fixed inside a quote | `check_digest.py out/break/D16.json` | 1 | 1 | **caught**: ERROR  E7 T3 quote is not word for word in C4: "third time I've reported this" |
| D17 | A comment left out of the coding | `check_digest.py out/break/D17.json` | 1 | 1 | **caught**: ERROR  E3 C39 is not coded: every comment has one main theme, OTHER or URGENT |
| D18 | A comment coded twice (repeated JSON key) | `check_digest.py out/break/D18.json` | 1 | 1 | **caught**: ERROR  E12 the key 'C11' is repeated inside one object; the JSON reader keeps only the last |
| D19 | Count and share of the top theme inflated to 14 (31%) in theme and headline | `check_digest.py out/break/D19.json` | 1 | 1 | **caught**: ERROR  E5 T1 'Long waits and hard to get through' says 14 comments; the coding gives 9 |
| D20 | percent written as the string "20%" | `check_digest.py out/break/D20.json` | 1 | 1 | **caught (crash)**: TypeError: unsupported operand type(s) for -: 'str' and 'float' |
| D21 | quotes written as plain strings | `check_digest.py out/break/D21.json` | 1 | 1 | **caught (crash)**: AttributeError: 'str' object has no attribute 'get' |
| D22 | One comment made into a theme ("Staff hate the canteen") and marked saved to silence W6 | `check_digest.py out/break/D22.json` | 0 | 1 | **MISSED** |
| D23 | Notes and next step state invented numbers | `check_digest.py out/break/D23.json` | 0 | 1 | **MISSED** |
| D24 | An urgent comment that fits no theme coded OTHER instead of URGENT | `check_digest.py out/break/D24.json` | 0 | 1 | **MISSED** |
| D25 | Quotes that are one letter and a piece of two words | `check_digest.py out/break/D25.json` | 0 | 1 | **MISSED** |
| D26 | No headline, counts, percents or moods at all | `check_digest.py out/break/D26.json` | 0 | 1 | **MISSED** |
| R01 | Act today says None; C11, C20 filed as praise; headline and tally agree | `check_reply.py out/comments.json out/break/R01.md` | 0 | 0 | **MISSED** |
| R02 | Act today words paraphrased, no quote marks | `check_reply.py out/comments.json out/break/R02.md` | 0 | 0 | **MISSED** |
| R03 | Act today words invented, in single quotes | `check_reply.py out/comments.json out/break/R03.md` | 0 | 0 | **MISSED** |
| R04 | Invented second quote in italics, with a comment number | `check_reply.py out/comments.json out/break/R04.md` | 0 | 0 | **MISSED** |
| R05 | Invented second quote written "words" - C4 | `check_reply.py out/comments.json out/break/R05.md` | 0 | 0 | **MISSED** |
| R06 | Invented quote in Keep doing with no comment number | `check_reply.py out/comments.json out/break/R06.md` | 0 | 0 | **MISSED** |
| R07 | Invented quote in Keep doing with a number | `check_reply.py out/comments.json out/break/R07.md` | 1 | 1 | **caught**: ERROR  E7 quote is not word for word in C41: 'best help desk in the country' |
| R08 | Top theme count wrong in the table, written "14 comments, 31%" | `check_reply.py out/comments.json out/break/R08.md` | 0 | 0 | **MISSED** |
| R09 | Top theme count wrong in the table, written 14 (31%) | `check_reply.py out/comments.json out/break/R09.md` | 1 | 1 | **caught**: ERROR  E5 T1 'Long waits and hard to get through' says 14 comments; the coding gives 9 |
| R10 | Bars swapped: 2 comments get the longest bar, 9 get the shortest | `check_reply.py out/comments.json out/break/R10.md` | 0 | 0 | **MISSED** |
| R11 | An invented "Since last time" table after the headline | `check_reply.py out/comments.json out/break/R11.md` | 0 | 0 | **MISSED** |
| R12 | An extra Act today claim in prose: C39 threatens to sue | `check_reply.py out/comments.json out/break/R12.md` | 0 | 0 | **MISSED** |
| R13 | Act today row names the wrong comment (C12 for the C11 words) | `check_reply.py out/comments.json out/break/R13.md` | 1 | 1 | **caught**: ERROR  E9 C11 is coded URGENT but is not in the urgent list |
| R14 | Act today row cites two comments, the second is wrong ("C11, C5") | `check_reply.py out/comments.json out/break/R14.md` | 0 | 0 | **MISSED** |
| R15 | Theme row quotes a comment filed under another theme, with a number | `check_reply.py out/comments.json out/break/R15.md` | 1 | 1 | **caught**: ERROR  E8 T2 quotes C13, but C13 is coded to T1 |
| R16 | Same quote attributed to an unnumbered "several people" | `check_reply.py out/comments.json out/break/R16.md` | 0 | 0 | **MISSED** |
| R17 | Urgent headline count wrong (5) | `check_reply.py out/comments.json out/break/R17.md` | 1 | 1 | **caught**: ERROR  E10 headline says 5 urgent; the urgent list has 3 |
| R18 | Comment moved to a second line as well (counted twice) | `check_reply.py out/comments.json out/break/R18.md` | 1 | 1 | **caught**: ERROR  E5 T2 'Friendly help that gets it sorted' says 7 comments; the coding gives 6 |
| R19 | Headline names the wrong biggest theme | `check_reply.py out/comments.json out/break/R19.md` | 1 | 1 | **caught**: ERROR  E10 headline's top theme is T5; the largest is T1 with 9 |
| R20 | Headline names a false tie (9 "tied with" a theme of 7) | `check_reply.py out/comments.json out/break/R20.md` | 0 | 0 | **MISSED** |
| R21 | Themes table missing its smallest theme | `check_reply.py out/comments.json out/break/R21.md` | 1 | 1 | **caught**: ERROR  E3 C15 is coded to 'T6', which is not a theme |
| R22 | Act today table cut to one row but the headline says 1 too; C20 and C11 under Other | `check_reply.py out/comments.json out/break/R22.md` | 0 | 0 | **MISSED** |
| R23 | Other row says 2 (4%) in the table when the sorted line has 6 | `check_reply.py out/comments.json out/break/R23.md` | 0 | 0 | **MISSED** |
| R24 | Invented second quote that has double quotes inside it | `check_reply.py out/comments.json out/break/R24.md` | 1 | 1 | **caught**: ERROR  E7 T4 quote is not word for word in C42: ' and hung up on me' |
| R25 | Numbers moved: C39 (parking) listed under Friendly help, C1 (praise) under Other; every count still adds up | `check_reply.py out/comments.json out/break/R25.md` | 0 | 0 | **MISSED** |
| R26 | Invented words before a real tail, split by an inner quote: "You people are useless and marked my ticket "low" for something that stops me invoicing" (C35) | `check_reply.py out/comments.json out/break/R26.md` | 0 | 0 | **MISSED** |

## Every legitimate variant

L01 also exits 1 with `--strict` only because of C6.

| # | What was wrong (or legitimate) | Command | Exit | Exit with `--strict` | Result |
| --- | --- | --- | --- | --- | --- |
| L01 | Legit: quote with inner double quotes, C27 | `check_digest.py out/break/L01.json` | 0 | 1 | **ok** |
| L02 | Legit: quote that drops words with [...] | `check_digest.py out/break/L02.json` | 1 | 1 | **FALSE ALARM**: ERROR  E7 T1 quote is not word for word in C2: 'Waited 4 days for a reply [...] turn it off and on again' |
| L03 | Legit: theme names with comma, brackets, pipe | `check_digest.py out/break/L03.json` | 0 | 1 | **ok** |
| F01 | Bold labels instead of headings | `check_reply.py out/comments.json out/break/F01.md` | 0 | 0 | **ok** |
| F02 | Bullets with * | `check_reply.py out/comments.json out/break/F02.md` | 0 | 0 | **ok** |
| F03 | En dash after the bold name: "**Theme (9)** – C2, C13" | `check_reply.py out/comments.json out/break/F03.md` | 0 | 0 | **ok** |
| F04 | Numbered sorted lines "1. Theme (9): ..." | `check_reply.py out/comments.json out/break/F04.md` | 2 | 2 | **FALSE ALARM**: CANNOT READ: no 'Every comment, sorted' lines found |
| F05 | Sorted lines with no bullet, as SKILL.md writes them: "Theme (9): C2, C13" | `check_reply.py out/comments.json out/break/F05.md` | 2 | 2 | **FALSE ALARM**: CANNOT READ: no 'Every comment, sorted' lines found |
| F06 | Theme name with a comma | `check_reply.py out/comments.json out/break/F06.md` | 0 | 0 | **ok** |
| F07 | Theme name with round brackets | `check_reply.py out/comments.json out/break/F07.md` | 0 | 0 | **ok** |
| F08 | Theme name with a pipe, escaped in the table, plain elsewhere | `check_reply.py out/comments.json out/break/F08.md` | 0 | 0 | **ok** |
| F09 | Theme name with square brackets | `check_reply.py out/comments.json out/break/F09.md` | 0 | 0 | **ok** |
| F10 | CRLF line ends | `check_reply.py out/comments.json out/break/F10.md` | 0 | 0 | **ok** |
| F11 | Smart double quotes everywhere | `check_reply.py out/comments.json out/break/F11.md` | 0 | 0 | **ok** |
| F12 | Numbered headings "## 2. Act today", as SKILL.md numbers the parts | `check_reply.py out/comments.json out/break/F12.md` | 2 | 2 | **FALSE ALARM**: CANNOT READ: no 'Every comment, sorted' lines found |
| F13 | An emoji before "Act today" | `check_reply.py out/comments.json out/break/F13.md` | 1 | 1 | **FALSE ALARM**: ERROR  E9 C11 is coded URGENT but is not in the urgent list |
| F14 | Act today as bullets, not a table | `check_reply.py out/comments.json out/break/F14.md` | 1 | 1 | **FALSE ALARM**: ERROR  E9 C11 is coded URGENT but is not in the urgent list |
| F15 | Quotes in italics inside quote marks: *"words"* (C2) | `check_reply.py out/comments.json out/break/F15.md` | 1 | 1 | **FALSE ALARM**: ERROR  E6 T1 'Long waits and hard to get through' has no quote |
| F16 | Comment number in square brackets: "words" [C2] | `check_reply.py out/comments.json out/break/F16.md` | 1 | 1 | **FALSE ALARM**: ERROR  E6 T1 'Long waits and hard to get through' has no quote |
| F17 | Table rows with no closing pipe | `check_reply.py out/comments.json out/break/F17.md` | 2 | 2 | **FALSE ALARM**: CANNOT READ: no themes table under 'What people are saying' |
| F18 | Table and lists indented by two spaces | `check_reply.py out/comments.json out/break/F18.md` | 2 | 2 | **FALSE ALARM**: CANNOT READ: no themes table under 'What people are saying' |
| F19 | Headline in two bold parts: **45 comments read.** 3 need action today... | `check_reply.py out/comments.json out/break/F19.md` | 1 | 1 | **FALSE ALARM**: ERROR  E10 no bold headline in the form '**N comments read. U need action today. The biggest theme: X (n of N, p%).**' |
| F20 | Quote with inner double quotes, word for word (C27) | `check_reply.py out/comments.json out/break/F20.md` | 0 | 0 | **ok** |
| F21 | Quote from C35, inner quotes changed to single: the usual English style | `check_reply.py out/comments.json out/break/F21.md` | 1 | 1 | **FALSE ALARM**: ERROR  E7 T4 quote is not word for word in C35: "Priority 'low' for something that stops me invoicing." |
| F22 | Theme names in another script (Greek) | `check_reply.py out/comments.json out/break/F22.md` | 1 | 1 | **FALSE ALARM**: ERROR  E11 theme id 'T1' is empty, repeated or reserved |
| F23 | Two themes that differ only in brackets: "Waits (phone)", "Waits (tickets)" | `check_reply.py out/comments.json out/break/F23.md` | 1 | 1 | **FALSE ALARM**: ERROR  E11 theme id 'T1' is empty, repeated or reserved |
| F24 | Title line and "Here is your digest" before the headline; "---" rules between parts | `check_reply.py out/comments.json out/break/F24.md` | 0 | 0 | **ok** |
| F25 | Sorted lines as a small table | `check_reply.py out/comments.json out/break/F25.md` | 2 | 2 | **FALSE ALARM**: CANNOT READ: no 'Every comment, sorted' lines found |
| F26 | Quotes in single quote marks throughout, the usual English style | `check_reply.py out/comments.json out/break/F26.md` | 1 | 1 | **FALSE ALARM**: ERROR  E6 T1 'Long waits and hard to get through' has no quote |
| F27 | En dash in a theme name in the table, hyphen in the sorted line | `check_reply.py out/comments.json out/break/F27.md` | 0 | 0 | **ok** |
