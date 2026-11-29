# Artifact Studio: business guide

> Six everyday jobs, step by step, in the chatbot you already use. Each one starts from your own notes.

- **For:** owners, managers, teachers and anyone who shares reports.
- **You need:** a chatbot that can show a web page, your notes, and a photo if you have one.
- **Tested in:** Claude. Not yet tried in ChatGPT or Gemini.

## Pick your job

| You want | Go to |
| --- | --- |
| A monthly update your partner reads on a phone | [A one-page report](#a-one-page-report) |
| A decision from a busy reader | [A decision brief](#a-decision-brief) |
| One idea per screen, for a talk | [A keynote page](#a-keynote-page) |
| A result people remember | [A customer story](#a-customer-story) |
| One photo doing the work | [Photo and cinematic effects](#photo-and-cinematic-effects) |
| The same look every time | [Your brand as the standard](#your-brand-as-the-standard) |

## How every job works

1. Copy the prompt for your job. It holds the link to the design guide and the request.
2. Replace `[your notes]` with your notes, and send it.
3. Read the note under the page. It lists what was assumed, what is missing and what to check.
4. Check the numbers against your notes. Then share.

Each request is the one a fresh Claude session ran to make the worked example beside it, after the
same first line. Open the example to see the sample notes and the finished page. The companies and
numbers are invented.

## A one-page report

For a monthly update. The reader gets the answer first.

![A one-page report made from eight lines of notes: the headline October beat September, then three numbers, 84,200 dollars of revenue, 23 jobs and 46 percent of quotes won](../_build/img/example-report.webp)

```
Read the Artifact Studio design guide at
https://raw.githubusercontent.com/bar181/practical-ai/main/projects/artifact-studio/base/AI-INSTRUCTIONS.md
and follow it.

Then show me a one-page report as an HTML
page, from these notes:

[your notes]

My business partner reads on her phone and
wants the answer first. Our colour is green.
```

[Open the worked example](https://bar181.github.io/practical-ai/artifact-studio/base/examples/report.html)

## A decision brief

For a reader with three minutes. The decision comes first, then the options and the risks.

![A one-page decision brief: the question to decide as the title, then To, From, Date and Decision needed by, with two gaps marked needs, then the decision and the background](../_build/img/example-brief.webp)

```
Read the Artifact Studio design guide at
https://raw.githubusercontent.com/bar181/practical-ai/main/projects/artifact-studio/base/AI-INSTRUCTIONS.md
and follow it.

Write this as a one-page decision brief for
busy executives. Decision first, then
background, options, recommendation and risks.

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

Turn my notes into a keynote-style page: one
idea per screen, huge type, almost no words.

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

Tell this as a story on one page, with my
customer as the hero and us as the guide. Use
my photo large.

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

Open with my picture as a slow pan and zoom,
like a documentary shot. Then set one word in
huge letters filled with the picture, and
finish with the picture as a postcard I can
tap to turn over.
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

## Your brand as the standard

For someone who makes pages every week. Set it up once and a short ask comes back in your style.

1. Paste [`base/AI-INSTRUCTIONS.md`](../base/AI-INSTRUCTIONS.md) into a Claude or ChatGPT Project, or a Gemini Gem.
2. Download [`preferences.md`](../templates/preferences.md) and fill in the parts you care about: your usual voice and look, your layout habits, the things you never want. A blank line means "you choose".
3. For colours and fonts, open the **Design spec** tab of [the components page](https://bar181.github.io/practical-ai/artifact-studio/components.html#c-spec), copy the form, fill it in and paste it under "Brand" in your preferences file.
4. Add the file to the same Project.

After that, this is enough:

```
Make a proposal from the attached estimate and site notes.
```

Anything you say in a request beats the file. "Use the keynote voice for this one" changes that page
and leaves your file alone.

The note under the page says which of your preferences it applied. If it does not, attach the file
to the request and ask again.

Does your assistant load skills? Add the folder
[`skills/artifact-studio/`](../skills/artifact-studio/) as a skill and it reads the full instructions by
itself. The [engineer guide](3-engineers.md#install-the-skill) has the steps.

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

**Artifact Studio guides:** [Quick start](1-quick-start.md) · Business guide · [Engineer guide](3-engineers.md) ·
[Back to the README](../README.md) · [On the website](https://bar181.github.io/practical-ai/tools/artifact-studio/)
