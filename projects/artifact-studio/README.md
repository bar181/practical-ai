<p align="center"><img src="_build/img/app-icon.svg" width="96" alt="Artifact Studio icon: a page with a picture, three lines and a spark"></p>

<h1 align="center">Artifact Studio</h1>

<p align="center"><b>Designer-quality reports, made by you.</b><br>
Paste your notes into your chatbot. Get back a page, a deck or a report that looks designed.</p>

<p align="center">
  <a href="https://bar181.github.io/practical-ai/tools/artifact-studio/#demo"><img src="_build/img/btn-demo.svg" height="48" alt="See the live demo"></a>
  &nbsp;
  <a href="#try-it-now"><img src="_build/img/btn-try.svg" height="48" alt="Try it with one prompt"></a>
</p>

<p align="center"><b>Free</b> &nbsp;·&nbsp; <b>No setup</b> &nbsp;·&nbsp; <b>Your own chatbot</b> &nbsp;·&nbsp; <b>Tested in Claude</b></p>

<p align="center">
  <img src="_build/img/before-plain.webp" width="30%" alt="Animated phone capture of the plain version: a white Markdown document titled AI as a Smart Intern, with headings, bullet lists and two small tables, scrolling top to bottom">
  <img src="_build/img/scroll-lesson.webp" width="30%" alt="Animated phone capture of the teaching page, Treat AI like a smart intern: a robot clip, a vague brief against a full brief in tabs, frosted cards over painted scenes, the word Launch filled with a picture, and check-yourself questions">
  <img src="_build/img/scroll-story.webp" width="30%" alt="Animated phone capture of the same lesson as a story: a dark candlelit page that opens on Monday, 8:40 a.m. Your desk, then story beats that arrive as you scroll, the robot clip, a glowing scroll, the word Launch and the guide card">
</p>
<p align="center"><sub><b>Without Artifact Studio</b> &nbsp;·&nbsp; <b>With it:</b> a lesson &nbsp;·&nbsp; <b>With it:</b> the same lesson as a story<br>
One lesson, written once. The facts are the same in all three. Only the design changes.</sub></p>

## What you get

- **A page that looks designed.** Photos, motion and a story that unfolds as you scroll.
- **Your facts only.** Nothing is invented. A gap is marked `[needs: ...]`, not guessed.
- **Minutes, not hours.** About five minutes for a page that takes an hour or more by hand. That is
  an estimate, not a measurement.

<p align="center"><img src="_build/img/how-it-works.svg" width="760" alt="How Artifact Studio works, played once. One: your notes, four plain lines from an invented landscaping company. Two: it designs the page, choosing a look and a voice, photo effects and motion. Three: a designed page on a phone, with a picture, October revenue of 84,200 dollars, a bar chart that grows and the van decision due 5 December. Same facts, now it looks designed. You check it, then you share it."></p>

## Try it now

Copy this into your chatbot. Keep the sample notes, or paste your own.

```
Make my information look stunning. Use
the Artifact Studio design guide at
https://raw.githubusercontent.com/bar181/practical-ai/main/projects/artifact-studio/base/AI-INSTRUCTIONS.md
Make it a scrolling keynote page: huge
numbers that count up, a chart that
draws itself as I scroll, and my photo
as a slow pan and zoom. No photo? Use a
line drawing that draws itself.

My information:
- We are a landscaping company with
  two crews
- October revenue $84,200.
  September was $71,500
- Jobs completed: 23 in October,
  19 in September
- Quotes that became jobs: 46%,
  up from 38%
- Need to decide about a second van
  by 5 December

Who reads it: my business partner,
on her phone.
```

**You get** a scrolling page like [this one](https://bar181.github.io/practical-ai/artifact-studio/try-it-keynote.html).
A fresh Claude session made it from this prompt and one photo, in one try, unedited. Before you
share, check every number against your notes.

## Get started: pick your guide

| You are | Open | You will |
| --- | --- | --- |
| New to this | [**Quick start**](guides/1-quick-start.md) | See the demo, then make your first page. One minute, no setup |
| A business user, in a chatbot | [**Business guide**](guides/2-business.md) | Follow six everyday jobs step by step: a report, a brief, a keynote, a story, photo effects, your brand |
| An agentic engineer, in a coding agent | [**Engineer guide**](guides/3-engineers.md) | Install the skill, connect the MCP server and read the output contract |

See everything it can make, live in your browser:
[the showcase](https://bar181.github.io/practical-ai/artifact-studio/showcase.html) and
[the components](https://bar181.github.io/practical-ai/artifact-studio/components.html).

## Works well with

| When you | Use |
| --- | --- |
| Need the words in the right tone first | [Tone Studio](../tone-studio/) |
| Need the sections of a site laid out | [Web Sections](../web-sections/) |
| Want the page online | [Site Studio](../site-studio/) |

Each works alone. Artifact Studio still makes a whole page from one paste.

## Questions

<details>
<summary><b>My AI already makes reports. What does this add?</b></summary>

What a designer would bring: the templates, the effects, the examples and the design rules. Most
people never ask for these, because they do not know they exist. It works inside your chatbot. It
does not replace it.

</details>

<details>
<summary><b>Which chatbots does it work in?</b></summary>

It is written for Claude, ChatGPT and Gemini. So far it is tested in Claude only.

</details>

<details>
<summary><b>What does it cost?</b></summary>

Nothing. It is free to use, change and share under the [Apache 2.0 licence](LICENSE).

</details>

<details>
<summary><b>Where do my notes go?</b></summary>

Nothing is hosted. You paste your notes into the chatbot you already use, and you get back one page
file you keep. Some example pages load their fonts from Google Fonts.

</details>

<details>
<summary><b>What does it not do?</b></summary>

It does not post, send or publish anything: a person decides. It does not invent facts. A simple
Markdown or Word document is planned, not built. The pages are checked in Chrome and Safari's
engine, not yet on a real phone, in Firefox or with a screen reader.

</details>

<details>
<summary><b>It showed me code, not a page. What now?</b></summary>

Reply "show this as an artifact" in Claude, or "show it as a preview" in ChatGPT. Or save the code
as a file ending in `.html` and double-click it.

</details>

## Status

**29 November 2026.** Tested in Claude by fresh sessions: 22 runs of the design guide and two of
the try-it prompt, and every run finished its page. Used for real by its author, for a client's
course. In user testing since 18 November 2026; results are not in yet. Not yet tried in ChatGPT or
Gemini. This page and its three guides were rewritten on 29 November 2026, and no one has followed
the new guides yet. All example content is invented.
[The evidence](quality-results/README.md).

**Are you an AI agent?** Read [AGENTS.md](AGENTS.md). It has the procedure, the output contract and
the file map.

Made by **Bradley Ross**, who builds and teaches practical AI. Part of
[Practical AI](../../README.md). Free under [Apache 2.0](LICENSE).
[linkedin.com/in/bradaross](https://www.linkedin.com/in/bradaross/)
