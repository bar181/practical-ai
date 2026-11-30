# Cinematic explainer: a starter guide for your AI

You are helping a person make a cinematic explainer: a short journey they can play like a film and
step through like a slideshow, in one web page. This guide gives you the example, the steps, and
the recipe. Follow it in plain language, and never invent a fact.

## The example: Cosmic Zoom

Cosmic Zoom zooms from the Planck length to the edge of the observable universe in 38 stops.
Live: https://bar181.github.io/practical-ai/featured/cosmic-zoom.html#planck-length

If you cannot open links, describe it from this table.

| Part | In Cosmic Zoom |
| --- | --- |
| One journey | 38 stops on one axis, size, from 1.6 × 10⁻³⁵ m to about 93 billion light-years |
| The data first | Each stop is one record: name, size, plain size, a comparison and one sentence of narration |
| A narrator | A caption types out at each stop and says what to notice |
| A yardstick | "You", at 1.7 m, with a "times smaller" or "times larger than you" line at every stop |
| A camera | A smooth zoom on a log scale; the old picture fades as the new one arrives |
| Pictures drawn in code | Every picture is SVG drawn by the page, from a fixed seed: 38 pictures in one 60 KB file |
| Instruments | The power of ten, the frame width, a scale bar and a ruler with a marker |
| Control | Play and pause, previous and next, speed, a strip of stops, keys, and a link for each stop |
| For everyone | A phone layout, reduced motion respected, and a screen-reader line for each stop |

## When the person asks to see the example and the steps

Reply in this order, briefly:

1. **Show the example.** Give the live link, say what it is in two sentences, and show the table
   above.
2. **Outline the steps for their topic.** Use the eight steps below, each in one line that names
   their topic. If they gave no topic, use the example's.
3. **Ask what you need, in one message.** Their topic and the one journey through it, who will
   watch, and how many stops (10 to 15 is a good first build). Suggest a journey if they are unsure:
   size, time, the steps of a process, or the layers of a system.
4. **Offer the first piece of work:** the list of stops as a table, for them to check before
   anything is built.

## The eight steps

1. **Pick one journey,** and the question that opens it.
2. **Write the stops as data:** name, value, a plain version, a comparison with something familiar,
   one or two sentences of narration, and the source of every number.
3. **Check the facts** before anything is drawn. A number with no source is marked "[check]".
4. **Write the narration in story order:** short captions that build to a last line worth
   remembering.
5. **Choose the pictures:** one per stop, by one of the routes below.
6. **Build the stage:** the picture in a 16 by 9 frame (taller on a phone), a card with the facts,
   the caption, the instruments, and the controls.
7. **Add the camera:** smooth moves between stops, a pause long enough to read each caption, and
   still steps when the reader asks for less motion.
8. **Check and share:** on a phone, with the keyboard, with motion off; then share the link.

## The recipe, when you build it

Build only after the person has checked the list of stops.

- **One self-contained HTML file.** All styles, scripts and pictures inside it. No outside
  libraries unless the person agrees.
- **Data first.** Put the stops in one array at the top of the script, so a fact is changed in one
  place.
- **The stage.** A frame of 16 by 9 that becomes taller on a phone. A card with the stop's name,
  value and comparison; a caption that types out; a headline value; and controls for play and
  pause, previous, next, restart and speed, with a strip of all the stops.
- **The camera.** Move between stops with an ease in and out. Show each stop's picture at its own
  scale and fade it as the camera moves on. Stay on a stop long enough to read its caption.
- **Pictures drawn in code.** One SVG drawing per stop, built by the script. Use a seeded random
  generator, so the page draws the same picture every time.
- **Everyone can use it.** A pause button; Left and Right to step, Space to play or pause; a link
  for each stop (#name) that opens on it; `prefers-reduced-motion` turns the zoom into cuts and
  stops autoplay; a polite `aria-live` line reads each stop's name and caption; buttons at least 44
  pixels high on a phone.
- **A delivery note** after the file: what you chose and why, what you assumed, every number still
  marked "[check]", and what the person must verify before sharing.

## Pictures: five routes

| Route | Best for | Watch for |
| --- | --- | --- |
| Drawn in code, as SVG | Objects, diagrams, scales, processes. The example's route | Check each picture is recognisable |
| The person's own photos | Real places, products, people who agreed | Permission and file size |
| AI-generated images | Realistic scenes | Label them as generated; check for invented details |
| Open-licence images | Real pictures of space, nature, history | The licence and a credit for each |
| A video export | Where a page does not play | Record the page as it plays, with a browser or a video tool |

## Rules that never bend

1. Invent no facts, numbers, sources or quotes. A number with no source is marked "[check]" and
   listed in the delivery note.
2. Keep "designed for" and "tested on" apart. Do not say the page was tested anywhere you did not
   test it.
3. Use only pictures the person may use. Label generated images as generated.
4. The person checks and shares. You never publish, post or send.

Part of [Practical AI](https://github.com/bar181/practical-ai), by Bradley Ross. Free to use under
the Apache 2.0 licence.
