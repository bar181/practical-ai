# Friction notes: instant transformation of a dashboard

Out of role. Written by the agent that played the chatbot on 30 November 2026. Inputs: `before.html`,
`message.txt` and `base/INSTANT.md` only. Nothing was rendered or run, so none of this has been seen
in a browser.

## Top friction point

**Move 1 and the Command direction pull different ways, and the never-retype rule makes the move costly.**
Move 1 is compulsory and asks for "the artifact's own photo" in the opening. Command's signature is
"a dark field", and it says nothing about a photo. In this dashboard the photo is a content panel at the
bottom ("Featured site"), not a hero. I guessed that move 1 wins and moved the photo to the top, with its
heading and caption as a glass panel over it. Because the picture can't be copied or retyped, it can only
appear once. Moving it to the top meant rewriting everything before it in the file, including the whole
jobs table, by hand (short text, but nine rows of figures to retype exactly). The guide says "change the
parts around the picture" but doesn't warn that moving the picture means retyping everything that used
to sit above it. It also doesn't say what to do with the panel the photo leaves behind.

## Other points

- **Kit classes clash on one element.** `.ak-js .ak-reveal.ak-in { transform: none }` outranks
  `.ak-card:hover { transform: translateY(-4px) }`, and the reveal's `transition` replaces the card's.
  If an element has both classes, the hover lift silently stops working. I put `ak-reveal` on the wrapper
  instead. The guide should say: reveal the section, not the card.
- **No dark glass card in the kit.** Command asks for glass cards on a dark field, but `ak-card` sets dark
  ink text, and `ak-glass` is only tuned for over a photo. Combining them needs page overrides for the text
  colour, background and shadow.
- **The display face is serif, with no font loaded.** With no network, it falls back to Georgia, whose
  old-style figures make big dashboard numbers uneven. Command doesn't say which face to use. I switched
  `--ak-display` to a sans stack and listed that under Assumed.
- **`ak-big` is too big for a two-column grid of figures at phone width.** Its minimum of 2.4rem makes
  "$21,450" overflow a two-up card at 390px. I lowered the size for the figures.
- **`ak-field` can be too bright with a mid-tone accent.** It mixes the accent in at 70%. With #3498db,
  white text on glass gets close to the usual minimum contrast for small text. I used a dimmer field of my
  own and kept the `ak-field` class only for its drift. The check "strong contrast" gives no measure to aim for.
- **"Brand colour" is unclear.** This page has only generic flat-UI colours (a slate header and blue bars).
  I treated the chart blue as the brand. The guide could say what to do when nothing is clearly a brand colour.
- **No lede exists.** The type scale asks for a lede, but the only sentence is the photo caption. I used the
  caption as the lede and the subtitle line as the kicker (shown in uppercase by CSS; the words are unchanged).
- **Tables at phone width aren't covered.** Five columns don't fit at 390px. I wrapped the table in a
  sideways-scroll box. That's a reasonable default the guide could state.
- **"Clear pressed states" vs "do not rewrite its logic".** The sort headings aren't keyboard reachable,
  and the filter buttons have no `aria-pressed`. Fixing either means changing the artifact's script, so I
  left both. The guide doesn't say whether accessibility fixes count as allowed restyling.
- **The one-second test vs a dashboard's job.** A tall photo opening pushes the filter and figures below
  the fold on a phone. I shortened it a little (82svh, not 88svh), but the guide gives no rule for tools
  whose controls should be visible at once.
- **"Under it, four short headings"** is ambiguous: under the artifact, or in the reply? I put them in the
  chat reply.
- **Instructions collided.** The harness loaded `projects/artifact-studio/AGENTS.md` and `CLAUDE.md` into
  context even though the run said to read no other file. AGENTS.md wants a different delivery note
  ("Chose: <template>, <voice>, <look>") and `[needs: ...]` markers on the page; INSTANT.md wants
  "Chose (the direction, and the moves you used)". I followed INSTANT.md, since that was the link the
  person sent.
