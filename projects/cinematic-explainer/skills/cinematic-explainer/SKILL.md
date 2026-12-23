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
                  "N": { "title": "Page title", "url": "https://...", "opened": "2026-12-23" } },
     "stops": [ { "id": "check-in", "name": "Check-in", "measure": "10 minutes",
                  "plain": "...", "comparison": "...", "narration": "40 words at most",
                  "facts": [ { "says": "check-in takes 10 minutes", "source": "H",
                               "quote": "Check-in takes 10 minutes." },
                             { "says": "9 hours", "source": "H", "quote": "...", "calc": "12 * 45 / 60" } ],
                  "picture": "<g fill='none' stroke='currentColor' stroke-width='3'>...</g>" } ] }
   ```

   `axis` and `sources` are objects; every source has a `file` or a `url`. Copy a number into
   `says` exactly as the quote writes it: if the source says "three days", the screen says
   "three days", not "3 days".
3. **Back every number.** Every digit on screen appears in a fact on the same stop. Each fact quotes
   its source word for word: the person's material, a page you opened (record its title, address
   and the day), or `[check]` when you could not open one. Never present a remembered figure as
   sourced. Put arithmetic in `calc`; the checker redoes it.
4. **Check the journey before drawing.** If you can run code:
   `python3 scripts/check_journey.py journey.json`. Fix every error (J1 to J9). Show the person the
   list of stops and the open `[check]` items, and ask them to confirm or supply the source.
   If you cannot run code, apply the same rules by reading, and say the check was by reading.
5. **Draw one picture per stop:** SVG shapes in a 320 by 180 box, line art in `currentColor`, one or
   two accent shapes with class `a` or `s`. Recognisable at a glance; no images, no scripts.
6. **Build the page.** If you can run code:
   `python3 scripts/build_explainer.py journey.json -o explainer.html` (add `--draft` only when the
   person accepts open checks; the page then says DRAFT). Otherwise build the stage that
   [`base/INSTANT.md`](../../base/INSTANT.md) describes, with its in-page check.
7. **Look at it.** At desktop and phone width, with the keyboard, and with reduced motion. Every stop
   reads, the camera moves, nothing overflows.

## The output

1. The page, as one HTML file.
2. The journey file (`journey.json`), when the person will edit or rebuild it.
3. A short note: the journey and why; the check's verdict (stops, figures on screen, figures traced
   to a quoted source, open items by stop); which sources were opened; what to check before sharing.

## Rules

- No invented facts, numbers, sources or quotes. "Not yet checked" is a correct answer.
- Mark anything assumed: the audience, the journey, a comparison that is a judgement.
- Pictures are drawn in code. No real person's image; any outside image needs its licence and credit.
- Designed for is not tested on. Say where the page was opened and where it was not.
- Never send, post, publish or share. A person decides.

## Files in this skill

| File | What it is |
| --- | --- |
| [`journey-format.md`](journey-format.md) | The journey file, field by field, and the rules J1 to J9 |
| [`journey.schema.json`](journey.schema.json) | The same shape as JSON Schema, for editors and validators |
| [`scripts/check_journey.py`](scripts/check_journey.py) | The checker: the same verdict every time, as a report or `--json` |
| [`scripts/build_explainer.py`](scripts/build_explainer.py) | The builder: checks, then writes one self-contained page |
| [`scripts/test_journey.py`](scripts/test_journey.py) | 34 tests for both |
| [`assets/stage.html`](assets/stage.html) | The stage the builder fills: camera, card, ruler, controls, facts panel |
