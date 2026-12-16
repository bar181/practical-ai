# Quality review, round 3: Feedback themes

Reviewed on 16 December 2026 by an AI session (Claude) that did not build the tool. No person has
reviewed it. Bradley Ross has the last word. Every input in the evidence is invented.

**How I scored.** I set the scores against `projects/agentic-process/base/LEVELS.md` before I read the
findings in round 1 and round 2. Two moved by a point afterwards, as I finished checking: integration
flexibility from 83 to 84, and consistency from 87 to 86. I was not blind to the earlier numbers: the
[evidence page](README.md) and `_build/site.json` print them. I did not read `test_scripts.py` at all. I
read the break report only after my own attempts.

**What I ran.** The unit tests (64, OK). `check_reply.py` on all 22 Level 1 replies and 12 weekly digests.
`compare_digests.py` on the three weeks. 31 wrong replies, 19 wrong digests, 16 fair layouts and 7
input files of my own, in a temporary folder. The JSON Schema on five digests. `check_links.py`,
`check_project.py` (its one problem was that this file did not exist yet) and `check_skills.py`. I opened
one capture, `result.webp`. I read the final Level 1 and Level 2 replies as the person who asked.

## Scores

| Criterion | Target | Round 1 | Round 2 | Round 3 | Evidence |
| --- | --- | --- | --- | --- | --- |
| Level 1: immediate value | 95 | 82 | 86 | **87** | The best proof yet. On two unseen piles, every run found the three hidden dangers, and the moves are ones you could act on. Held back by a "biggest theme" that changes from run to run on the same comments, a theme that still does not fit all its comments, and about 1,000 words per reply |
| Level 1: zero configuration | 100 | 85 | 86 | **86** | One message, no account, no file. Nothing new has been shown: every run was handed the text of `INSTANT.md`. No chat app has opened the link |
| Level 2: practical business value | 90 | 80 | 82 | **83** | The saved block now carries the counts, and both comparisons get every label right. But the final week 3 comparison gives a wrong number of urgent comments, "Other" is the longest bar, and one quote reads backwards |
| Level 2: personal assistant usability | 90 | 66 | 68 | **71** | Three new chats in a row ran on one block, and the form held. All six platforms are still untested. The person must paste a block over the old one every week, and the builder did that in the simulation |
| Level 3: engineering utility | 90 | 84 | 87 | **85** | Much better at counts, dropped comments and Act today quotes. But an invented quote with no number still passes in the themes table, in Act today and in Notes, while three documents say it cannot |
| Level 3: integration flexibility | 90 | 78 | 83 | **84** | Standard input, `--comments`, `looked_at`, `--strict` and clean exit codes all work. But `--save` can write JSON that fails the tool's own schema, and a TSV or a semicolon CSV is misread without a warning. No plugin install |
| Differentiation between levels | 95 | 86 | 90 | **91** | One answer, a weekly memory, and a proof. The block makes Level 2 a different thing from Level 1 |
| Consistency with the tool's purpose | 95 | 72 | 88 | **86** | Purpose and shape agree everywhere. The claims about the checker are stronger than the checker, and `paper.md` is two weeks old. See [mismatches](#where-the-documents-and-the-evidence-disagree) |
| **Overall** | | 79 | 84 | **84** | Better results and better scripts. The harder look found claims that do not hold |

No target is met.

## Does each level deliver distinct, demonstrable value?

**Level 1: yes.** A library manager gets a child's safety, a chained fire door and a rocking bookcase in
the first screen, out of 34 cheerful lines. That is worth keeping. It has not been seen through the real
path, a chat app opening the link.

**Level 2: yes in simulation, not shown in use.** The new block is a real gain: a new chat compared two
weeks with no old digest. That is value Level 1 does not give. No platform and no person has run it. The
comparison also told the owner something false, in finding 1 below.

**Level 3: yes.** The numberer, the checkers, the comparison and the schema are parts Level 2 does not
have. They catch dropped comments, false counts and reworded numbered quotes. They do not yet prove
"every quote", which is the headline claim.

## Findings, ranked by how much a real person would stumble

1. **The weekly comparison loses urgent comments.** The block saves "Act today" as the urgent comments
   that fit no theme, not all of them. Week 2 had two: C3 (private details) and C12 (charged more than the
   listed price). Its block says "Act today 1". So the [week 3 comparison](runs/2026-12-16-level-2-three-weeks/second-text/week-3-message-2.md)
   shows "1, then 1, steady" and talks of "last week's urgent one". `compare_digests.py` says 2, then 1.
   An owner would think one urgent thing happened. Two did. The builder's check compared only the labels,
   so it missed this.
2. **The "biggest theme" depends on the run.** It is the bold first line, so it is what people repeat. The
   same 45 help desk comments gave three answers: waiting (9 of 45), slow help (8 of 45), then "Everyday tech"
   tied with praise (7 each). The library's first run led with the building and the next two with technology.
   The counts are right each time; the sorting moved. No reply says so, and nor do the README or guide 1.
3. **A quote that reads backwards, in the final week 3 digest.** "the text didnt arrive 40 mins after I'd
   already collected him" (C14). The customer wrote that texts "would be great **if** the text didnt arrive
   40 mins after". Word for word, and it passes every check. Cut there, it says the text never came late.
4. **"Other" is the longest bar in week 3.** Four of 17 (24%), above both "biggest" themes at 3. One of the
   four is a poor trim, the only complaint about the work itself. `INSTANT.md` and the skill say to look
   again when Other is over one in eight. `ASSISTANT.md` does not say it, and the checker warns only over
   a quarter.
5. **The name rule did not hold in the final library run.** "Nobody picks up the phone" (2) has the library's
   phone and the council's. The next step, "Give one person the phone each shift", rests on one comment.
   The note says C11 belongs to the council, but the count still says two.
6. **The assistant may drop the person's own rules.** [The template](../templates/my-themes.md) has a
   "Replies" line: the sign-off and "never offer refunds in writing". The block in `ASSISTANT.md` and the
   skill has no such line, and the person is told to paste the new block over the old. I did not see it
   lost, because no run used that line.
7. **A long read.** The two final Level 1 replies are 988 and 1,132 words. The library's table has ten rows,
   three of them with two comments. The first screen earns it; the rest is proof.
8. **Week 2 broke its own rule on rounding.** It says changes were "worked out from the rounded shares", and
   shows 6 points where the exact fall is 5.4. The labels came out right. `ASSISTANT.md` now says to use the
   counts, and week 3 gives labels and no points for most rows.
9. **The saved dates are made up.** Blocks made on 16 December are dated 23 and 30 December. Week 3 says so;
   week 2 does not.

What is good: the moves now stop harm first ("Lock the account", "Take the lock off now"). Jokes and people
long gone are not called urgent. The notes explain the close calls.

## Round 2's remaining fixes

| Round 2 fix | Now |
| --- | --- |
| 1. Send the prompt in real chat apps | Not done. Needs a person or platform |
| 2. Run the Level 2 scripts in a real Project | Not done. Needs a person or platform. Simulated again, three weeks |
| 3. Re-run on the files that ship | Partly. The library and help desk replies and week 3 ran on the shipped text. Weeks 1 and 2 did not. Topic questions and draft replies have not run on it |
| 4. `ASSISTANT.md` holds its form alone, steps per platform | Fixed. Moods, bars and ties held in weeks 2 and 3. A table says where each part goes |
| 5. The sample obeys the skill, with notes | Fixed. It passes `--strict` and the schema |
| 6. Names that fit; only useful people in Act today | Partly. Act today is clean. A misfit remains (finding 5) |
| 7. Renderer and round trip | Mostly fixed. Quotes, notes and moves survive. The Other row's next step is lost, and `--save` can fail the schema |
| 8. Standard input and one-line errors | Fixed. Both tried |
| 9. "Ten of the eleven" and the doubled link | Fixed |
| 10. A fresh agent breaks the fixed scripts; a plugin install | Partly. A second agent attacked the version before the fixes; my attempts below are the first on the fixed one. No install |
| 11. Real chat screenshots | Not done. Needs a person |

## My break attempts on the fixed scripts

I used the final help desk reply and the second agent's digest. "Silent" means exit 0 with no new warning,
even with `--strict`.

| | Failed | Warned | Silent |
| --- | --- | --- | --- |
| 31 wrong replies, `check_reply.py` | 8 | 3 | 20 |
| 19 wrong digests, `check_digest.py --comments` | 1 | 0 | 18 |

**Caught:** a theme row removed, a quote from another theme, a repeated Act today row, "None need" over
three rows, "C4-C43" as a range, words in « », a row with only an invented quote, a zero-width character
in a quote. Warned: a bar too long, an unknown mood, "fault them" cut from "Cant fault them".

**Silent, and a script could catch it, worst first:**

| Attempt | Where |
| --- | --- |
| An invented quote with no number, beside a real one: "best help desk in the country by miles" | Reply, themes table |
| An invented quote with no number: They wrote "it caught fire last night" | Reply, Act today, the Why column |
| The same in Notes ("I will be calling my lawyer tomorrow") and in Next step | Reply |
| An invented quote **with** a number in `why` or `next_step`: "it exploded in my hands" (C30) | Digest. `check_reply.py` catches it once rendered |
| An invented quote in italics with a number, or in single marks with none, in Keep doing | Reply |
| An invented quote with no number in `keep_doing` | Digest. The reply checker warns on it |
| A tally that does not match the lines above it: "10 + 4 + ..." for "7 + 7 + ...", or Other left out of it | Reply. Only the sum is checked |
| `urgent` misspelt "urgnt", with its comments coded OTHER: three urgent comments gone, "None found" printed | Digest. An unknown field is ignored |
| A second bold headline: "44 comments read. None need action today." | Reply |
| Themes not largest first, or Act today below the themes | Reply |
| A comment that does not exist, named with no quote (C88) | Both |
| "nobody" cut off a quote: "has asked me for any" (C21) | Reply. The list of negatives has no "nobody" or "if" |
| A blank suggested move, a move far over 20 words, seven notes | Reply |
| `looked_at` naming C99; a blank theme name; a one-letter quote; a theme called "Others"; seven quotes, six the same; `why` of "." | Digest |

Silent, and left to a person or allowed by the format: a wrong number in prose, a quote stitched from
single words, a one-comment theme marked `saved`, no headline or moods in the JSON, the comments in
another order, two real quotes in reverse order, a line break in a theme name (the rendered page then
fails `check_reply.py`).

**Input files.** A semicolon CSV, common from a European Excel, becomes comments such as "1;Great" with
exit 0 (it stops only if a comment has a comma). A `.tsv` becomes one comment. A column called "comment
title" is chosen over "review text". Each prints one line that shows it, if someone reads it.

**Fair layouts: 9 of 16 pass.** Pass: Windows line ends, curly quotes, numbered headings with emoji, bold
headings, bold names, no code spans, "– C4" with line breaks, "and" in a list, smaller headings. Refused:
no outer pipes, headline as a heading, headline on two lines, sorted list as a table, a bold total
("= **45**"), "16 %", and "7 of 45 (16%)", where the message wrongly says the theme "says 45 comments". A
refusal is safer than a pass, but the bold total and "16 %" are small things to refuse.

## Where the documents and the evidence disagree

1. `site.json`, Level 2: "All three weekly digests **of the final text** pass". Only week 3 ran on the shipped
   text. Week 1 ran on the day's first text and week 2 on the one between
   ([checks](runs/2026-12-16-checks.md)).
2. `site.json`, Level 3: in the reply checker, "a quote or count it cannot read is an error, never a pass".
   An unnumbered quote passes in silence in the themes table, Act today and Notes.
3. Guide 3 says it checks "every quote anywhere in the reply". The README says "every quote word for word".
   `AGENTS.md` says both scripts exit 0 "only when ... every quote is word for word in the comment it names".
   Only numbered quotes are checked, and in JSON not those in `why`, `move` or `next_step`.
4. `digest-format.md` says an unnumbered quote in no comment is a warning (W10). It is, only in Keep doing
   and Worth watching. The script's own help text says this correctly.
5. Guide 3 says the renderer "writes the same reply again" from a saved file. The Other row's next step and any
   line above a table are lost. The saved JSON from the final library reply fails `digest.schema.json`, because
   its moods have capitals ("Unhappy"). So do the three recorded weekly digests.
6. `site.json` and the evidence page report one misfit in 208 placings and do not say that the two final runs
   were not judged, or that the final library run repeats the misfit. The checks page does say so.
7. [`paper.md`](paper.md) is out of date: 45 tests (now 64), 14 replies on three inputs (now 22 on five), "all of
   this was done on 1 December", "not by a third review", and urgent as a customer "saying they are leaving".
8. `docs/README.md` still says "built and reviewed by AI on 1 December 2026".
9. "Both comparisons match" is true of the labels only. The urgent count in week 3's text is wrong (finding 1).
10. Until the round 3 cells are filled, the evidence page and `site.json` still speak of two reviewers, and the
    page says the last fixes were checked "not by a third review".

These hold: 64 tests; 21 of 22 replies pass; 7 of 7 and 8 of 8 labels; 208 placings; 36, 6 and 10 of 52, and 3 of
30, as the replay lists them; every platform marked not tested; no person, no live link, no plugin install.

## Remaining fixes, ranked

| Rank | Fix | Raises | Who |
| --- | --- | --- | --- |
| 1 | Send the exact prompt in Claude, ChatGPT and Gemini with a live link. Record whether each opened it | Level 1, both | [person or platform] |
| 2 | Run T1 to T8 in a real Project, with a person replacing the block each week | Level 2, both | [person or platform] |
| 3 | Put the urgent total in the "Last time" line ("2 urgent, 1 in no theme"), in `ASSISTANT.md`, the skill and the template. Re-run weeks 2 and 3 | Level 2 value | [agent] |
| 4 | In `check_reply.py`, report every quoted string of three words or more that is in no comment, anywhere but theme names. In the themes table and Act today make it an error. Check `why`, `move` and `next_step` in the JSON | Level 3 utility | [agent] |
| 5 | Until then, correct mismatches 1 to 6. Update `paper.md` and `docs/README.md` | Consistency | [agent] |
| 6 | Say in the notes of each reply, the README and guide 1 that another run may sort differently, so a lead of one or two comments is not a ranking. Test the shipped text three times on one input and publish the spread | Level 1 value | [agent] |
| 7 | Compare each tally number with its line. Check largest first, the order of parts, one headline, and comments that do not exist. Refuse unknown JSON fields and blank names | Level 3 utility | [agent] |
| 8 | `ASSISTANT.md`: the one in eight rule for Other, and "do not cut a quote so it changes meaning: keep the if, not or nobody". Add the second to `INSTANT.md` and the skill | Levels 1 and 2 value | [agent] |
| 9 | Keep the template's "Replies" line in the block | Level 2 usability | [agent] |
| 10 | Write moods in lower case in `--save`. Detect tabs and semicolons in `number_comments.py`, or stop. Accept "= **45**" and "16 %" | Level 3 flexibility | [agent] |
| 11 | Run topic questions and draft replies on the shipped `ASSISTANT.md` | Level 2 value | [agent] |
| 12 | Install the plugin once, and replace the captures with real chat screenshots | Level 3 flexibility, Level 1 | [person] |

## Overall

**84 out of 100** (79, then 84). The results a person sees are better than in round 2, and the urgent lift
now works on piles the builder did not write. The score does not rise because the weekly comparison
misreports urgent comments, the headline theme moves between runs, and the checker is described as
stronger than it is. An agent can fix all three. Keep the pull request a **draft**: no chat app has opened
the link, no platform has run Level 2, and no person has tried any level.

## Recheck after the fixes, the same day

**This is the same reviewer, so it is not a fresh or a blind review.** I know my own findings and went
looking for them. The fixes were also written to my attempts. `paper.md` is being rewritten, so I left it
out. No person has reviewed this.

**What I ran.** The 68 unit tests (OK). Both checkers on the four final Level 1 replies and the three final
weeks. `compare_digests.py` on the three weeks. My 50 earlier attempts and 16 fair layouts again, then 21 new
attempts and 6 new fair layouts. The JSON Schema on seven saved digests (all valid). I read the comments
before the final replies, but I already knew the key from round 3.

### Scores

| Criterion | Target | Round 3 | Recheck | Evidence |
| --- | --- | --- | --- | --- |
| Level 1: immediate value | 95 | 87 | **89** | No misfit in 169 placings, and all three dangers found in all four final replies. The help desk replies are 879 to 937 words. The bold first line still names a different biggest theme each run |
| Level 1: zero configuration | 100 | 86 | **86** | Nothing new shown. No chat app has opened the link |
| Level 2: practical business value | 90 | 83 | **86** | Urgent totals right, reply rule kept, both drafts safe. "Falling" is still given to a one-comment move that the notes call level |
| Level 2: personal assistant usability | 90 | 71 | **73** | The block now keeps the person's own line, and it survived three new chats. Six platforms untested; a person must still paste the block each week |
| Level 3: engineering utility | 90 | 85 | **87** | Most of my earlier breaks are stopped. 17 of 21 new ones are not, and the saved block is not checked at all |
| Level 3: integration flexibility | 90 | 84 | **86** | TSV and semicolon files read correctly, saved JSON fits the schema, unknown fields refused at the top level. `--strict` stops some right replies. No plugin install |
| Differentiation between levels | 95 | 91 | **91** | Unchanged |
| Consistency with the tool's purpose | 95 | 86 | **89** | Most claims now say "numbered". A few still say "every quote" |
| **Overall** | | 84 | **86** | Real gains in what a person reads. Still no target met |

### Theme fit and Act today

| Reply | Placings | Misfits | Closest calls | Key's three dangers |
| --- | --- | --- | --- | --- |
| Help desk 4 | 45 | 0 | C23, who gave up on the help desk, under "Waiting for help is painful"; C35, a "low" priority, under "Nobody tells us what is happening, or why" | 3 of 3 |
| Help desk 5 | 45 | 0 | C45, mostly thanks, under "Getting through to someone is a pain" (true of it, and the mood says mixed) | 3 of 3 |
| Help desk 6 | 45 | 0 | None worth naming | 3 of 3 |
| Library 4 | 34 | 0 | "Opening hours and the lost mobile van" is two subjects in one name | 3 of 3, plus C23, which the key calls borderline |

**0 misfits in 169 placings.** The council's phone (C11) is now in Other. None of the key's false alarms, or the
people who left long ago, is in Act today. One softer move: for C17 the library reply now says "consider
police", where run 3 said to tell them today.

### The three weeks, read as the salon owner

I would keep using this. Week 3 says "2 last week, 1 this week", which is right. The owner's reply rule is in
all three blocks, and both drafts are signed Rosa and offer no refund. Every count, share and label in both
tables is right. C14's quote now keeps "great if". Three things would make me stop:

1. **"Level" and "falling" contradict each other.** Week 2's notes say themes one or two comments apart are
   level, even Booking problems (5) and Gentle care (3). The next message says Booking problems is "now the biggest
   theme on its own", and labels Late pick-ups "Falling" for 2 to 1. One comment is worth 7 points and the
   step is 5, so any single comment earns a label. The reply admits this, but the label is what I would repeat.
2. **"Deposit (new)" is saved into week 3's block as the theme's name.** Week 4 is told to use names exactly as
   written, so the theme may stay "new". The last line of the same block calls it "Deposit".
3. **The blocks are dated 23 and 30 December.** The runs were on 16 December. Neither reply now says the date
   was assumed. What the person typed each week is not kept with the runs, so I cannot tell if they gave it.

### My findings, one by one

| Finding | Now |
| --- | --- |
| 1. The comparison loses urgent comments | Fixed. Totals are in the block and right in both comparisons |
| 2. The biggest theme depends on the run | Partly. Three shipped runs, three answers (9, 7 and 8 of 45). The README, guide 1 and each reply's notes now say so. The bold line does not |
| 3. A quote that reads backwards | Fixed in this run and in the rules. The checker now warns after "if" and "nobody" |
| 4. "Other" is the longest bar | Partly. Still 4 of 17 (24%). The rule is in `ASSISTANT.md`, and the reply explains why it found no theme. The checker still warns only over a quarter |
| 5. The name rule did not hold | Fixed. 0 of 169 |
| 6. The "Replies" line lost | Fixed, and shown through three blocks |
| 7. A long read | Partly. Help desk about 900 words, from 988. Library 1,089, from 1,132, still ten rows |
| 8. Changes from rounded shares | Fixed. "Up 4.6 points" and steady is right |
| 9. Made-up dates | Not fixed. Week 3 no longer says it assumed the date |

### My mismatches, one by one

| Mismatch | Now |
| --- | --- |
| 1. "Final text" for all three weeks | Fixed. All three now ran on the shipped text |
| 2. "Never a pass" in `site.json` | Fixed |
| 3. "Every quote" | Partly. The contract in `AGENTS.md` and the README's "Can I trust the counts?" are fixed. The README's Level 3 row and agent question, the Level 3 row in `AGENTS.md`, the Level 3 `line` and `use_case` in `site.json`, the top of guide 3 and the plugin description still say "every quote and count". Guide 3 also says "every quote in ... Act today", which the attempts below disprove |
| 4. W10's reach in `digest-format.md` | Mostly fixed. It leaves out that only three words or more count, and that words holding a theme's name are let through |
| 5. "The same reply again", and the schema | Fixed |
| 6. The final runs not judged | Fixed. It is now said. This recheck judges them, but I am not a new session |
| 7. `paper.md` | Not checked: being rewritten |
| 8. `docs/README.md` | Fixed |
| 9. "Match" meant labels only | Fixed, and now true of counts, labels and urgent totals |
| 10. "Two reviewers" | Waiting for this verdict |

**New ones.**

- The evidence page and `site.json` say 12 of my 50 attempts are still silent. I count 11 of 50. The
  twelfth is an unchanged control left in my files. The checks page explains 51 against 50; the other two do not.
- The evidence page's "What changed" table is cut by a blank line, so the round 3 row will not show as a row.
- Guide 1 still links the library's run 3, made on the older text, with the misfit. Run 4 is the better one.
- `level-2-tests.md` does not test the urgent total or the "Replies" line, the two things just added.
- The checks page reports "5 notes" in week 1 as if the reply had five. It has four, then a closing paragraph.
  That warning is a false alarm, and `--strict` refuses a right reply.

### Break attempts

**Earlier ones again.** Of the same 50, 22 fail, 17 are warned about and 11 are silent (38 before). Of 16 fair
layouts, 12 pass (9 before). Still silent: invented italics **with** a number in Keep doing, invented words in
single marks, a wrong number in prose, a quote stitched from single words, two real quotes in reverse order,
a one-comment theme marked `saved`.

**21 new ones: 2 fail, 2 are warned about, 17 are silent even with `--strict`.** Caught: a real and an
invented quote in one Act today cell, a right quote with the wrong number, a bar too long, and an
urgent comment filed under praise, but only because the rows were then out of order.

| Silent, and a script could catch it, worst first | Where |
| --- | --- |
| The saved block says Booking problems 9 when the digest says 2 | Reply. Next week's comparison would be wrong |
| The saved block says "0 urgent in all" when there is one | Reply |
| The saved block with the "Replies" line taken out (needs last week's block to compare) | Reply |
| "None found" written above an Act today table with three rows | Reply |
| A short invented quote in Why today: They wrote "it exploded" | Reply. Under three words is not looked at |
| An invented quote that contains a theme's name: "everyday tech that gets in the way nearly killed my son" | Reply, Why today. The exemption for theme names lets it through |
| The same trick in `keep_doing` | Digest |
| An urgent comment coded to the happy theme, which the rules forbid | Digest |
| A misspelt field inside a theme or the coding: "cuont": 99, "alos" | Digest. Only top-level fields are checked |
| A numbered, invented quote in a theme's `definition` | Digest |
| A blank next step in the themes table | Reply |
| `looked_at` with "x" as the reason; `source` changed from the collected file | Digest |

Silent, and left to a person: a false share in prose, "C1 threatens legal action" with no quotation marks, a theme
named "Best in the world" (the rendered page then fails `check_reply.py`).

**New fair layouts: 2 of 6 pass with `--strict`.** Pass: numbered notes, two quotes split by a line break. Warned:
a next step with words to write on a form, a note explaining a phrase, a paragraph after the notes.
Failed outright: a reason that quotes a term, such as "a known ignition risk".

### What remains

| Rank | Fix | Who |
| --- | --- | --- |
| 1 | Send the exact prompt in real chat apps with a live link | [person or platform] |
| 2 | Run T1 to T8 in a real Project, with a person saving the block each week | [person or platform] |
| 3 | Make the labels and the "level" rule agree: call a theme rising or falling only when it moves 5 points **and** by more than one comment (or two). Change `ASSISTANT.md`, the skill and `compare_digests.py` together | [agent] |
| 4 | Check the saved block in `check_reply.py`: its counts against the digest, its total against N, its urgent total | [agent] |
| 5 | In the saved block, drop "(new)" from a theme's name, and say when the date is assumed. Keep what the person typed with each run | [agent] |
| 6 | Look at two-word quotes in Why today. Let a theme's name through only when it is the whole quote. Check `definition`, nested field names, an urgent comment under a happy theme, and "None found" above a table | [agent] |
| 7 | Stop the false alarms: a paragraph after the notes is not a note, and a quoted term in Why today is a warning, not an error | [agent] |
| 8 | Warn when Other is over one in eight, the rule the instructions give | [agent] |
| 9 | Fix the new mismatches above, and the remaining "every quote" claims. Add the urgent total and the "Replies" line to the test scripts | [agent] |
| 10 | Show the closeness in the bold line when the next theme is one or two behind, for example "just ahead of ..." | [agent] |
| 11 | A new session that has not seen my attempts breaks the last version and judges theme fit | [agent] |
| 12 | Install the plugin once; replace the mock captures with real chat screenshots | [person] |

**Overall: 86 out of 100.** What a person reads is now right where it was wrong. What holds it back most cannot
be fixed by an agent: nobody has opened the link, used it for a real week, or installed it. Keep the pull
request a **draft**.
