# Agentic Process: your first tool in one conversation

> One message in the chatbot you already use turns a job you keep re-explaining into a tool: instructions you save, an example and a short test.

## Try it now

1. Open a new chat in Claude, ChatGPT or Gemini.
2. Copy the prompt below, change the job, who uses the result and the mistake it must catch, and send it.
3. Save what comes back. Next week, paste the instructions into a new chat with that week's input.

```
Act as my agentic engineer. Use the method at
https://raw.githubusercontent.com/bar181/practical-ai/main/projects/agentic-process/base/PROCESS.md
to help me turn a job I repeat into a tool
I can reuse.

The job: every Monday I turn our team's
meeting notes into a list of actions.
Who uses the result: me, in ChatGPT, then
I email the list to the team.
The mistake it must catch: actions that
nobody agreed to own, or with no date.

Ask me for anything missing in one message.
Then write the tool as one instruction file
I can paste into a new chat, an example,
and a short test I can run to check it works.
```

## What comes back

Three things: one instruction file you paste into a new chat, a worked example, and a short test to
run before you rely on it. The tool asks for missing input once, and it is built to catch the
mistake you named.

## Check before you use it

- Run the test in a new chat, as the reply says. Does it catch the mistake you named?
- Read the first screen of the example as the person who receives it would. Would they use it as it is?
- Nothing in it should be invented. Anything assumed is listed.

## If something goes wrong

| You see | Do this |
| --- | --- |
| "I cannot open links" | Open [`base/PROCESS.md`](../base/PROCESS.md), copy all of it, and paste it in place of the link |
| It asks you several questions | Answer once, in one message; the method asks for what is missing in one reply |
| It wrote the example itself | That is expected in one chat: run the test in a new chat to get a real result |

---

**Agentic Process guides:** Level 1, instant · [Level 2, business](2-business.md) · [Level 3, engineers](3-engineers.md) · [Gists](gists.md) · [Visuals](visuals.md) ·
[Back to the README](../README.md)
