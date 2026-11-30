# Friction: instant report run, 30 November 2026

Out of role. This was a fresh session working from `base/INSTANT.md` alone, on a small monthly report: a header, one embedded photo, a two-tab month switch, four figures, a table, two bars and a decision box.

## Where the guide was unclear

- **Direction.** "An update" points to Cinematic, but the page also has a month switch and four KPI tiles, which is how the guide describes Command. I chose Cinematic and took Command's dark glass cards for the figures. The guide doesn't say whether mixing two directions is allowed.
- **Wrapping the photo when the title comes first.** Step 5 says "wrap it where it is as the opening if it is already near the top". Here the `<header>` comes before the `<img>`. I wrapped both in `ak-open` with the header first. That works because the kit positions the image absolutely, but the guide never says that order inside `ak-open` doesn't matter. A cautious reader might think the title has to follow the image.
- **`--ak-focus` needs eyes.** "Set `--ak-focus` to keep the subject in view" assumes I can see the picture. In this test I couldn't decode the embedded image without running code, so I guessed `50% 50%` and listed it under Assumed. I also couldn't know the image's resolution. Full-bleed plus the 1.16 push-in may blur a small photo, so I put it under Check before sharing.
- **The artifact's own CSS.** The guide says "copy its style" but not what to do with the existing stylesheet. Kept as it was, `header { background: green; padding; radius }` and `.photo { border-radius; margin }` would have broken the opening. I rewrote those rules and kept every selector and id the script uses. A one-line rule would help: "restyle the artifact's own rules that fight the kit; keep the ones its script needs."

## Where rules clashed

- **Brand accent on dark bands.** The brand green #2e7d32 is about 5.1 to 1 on white but under 3 to 1 on the kit's dark ink. The kit uses `--ak-accent` for `.ak-accent` text and for focus outlines. I added a lighter tint (#a5d6a7) for numbers on dark. The guide says nothing about a dark brand colour on a dark field.
- **`ak-big` vs a two-column grid on a 320px phone.** The kit's minimum of 1.7rem leaves about 103px of card width for "$84,200", which only just fits. I lowered the minimum to 1.6rem for the figures. "Sized to fit its card" is the right idea, but the kit's own minimum can overflow.
- **`ak-scroll` on a narrow table.** "A wide table goes in `ak-scroll`" is clear, but `ak-scroll table { min-width: 34rem }` would force sideways scrolling on a three-column table that fits a phone. I left it out. A note on what counts as "wide" would help.
- **"Keep each value as text beside its bar."** The original put the amount inside the bar fill. Following the rule meant moving it out. I listed that as a move, but the guide could say it plainly.

## What I guessed

- The kicker: the header's subtitle line is the only short label in the artifact's own words, so I moved it above the title. The guide's kicker rule allows it, but moving it changes the reading order. I listed it under Check before sharing.
- No lede: there is no sentence to use, so I left it out, as the guide says.
- I kept the original's amber (#ffa000) for the decision as a second colour from the artifact itself. The guide only talks about one brand colour.
- Move 7 (a second photo treatment) can't apply with one photo. I still used seven of the eight moves.
- The original footer was #888 on #f5f5f5, about 3.3 to 1, so it failed the 4.5 to 1 rule. Moving it onto the dark band fixed that as a side effect.

## Process notes

- I viewed the file through a shell `sed` with the base64 shortened, and copied it with `cp`. A chatbot would have the artifact in context and wouldn't need either. The edits were two exact-string replacements on either side of the photo line, so the `data:` address was never retyped or moved.
- I didn't render the page, so the visual results above are reasoned, not seen.
- When I opened `base/INSTANT.md`, the harness also loaded `projects/artifact-studio/AGENTS.md` and `CLAUDE.md` into context. I didn't follow them, and their delivery note headings match the guide's, so nothing clashed.
