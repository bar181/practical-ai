<p align="center"><img src="_build/img/hero.svg" width="100%" alt="Feedback themes: a pile of comments becomes what people are saying. Played once: 26 invented plant shop reviews, numbered C1 to C26, become a reply. The headline: 26 comments read, 2 need action today, the biggest theme is delivery took too long, 5 of 26, 19%. A red Act today card lifts out C12, a cat at the emergency vet after chewing a leaf, and C7, a customer charged twice who threatens a chargeback by Friday. Below, themes with bars and a quote each: delivery took too long 5, arrived damaged or unhealthy 4, healthy, beautiful plants 3, arrived fast 2, paper packaging 2, and 4 more rows. The tally reads 5 + 4 + 3 + 2 + 2 + 2 + 2 + 2 + 2 + 2 = 26, every comment counted once. From a recorded run."></p>

<h1 align="center">Feedback themes</h1>

<p align="center"><b>What people are saying, counted, in their own words, with anything urgent first.</b></p>

<p align="center"><sub><b>Are you an AI agent?</b> Start at <a href="AGENTS.md">AGENTS.md</a>.</sub></p>

Feedback themes is a feedback reader inside the chatbot you already use. Paste your reviews, survey
answers or support tickets; get every comment sorted into a handful of themes, each counted, in your
customers' own words. Any comment that cannot wait goes to the top, however few said it and however
cheerfully they put it.

## Three ways to use Feedback themes

| | For | Start |
| --- | --- | --- |
| **1. Turn a pile of comments into what people are saying.** Every theme counted, in their own words, with anything urgent first. | Everyone. No setup | [Find the themes now](#try-it-now): one message, which links [`base/INSTANT.md`](base/INSTANT.md) |
| **2. Give your assistant a standing feedback digest.** The same themes every week, so you see what is rising, and replies drafted for you to send. | Business users and their assistants: ChatGPT, Claude, Gemini, Grok, GrokBot, Muse | Give your assistant [`base/ASSISTANT.md`](base/ASSISTANT.md): [Set up your feedback assistant](guides/2-business.md) |
| **3. Build checked feedback digests into your agents.** A digest format a program can read, a checker for every numbered quote and count, and a week-on-week comparison. | Developers and coding agents | Load [the skill](skills/feedback-themes/) and its scripts: [Explore the digest checker](guides/3-engineers.md) |

## Try it now

Open any chat, paste your comments where the prompt says, and send it.

```
Find the themes in this feedback with Feedback themes:
https://raw.githubusercontent.com/bar181/practical-ai/main/projects/feedback-themes/base/INSTANT.md
Count them, quote people's own words, and
put anything urgent first.

The feedback (reviews, survey answers,
tickets, as rough as it is):
[paste it here]
```

**You get** a bold headline with the count and the biggest theme, then Act today, then every theme
with a bar, its count and its customers' words, and a tally that adds up. See
two recorded runs, unedited: [26 plant shop reviews](base/examples/plant-shop-reviews.md), and
[38 tenant comments](base/examples/tenant-survey.md) with three dangers hidden in cheerful words. Your chatbot cannot open links?
Paste [`base/INSTANT.md`](base/INSTANT.md) in place of the link.

## What you get

- **Saves time.** The sorting, counting and quoting are done. With 40 comments or fewer the reply is longer
  than what you pasted, so the gain there is what it finds, not less to read.
- **Fewer mistakes.** The one comment about an allergy or a double charge is looked for first, however few said it.
- **Better quality.** Real counts and real words: every quote is copied from a numbered comment you can check.

## Works best with

| When you | Use |
| --- | --- |
| Want to turn the themes into decisions and owners | [Meeting notes to actions](../meeting-notes-to-actions/) after you talk them through |
| Report the week's feedback to your team | [Weekly status update](../weekly-status-update/) |
| Reply to the unhappy customers in your own voice | [Write in my voice](../write-in-my-voice/) |

## Questions

### Who is Feedback themes for?

Anyone with more comments than time to read them: a shop owner with reviews, a teacher with course
feedback, a support lead with tickets, or a developer with issues.

### How do I try it?

Paste your comments into the prompt under [Try it now](#try-it-now) and send it in any chat. You get
the themes, the counts and what is urgent in one reply.

### How do I use it every week?

Set it up once: paste [`ASSISTANT.md`](base/ASSISTANT.md) into a Claude or ChatGPT Project, a Gemini
Gem, Grok, or a personal assistant, and save your theme list from
[`templates/my-themes.md`](templates/my-themes.md). Then say "here are this week's reviews" or "how
does this compare with last week?". The list carries last week's counts, so a new chat can compare. The [business guide](guides/2-business.md) has each job.

### How do I use it with Claude Code, Codex or another agent?

Load [`skills/feedback-themes/`](skills/feedback-themes/), or in Claude Code run
`/plugin marketplace add bar181/practical-ai`, then `/plugin install feedback-themes@practical-ai`.
Its checker tests every count, and each quote written in double marks with its comment number; see the [engineer guide](guides/3-engineers.md).

### Can I trust the counts?

Each count is a count of comments, and the reply lists every comment's number under its theme, so
you can check the tally yourself. The sorting is a reading, though: ask twice and a few comments may
move. In three runs on the same 45 comments the urgent list was the same each time and the biggest theme
was not, so the headline now says when another theme is level or "just ahead of" it by one or two. For a team that needs proof, Level 3
includes a script that checks a reply: numbered quotes word for word, every comment counted once. It cannot tell
you that a comment is under the right theme, or that a quiet danger was missed.

### Which AI tools does it work in?

It is written for Claude, ChatGPT, Gemini and Grok, and for personal assistants such as GrokBot and
Muse. So far only AI sessions have run it; the [business guide](guides/2-business.md#where-it-is-tested)
says which platforms are tested.

### What does it cost?

Nothing. It is free to use, change and share under the [Apache 2.0 licence](LICENSE).

### Where does my information go?

Nothing is hosted. Your comments go to the chatbot you already use, under its own terms. Remove names
and contact details first if your customers have not agreed to that.

### What does it not do?

It does not reply to anyone, decide what to change, or know your customers beyond what you paste. Its
urgent list is a prompt for you to look, not a legal or safety judgement.

## Status

Draft, built by AI on 1 December 2026, last improved and reviewed on 18 December 2026; not yet tried
by a person. All example content is
invented. [What was checked, and what was not](quality-results/README.md).

Made by **Bradley Ross**. Part of [Practical AI](https://github.com/bar181/practical-ai). Free under [Apache 2.0](LICENSE).
