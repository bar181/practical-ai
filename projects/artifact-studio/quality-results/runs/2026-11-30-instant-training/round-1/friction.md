# Friction notes: instant transformation of the training page

Out of role. A fresh session followed `base/INSTANT.md` on `before.html` with the message in `message.txt`. Nobody has rendered `after.html` yet: no browser, no phone, no screen reader.

## Where the guide was unclear or rules clashed

1. **One picture, three rules.** Move 1 says to "always" put the artifact's photo full bleed behind the title. The Editorial signature says "the picture framed with depth". Move 7 covers "any other picture". With only one picture, Move 1 and the Editorial signature can't both hold, and the guide doesn't say which wins. I let Move 1 win because it says "always". A line such as "one picture: it opens the page; Editorial's frame applies only to a second" would settle it.
2. **The picture is an illustration, not a photo.** Its alt text says "An illustrated estimator...". Move 1 assumes a photo. Grading and grain on an illustration is a judgement call. Cover-cropping it to 88svh on a portrait phone may cut off the subject, and a chatbot can't see the composition without rendering it. `object-position: center 40%` is a guess, and I flagged it in the reply.
3. **Kit CSS bug: reveal beats hover lift.** `.ak-js .ak-reveal.ak-in { transform: none }` has specificity 0,3,0, which beats `.ak-card:hover` at 0,2,0. Any card that also reveals, which is the natural pairing, loses Move 8's hover lift, and the reveal's .9s transition replaces the card's .4s one. I added `.ak-js .ak-reveal.ak-in.ak-card:hover`. The kit should ship that rule, or tell you to put `ak-reveal` on a wrapper.
4. **"Labels may only repeat the artifact's own words" against bars.** The sentence gives 46% for October but no period for 38%. The only honest bar label was "up from", which reads oddly. Should the label be a month, "before", or nothing? The guide doesn't say.
5. **Kicker source.** There's no natural kicker, so I used "Training" from the `<title>`. The guide doesn't say whether the `<title>` counts as the artifact's own words.
6. **Numbers inside a sentence.** Moves 2 and 3 want big figures that count up, but here the figures sit mid-sentence. The guide doesn't say whether to count them inline or pull them out. Pulling them out duplicates content. I duplicated them into an `aria-hidden` chart beside the sentence. Hiding visible text from screen readers is a judgement the guide doesn't cover.
7. **The scripts-off check against keeping the logic.** In the original, the answers are `display: none` and only a script shows them, so step 6.3 ("reads with scripts off") can't pass without some change. I added `<noscript><style>.answer{display:block}</style></noscript>`. Step 4 says not to rewrite logic. Is this allowed? It's a guess.
8. **Fonts.** The kit names Fraunces and Inter but also says "no network", so they never load. "Real typography" then rests on Georgia, whose old-style figures make the giant numerals uneven. The guide doesn't say whether a font link is allowed.
9. **The brand accent on dark bands.** "Keep its brand colour as the accent" plus "strong contrast" fails for a dark brand colour. #1a4d8f on the ink band, used for the focus ring and accent rules, has too little contrast. The kit has one accent token and no light tint, so I added `--ed-accent-light`.
10. **Small kit gaps.** `.ak-bar` needs a width, and the kit doesn't say to set it inline (`style="width: 46%"`). `.ak-glass` has a 22px radius, so a glass pill needs an override. `.ak-open-inner` has a 60rem max width and isn't centred, so the title doesn't line up with `.ak-wrap` content (64rem, centred). I overrode it.
11. **Additions beyond the kit.** The guide says "add the kit's script after it" but not whether other new behaviour is allowed. I added a read-only progress meter for the checklist and a CSS `:has()` open state for the Show answer buttons, and listed both in the reply.
12. **"Four short headings" against completeness.** Chose has to name the direction and every move, and Check before sharing has to name every number. "Short" and "complete" pull against each other, and my reply is not short.

## What I had to guess

- That Editorial should still use two dark bands (Move 6), though its signature says "warm paper".
- That duplicating 46% and 38% doesn't count as "changing" the content, since every original sentence is still there word for word.
- Where the picture's subject sits, and so how to crop it.

## Honest notes on the test set-up

- When I read `base/INSTANT.md`, the harness injected the project's `CLAUDE.md` and `AGENTS.md` into my context. I didn't ask for them or follow them, but I saw them. Their output contract matches INSTANT's four headings, so it probably made no difference.
- I used shell tools (`awk`, `grep`, `diff`) to view the file without the 53 KB base64 line, and to tick off the contract string by string. A chatbot would have the whole file, base64 included, in its context and would tick the list by eye. My check was stricter than a chatbot's would be.
- I edited in place around the picture line, which is a single line. The picture is byte-identical: `diff` on that line is empty.
