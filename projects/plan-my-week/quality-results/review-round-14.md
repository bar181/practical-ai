Review round 14, 22 December 2026, by a Claude reviewer agent that did not build the tool.

# Quality review, round 14: Plan my week

The standard is `projects/agentic-process/base/LEVELS.md`. I read round 13's review, today's `git
diff` and `git status`, the 21 December commit (35a14ce) and its runs, today's run folders, and the
tool's texts. I redid the sums in both Level 1 replies and in Level 2 final-text T1 and T8. I typed
T1 and T8 into the plan format and ran `check_plan.py --strict` on them. I ran the tests, re-ran
three of round 13's breaks, and tried to break the new `needs` field. My files are in the reviewer's
scratchpad, not in the repository. A person has the last word.

## Verdict

The holiday change is right for most people, and Level 2 is better for it. But it has one gap that
matters this week of the year: with no clue to where someone lives, the text now plans Christmas Day
and New Year's Day as working days. The new `needs` field fixes a real false failure, and it also
lets a planner drop a must from an empty week and still pass `--strict`. No figure in today's four
replies is wrong except one cautious line. The overall stays at 90.

## What I checked of the builder's claims

| Claim | True? | What I found |
| --- | --- | --- |
| `INSTANT.md` trimmed from 1,457 to 1,441 words | Yes | `wc -w` gives 1,457 at HEAD and 1,441 now. The runs' copy is 1,427 words and differs from today's file only by the no-clue sentence |
| One sentence added for a week with no clue to where | Yes | "No clue to where? Name no holiday; say in Notes you did not check." |
| "Where I work" in the set-up, and no country named when nothing says where | Yes | In `SKILL.md`, `ASSISTANT.md`, the template and all three guides. Not in `level-2-tests.md`'s set-up (see fix 6) |
| An optional `needs` field in the checker | Yes | In the checker, `plan-format.md` and the schema, with one new test. 59 tests pass. The guide and `site.json` still say 58 |

## Round 13's fixes

| Fix | Done? | What I found |
| --- | --- | --- |
| 1. A person, real platforms, the real link, one calendar app | Not done | AI cannot close |
| 2. The dropped `fixed-` block and Windows output | Done | Fixed on 15 December. I re-ran both: a task `fixed-tap` removed on a replan is now written as cancelled, and a file with doubled returns is read |
| 3. Shorten "This rests on" | Done | The text says 40 words at most. Today's lines are 40, 40 and 35 words |
| 4. Add the risks up; name every job due today | Done | The researcher's reply names a pair of overruns that would make a must slip, and I found that sum right. Both Level 1 replies name the "if that day is today" case |
| 5. Say why a time stops early | Done in the text | "Leaving 10 minutes to send" is in step 7. No run today put a block near a due time |
| 6. The slip warning: 10 minutes, and scraps | Done | My round 13 case (a block to 11:40, due 12:00) no longer gives a false alarm |
| 7. Own-hours position in the verdict | Not done | A person decides |
| 8. The tie rule | Not done | Still live: final T1 turns 1 h into 1.5 h twice with the "quarter longer" rule |
| 9. Records | Partly | 21 December is recorded. Today is not. 58 tests are named; there are 59 |

## Would each person be glad of it?

**The researcher: yes.** Every figure I redid is right: 24.5 h free, 19.5 h planned, 5 h spare,
each day's row, each task's hours, and "5 of the 19.5 h are my estimates". Monday 18 January 2027
is Martin Luther King Jr. Day (the third Monday). The reply leaves it unplanned, keeps the booked
office hours with "check the date", and says working it adds 5 h. The reagent order sits 45
minutes before its noon cut-off, and the reply says so. The "grant takes 7 h" fallback adds up:
review 1 splits across Wednesday and Friday and spare falls to 3 h. Small things: spare is written
into the table as blocks, and the mentor lunch is both a fixed slot and listed as "time not given".
The builder wrote this week knowing the rule it tests, so it is a weaker test than an unseen week.

**The restaurant manager: yes, with one wrong line.** The sums are right: 21 h free, 12 h planned, 9
h spare, and 6.5 of the 12 h are estimates. Counting 15:00 to 17:00 between services as work time is
the biggest call, and the reply puts it in "This rests on" with the right fallback (14 h free, only
fits if nothing goes wrong). The function check's faults stand:

- **"You would have no slack left before Thursday" is wrong.** If the prep takes 5 h, 1.5 h of spare
  still sits before Thursday (Tuesday 16:30 to 17:00, Wednesday 16:00 to 17:00).
- **The fallback forgets the interviews.** Without 15:00 to 17:00 there is no afternoon slot on
  Tuesday or Wednesday, which is what the person asked for.
- **Thursday's two writing hours may clash with the inspection,** which has a day but no time.
  Friday morning has room, and the reply does not point to it.

The reply says the 3pm review "was an hour ago". The run record says the session was told only
the date, but the function check says the message was sent at 16:00. The record should say which.

**The Level 2 person: yes.** Final T1 is right on every line: 32 h free, 22 h planned, 10 h spare,
the board report done on Wednesday, the quarter added, the saved hours used. The "offsite takes 8 h"
line adds up (4 h more from spare, 6 h left). T8 is right too: 31.5 h free with the shorter
Wednesday, 14.5 h planned, 17 h spare, and the "twice as long" line holds 2.5 h in Tuesday's gaps.
It flags the client call that now falls after Wednesday's end and leaves the choice to the person.
Both typed plans exit 0 with `--strict`. One fault repeats from the first text: T1 says "15 of the
22 h are my estimates", but its own "est." marks add to 14 h. It counts the quarter added to the
person's 4 h as its own estimate. The text does not say whether it should.

## The holiday change

**Naming no country's holiday when nothing says where is better than guessing, for most people.**
The 21 December text made the first-text runs guess. T1 named Australia Day and India's Republic
Day for a person with no known country. T7 added that to a reply meant to ask for one thing. T6 said
"no public holiday in the places I know of" for a week with an Irish bank holiday in it. A wrong
"none" is the worst of these, because the person trusts it. The new line in the set-up puts the
answer where it belongs, once. T9 now asks for it and, when the answers leave it out, says so
once.

**T7 now obeys "ask for the to-do list only".** It names the week, gives one example and says the
set-up covers the rest: 85 words, one ask. The first-text T7 had a third paragraph about 26 January.

**What is now worse:**

1. **Christmas Day and New Year's Day.** The rule says that with no clue, name no holiday and plan
   the days as usual. A clue-free message for the week of 28 December to 1 January, or 21 to 25
   December, now plans work on a day that is a public holiday in most countries. That is the fault
   the 21 December commit fixed. The electrician's message had clues (£, VAT), so its runs do not
   cover this. No run has tested the no-clue path at Level 1: both of today's Level 1 runs used the
   text before that sentence, and both found a clue.
2. **An Australian at Level 2 learns less.** First-text T1 said "if it's a holiday for you, the week
   still fits, with 5 h spare". Final T1 says only, in Notes, that it did not check. They will know
   their own holiday, so this is small.
3. **"A guess" and "no clue" are not told apart.** The runs guessed the US from "$" and "IRB" and
   the UK from "rota" and "till". Both were sensible, but the text does not say how weak a clue may
   be.

## Level 3: what I broke

59 tests pass. The two plans I typed pass `--strict`. The `needs` field does what its test says: the
21 December oil change now passes with a warning, the musts-first rule still fires, an empty reason
is an error, and a whole-plan baseline stops a fix from adding one. But it is too wide:

1. **A must can be dropped from an empty week.** Take the test plan, remove the 3 h newsletter due
   Wednesday, move the invoices to Thursday, and add `"needs": "x"`. `--strict` passes with exit 0,
   while 20.5 h of usable spare sits before it is due. Without `needs`, the same plan fails twice.
   A garage slot is a fair reason for an errand. It is rarely a fair reason for a must.
2. **Any word is a reason.** `"x"`, `"time"` and `"focus"` all pass. A plan with every task, the must
   included, moved out of an empty week with `"needs": "focus"` passes `--strict`.
3. **The guard is on the task, not the hours.** If the baseline marks 3 h of a task with `needs`, a
   fix can raise it to 6 h and pass.
4. **A first plan is not guarded.** The usual baseline is the person's task list, which has no moves,
   so the planner can add `needs` freely. The non-must error text even offers `needs` as one of three
   ways out. An agent that loops until exit 0 will take it, and the warning only helps if someone
   reads it.

Small: the spare messages print the whole slip, not the part `needs` leaves for the spare to cover.
`SKILL.md` never mentions `needs`; only `plan-format.md` does.

## Scores

| Criterion | Target | Round 1 | Round 12 | Round 13 | Round 14 | Evidence for round 14 |
| --- | --- | --- | --- | --- | --- | --- |
| Level 1: immediate value | 95 | 70 | 94 | 95 | 95 | Two new weeks, all sums right but one cautious line. Opening now short. The holiday rule (21 December) fixed a real Christmas Day fault. Held by the untested no-clue path, which would now miss Christmas and New Year |
| Level 1: zero configuration | 100 | 75 | 84 | 85 | 85 | Unchanged. No chat app has fetched the link |
| Level 2: practical business value | 90 | 78 | 90 | 90 | 91 | T1 to T9 all re-run on the 21 December skill, and T1, T7, T8 and T9 on today's. T8 passes for the first time on this skill. "Where I work" puts holidays in the set-up |
| Level 2: personal assistant usability | 90 | 66 | 84 | 84 | 85 | T7 is one ask again; T9 asks where and handles no answer. Still no real platform |
| Level 3: engineering utility | 90 | 80 | 93 | 93 | 92 | Round 13's four faults fixed; I confirmed three. `needs` fixes a false failure but lets a must slip from an empty week under `--strict` |
| Level 3: integration flexibility | 90 | 76 | 89 | 89 | 90 | `fixed-` ids and Windows files now work. No calendar app has imported a file |
| Differentiation between levels | 95 | 84 | 91 | 91 | 92 | Level 2 now keeps where you work, which a one-off message cannot |
| Consistency with the tool's purpose | 95 | 72 | 94 | 94 | 93 | The texts agree on holidays. Records are a day behind, 58 tests named for 59, and the test set-up lacks the new line |
| **Overall** | | 73 | 90 | 90 | **90** | |

## Does each level deliver distinct, demonstrable value?

- **Level 1: yes.** One message gives a week that adds up, names the holiday it found, and says what
  would break it.
- **Level 2: yes, in simulation.** It plans from saved hours, habits and now place, across nine
  scripts.
- **Level 3: yes.** A checked format and calendar files that update cleanly. The `needs` gap weakens
  the promise that `--strict` catches a needless slip.

## Remaining fixes, most important first

1. **A person, real platforms, the real link, one calendar app.** T1 to T9 in a real Project, Level 1
   from the link, and `week.ics` with an update imported. Only a person can close this.
2. **Narrow `needs`.** It should not excuse a must from the spare rules under `--strict` (an error,
   or a must needs `person_chose` instead). Guard hours, not only the task, against a baseline. Take
   `needs` out of the error text an agent reads. Add my three breaks as tests. Builder can fix.
3. **Holidays kept almost everywhere.** With no clue, still treat 1 January, and probably 25
   December, as a holiday "(assumed)", named after the verdict. Then run one unseen, clue-free week
   with Christmas or New Year at Level 1, and one ordinary clue-free week. Builder can fix; a person
   should approve which days count.
4. **The restaurant faults.** Check a "no slack left" line against the gaps. Keep the person's own
   limits ("Tue or Wed afternoon") in a fallback. When an event has a day but no time, say a block
   that day may clash. Say whether the time between two shifts is work time. Builder can fix.
5. **Say whether the set-up's correction counts as "my estimates".** Two Level 2 runs differ from their
   own marks by 1 h. Builder can fix.
6. **Records.** Today's runs into the README, `site.json`, the evidence page and the paper. 59 tests
   in the engineer guide and `site.json`. Decide whether `level-2-tests.md`'s set-up gets "Where I
   work" or stays without it on purpose, and say which. The Level 2 run README names this review
   before it existed. Record what time the restaurant session was given. Builder can fix.
7. **The own-hours verdict, the extra evening, and the tie rule** from round 13. A person decides.

## Are more AI rounds worth doing?

No. The overall has been 90 for four rounds. Fixes 2 to 6 are one short builder pass with tests and
two Level 1 runs. The break plans above are easy to re-run without a reviewer. After that, the pull
request is ready for a person, and a person's week will teach more than a round 15.
