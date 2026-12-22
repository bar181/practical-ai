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
2. Say "set me up" and answer its one message of questions, or fill in
   [`templates/my-week.md`](../templates/my-week.md) yourself: your hours, where you work (for public holidays), your fixed weekly meetings,
   your best focus time, the spare you keep, and how your estimates usually run. You get back one
   block, "My week set-up". Paste it into the same place as the instructions.

After that, this is enough:

```
Plan my week. To do: [your list, as rough as it is]
```

## What you can say

| You say | It does |
| --- | --- |
| Set me up | Asks for your hours, meetings and habits in one message, and gives back your set-up as one block |
| Plan my week | The full plan from your list and your saved set-up |
| Something came up: ... | Keeps what is done and your fixed meetings, replans from now, and shows only what moved |
| What should I do now? | The current or next block, the one after, and today's spare |
| Friday review | Planned against done, what carries over, one change worth saving, and a "Next week starts with" block |
| Plan next week | Plans from what carried over, then asks if anything is new |
| Remember: ... | Uses the change and shows your whole set-up as one block, for you to paste where the instructions live |

## Where your set-up and carry-over live

Two blocks carry your week from one chat to the next. The assistant writes both; you keep them.

| Block | Comes from | Keep it |
| --- | --- | --- |
| My week set-up | "Set me up" or "Remember: ..." | With the instructions: in the Project's or Gem's instructions or files, or a personal assistant's settings |
| Next week starts with | "Friday review" | Paste it as the first message of next week's chat, then say "plan next week" |

Some assistants also remember things between chats by themselves. The assistant is told never to
say "saved" unless a new chat will see it. To check, open a new chat and ask "what is my week
set-up?". If it does not know, paste the block.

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
[A simulated run](../quality-results/runs/2026-12-02-level-2-simulated/T1.md); the people and
the client are invented.

## Midweek: something came up

```
Something came up: it's Tuesday 11:00, the client needs an urgent fix today, about 3 hours
```

Only what has to move moves. Your meetings stay. Anything that no longer fits is listed with a
message you could send. [A simulated run](../quality-results/runs/2026-12-02-level-2-simulated/round-2/T2.md).

## Any time: what now

```
What should I do now?
```

One answer, not a new plan. [A simulated run](../quality-results/runs/2026-12-02-level-2-simulated/T3.md).

## Friday: review and carry over

```
Friday review. Done: board report, the client fix, expenses. Not done: the rest. The board report took 6 hours.
```

What got done against what was planned, the carry-over list, and one change your own numbers
support. It saves the change only if you say yes.
[A simulated run](../quality-results/runs/2026-12-02-level-2-simulated/T4.md).

---

**Plan my week guides:** [Level 1, instant](1-instant.md) · Level 2, business · [Level 3, engineers](3-engineers.md) ·
[Back to the README](../README.md)
