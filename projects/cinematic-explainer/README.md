<p align="center"><img src="_build/img/hero.svg" width="100%" alt="Cinematic Explainer, played once, from an invented bike shop's journey. A bike draws itself line by line at check-in, 10 minutes, with a line to say at the counter. A price bubble fills as the headline counts up to $85 for a standard service. A winding path of twelve stations lights up to the current stop. Then a Check yourself card: how long does check-in take? 10 minutes is marked right, with the quote from the handbook under it. The tally reads 38 figures on screen, 38 backed by a quoted fact, 6 quiz questions, each answer traced."></p>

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
If you cannot open the link, say so and ask me to paste the guide.
```

**You get** a playable page: a moving picture for every stop, a path or timeline that shows where
you are, a link for every stop, a facts panel that quotes the source of every figure, and a quiz
that shows the quote behind each answer. [A run on an invented clinic's notes](quality-results/runs/level-1-run-2.md).
And [a checked film](base/examples/harbour-lane-bikes/film/harbour-lane-bikes.mp4).

<p align="center"><img src="_build/img/demo-notes-after.webp" width="100%" alt="After one message: a dark player on step 7 of 10, Day 30: run the morning, made from ten lines of an invented dental clinic's notes for a new hire. A drawn sunrise beside an opening door, the headline 7:45, a tip to aim for the desk at 7:45, not the door at 8:00, a button for the 3 facts behind the stop, a timeline filled to Day 30, the controls with Check yourself (6), and the tally: 71 figures on screen, 71 backed by a quoted fact, 6 quiz questions, nothing open."></p>
<p align="center"><sub>Ten lines of an invented clinic's notes, after one message: 10 stops on a timeline, 71 figures, each quoted from the notes, and a 6-question quiz. Built by the engineer pipeline instead: <a href="base/examples/harbour-lane-bikes/">a bike's day at an invented shop</a>, and <a href="base/examples/cosmic-zoom/">Cosmic Zoom</a>, from the Planck length to the observable universe: an agent opened its sources, and the page shows where they disagree.</sub></p>

## What you get

- **Better quality.** A journey people remember: moving pictures, a line to use on the job, a quiz. One small file.
- **Fewer mistakes.** A number with no quoted fact behind it shows as "Not yet checked"; a quiz answer must come from its stop's facts. You still judge the sources.
- **Time saved.** One message for a first version, one line per change. Not yet timed.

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

A chatbot asked in one sentence makes a striking page, but with no source for its figures and nothing that checks them. Here every figure, and every quiz answer, is traced to quoted words, and a fixed rule checks that before you share. In a blind comparison an AI reviewer preferred this page, but only slightly: the plain page was still judged more striking.

### Which AI tools does it work in?

Written for Claude, ChatGPT and Gemini. Run so far only in fresh Claude sessions, by AI, on 23 and 24 December 2026.

### What does it cost?

Nothing. It is free to use, change and share under the [Apache 2.0 licence](LICENSE).

### Where does my information go?

Only to the chatbot you already use. Nothing is hosted, and the page makes no outside requests.

### Can it check the sources of figures I already have?

Yes, for an agent with web access. It lists every page to open and the figure to find on each, then takes back only quotes the agent reports copying from that page that hold the figure. When Cosmic Zoom's sources were opened, several gave another figure, NASA's Sun among them; each was flagged with the page's words, not fixed.

### Can I make a video of it?

Yes, with code and a browser. The recorder plays the real page and films it, with captions, chapters and
a credits card, so every "Not yet checked" mark stays on screen. Eight rules then check the film: every
stop shown in order, the marks and the draft stamp where the checker has them, every source credited. A
blind reviewer preferred a film a capable agent re-drew by hand, for its look: sharper, with quotes on
screen. Those are the next fixes.

### What does it not do?

It does not judge whether a source is reliable, read numbers written as words, or open web pages on its own: a person or an agent opens each source, and its source opener checks what they bring back. Its quiz rules match figures and words, not meaning, so read the quiz once. It never publishes.

## Status

Draft, built and reviewed by AI on 23, 24, 28, 29 and 30 December 2026 (milestone 5 of 5: the film recorder; its live platform tests need a person); not yet tried by a person. Level 1 ran in fresh AI sessions; Level 2 was simulated; Level 3's tests pass, AI agents opened Cosmic Zoom's sources, and the recorder filmed both examples. No person has watched a film. Example content is invented, except Cosmic Zoom's public science: 30 of its 87 figures are quoted from their pages, the rest say "Not yet checked". [What was checked, and what was not](quality-results/README.md).

Made by **Bradley Ross**. Part of [Practical AI](https://github.com/bar181/practical-ai). Free under [Apache 2.0](LICENSE).
