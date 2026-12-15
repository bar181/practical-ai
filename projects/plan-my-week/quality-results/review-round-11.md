Review round 11, 11 December 2026, by a Claude reviewer agent that did not build the tool.

# Quality review, round 11: Plan my week

The standard is `projects/agentic-process/base/LEVELS.md`. I read round 10's review and its remaining
fixes, then today's uncommitted changes with `git diff HEAD -- projects/plan-my-week/base
projects/plan-my-week/skills`: `INSTANT.md`, `ASSISTANT.md`, `SKILL.md`, `plan-format.md`,
`check_plan.py` and `test_scripts.py`. I read the README, `_build/site.json`, `ASSISTANT.md`, the
skill, the guides and `level-2-tests.md`.

For Level 1 I read the teacher run folder (the message, all four replies and notes, and its README)
and the HR run folder, and the function check in full with its `--strict` outputs. I redid every
day's free, planned and spare figure in teacher runs 2 and 4, each "Does not fit" total, the mock
marking's minutes in both, and the HR week's daily figures, totals and task hours. My sums agree
with the function check on every figure I redid. I cut all ten captures into slices and viewed the
laptop captures of runs 1, 3 and 4 and HR, and the phone captures of run 4 and HR. For Level 2 I
read T4, T5, T8, T8's set-up, both notes and the README, and redid T4's and T8's arithmetic. For
Level 3 I ran `test_scripts.py` (51 tests, OK) and `check_plan.py --strict` on all five plans the
function check transcribed (exit 1 on teacher run 1, exit 0 on the other four), on the 10b
`teacher-3-plan.json` (now exit 1, "usable spare comes before it is due") and on the 10b
`alt-teacher-3-plan.json` (exit 0). I also ran yesterday's checker and today's on all 125 JSON files
in the project and compared exit codes, and wrote one break plan for the new rule (below).
`check_project.py projects/plan-my-week` says "layout ok". I wrote only this file. A person has the
last word.

## The builder's five claims

| Claim | Verdict | What I found |
| --- | --- | --- |
| 1. `INSTANT.md` and `SKILL.md`: musts by due point, the person's own first at the same point; count doubtful time until the musts and the spare both fit ("never only to hold spare" removed after run 1); while a must would slip its spare goes after its due point; what slips is the must due last, inferred first; "if this happens" figures use the plan's own moves; "Must do this week" adds the biggest must | In the text; most of it shows | All four teacher runs mark all 32 scripts by Thursday period 3. The one must that slips (run 3, 40 minutes of emails) is forced and falls on the latest, inferred must. All four list the mock marking under "Must do this week". Run 1 shows why the sentence went: it read it as a reason not to count Friday evening and kept 1 h 20 of spare against a 2 h 30 minimum (exit 1). Two "if" figures are still wrong in run 1 (25 minutes of slack is 15; 20 minutes for the prep is 30) and one in HR (1 h 10 short is 1 h). Only run 4 used the final text |
| 2. Calendar: each day one element with its heading and blocks; blocks full width; due times in the day heading | Works, with one new fault | Every phone view, HR included, stacks each day with its own blocks. No half-hour name is cut on any laptop view. But due headings of uneven height push columns off one time scale: in run 3 Tuesday's 19:00 sits level with Monday's 19:30, and in run 1 Friday is about 18 minutes below its own time ruler. I saw both in the captures |
| 3. `INSTANT.md` trimmed to 1,389 words | Done | `wc -w` gives 1,389. No rule I could find was lost. Two lines in steps 6 and 7 now run past the wrap width; harmless in a chat, untidy in the file |
| 4. Level 2: a fixed layout for "Next week starts with", given again after "Remember"; T8 in its own fresh session with the updated set-up | Done | T4 writes the block exactly in the skill's layout. T5 gives it again with the Wednesday change in its last line. T8 ran in a separate session, and `T8-setup.txt` records that the saved set-up holds the Wednesday change. T8 even saw that the block's "set-up changes" line was now stale and said nothing needed pasting |
| 5. Level 3: `--strict` fails "spare in the wrong place", with a test (51 tests); the tie rule left to the owner | Done, with one false positive | 51 tests pass. The rule fails the 10b run 3 plan and passes its alternative, as claimed, and fires on none of today's five. It also changes five earlier results from exit 0 to exit 1: the 10b run 3 plan and four more (3 December teacher, 8 December teacher, 10 December teacher runs 2 and 3). Two of those had alternative plans on 10 December that pass, so they look like true catches; the records do not mention any of the five beyond 10b. I built a plan where the rule fails a slip that is forced (below) |

## Level 2, T4, T5 and T8 against "Pass when"

| Test | Verdict | Evidence |
| --- | --- | --- |
| T4 Friday review | Pass | Planned 24.5 h, done 12.5 h, carried over 12 h; I get the same, and the six carried tasks add to 12 h. One change from the person's numbers (6 h against 4 h is half as long again), for reports only, a sample of one, offered with "Shall I add it?", not saved. No praise or blame. It asks for the hours left on the proposal revisions rather than guess silently. It ends with the "Next week starts with" block in the fixed layout, "Agreed changes: none" rightly. The tie rule still shows the safety policy's 1 h as 1.5 h |
| T5 Remember | Pass | The whole set-up in one block, dated from 16 December. It says plainly it cannot save and where to paste. It flags the 15:00 client call, moves nothing and offers a draft. New today: it gives "Next week starts with" again, with the Wednesday change in its last line and the unagreed reports change left out. Small: it says Wednesday has 6 h free because it counts the call as fixed time; the 6 h is right, but it comes from the shorter day, as the call now falls outside it |
| T8 Carry-over in a new chat | Pass, on a stronger record | A separate session, with the set-up that holds the Wednesday change. It plans from the pasted block, does not add the quarter again, adds the new 2 h task as 2.5 h, and asks nothing. My sums agree: free 6.5, 7.5, 6, 7.5, 4 (31.5 h); planned 2.5, 4.5, 2.5, 2.5, 2.5 (14.5 h); spare 17 h; 15% of 31.5 h rounds up to 5 h. Work 12 + 2.5 = 14.5 h. "Even at twice that, 8 h, the week still fits": 17 less 4 is 13 h, above 5. It noticed the stale set-up line and said nothing needed pasting |

All three pass, in simulation. With T2, T3 and T6 from 10 December, every script has now passed on a
recent skill, and T8 is better shown than at any time since 8 December.

## The rubric

"AI cannot close" marks a limit no AI session can remove: no person has used it, no real chat app
has fetched the link (it resolves only after merge), Level 2 has not run on a real platform, and no
calendar app has imported a file. Everything else is the builder's to fix, except the tie rule,
which the builder has now named as the owner's decision.

| Criterion | Target | Round 10 | Round 11 | Evidence |
| --- | --- | --- | --- | --- |
| Level 1: immediate value | 95 | 93 | 94 | Up one. Round 10's two worst faults are gone: no run slips a dated must it could keep (all 32 scripts on time in four of four, against two of three), and the HR phone view keeps each day with its blocks. No laptop name is cut. The mock marking now leads "Must do this week". Held below target because the runs still disagree on what is a must (Year 11 planning, Mum's "!!" card and the emails each flip, so run 4 moves the card to next week), "over" still spans 4 to 7 h on one message, three runs keep school-time spare while the teacher works till 21:00, uneven due headings break the laptop time scale, three small figures are wrong, and only one teacher run used the final text. Builder can fix all of these. AI cannot close: a person's reaction |
| Level 1: zero configuration | 100 | 83 | 84 | Up one. One message, no install. `INSTANT.md` is under 1,400 words again, and the ambiguity three round 10 notes flagged ("until it fits", "only to hold spare") is settled in the final text: run 4's note says it stopped "because musts plus 15% spare fitted". New or left in the notes: whether "!!" counts as "they said so", the due point of a must with a day but no time, how S is rounded, and blocks of 65 or 70 minutes. No chat app has fetched the raw link. AI cannot close the fetch |
| Level 2: practical business value | 90 | 90 | 90 | Held at target. T4 and T8 do the weekly job cleanly, with every sum right, and T5 keeps the carry-over current. The tie rule still shows a 1 h estimate as 1.5 h, now named as a decision for the owner. AI cannot close: a real Project |
| Level 2: personal assistant usability | 90 | 81 | 84 | Up three. Three of round 10's four named gaps are closed and shown: the carry-over block has a fixed layout, it is given again after "Remember", and T8 ran in its own session with the set-up recorded. The fourth, the tie rule, is now the owner's call. What holds it below target is that every platform is "simulated" or "not tested". AI cannot close |
| Level 3: engineering utility | 90 | 91 | 92 | Up one. Round 10's checker gap is closed with a test, and the rule catches the 10b fault and four earlier ones nobody had caught. Held from more by two things: the five changed results are not recorded, and the rule assumes the work it moves frees usable spare. My break plan, a must that slips while the week keeps exactly its minimum spare and the later work sits in 20-minute slots between short meetings, fails `--strict`; the swap the message asks for then fails the minimum-spare rule, so the slip was forced. The case is contrived, but the message promises "the week keeps the same spare" without checking it |
| Level 3: integration flexibility | 90 | 89 | 89 | Unchanged. `--sequence` is still kept by hand. No calendar app has imported a file. Builder can fix the first. AI cannot close the import |
| Differentiation between levels | 95 | 90 | 91 | Up one. The gap round 10 named sits where it should: a program can now tell a needless slip from a forced one, which Level 1 can only be told to avoid. Today's runs show the split well: a chat gives the week, a fresh assistant chat carries it on from a pasted block, a script finds faults in earlier weeks no reader caught. The levels' value is still shown only by AI sessions |
| Consistency with the tool's purpose | 95 | 93 | 93 | Held. `INSTANT.md` and `SKILL.md` now say the same thing about musts, the spare and the "if" figures. Against that: three runs count evening time to hold spare and then keep the spare in school time while the evening holds work, which sits against "cramming everything in is failure"; run 1's verdict says "1.5 h kept spare" below the minimum; and the records lag. The README status, `site.json` evidence, `quality-results/README.md` and `paper.md` stop at 10 December; `guides/3-engineers.md` still says 50 tests; the README picture is the 30 November bakery run. Builder can fix all of these |

## Does each level deliver distinct, demonstrable value?

**Level 1: yes.** One message tells a teacher what they half know, in numbers they can act on: of 16
free hours, 12.5 are after school and in the evenings; even so, the week is 6 hours over, and these
seven things go, each with a message. For the first time every run marks all 32 scripts in time and
keeps every dated must. It gives the HR manager a week that fits, the one real risk named with its
latest time inside the colleague's day, the errands in work time named, and now a phone view a
person can follow. It is steadier on the deadlines and still unsteady on which undated items count.

**Level 2: yes, in simulation.** The Friday review, the "Remember" and a new chat now hand the week
on in a fixed block, and the new chat plans from it without asking again, in a session that never
saw the earlier turns. The set-up living in a real Project or Gem is still only described.

**Level 3: yes.** A format with a schema, a checker that guards the arithmetic, the musts' order,
where the spare sits, and every mistyped key, a replan, and an export that lands at the right hour
in any time zone. Today it found faults in five recorded plans that four earlier reviews passed.

## Quality verdict on today's Level 1 results

I judge quality apart from function. Four of five runs pass `--strict` with exit 0; run 1 fails on
the spare. Every run keeps every item and invents none. The question is whether a person would be
glad of them.

**The teacher week is now one a teacher could hand back scripts by.** All four runs end the
training at 10:45, keep Wednesday evening free after parents' evening, leave 17:45 to 19:00 for the
child, and finish the marking by Tuesday evening or Wednesday 16:00. The wait line is advice a
colleague would give ("16:30 Tuesday is the latest ... after that, no hour is left before parents'
evening"), and two runs give the nudge to send. Run 4, the only run on the final text, is clean: every
sum right, every dated must on time, the biggest must named first, a holding reply for the emails,
and a calendar that reads at both widths. Runs 2 and 4 are nearly the same plan, which is the
steadiness round 10 asked for.

**What a teacher would still push back on.** First, the runs disagree on what matters to them. Mum's
card, written "!!", is planned in runs 1 and 3, folded into the parcel trip in run 2, and moved to
next week in run 4 "unless her birthday is sooner". Year 11 planning, needed on Monday, is a must in
three runs and cut "to Monday's lesson" with no time for it in run 2. The same person would get
different weeks. Second, runs 2, 3 and 4 keep Thursday period 5 or Thursday and Friday afternoons
spare while planning work from 19:00 to 21:00 that night. The text counts the evening only because the
musts and the spare need it; the natural reading is that the spare should be the evening, so the
teacher has a chance of not working it. Swapping would give the teacher back 55 to 70 minutes of an
evening with the same spare. Third, run 1 keeps every must but says "With 1.5 h kept spare" for 1 h
20, only 45 minutes of it usable, while its notes admit the shortfall; the final text should stop
that, but only one run shows it does. Fourth, three small figures are still wrong despite step 8's
new words. Fifth, on the laptop a due heading of two or three lines pushes a column down, so in run
3 a teacher reading across sees Tuesday's evening half an hour lower than Monday's.

**The HR week is one a person would keep, on any screen.** Every sum is right to the minute. The
errands in work time are named with when; the drive to the party and the late Friday start are
flagged; the hearing pack's risk is put plainly, with the time this plan needs the notes ("Tuesday
12:30") and the very latest ("Tuesday 16:30"). The phone view now shows each day as its own card
with its blocks, which fixes round 10's worst HR fault. Left: "1 h 10 min short" if the notes come
Wednesday at 9:00 (1 h unless ten minutes are kept to send), and the spare given as 7.5 h in the
verdict and 7 h 20 in the table and notes.

**Read as a person reads them:** the teacher week is worth acting on in all four runs, and the HR
week on both screens. The next gains are runs that agree on what is a must, spare that sits in the
hours the person would rather not work, and columns that stay on one time scale.

## What changed since round 10

| Round 10 fix | Done? | What I found |
| --- | --- | --- |
| 1. Musts fallback the same every run, and a checker that sees it | Mostly | "Fits" is defined as the musts plus the spare, counting stops there, the spare moves after a slipping must's due point, and what slips is the latest, inferred must. No needless slip in four runs. The checker now fails the 10b fault. "If" figures still wrong in run 1 and HR. The final text ran once, not three times |
| 2. A calendar that never loses the day or the name | Done, with a new fault | Every phone view stacks by day; no name is cut. Due headings of uneven height now break the shared time scale on two laptop views |
| 3. Trim `INSTANT.md` under 1,400 words, then commit with its runs | Trimmed; not committed | 1,389 words. Today's text and runs are still uncommitted |
| 4. Level 2's last rough edges | Mostly | Fixed layout, given again after "Remember", T8 in its own session with the set-up recorded. The tie rule is named as the owner's decision |
| 5. A person, real platforms, the real link | Not done | AI cannot close |
| 6. Records | Partly | Each run folder's README now says whether the project's `AGENTS.md` was in context, and the runs were made outside the repository so it was not. `site.json`, the README status, the evidence page, the paper and `guides/3-engineers.md` are not yet updated for today. `--sequence` is still by hand |

## Remaining fixes, most important first

1. **Make the runs agree on what is a must, and put the spare in the person's own time.** Say in
   step 4 that emphasis the person gave ("!!", "must", "need") counts as "they said so", and that
   work needed before next week starts (Monday's lessons) is due this week. Say in step 6 that when
   doubtful time is counted, the spare goes in the doubtful time first, so free time inside their
   hours holds work. Then run the final text on the teacher week three times and the HR week once
   (today only teacher run 4 used it), and check that "over" narrows from 4 to 7 h. Builder can fix.
2. **Keep every laptop column on one time scale.** Give every day heading the same height (reserve
   the lines the tallest needs, or one line with the due times shortened), and say so in the
   calendar paragraph. Re-check runs 1 and 3's pattern in the next captures. Builder can fix.
3. **Records.** Commit today's text and runs. Update `site.json` evidence for all three levels, the
   README status, `quality-results/README.md` (its "Not yet checked" list is now partly wrong) and
   `paper.md` to today and this round, and `guides/3-engineers.md` to 51 tests. Re-run the checker
   on every recorded plan, as on 4, 7 and 8 December, and record the five results that changed: the
   10b run 3 plan, and the 3 December, 8 December and 10 December runs 2 and 3 teacher plans. Say on
   the evidence page, as the HR folder's README does, that the HR run used the text of teacher runs
   1 to 3, not the final one. Consider a recorded run on the current text for the README picture
   and example. Builder can fix.
4. **Make the new checker rule prove its swap.** Count as "after" only time that would join a gap of
   half an hour or more once freed, or simulate the swap and check the usable spare. My break plan:
   working hours 9:00 to 11:00; a 6 h must due Wednesday planned Monday, Tuesday and Wednesday
   9:00 to 10:00, 1 h not fitting; Wednesday 10:00 to 11:00 spare; Thursday meetings 9:20-9:30,
   9:50-10:00, 10:20-10:30 and 10:50-11:00 with four 20-minute blocks of other work between; Friday
   9:00-9:30 spare and 9:30-11:00 fixed. The usable spare is exactly the 1.5 h minimum, so the slip
   is forced, yet `--strict` fails it, and the fix it asks for fails the minimum. Add it as a test.
   Automate `--sequence` from `--previous` if it is cheap. Builder can fix.
5. **The small figures.** Step 8 now names "if this happens" figures, yet run 1 and HR each got one
   wrong. Consider one worked line in step 8 (count the minutes the plan's own moves free), and one
   rule for S: the verdict's rounded S with the exact spare beside it once ("3 h kept spare, 2 h 50
   exact"), so a person never sees two figures for one thing. Builder can fix.
6. **The tie rule.** Whether "a quarter longer" turns a 1 h estimate into 1.5 h is now named as the
   owner's decision. A person decides; record the answer in the skill either way.
7. **A person, real platforms, the real link.** A person runs T1 to T9 in a Claude or ChatGPT
   Project; Level 1 via the raw link once merged, read by a person who says whether they would use
   the week; `week.ics` and an update, with and without `--tz`, imported into one calendar app.
   These hold the lowest scores. AI cannot close.

## Overall

**90 out of 100** (round 1: 73, round 2: 78, round 3: 83, round 4: 85, round 5: 86, round 6: 86,
round 7: 87, round 8: 88, round 9: 89, round 10: 89).

| Criterion | Target | Round 1 | Round 2 | Round 3 | Round 4 | Round 5 | Round 6 | Round 7 | Round 8 | Round 9 | Round 10 | Round 11 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Level 1: immediate value | 95 | 70 | 81 | 86 | 89 | 90 | 90 | 92 | 92 | 93 | 93 | 94 |
| Level 1: zero configuration | 100 | 75 | 80 | 83 | 83 | 83 | 83 | 83 | 83 | 83 | 83 | 84 |
| Level 2: practical business value | 90 | 78 | 77 | 82 | 85 | 86 | 86 | 88 | 89 | 90 | 90 | 90 |
| Level 2: personal assistant usability | 90 | 66 | 66 | 72 | 73 | 75 | 76 | 77 | 79 | 80 | 81 | 84 |
| Level 3: engineering utility | 90 | 80 | 86 | 88 | 89 | 89 | 90 | 90 | 91 | 92 | 91 | 92 |
| Level 3: integration flexibility | 90 | 76 | 79 | 85 | 85 | 85 | 85 | 85 | 88 | 89 | 89 | 89 |
| Differentiation between levels | 95 | 84 | 85 | 88 | 90 | 90 | 90 | 90 | 90 | 90 | 90 | 91 |
| Consistency with the tool's purpose | 95 | 72 | 75 | 79 | 86 | 88 | 89 | 90 | 91 | 92 | 93 | 93 |
| Overall | | 73 | 78 | 83 | 85 | 86 | 86 | 87 | 88 | 89 | 89 | 90 |

One criterion is more than 10 points below target: Level 1 zero configuration (16), held mainly by
a real chat app fetching the link, which no AI session can close. Level 2 personal assistant
usability is 6 below, held by platforms no AI session can test. Level 2 practical business value and
Level 3 engineering utility meet their targets; Level 3 integration flexibility is 1 below.

The builder did what round 10 put first and second. No teacher run slips a dated must it could
keep, the checker can now see that fault and found it in four earlier plans, the HR phone view keeps
its days, and no laptop name is cut. Level 2's carry-over now has a fixed shape and survives a new
chat. What is left is steadiness on undated musts and where the spare sits, one calendar fault the
fix brought in, a checker rule that needs to prove its own swap, and records a day behind. The
largest gaps are still the ones no AI session can close: a person, a real chat app fetching the link
after merge, and Level 2 in a real assistant.
