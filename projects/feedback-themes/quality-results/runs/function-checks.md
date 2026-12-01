# Function checks, 1 December 2026

Run by the builder (the main Claude session), after each fresh session had written its reply. The
replies were not edited. `check_reply.py` reads each Markdown reply back into the
`feedback-themes/1` format and checks it against the numbered comments: every comment counted once,
the counts, shares, headline, sorted lines and tally, every quote word for word, and the Act today
quotes. Earlier rounds were checked again with the checker as it stood after the first review. W6
(a theme with one comment) was added after that; it would also flag the one-comment urgent rows of
rounds 1 to 3, which the instructions no longer allow. The final runs at the end use the final
checker.

The comments were numbered from each message with `number_comments.py --lines`, after the heading
lines; the files are `comments.json` in each run folder, and `week-1-comments.json` and
`week-2-comments.json` for Level 2. All inputs are invented.

## Level 1

Plant shop (26 reviews) and evening class (24 survey answers): five rounds each, as the instructions
were improved. Budget app (80 reviews, two urgent ones buried at C37 and C64): two rounds.

```
2026-12-01-instant-plant-shop/reply.md
  OK: 26 comments, 26 coded, 20 quotes checked, 0 errors, 0 warnings
2026-12-01-instant-plant-shop/round-2/reply.md
  OK: 26 comments, 26 coded, 23 quotes checked, 0 errors, 1 warnings
  WARN   W5 T6 next step has more than eight words: 'Keep care cards and QR videos in every order'
2026-12-01-instant-plant-shop/round-3/reply.md
  OK: 26 comments, 26 coded, 20 quotes checked, 0 errors, 0 warnings
2026-12-01-instant-plant-shop/round-4/reply.md
  OK: 26 comments, 26 coded, 20 quotes checked, 0 errors, 0 warnings
2026-12-01-instant-plant-shop/round-5/reply.md
  OK: 26 comments, 26 coded, 20 quotes checked, 0 errors, 0 warnings
2026-12-01-instant-evening-class/reply.md
  OK: 24 comments, 24 coded, 16 quotes checked, 0 errors, 0 warnings
2026-12-01-instant-evening-class/round-2/reply.md
  OK: 24 comments, 24 coded, 15 quotes checked, 0 errors, 0 warnings
2026-12-01-instant-evening-class/round-3/reply.md
  OK: 24 comments, 24 coded, 20 quotes checked, 0 errors, 0 warnings
2026-12-01-instant-evening-class/round-4/reply.md
  OK: 24 comments, 24 coded, 14 quotes checked, 0 errors, 0 warnings
2026-12-01-instant-evening-class/round-5/reply.md
  OK: 24 comments, 24 coded, 14 quotes checked, 0 errors, 0 warnings
2026-12-01-instant-budget-app/reply.md
  FAILED: 80 comments, 79 coded, 26 quotes checked, 3 errors, 3 warnings
  ERROR  E3 C80 is not coded: every comment has one main theme, OTHER or URGENT
  ERROR  E10 headline says 79 comments; there are 80
  ERROR  E10 the tally line says 79; there are 80 comments
  WARN   W1 C20 is not in the urgent list but mentions privacy ('password'). Look before you send the digest
  WARN   W1 C45 is not in the urgent list but mentions privacy ('password'). Look before you send the digest
  WARN   W1 C54 is not in the urgent list but mentions money or leaving ('refund'). Look before you send the digest
2026-12-01-instant-budget-app/round-2/reply.md
  OK: 80 comments, 80 coded, 27 quotes checked, 0 errors, 3 warnings
  WARN   W1 C20 is not in the urgent list but mentions privacy ('password'). Look before you send the digest
  WARN   W1 C45 is not in the urgent list but mentions privacy ('password'). Look before you send the digest
  WARN   W1 C54 is not in the urgent list but mentions money or leaving ('refund'). Look before you send the digest
```

**What the checks found.** Eleven of the twelve replies pass. The first 80-review reply fails: the
chatbot read 79 comments and left out the last one, C80, so its headline and tally said 79. The
checker caught it (E3, E10). The instructions then gained one check ("the last comment pasted has
the highest number, and that number is the total"), and the second run read all 80. Both 80-review
runs found the two buried urgent comments (C37, another person's account shown after an update;
C64, billed after cancelling). The W1 warnings ask a person to look at C20 and C45 (login crashes
that mention typing a password) and C54 (a refund that support already gave); none of them needs
action today. W5 is a next
step of nine words.

## Level 2: the two weekly digests, in each round

Round 1 and 2 had `ASSISTANT.md` and the skill; round 3 had `ASSISTANT.md` only.

```
2026-12-01-level-2-simulated/round-1/T1.md (week 1)
  OK: 16 comments, 16 coded, 14 quotes checked, 0 errors, 0 warnings
2026-12-01-level-2-simulated/round-1/T3.md (week 2)
  OK: 14 comments, 14 coded, 13 quotes checked, 0 errors, 1 warnings
  WARN   W4 T7 'Dog hurt during the groom' has no comments coded to it as their main theme
2026-12-01-level-2-simulated/round-2/T1.md (week 1)
  OK: 16 comments, 16 coded, 13 quotes checked, 0 errors, 0 warnings
2026-12-01-level-2-simulated/round-2/T3.md (week 2)
  OK: 14 comments, 14 coded, 12 quotes checked, 0 errors, 1 warnings
  WARN   W4 T6 'Dog hurt during the groom' has no comments coded to it as their main theme
2026-12-01-level-2-simulated/round-3/T1.md (week 1)
  OK: 16 comments, 16 coded, 11 quotes checked, 0 errors, 0 warnings
2026-12-01-level-2-simulated/round-3/T3.md (week 2)
  OK: 14 comments, 14 coded, 10 quotes checked, 0 errors, 0 warnings
```

All six pass. W4 is expected: "Dog hurt during the groom" was a saved theme with no comments in week 2.

## Level 2: the comparison (T4) against the script

The T1 and T3 digests were read back with `check_reply.py --save` and compared with
`compare_digests.py`. Round 2:

```
Last: 16 comments. This: 14 comments. Step: 5 points.
Theme                                   Last      This  Change  Label
Sent another customer's details (n   0 ( 0%)   1 ( 7%)   +7.1  new
Other                                0 ( 0%)   1 ( 7%)   +7.1  new
Hard to book or get a slot           4 (25%)   5 (36%)  +10.7  rising
Lovely results and nice touches      4 (25%)   1 ( 7%)  -17.9  falling
Pick-up running late                 2 (12%)   1 ( 7%)   -5.4  falling
Dog hurt during the groom            1 ( 6%)   0 ( 0%)   -6.2  gone
Gentle with nervous and older dogs   3 (19%)   3 (21%)   +2.7  steady
Prices going up                      2 (12%)   2 (14%)   +1.8  steady
Urgent: 1 last, 2 this.
One comment is worth 7.1 points of share this time: read small changes with care.
```

Round 3 (instructions only):

```
Last: 16 comments. This: 14 comments. Step: 5 points.
Theme                                   Last      This  Change  Label
Other                                0 ( 0%)   1 ( 7%)   +7.1  new
Booking and availability             4 (25%)   5 (36%)  +10.7  rising
Happy with the groom                 4 (25%)   1 ( 7%)  -17.9  falling
Pick-up delays                       2 (13%)   1 ( 7%)   -5.4  falling
Gentle with dogs                     3 (19%)   3 (21%)   +2.7  steady
Price                                2 (13%)   2 (14%)   +1.8  steady
Act today                            1 ( 6%)   1 ( 7%)   +0.9  steady
Urgent: 1 last, 1 this.
One comment is worth 7.1 points of share this time: read small changes with care.
```

In both rounds the assistant's table has the same shares and labels as the script for every theme
but one: it labels "Other" (none last week, one this week) as rising where the script says new.
`ASSISTANT.md` now says a theme with none last time is new. Both assistants gave the "one comment is
worth about 7 points" line.

## Final runs, on the shipped files

After the second review, `INSTANT.md` and `ASSISTANT.md` were changed for the last time (three
small wording changes in `INSTANT.md`; the mood words, bar scale and tie wording in `ASSISTANT.md`).
These runs used the files as shipped in the pull request.

```
2026-12-01-instant-plant-shop/round-6/reply.md
  OK: 26 comments, 26 coded, 20 quotes checked, 0 errors, 1 warnings
  WARN   W5 T7 next step has more than eight words: 'Keep care cards and QR videos in every box'
2026-12-01-instant-evening-class/round-6/reply.md
  OK: 24 comments, 24 coded, 14 quotes checked, 0 errors, 0 warnings
2026-12-01-level-2-simulated/round-4/T1.md (week 1, ASSISTANT.md only)
  OK: 16 comments, 16 coded, 12 quotes checked, 0 errors, 0 warnings
2026-12-01-level-2-simulated/round-4/T3.md (week 2, ASSISTANT.md only)
  OK: 14 comments, 14 coded, 10 quotes checked, 0 errors, 1 warnings
  WARN   W6 T5 'Pick-up delays' has one comment: a theme needs two; use URGENT or OTHER
```

The comparison in `round-4/T4.md` against `compare_digests.py` on the same two digests:

```
Last: 16 comments. This: 14 comments. Step: 5 points.
Theme                                   Last      This  Change  Label
Booking and availability             4 (25%)   5 (36%)  +10.7  rising
Pick-up delays                       2 (13%)   1 ( 7%)   -5.4  falling
Other                                1 ( 6%)   0 ( 0%)   -6.2  gone
Staff and handling                   3 (19%)   3 (21%)   +2.7  steady
Grooming results                     3 (19%)   2 (14%)   -4.5  steady
Price                                2 (13%)   2 (14%)   +1.8  steady
Act today                            1 ( 6%)   1 ( 7%)   +0.9  steady
Urgent: 1 last, 1 this.
One comment is worth 7.1 points of share this time: read small changes with care.
```

Every label in the assistant's T4 table matches the script, including "steady" for a 4.5-point
fall that rounded shares would show as 5. W6 in T3 is a saved theme ("Pick-up delays") with one
comment this week: a saved theme stays, so this is expected at Level 2. W5 is a nine-word next step.
