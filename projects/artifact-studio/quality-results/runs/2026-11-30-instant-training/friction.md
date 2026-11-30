# Friction: instant training run, 30 November 2026

Out of role. Short and honest.

## Where the guide was unclear

- **The Editorial opening has no kit class.** Cinematic gets `ak-open` and Command gets `ak-head`. Editorial says "the title huge on paper, the picture framed", but the kit has nothing for it. I wrote my own two-column grid (`ed-open`) and my own wrapper around the picture. The 60% phone cap only exists in `ak-open`, so for Editorial I capped the picture myself (about 42svh). I guessed at the picture's shape, since I could not see it.
- **`ak-frame` sits on the element itself.** Putting it on the `<img>` means editing the 53 KB line, and a push in or grain inside the frame needs a clipping wrapper anyway. I wrapped the picture in three divs and left the line untouched. The guide could say "wrap the picture, don't add a class to its long line".
- **The kicker comes before the title.** The only words that fit were the subtitle, which comes after the `<h1>`. I wasn't sure whether "do not move it" covers text too. I used CSS `order` so the code order stays the same. That was a guess.
- **Labelling figures "with the artifact's own words".** The 38% only has "up from" in the sentence. Its card label "Up from" is accurate but thin. The guide gives no fallback for a figure whose sentence doesn't name it.
- **The kit's table CSS expects `thead` and `tbody`.** The artifact's table had neither, so its header row would have been styled as a data row on a phone. I added both. The guide doesn't mention this.

## Where the rules clashed

- **Editorial "warm paper" versus move 6 "dark and light bands".** I used two dark bands, so the page is no longer all paper.
- **The brand colour on a dark band.** #1a4d8f falls to about 2:1 contrast on the ink. The kit has no light accent token, so I overrode `--ak-accent` inside `.ak-band-dark`. That bends "keep its brand colour".
- **Figure cards versus "every word stays".** The cards repeat numbers that are already in a sentence. I kept the sentence word for word and hid the cards from screen readers (`aria-hidden`), so they aren't read twice. The guide doesn't say whether that duplication is wanted.
- **"Clear pressed states" versus "do not rewrite its logic".** The answer buttons have no state attribute. I styled the open state from the inline style the original script writes (`.answer[style*="block"]`). That works, but it depends on how the script happens to write the style.
- **The kit's specificity.** `.ak-js .ak-reveal` replaces any `transition` on the same element. I moved reveals to wrappers where an element had its own hover transition, such as the checklist rows. The guide doesn't warn about this.

## What I could not check (no rendering)

- **Page length.** I estimated the phone length at about 1.5 times the original, right at the limit. I couldn't measure it.
- **Picture crop.** The 50% 45% position for the phone crop is a guess from the alt text.
