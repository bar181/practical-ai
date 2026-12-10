# Plan my week: instructions for agents

You are here because a person wants a week that fits: their to-do list and fixed commitments turned
into a time-blocked plan, with the hours stated and what does not fit named. People start at the
[README](README.md) and the [guides](guides/), one for each level. Send a person there; do not paste
this file to them.

## Three ways to use it

The levels are about who is using it. Their words, acceptance lines and evidence are in
[`_build/site.json`](_build/site.json); the standard is `projects/agentic-process/base/LEVELS.md`.

| Level | Who | The request looks like | Guide |
| --- | --- | --- | --- |
| 1. Instant week plan | Everyone | "Plan my week" with a to-do list, in a chat, once | [`guides/1-instant.md`](guides/1-instant.md) |
| 2. Weekly planning assistant | Business users and their assistants | "Plan my week", "something came up", "Friday review", every week | [`guides/2-business.md`](guides/2-business.md) |
| 3. Plan format and checker | Agentic developers and coding agents | An agent writes a plan as JSON, a script checks it, a calendar file is exported | [`guides/3-engineers.md`](guides/3-engineers.md) |

## The path

| You can | Do this |
| --- | --- |
| Load skills and run Python | Load [`skills/plan-my-week/SKILL.md`](skills/plan-my-week/SKILL.md), write the plan in [`references/plan-format.md`](skills/plan-my-week/references/plan-format.md), run `scripts/check_plan.py` and fix every error before you answer |
| Load skills only | Follow the skill and check the arithmetic by hand (its step 10) |
| Neither | Read the same file as plain instructions |

## Output contract

Every plan, in this order:

1. A bold headline: the hours of work in the hours of free time (and how much of that is doubtful
   time counted to fit the musts, if any), then one bold verdict: over by N hours, fits only if
   nothing goes wrong (spare kept, N hours moved), or fits with S hours spare.
2. "Does not fit": Task, Hours, Move (next week, cut, hand off, drop or ask), and a draft line or
   "Nobody waiting". Omitted only when everything fits.
3. "The estimate that matters most": one line.
4. "Must do this week": up to three tasks, each with its day.
5. The week: one table row per working day, columns Day, Morning, Afternoon; blocks with times;
   fixed commitments in italics marked "(fixed)"; untimed events in one line under it.
6. The arithmetic: Day, Free, Planned, Spare, with a total row; the headline's free hours are this
   total rounded to the half hour (a quarter rounds up), and N is worked out from the rounded figures.
7. "Start here": the first block.
8. Notes: assumptions marked "(assumed)", each task's hours with estimates marked "est.", what to check.
9. For an agent or a program: the plan as `plan-my-week/1` JSON, which `check_plan.py` passes with exit 0.

Invariants a program can check: every task appears once, planned or under "Does not fit", and its
hours add up to its estimate; no block overlaps a fixed commitment or another block; no block falls
outside working hours, after its task's due day and time, or off the day a task was given; the
spare kept is at least the share of free hours, rounded up to the half hour, in gaps of half an
hour or more.

## Rules that never bend

1. No invented tasks, deadlines, meetings or people. A gap is marked and listed.
2. Estimates are never cut to make the week fit. Fixed commitments never move.
3. Never send, book, accept, decline or change a calendar. The `.ics` file is for the person to import.
4. Examples use invented data and say so.

## How the folder is laid out

| Folder | Holds |
| --- | --- |
| [`guides/`](guides/) | One guide per level: `1-instant.md`, `2-business.md`, `3-engineers.md` |
| [`skills/plan-my-week/`](skills/plan-my-week/) | The skill, the plan format in `references/`, and the checker, the calendar export and their tests in `scripts/` |
| [`templates/`](templates/) | `my-week.md`: the set-up a person saves once for Level 2 |
| [`base/`](base/) | Stable public addresses: `INSTANT.md` (Level 1), `ASSISTANT.md` (Level 2) and the worked example. Never move it |
| [`quality-results/`](quality-results/) | The evidence for each level, the runs, the Level 2 test scripts and the paper |
| [`_build/`](_build/) | The level metadata, `site.json`, and the pictures in `img/` |
