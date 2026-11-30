# Friction: instant report run, 30 November 2026

Out of role. This is a fresh chatbot session following `base/INSTANT.md` to update `before.html`. It
ran without rendering or running anything, so every visual and behaviour check below was done by
reading the code.

## Where the kit fights itself

1. **Reveal cancels hover lift.** `.ak-js .ak-reveal.ak-in { transform: none }` (0,3,0) beats
   `.ak-card:hover { transform: ... }` (0,2,0). Put `ak-reveal` and `ak-card` on the same element, as
   the guide implies, and move 8's hover lift silently stops whenever the script runs. I wrapped
   each card and stat in its own `ak-reveal` div. The guide should say "reveal a wrapper, not the
   card", or the kit should fix the specificity.
2. **`ak-big` overflows in a grid.** It sizes by viewport (`clamp(2.4rem, 8vw, 4.2rem)`), not by
   container. "$84,200" in a 2-up grid at 375px, or a 4-up grid at desktop width, is wider than its
   card. I had to estimate glyph widths and set my own sizes. A report almost always has a stats
   grid, so this will hit most runs.
3. **`ak-big` uses the display serif, and there is no web font.** The kit says "no network", so
   Fraunces and Playfair never load and the fallback is Georgia. Georgia's old-style figures look
   wrong on financial numbers ("real typography" is promised). I switched figures to the sans
   stack. Either load nothing and use a sans for `ak-big`, or say which fonts to expect.
4. **No fallbacks.** `color-mix()` in `.ak-bar` and `.ak-field` has none, so in an older browser
   the whole `background` is dropped and the bars are invisible. `min(88svh, 820px)` has none
   either: without `svh` the opening collapses to the height of its text. I added both fallbacks.
5. **The kit's focus outline uses the accent.** A dark brand green on the dark band gives about
   3.6:1. I lightened it inside the dark band. Step 6.3 asks for contrast but the kit undercuts it
   for any dark accent.
6. **`.ak-open-inner` (60rem) does not line up with `.ak-wrap` (64rem) plus band padding**, so
   the title and the content below start at different left edges. I retuned it.

## Where the guide was unclear

7. **Kicker and lede from "the artifact's own words".** This report has one subtitle and a
   footer. I used the subtitle as the lede and repeated the footer ("Prepared for my business
   partner") as the kicker. That repeats words rather than inventing them, but the page now says
   it twice. Is a kicker required, or can it be left out when there are no spare words?
8. **Move 4, "bars for any comparison the artifact shows".** The October vs September table is
   a comparison of four metrics. Does it get bars too? Their widths would be my calculation, not
   the person's. I only converted the bars that already existed and kept the table as it was.
9. **Cropping versus "nothing may be lost".** Move 1 puts the photo behind the title with
   `object-fit: cover`, which crops it, more so on a phone. The guide is strict about keeping
   pictures byte for byte but says nothing about showing all of the picture. I flagged it under
   Check before sharing.
10. **Bands "alternate".** The opening is dark and fades to black, so a dark stats band right
    after it reads best, which gives two dark bands in a row. I took "alternate" loosely.
11. **"Under it, four short headings".** I took "under it" to mean the chat reply under the
    artifact. The repository's `AGENTS.md` contract uses a different `Chose:` shape (template,
    voice, look) and `[needs: ...]` markers. I followed INSTANT.md. The harness also injected
    `AGENTS.md` into context although I was told to read no other file; I did not act on it.

## What I had to guess or could not check

12. **The one-second test and the contrast on the photo** had to be judged without seeing the
    photo, because I did not open the embedded image. I relied on the kit's dark gradient plus a
    text shadow and a darker glass tint behind the lede.
13. **The photo line was kept by construction, not by comparison.** The edits stopped short of the
    `<img>` line and resumed at its closing `alt="One of our gardens">`. I did not diff it.
14. **The month switch's selector `.tabs button`** means no other button may sit inside `.tabs`.
    "Keep class hooks" covers this, but only if you read the artifact's script closely. A line in
    step 4 such as "check the selectors the script uses, not just the ids" would help.
15. **Count-up and the switch:** the kit handles a click during the count, which was good. With
    the count-up, a screen reader can hear the in-between numbers. That is minor, and the guide
    does not mention it.
