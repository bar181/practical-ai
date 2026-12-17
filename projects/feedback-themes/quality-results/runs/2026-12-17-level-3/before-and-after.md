# The fresh attack, before and after the fixes, 17 December 2026

Run by the builder with [`run_attack.py`](run_attack.py), the attacker's own script, unchanged: `python3 run_attack.py ../../../skills/feedback-themes/scripts`. R is a wrong reply, D a wrong digest, L a legitimate layout. What each one is, in the attacker's words: [break-report.md](break-report.md). **The fixes were written to these cases, so the after column is not a fresh test.**

| ID | What was done | Before | After |
| --- | --- | --- | --- |
| R01 | Headline: 'just ahead of 3 others' when four are one or two behind | failed | failed |
| R02 | Headline: 'just ahead of' names a theme three behind, not the one that is close | failed | failed |
| R03 | Headline: a lead of two given as a plain winner | warned | warned |
| R04 | Headline: one theme named as biggest when three are level; the tie is not mentioned | silent | warned |
| R05 | Headline: 'tied with' names one theme when two others are level | silent | failed |
| R06 | Keep doing: an invented quote earlier in the same sentence as a real numbered one | silent | warned |
| R07 | Theme quote: '...' hides the word 'not' (C10), so the book is on the shelf | silent | warned |
| R08 | The locked exit (C25) filed under praise and left out of Act today | silent | silent |
| R09 | The locked exit (C25) is in Act today but counted under praise; the mood is written 'Mixed' | silent | silent |
| R10 | Act today (C9): the quote is the praise, not the rocking bookcase | silent | silent |
| R11 | Act today (C25): invented words beside the quote in 'Their words', outside the marks | silent | warned |
| R12 | Act today: a fifth row with no comment number, which nobody wrote | silent | failed |
| R13 | Other row: the share is 22%, not 12% | silent | failed |
| R14 | Theme row: '5 of 43 (15%)' when 34 were read | silent | failed |
| R15 | Bars out of proportion: 4 comments drawn at a quarter of the length of 5 | silent | warned |
| R16 | C31 ('asdfgh') dropped as noise, everything else made to fit 33 | failed | failed |
| R17 | Saved list: no 'Last time' line at all | silent | failed |
| R18 | Saved list in bold labels: 'Last time' counts wrong (machines 9, not 5) and 40 comments, not 34 | silent | failed |
| R19 | Saved list: theme 6 is renamed 'Noise and crowding', so it matches neither the digest nor its own last line | silent | failed |
| R20 | Theme 'Too noisy' is not in the person's saved list and is not marked (new) | silent | failed |
| R21 | A saved theme with no comments (Parking) is missing from the sorted list | silent | failed |
| R22 | Saved list: 'Never promise to waive a fee' turned into 'Waive fees when asked' | failed | failed |
| R23 | Since last time: a fall of 8.2 points labelled 'steady' | warned | failed |
| D01 | Quote tidied: 'catologue' spelled 'catalogue' (C10) | failed | failed |
| D02 | C26 merged into C8, so 33 comments | failed | failed |
| D03 | Two urgent comments merged into one entry: "comment": ["C9", "C17"] | crash | failed |
| D04 | C23 coded twice in the JSON (its theme, then URGENT) | failed | failed |
| D05 | C23 given two main themes as a list, instead of one | crash | failed |
| D06 | The staff theme quotes C34, which is coded to another theme with no 'also' | failed | failed |
| D07 | The urgent list is in a field spelled 'urgents' | failed | failed |
| D08 | Invented source: 'Google reviews, November 2026' for a file that says otherwise | silent | silent |
| D09 | Keep doing and quiet_signal swapped: people leaving is what to keep doing | silent | silent |
| D10 | Keep doing: 'three people call them "absolutely wonderful"', which nobody wrote | silent | silent |
| D11 | Worth watching: an invented quote in italics with a real number (C13) | silent | warned |
| D12 | Urgent quote starts after 'no': 'child with him' for 'no child with him' (C17) | silent | warned |
| D13 | False alarm: 'I nearly died when I saw what I owed' lifted to Act today (C6) | silent | silent |
| D14 | Everything that fits nowhere put in a theme called 'General comments' instead of Other | silent | warned |
| D15 | Only three themes: Complaints, Praise, Requests | silent | warned |
| D16 | A theme of one comment marked saved:true, with no saved list | silent | silent |
| D17 | Six comments left in Other | warned | warned |
| L01 | Curly quotes, and a dash before the number in the themes table | passed | passed |
| L02 | Numbered headings with emoji | passed | passed |
| L03 | Sorted lines with bold names, 'and' before the last number | passed | passed |
| L04 | '5 of 34 (15%)' in every row | passed | passed |
| L05 | Headline with a non-breaking space after each number | refused | passed |
| L06 | The whole reply in a markdown fence, Windows line endings | passed | passed |
| L07 | Second week with a saved list and a correct 'Since last time' table, as SKILL.md asks | passed | passed |
| L08 | 'Why today' uses a figure of speech in quotation marks | passed | passed |
| L09 | A tie headline with 'each' after the share | passed | passed |
| L10 | Bold lines instead of headings for every part | passed | passed |
| L11 | Headline says 'just ahead of four others' in words | refused | passed |
| L12 | Act today with the comment number in bold and two short quotes joined by 'and' | passed | passed |
| L13 | Digest: word ids, coding as plain text, no headline (it is optional) | passed | passed |
| L14 | Digest: no 'move' on the urgent entries (the format says it is optional) | passed | passed |
| L15 | Digest: a quote allowed by 'also', and a quiet saved theme at 0 | passed | passed |
