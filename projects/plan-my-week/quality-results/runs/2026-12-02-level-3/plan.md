<!-- Invented week for a test run: an invented engineering manager of a small team. No real person, team or company. Written by a fresh agent session following skills/plan-my-week/SKILL.md. -->

Your week: **33.5 h of work in 28.5 h of free time.**
**You are 5.5 h over.** Here is what has to give.

## Does not fit

| Task | Hours | Move | Draft message |
| --- | --- | --- | --- |
| Q1 roadmap draft (8 h est., 1 h planned Friday) | 7 | Next week | Nobody waiting |
| Clean up the team backlog | 3 est. | Next week | Nobody waiting |

## The estimate that matters most

Performance review write-ups for three reports, 6 h est.: if they take 8 h, the on-call runbook slips to next week and Thursday has no spare left.

## Must do this week

- Review the database migration pull request: Tuesday
- Q1 headcount plan for the director: Wednesday 12:00
- Postmortem for last week's outage: Thursday

And 4 more musts, all in the week: performance reviews (Friday), monitoring contract comments (Friday), expenses and timesheets (Friday), contractor onboarding (Tuesday or Thursday).

## Your week

| Day | Morning | Afternoon |
| --- | --- | --- |
| Mon 7 Dec | *09:00-09:15 Team standup (fixed)*<br>09:15-12:15 Headcount plan | *12:30-13:30 Lunch (fixed, assumed)*<br>*14:00-15:00 Sprint planning (fixed)*<br>15:00-17:00 Migration PR review |
| Tue 8 Dec | *09:00-09:15 Team standup (fixed)*<br>09:15-10:15 Headcount plan<br>*11:00-12:00 1:1 with my manager (fixed)* | *12:30-13:30 Lunch (fixed, assumed)*<br>13:30-15:30 Contractor onboarding (to arrange)<br>15:30-17:30 Performance reviews |
| Wed 9 Dec | *09:00-09:15 Team standup (fixed)*<br>09:15-12:15 Outage postmortem | *12:30-13:30 Lunch (fixed, assumed)*<br>13:30-15:00 Performance reviews<br>*15:00-16:00 Architecture review (fixed)*<br>16:00-17:30 On-call runbook |
| Thu 10 Dec | *09:00-09:15 Team standup (fixed)*<br>*10:00-11:00 Product sync (fixed)*<br>11:00-12:30 Contract renewal comments | *12:30-13:30 Lunch (fixed, assumed)*<br>13:30-16:00 Performance reviews<br>16:00-17:30 On-call runbook |
| Fri 11 Dec | *09:00-09:15 Team standup (fixed)*<br>09:15-10:15 Expenses and timesheets<br>*11:00-11:30 Sprint demo (fixed)*<br>11:30-12:30 Q1 roadmap draft | |

Also this week, time not given: release freeze starts (Thursday).

## The arithmetic

| Day | Free | Planned | Spare |
| --- | --- | --- | --- |
| Mon | 6.25 | 5 | 1.25 |
| Tue | 6.25 | 5 | 1.25 |
| Wed | 6.25 | 6 | 0.25 |
| Thu | 6.25 | 5.5 | 0.75 |
| Fri | 3.25 | 2 | 1.25 |
| **Total** | **28.25** | **23.5** | **4.75** |

Planned 23.5 h plus does not fit 10 h equals 33.5 h of work. Spare kept: 4.75 h, at least 15% of 28.25 h free (4.24 h) rounded up to the half hour, 4.5 h.

## Start here

Monday 09:15-12:15: Q1 headcount plan for the director.

## Notes

- Assumed: the week is Monday 7 to Friday 11 December; a lunch hour 12:30-13:30 on the four 8.5-hour days (assumed); none on the 4-hour Friday.
- Estimates marked est. are mine; correct them and I will redo the week: headcount plan 4 h est., performance reviews 6 h est., PR review 2 h est., postmortem 3 h est., runbook 3 h est., contract comments 1.5 h est., roadmap 8 h est., expenses and timesheets 1 h est., backlog 3 h est. The contractor onboarding is 2 h, its set length.
- The contractor is in only on Tuesday and Thursday, so the onboarding is on Tuesday; it is held time "to arrange": I booked nothing.
- The headcount plan is due Wednesday at 12:00; both its blocks end before then.
- Rounding: the free hours are 28.25 h and the gap 5.25 h exactly; the headline rounds both half-way figures up, so 28.5 + 5.5 is half an hour more than 33.5. The table is exact.
- Check: the fixed commitments against your real calendar, and the "Does not fit" choices, which are yours to make.

## The plan as JSON (`plan-my-week/1`)

```json
{
  "format": "plan-my-week/1",
  "week_of": "2026-12-07",
  "working_hours": { "default": ["09:00", "17:30"], "fri": ["09:00", "13:00"] },
  "buffer_share": 0.15,
  "fixed": [
    { "day": "mon", "start": "09:00", "end": "09:15", "title": "Team standup" },
    { "day": "tue", "start": "09:00", "end": "09:15", "title": "Team standup" },
    { "day": "wed", "start": "09:00", "end": "09:15", "title": "Team standup" },
    { "day": "thu", "start": "09:00", "end": "09:15", "title": "Team standup" },
    { "day": "fri", "start": "09:00", "end": "09:15", "title": "Team standup" },
    { "day": "mon", "start": "12:30", "end": "13:30", "title": "Lunch", "assumed": true },
    { "day": "tue", "start": "12:30", "end": "13:30", "title": "Lunch", "assumed": true },
    { "day": "wed", "start": "12:30", "end": "13:30", "title": "Lunch", "assumed": true },
    { "day": "thu", "start": "12:30", "end": "13:30", "title": "Lunch", "assumed": true },
    { "day": "mon", "start": "14:00", "end": "15:00", "title": "Sprint planning" },
    { "day": "tue", "start": "11:00", "end": "12:00", "title": "1:1 with my manager" },
    { "day": "wed", "start": "15:00", "end": "16:00", "title": "Architecture review" },
    { "day": "thu", "start": "10:00", "end": "11:00", "title": "Product sync" },
    { "day": "fri", "start": "11:00", "end": "11:30", "title": "Sprint demo" }
  ],
  "events": [
    { "day": "thu", "title": "Release freeze starts" }
  ],
  "tasks": [
    { "id": "t1", "title": "Q1 headcount plan for the director", "hours": 4, "estimated": true, "due": "wed", "due_time": "12:00", "must": true },
    { "id": "t2", "title": "Performance review write-ups for three reports", "hours": 6, "estimated": true, "due": "fri", "must": true },
    { "id": "t3", "title": "Review the database migration pull request", "hours": 2, "estimated": true, "due": "tue", "must": true },
    { "id": "t4", "title": "Postmortem for last week's outage", "hours": 3, "estimated": true, "due": "thu", "must": true },
    { "id": "t5", "title": "Onboarding session with the new contractor", "hours": 2, "estimated": false, "due": null, "days": ["tue", "thu"], "must": true },
    { "id": "t6", "title": "Update the on-call runbook", "hours": 3, "estimated": true, "due": null, "must": false },
    { "id": "t7", "title": "Comment on the monitoring contract renewal", "hours": 1.5, "estimated": true, "due": "fri", "must": true },
    { "id": "t8", "title": "Q1 roadmap draft", "hours": 8, "estimated": true, "due": null, "must": false },
    { "id": "t9", "title": "Expense approvals and timesheets", "hours": 1, "estimated": true, "due": "fri", "on": "fri", "must": true },
    { "id": "t10", "title": "Clean up the team backlog", "hours": 3, "estimated": true, "due": null, "must": false }
  ],
  "blocks": [
    { "day": "mon", "start": "09:15", "end": "12:15", "task": "t1" },
    { "day": "mon", "start": "15:00", "end": "17:00", "task": "t3" },
    { "day": "tue", "start": "09:15", "end": "10:15", "task": "t1" },
    { "day": "tue", "start": "13:30", "end": "15:30", "task": "t5" },
    { "day": "tue", "start": "15:30", "end": "17:30", "task": "t2" },
    { "day": "wed", "start": "09:15", "end": "12:15", "task": "t4" },
    { "day": "wed", "start": "13:30", "end": "15:00", "task": "t2" },
    { "day": "wed", "start": "16:00", "end": "17:30", "task": "t6" },
    { "day": "thu", "start": "11:00", "end": "12:30", "task": "t7" },
    { "day": "thu", "start": "13:30", "end": "16:00", "task": "t2" },
    { "day": "thu", "start": "16:00", "end": "17:30", "task": "t6" },
    { "day": "fri", "start": "09:15", "end": "10:15", "task": "t9" },
    { "day": "fri", "start": "11:30", "end": "12:30", "task": "t8" }
  ],
  "does_not_fit": [
    { "task": "t8", "hours": 7, "move": "next week", "note": "Start the rest on Monday; nobody is waiting on it this week" },
    { "task": "t10", "hours": 3, "move": "next week", "note": "Or hand off to whoever runs the next backlog grooming" }
  ]
}
```
