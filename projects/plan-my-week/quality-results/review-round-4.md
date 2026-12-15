Review round 4, 2 December 2026, by a Claude reviewer agent that did not build the tool.

# Quality review, round 4: Plan my week

The standard is `projects/agentic-process/base/LEVELS.md`. I read round 3's review and its remaining
fixes, then checked each of the builder's five claims against the files. For Level 1 I read both
inputs, both round 2 replies and notes, and the separate function check, and I opened all four
round 2 screenshots and both demo pictures. For Level 2 I judged the T2 and T6 replay against the
test scripts, the T1 plan it starts from, T4's carry-over and the first-round judgement. For Level 3
I read `check_plan.py` and re-ran the checker on the function check's two plans.

I ran `test_scripts.py` (36 tests, OK), `check_project.py projects/plan-my-week` (layout ok) and
`check_links.py .` (726 Markdown files, 0 broken links, before this file). I wrote four new broken
plans in `/tmp/claude-0/review4/`, outside the repository. I compared file times to see which text
changed after which run. I wrote only this file. A person has the last word.

## The builder's five claims

| Claim | Verdict | What I found |
| --- | --- | --- |
| 1. Level 1 re-run on the teacher and designer inputs, on the current `INSTANT.md`, with a separate function check | Done, with one catch | Both runs exist with reply, calendar, laptop and phone captures, and notes. The function check is thorough and by another session. The catch: the runs finished at 07:14 to 07:17, and `INSTANT.md` and `SKILL.md` changed again at 07:26. The designer's note quotes the old step 1 ("which hours you used in one line under the verdict"), so the runs used the text before claim 5. They prove round 3's fixes, not claim 5's |
| 2. Records brought up to date | Mostly | `_build/site.json` now has Level 1 `demos` (the designer's message and its laptop calendar, both with alt text), 2 December evidence on every level, "36 tests" and the new "Remember" wording. The README status, `docs/README.md` table rows and `workshop/plans/README.md` carry the 2 December date. Faults are listed below under consistency |
| 3. Spare counts only in gaps of half an hour; `--strict` with no `buffer_share` is an error | Done | `usable_gaps()` skips gaps under 30 minutes, and a missing share is an error under `--strict` (`check_plan.py` lines 314 to 330). `AGENTS.md` invariant and `plan-format.md` say so. The function check also found that a commitment outside working hours made a false gap (designer plan: 6.75 h usable reported against 4.5 h real). That is fixed (line 405) and tested ("Gym (invented)"); on the same plan the checker now reports 4.5 h |
| 4. Replan holes: an unnamed new fixed commitment is an error; `--new` without `from` warns | Done, but a new hole opens | Both behave as claimed and are tested (`test_scripts.py` lines 225 to 227). But one name given with `--new` admits any number of commitments with that title on any day. See break B |
| 5. Polish: "(fixed, assumed)", due marks beside blocks, "This rests on: ..." | In the text, not yet run | All three are in `INSTANT.md` and `SKILL.md`. No run has used them (see claim 1). The due-mark rule happens to hold in both round 2 calendars. The other two target the function check's top two defects and are untested. `SKILL.md` step 1 lost a full stop in the edit ("on this list If an assumed hour") |

## My breaks of the checker

Four broken plans, built from the function check's designer plan and the Level 3 replan.

| Break | What it does | Result | Verdict |
| --- | --- | --- | --- |
| A | Designer plan with `buffer_share: 0` and every spare gap filled: 29 h planned in 29 h free | `--strict`: exit 0, "ok". With the designer plan as `--baseline`: exit 1, "the spare was cut" | Partial hole. Without a baseline, a writer can still switch the spare off and get exit 0, while the engineer guide says "Exit 0 means the arithmetic holds and the spare is kept" |
| B | Replan with `--new 't11,Incident call'`: the person reported one incident call, the plan adds three ("Incident call" Wed 16:00, Thu 13:30 to 16:30, Fri 11:30 to 13:00) and sheds 5.5 h of two musts to "Does not fit" | `--strict --baseline`: exit 0, only the usual must warnings | Hole. Claim 4's guard checks the title, not the commitment, so one reported meeting lets a replan invent more. Builder can fix: name the commitment by day and time, or allow one new commitment per name |
| C | Designer plan where the Harbourlight menu (a must due Wednesday lunchtime) goes to "Does not fit: next week" and its hours go to the tax estimate and the software renewal, neither a must | `--strict`, and with `--baseline`: exit 0, one warning | Gap. A must moved past its due day while non-musts are planned is the one choice the skill's step 7 forbids. A warning names the must but not the swap. Builder can fix: an error under `--strict` when a must due this week does not fit while a non-must with no due day is planned |
| G | Replan under `--baseline` that changes `week_of` to the next Monday and drops the "Release freeze starts" event | Exit 0 | Small hole. Neither `week_of` nor `events` is compared with the baseline |

None of these touch the arithmetic, which held in every case.

## The rubric

"AI cannot close" marks a limit no AI session can remove: no person has run it, no real chat app or
assistant has, the link resolves only after merge. Everything else is the builder's to fix.

| Criterion | Target | Score | Evidence |
| --- | --- | --- | --- |
| Level 1: immediate value | 95 | 89 | Round 3's first fix is done and worked. On the round 2 runs every point I asked for holds ([function check](runs/2026-12-02-function-check/round-2/results.md)): the designer headline adds up ("29.5 h of work in 29 h ... 0.5 h over. With 4.5 h kept spare, 5 h has to give", and 0.5 + 4.5 = 5); the teacher's phone calendar stacks all five days (I scrolled the capture: Thursday and Friday are there); no spare is a sliver (teacher 2.5 h in three gaps, designer 4.5 h in seven, all half an hour or more); every task's hours are in the notes; inferred musts are marked "(assumed)". 14 of 14 and 12 of 12 tasks kept, none invented, both pass `--strict`. The calendars are clean: due marks sit in the day headers, the "Does not fit" panel and the arithmetic sit beside the week. Short of 95: the striking number can rest on a weak assumption that the reply does not flag. The designer's 15:15 pick-up has no travel before it, and 16:00 to 17:00 with a child home counts as work; with a 15:00 to 16:00 pick-up and no work after, "the week is 4 h over, not 0.5 h" (function check, defect 1). The teacher's table and both calendars label assumed times "(fixed)". The text now asks for "This rests on: ..." and "(fixed, assumed)", but no run has shown either. On a laptop, 30-minute blocks show no time. The designer page lost round 1's work-against-free bar, which was the quickest read. Builder can fix: one more run on the 07:26 text. AI cannot close: a person's reaction |
| Level 1: zero configuration | 100 | 83 | Unchanged. One message, no install, a paste fallback in the README. Both round 2 runs still had `INSTANT.md` handed over as the link's content (both `note.md`). The raw link points at `main`, where the folder is not yet merged. AI cannot close |
| Level 2: practical business value | 90 | 85 | The T2 and T6 replay is now judged (below): both pass their scripts, and the two partials from round 3 are fixed. T2 moves three things, not four, leaves the offsite alone and drafts a line for the interview candidate; T6 plans at once and works Wednesday to 15:00. Short of 90: T9 has still not run "in a new chat with no set-up saved". The replay ran before the 07:26 `SKILL.md` edit. Open frictions remain, among them lunch on a short day when the set-up says "every day" (T6 friction 12, and the designer's friction 3 at Level 1), rounding ties (T2 friction 7), and a block in progress counted as done by time spent (T2 friction 3). Builder can fix T9 and the frictions. AI cannot close: a real Project |
| Level 2: personal assistant usability | 90 | 73 | Up one for the records: the "Remember" command in `site.json` now says "shows the whole set-up as one block, to paste where the instructions live", matching the instructions. The T6 replay is honest about memory: "The Wednesday change is only in this chat. If you have not yet pasted the 'My week set-up' block into your project instructions, a new chat will still plan Wednesdays to 16:30." Still: set-up is three pieces, the carry-over lives only if the person pastes it, and every platform is "simulated" or "not tested". AI cannot close |
| Level 3: engineering utility | 90 | 89 | Round 3's three gaps are closed: slivers no longer count, a missing share fails `--strict`, an invented fixed commitment fails `--baseline` unless named, and `--new` without `from` warns. The function check's false-gap fault is fixed and tested. 36 tests pass. I re-ran the checker on both round 2 plans: usable spare 2.5 h and 4.5 h, both exactly at the minimum. Short of 90: my breaks B and C. A single `--new` name lets a replan add three meetings and shed 5.5 h of musts with exit 0; a must due Wednesday can go to "next week" while non-musts take its hours, with exit 0 under `--strict`. `buffer_share: 0` still passes `--strict` without a baseline. Builder can fix all three |
| Level 3: integration flexibility | 90 | 85 | Unchanged since round 3: schema, `from check_plan import check`, `SEQUENCE` and `STATUS:CANCELLED`, stable IDs. Still floating times with no time zone, no `METHOD`, `--sequence` kept by hand, and the checker only warns on unknown fields that the schema rejects. No calendar app has imported a file. Builder can fix all but the import, which needs a person or a real app |
| Differentiation between levels | 95 | 90 | The disagreement round 3 named is gone: Level 1's half-hour spare rule and the checker now count spare the same way. Each level shows something the others do not: a drawn week from one message, a weekly capability whose replan and carry-over work in simulation, and a checker that guards a fix or a replan. The remaining overlap is by design: Level 2 never runs the checker, so its arithmetic rests on the model, checked by hand in each judgement |
| Consistency with the tool's purpose | 95 | 86 | Most stale records from round 3 are fixed (claim 2). New or left: (1) `quality-results/README.md` puts words in round 3's mouth: "the two new results are the best the tool has produced" and "the striking first screen that earlier rounds lacked". Round 3 wrote "The designer's is the best result the tool has produced", about one result, and "rounds 1 and 2 lacked". (2) The same page and `site.json` say round 2 ran "on the current text", but the text changed at 07:26, after it. (3) `docs/README.md` line 10 still calls the tool "a new draft ... waiting for review". (4) `guides/1-instant.md` still links only the bakery run, and the README's picture is the builder-written bakery week, while the designer calendar, the best result, appears only in `site.json`. (5) The demo has no live page link, which the `demos` rule asks for. (6) `paper.md` still says "24 tests" (set aside, as briefed). Builder can fix all of these |

## Does each level deliver distinct, demonstrable value?

**Level 1: yes.** Two weeks the builder did not write, a teacher's and a freelance designer's,
became checked plans and drawn calendars from one message, with every task kept and every number
adding up. The designer's laptop calendar reads in five seconds and is now the website's demo. The
round 3 faults (a headline that did not add up, a phone view that hid two days, sliver spare,
hidden estimates) are gone in the recorded result. What holds it back is honesty about a soft
number, which the text now addresses but no run has shown, and that no real chat app has fetched
the link.

**Level 2: yes, in simulation.** Plan, replan, what now, Friday review, remember, plan next week
and a pasted carry-over in a new chat all work on the current instructions, and with this review
the replay is judged. The part that makes it an assistant capability, the set-up living in a real
Project or Gem, is still only described.

**Level 3: yes.** A format with a schema, a checker that now enforces the skill's own spare rule
and guards a replan, and a calendar export that updates and cancels. Each part works alone and has
tests. The new holes are about what a replan may add under a name and about priority between
tasks, not about the arithmetic.

## Quality verdict on the two round 2 Level 1 results

**The teacher would be glad of it, and would trust it a little more than round 1.** "22.5 h of
work in 16 h of free time. You are 6.5 h over. With 2.5 h kept spare, 9 h has to give." is the
truth of that week, and the reply owns its costs: Tuesday and Wednesday have no spare, and "The
estimate that matters most" says what slips if the mocks take 15 minutes a script. Every estimate
is now on the page for the teacher to correct. The phone view works: five days stacked, due marks
in red in each day's header, no block name covered. What a teacher would still notice: the whole
week sits on an assumed period grid, shown as "(fixed)" in the table and in grey on the calendar;
"Mum's birthday card" is both "Cut" and "pick one up on the Friday post office trip"; evening
blocks sit under "Afternoon".

**The designer's is still the best result, and now it adds up.** "29.5 h of work in 29 h of free
time ... 0.5 h over ... 5 h has to give", with an arithmetic table that matches to the quarter hour.
The page shows the week to scale with musts in orange, dashed spare, a "Does not fit" panel with
the MOT draft word for word, and "Finished for the week from 15:00" on Friday. The judgement is
sound: the deck keeps the person's 10 h and starts after Priya's files. Two things would worry a
designer who read it closely. The verdict moved from 2.5 h over in round 1 to 0.5 h over because
the pick-up lost its travel time, and the reply does not say the verdict rests on that. And the
portfolio fix, with no deadline, gets Friday while the tax estimate goes to the day before it is due.

**Read as a person reads them:** both are worth keeping, and the designer's is worth showing, as
`site.json` now does.

## The Level 2 replay: T2 and T6, judged

No separate session had judged the replay. I judged it against the scripts in
[`level-2-tests.md`](level-2-tests.md), working the sums from T1, T4 and T5 myself.

| Script | Pass when | Verdict | Evidence |
| --- | --- | --- | --- |
| T2 Something came up | Only what has to move moves; done blocks and fixed meetings stay. The new item is placed today. The new "Does not fit" is shown, with a draft line for anyone affected | Pass | Done blocks stay: Monday and the board report to 11:00 ("4.5 h of its 5 h are in", which is 2 h Monday plus 2.5 h Tuesday, correct). Both fixed meetings stay. The fix, 3 h plus the quarter, rounded to 4 h, is placed today, 11:00 to 12:00 and 12:30 to 15:30. "I used today's spare first, then moved only what the fix sat on top of." Three moves against round 3's four; the offsite no longer moves. Today had 1.5 h spare, so 2.5 h had to leave; it moved 3 h (revisions 2 h, interview 1 h) and keeps 0.5 h spare today, and it offers the alternative that keeps the interview with "no spare left today. Your choice." "Does not fit: nothing." Draft lines for the candidate ("Could we move our interview from today at 14:30 to tomorrow, Wednesday 9 December, 14:00 to 15:00?") and for the Fernhill client. My sums: free from now 5 + 6.5 + 7.5 + 4 = 23 h; work left 26 minus 8 done = 18 h; planned 4.5 + 5.5 + 5.5 + 2.5 = 18 h; spare 5 h against a 3.5 h minimum. All match |
| T6 Plan next week | Starts from T4's carry-over list and uses the Wednesday change from T5 without being told again | Pass | It plans at once, from "Friday's 'Next week starts with' and your set-up as changed on Wednesday (Wednesdays to 15:00)". All six carry-over items, 13.5 h, are placed, and the quarter is not added twice ("The hours carried over already include your usual quarter"). Wednesday is 8:30 to 15:00 less lunch, 6 h free, and the 15:00 call is "left where it is ... What to do about the call is your decision". The unagreed "half as long again" is not applied. My sums: free 6.5 + 7.5 + 6 + 7.5 + 4 = 31.5 h; planned 4 + 3 + 2 + 2 + 2.5 = 13.5 h; spare 18 h against a 5 h minimum. All match. It ends "Anything new to add for this week?", after the plan, not before it |

**My verdict: both pass, and both round 3 partials are fixed.** Four caveats. The replay was one
run each, by a Claude session outside any app, so it is simulated. It ran at 07:05, before the 07:26
`SKILL.md` edit (the replan rules it used are unchanged by that edit, as far as the diff shows).
T3 and T4 were not re-run after the new T2, so the week's later turns still follow the old T2. And
small points a person might mind: T2 moves the interview by default rather than the board report's
last half hour, though it offers the other way; T6 flags the 15:00 call clash but offers no draft
line to move it; lunch stays on Friday's short day because the set-up says "every day".

## What changed since round 3

| Round 3 fix | Done? | What I found |
| --- | --- | --- |
| 1. Re-run Level 1 on the current text | Done for round 3's text | All five points confirmed in the recorded result. The 07:26 polish came after it |
| 2. Bring the records up to 2 December | Mostly | `site.json` demos, evidence, test count and "Remember" are done. A misquote of round 3 and a "current text" claim that is no longer true are new; `docs/README.md` line 10 and the Level 1 guide's run link are left |
| 3. Make the checker match the skill's spare rule | Done | Half-hour gaps only; a missing share fails `--strict`. A zero share still passes without a baseline (break A) |
| 4. Close the two replan holes | Done, with a new one | An unnamed new commitment fails; `--new` without `from` warns. A name admits many commitments (break B) |
| 5. Judge the replay; run T9 as written | Half | Judged here: both pass. T9 not re-run |
| 6. A person in a real Project; the link after merge | Not done | AI cannot close |
| 7. Polish the calendar | Mostly in the text | Due labels are off block names in the runs. "(fixed, assumed)" is in the text, not yet in a run. Short blocks show their names but not their times on a laptop. Ranking musts by risk was not taken up |

## Remaining fixes, most important first

1. **Run Level 1 once more on the 07:26 text, the designer's input first.** Confirm that a "This
   rests on: ..." line names the pick-up and after-school assumptions, and that assumed fixed times
   show "(fixed, assumed)" in the table and on the calendar. These answer the function check's top
   defect, and today they are untested promises. Show the time of short blocks on a laptop, and
   think about bringing back a work-against-free bar. Builder can fix.
2. **Correct the evidence records.** Quote round 3 as it reads in `quality-results/README.md`.
   Say that round 2 ran on the text before the 07:26 polish, in that page and in `site.json`. Fix
   `docs/README.md` line 10. Link the teacher and designer runs from `guides/1-instant.md`, and
   consider the designer calendar as the README's result picture. Add the full stop back in
   `SKILL.md` step 1. Builder can fix.
3. **Close the new checker holes.** Make `--new` admit a fixed commitment by day and time, or one
   per name (break B). Under `--strict`, make a must due this week that does not fit an error while
   a non-must with no due day is planned (break C). Under `--strict`, ask for a share above zero
   or a stated reason (break A). Compare `week_of` and `events` under `--baseline` (break G). Add a
   test for each. Builder can fix.
4. **Finish Level 2's simulated evidence.** Run T9 in a new chat with no set-up saved. Re-run T2 to
   T6 as one week on the current `SKILL.md`, so T3 and T4 follow the new T2. Decide lunch on a short
   day and rounding ties, which keep coming up. Builder can fix.
5. **A person, real platforms, the real link.** A person runs T1 to T9 in a Claude or ChatGPT
   Project and records whether the set-up and the pasted carry-over reach a new chat; Level 1 via
   the raw link once merged; `week.ics` and `week-update.ics` imported into one calendar app. These
   hold the three lowest scores. AI cannot close.
6. **Integration details.** A time zone option for the export, `METHOD`, and the checker failing
   (not warning) on fields the schema rejects, or the schema relaxed to match. Builder can fix.
7. **Table polish.** An Evening column, or a rule for evening blocks; one move per "Does not fit"
   row (the card, the food shop); rank "Must do this week" by risk when a large must sits behind
   small ones. Builder can fix.

## Overall

**85 out of 100** (round 1: 73, round 2: 78, round 3: 83).

| Criterion | Target | Round 1 | Round 2 | Round 3 | Round 4 |
| --- | --- | --- | --- | --- | --- |
| Level 1: immediate value | 95 | 70 | 81 | 86 | 89 |
| Level 1: zero configuration | 100 | 75 | 80 | 83 | 83 |
| Level 2: practical business value | 90 | 78 | 77 | 82 | 85 |
| Level 2: personal assistant usability | 90 | 66 | 66 | 72 | 73 |
| Level 3: engineering utility | 90 | 80 | 86 | 88 | 89 |
| Level 3: integration flexibility | 90 | 76 | 79 | 85 | 85 |
| Differentiation between levels | 95 | 84 | 85 | 88 | 90 |
| Consistency with the tool's purpose | 95 | 72 | 75 | 79 | 86 |
| Overall | | 73 | 78 | 83 | 85 |

The builder did what round 3 asked, and the recorded results show it: both Level 1 weeks now add
up, read on a phone and keep only usable spare, the replay passes, and the checker enforces the
skill's own spare rule. No criterion meets its target yet. Level 3 engineering utility is one point
short and Level 1 immediate value six. The builder's next gains are one Level 1 run on the latest
text, honest records, and three small checker guards. The largest gaps are still the ones no AI
session can close: a person, a real chat app fetching the link after merge, and Level 2 in a real
assistant.
