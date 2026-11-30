# Plan my week: Weekly planning assistant

> Plan on Monday, replan when something comes up, review on Friday. Set it up once.

- **For:** business users and their assistants: ChatGPT, Claude, Gemini, Grok, GrokBot, Muse.
- **You need:** an assistant that keeps instructions (a Project, a Gem or a personal assistant), and
  your to-do list each week.
- **Tested in:** no platform yet. An AI session followed the test scripts outside any app
  (simulated). See [where it is tested](#where-it-is-tested).

## Set it up once

1. Paste [`ASSISTANT.md`](../base/ASSISTANT.md) into a Claude or ChatGPT Project, a Gemini Gem, Grok,
   or a personal assistant's standing instructions, and add the skill,
   [`SKILL.md`](../skills/plan-my-week/SKILL.md), as a file or knowledge if it takes files.
2. Fill in [`templates/my-week.md`](../templates/my-week.md): your hours, your fixed weekly meetings,
   your best focus time, the spare you keep, and how your estimates usually run. Paste it into the
   same place, or into the first chat and say "remember this".

After that, this is enough:

```
Plan my week. To do: [your list, as rough as it is]
```

## What you can say

| You say | It does |
| --- | --- |
| Plan my week | The full plan from your list and your saved set-up |
| Something came up: ... | Keeps what is done and your fixed meetings, replans from now, and shows only what moved |
| What should I do now? | The current or next block, the one after, and today's spare |
| Friday review | Planned against done, what carries over, and one change worth saving |
| Plan next week | Starts from what carried over, and asks once if anything is new |
| Remember: ... | Updates your set-up and shows it |

## Where it is tested

| Platform | Written for | Tested |
| --- | --- | --- |
| Claude | Yes | Simulated: an AI session followed the test scripts outside the app. Not yet run in the app |
| ChatGPT | Yes | Not tested |
| Gemini | Yes | Not tested |
| Grok | Yes | Not tested |
| GrokBot | Yes | Not tested |
| Muse | Yes | Not tested |

The test scripts a person runs on each platform: [`level-2-tests.md`](../quality-results/level-2-tests.md).

## Pick your job

| You want | Go to |
| --- | --- |
| A plan for the week ahead | [Monday: plan the week](#monday-plan-the-week) |
| To fit in something urgent | [Midweek: something came up](#midweek-something-came-up) |
| To know what to do next | [Any time: what now](#any-time-what-now) |
| To close the week | [Friday: review and carry over](#friday-review-and-carry-over) |

## Monday: plan the week

```
Plan my week. To do: board report for Rosa due Thursday (about 4 hours), Fernhill proposal revisions, hire interviews x3, expenses, update the project tracker
```

It uses your saved hours and meetings, applies your estimate correction and shows both figures, and
tells you first how many hours of work you have against how many are free.
[A simulated run](../quality-results/runs/2026-11-30-level-2-simulated/round-2/T1.md); the people and
the client are invented.

## Midweek: something came up

```
Something came up: it's Tuesday 11:00, the client needs an urgent fix today, about 3 hours
```

Only what has to move moves. Your meetings stay. Anything that no longer fits is listed with a
message you could send. [A simulated run](../quality-results/runs/2026-11-30-level-2-simulated/round-2/T2.md).

## Any time: what now

```
What should I do now?
```

One answer, not a new plan. [A simulated run](../quality-results/runs/2026-11-30-level-2-simulated/round-2/T3.md).

## Friday: review and carry over

```
Friday review. Done: board report, the client fix, expenses. Not done: the rest. The board report took 6 hours.
```

What got done against what was planned, the carry-over list, and one change your own numbers
support. It saves the change only if you say yes.
[A simulated run](../quality-results/runs/2026-11-30-level-2-simulated/round-2/T4.md).

---

**Plan my week guides:** [Level 1, instant](1-instant.md) · Level 2, business · [Level 3, engineers](3-engineers.md) ·
[Back to the README](../README.md)
