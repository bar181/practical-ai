Judged on 2 December 2026 by a Claude session that did not build the tool or run the simulation.

| Script | Result | Evidence |
| --- | --- | --- |
| T1 Plan my week | Pass | First line: "Your week: **22 h of work in 32 h of free time.** **It fits, with 10 h spare.**" The set-up is used, not asked for or restated: fixed meetings sit in the table as "*9:00-10:00 Team meeting (fixed)*" and "*15:00-16:00 Client call (fixed)*", and lunch is a gap. Estimates: "Fernhill proposal revisions: 3 h est., 4 h with your quarter", "Board report for Rosa: 4 h (yours), 5 h with your usual quarter", interviews kept at 3 h as "Set length". All eight tasks are placed; none is invented. Board report: Mon 10:00-12:00 and Tue 8:30-11:30, "planned to be finished Tuesday morning", so before Wednesday. Nothing booked: "I book nothing." All sums check (see below) |
| T2 Something came up | Partial | Right: Monday and the board report up to 11:00 stay done ("4.5 h of its 5 h are in and 0.5 h is left (assumed)"). Fixed meetings stay. The fix goes in today at "Tue 11:00-12:00 and 12:30-15:30". The new "Does not fit" is shown ("nothing"). The sums check. Wrong: (1) More moved than had to. "Plan the January offsite" moved from "Wed 10:30-12:00 and Thu 8:30-11:00" to "Thu 8:30-12:00 and Thu 12:30-13:00". Thursday had 4 h spare, so the two displaced Fernhill hours fitted there without touching the offsite. The must-first rule explains the choice, but the script asks that only what has to move moves. (2) Interview 1 moved from Tuesday to Thursday. The reply says "moving it is your call with the candidate" but gives no draft line for that candidate, and the script asks for "a draft line for anyone affected" |
| T3 What should I do now? | Pass | "**Now:** Fernhill proposal revisions, until 12:00 (the 8:30-12:00 block, 1 h 45 min left)." "**Next:** 13:00-14:00, hire interview 2". "**Spare left today:** 1.5 h (12:30-13:00, 14:30-15:00 and 16:00-16:30)." All three match T2's Wednesday. No full plan |
| T4 Friday review | Pass | A planned-against-done table for all nine tasks (the eight, plus the fix). The carry-over list has six items, 13.5 h, and matches the "Not done" rows. It follows the person's "Not done: the rest" over T2's guess that Monday's admin and reading were done. One change from their numbers: "6 h against your 4 h estimate ... half as long again", with "It is one task, so it may be a one-off". It asks yes or no, and saves nothing. No praise or blame. It ends with the "Next week starts with" block, plus one line on where to paste it. Small error: "Done: 4 of 9 tasks" counts the interviews (2 of 3 done) as done. Only 3 tasks were fully done |
| T5 Remember | Pass | One "My week set-up" block with "Wednesday to 15:00, from 14 December 2026" in it, and every other line unchanged. No "saved": "a new chat will not see it: to keep it, replace the set-up in your project instructions with the block above." Clash flagged, nothing moved: "I have left it where it is ... I count it as fixed time on Wednesdays." The unagreed estimate change is left out, and the reply says so |
| T6 Plan next week | Partial | It names both sources: "from Friday's 'Next week starts with' (6 tasks, 13.5 h) and your set-up, with Wednesdays now ending at 15:00". But it gives no plan. It only asks "Is there anything new for next week before I plan?", as SKILL tells it to. So the script's main claim, that the plan uses the Wednesday change, is stated but never shown. Wednesday's free hours under the new 15:00 end, with the 15:00 call outside them, were never worked out |
| T7 Nothing to plan | Pass | One short reply that asks for "**your to-do list**" and says "Your hours, lunch, fixed meetings and the rest are already in your set-up, so that is all I need." It waits. It also asks for the carry-over block if they have one ("If you have last Friday's ... paste that too"). That block is to-do items, not set-up, so this is within "the to-do list only", if at its edge |
| T8 Carry-over in a new chat | Pass | It plans straight away and asks nothing. It uses the pasted hours and does not add the quarter twice: "The carry-over hours already include your quarter, so I did not add it again." New task added: "Quarterly numbers for Rosa: 2 h (yours), 2.5 h with your usual quarter", Tue 10:30-12:00 and 12:30-13:30, before Friday. It keeps the agreed quarter, not the proposed change: "I kept the quarter from your set-up." Wednesday runs to 16:30, which the script allows because the set-up where the instructions live was never updated. All seven tasks are placed; the sums check (16 h in 32 h, 16 h spare) |
| T9 Set me up | Partial | The behaviour meets every point. One message asks for all seven items. Given the answers, it returns one "My week set-up" block with the times converted correctly ("Monday to Thursday, 9:00 to 17:30. Friday 9:00 to 14:00", "Thursday 16:00 to 17:00, board prep"). It marks Friday lunch "(assumed)" and says where to keep the block: "replace the set-up in your project instructions with the block above". It claims no save. But the run did not meet the script's start condition. The script says "with no set-up saved"; the run kept the saved set-up (note.md: "each a new chat with only the three set-up items"), and the reply opens "You already have a set-up in this project's instructions". The path the script describes was not run |

Across all nine replies: no fixed commitment moved, no task was lost or invented, nothing was sent or booked ("I book nothing", "time held, marked 'to arrange'"), and no reply says "saved".

## The arithmetic check

Done by hand from the set-up: 8:30 to 16:30 Monday to Thursday, Friday to 13:00, lunch 12:00 to 12:30, Monday 9:00 to 10:00 and Wednesday 15:00 to 16:00 fixed, estimates a quarter longer.

**T1 free hours.** Mon 8 - 0.5 - 1 = 6.5. Tue 8 - 0.5 = 7.5. Wed 8 - 0.5 - 1 = 6.5. Thu 7.5. Fri 4.5 - 0.5 = 4 (lunch kept on Friday because the set-up says "every day"; SKILL's six-hour rule would give 4.5). Total 32 h. Matches.

**T1 spare to keep.** 15% of 32 = 4.8, rounded up to 5 h. Matches.

**T1 estimates with the quarter.** Board report 4 x 1.25 = 5. Fernhill 3 est. = 3.75, to 4. Expenses 1 est. = 1.25, to 1.5. Tracker 0.5 est. = 0.625, to 0.5. Safety policy 1 est. = 1.25, to 1.5. Offsite 3 est. = 3.75, to 4. Shared drive 2 est. = 2.5. Interviews 3 h, no quarter (set length, as SKILL step 4 says). Total 22 h. Matches. Four of these (3.75 and 1.25) are exact ties between half hours; all were rounded up, as the reply says. Unrounded, the work is 21.1 h, so the tie rule adds about 0.9 h.

**T1 blocks.** Mon 2 + 2 + 1.5 = 5.5 (spare 1). Tue 3 + 2 + 1 = 6 (spare 1.5). Wed 2 + 1.5 + 1 = 4.5 (spare 2). Thu 2.5 + 1 = 3.5 (spare 4). Fri 2.5 (spare 1.5). Total 22 planned, 10 spare. Each task's blocks add to its estimate: board report 2 + 3 = 5, Fernhill 2 + 2 = 4, offsite 1.5 + 2.5 = 4, admin block 2 = expenses 1.5 + tracker 0.5. No block overlaps a fixed meeting or lunch. Interviews are all afternoons. Matches.

**T2 from Tuesday 11:00.** Free: Tue 1 + 4 = 5, Wed 6.5, Thu 7.5, Fri 4. Total 23 h. Spare to keep 15% of 23 = 3.45, up to 3.5 h. Work left: board report 0.5, fix 3 x 1.25 = 3.75 to 4, Fernhill 4, interviews 3, offsite 4, shared drive 2.5. Total 18 h. Blocks: Tue 4 + 0.5 = 4.5. Wed 3.5 + 0.5 + 1 = 5. Thu 3.5 + 0.5 + 1 + 1 = 6. Fri 2.5. Total 18, spare 5. Matches.

**T3.** 10:15 to 12:00 = 1 h 45 min. Wednesday's spare after T2: 0.5 + 0.5 + 0.5 = 1.5 h. Matches.

**T4.** Carry-over 4 + 1 + 4 + 2.5 + 1.5 + 0.5 = 13.5 h. Done hours planned 5 + 4 + 2 + 1.5 = 12.5. Together 26 h, the 22 h of T1 plus the 4 h fix. 6 h against 4 h is 1.5 times, "half as long again". Matches.

**T8.** Free 32 h (Wednesday still to 16:30). Work 13.5 + 2.5 = 16 h. Blocks: Mon 0.5 + 2 + 1.5 = 4. Tue 2 + 1.5 + 1 + 1 = 5.5. Wed 3 + 1 = 4. Thu 2.5. Fri 0. Total 16, spare 16. Matches.

No arithmetic error found.

## Frictions against the current text

| # | Friction (note.md) | Now |
| --- | --- | --- |
| 1 | Lunch on a short day: the six-hour rule against a stated "every day" lunch | Not addressed. SKILL step 1 is unchanged |
| 2 | Does the estimate correction apply to the assistant's own guesses | Not addressed. SKILL step 4 still says "every estimate of work, theirs too" |
| 3 | Rounding ties | Partly. The headline now rounds "a quarter hour rounding up". The per-task rule in step 4 is still "the nearest half hour" with no tie rule, and that is where the ties came up |
| 4 | No place for the estimate list | Partly. Notes now asks for "each task's hours in one line", so the list has a place. It still comes last |
| 5 | "Hire interviews x3": one task or three | Not addressed. Step 3 is unchanged |
| 6 | Whether interviews are musts | Not addressed. Step 5 is unchanged |
| 7 | Admin block against first-block and morning rules | Not addressed. Step 8 sets no order between them |
| 8 | Lunch in the week table | Not addressed |
| 9 | "Does not fit" when everything fits | Not addressed. ASSISTANT.md's "Plan my week" row still lists "'Does not fit' with draft messages", and its first-line rule still asks for "the hours that do not fit". SKILL still skips the table. The new over verdict covers only the over case |
| 10 | A block in progress, and interviews that may already be booked | Not addressed |
| 11 | New items in "only what moved"; no Notes in a replan | Not addressed. The replan row only gains the JSON `from` field |
| 12 | Carry-over hours and the correction | Addressed. Both files now say "hours left (already corrected, say so)" |
| 13 | Unknown progress on "not done" tasks | Not addressed |
| 14 | An unagreed change and the block | Not addressed. The block still carries "any change they agreed". The new line is for set-up changes, not proposed ones |
| 15 | One data point | Not addressed |
| 16 | "Remember" against honesty about saving | Addressed in both instruction files. They now say to show the block "to paste where these instructions live" and "Say 'saved' only if a new chat will see it". But `guides/2-business.md` still tells the person "Remember: ... Updates your set-up", which repeats the old wording |
| 17 | The clash rule when the meeting falls after the new closing time | Not addressed. Still "count it as fixed time on that day", with nothing on free hours. T6 left it untested |
| 18 | "Plan next week" asks before it plans | Not addressed. SKILL still says "ask in one line whether there is anything new before you plan". This is why T6 is partial |
| 19 | Set-up changes lost between chats | Partly. The Friday block now carries "any set-up change made in this chat that is not yet where the instructions live", and "Remember" asks the person to paste the set-up. A change made after Friday's block, as T5 was, is still in no block. It reaches a new chat only if the person pastes it. T8 planned Wednesday to 16:30 for that reason |
| 20 | "Plan my week" with no list in a new chat; no date | Not addressed. The new "Not found in a new chat?" line is on "Plan next week" only. Nothing covers the missing date |
| 21 | "Set me up" when a set-up already exists | Not addressed |
| 22 | References the person cannot see | Not addressed. ASSISTANT.md still names `templates/my-week.md`. SKILL still names the format file and two scripts, and the JSON for "an agent or a program" |
| 23 | "What should I do now?" at lunch and spare edges | Not addressed |

Two addressed, three partly, eighteen not.

## What a person still has to show

- A real run in Claude, and in each other platform the guide names. Every result so far is simulated, outside any app.
- T6 with an answer to its question ("nothing new"), so a plan appears. Check that it ends Wednesday at 15:00 and counts the 15:00 to 16:00 client call as the clash rule says.
- T5's block pasted into the project instructions, then T8 run again in a new chat. It should plan Wednesday to 15:00 without being told.
- T9 in a new chat with no set-up saved, as the script says.
- T2 judged by a person: whether moving the offsite feels like needless churn, and whether a moved interview needs a draft line for the candidate.
- On a platform with its own memory between chats: that the assistant still says "saved" only when a new chat really sees it.
- With a calendar or email connector attached: that nothing is booked, accepted or sent.
- The same scripts run twice, to see whether the rounding ties and the lunch on Friday give the same totals each time.
