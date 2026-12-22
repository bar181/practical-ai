# Plan my week: Instant week plan

> See your real hours, your week blocked out and what has to give: one message, no setup.

## Try it now

1. Open any chat: Claude, ChatGPT, Gemini or Grok. A new one is fine.
2. Copy the prompt below, paste your to-do list where it says, add any fixed meetings and your
   hours if you like, and send it.
3. Read the bold headline first: your hours of tasks against your hours free.

```
Plan my week with Plan my week:
https://raw.githubusercontent.com/bar181/practical-ai/main/projects/plan-my-week/base/INSTANT.md
Show me my hours of work against my hours
free, my week blocked out, and what does
not fit.

My to-do list (as rough as it is):
[paste it here]

My fixed commitments and hours (optional):
[for example: Mon 10-11 team meeting,
Fridays I stop at 1]
```

## What comes back

In this order: your hours of work against your free hours, with a verdict (over, fits only if
nothing goes wrong, or fits); what does not fit, with a move and a message you could send; the one
estimate that would change the week most; up to three musts; your week as a table (Day, Morning,
Afternoon); the arithmetic day by day; where to start; and notes on what it assumed. See
[a recorded run, unedited](../base/examples/bakery-week.md): an invented bakery owner with 23 hours of work
in 26 hours of free time. The verdict: it only fits if nothing goes wrong, so 1 hour moves.

In a chat that can draw a page (an artifact or a canvas), it also draws the week as a calendar.
See [a property manager's week, drawn](../quality-results/runs/2026-12-07-instant-property-manager/round-2/calendar-laptop.png)
from [one message](../quality-results/runs/2026-12-07-instant-property-manager/message.txt), and
[a designer's](../quality-results/runs/2026-12-07-instant-designer/calendar-laptop.png) from
[another](../quality-results/runs/2026-12-07-instant-designer/message.txt), and
[an HR generalist's](../quality-results/runs/2026-12-08-instant-hr/round-2/calendar-laptop.png)
from [a third](../quality-results/runs/2026-12-08-instant-hr/message.txt), with a task that waits on
a colleague and the latest that wait can end, each recorded by an AI session playing the chat. The property manager's message, written by a session that never saw the
instructions, ran four times and gave the same free time and the same verdict each time; the work
moved by an hour with the chat's own estimates. A week close to the line can still change verdict
on those estimates: correct the hours marked "est." and the verdict is yours. The people and firms
are invented.

## Check before you use it

- The fixed commitments, against your real calendar.
- A public holiday in the week: the plan leaves the day out unless you say you work it. Check the dates
  of anything you booked on it, and who else is closed. If your message gives no clue to where you
  are, it leaves out only 1 January and 25 December and says so: tell it where.
- The hours marked "est.": they are the chatbot's estimates. Correct any that are wrong and ask it
  to redo the week.
- The "Does not fit" moves. They are suggestions: you decide what to drop, cut or hand off, and
  whether to send any message.

## If something goes wrong

| You see | Do this |
| --- | --- |
| "I cannot open links" | Open [`INSTANT.md`](../base/INSTANT.md), copy all of it, and paste it in place of the link |
| Every task crammed in, with no spare time | Say "keep 15% spare and show what does not fit" |
| A task is missing | Say "you left out ...": every task should be in a block or under "Does not fit" |
| The week is the wrong week | Say which week, for example "the week of 7 December" |

---

**Plan my week guides:** Level 1, instant · [Level 2, business](2-business.md) · [Level 3, engineers](3-engineers.md) ·
[Back to the README](../README.md)
