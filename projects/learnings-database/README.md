<p align="center"><img src="_build/img/app-icon.svg" width="104" alt="Learnings database icon: a ruled page with a tick"></p>

<h1 align="center">Learnings database</h1>

<p align="center"><b>Stop making the same mistake twice.</b><br>
A lessons-learned log your AI keeps for you, in the chatbot you already use.</p>

<p align="center">
  <a href="#try-it-now"><img src="_build/img/btn-try.svg" height="48" alt="Try it with one prompt"></a>
  &nbsp;
  <a href="#use-it-every-week"><img src="_build/img/btn-save.svg" height="48" alt="Use it every week"></a>
</p>

<p align="center"><b>Free</b> &nbsp;·&nbsp; <b>No setup</b> &nbsp;·&nbsp; <b>Your log stays in your own file</b><br><b>Tested in Claude</b> &nbsp;·&nbsp; <b>In use by other people</b></p>

<p align="center">
  <img src="_build/img/how-it-works.svg" width="620" alt="How it works in three steps: say log that with what happened and what you expected; get one filed row with the lesson as an instruction, saved after your yes, or a repeat counted; before similar work, the rules you accepted come back. The AI files and finds. You accept the rules.">
</p>

Learnings database is a free lessons-learned log your AI keeps for you, in the chatbot you already use. Say what happened and what you expected, and you get one filed lesson. Before similar work, say before I start and the rules that apply come back. Repeats are counted, not copied.

You fix the same things again and again: the email with last year's dates, the quote with no
expiry, the price list that drops a line. Your chatbot forgets, and so does the team. This keeps
each lesson once, as a rule you can follow, and puts it back in front of you before you start
similar work.

- **One sentence in, one filed lesson out.** Say what happened and what you expected. You get one
  row, filed by area (marketing, sales, finance and seven more), with the lesson written as an
  instruction: "When ..., do ...".
- **Repeats are counted, not copied.** It checks your log first. A lesson already there gets its
  count raised, so you can see what keeps going wrong and fix the cause.
- **The rules come back when they matter.** Say "before I start" and get the rules that apply.
- **You stay in charge.** It asks before saving anything, and a lesson becomes a rule only when you
  accept it at a five-minute weekly review.

**Think of it as** a ship's log: one line each time the crew hits a rock or finds a faster channel,
read by the next crew before they sail.

<a name="try-it-now"></a>

## Get started: try it now

Paste this into Claude, ChatGPT or the AI tool you use (tested so far in Claude only). Change the
last line to something that went wrong for you this week. If your AI cannot open the link, use the
Raw steps under the box.

```
Read the instructions at this link and follow them for the rest of this chat:
https://raw.githubusercontent.com/bar181/practical-ai/main/projects/learnings-database/base/SKILL.md

log that: the email about our holiday opening hours went out with last year's dates. I expected this year's dates.
```

**Your AI says it cannot open the link?** Open [`base/SKILL.md`](base/SKILL.md), press **Raw**
(the button that shows plain text), copy all of it into a new chat, then add your "log that" line.

**You get back** the lesson as one row, with what it checked. Say "yes, give me the updated file"
to keep it. The first time, it also gives you the starter spreadsheet.

<p align="center">
  <img src="_build/img/example-reply.webp" width="440" alt="A real reply from a test: the message log that, the email went out with last year's dates; the reply is one CSV line and a table: kind error, area marketing, project newsletter, lesson type check, rule When reusing a past email, check every date in the body against this year's calendar before it is sent, status proposed, seen 1; then a repeat check that names a close row">
</p>
<p align="center"><sub>A real, unedited reply from a fresh Claude session in testing, with some rows hidden. Invented data.
<a href="base/examples/logging-a-lesson.md">The whole reply</a>.</sub></p>

## What to say

| You say | You get |
| --- | --- |
| `log that: [what happened]. I expected [what you expected].` | One row, or "this is a repeat of L-9" with its count raised |
| `before I start [the work]` | Up to five rules you accepted, ready to paste into the next chat |
| `weekly review` | The new rows, each with a suggestion: accept, merge or retire (stop using it). You decide |

<p align="center">
  <img src="_build/img/before-i-start.webp" width="440" alt="A real reply from a test: before I start the price update on the company website; two accepted rules come back, L-5 name the file and leave everything else as it is, and L-11 update the price page and the quote template together, in a block ready to paste">
</p>
<p align="center"><sub>"Before I start": a real, unedited reply from a fresh Claude session in testing. Invented data.</sub></p>

## Use it every week

Pick the level that fits. The columns are the same in all three, so you can move up later.

| Level | What it is | Set up |
| --- | --- | --- |
| **1. A link** | The prompt above in any chatbot, and the [starter spreadsheet](base/template/learnings.xlsx) | None |
| **2. Saved once** | Save the instructions once in a Claude or ChatGPT project, or as a Claude plugin, so every chat already knows them. [The steps](level-2-files/README.md) | About five minutes |
| **3. Your team** | One shared log for your team in Supabase, a free online database. Set it up by pasting one file, then connect it to Claude or ChatGPT. [The steps](level-3-files/README.md) | About fifteen minutes (an estimate) |

<p align="center">
  <img src="_build/img/the-log.webp" width="620" alt="The starter spreadsheet with invented rows: columns id, kind, area, project, rule, status and seen; for example L-1, error, sales, kitchen-renovations, When sending a quote, put a valid-until date of 30 days on the first page, accepted, seen 3">
</p>
<p align="center"><sub>The starter spreadsheet: 7 of its 18 columns, with invented examples.</sub></p>

## Works best with

Each tool works alone. For more advanced use, pair it with:

| Tool | Why |
| --- | --- |
| [Meeting notes to actions](../meeting-notes-to-actions/) | Log what a meeting got wrong, and get the rule back next time. |
| [Agentic Process](../agentic-process/) | The learning log it grew from, and the method to build your own tools. |

## For your agents

Everything an AI agent needs is in this folder, written for it, not for you.

| File | What it holds |
| --- | --- |
| [AGENTS.md](AGENTS.md) | Start here: the path from a request to the result, the rules, and where every file is |
| [`base/SKILL.md`](base/SKILL.md) | The skill, in the open Agent Skills format: works pasted into a chatbot, or loaded by Claude Code, Codex or another agent |
| [`llms.txt`](../../llms.txt) | The index of every tool, for an agent that is handed one link |

## Questions

### What is Learnings database?

Learnings database is a free lessons-learned log your AI keeps for you, in the chatbot you already use. Say what happened and what you expected, and you get one filed lesson. Before similar work, say before I start and the rules that apply come back. Repeats are counted, not copied.

### Who is Learnings database for?

It is for a business owner, manager or builder who works with a chatbot every day and keeps fixing the same things: the email with last year's dates, the quote with no expiry, the price list that drops a line.

### How do I try it?

Copy the prompt under [Get started: try it now](#get-started-try-it-now) into Claude, ChatGPT or Gemini and send it. You get the lesson back as one row. Say yes, give me the updated file to keep it.

### How do I use it with Claude Code, Codex or another agent?

Point your agent at [AGENTS.md](AGENTS.md) in this folder. It says which file to load, [`base/SKILL.md`](base/SKILL.md), and where the examples and tests are. An agent handed a single link can start from [`llms.txt`](../../llms.txt), the index of every tool.

### What does it not do?

- It stores nothing itself: your log lives in your own spreadsheet, folder or database.
- It is not a wiki or a knowledge base.
- It never makes a lesson a rule without your yes.

### How is it different from my chatbot's memory?

Memory keeps facts about you, automatically. This keeps rules for the work, counted so you can see
what repeats, and used only after you accept them. It is the learning side only: not a wiki, a
knowledge base or a note-taking app.

### Where is my data?

In your own spreadsheet, folder or Supabase project. Nothing is stored by this project. When you
attach the log to a chat, the chatbot's company handles it like anything else you send there. Names
and contact details are replaced with [removed], and rows about clients or money are marked
sensitive and kept out of anything you paste elsewhere. Check each row before you keep it.

### What does it cost?

Nothing beyond the chatbot you already use. For level 3, Supabase's free plan should hold a team's
log of a few thousand rows (an estimate, not yet tried).

### Which chatbots does it work in?

It is written for any chatbot that can open a link or take a pasted file. It has been tested in
Claude only. ChatGPT, Gemini and others have not been tried yet.

## Status

**19 November 2026. Built by its author and tested with fresh Claude sessions on invented data.**
**Users:** In use by people other than the author, from business owners to agentic developers (reported by Bradley, 22 November 2026); their results are not recorded here yet. It filed 40 of 40 test lessons in the right area and passed 11 of 11
behaviour checks, including repeats, private details and a row that tries to give the AI orders.
**Not yet tried:** the link prompt with the live link,
ChatGPT and a real Supabase project. [The evidence](quality-results/README.md).

**Using an AI agent?** An agent that works in a folder can set the whole log up from the
[idea file](level-2-files/gist/learnings-log.md). **Are you an AI agent?** Read [AGENTS.md](AGENTS.md).

## About Bradley Ross

<img src="_build/img/bradley-ross-avatar.webp" width="110" alt="Cartoon avatar of Bradley Ross with a small friendly robot">

Created by **Bradley Ross**, who builds and teaches practical AI. Part of
[Practical AI](../../README.md). The step-by-step guide: [the explainer page](../../docs/reports/learnings-database.html).
The plan and research: [`workshop/plans/learning-system/`](../../workshop/plans/learning-system/README.md).
[linkedin.com/in/bradaross](https://www.linkedin.com/in/bradaross/)

Licence: [Apache 2.0](LICENSE).
