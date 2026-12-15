Review round 13, 15 December 2026, by a Claude reviewer agent that did not build the tool.

# Quality review, round 13: Plan my week

The standard is `projects/agentic-process/base/LEVELS.md`. I read round 12's review, today's `git
diff`, the tool's texts and today's run folders. I redid the sums in all seven replies and viewed
all ten captures. I put both Level 2 weeks and today's five Level 1 plans through `check_plan.py
--strict`, ran the tests, and tried to break the two new script pieces. A person has the last word.

## Verdict

Today is the best evidence the tool has had. Five Level 1 runs used one final text, two of them on a
week written by a session that never saw the instructions. I found no wrong figure in the five. The
two new script pieces are useful, each with small faults. The overall stays at 90: what is left is
mostly a person's to close.

## Round 12's fixes

| Fix | Done? | What I found |
| --- | --- | --- |
| 1. Final text run enough, on an untuned week | Nearly all | Two teacher runs (three were asked), two nurse runs, one HR run. Where doubtful time is counted, spare comes after the work |
| 2. "If" figures right, latest times explained | Partly | Every "if" figure is right. The 10 minutes kept to send is still unexplained, which misled the function check in three runs |
| 3. The flipping must, the small slip | Done | The emails are out in both teacher runs. No must slipped, so the slip rule was not tried. The new warning fires on 14 December's teacher run 3 |
| 4. Names whole on a laptop | Done | No cut name on any capture |
| 5. Records | Partly | 14 December is recorded. Today is not yet in the README, `site.json`, the evidence page or the paper. The engineer guide says 52 tests; there are 55. |
| 6. Carry to Levels 2 and 3 | Mostly | T1 and an overloaded week ran on today's skill. `SEQUENCE` is automatic. No warning exists for spare placed before work |
| 7. The tie rule | Not done | A person decides |
| 8. A person, platforms, the real link | Not done | AI cannot close |

## Would each person be glad of it?

**The nurse: yes, with one warning missing.** She gets "about an hour and a half a day for desk
stuff" inside long shifts. No rule covers that, and both runs read it sensibly. The first line,
about 22 h of work in 9 h, is what she half knows. Everything with a deadline is placed. Seven jobs
go, each with a move. The advice is humane: check the tyre before you drive. The runs agree on the
musts and moves. What falls short:

- **The two risks are never added up.** The function check is right. If the meetings come out of her
  desk time and she cannot stay on Friday, she has 7 h for 7.5 h of musts. Both replies say at the top
  that everything with a deadline "still fits".
- **The inspection log could be due today.** The message arrives on a Friday and says "by Friday 4pm".
  Run 1 warns about the trainee and the sister's do, but not the log, her biggest must. Run 2 covers it.
- **Run 2 leaves the permit to Wednesday,** though she only "thinks" it runs out on Thursday.

**The HR manager: yes, and the late notes advice is now safe.** "The latest he can send is Tues
16:20" gives 40 minutes on Tuesday and 3 h 20 on Wednesday, exactly the 4 h. The function check
calls this 10 minutes out. **It is not wrong, only unexplained:** the text finishes work 10 minutes
before a due time, so Wednesday ends at 11:50. On 14 December the same advice missed a legal
deadline by 20 minutes. One oddity: a policy draft with "no real deadline" is called a joint biggest
must, because a named colleague keeps asking.

**The teacher: yes.** Both runs give the same headline, hours, musts, moves and estimates. The late
printouts line (20 minutes held, 40 short) is right by the same 10 minute rule, but the table shows
30 minutes spare there, so it looks wrong. The loss is the free Friday evening of 14 December's best
run. Both runs now count Friday 20:30 to 21:00, only because the spare was about ten minutes short.

**The first screen is too heavy in all five.** "This rests on" is asked to be one line. It runs to
78 to 119 words, between the verdict and "Does not fit". Four of the five notes complain of it.

## Level 2

**T1 passes** every part of its "Pass when" line: 23 h in 32 h first, the saved set-up used, all
eight tasks planned, the quarter applied, and the board report done on Tuesday. The sums are right.

**The overloaded week adds up and makes sense:** 34.5 h planned, 6.5 h out, 6.5 h spare. All
deadlines are met and work stops by 17:30. But the bold verdict is too mild. It says "41 h of work
in 41 h" and "only fits if nothing goes wrong", when in their own hours they are 9 h over. Six of
the 9 extra hours hold only spare. The next line says so plainly; the verdict should. T2 to T9 were
not re-run.

## Level 3: what I broke

All 55 tests pass. A chain of five calendar files worked: blocks dropped and returned, with and
without `--fixed` and `--tz`, with folded, Japanese and emoji titles. Each `SEQUENCE` rose by one. A
file from elsewhere is refused clearly. Real faults:

1. **A dropped block stays in the calendar.** Give a task the id `fixed-tap`. Export, remove its
   block, export with `--previous week.ics`. No cancelled event is written, and nothing is said,
   because ids starting `fixed-` are taken for commitments. `--previous plan.json` gets it right.
2. **On Windows the script probably cannot read its own file.** Text output there turns `\r\n` into
   `\r\r\n`. A file like that gives "a calendar file with no events". I made the file by hand, not on
   Windows.
3. **The slip warning can ask for time the skill forbids.** Hours 9:00 to 13:00, a 4 h must due Monday
   12:00, one block 9:00 to 11:40. It says "20 minutes more of it fit". Only 10 do, as the skill stops
   10 minutes before. That is under the rule's own quarter hour, so it is a false alarm.
4. **It misses scraps.** Same day, no due time, one block 9:25 to 12:00. The 25 minutes from 9:00 are
   not usable spare, so the must could take them free. No warning.

Small: writing the output over the `--previous` file empties it first. `plan-format.md`'s command
list still shows `--previous plan.json`, against its own new advice.

## Scores

| Criterion | Target | Round 1 | Round 11 | Round 12 | Round 13 | Evidence for round 13 |
| --- | --- | --- | --- | --- | --- | --- |
| Level 1: immediate value | 95 | 70 | 94 | 94 | 95 | Five runs on one text, no wrong figure, no cut name, emails settled, an unseen week handled twice. Held there by the heavy first screen and risks not added up |
| Level 1: zero configuration | 100 | 75 | 84 | 84 | 85 | A stranger's message with no rule of its own worked twice. No chat app has fetched the link |
| Level 2: practical business value | 90 | 78 | 90 | 90 | 90 | T1 and an overload pass on today's skill. One mild verdict; T2 to T9 not re-run |
| Level 2: personal assistant usability | 90 | 66 | 84 | 84 | 84 | No real platform has run it |
| Level 3: engineering utility | 90 | 80 | 92 | 93 | 93 | The new warning catches the case it was made for, but has a false alarm and a miss |
| Level 3: integration flexibility | 90 | 76 | 89 | 89 | 89 | Automatic `SEQUENCE` is a real gain, offset by faults 1 and 2. No calendar app has imported a file |
| Differentiation between levels | 95 | 84 | 91 | 91 | 91 | The checker sees small slips now, not early spare |
| Consistency with the tool's purpose | 95 | 72 | 93 | 94 | 94 | The texts agree. Records and one command are behind |
| **Overall** | | 73 | 90 | 90 | **90** | |

## Does each level deliver distinct, demonstrable value?

- **Level 1: yes.** One message gives a week and what must go, now on a week nobody tuned for.
- **Level 2: yes, in simulation.** It plans from saved hours and habits.
- **Level 3: yes.** A checked format and calendar files that carry their own count.

## Remaining fixes, most important first

1. **A person, real platforms, the real link, one calendar app.** T1 to T9 in a real Project, Level 1
   from the link after merge, and `week.ics` with an update imported. AI cannot close.
2. **Fix the dropped `fixed-` block and the Windows output,** each with a test. Builder can fix.
3. **Shorten "This rests on"** to the assumption most likely to be wrong and its figure, about 40
   words. Move the rest to Notes. Builder can fix.
4. **Add the risks up.** Say whether the musts still fit if two assumptions fail. Name every job that
   may be due today. Builder can fix.
5. **Say why a time stops early:** "11:50, leaving 10 minutes to send". Builder can fix.
6. **Correct the slip warning:** stop 10 minutes before a due time, and count scraps. Builder can fix.
7. **Put the own-hours position in the verdict,** and open no extra evening for a few minutes of
   spare. This bends the 15% rule. A person decides.
8. **The tie rule:** does "a quarter longer" turn 1 h into 1.5 h? A person decides.
9. **Records:** today's round, 55 tests, the `plan-format.md` command. Builder can fix.

## Are more AI rounds worth doing?

No. The overall has been 90 for three rounds. Fixes 2 to 6 and 9 are one short pass with tests, and
one or two runs after the text changes. Then the pull request is ready for
a person, whose week is worth more than a round 14.
