Review round 10, 10 December 2026, by a Claude reviewer agent that did not build the tool.

# Quality review, round 10: Plan my week

The standard is `projects/agentic-process/base/LEVELS.md`. I read round 9's review and its remaining
fixes, then today's changes with `git diff a37c1df -- projects/plan-my-week/base
projects/plan-my-week/skills projects/plan-my-week/AGENTS.md`: one commit (`9af7984`, the first
text) and the uncommitted `INSTANT.md` and `SKILL.md` (the second text), which I also read on their
own with `git diff HEAD`. I read the README, `_build/site.json`, `ASSISTANT.md`, the skill, the
guides and the Level 2 test scripts.

For Level 1 I read both teacher run folders and both HR run folders: the message (the same, byte for
byte, in all eight runs), every reply and run note, and both function checks in full with their
`--strict` outputs and alternative plans. I redid every day's free, planned and spare figure in
second-text teacher runs 1 and 2, every task's hours in run 1, run 3's claim about the time before
Thursday's hand-back, and the HR week's totals. My sums agree with the function checks on every
figure I redid. I cut all sixteen captures into 750 pixel slices and viewed the laptop captures of
all four second-text runs and the first-text run 1, and parts of the phone captures. For Level 2 I
read the 8 December T1 that today's run continues, T2 to T6, T8 and the run note, and redid T2's,
T3's, T4's, T6's and T8's arithmetic. For Level 3 I ran `test_scripts.py` (50 tests, OK) and
`check_plan.py --strict` on all five second-text plans the function check transcribed (exit 0 on
each, the alternative plan included). `check_project.py projects/plan-my-week` says "layout ok".
`check_links.py .` finds 876 Markdown files and one broken link, to this file, which writing it
closes. I wrote only this file. A person has the last word.

## The builder's five claims

| Claim | Verdict | What I found |
| --- | --- | --- |
| 1. First text: the evening rule settled in one line; time straight after the day counted before evenings, at most two hours an evening, never the evening after a long commitment away; the doubtful hours in the headline; "This rests on" gives each kind of doubtful time; the latest a wait can end inside that person's hours; breaks and lunch not free when periods are a count, times to 5 minutes; a half-hour block drops "assumed" before its name; errands and evening travel in Notes. 1,407 words | In the text; most of it shows | No run note flags the evening rule against the limit rule any more; all three did in round 9. All six teacher runs show "(D h of it outside your hours, assumed)" and split after school from evenings in "This rests on". None of the eight runs plans work after parents' evening. All eight latest-wait times sit in working hours, with time left. Breaks and lunch are never free in any teacher run. On the first text the three runs still chose different bell times and two put the teacher off site through period 3, which led to the second text. Half-hour names are still cut on the laptop |
| 2. Second text: the person's own dated musts before ones the run inferred, with no more spare before a due point than the 15% needs; every clue to a commitment's length used; N + S = M in the verdict; each day its own section on a narrow screen. 1,422 words | Partly works | The clue rule works: all three runs end the training at 10:45 and keep the teacher in for the period 3 hand-back. N + S = M holds in all four replies, but S is now the rounded total spare, scraps included: run 3 says "3.5 h kept spare" when 2.5 h is usable (its arithmetic says so). The musts rule works in runs 1 and 2 and fails in run 3 (below); run 3's note says the spare part was unclear. The stacking rule holds on all three teacher phones and fails on the HR phone. `INSTANT.md` is 1,422 words: 21 over the size round 8 asked for, 25 more than round 9 |
| 3. Level 1 runs: the teacher week three times and the HR week once on each text, each checked by a separate session | Done, with one gap in the records | Each folder says who wrote what. Both function checks read no instructions, transcribed every week, ran `--strict`, and built alternative plans that prove a fault rather than assert it. Gap: three sessions (first-text teacher run 3, second-text HR run, and both function checks) say the environment loaded the project's own `AGENTS.md` and `CLAUDE.md`, with the output contract, into their context. Each says it set them aside. The run folders' READMEs do not mention it. First-text run 3 also ran Python on its own calendar against "run no code" |
| 4. Level 2: the rest of a block in progress, a held slot, the spare after a replan, "Your week from now", "anything new?" skipped when told, the standing instructions in the skill's order; T2 to T6 and T8 simulated | In the text; all six pass | Verdicts below. The tie rule is untouched for the third round. T8 ran in the same session that had just run T2 to T6, not a fresh one, and its record does not say the saved set-up had the Wednesday change (the 8 December T8 record did) |
| 5. Level 3: no change today | Confirmed | 50 tests pass; layout ok. Today's two function checks found a real gap in the checker, though: it passes a plan that slips a dated must while the spare that could hold it sits before the due point (below) |

## Level 2, T2 to T6 and T8 against "Pass when"

| Test | Verdict | Evidence |
| --- | --- | --- |
| T2 Something came up | Pass | Headed "Your week from now", as the new rule says. At Tuesday 11:00 the board report has 0.5 h left (Monday 2 h and Tuesday 8:30 to 11:00 of its 5 h). The fix is 4 h with the quarter, all today: 11:00 to 12:00, 12:30 to 13:00, 14:00 to 16:30. Two blocks move: the board report's last half hour to Wednesday 11:30 (still a day early) and the safety policy to Thursday. Interview 2 stays, so no candidate is affected. "Does not fit: nothing". An optional line to the client. My sums agree: free from now 5, 6.5, 7.5, 4 (23 h); planned 5, 4.5, 5, 2.5 (17 h); spare 6 h; 15% of 23 h rounds up to 3.5 h. The 17 h adds up task by task |
| T3 What should I do now? | Pass | One answer: the client proposal revisions block with 1 h 15 left, then the board report's last half hour, then "Spare left today: 2 h" at 12:30, 14:00 and 16:00. I count the same 2 h. No full plan |
| T4 Friday review | Pass | Planned 24.5 h; done 12.5 h; carried over 12 h, and the six carried tasks add to 12 h. One change from the person's numbers (6 h against 4 h is half as long again), for reports only, a small sample, applied only on a yes. No praise or blame. It asks whether the tracker, Monday's first half hour, was really not done. It ends with the "Next week starts with" block |
| T5 Remember | Pass | The whole set-up in one block with the Wednesday change, dated. It says plainly it cannot save and where to paste. It flags that the 15:00 client call now falls after the stop and moves nothing. Unlike round 9's T5, it does not reissue the carry-over block, so that block's "Set-up changes: none" is stale; the run note says so |
| T6 Plan next week | Pass | Starts from T4's carry-over and uses the 15:00 Wednesday stop unasked: Wednesday 6 h free. My sums agree: free 6.5, 7.5, 6, 7.5, 4 (31.5 h); planned 12 h; spare 19.5 h. Round 9's slip is fixed: "unless they pass 18.5 h" is right (19.5 h less the 5 h minimum is 14.5 h of room on 4 h). It does not apply the unagreed reports change, and ends "Anything new to add?", rightly, as nothing new was given. The tie rule still shows "Read safety policy 1 h est., 1.5 h" |
| T8 Carry-over in a new chat | Pass, on a weaker record | Plans from the pasted block, does not add the quarter again to hours already corrected, adds the new 2 h task as 2.5 h with the quarter, and asks nothing: the person had just said what was new, which the new rule covers. My sums agree: 14.5 h in 31.5 h, 17 h spare; "unless they pass 16 h" is right. It uses the Wednesday stop; the pass line allows that only if the set-up was updated where the instructions live, and the record does not say it was. The same session ran T2 to T6 first, so this "new chat" remembered T5 |

Six of six pass, in simulation. The run note lists nineteen gaps. The ones that matter: no fixed
layout for "Next week starts with", nothing says to reissue it after a "Remember", and nothing says
which parts a replan shows beyond the headline and what moved.

## The rubric

"AI cannot close" marks a limit no AI session can remove: no person has used it, no real chat app
has fetched the link (it resolves only after merge), Level 2 has not run on a real platform, and no
calendar app has imported a file. Everything else is the builder's to fix.

| Criterion | Target | Round 9 | Round 10 | Evidence |
| --- | --- | --- | --- | --- |
| Level 1: immediate value | 95 | 93 | 93 | Held. Round 9's main teacher faults are fixed: the headline now shows how much of the free time is outside school, "This rests on" splits after school from evenings, nothing is planned after parents' evening, the wait times sit in a colleague's day, and on the second text the training ends before the hand-back. Second-text run 1 is the best teacher week yet. The HR touches round 9 missed are back. Against that, three things got worse: second-text run 3 slips five mock scripts it had time to mark (round 9 kept every must on time in all three runs); the HR phone view no longer ties blocks to their days, in both texts; and every second-text laptop view cuts half-hour names. The spread on one text widened: 4.5 to 7 h over, against 3 to 4.5 h in round 9. Builder can fix all of these. AI cannot close: a person's reaction |
| Level 1: zero configuration | 100 | 83 | 83 | Unchanged. One message, no install. The evening ambiguity all three round 9 runs flagged is gone, but new ones appeared in every teacher note: "until it fits" never settles when counting more time raises the spare; "no more spare before a due point than the 15% needs" was read two ways; whether doubtful time may be counted only to hold spare. `INSTANT.md` grew to 1,422 words. No chat app has fetched the raw link. AI cannot close the fetch |
| Level 2: practical business value | 90 | 90 | 90 | Held at target. T2 is again the fewest moves possible with every sum right, and T6's round 9 slip is fixed. The tie rule still shows a 1 h estimate as 1.5 h every week. AI cannot close: a real Project |
| Level 2: personal assistant usability | 90 | 80 | 81 | Up one. Three of round 9's named gaps are closed in the text and shown in the runs: the standing instructions list the plan in the skill's order, "anything new?" is skipped when the person has just said (T8), and a block in progress, a held slot and the spare after a replan are now written down (T2). Held below target because the carry-over block has no fixed layout and is not reissued after "Remember", the tie rule is unchanged, and today's T8 ran in the same session as T2 to T6, so the new-chat behaviour is less well shown than on 8 December. Every platform is "simulated" or "not tested". AI cannot close |
| Level 3: engineering utility | 90 | 92 | 91 | Down one, on new evidence, not a change. Both function checks today built a plan from a reply's own free time that marks every script, keeps the full spare and passes `--strict`, while the reply slips a dated must and also passes with exit 0. The rule meant to catch this compares the spare before the due point with the whole week's minimum, so spare spread across days hides the slip. The checker cannot yet tell a needless slip from a forced one. 50 tests pass; all eight of today's replies transcribe into the format |
| Level 3: integration flexibility | 90 | 89 | 89 | Unchanged. `--sequence` is still kept by hand. No calendar app has imported a file. Builder can fix the first. AI cannot close the import |
| Differentiation between levels | 95 | 90 | 90 | Unchanged. A drawn, honest week from one message; a weekly capability whose nine scripts have passed in simulation; a format, checker and export a program can hold to the room, the musts' order and a time zone. The checker gap above sits where Level 3 should most clearly add to Level 1, and Level 2 never runs it, by design. The levels' value is still shown only by AI sessions |
| Consistency with the tool's purpose | 95 | 92 | 93 | Up one. The evening rule is one rule, the periods rule says where breaks and lunch go, `SKILL.md` now says "late-day pick-up" like `INSTANT.md`, the output contract in `AGENTS.md` includes the doubtful hours, and the standing instructions match the skill's order. Left: counting doubtful time only to hold spare (runs 1 and 2 count Friday evening, run 2 plans nothing in it) sits against "cramming everything in is failure"; "full column width" and "due marks beside a block" pull against each other (two notes say so); the README picture and example are still the 30 November bakery run; the README status and `site.json` stop at 9 December. Builder can fix all of these |

## Does each level deliver distinct, demonstrable value?

**Level 1: yes.** One message tells a teacher what they half know, in numbers they can act on: of
18 hours free, 14.5 are after school and in the evenings; even so, the week is 4.5 to 5.5 hours over,
and these six things go, each with a message. Two of three second-text runs keep every dated must,
all 32 scripts included, and let only an inferred must slip. It gives the HR manager a week that
fits, the one real risk with its latest time inside the colleague's day, and the errands in work
time named. It is not yet steady: one run in three still makes a needless slip.

**Level 2: yes, in simulation.** All nine scripts have now passed in simulation, six of them again
today. The replan moves the least and keeps the deadline a day early; the review proposes one change
from the person's numbers and waits; a set-up change flows into next week; a pasted carry-over is
planned in a new chat without asking again. The set-up living in a real Project or Gem is still
only described.

**Level 3: yes.** A format with a schema, a checker that guards the arithmetic, the musts' order,
the room left empty and every mistyped key, a replan, and an export that lands at the right hour in
any time zone. Today's evidence shows one more thing it should guard and does not.

## Quality verdict on today's Level 1 results

I judge quality apart from function: all eight runs pass function, with exit 0 under `--strict`,
every item kept and none invented. The question is whether a person would be glad of them.

**The teacher week, second text, is honest triage a teacher would recognise.** The first line now
says it plainly: "23.5 h of work in 18 h of free time (14.5 h of it outside your hours, assumed)."
A teacher sees at once that school gives them 3 h 20 and the rest is their own time, and runs 2 and
3 give the week without the evenings too (12.5 h and 19.5 h over). Every run keeps Wednesday
evening free after a three-hour parents' evening and the time with the child before 19:00. Every
run ends the training at 10:45, so the teacher is back for the hand-back. The wait line reads like
advice a colleague would give: "the latest that still works is 16:30 Tuesday, before you leave
after the department meeting." Run 1 is the best teacher week this tool has made: every dated must
on time, all 32 scripts marked by Wednesday 16:00, the one slip an inferred must (the emails) with a
holding line ready, every sum right, and a clean laptop calendar.

**What a teacher would still push back on.** First, run 3: "Monday to Wednesday has no room left",
so five scripts go back late, while 45 minutes of spare sit on Monday and 15 minutes on Tuesday,
exactly the hour that slips. The function check built the better plan. A teacher would hand back 27
of 32 scripts for no reason. Second, runs 1 and 2 count Friday evening, 19:00 to 21:00, as free
time; run 2 puts nothing in it but spare. That takes 2 hours off "over" for time the teacher will
not work, and it is most of why the three runs say 4.5, 5.5 and 7 h over. Third, "Must do this week"
lists the agenda, the parents' evening prep and the cover work in all three runs; the 5.5 hours of
mock marking, the biggest thing in the week, sits in "and 6 more musts". Fourth, run 1's "if the
printouts come later, 10.5 h has to give" overstates: the freed slot would take the emails, so 9 h
still gives. Fifth, on the laptop every run cuts some half-hour names, run 3 most ("Yr 10",
"Nurser", "Post"), because it narrows every block to leave a gutter for due marks. The phone views
are good: each day its own section, names whole.

**The HR week is one a person would keep, and the touches round 9 missed are back.** Both texts
name the errands placed in work time and what moving them frees, flag the drive to the party, and
leave minutes to send the pack. The second text no longer calls the policy draft a must. The
arithmetic is right to the minute on both. But on a phone, in both texts, the five day headings come
first and then every block of the week in one list, so a person cannot tell which day "8:30-9:30
Admin" is on. Round 9 found every phone view stacked well; this is a regression. And for the second
day running, "The estimate that matters most" says the pack misses its deadline beyond about 3 hours
more, when the reply's own moves give about 5.

**First text against second text.** The second text is better on what a person would notice most in
the teacher week: the off-site reading is right in all three runs (wrong in two of three on the first
text), two of three keep every dated must (one of three on the first, and that one had fewer musts),
every verdict adds up (one did not), the bell times agree, and no page overflows or shows stray
bands. It is worse on laptop names: one cut name in four calendars on the first text, cuts on all
four on the second. The words on that point did not change between the texts, so I read that as run
noise from a rule that conflicts with itself. Both texts share the HR phone fault, the needless
slip in one run, one wrong figure, and the checker that passes them all. The second text is the one
to keep, once run 3's fault is fixed and it is trimmed.

**Read as a person reads them:** the teacher week is now worth acting on in two runs of three, and
the HR week is worth keeping on a laptop. The next gains are steadiness on which musts slip and a
phone view that never loses the day.

## What changed since round 9

| Round 9 fix | Done? | What I found |
| --- | --- | --- |
| 1. Separate likely time from doubtful time in the teacher's week | Mostly | The evening rule is one rule and no run flags it. The headline shows the doubtful hours in all six teacher runs, and "This rests on" splits after school from evenings. Nothing after parents' evening; wait times in working hours in all eight runs; the periods rule says where breaks and lunch go. The teacher week ran three times on each of two texts. Left: run 3's needless slip, counting doubtful time only to hold spare, and one consequence figure step 8 did not catch |
| 2. Readable names on a laptop calendar | Not done; worse | The rule now says a half-hour block drops "assumed" and takes the full width, but every second-text laptop view cuts names. HR's round 9 laptop faults are gone, but its phone view broke |
| 3. Level 2 rough edges and the run note's gaps | Mostly | The standing instructions' order, "anything new?" after being told, a block in progress, a held slot and the spare after a replan are all in the text and shown. The tie rule is unchanged |
| 4. A person, real platforms, the real link | Not done | AI cannot close |
| 5. Keep the HR touches that went missing | Done | Errands in work time with what moving them frees, travel to the party, minutes to send: all in both HR runs |
| 6. Records | Partly | `SKILL.md`'s wording now matches `INSTANT.md`. `site.json` is current to round 9, not today. The README picture and example are still the 30 November bakery run; the status line ends at 9 December. `--sequence` is still by hand |

## Remaining fixes, most important first

1. **Make the musts fallback choose the same way every run, and let the checker see it.** Say what
   "fits" means in step 6 (the musts plus the 15% spare) so counting stops. Say that when a dated must
   would slip, the spare moves to after its due point first, and only the 15% across the week is
   kept. Say never to count doubtful time only to hold spare. In the checker, under `--strict`, fail
   a plan where a dated must slips and the week's minimum spare could still be kept after its due
   point. Have step 8 recheck "if this happens" figures with the plan's own moves (run 1's 10.5 h,
   HR's 3 h). Consider listing the biggest must in "Must do this week" when the three earliest leave
   it out. Re-run the teacher week three times to confirm. Builder can fix.
2. **A calendar that never loses the day or the name.** The HR phone view failed on both texts even
   with the new stacking rule: say how, for example one element per day holding its heading and its
   blocks. Settle "full column width" against "due marks beside a block": put due marks in the day
   heading or a thin rail, never a gutter that narrows the blocks. Re-run the HR week. Builder can fix.
3. **Trim `INSTANT.md` back under 1,400 words** without losing a rule, then commit the second text
   with its runs. Builder can fix.
4. **Level 2's last rough edges.** Round so that "a quarter longer" never turns a 1 h estimate into
   1.5 h (the third round asking). Give "Next week starts with" a fixed layout like the set-up's, and
   reissue it after a "Remember". Say in one place which parts a replan shows. Run T8 in a session
   that has not seen T2 to T6, and record whether its set-up has the Wednesday change. Builder can fix.
5. **A person, real platforms, the real link.** A person runs T1 to T9 in a Claude or ChatGPT
   Project; Level 1 via the raw link once merged, read by a person who says whether they would use
   the week; `week.ics` and an update, with and without `--tz`, imported into one calendar app.
   These hold the lowest scores. AI cannot close.
6. **Records.** Update `site.json`'s evidence for all three levels and the README status to today and
   this round. Say in each run folder's README when the environment loaded the project's
   `AGENTS.md`, or run from a place where it does not. Consider a recorded run on the current text
   for the README picture and example. Automate `--sequence` from `--previous` if it is cheap.
   Builder can fix.

## Overall

**89 out of 100** (round 1: 73, round 2: 78, round 3: 83, round 4: 85, round 5: 86, round 6: 86,
round 7: 87, round 8: 88, round 9: 89).

| Criterion | Target | Round 1 | Round 2 | Round 3 | Round 4 | Round 5 | Round 6 | Round 7 | Round 8 | Round 9 | Round 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Level 1: immediate value | 95 | 70 | 81 | 86 | 89 | 90 | 90 | 92 | 92 | 93 | 93 |
| Level 1: zero configuration | 100 | 75 | 80 | 83 | 83 | 83 | 83 | 83 | 83 | 83 | 83 |
| Level 2: practical business value | 90 | 78 | 77 | 82 | 85 | 86 | 86 | 88 | 89 | 90 | 90 |
| Level 2: personal assistant usability | 90 | 66 | 66 | 72 | 73 | 75 | 76 | 77 | 79 | 80 | 81 |
| Level 3: engineering utility | 90 | 80 | 86 | 88 | 89 | 89 | 90 | 90 | 91 | 92 | 91 |
| Level 3: integration flexibility | 90 | 76 | 79 | 85 | 85 | 85 | 85 | 85 | 88 | 89 | 89 |
| Differentiation between levels | 95 | 84 | 85 | 88 | 90 | 90 | 90 | 90 | 90 | 90 | 90 |
| Consistency with the tool's purpose | 95 | 72 | 75 | 79 | 86 | 88 | 89 | 90 | 91 | 92 | 93 |
| Overall | | 73 | 78 | 83 | 85 | 86 | 86 | 87 | 88 | 89 | 89 |

One criterion is more than 10 points below target: Level 1 zero configuration (17), held mainly by
a real chat app fetching the link, which no AI session can close. Level 2 personal assistant
usability is 9 below. Level 2 practical business value and Level 3 engineering utility meet their
targets.

The builder did most of what round 9 put first. The teacher's headline now separates the hours
school gives from the hours the evenings would have to give, the waits and the evenings read the way
a teacher lives, and the HR touches are back. Two of three teacher runs on the second text are the
best this tool has made. But one run still slips a dated must it could keep, the checker cannot see
it, the HR phone view broke, and laptop names got worse. The gains and the losses about balance, so
the overall holds at 89. The largest gaps are still the ones no AI session can close: a person, a
real chat app fetching the link after merge, and Level 2 in a real assistant.
