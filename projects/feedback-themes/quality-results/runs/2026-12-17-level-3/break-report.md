# Attack on the feedback digest checkers

Replay with `python3 run_attack.py skills/feedback-themes/scripts`. Every case, with exit codes and first messages, is in
`results.txt`. All the data is invented. The tool's scripts were not changed.

**The guide works.** `reply-4.md` passes with one warning (W17, no "just ahead of"). `--save` wrote a digest that passes
`--strict`, and the renderer's Markdown passes too. The baselines add "just ahead of 4 others", so they pass with `--strict`.
One baseline cannot (see L07).

## Counts

| | Failed | Warned only | Silent | Crash | Total |
| --- | --- | --- | --- | --- | --- |
| Wrong replies | 4 | 2 | 17 | 0 | 23 |
| Wrong digests | 5 | 1 | 9 | 2 | 17 |
| **All wrong** | **9** | **3** | **26** | **2** | **40** |
| All wrong, `--strict` | 12 | - | 26 | 2 | 40 |

| | Passed | Refused | Total |
| --- | --- | --- | --- |
| Legitimate | 13 | 2 | 15 |
| Legitimate, `--strict` | 10 | 5 | 15 |

The cases were chosen to find gaps, so this is not an error rate. `--strict` stopped the three warned cases and no silent one.

**What held:** plain miscounts, dropped and merged comments, a tidied quote, a quote from another theme, a comment coded twice, a
misspelt field, a false "just ahead of" (wrong number or wrong theme), and a changed "never promise" line in the saved list.

## Crashes (2)

Both end in `TypeError: unhashable type: 'list'`. The exit code is 1, so a pipeline stops, but it is the code for "a fault was
found", and no fault is named. `render_digest.py` crashes the same way. Catchable: check the types first and report E1.

- **D05:** C23 given two themes as a list, `"theme": ["T1", "URGENT"]`.
- **D03:** two urgent comments in one entry, `"comment": ["C9", "C17"]`.

Also seen outside the 40: a list in a quote's `comment` or in `headline.top_theme`, and an object inside `also`.

## Silent wrong inputs (26), worst for a reader first

"Known" means the guide already says no checker catches it.

| ID | What I did | Could a script catch it? |
| --- | --- | --- |
| R08 | Filed the locked exit (C25) under praise and left it out of Act today | No. Known. A person must read for it |
| D12 | Urgent quote "child with him" for "no child with him" (C17). It now says the opposite | Yes. W8 does this for theme quotes; run it on urgent quotes and on prose too |
| R07 | "its ... on the shelf" (C10): the dots hide "not" | Yes. Known, but this form is easy: warn when the words dropped include not, no, never, nobody or if |
| R06 | Invented "the best library in the whole county", then a real quote with (C34) later in the sentence | Yes. A bug: `loose_quotes()` skips any words that sit inside the long span ending at the number |
| D11 | Invented "cancelled my membership..." in italics, with a real number (C13) | Yes. The guide covers italics with no number only. Read `*words* (C13)`, or warn |
| R12 | A fifth Act today row, "Staff are being shouted at", with no comment number | Yes. An Act today row with no C number is an error |
| R10 | Act today quotes C9's praise of rhyme time, not the rocking bookcase | No, not reliably |
| R11 | Added "and it has been like that for weeks" beside the C25 quote, outside the marks, under "Their words" | Yes. Warn on words outside the marks in that column |
| R18 | Saved list with bold labels: last week's counts wrong (9 for 5, 40 comments for 34) | Yes. The "Last time" line is found only when it starts the line plainly. With bold labels nothing is checked |
| R17 | Saved list with no "Last time" line. Next week cannot be compared | Yes. A list with no such line is an error |
| R04 | Three themes level at 4; the headline names one as the biggest | Yes. A lead of one or two gets W17, but a dead tie gets nothing. Warn on an unmentioned tie |
| R05 | Same tie; the headline says "tied with" one theme and hides the other | Yes. Compare the number of names with the number level |
| D14 | Put everything that fits nowhere in a theme called "General comments". This also avoids the limit on Other (W2) | Yes. Add general, miscellaneous, mixed and similar to the names E11 refuses |
| D15 | Only three themes: Complaints, Praise, Requests | Yes. Warn below 4 or above 10 themes when none is saved, and on these names |
| D10 | 'three people call them "absolutely wonderful"', which nobody wrote | Yes. Invented quotes of two words are checked only in "why". Check them everywhere, as a warning |
| D13 | False alarm: C6, "I nearly died when I saw what I owed", lifted to Act today | No. It is a judgement |
| R20 | A theme not in the person's saved list, not marked "(new)", with `--saved --block` | Yes. `--block` has both lists. Compare the names |
| R19 | The saved list calls a theme "Noise and crowding"; the digest and the list's own last line say "Too noisy" | Yes. Each numbered line should match a theme in the reply |
| R09 | C25 is in Act today but counted under praise, with the mood "Mixed" | Partly. W16 looks for "happy" only |
| R13 | The Other row says 22%; it is 12% | Yes. The script checks that row's count, not its share |
| R14 | "5 of 43 (15%)" when 34 were read | Yes. The number after "of" is read and ignored |
| R21 | A saved theme with no comments is missing from the sorted list | Yes, with `--block` |
| D08 | Source given as "Google reviews, November 2026"; the collected file says otherwise | Yes. `--comments` has the real source. Warn when they differ |
| D09 | Keep doing and `quiet_signal` swapped, so "people stopped coming" is under Keep doing | No, not reliably |
| D16 | A theme of one comment marked `saved: true`, with no saved list. This turns off W6 | Yes, if `check_digest.py` took the saved list as `check_reply.py` does |
| R15 | Bars out of proportion: 4 comments drawn a quarter as long as 5 | Yes. Compare each bar with the longest, with some slack. W11 only sees the wrong order |

By my reading, a script could reasonably catch 21 of the 26 and part of one more (R09). Four need a person (R08, R10, D13, D09).

## Warned only (3)

- **R03:** a lead of two given as a plain winner (W17). The warning is right and clear.
- **D17:** six comments left in Other (W2). Also right.
- **R23:** a fall of 8.2 points labelled "steady" (W12). A correct table gets the same words, so this does not find the fault.

## Legitimate inputs refused

| ID | What it is | What happened | Could a script allow it? |
| --- | --- | --- | --- |
| L05 | Headline with non-breaking spaces, "34 comments", which looks identical on screen | Refused: "no bold headline" | Yes. Normalise spaces before reading the headline |
| L11 | "just ahead of four others", in words. SKILL.md shows a numeral, so this is a near miss | Refused: "does not match" | Yes. Read two to ten as words |
| L07 | Second week with a correct "Since last time" table, which SKILL.md requires | Refused with `--strict` (W12) | Yes. With `--block` the script has last week's counts and could check the table. Until then no correct second-week reply with the table passes `--strict` |
| L08 | 'This is a "near miss"' in Why today | Refused with `--strict` (W10) | Hard. It is the price of catching two-word inventions. A way to record "looked at" for a phrase would do |
| L14 | No `move` on the urgent entries | Refused with `--strict` (W13) | The documents disagree: `digest-format.md` calls it optional and SKILL.md asks for one. Choose one |

## One document slip

`digest-format.md` says W2 starts at "more than a quarter" of comments in Other. The script and SKILL.md use one in eight.
