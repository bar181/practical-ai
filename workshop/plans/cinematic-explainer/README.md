# Cinematic explainer

One-line promise: turn a big idea into a cinematic explainer people can play, step through and
share, made with the AI you already use.

| Complexity | Research | Level 1 | Draft |
| --- | --- | --- | --- |
| Beginner to advanced | [Landscape review](LANDSCAPE.md), 23 December 2026 | Built in the project: [`base/INSTANT.md`](../../../projects/cinematic-explainer/base/INSTANT.md). [`STARTER.md`](STARTER.md) stays for the website's prompt | Milestones 1 to 5 of 5: [the project](../../../projects/cinematic-explainer/) |

**Think of it as:** a planetarium show you can make in a chat. One journey, a narrator at every
stop, a picture of what you are looking at, and a pause button.

<p align="center"><img src="img/journey.webp" width="100%" alt="Three stops from the example, Cosmic Zoom. The Planck length, 10 to the minus 35 metres, shown as quantum foam; Earth, 12,742 km wide; and the observable universe, about 93 billion light-years across. Each frame has a card with the size and a comparison, a headline power of ten, a scale bar, a ruler and a caption."></p>

## The example: Cosmic Zoom

[Cosmic Zoom](https://bradley.academy/featured/cosmic-zoom.html#planck-length) zooms
from the Planck length to the edge of the observable universe in 38 stops. It was made as a Claude
artifact. The copy in [`example/cosmic-zoom.html`](example/cosmic-zoom.html) is that page with a
narrator's voice and music added, and seven stops corrected after a check of every figure:
[the source for each stop](example/sources.md). It is the outcome this project teaches people to make.

| Part | In Cosmic Zoom | Why it works |
| --- | --- | --- |
| One journey | 38 stops on one axis, size, from 1.6 × 10⁻³⁵ m to about 93 billion light-years | One direction is easy to follow, and every stop is a step further |
| The data first | Each stop is one record: name, size, plain size, a comparison and one sentence of narration | The facts can be checked in a table before anything is drawn |
| A narrator | A caption types out at each stop | The reader is told what to notice, one idea at a time |
| A yardstick | "You", at 1.7 m, and a "times smaller" or "times larger than you" line at every stop | Every number is tied to something the reader knows |
| A camera | A smooth zoom on a log scale, with the old picture fading as the new one arrives | The jump between stops feels like travel, not a slide change |
| Pictures drawn in code | Every picture is SVG drawn by the page itself, from a fixed seed | 38 pictures in one 83 KB file, the same every time, sharp at any size |
| Instruments | The power of ten, the frame width, a scale bar and a ruler with a marker | The reader always knows where they are |
| Sound, on by default | A narrator's voice from the reader's own device, and music the page makes itself | No sound files, and nothing plays until the reader taps |
| Control | Play and pause, previous and next, speed, a strip of stops, keys, and a link for each stop (#planck-length) | The reader sets the pace, and can share one exact moment |
| For everyone | A phone layout, reduced motion respected, and a screen-reader line for each stop | It works on a phone, with motion off, and without sight |

## Overview

People explain big ideas every week: a process to new staff, a product to a customer, a lesson to a
class. A cinematic explainer turns that idea into a short journey the reader plays like a film and
steps through like a slideshow. The AI does the drawing and the code; the person chooses the
journey and checks every fact. The result is one file that works anywhere a web page opens.

## Who it is for

Teachers, trainers, presenters and marketers, and anyone who explains a big idea, with no coding.

## Scope

- **In:** one journey along one axis: size, time, the steps of a process, or the layers of a
  system. Ten to forty stops. One self-contained HTML file, with pictures drawn in code or supplied
  by the person.
- **Out:** a recorded voice, an avatar or a talking head (the
  [training explainer](../training-explainer/) plan covers those), video editing, and sites of more
  than one page.
- **It works when:** given "show me the example and outline the steps so I can build one about the
  life of a coffee bean, for new café staff", the reply links Cosmic Zoom, names its parts, gives
  the steps for that journey, and asks the person to check a list of stops before building. A good
  first build has 10 to 15 stops, each with a picture, a caption, a comparison and a source, in one
  file that plays, pauses and works on a phone.

## The workflow

1. **Pick one journey.** One axis the reader travels along, and the question that opens it: "How
   small can anything be?"
2. **Write the stops as data.** One row per stop: its name, its value, a plain version, a comparison
   with something familiar, one or two sentences of narration, and the source of every number.
3. **Check the facts.** Every number against its source, before anything is drawn. A stop with no
   source is marked to check, never guessed.
4. **Write the narration in story order.** Short captions that say what to notice, building to a
   last line worth remembering.
5. **Choose the pictures.** One per stop, by one of the routes below.
6. **Build the stage.** The picture in a 16 by 9 frame (taller on a phone), the card with the facts,
   the caption, the instruments, and the controls.
7. **Add the camera.** Smooth moves between stops, a pause long enough to read each caption, and
   the same journey as still steps when the reader asks for less motion.
8. **Check and share.** Play it on a phone, with the keyboard and with motion off; score it against
   a rubric; then share the link, publish it, or record it as a video.

## Pictures: five ways to make them

| Route | Best for | Keeps one small file? | Watch for |
| --- | --- | --- | --- |
| Drawn in code, as SVG | Objects, diagrams, scales and processes. The example's route | Yes. Cosmic Zoom holds 38 pictures, its narration and its music in 83 KB | Check each picture is recognisable; ask for a fixed seed so it draws the same every time |
| Your own photos | Real places, products, and people who agreed | Only if embedded, and the file grows | Permission, and the file size |
| AI-generated images | Realistic scenes and textures | Only if embedded | Label them as generated, check them for invented details, and follow the image tool's terms |
| Open-licence images | Real pictures of space, nature and history | With a credit for each | The licence and the credit, every time |
| A video export | Places where a page does not play | No: a video file beside the page | Record the page as it plays, or rebuild it in a video tool (below) |

## Skills and plugins

| Where | What helps | For which step |
| --- | --- | --- |
| This repository | [Artifact Studio](../../../projects/artifact-studio/): the look, the cinematic effects and the output-contract checker for one self-contained file | 6, 7, 8 |
| This repository | [Tone Studio](../../../projects/tone-studio/) for the narration, [Research brief](../../../projects/research-brief/) to check every number, [Rubric reviewer](../../../projects/rubric-reviewer/) to score the result | 3, 4, 8 |
| This repository | [Site Studio](../../../projects/site-studio/) to publish, [Gist publisher](../../../projects/gist-publisher/) to share how it was made, [Agentic Process](../../../projects/agentic-process/) to build this plan into a tool | 8, and the build |
| Claude | Artifacts: an interactive page made and shared from the chat, as Cosmic Zoom was. Where installed, the frontend design skill and a browser plugin to check the page at phone width | 6, 8 |
| ChatGPT, Gemini | Canvas, which can preview a web page in the chat. Designed for; not tested | 6 |
| Developers | [Playwright](https://playwright.dev/docs/videos) to check the page and record it as a video, [Remotion](https://www.remotion.dev/) to make videos from code, [Manim](https://www.manim.community/) for maths animation | 8, video |

## What might be involved at each level

Each project offers up to three ways in, by who is using it
([the level standard](../../../projects/agentic-process/base/LEVELS.md)).

| Level | What it involves | Complexity |
| --- | --- | --- |
| Base | The example and the starter guide: anyone can play Cosmic Zoom and read the steps | |
| 1. Instant experience | One message, the prompt below: the chatbot reads [`STARTER.md`](STARTER.md), links the example, names its parts, outlines the steps for the person's topic and offers to draft the stops first. The person checks every number before the page is built | Beginner |
| 2. Assistant capability | A saved project or skill that keeps the recipe, the stage and the checks, so "make an explainer of our onboarding steps" works the same way every time, from a list of stops the person edits | Beginner to intermediate |
| 3. Engineering toolkit | The stage apart from the data: a template that reads a list of stops, a checker that every stop has a source and a comparison, the contract checker, and a video export | Advanced |
| Explainer | The example is the explainer: play it, then read the steps | Part of every delivery |
| Commercial grade | A recorded voice, a brand's look, analytics and hosting | Explained, not built here |

## Try it now

The website's featured page gives this prompt. Paste it into Claude, ChatGPT or Gemini.

```
Read this starter guide to cinematic explainers:
https://raw.githubusercontent.com/bar181/practical-ai/main/workshop/plans/cinematic-explainer/STARTER.md
Show me the example it describes, then outline the steps so I can build one like it about:
[your topic, and who will watch it]
```

Not yet run in a fresh chat: the first step below records that run.

## Established best practices

Checked on 30 November 2026.

1. **Give the reader a pause.** Anything that moves on its own for more than five seconds needs a
   way to pause, stop or hide it, so the reader keeps control of the pace.
   [W3C: Pause, Stop, Hide](https://www.w3.org/WAI/WCAG21/Understanding/pause-stop-hide.html).
2. **Respect reduced motion.** When the reader's device asks for less motion, cut between stops
   instead of zooming. [MDN: prefers-reduced-motion](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion).
3. **Say what changed.** A polite live region reads each stop's name and caption to screen-reader
   users without moving their focus.
   [MDN: aria-live](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-live).
4. **Let the reader drive.** People learn more from an explanation they can step through and replay
   than one they can only watch; the explorable explanations movement collects examples.
   [Explorable Explanations](https://explorabl.es/).
5. **Compare with what the reader knows.** Put each size or number beside something familiar, as
   [The Scale of the Universe 2](https://htwins.net/scale2/) does for sizes.

## What it reuses

**In this repository:** Artifact Studio's cinematic effects, instant kit and contract checker; Tone
Studio for the narration; Research brief for the facts; Rubric reviewer for the score; Site Studio
and Gist publisher to share it. The [short video guide](../short-video/) and the
[training explainer](../training-explainer/) plans cover videos with a voice or an avatar; this plan
covers the interactive page, and a video recorded from it.

**Outside:** [The Scale of the Universe 2](https://htwins.net/scale2/) and the essays of
[Bartosz Ciechanowski](https://ciechanow.ski/) show what interactive explainers can be; neither is a
way to make your own. [Remotion](https://www.remotion.dev/) and
[Manim](https://www.manim.community/) make videos from code, for developers. Nothing found does the
whole job: a non-coder, in the chatbot they already use, making an interactive explainer of their
own topic with checked facts.

## Decisions to record during research

- [x] **Reuse check:** no single tool does the whole job ([the landscape review](LANDSCAPE.md),
      23 December 2026). It is its own project, [`projects/cinematic-explainer/`](../../../projects/cinematic-explainer/),
      because its core is a data format and a checker, not a look
- [x] **Build or license:** built: the journey format, the checker, the builder and the stage
- [x] **Opening the sources:** in a sandbox whose shell cannot reach the web, an agent could open a
      page only after a web search returned its address. Search first, then open (29 December 2026)
- [ ] **Dependencies and pricing:** level 1 needs a chatbot that can make an interactive page, such
      as a Claude artifact or a canvas; what each one's free plan allows is not yet checked
- [ ] **Where it lives:** the starter guide stays at this plan's address, because the website's
      featured prompt links to it. The project's Level 1 file, `base/INSTANT.md`, does the same job
      with a check built in. Bradley decides whether the featured prompt moves to it

## First step

1. Run the prompt above in fresh chats, in Claude first, then ChatGPT and Gemini, and save each
   reply unedited.
2. Build a second explainer from [`STARTER.md`](STARTER.md) on a different kind of journey, a
   process rather than a scale, to show the recipe is not only for sizes.
3. Then build the project from [the template](../../../projects/agentic-process/base/template/).

Level 2 and beyond are planned only after level 1 is in use.

## Milestones

Each leaves something a person can try. One is built per daily run, in the same pull request.

| # | Milestone | A person can try | Where it stands |
| --- | --- | --- | --- |
| 1 | **The checked journey.** The journey format and schema, the checker (rules J1 to J9, with tests), the builder and the stage; Level 1's one-message guide with a check inside the page; Level 2's standing instructions and test scripts; a worked example | Send the Level 1 prompt; or run the checker and builder on the worked example | **Built, 23 December 2026, draft:** [project](../../../projects/cinematic-explainer/) |
| 2 | **Pictures and a quiz worth remembering.** A picture kit for each kind of journey (a zoom for size, a timeline for time, a path for steps, a stack for layers), richer stage moments, and an optional check-yourself quiz drawn from the facts. Aimed at the blind reviewer's finding: the plain page was more striking | Rebuild the example; compare with the baseline again | **Built, 24 December 2026, draft:** moments (draw, reveal, count, fill), a scene per kind (path, timeline, stack, ruler), tips, a quiz traced by rule J11, `draft_quiz.py`. A second blind reviewer found the project's page the more striking one; still preferred only slightly |
| 3 | **Cosmic Zoom as a checked journey.** Its 38 stops in the journey format, with the sources already listed in [`example/sources.md`](example/sources.md), built on the stage, with a yardstick | Play it, open the facts panel, run the checker | **Built, 28 December 2026, draft:** [the journey](../../../projects/cinematic-explainer/base/examples/cosmic-zoom/), 38 stops on a log axis with "You" as the yardstick. Milestone 3's run could not open the source pages; milestone 4 opened them. New rule: a figure worked out from an open figure stays open. Lost against the original: the continuous zoom, the voice and the music |
| 4 | **Sources opened by an agent.** An optional step that opens each `url` source, finds the quote, and records the day, with a dated record. Its first job: Cosmic Zoom's 69 open facts, listed in the checker's `open_facts`. Needs a run with web access | Run it on milestone 3's journey; rebuild it without `--draft` and draft its quiz | **Built, 29 December 2026, draft:** `open_sources.py` (worklist, fetch, apply; rules O1 to O8). Six AI agents opened 35 of 37 pages; 30 of 87 figures now quoted, 55 open, 24 open facts on a page that gives another figure, shown on the page with its words. A 10-question quiz from quoted facts. Still a draft: 55 facts need a person's decision, so it does not build without `--draft` |
| 5 | **Video export and live platform tests.** Record the page as a video with Playwright; a person runs the Level 2 test scripts in Claude, ChatGPT and Gemini | Download a video; read the test record | **Video built, 30 December 2026, draft:** `record_video.py` films the real page (captions burnt in, chapters, poster) and checks a record of the film against rules V1 to V8, with hashes of the journey, page, video and captions. [The worked example's film](../../../projects/cinematic-explainer/base/examples/harbour-lane-bikes/film/); Cosmic Zoom's draft film keeps its stamp and every "not yet checked" mark. A blind reviewer twice preferred a capable agent's re-drawn film, for its look. **Live platform tests: not done**, they need a person; [the record sheet](../../../projects/cinematic-explainer/quality-results/level-2-tests.md#record-sheet) is ready |

## After milestone 5

Found by milestone 5's reviewers, not yet in any milestone:

- **The film for staff:** show each stop's quotes on screen in the film, as the baseline's film did (the facts panel cannot be opened in a video); a stronger caption box; 1080p without leaving the 5 MB folder limit.
- **The checker:** match a figure with its unit, so "2 nanometres" is not backed by "2 meters" (found by V4 on Cosmic Zoom's DNA stop).
- **Claims in words:** the checker counts figures; a sentence such as "no work starts without the customer's yes" has no quote behind it and passes.
- **The record:** sign it, or keep it where the agent cannot write it; the hashes stop stale and swapped files, not a forged record.

## Open questions

- Its own project, or a recipe inside Artifact Studio?
- Does the camera work as well for time, for a process and for the layers of a system as it does for
  size?
- Should the stage get a camera scene for size, a continuous zoom like the original's, so the
  checked Cosmic Zoom keeps its wonder? Not in any milestone yet.
- Is a recorded voice wanted, or is the typed narration enough?
- Who checks the facts on a science topic? An AI session checked the example's figures against
  sources on 23 December 2026 and seven stops were corrected ([the list](example/sources.md)). No
  person has checked them.

## Status

**Milestone 5 built, 30 December 2026 (the video; the live platform tests need a person), milestone 4, 29 December 2026, milestone 3, 28 December 2026, milestone 2, 24 December 2026, and milestone 1, 23 December 2026, in one draft pull request:** built and reviewed by AI; not yet
tried by a person. **Plan, 30 November 2026, updated 23 December 2026.** The example was made as a Claude artifact and
is the featured explainer on the website's Tools page. Its figures were checked against sources by
AI, not by a person: on 29 December 2026 AI agents opened the cited pages and quoted 30 of 87 figures. This plan and the starter guide were written by AI; neither has been run in a
fresh chat or tried by a person.
