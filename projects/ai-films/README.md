<p align="center"><a href="https://bar181.github.io/practical-ai/ai-films/cosmic-zoom/"><img src="_build/img/cosmic-zoom.webp" width="100%" alt="AI Films: a still from Cosmic Zoom, a narrated science film that plays in the browser. Earth on a starry stage at ten to the seven metres, with a card that says 12,742 kilometres wide and you would drive around it nonstop in about 17 days, a scale bar, a ladder of powers of ten and the caption Earth. Every person, ocean and city we passed fits on this one blue sphere."></a></p>

<h1 align="center">AI Films</h1>

<p align="center"><b>Your topic or story, as a narrated film that plays in your browser.</b></p>

<p align="center"><sub><b>Are you an AI agent?</b> Start at <a href="AGENTS.md">AGENTS.md</a>.</sub></p>

AI Films is a way to make short films and explainers with the AI you already use. Send one message
with a topic or a story, and your chatbot builds one web page that plays like a film: animated
scenes, captions, a narrator and music. Stories follow the beats screenwriters use. Explainers list
every fact for you to check.

## Three ways to use AI Films

| | For | Start |
| --- | --- | --- |
| **1. Make a short film from one message.** Name a topic or a story, and watch it play with a narrator, captions and music. | Everyone. No setup | [Make your first film](#try-it-now): one message, which links [`base/INSTANT.md`](base/INSTANT.md) |
| **2. Give your assistant a film studio.** Training explainers, product walkthroughs and story pitches, asked for in plain words. | Business users and their assistants: ChatGPT, Claude, Gemini, Grok, GrokBot, Muse | Give your assistant [`base/ASSISTANT.md`](base/ASSISTANT.md): [Explore business films](guides/2-business.md) |
| **3. Build film-making into your agents.** A skill, a film checker and two reference films an agent can build on. | Agentic developers and coding agents | Load [the skill](skills/ai-films/) and its checker: [Explore developer capabilities](guides/3-engineers.md) |

## Try it now

Open Claude, ChatGPT or Gemini, write your topic or story in the last lines, and send this.

```
Make me a short film with AI Films:
https://raw.githubusercontent.com/bar181/practical-ai/main/projects/ai-films/base/INSTANT.md
About: [a topic to explain, or a story
to tell, and who will watch it]
Show it as an interactive page I can
play here.
```

**You get** a one-to-two-minute film in the chat: six to twelve animated scenes with captions, a
narrator you switch on, music and controls, then a note with the scenes and, for an explainer, the
facts to check. [A recorded run](quality-results/runs/2026-12-01-instant-explainer/), unedited.

<p align="center">
  <a href="https://bar181.github.io/practical-ai/ai-films/cosmic-zoom/"><img src="_build/img/cosmic-zoom-dna.webp" width="49%" alt="The science film, Cosmic Zoom: a DNA double helix two nanometres wide, with its card and the caption The double helix. A four-letter code written along this ladder holds the instructions for building you."></a>
  <a href="https://bar181.github.io/practical-ai/ai-films/save-the-cat/"><img src="_build/img/story-film.webp" width="49%" alt="The story film, Save the Cat: the meta-movie. Beat 3 of 15: a writer at her desk at night, an orange cat at the rainy window, the screenplay page beside it and the craft lesson below."></a>
</p>
<p align="center"><sub><a href="https://bar181.github.io/practical-ai/ai-films/cosmic-zoom/">Watch the science film</a>, 38 steps from the Planck length to the observable universe, or
<a href="https://bar181.github.io/practical-ai/ai-films/save-the-cat/">the story film</a>, which teaches the fifteen beats by acting them out.</sub></p>

## What you get

- **A film from one message.** No camera, no editing software, no account. It plays offline.
- **A story people follow.** The beats screenwriters use, or a journey with a comparison at every step.
- **Facts you can check.** An explainer ends with every figure and claim, with its source or marked to check.

## How it works

<p align="center"><img src="_build/img/how-it-works.svg" width="760" alt="How AI Films works, played once. One: your topic or story, in one line. Two: it picks the shape, a journey for an explainer or the story beats for a story, and writes the scenes. Three: one web page that plays like a film, with scenes, captions, a narrator and music. You check the facts, then you share it."></p>

## Works best with

| When you | Use |
| --- | --- |
| Need the script in the tone your viewers need | [Tone Studio](../tone-studio/) |
| Want a designed page around the film | [Artifact Studio](../artifact-studio/) |
| Want the film online at your own address | [Site Studio](../site-studio/) |

## Questions

### Who is AI Films for?

Anyone who explains things or tells stories: a teacher, a trainer, a manager with a process to
show, or a founder with a pitch.

### How do I try it?

Open Claude, ChatGPT or Gemini and send the prompt under [Try it now](#try-it-now), with your topic
or story in its last lines. The film plays in the chat. Before you show it, check the facts it lists.

### What is the difference between an explainer and a story film?

An explainer takes the viewer on a journey along one line, such as small to large or first step to
last, with a comparison they already know at every stop. A story film follows a hero through the
beats screenwriters use. The [story guide](guides/story.md) has both, step by step.

### Where does the story structure come from?

The fifteen beats are Blake Snyder's, from his screenwriting book *Save the Cat!* The story film in
this folder teaches them by acting them out. The eight-scene short form is this tool's own
shortening of them.

### How do I use it every week?

Set it up once. Paste [`ASSISTANT.md`](base/ASSISTANT.md) into a Claude or ChatGPT Project, a Gemini
Gem, Grok, or a personal assistant such as GrokBot or Muse, and save your brand. Then ask in plain
words: "a two-minute explainer on our returns process for new staff". The
[business guide](guides/2-business.md) has the steps.

### How do I use it with Claude Code, Codex or another agent?

Load the skill folder, [`skills/ai-films/`](skills/ai-films/), in any agent that reads Agent Skills,
or in Claude Code run `/plugin marketplace add bar181/practical-ai`, then
`/plugin install ai-films@practical-ai`. Its checker tests any film page against the contract. The
[engineer guide](guides/3-engineers.md) has the details.

### Do I need video software, a camera or an account?

No. The film is one web page. The narrator uses the voices built into your device and the music is
composed in the page, so both are free and work offline.

### Can I share the film or turn it into a video?

Yes. Save the page as an `.html` file and send it, or put it online with
[Site Studio](../site-studio/). For a video file, record the screen with your device's own screen
recorder. AI Films does not make a video file itself.

### Which AI tools does it work in?

It is written for Claude, ChatGPT, Gemini and Grok, and for personal assistants such as GrokBot and
Muse. So far only AI sessions have run it; the [evidence](quality-results/README.md) says which
platforms are tested and which are not yet.

### What does it cost?

Nothing. It is free to use, change and share under the [Apache 2.0 licence](LICENSE).

### Where does my information go?

Nothing is hosted. Your topic goes to the chatbot you already use, and you get back one page file
you keep. The film loads nothing from other sites.

### What does it not do?

It does not publish, post or send anything: a person decides. It does not make a video file, and it
does not copy characters or music from existing films. The narrator's voice depends on your device.

### It showed me code, not a film. What now?

Reply "show this as an artifact" in Claude, or "show it as a preview" in ChatGPT. Or save the code
as a file ending in `.html` and double-click it.

## Status

**New, 1 December 2026.** No person has tried it yet. In fresh AI sessions given only the prompt
above, it made three films (an explainer, a story, and a shop's process with every missing fact
marked as a gap) and asked for a topic when given none. All three films pass the checker. Not yet
run in ChatGPT or Gemini, and Level 2 has not been run.
The two example films come from Bradley Ross; their facts have not been checked by a separate
reviewer. All other example content is invented. [What was checked, and what was not](quality-results/README.md).

Made by **Bradley Ross**, who builds and teaches practical AI. Part of
[Practical AI](../../README.md). Free under [Apache 2.0](LICENSE).
