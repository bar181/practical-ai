# Agentic Process: a builder in your assistant

> Your assistant keeps the method, so every new job you hand it becomes a tool built the same proper way.

- **For:** business users, and the assistant that works for them: Claude, ChatGPT, Gemini, Grok, or a personal assistant such as GrokBot or Muse.
- **You need:** an assistant that keeps standing instructions or files.
- **Tested in:** not yet. The method itself ran in fresh Claude sessions; no one has set it up in an assistant and recorded it.

## Set it up once

| Your assistant | Add [`base/PROCESS.md`](../base/PROCESS.md) to |
| --- | --- |
| Claude | A Project's instructions or files |
| ChatGPT | A Project's or a GPT's instructions or knowledge |
| Gemini | A Gem's instructions or knowledge |
| Grok | Its custom instructions, or a project where it offers one |
| GrokBot, Muse or another personal assistant | Wherever it keeps standing instructions or files |

## What you can say

| You say | It does |
| --- | --- |
| "Turn this job into a tool" | Writes the five-line spec, the instructions, an example and a short test |
| "Test my tool" | Gives the test messages to run in a new chat, and what a pass looks like |
| "It got this wrong: fix the tool" | Changes the instructions and adds the case to the test |

## What it has built

Three tools came from this method: [Document to action brief](../../document-to-action-brief/),
[a decision brief](../base/examples/decision-support/) and [a learning log](../base/examples/learning-log/).
Each has its own example and checks. The companies and numbers in them are invented.

## Before you rely on a tool

- Its test ran in a new chat, and it caught the mistake it is meant to catch.
- Its example is a real result, not one written by hand.
- The person who receives its result could act on the first screen as it is.

---

**Agentic Process guides:** [Level 1, instant](1-instant.md) · Level 2, business · [Level 3, engineers](3-engineers.md) · [Gists](gists.md) · [Visuals](visuals.md) ·
[Back to the README](../README.md)
