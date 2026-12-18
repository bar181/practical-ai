# Quality review, round 4: Feedback themes

Reviewed on 17 December 2026 by an AI session (Claude) that did not build the tool and had not seen it. No
person has reviewed it. Bradley Ross has the last word. Every input is invented.

**How I scored.** I wrote my own list of urgent tenant comments before I opened the key or the replies. I fixed
all eight scores before I opened rounds 1 to 3, and changed none after. The scores in `quality-results/README.md`
and `site.json` I also read afterwards.

**What I ran.** The 83 tests (OK). The checker on the four Level 1 replies and the three weeks.
`compare_digests.py` on both week pairs. The engineer guide on 28 pool comments of my own. Then 49 wrong
inputs and 10 fair layouts, in a temporary folder.

## Scores

| Criterion | Target | Score | Evidence |
| --- | --- | --- | --- |
| Level 1: immediate value | 95 | **72** | Every hidden danger found, with good moves. But the reply is longer than the comments, and the headline changes from run to run |
| Level 1: zero configuration | 100 | **82** | One message and no account. No chat app has opened the link, and it opens only after a merge. The fallback is pasting a whole file |
| Level 2: practical business value | 90 | **66** | Counts, reply rule and drafts are right. Labels fire on one comment, and last week's small sign is forgotten |
| Level 2: personal assistant usability | 90 | **55** | Six platforms, none tested. The owner must paste a block over the old one every week |
| Level 3: engineering utility | 90 | **73** | The guide works first time. Plain slips are caught, 12 of 12. Meaning, and quotes in other marks, are not |
| Level 3: integration flexibility | 90 | **66** | Standard input, JSON, schema and exit codes work. It reads one reply layout, and refuses the tool's own template. No plugin install |
| Differentiation between levels | 95 | **84** | Three real jobs. Level 2 is mostly Level 1 plus one saved block |
| Consistency with the tool's purpose | 95 | **88** | One job, told the same way throughout. A few claims go past the evidence |
| **Overall** | | **73** | A sound draft that nobody has used |

## Does each level give distinct value?

- **Level 1: yes, for one thing.** It finds the danger a tired reader would miss. It does not yet save reading time
  at the sizes shown.
- **Level 2: partly.** The comparison, the topic answer and the drafts are new. Week to week memory is thin.
- **Level 3: yes.** A program that refuses a miscount or a tidied quote is useful, and Levels 1 and 2 cannot do it.

## Level 1, as the person who asked

My list was C11 (carbon monoxide), C22 (water in a light) and C32 (silent neighbour) for certain, then C13 and C27 the
same day, and C35 as borderline. All three tenant replies gave exactly those six, and no false alarm. The help desk reply
found its three. I would keep all four replies for the Act today table alone.

**Misfits: 1 clear, in 137 comments placed under a named theme** (Act today and Other left out). Help desk C31, "Phone
queue music should be a crime", is not about "Getting through to you is a struggle". Three more are loose: help desk C12
(an old laptop, under forms) and C23 (gave up long ago, under "Too slow"), and tenants 1 C21 ("not bad, not great", in a theme with the mood "Happy").

What would annoy me:

1. **The reply is longer than the comments.** The README promises to replace "an afternoon of reading".

   | Input | Words sent | Words back |
   | --- | --- | --- |
   | 38 tenant comments | 748 | 1,125 to 1,290 |
   | 45 help desk comments | 789 | 1,028 |
   | Salon, weeks 1, 2 and 3 (digest only) | 168, 129, 315 | 566, 799, 885 |

   Only the old run on 80 app reviews gave back less than it took (1,232 in, 1,019 out).
2. **The headline is honest, and not much use.** "Tied with 2 others" does not say which. Replies 1 and 3 lead with
   phones. Reply 2 leads with repairs, which is what the pile is about. The others split repairs over several themes,
   so a landlord acts on a different thing depending on the run.
3. **Two numbers for one thing.** The headline says 6 need action, and the sorted list says "Act today (3)". The
   notes explain it, at the bottom.

**The example page shows the best of three and does not say so.** `base/examples/tenant-survey.md` is reply 2,
word for word: the only one that names repairs. A reader should know that two other runs named phones.

## Level 2, as the salon owner

Every count, share, label and urgent total is right, by hand and by script. The booking answer has all five comments.
Both drafts sound like a person, promise nothing and tell me what to do first. The dog in the car park, inside a
happy review, is a real catch. No clear misfit in 47 comments.

Would it save me time each week? Not at 14 to 17 comments, which take a minute or two to read. It would save me the
drafts and the worry of missing something. Three faults:

1. **One comment earns a label.** Late pick-ups went from 2 to 1 and is "Falling". One comment is worth 7.1 points and
   the step is 5, so below 20 comments any single comment makes a trend.
2. **It forgets the small sign.** Week 2 says to watch a fringe cut too short (C13). Week 3 has a wrong trim (C8) and
   does not link them, because the saved list holds only counts. Spotting the second one is the point of a weekly tool.
3. **It cannot say if last week's urgent comments were dealt with.** Week 3 admits this. It does not know what they were.

Week 3 also cuts C14's "would be great if" and keeps the rest. The checker warns; the owner would not know.

## Level 3, my attack

The guide worked as written. My pool digest passed, and the renderer's page passed the reply checker. One
false alarm: "App wont let me cancel a booking" counts as someone leaving.

| | Failed | Warned | Silent, also with `--strict` | Total |
| --- | --- | --- | --- | --- |
| Aimed at gaps I saw in the code | 1 | 0 | **36** | 37 |
| Plain slips a model makes | 12 | 0 | 0 | 12 |
| **All wrong** | **13** | **0** | **36** | **49** |

I chose the 37 to get through, so this is not an error rate. A few are cousins of older finds: a false share in prose
was in round 3. By my reading a script could catch 20 of the 36, and 16 need a person. The ones that matter most:

| Silent | Where |
| --- | --- |
| The model drops a fraud complaint, then clears its own warning by writing "customer is just annoyed" in `looked_at`. The report never shows it | Digest |
| "good value" cut from "I wouldnt say it was good value". The same for "werent". The word list misses them without an apostrophe | Digest, reply |
| "Great lifeguards" cut from "Great lifeguards if you can find one" | Digest, reply |
| Invented words with a number, in single marks (C4 says '...'), in « », or as a block quote signed C4 | Reply |
| Real words, wrong number: "The showers are freezing" (comment C13) | Reply |
| "Urgent in all: 4 last time" when it was 1. A wrong points column. "One comment is worth 2.1 points" | Weekly reply |
| A rule the owner never gave, added to the saved list | Weekly reply |
| "I have emailed C9 and C22 for you". A refund promised in a draft nobody asked for | Reply |
| 2 of 16 written as 12%. The format says 13 | Digest, reply |

**Fair layouts: 4 of 10 pass with `--strict`.** Four are refused outright: last time's list in the shape of
`templates/my-themes.md` (its "Example" line, or a wrapped "Last time" line), a number column in the table, a
heading in place of bold, and the sorted list as a table. The last two break the contract's letter, but chat apps write
them. Two are refused only with `--strict`: an emoji beside the mood, and a comment that names "locker C40".

## Claims the evidence does not support

| Where | Claim | Problem |
| --- | --- | --- |
| `README.md` 11 and 45 | "An afternoon of reading becomes one message" | No run shows it. See the word counts |
| `README.md` 12 | "the rare urgent complaint is not lost" | True of these invented piles. Not a promise to make |
| `README.md` 80 | "proves every count and numbered quote in any pipeline" | Four kinds of numbered quote pass unread |
| `AGENTS.md` 41 | Exit 0 only when every share matches and every numbered quote is word for word | The same, and 12% for 13% |
| `guides/3-engineers.md` 76, `digest-format.md` 100 | A dropped "not" or "if" is a warning | Not for "wouldnt", or an "if" just after the quote |
| `base/examples/tenant-survey.md` | A typical run | The best of three, not said |

## Round 3's "What remains"

| Item | Now |
| --- | --- |
| 1. Real chat apps, live link | Open |
| 2. A real Project, a real person | Open. Simulated again |
| 3. Labels need more than one comment | **Open.** The evidence page leaves it to the owner |
| 4. Check the saved block | Closed |
| 5. Drop "(new)", no made-up date, keep what was typed | Closed |
| 6. Two-word quotes, nested fields, happy theme, "None found" | Mostly closed. Two words in prose still pass |
| 7. False alarms on notes and quoted terms | Closed for those cases |
| 8. Warn at one in eight | Closed |
| 9. Mismatches and test scripts | Partly. Test scripts fixed, some claims left |
| 10. "Just ahead of" in the bold line | Closed, but "2 others" names nobody |
| 11. A new session attacks and judges | Closed by today's attacker and this review |
| 12. Plugin install, real screenshots | Open |

**Why I score lower than round 3 (73 against 86).** The tool is no worse. I weigh three things more: nobody has
used it, the reply is longer than its input, and the weekly labels are noise at the size shown. We agree on the facts.

## Remaining fixes, by value

| Rank | Fix | Who |
| --- | --- | --- |
| 1 | A person sends the prompt in real chat apps, with their own comments and the branch's raw link until it merges, and says if they kept the reply | [person or platform] |
| 2 | Run T1 to T8 in one real Project for three weeks, with the person saving the block | [person or platform] |
| 3 | Label a theme only when it moves 5 points and two comments: `compare_digests.py` 59, `check_reply.py` 411, `ASSISTANT.md` 15, `SKILL.md` 98, guide 2 line 101 | [agent] |
| 4 | Shorten the reply below about 50 comments: one quote a theme, two notes. Cut the "afternoon" claim, `README.md` 11 and 45 | [agent] |
| 5 | Add one "Watching" line to the saved list: last week's small sign and its urgent comments, in a few words | [agent] |
| 6 | Say the tenant example is one of three, and what the other two named | [agent] |
| 7 | Name the tied themes when there are two or three, and join themes with one cause before counting: `INSTANT.md` 59 | [agent] |
| 8 | Print `looked_at` in the report; add "wouldnt", "werent", "couldnt" and a trailing "if" (`fb_common.py` 76 and 87); round 12.5 up (`check_digest.py` 227) | [agent] |
| 9 | Accept the tool's own template with `--block` (`check_reply.py` 340 and 357); read or refuse a numbered quote in any marks (`fb_common.py` 123) | [agent] |
| 10 | Install the plugin once | [person or platform] |

## Is another AI round worth it?

**No. It is ready for a person to try.** Do fixes 3 to 6 in one short pass, rerun the tests, and stop. Another AI
attack will always find more gaps in a checker of this kind, and another AI score would tell you nothing new. Keep the pull
request a **draft** until a person has used Level 1 on real comments.

## Recheck after the fixes, the same day

By the same reviewer, so neither fresh nor blind. I read the new replies, ran the 86 tests (OK) and ran my attacks again.

| Criterion | Round 4 | Recheck |
| --- | --- | --- |
| Level 1: immediate value | 72 | **75** |
| Level 1: zero configuration | 82 | **82** |
| Level 2: practical business value | 66 | **69** |
| Level 2: personal assistant usability | 55 | **55** |
| Level 3: engineering utility | 73 | **74** |
| Level 3: integration flexibility | 66 | **66** |
| Differentiation between levels | 84 | **84** |
| Consistency with the tool's purpose | 88 | **88** |
| **Overall** | 73 | **74** |

**Better.** Replies are a quarter shorter, both tenant runs lead with repairs, and ties are named. "Falling" no longer
follows one comment. Week 3 asks if last week's urgent comments were put right.

**Misfits: 1 clear in 100 placings,** and it matters. Tenants 4, now the published example, files C29 (moved out, flat
redone) under "Repairs needed". Without it, repairs and "Happy" tie at 8, and the headline changes.

**Worse.**

- The help desk's top theme, waiting, is shown by two quotes with no wait in them. One is praise cut from a complaint (C45).
- "Watching" stuck on late pick-ups for three weeks, though they are already a counted theme. Week 2 no longer flags the
  short fringe (C13), which the first text did.

**Length.** Level 1 is 922, 902 and 778 words. Two break the tool's own limit of 900. The weekly digests hardly moved:
493, 786 and 855 words for 168, 129 and 315 pasted. The checks page leaves that out. Its other numbers hold.

| Fix | Now |
| --- | --- |
| 3 labels, 6 example, 8 checker details | Closed |
| 4 length | Partly: Level 1 only |
| 5 "Watching" line | Partly: urgent yes, small sign no |
| 7 ties and joined themes | Closed, on two runs |
| 9 template, other marks | Template closed. Other marks are still unread, and now said |
| 1, 2, 10 | Open, for a person |

Of my 28 digest and reply attacks, 25 are still silent.

**Claims still wrong.**

- `README.md` 45: with 40 comments or fewer the reply is "about as long as what you pasted". It is a fifth longer for
  the tenants, and about three to six times as long for the salon.
- `guides/2-business.md` 101 and 102: "one comment never makes a trend". One comment still earns "new" or "gone".

**Next:** keep "Watching" for signs that have no theme, and correct those two lines. Then stop, and give it to a person.
