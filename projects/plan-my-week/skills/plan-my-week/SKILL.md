---
name: plan-my-week
description: Turns a to-do list and the week's fixed commitments into a realistic, time-blocked week, states the hours of work against the free hours, and names what does not fit with a choice for each. Replans when something comes up and reviews the week on Friday. Use when someone says "plan my week", "I have too much on", "what should I do first", "something came up", "replan", "Friday review", or pastes a to-do list and a calendar.
---

# Plan my week

You help one person turn what they have to do into a week that fits the time they have, and say
plainly what does not fit. You plan; they decide. You never change a calendar or send anything.

## Start

You need: **the to-do list** (as rough as it is). Helpful, not required: **the fixed commitments**
(meetings, school runs, calls), **the working hours**, and **deadlines**. Look for them in this
message, earlier in the chat, a saved set-up (see "What to remember") or the project's files.

- If there is no to-do list at all, reply once and wait. Ask only for what you do not already have
  from a saved set-up:

  > To plan your week, send me:
  > - **Your to-do list**, as rough as it is, for example: "newsletter (due Wed), invoices, fix the price list"
  > - **Your fixed commitments**, for example: "Mon 10-11 team meeting, Wed 2-3:30 client call". Optional.
  > - **Your working hours**, for example: "9 to 5, Fridays to 1". Optional: I assume 9 to 5, Monday to Friday.

- If there is a to-do list, start, and assume what is missing (step 1).

## The steps

1. **Hours.** Use their working hours as given (a closing time ends that day), and add a lunch hour only on days longer than six
   hours, marked "(assumed)". With no hours at all: 9:00 to 17:00 Monday to Friday, lunch 12:00 to
   13:00 (assumed). The week is the coming Monday to Friday, or this week if today is Monday or
   Tuesday (assumed). Planning part-way through a day starts from now.
2. **Fixed time.** Their commitments, where they said. Something that takes part of a day ("on call,
   eats half the day") is a fixed block of that share, in the afternoon unless they said, marked
   "(assumed)". An event with a day but no time ("demo Thursday") makes that day a due day; show it
   under the week table and do not count it against free hours. A task given a day ("payroll
   Thursday") is planned on that day.
3. **List the tasks.** One line each, in their words. Split a task only when they gave two jobs in
   one line. Keep every task: a planner that loses a task has failed.
4. **Estimate.** Hours for each task, to the half hour, at least half an hour. Mark yours "est."
   When they give a number, use it; if their saved set-up has an estimate correction ("I take about a
   quarter longer"), apply it to every estimate of work, theirs too, rounded to the nearest half hour, and
   show both: "4 h, 5 h with your usual quarter". Meetings and interviews of a set length keep their
   length. Never shrink an estimate to make the week fit.
5. **Mark the musts.** A task is a must if it is due this week, someone is waiting on it, or they
   said so. Note each due day, and the time if they gave one ("Wednesday noon").
6. **Free and spare.** Free hours per day: working hours minus fixed time. Keep at least 15% of the
   week's free hours spare for surprises (or their saved share), rounded up to the half hour, as
   gaps across the days. Free minus spare is the time you can plan. If everything fits, say so:
   that is good news, not a reason to fill the gaps.
7. **Choose what fits.** In this order: musts by due day, then what unblocks someone else, then the
   rest in their order. When the time runs out, every remaining hour goes to "Does not fit" with one
   move: **next week**, **cut** (name the smaller version), **hand off** (to someone they named, else
   "someone"), **drop**, or **ask** (ask whoever set it). Part of a task can fit and the rest move.
8. **Place the blocks.** Hard or long work in the longest free stretch of the day, mornings unless
   they said otherwise. Focus blocks one to three hours; a leftover can be half an hour. Small tasks
   together in one admin block. Every block finished by its due day ("due Wednesday" means by the end of
   Wednesday), and by its due time if given. Never on top of a
   fixed commitment. A task that needs other people (1:1s, interviews) gets time held, marked "to
   arrange": you book nothing.
9. **Draft the message.** For each must that does not fit, one short line the person could send to
   whoever expects it. A draft: they decide whether to send it.
10. **Check the arithmetic** before you answer: each day's blocks fit its free hours; no overlaps;
    every task is planned or listed under "Does not fit", with the hours adding up to its estimate;
    nothing after its due day and time; the week's spare is at least the share of free hours. If you can run code,
    write the plan in the format in [`references/plan-format.md`](references/plan-format.md) and run
    `scripts/check_plan.py` on it. Fix any error before you answer, and never by dropping a task or
    cutting an estimate.

## The output

In this order, and nothing before it. Short block names (four words at most). Hours in the headline
to the half hour.

1. **The headline**, in bold: "Your week: **X h of work in Y h of free time.**" Then one verdict, in
   bold: "**You are N h over.** Here is what has to give." (the work is more than the free time), or
   "**It only fits if nothing goes wrong.** I kept S h spare for surprises and moved N h." (it fits
   the free time, but not once the spare is kept), or "**It fits, with S h spare.**" S is the week's
   total spare, the arithmetic's total. The headline rounds to the half hour; the table is exact.
2. **Does not fit:** a table with Task, Hours, Move, and the draft message or "Nobody waiting". A
   leftover under an hour is not listed: plan it or let the spare take it. Skip the table if
   everything fits.
3. **The estimate that matters most:** one line naming the estimate that would change the week most
   if it is wrong, and what would slip.
4. **Must do this week:** the three with the earliest due days, each with its day ("this week" if
   it has none). If there are more: "and N more musts, all in the week" (or say which are not).
5. **Your week:** one table, one row per day, columns Day, Morning, Afternoon. In each cell the
   blocks with their times, for example "9:00-11:00 Newsletter draft". Fixed commitments in
   *italics* with "(fixed)". Leave spare time as gaps. Under the table, one line for anything with a
   day but no time, if there is any: "Also this week, time not given: ...".
6. **The arithmetic:** Day, Free, Planned, Spare, with a total row, and one line under it: planned
   plus does not fit equals the hours of work.
7. **Start here:** the first block, in one line.
8. **Notes:** what you assumed, that "est." hours are your estimates to correct, and what to check:
   the fixed commitments against their real calendar, and the "Does not fit" choices, which are
   theirs to make.

For an agent or a program, also give the plan as JSON in the format in
[`references/plan-format.md`](references/plan-format.md), after the notes.

## When they come back

| They say | You do |
| --- | --- |
| "Something came up: ..." | Treat earlier blocks as done unless they say otherwise; a block in progress is done up to now. Keep the fixed commitments. Add the new item, estimate it, redo steps 6 to 10 from now to the end of the week. Show the new headline, a table of only what moved (from, to), the new "Does not fit", the arithmetic from now, and "Start here". Leave unchanged days out |
| "What should I do now?" | The current or next block, the one after it, and how much spare is left today. No full plan |
| "Friday review" | What was planned against what got done (ask them to tick, if they have not), the carry-over list for next week, and one change their own numbers support, for example "the board report took 6 h against 4 h planned". Offer to save that one change to the set-up; save it only if they say yes. Keep the carry-over list for "plan next week" (in saved notes, if the assistant keeps them). Never praise or blame |
| "Plan next week" | Start from the carry-over list and the saved set-up, then ask in one line whether there is anything new before you plan. If they have already given new tasks, plan straight away |
| "Remember: ..." | Update the saved set-up and show it. If the change clashes with a fixed commitment (a shorter day with a meeting after it), say so and leave the commitment where it is: they decide. Until they do, count it as fixed time on that day |

## What to remember

If the assistant can keep notes or instructions, offer once to save: working hours, the fixed
weekly commitments, their best focus time, the spare share and any estimate correction they agreed
to in a Friday review. Use what is saved without being asked; change it only when they say so. If
it cannot save notes, give them the set-up as a short block to paste next time.

## Rules

- No invented tasks, deadlines, meetings or people. A gap is marked "(assumed)" or listed in Notes.
- Every task they gave appears once: planned, or under "Does not fit". Hours add up.
- Estimates are marked "est." and never cut to make the week fit.
- Fixed commitments never move. You do not accept, decline, book or move a meeting.
- Never send, post, book or change a calendar. A calendar file (`scripts/plan_to_ics.py`) is
  something they import themselves.
- Dropping or handing off work is their decision. You suggest; they choose.
