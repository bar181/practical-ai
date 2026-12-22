<p align="center"><img src="_build/img/hero.svg" width="100%" alt="Plan my week: a realistic week from your to-do list, with what does not fit named. Played once: a rough to-do list of eleven lines from an invented bakery turns into a week from Monday to Friday, with fixed commitments in grey and work blocks in the free time. A bar compares 23 hours of work with 26 free hours. The verdict: it only fits if nothing goes wrong, with 4 hours kept spare and 1 hour moved. Does not fit: fix the leaking tap, hand off, with a message ready. The estimate that matters most: the grant. From a recorded run."></p>

<h1 align="center">Plan my week</h1>

<p align="center"><b>A realistic week from your to-do list, with what does not fit named.</b></p>

<p align="center"><sub><b>Are you an AI agent?</b> Start at <a href="AGENTS.md">AGENTS.md</a>.</sub></p>

Plan my week is a weekly planner inside the chatbot you already use. Paste your to-do list and
fixed commitments; get your hours of work against your free hours, a week blocked out around your
meetings, and a plain list of what will not fit, each with a choice and a message ready. No more
Monday shuffle or Friday surprise.

## Three ways to use Plan my week

| | For | Start |
| --- | --- | --- |
| **1. Turn your to-do list into a week that fits.** See your real hours, your week blocked out and what has to give. | Everyone. No setup | [Plan this week now](#try-it-now): one message, which links [`base/INSTANT.md`](base/INSTANT.md) |
| **2. Give your assistant a standing Monday plan.** Plan on Monday, replan when something comes up, review on Friday. | Business users and their assistants: ChatGPT, Claude, Gemini, Grok, GrokBot, Muse | Give your assistant [`base/ASSISTANT.md`](base/ASSISTANT.md): [Set up your weekly planner](guides/2-business.md) |
| **3. Build checked week plans into your agents.** A plan format a program can read, a checker for the hours, and a calendar file export. | Developers and coding agents | Load [the skill](skills/plan-my-week/) and its scripts: [Explore the plan checker](guides/3-engineers.md) |

## Try it now

Open any chat, paste your to-do list where the prompt says, and send it.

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

**You get** your hours of work against your free hours and a verdict first, then what does not fit
with a move for each, then your week as a table. See [a recorded run, unedited](base/examples/bakery-week.md).
Your chatbot cannot open links? Paste [`base/INSTANT.md`](base/INSTANT.md) in place of the link.

## What you get

- **Fewer surprises.** The overload shows on Monday, as a number, not on Friday as a missed deadline.
- **Nothing lost.** Every task lands in a block or on the "does not fit" list, with its hours.
- **Saves time.** The Monday shuffle in one message; a replan in one line when the week changes.

## Works best with

| When you | Use |
| --- | --- |
| Have meeting notes full of new actions | [Meeting notes to actions](../meeting-notes-to-actions/) first, then plan |
| Need to tell people what got done | [Weekly status update](../weekly-status-update/) on Friday |
| Keep making the same planning mistake | [Learnings database](../learnings-database/) |

## Questions

### Who is Plan my week for?

Anyone with more to do than time: an owner, a manager, a student or a developer.

### How do I try it?

Paste your to-do list into the prompt under [Try it now](#try-it-now) and send it in any chat. You
get the hours, the week and what does not fit in one reply.

### How do I use it every week?

Set it up once: paste [`ASSISTANT.md`](base/ASSISTANT.md) into a Claude or ChatGPT Project, a Gemini
Gem, Grok, or a personal assistant, and fill in [`templates/my-week.md`](templates/my-week.md). Then
say "plan my week", "something came up" or "Friday review". The [business guide](guides/2-business.md)
has each job.

### How do I use it with Claude Code, Codex or another agent?

Load [`skills/plan-my-week/`](skills/plan-my-week/), or in Claude Code run
`/plugin marketplace add bar181/practical-ai`, then `/plugin install plan-my-week@practical-ai`. Its
checker and calendar export run in any pipeline; see the [engineer guide](guides/3-engineers.md).

### Does it change my calendar?

No. It never books, moves, accepts or declines anything. Level 3 can write a calendar file that you
import yourself.

### Which AI tools does it work in?

It is written for Claude, ChatGPT, Gemini and Grok, and for personal assistants such as GrokBot and
Muse. So far only AI sessions have run it; the [business guide](guides/2-business.md#where-it-is-tested)
says which platforms are tested.

### What does it cost?

Nothing. It is free to use, change and share under the [Apache 2.0 licence](LICENSE).

### Where does my information go?

Nothing is hosted. Your list goes to the chatbot you already use, under its own terms.

### What does it not do?

It does not decide what to drop: it suggests, you choose. Its hours are estimates marked "est."
until you correct them. It does not know your real calendar unless you paste it.

## Status

Draft, built by AI on 30 November 2026 and reviewed by AI on 30 November and 2, 3, 4, 7, 8, 9, 10, 11, 14 and 15 December 2026, with
a public holiday rule added and run on 21 December, and Levels 1 to 3 run and reviewed again on 22
December; not yet tried by a person. All example content
is invented. [What was checked, and what was not](quality-results/README.md).

Made by **Bradley Ross**. Part of [Practical AI](https://github.com/bar181/practical-ai). Free under [Apache 2.0](LICENSE).
