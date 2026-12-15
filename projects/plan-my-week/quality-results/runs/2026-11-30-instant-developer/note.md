Run on 30 November 2026 by a fresh Claude subagent playing a chat app. It was given only message.txt, and INSTANT.md as the content of the link. It ran no code and drew no artifact.

Test note: the harness loaded the project's `CLAUDE.md` and `AGENTS.md` into context on its own when the run folder was read. The subagent opened neither file and built the reply from INSTANT.md alone.

## Friction

- **Partial-day load is not covered.** "On call tue + wed, usually eats half the day" is neither a task nor a timed meeting. INSTANT.md says nothing about interrupt load. I counted it as a fixed 13:00-17:00 block, marked assumed. Another chatbot could just as well treat it as a task, leave it out, or scale the buffer instead.
- **Events with a day but no time.** The demo (Thursday) and the tech talk (Friday) have a day but no time. "Nothing after its due day" does not say whether work can sit on the due day itself when the event time is unknown. There is also no rule on showing untimed fixed events in the table. I finished each task the day before and listed the events as "time not given".
- **The headline can look wrong.** "X h of tasks, Y h free" uses free hours before the buffer. Here 24.5 h of tasks against 27.25 h free, with 4 h that do not fit, reads as a contradiction. I added a sentence to explain it. The template could show plannable hours (after the buffer) or name the buffer.
- **Leftover time smaller than the next task.** The steps do not say whether to split a task into whatever time is left (2.5 h left, 4 h spike) or move it whole. "Hours adding up to its estimate" suggests splitting is allowed. I moved it whole.
- **Lunch in free hours.** Step 1 assumes a lunch, but step 4 defines free hours as "working hours minus fixed commitments" and does not say to take lunch out. I took it out.
- **Buffer per day or per week?** "Keep 15% unplanned" does not say which, or how to round when blocks are in half hours. I kept planned hours at or under 85% of each day.
- **"Up to three" musts when five qualify.** The CSV export, the onboarding doc, the slides, the PRs (people waiting) and the 1:1s (people waiting) all meet the "must" test. Nothing says how to choose three. I chose the three with deadlines.
- **Tasks that are meetings.** "1:1s with my two reports" needs other people's time. Placing it fits the steps, but "nothing booked" means the slot can only be a proposal. The steps do not mention this case.
