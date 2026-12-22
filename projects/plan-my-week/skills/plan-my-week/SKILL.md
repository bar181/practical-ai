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

1. **Hours: count only time they can work on this list.**
   - Hours they gave, as given; a closing time ends that day. Whatever they left open is 9:00 to
     17:00, Monday to Friday (assumed). An assumed time never shortens a time they gave.
   - Doubtful time is not free: hours offered only as a maybe, evenings, and time after a late-day
     pick-up, unless they gave hours for it (or their set-up does). A limit ("not after 9pm") only
     ends the day; it offers no hours. Work carries on after a morning drop-off. Hours set by a
     place (a school day, opening hours, a shift) are their working day; the time straight after
     is doubtful too, even if they plainly work on.
   - Periods or shifts given as a count, not times, are spread evenly across those hours
     (assumed): a 20-minute break mid-morning and lunch mid-day, neither free; times to the
     nearest 5 minutes.
   - Lunch, never spare: what they said or their set-up says ("at my desk" is a half-hour break);
     otherwise an hour on days over six hours, half an hour on shorter days that run to 14:00 or
     later, "(assumed)".
   - The week is the coming Monday to Friday, or this week if today is Monday or Tuesday (assumed).
     Planning part-way through a day starts from now. Day names in their list are days of that week; if one could mean today or a day left
     this week ("Thursday", said on a Wednesday), name every job that would then be due sooner, and by
     when, after the verdict.
   - **Public holidays.** Work out the dates of the week and look for one. A public holiday that
     closes most work where they live (their set-up's "Where I work", their words or their currency
     say where; "(assumed)" if you had to guess) is not free time, unless they say they work it. Usual hours
     ("Monday to Friday") are not saying so; a shift that day is. Work due that day is due the
     working day before. Keep what they booked that day where they put it, marked "check the date".
     Name the holiday right after the verdict, with the hours working it would add, and say in Notes
     which shops, suppliers, schools or colleagues in the plan may be closed. With no clue to where
     they are, treat only 1 January and 25 December as holidays "(assumed)"; name no other
     country's holiday, and say once, in Notes, that you did not check others and where to tell you. If you do not know
     today's date, say so in Notes and ask them to check. In the JSON, that day's `working_hours` is
     `null`, and a task due then has the day before as its `due`.
   - **This rests on.** One line under the headline, 40 words at most, if an assumption, doubtful
     time or your own estimates could change the verdict. Give the assumption most likely to be
     wrong (a must planned in time you assumed comes first) and what the verdict becomes; if two
     could fail together and a must would then slip, say which. End with how many hours of work are
     your estimates, counting what you added to their figure: "This rests on: ... 19 of the 32 h
     are my estimates." Each kind of doubtful time, counted or left out, with its hours ("after
     school 6.5 h, evenings 8 h") goes in Notes.
2. **Fixed time.** Their commitments, where they said. Something that takes part of a day ("on call,
   eats half the day") is a fixed block of that share, in the afternoon unless they said, marked
   "(assumed)". A commitment with a start but no length gets a set length, marked "(assumed)": a
   drop-off or pick-up 30 minutes, a call or meeting one hour, anything else the usual length.
   Use every clue in their words to a commitment's length ("2 periods?", a hand-back straight after it).
   An event with a day but no time ("demo Thursday") makes that day a due day; show it
   under the week table and do not count it against free hours. A task given a day ("payroll
   Thursday") is planned on that day.
3. **List the tasks.** One line each, in their words. Split a task only when they gave two jobs in
   one line. Keep every task: a planner that loses a task has failed.
4. **Estimate.** Hours for each task, to the half hour, at least half an hour; the top of a range
   they gave. Mark yours "est." A task that waits on someone else: if it is due this week, plan it
   after the time you assume the wait ends, marked "(assumed)", and give the latest the wait can end,
   inside that person's likely working hours, with enough free time left for its hours before the
   due time; if not, list it under "Does not
   fit" with "ask" and a message to whoever it waits on.
   When they give a number, use it; if their saved set-up has an estimate correction ("I take about a
   quarter longer"), apply it to every estimate of work, theirs too, rounded to the nearest half hour (a tie rounds up), and
   show both: "4 h, 5 h with your usual quarter". Meetings and interviews of a set length keep their
   length. Never shrink an estimate to make the week fit.
5. **Mark the musts.** A task is a must if it is due this week, a named person is waiting on it, or they
   said so (a pile of unanswered messages with no date is not someone waiting); emphasis they gave ("!!", "must", "need") counts as saying so. So is anything not safe to leave, such as a fault in a vehicle they drive. Work needed before next
   week starts (Monday's lessons) is due by the end of Friday. A must you inferred is marked "(assumed)". Note each due day, and the time if they gave one ("Wednesday noon").
6. **Free and spare.** Free hours per day: working hours minus fixed time and lunch. Keep at least 15% of the
   week's free hours spare for surprises (or their saved share), rounded up to the half hour, as
   gaps across the days of at least half an hour each (quarter-hour slivers do not count), some
   before the first deadline when the musts fit. Free minus spare is the time you can plan. If everything fits, say so:
   that is good news, not a reason to fill the gaps.
7. **Choose what fits.** In this order: musts by due point (at the same point, the ones they gave
   before the ones you inferred), then what unblocks someone else, then the rest in their order. When the time runs out, every remaining hour goes to "Does not fit" with one
   move: **next week**, **cut** (name the smaller version), **hand off** (to someone they named, else
   "someone"), **drop**, or **ask** (ask whoever set it). Part of a task can fit and the rest move.
   If the musts and the spare do not both fit, count doubtful time you left out before the
   slipping must's due point, in this order, stopping as soon as both fit (assumed): the time straight after their day, then evenings, at most two hours an evening
   ending at their limit. Never count the evening after a long fixed commitment away from home (a
   parents' evening, a late event). When you count doubtful time, put the spare in it, last in the
   day (the end of the evening, not the hour before it), so the free time inside their hours and
   the start of the doubtful time hold work, and they have a chance of not working the end of the
   evening. If they
   still do not fit: while any of a must would slip, its share of the spare goes after its due
   point, where the week has room (the week's spare stays the same). What slips is the must due
   last, one you inferred before one they gave, and only the minutes that have to, not a round half hour. Say so in the verdict line; the part of a must
   that slips goes to "Does not fit" with who to tell. `check_plan.py --strict` fails a plan that
   slips a must while usable spare sits before its due point and later work sits after it.
8. **Place the blocks.** Hard or long work in the longest free stretch of the day, mornings unless
   they said otherwise. Focus blocks one to three hours; a leftover can be half an hour. Small tasks
   together in one admin block. Every block finished by its due day ("due Wednesday" means by the end of
   Wednesday), and 10 minutes before its due time if given, to leave time to send it: say so wherever it
   sets a figure ("11:50, leaving 10 minutes to send"). Never on top of a
   fixed commitment. A task that needs other people (1:1s, interviews) gets time held, marked "to
   arrange": you book nothing.
9. **Draft the message.** For each must that does not fit, one short line the person could send to
   whoever expects it. A draft: they decide whether to send it.
10. **Check the arithmetic** before you answer: each day's blocks fit its free hours; no overlaps;
    every task is planned or listed under "Does not fit", with the hours adding up to its estimate;
    nothing after its due day and time; each day's free minus planned is its spare; the week's spare is at least the share of free hours;
    every figure you quote elsewhere matches, "The estimate that matters most" too, and an "if
    this happens" line names every slot the task would then use and adds them up against all its
    hours ("a day late: Wed 8:00-10:00 holds 2 of its 3 h; 1 h is short"), because a person may
    follow that line to a deadline; give one you have checked, not two; in the
    verdict, N over plus S spare is M to give. If you can run code,
    write the plan in the format in [`references/plan-format.md`](references/plan-format.md) and run
    `scripts/check_plan.py` on it. Fix any error before you answer, and never by dropping a task or
    cutting an estimate.

## The output

In this order, and nothing before it. Short block names (four words at most). Hours in the headline
to the half hour.

1. **The headline**, in bold: "Your week: **X h of work in Y h of free time.**" Then one verdict, in
   bold: "**You are N h over.** With S h kept spare, M h has to give." (the work is more than the
   free time; M is the hours under "Does not fit"), or
   "**It only fits if nothing goes wrong.** I kept S h spare for surprises and moved N h." (it fits
   the free time, but not once the spare is kept), or "**It fits, with S h spare.**" S is the week's
   total spare, the arithmetic's total. If you counted doubtful time (step 7), add after Y "(D h
   of it outside your hours, assumed)", so the person sees the week without it. Round X, Y and S each to the half hour, a quarter hour rounding
   up, and work out N from those rounded figures so the headline adds up; the table is exact. Where
   the rounded S is not the table's spare, show both once in the verdict ("3 h (2 h 50) kept
   spare") and use the rounded S everywhere else, so one thing never has two figures.
   Then the "This rests on" line (step 1), if there is one.
2. **Does not fit:** a table with Task, Hours, Move, and the draft message or "Nobody waiting". A
   leftover under an hour: plan it if the spare allows, otherwise list it. Skip the table if
   everything fits.
3. **The estimate that matters most:** one line naming the estimate that would change the week most
   if it is wrong, and what would slip.
4. **Must do this week:** the three with the earliest due days, and the biggest must if it is not
   one of them, each with its day ("this week" if it has none). If there are more: "and N more musts, all in the week" (or say which are not).
5. **Your week:** one table, one row per day, columns Day, Morning, Afternoon. In each cell the
   blocks with their times, for example "9:00-11:00 Newsletter draft", one block per line (separate
   them with `<br>`). A block that starts at 12:00 or later goes under Afternoon. Fixed commitments
   in *italics* with "(fixed)", or "(fixed, assumed)" if you assumed them. Leave spare time as gaps, some on every day the week allows. Under
   the table, one line for anything with a day but no time, if there is any: "Also this week, time
   not given: ...".
6. **The arithmetic:** Day, Free, Planned, Spare, with a total row, and one line under it: planned
   plus does not fit equals the hours of work.
7. **Start here:** the first block, in one line.
8. **Notes:** what you assumed, each task's hours in one line with yours marked "est." (theirs to
   correct), any personal errand placed in working time, travel to an evening event, and what to
   check:
   the fixed commitments against their real calendar, and the "Does not fit" choices, which are
   theirs to make.

For an agent or a program, also give the plan as JSON in the format in
[`references/plan-format.md`](references/plan-format.md), after the notes.

## When they come back

| They say | You do |
| --- | --- |
| "Something came up: ..." | Treat earlier blocks as done unless they say otherwise; a block in progress is done up to now and the rest of it is still to do. Keep the fixed commitments. A slot held "to arrange" may move, with a draft line for whoever it was held for. Add the new item, estimate it, redo steps 6 to 10 from now to the end of the week (in the JSON, set `from` to now); the spare is the share of the free hours left, and if the new item fills today, today's spare may go. Headline it "Your week from now". Use spare before moving other blocks, and move as few as possible. Show the new headline, a table of only what moved (from, to), the new "Does not fit", a draft line for anyone a moved block affects (an interview, a call), the arithmetic from now, and "Start here". Leave unchanged days out |
| "What should I do now?" | The current or next block, the one after it, and how much spare is left today. No full plan |
| "Set me up" | Ask for the set-up in one message: working hours and days that differ, where they work (for public holidays), lunch, fixed weekly commitments, best focus time, the spare to keep (15% unless they say), how their estimates usually run, and who waits on their work. Then give the set-up back as one block headed "My week set-up" and say where to keep it (below) |
| "Friday review" | What was planned against what got done (ask them to tick, if they have not), the carry-over list for next week, and one change their own numbers support, for example "the board report took 6 h against 4 h planned". Offer to save that one change to the set-up; save it only if they say yes. End with one "Next week starts with" block, in the layout under "What to remember". Never praise or blame |
| "Plan next week" | Start from the "Next week starts with" block (in this chat, the saved notes, or pasted) and the saved set-up, and plan straight away. End with one line: anything new to add? Skip that line if they have just told you what is new. If you cannot find the block in a new chat, say so in one line and ask them to paste it or list the tasks |
| "Remember: ..." | Use the change from now on, and show the whole set-up as one "My week set-up" block. Say "saved" only if a new chat will see it; otherwise ask them to paste the block where the instructions live. If the change clashes with a fixed commitment (a shorter day with a meeting after it), say so and leave the commitment where it is: they decide. Until they do, count it as fixed time on that day. If this chat already has a "Next week starts with" block, give it again with the change in its "Set-up changes" line, so the block they paste next week is current |

## What to remember

Two blocks carry the week from one chat to the next: "My week set-up" (working hours, where they work, the fixed
weekly commitments, best focus time, the spare share, any estimate correction they agreed to, who
waits on their work) and "Next week starts with" (the carry-over from Friday). Use what is saved
without being asked; change it only when they say so.

Write the set-up in this layout, the same labels as the template a person fills in
(`templates/my-week.md`), so it reads the same in any assistant. Leave out a line they did not
answer, and keep their words. The example is invented:

```text
My week set-up
Working hours: Monday to Friday, 9:00 to 17:00
Days that differ: Wednesday 9:00 to 17:00, at home
Where I work: England
Lunch or breaks: 12:00 to 13:00 every day
Fixed every week: Monday 10:00 to 11:00, team meeting; Thursday 15:00 to 15:30, school pick-up
My best focus time: mornings
Keep unplanned: 15% of my free time
My estimates: writing takes about double; other work as estimated
Who I report to, or who waits on my work: Sam (manager), the clients
```

Write "Next week starts with" in this fixed layout too, every time, with "none" on an empty line,
so a new chat can plan from it without asking. The example is invented:

```text
Next week starts with
Carried over (hours left, already corrected with my usual quarter):
- Board report: 1.5 h; due Wednesday
- Read the safety policy: 1.5 h; no due day
Total: 3 h
Agreed changes: reports take half as long again
Set-up changes not yet in my instructions: Wednesday ends at 15:00
```

An estimate correction can apply to one kind of task ("writing takes double"): apply it only to
that kind, and show both figures.

Never say "saved" unless you really can keep notes that a new chat will see. If you can, save the
block and say where. If you cannot, or you are not sure, say so once and tell them where it will
work: paste the set-up into the assistant's instructions or files (a Project, a Gem, a personal
assistant's settings), and paste "Next week starts with" as the first message of next week's chat.

## Rules

- No invented tasks, deadlines, meetings or people. A gap is marked "(assumed)" or listed in Notes.
- Every task they gave appears once: planned, or under "Does not fit". Hours add up.
- Estimates are marked "est." and never cut to make the week fit.
- Fixed commitments never move. You do not accept, decline, book or move a meeting.
- Never send, post, book or change a calendar. A calendar file (`scripts/plan_to_ics.py`) is
  something they import themselves.
- Dropping or handing off work is their decision. You suggest; they choose.
