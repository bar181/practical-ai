# Friction: instant dashboard run, 30 November 2026

Out of role. I ran as a chatbot: I read the guide and the artifact, and copied and edited the file around the embedded photo. I rendered nothing and ran nothing, so every layout figure below is worked out by hand, not measured.

## Where the guide was unclear or the rules clashed

1. **"Add its classes" fails on an artifact with its own CSS (the top point).** This artifact's own rules beat the kit's single-class rules: `.kpi .value`, `.header h1` and `.panel h2`. A guide followed literally gives `ak-big` at 24px, `ak-title-sm` at 22px and `ak-h2` at 16px, so the page looks almost the same, the failure the guide warns about. The guide never says to remove or override the artifact's own styles. I replaced the original style block and kept every class name. A line such as "replace the artifact's own presentational CSS; keep its class names" would settle it.
2. **The kit's phone table clashes with the length rule.** With five columns, `ak-table`'s default `minmax(7.5rem, 1fr)` gives two tracks on a phone, so each job takes three grid rows. By my arithmetic that makes the table more than twice its old height and the page about 1.8 times as long, over the "half again" limit. I overrode the row grid to `max-content 1fr max-content`, two rows per job, which comes to about 1.46 times. The guide could give a denser default for tables of four or five columns.
3. **Kit bug in the Command header.** `.ak-title-sm { margin: 0 }` and `.ak-kicker { margin: 0 0 .6rem }` come after `.ak-head > * { margin-inline: auto }` and have the same specificity. On a screen wider than 64rem, the title and kicker sit at the left padding while the `ak-wrap` content below is centred. I added a page rule to fix it.
4. **"Sized to fit its card" is vague.** On a two-up phone grid, `ak-big` at its 2rem floor leaves "$21,450" tight at 375px and overflowing (it is `nowrap`) at 320px. I set `clamp(1.6rem, 22cqi, 3.75rem)` and lowered `ak-stat` to 6.5rem on phones, so the four figures fit the first screen. This is a guess I could not check.
5. **Which colour is the brand?** The guide counts the header, the buttons or the chart. Here the header and buttons are slate (#34495e) and the chart is blue (#3498db). Slate does not work as an accent on a dark Command header: the focus ring and active states would not show. I chose blue as the accent and deepened slate into the ink. The guide says nothing about the kit's ink or its warm paper on a cool-toned dashboard, so I cooled the paper as well.
6. **Reveals against "figures appear at once".** Move 5 puts reveals on every section. On a Command page, a reveal on the figure cards would fade the figures in, which works against the Command signature. I left reveals off the first band. The guide could say so.
7. **Contrast in the artifact's own colours.** The original status colours (#27ae60 is about 2.9 to 1 on white) fail the guide's 4.5 to 1 rule. I darkened them, and I wrapped each status word in a pill span (the cell's text is unchanged, so the sort still works). I assumed both changes count as restyling. The kit's phone `data-label` label also takes the cell's status colour, so I set it back to ink.

## What I guessed

- The guide doesn't say whether to show the step 1 contract list to the person. I kept it to myself and put the figures to check in the note.
- The photo's shape is unknown, so the 16:10 `ak-window` crops it by an amount I can't see.
- `ak-band` padding is generous for a dashboard, so I used the band colours with slimmer padding of my own.
