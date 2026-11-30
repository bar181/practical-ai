# Artifact Studio: business design assistant

> Give your AI assistant professional design skills once. Then use them for the reports, briefs, decks and stories you make every week.

- **For:** owners, managers, teachers and anyone who shares reports, and the AI assistant that works for them.
- **You need:** a chatbot or personal assistant that keeps standing instructions, and shows web pages or lets you download them.
- **Tested in:** the jobs below were made by fresh Claude sessions. The set-up and the commands were run by a simulated assistant only; no live platform yet. [Where it is tested](#where-it-is-tested).

## Set it up once

Give your assistant the standing instructions once. After that you ask in plain words, and it
designs, updates and writes in your brand without being told about this guide.

| Your assistant | Paste [`ASSISTANT.md`](../base/ASSISTANT.md) into | Add [`AI-INSTRUCTIONS.md`](../base/AI-INSTRUCTIONS.md) and [`INSTANT.md`](../base/INSTANT.md) as |
| --- | --- | --- |
| Claude | A Project's instructions | The Project's files |
| ChatGPT | A Project's or a GPT's instructions | Its files or knowledge |
| Gemini | A Gem's instructions | The Gem's knowledge |
| Grok | Its custom instructions, or a project where it offers one | Files, where it takes them |
| GrokBot, Muse or another personal assistant | Wherever it keeps standing instructions | Files or links, where it takes them. With neither, it works from `ASSISTANT.md` alone |

Then save your brand. Ask "use our brand" once: it asks for a colour, a font and three words for
your tone, and shows a **Brand** block. Keep that block in the same instructions, or fill in
[`preferences.md`](../templates/preferences.md) and [`design-spec.md`](../templates/design-spec.md)
for more control.

## What you can say

| You say, for example | It does |
| --- | --- |
| "Make this look professional" | Redesigns what is in front of it, keeping every word, number, picture and button |
| "Make a one-pager from these notes" | Builds a designed page from your notes only |
| "Do this month's update with these numbers" | Reuses last month's design exactly and changes only the facts, listing each change |
| "Use our brand" | Applies your saved Brand block, or asks once for it |
| "Write and design an email to our clients about..." | Writes it in your voice from your facts, as email-safe HTML and plain text |
| "Turn this into a deck", "a LinkedIn post" | The same facts, reshaped, in your brand |

Anything you say in a request beats the saved brand for that request only.

![Three results from a simulated assistant set up with the standing instructions and a brand: November's update in October's exact design, a spring clean-up one-pager in the brand's green and amber with how to book marked as a gap, and a client email with the dates and the 10 percent offer on cards](../_build/img/assistant-three.webp)

Three results from [the simulated run](../quality-results/runs/2026-11-30-level-2-simulated/): an
AI session set up exactly as above, then asked in plain words. The business is invented. A live
assistant has not run these yet.

## Where it is tested

Written for every assistant below. Tested means a person or a session ran the
[test scripts](../quality-results/level-2-tests.md) on that platform. Simulated means an AI session
followed the same instructions outside the platform.

| Assistant | Written for it | Tested |
| --- | --- | --- |
| Simulated assistant (Claude, outside any app) | Yes | Simulated, 30 November 2026: [results](../quality-results/level-2-tests.md#results) |
| Claude | Yes | Not yet |
| ChatGPT | Yes | Not yet |
| Gemini | Yes | Not yet |
| Grok | Yes | Not yet |
| GrokBot | Yes | Not yet |
| Muse | Yes | Not yet |

## Pick your job

| You want | Go to |
| --- | --- |
| A monthly update from your notes, tested in one try | [A monthly update from notes](#a-monthly-update-from-notes) |
| A monthly update your partner reads on a phone | [A one-page report](#a-one-page-report) |
| A decision from a busy reader | [A decision brief](#a-decision-brief) |
| One idea per screen, for a talk | [A keynote page](#a-keynote-page) |
| A result people remember | [A customer story](#a-customer-story) |
| One photo doing the work | [Photo and cinematic effects](#photo-and-cinematic-effects) |

## How every job works

1. Copy the prompt for your job. It holds the link to the design guide and the request. Set it up once, and you can drop the first three lines.
2. Replace `[your notes]` with your notes, and send it.
3. Read the note under the page. It lists what was assumed, what is missing and what to check.
4. Check the numbers against your notes. Then share.

Each request is the one a fresh Claude session ran to make the worked example beside it, after the
same first line. Open the example to see the sample notes and the finished page. The companies and
numbers are invented.

## A monthly update from notes

Keep the sample notes for a first try, or put in your own. Set up, you can drop the first three lines.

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

![The page the prompt made, as an animated phone capture: a garden picture in a slow pan and zoom under the words Two crews, October revenue counting up to 84,200 dollars, a bar chart against September, 23 jobs, 46 percent of quotes won and the van decision due 5 December](../_build/img/example-tryit.webp)

A fresh Claude session made [this page](https://bar181.github.io/practical-ai/artifact-studio/try-it-keynote.html)
from the prompt and one photo, in one try, unedited. The landscaping company and its numbers are
invented.

## A one-page report

For a monthly update. The reader gets the answer first.

![A one-page report made from eight lines of notes: the headline October beat September, then three numbers, 84,200 dollars of revenue, 23 jobs and 46 percent of quotes won](../_build/img/example-report.webp)

```
Read the Artifact Studio design guide at
https://raw.githubusercontent.com/bar181/practical-ai/main/projects/artifact-studio/base/AI-INSTRUCTIONS.md
and follow it.

Then show me a one-page report as an
HTML page, from these notes:

[your notes]

My business partner reads on her phone
and wants the answer first. Our colour
is green.
```

[Open the worked example](https://bar181.github.io/practical-ai/artifact-studio/base/examples/report.html)

## A decision brief

For a reader with three minutes. The decision comes first, then the options and the risks.

![A one-page decision brief: the question to decide as the title, then To, From, Date and Decision needed by, with two gaps marked needs, then the decision and the background](../_build/img/example-brief.webp)

```
Read the Artifact Studio design guide at
https://raw.githubusercontent.com/bar181/practical-ai/main/projects/artifact-studio/base/AI-INSTRUCTIONS.md
and follow it.

Write this as a one-page decision
brief for busy executives. Decision
first, then background, options,
recommendation and risks.

My notes:

[your notes]
```

The two dotted boxes in the picture are gaps. The notes did not say who sent the brief or when, so
the page marks them and does not guess.
[Open the worked example](https://bar181.github.io/practical-ai/artifact-studio/base/examples/voice-brief.html)

## A keynote page

For a talk or a launch. One idea per screen, in huge type.

![A keynote deck, animated: black slides with one idea each in huge white type, then full-screen pictures with a few words over them](../_build/img/style-visionary.webp)

```
Read the Artifact Studio design guide at
https://raw.githubusercontent.com/bar181/practical-ai/main/projects/artifact-studio/base/AI-INSTRUCTIONS.md
and follow it.

Turn my notes into a keynote-style
page: one idea per screen, huge type,
almost no words.

My notes:

[your notes]
```

Attach two or three pictures if you have them.
[Open the worked example](https://bar181.github.io/practical-ai/artifact-studio/base/examples/voice-visionary.html)

## A customer story

For a result you want remembered. Your customer is the hero, and you are the guide.

![A customer story page: a sunset photograph over water, with the opening of the story set in serif type](../_build/img/voice-storyteller.webp)

```
Read the Artifact Studio design guide at
https://raw.githubusercontent.com/bar181/practical-ai/main/projects/artifact-studio/base/AI-INSTRUCTIONS.md
and follow it.

Tell this as a story on one page, with
my customer as the hero and us as the
guide. Use my photo large.

My notes:

[your notes]
```

A story needs a true moment. If your notes have none, the page asks for one and does not make it
up. [Open the worked example](https://bar181.github.io/practical-ai/artifact-studio/base/examples/voice-storyteller.html)

## Photo and cinematic effects

For a page that opens on your own picture. One photo and one sentence.

![Photo-filled type: the word spark in huge letters on a dark band, the letters filled with a picture of a lightbulb bursting with coloured paint](../_build/img/fx-photo-type.webp) ![A line drawing of a lake and a tree, traced from the photograph, that draws itself as you scroll](../_build/img/fx-line-art.webp)

```
Read the Artifact Studio design guide at
https://raw.githubusercontent.com/bar181/practical-ai/main/projects/artifact-studio/base/AI-INSTRUCTIONS.md
and follow it.

Open with my picture as a slow pan and
zoom, like a documentary shot. Then
set one word in huge letters filled
with the picture, and finish with the
picture as a postcard I can tap to
turn over.
```

[Open the worked example](https://bar181.github.io/practical-ai/artifact-studio/base/examples/photo-effects.html)

To add one effect to a page you already have, ask in one sentence:

| The page should | Say |
| --- | --- |
| Open with a sense of occasion | "Open with letterbox bars, a masked title rise and three seconds of film grain" |
| Land one big idea | "Give the big idea its own screen, words lighting up as I scroll" |
| Make mixed photos look like one world | "Give every photo the same film grade" |
| Show a change | "A before-and-after slider" |

![Three cinematic effects: a city skyline under a title that rises word by word, a sentence that lights up word by word, and a full-screen scene sliding over the one before](../_build/img/fx-cinematic.webp)

Use one or two effects on a page, three at most. The eight cinematic effects were checked by the
author only. See them all in
[the showcase](https://bar181.github.io/practical-ai/artifact-studio/showcase.html), and pick by
job in the [effects index](../skills/artifact-studio/references/effects-index.md).

## Before you share

- Every number matches your notes.
- Nothing is on the page that you did not write.
- The headline says what you want the reader to take away.
- You decide what is sent or published. Artifact Studio never does.

## Next

- Want the words in the right tone first? Use [Tone Studio](../../tone-studio/README.md).
- Teaching a group? [Teach it in 30 minutes](../base/TEACH-IN-30-MINUTES.md).
- Building with a coding agent? Read the [engineer guide](3-engineers.md).

---

**Artifact Studio guides:** [Level 1, instant](1-instant.md) · Level 2, business · [Level 3, engineers](3-engineers.md) ·
[Back to the README](../README.md) · [On the website](https://bar181.github.io/practical-ai/tools/artifact-studio/#business)
