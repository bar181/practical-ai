# Friction: instant dashboard, 30 November 2026

Out of role. What a fresh chatbot following `base/INSTANT.md` hit while redesigning the crew
dashboard. I read only `before.html`, `message.txt` and `INSTANT.md`, ran no code and rendered
nothing, so every visual claim below is reasoned, not seen.

## Where rules clashed

1. **Brand colour against the Command field.** The guide says keep the brand colour as the accent
   and defines it as the header, button or chart colour. Here the header and buttons are a dark
   slate (#34495e) that disappears on the dark Command field and fails as text on it; the chart is
   a blue (#3498db). I took the chart blue and kept the slate as a background glow. The guide could
   say: pick the brand colour that reads on the direction's field.
2. **"Nothing may be lost" against `ak-window`.** The window crops. This photo is 4:3 (I only knew
   by decoding the JPEG header from the base64 by eye, which most chatbots will not do); the window
   hides about a sixth of its height. I judged a crop that drifts to be a treatment, not a loss, and
   said so in the reply. The guide could say whether cropping counts, or point to `ak-frame` when the
   whole picture must show.
3. **Kicker with no sentence.** The header holds a title and one meta line. The guide says to leave
   the lede out without a sentence but says nothing on the kicker. I used the meta line as the
   kicker and moved it above the title. Step 5 forbids moving pictures; it is unclear whether
   reordering a line of text counts as "moved" for the note. I listed it to be safe.

## Kit defects I worked around

4. **`ak-scroll` fades the last column on wide screens.** The mask fades the right 12% always, even
   when the table fits, so the Value column is faded until hover (and for good on a touch tablet). I
   added a media query that drops the mask above 42rem. The kit should fade only on narrow screens.
5. **`ak-window` drift can open a gap.** The shift turns positive once the window's top passes
   above the viewport, which moves the image down and can show an empty strip at the top. I offset
   the image by -10% so the drift range is centred.
6. **`ak-grid` and the first screen.** Its 14rem minimum gives one figure per row on a phone, which
   pushes three of the four figures off the first screen that Command promises. I used two columns
   on a phone and four on wider screens. `ak-h2` is also large inside dashboard cards; I scaled it
   down there.

## What the guide does not warn about

7. **Count-up on text a script reads.** `sortTable` sorts by each cell's text. A `data-ak-count` on
   a table cell would break a sort made mid-count. I put count-up only on the four figures (the kit
   stops when the crew switch changes them) and on the chart amounts. One line in step 4 would help.
8. **Status colours.** The original green, orange and grey fail 4.5 to 1 on white. On the dark cards
   green and orange pass; the grey was borderline, so I lightened it. The guide does not say whether a
   status colour may change.

## Guesses

- Additions not named in the guide, taken as "Finish": a sticky glass bar for the crew pills, a
  sort arrow drawn by CSS on each heading (a symbol, not a word), and a short stagger on the figures.
- I dropped the `&nbsp;` before each chart amount to put the amount in its own span for count-up.
  It was spacing, not content.
- The sort headings are not keyboard reachable in the original. Fixing that means new logic, which
  step 4 forbids, so I left it and said so.
