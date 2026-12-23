<p align="center"><img src="_build/img/hero.svg" width="100%" alt="Cinematic Explainer: a dark stage plays three stops of a journey. A booking on a phone, a bike at check-in, then a speech bubble with a tick for the customer's yes. Each stop shows its headline figure, a ruler marker slides along twelve ticks, and a tally counts up to 31 of 31 figures traced to a quoted source."></p>

<h1 align="center">Cinematic Explainer</h1>

<p align="center"><b>A big idea, played like a film, with a source behind every figure.</b></p>

<p align="center"><sub><b>Are you an AI agent?</b> Start at <a href="AGENTS.md">AGENTS.md</a>.</sub></p>

Cinematic Explainer is a tool that turns a big idea, a process or your own notes into a short journey people
play like a film and step through like a slideshow, in one page. Every number on screen shows
the words it came from, and a fixed rule checks each one against its quote. The wow, without
invented facts.

## Three ways to use Cinematic Explainer

| | For | Start |
| --- | --- | --- |
| **1. Turn a topic or your notes into a film people can step through.** One message, one playable page, and every figure shows where it came from. | Everyone. No setup | [Make one now](#try-it-now): one message, which links [`base/INSTANT.md`](base/INSTANT.md) |
| **2. Give your assistant a studio for checked explainers.** Onboarding, training and product walkthroughs, made once and updated one stop at a time. | Business users, trainers and teachers, and their assistants | Give your assistant [`base/ASSISTANT.md`](base/ASSISTANT.md): [Explore the recurring jobs](guides/2-business.md) |
| **3. Build checked explainers into your agents.** A journey format, a checker that gives the same verdict every time, and a builder that writes one page. | Developers and coding agents | Load [the skill](skills/cinematic-explainer/): [Explore the pipeline](guides/3-engineers.md) |

## Try it now

Send this in Claude, ChatGPT or Gemini, with your topic or your notes in place of the brackets.

```
Make a cinematic explainer with this guide:
https://raw.githubusercontent.com/bar181/practical-ai/main/projects/cinematic-explainer/base/INSTANT.md
About: [your topic, or "the notes above"]
For: [who will watch it]
```

**You get** a page with a title screen, a picture for every stop, a camera that moves between them,
play and step controls, a link for every stop, and a facts panel that quotes the source of every
figure. [A run on an invented coffee shop's notes](quality-results/runs/level-1-run-1.md).

<p align="center"><img src="_build/img/demo-notes-after.webp" width="100%" alt="After one message: a dark player on stop 3 of 11, Dial-in, made from ten lines of invented café notes. A drawn cup on a scale beside a stopwatch, the headline 18 g in, 36 g out, a card saying the shot weighs 2 times the dose and should run 27 to 32 seconds, a button for the 2 facts behind the stop, a ruler, the player controls and a strip of all 11 stops."></p>
<p align="center"><sub>Ten lines of an invented café's notes, after one message: 11 stops, 55 figures, each quoted from the notes. Built by the engineer pipeline instead: <a href="base/examples/harbour-lane-bikes/">a bike's day at an invented shop</a>.</sub></p>

## What you get

- **Better quality.** A journey people remember, not a wall of text. Pictures are drawn in code, so the page is one small file.
- **Fewer mistakes.** A number with no quoted fact behind it is shown as "Not yet checked". The check reads quotes; you still judge the sources.
- **Time saved.** One message for a first version; one line to change a stop. Not yet timed.

## Works best with

| When you | Use |
| --- | --- |
| Need the words in the right tone first | [Tone Studio](../tone-studio/) |
| Need sources compared and checked | [Research brief](../research-brief/) |
| Want to score the result | [Rubric reviewer](../rubric-reviewer/) |
| Want a different look for a page | [Artifact Studio](../artifact-studio/) |

## Questions

### Who is Cinematic Explainer for?

Anyone who explains something big: trainers, teachers, managers onboarding staff, and engineers who generate explainers in a pipeline.

### How do I try it?

Send the prompt under Try it now with your topic or your notes, and a playable page comes back with a note of what was checked.

### How do I use it every week?

Paste [`base/ASSISTANT.md`](base/ASSISTANT.md) into a Claude or ChatGPT Project or a Gemini Gem once. Then ask "make an explainer of our returns process" or "change step 4 to 15 minutes".

### How do I use it with Claude Code, Codex or another agent?

Install the skill as a plugin or copy [`skills/cinematic-explainer/`](skills/cinematic-explainer/). Its checker and builder run with Python's standard library; [AGENTS.md](AGENTS.md) gives the contract.

### What makes it different from asking a chatbot for an explainer?

A chatbot asked in one sentence makes a striking page, but with no source for its figures and nothing that checks them. Here every figure is traced to quoted words, and a fixed rule checks that before you share.

### Which AI tools does it work in?

Written for Claude, ChatGPT and Gemini. Run so far only in fresh Claude sessions, by AI, on 23 December 2026.

### What does it cost?

Nothing. It is free to use, change and share under the [Apache 2.0 licence](LICENSE).

### Where does my information go?

Only to the chatbot you already use. Nothing is hosted, and the page makes no outside requests.

### What does it not do?

It does not judge whether a source is reliable, read numbers written as words, or open web pages on its own: a person or an agent opens each source. It never publishes.

## Status

Draft, built and reviewed by AI on 23 December 2026; not yet tried by a person. Level 1 ran in fresh AI sessions; Level 2 was simulated; Level 3's tests pass. All example content is invented. [What was checked, and what was not](quality-results/README.md).

Made by **Bradley Ross**. Part of [Practical AI](https://github.com/bar181/practical-ai). Free under [Apache 2.0](LICENSE).
