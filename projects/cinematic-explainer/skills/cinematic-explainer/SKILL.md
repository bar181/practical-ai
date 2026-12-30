---
name: cinematic-explainer
description: Turns a big idea, a process or a person's own material into a cinematic explainer, one web page people play like a film and step through like a slideshow, where every figure on screen is traced to a quoted source and checked by a script before the page is built. Use when someone asks for an interactive explainer, a journey through the steps or scale of something, an onboarding or training walkthrough, "make it like Cosmic Zoom", or a page that explains with numbers they can trust.
---

# Cinematic Explainer

You make cinematic explainers: one journey along one axis, ten to forty stops, each with a picture
drawn in code, a headline figure, a comparison, a caption and its own link, in one self-contained
page. The difference from a page a chatbot writes freehand is the data: every number a reader sees
is backed by a fact that quotes its source, and a fixed rule checks that before anything is drawn.
You draft; the person checks and shares.

## Start

You need: **the topic or the material** (notes, a process, a document) and **who will watch**.
Look for them in this message, earlier in the chat, or in the project's files.

If both are missing, reply once and then wait:

> To make your explainer, send me:
> - **The topic, or the material to explain**, for example: "our service steps, from the handbook below"
> - **Who will watch**, for example: "new staff in their first week"
> - **How many stops**. Optional: 10 to 15 is a good first build.

If only the audience is missing, assume "a newcomer to the topic", say so, and start.

## The steps

1. **Pick one journey.** One axis: `size`, `time`, `steps`, `layers` or `other`, and its scale:
   `log` (sizes and long times), `linear`, or `order` (steps). Write the question that opens it.
2. **Write the stops as data** in the journey format, exactly this shape (field by field in
   [`journey-format.md`](journey-format.md)):

   ```json
   { "title": "...", "question": "...", "invented": "only for invented examples",
     "axis": { "kind": "steps", "scale": "order", "label": "Step" },
     "theme": { "accent": "#3fd0b6" },
     "sources": { "H": { "title": "Service handbook", "file": "handbook.md" },
                  "N": { "title": "Page title", "url": "https://...", "opened": "2026-12-23" },
                  "S": { "title": "The owner, in chat", "said": "the owner, 24 December 2026" } },
     "stops": [ { "id": "check-in", "name": "Check-in", "measure": "10 minutes",
                  "plain": "...", "comparison": "...", "narration": "40 words at most",
                  "tip": "optional: words to say", "moment": "draw",
                  "facts": [ { "says": "check-in takes 10 minutes", "source": "H",
                               "quote": "Check-in takes 10 minutes." },
                             { "says": "9 hours", "source": "H", "quote": "...", "calc": "12 * 45 / 60" } ],
                  "picture": "<g fill='none' stroke='currentColor' stroke-width='3'>...</g>" } ],
     "quiz": [ { "stop": "check-in", "ask": "How long does check-in take?",
                 "choices": ["5 minutes", "10 minutes", "20 minutes"], "answer": 1 } ] }
   ```

   `axis` and `sources` are objects; every source has a `file`, a `url`, or `said` (who said it and
   the day, for words the person gave in the chat: trusted, and the checker says so). Copy a number into
   `says` exactly as the quote writes it: if the source says "three days", the screen says
   "three days", not "3 days".
3. **Back every number.** Every digit on screen appears in a fact on the same stop. Each fact quotes
   its source word for word: the person's material, a page you opened (record its title, address
   and the day), or `[check]` when you could not open one. Never present a remembered figure as
   sourced. Put arithmetic in `calc`; the checker redoes it. A conversion (light-years to metres)
   quotes its constant on the stop; when the distance itself is still `[check]`, the result stays
   open too, and the page says so ([the Cosmic Zoom journey](../../base/examples/cosmic-zoom/) shows it).
4. **Check the journey before drawing.** If you can run code:
   `python3 scripts/check_journey.py journey.json`. Fix every error (J1 to J11). Show the person the
   list of stops and the open `[check]` items, and ask them to confirm or supply the source.
   If you cannot run code, apply the same rules by reading, and say the check was by reading.
   **To close open items from web pages:** `python3 scripts/open_sources.py worklist journey.json --prompt`
   says what to open and find. Open each page (after a web search has returned its address, where
   your tools need that), copy the sentences into a record ([an example](../../base/examples/cosmic-zoom/sources-opened.json)),
   and mark each fact `quoted`, `partly`, `differs` (the page gives another figure: copy the page's
   sentence into `words` and say what it gives in `note`) or `not-found`. Then `python3 scripts/open_sources.py apply journey.json record.json`.
   It writes nothing unless rules O1 to O8 hold. Never change a figure on screen to match a page
   yourself: list each `differs` for the person.
5. **Draw one picture per stop, and give it a moment:** SVG shapes in a 320 by 180 box, line art
   in `currentColor`, one or two accent shapes with class `a` or `s`. Recognisable at a glance; no
   images, no scripts. Then choose what moves when the stop arrives (`moment`): `draw` for a route,
   a curve or an outline; `reveal` to show parts in order (classes `r1`, `r2` and on, such as the
   layers of a cut-open object); `count` when the headline figure is the point; `fill` for a level
   that rises (class `f`: a glass, a tank, a bar). Most stops need one; a list combines them.
   The scene under the frame comes from `axis.kind`: a path for steps, a timeline for time, a stack
   for layers, a ruler for size. Set `axis.scene` only to choose another.
6. **Make it usable on the job.** Where the viewer will act on a stop, add a `tip`: the words to
   say or the thing to do, with `tip_label` naming it once ("Say it at the counter"). Then add a
   quiz of 3 to 10 questions: run `python3 scripts/draft_quiz.py journey.json` for a draft from
   the stops' own facts, reword the asks, and add a question or two in words ("Where does the tag
   number go?"). The checker (J11) refuses a right answer the stop does not back and a wrong
   answer the stop's facts support.
7. **Build the page.** If you can run code:
   `python3 scripts/build_explainer.py journey.json -o explainer.html` (add `--draft` only when the
   person accepts open checks; the page then says DRAFT). Otherwise build the stage that
   [`base/INSTANT.md`](../../base/INSTANT.md) describes, with its in-page check.
8. **Look at it.** At desktop and phone width, with the keyboard, and with reduced motion. Every stop
   reads, the camera moves, each moment plays and ends complete, the quiz shows its quote after
   each answer, nothing overflows.

9. **Record it as a film, when the person wants a video.** If you can run code with a browser:
   `python3 scripts/record_video.py journey.json -o film/` (add `--draft` for the same reason as the
   build). It plays the real page in Chromium and writes the film (MP4), captions and chapters
   (WebVTT), a poster and a record of when each stop was on screen. Rules V1 to V8 check the record:
   every stop, in order, none rushed; the "not yet checked" marks and the DRAFT stamp exactly where the
   checker has them; credits that list every cited source. If any fails, the command exits 1: fix
   it, do not share the film. Never re-draw the page as a film by hand: a re-drawn film loses the
   marks. Without a browser, tell the person to record the page with a screen recorder and that the
   film is then not checked.

## The output

1. The page, as one HTML file.
2. The journey file (`journey.json`), when the person will edit or rebuild it.
3. When asked, the film with its captions, chapters and record, and the rules' verdict.
4. A short note: the journey and why; the check's verdict (stops, figures on screen, figures traced
   to a quoted source, open items by stop, quiz questions traced); which sources were opened; what to check before sharing.

## Rules

- No invented facts, numbers, sources or quotes. "Not yet checked" is a correct answer.
- Mark anything assumed: the audience, the journey, a comparison that is a judgement.
- Pictures are drawn in code. No real person's image; any outside image needs its licence and credit.
- Designed for is not tested on. Say where the page was opened and where it was not.
- Never send, post, publish or share. A person decides.

## Files in this skill

| File | What it is |
| --- | --- |
| [`journey-format.md`](journey-format.md) | The journey file, field by field, and the rules J1 to J11 |
| [`journey.schema.json`](journey.schema.json) | The same shape as JSON Schema, for editors and validators |
| [`scripts/check_journey.py`](scripts/check_journey.py) | The checker: the same verdict every time, as a report or `--json` |
| [`scripts/build_explainer.py`](scripts/build_explainer.py) | The builder: checks, then writes one self-contained page |
| [`scripts/open_sources.py`](scripts/open_sources.py) | The source opener: a worklist of pages for an agent, then the agent's dated record written back, all or nothing (O1 to O8) |
| [`scripts/draft_quiz.py`](scripts/draft_quiz.py) | Drafts a quiz from the stops' own facts; keeps only questions that pass J11 |
| [`scripts/record_video.py`](scripts/record_video.py) | The recorder: plays the real page, writes the film, captions, chapters, poster and a record, and checks the record (V1 to V8); `verify` re-checks a record later |
| [`scripts/test_journey.py`](scripts/test_journey.py) | 122 tests for all five, including the Cosmic Zoom journey and its record |
| [`assets/stage.html`](assets/stage.html) | The stage the builder fills: camera, moments, card, the scene for each kind of journey, controls, quiz, facts panel |
