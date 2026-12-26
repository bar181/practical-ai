# Cinematic Explainer: one checked journey, played like a film

You are making one cinematic explainer for the person, now: a short journey they can play like a
film and step through like a slideshow, in one web page, where every figure on screen shows where
it came from. Do not ask questions first. Their message gives you the topic or the material; choose
the rest and say what you chose in the note at the end.

The model is [Cosmic Zoom](https://bradley.academy/featured/cosmic-zoom.html#planck-length): 38
stops from the Planck length to the edge of the observable universe, each with a picture, a
headline figure, a comparison, a caption and a link of its own.

## What the result must be

- **Striking.** A dark stage, a large picture drawn in code for every stop, and something that
  moves inside it when the stop arrives: lines that draw themselves, parts that appear one by one,
  a level that fills, a headline figure that counts up. A camera move between stops, a scene that
  shows where you are in the journey, and a title screen with Play. Someone who sees it should ask
  how it was made. A tidy page of paragraphs has failed.
- **Worth remembering.** A practical line on the stops where the viewer will act (the words to say,
  the thing to do), and a "Check yourself" quiz at the end whose every answer shows the quote
  behind it.
- **Checked.** Every number a reader sees is backed by a fact on the same stop, and every fact
  quotes its source. The page counts this itself and shows the count. Nothing is invented.
- **Theirs to control.** It plays only when they press Play, pauses at any time, steps with the
  arrow keys, and gives every stop its own link.

## The steps

1. **Pick one journey.** One axis the reader travels along: size, time, the steps of a process, or
   the layers of a system. Write the question that opens it. From the person's own material, the
   journey is usually its steps or its timeline.
2. **Write 10 to 15 stops as data,** or fewer if the material supports fewer: a short journey
   beats an invented stop, so say how many and why. One record per stop, in one array at the top of the script:

   ```js
   { id: "check-in",                       // lowercase-with-hyphens: the stop's link, #check-in
     name: "Check-in",
     measure: "10 minutes",                // the headline figure or phrase
     plain: "Walk round the bike with the customer.",
     comparison: "About as long as it takes to drink a coffee.",
     narration: "One or two short sentences, 40 words at most, that say what to notice.",
     tip: "“It takes 10 minutes, side by side with you.”",   // optional: words to say, a thing to do
     moment: ["reveal", "count"],          // what moves in the picture: draw, reveal, count, fill
     facts: [ { says: "check-in takes 10 minutes", source: "notes",
                quote: "Check-in takes 10 minutes." },          // the source's exact words
              { says: "$125", source: "notes", quote: "...", calc: "85 + 40" } ],  // arithmetic, shown
     picture: "<g class='r1' fill='none' stroke='currentColor' stroke-width='3'>...</g>" }  // SVG, 320 by 180
   ```

   And, after the stops, 4 to 6 quiz questions, each about one stop:

   ```js
   { stop: "check-in", ask: "How long does check-in take?",
     choices: ["5 minutes", "10 minutes", "20 minutes"], answer: 1 }   // answer counts from 0
   ```

   The right answer must be backed by that stop's facts: its figures in a sourced fact, or its
   words in a quote. A wrong answer must not be: never offer a "wrong" choice the stop says is true.
   Make wrong answers a newcomer might believe (a figure from another stop, a common mix-up, the
   old rule), never an impossible one. Ask for the exact figure, not a bound ("at least 5" makes
   "at least 2" true too). Put the right answer first, second and last in turn, never mostly in
   the middle.

3. **Back every number.** Every digit in a stop's name, measure, plain line, comparison, tip or
   narration must appear in that stop's facts. Each fact quotes its source word for word:
   - **The person's material** (`source: "notes"`): quote their exact words, one passage per
     quote. To use two passages, write two facts. Something they tell you in the chat counts too.
   - **A page you opened in this chat:** give its title and address in a `sources` list, and quote it.
   - **Anything else,** including a figure you remember but did not open: write `source: "[check]"`.
     It will show on screen as "Not yet checked". Never present a remembered figure as sourced.
   - **Arithmetic** goes in `calc` (numbers and + - * / only) and is worked out in the page.
4. **Draw one picture per stop, and give it a moment.** SVG shapes in a 320 by 180 box: line art
   in `currentColor`, one or two shapes filled with class `a` (the accent) or `s` (a soft accent).
   No text in pictures except a symbol, no images, no scripts. Then pick its moment: `draw` for a
   route, a curve or an outline; `reveal` for parts shown in order (give them classes `r1`, `r2`,
   up to `r6`: the layers of a cut-open object, the items on a list); `count` when the headline
   figure is the point; `fill` for a level that rises (class `f`: a cup, a tank, a bar). Draw the
   picture so its moment says something: a cherry cut open layer by layer, a curve that climbs as
   the heat does. Draw big: the picture fills most of the frame, not an icon in the middle. Choose
   the one stop that matters most and give it a longer moment (3 to 5 seconds, several parts: a
   cup filling to the line while the shot timer counts). Write the headline as a line worth
   remembering where it helps ("10 minutes, side by side"), with its figure in digits: the check
   counts digits, so a figure in words ("ten") escapes it.
5. **Build the stage** (below) in one self-contained HTML file. No outside libraries, fonts or images.
6. **Run the page's own check** (below) and fix every number it flags before you deliver.

## The stage

- A title screen with the title, the question, and two buttons: "Play the journey" and "Step through it".
- A frame, 16 by 9 (4 by 3 on a phone), holding the stop's picture, its headline figure in large
  type, and its number. Beside it, or under it on a phone, a card: "Step 3 of 12", the name, the
  plain line, the comparison, and the narration typing out. Under the card, a button "N facts
  behind this stop" that opens a panel listing every fact on every stop with its quote and source,
  and the calculation where there is one. Facts marked [check] carry a "Not yet checked" label.
- Under the frame, a scene drawn from the stops, by the kind of journey: for **steps**, a winding
  path with a station per stop, lit up to the current one, which pulses, with its name; for
  **time**, a timeline that fills to the current stop; for **layers**, a stack of slabs with the
  current one slid out and named; for **size**, a ruler on a log scale with a glowing marker.
  Clicking a station goes there. Draw it at the width it is shown, so its labels stay readable on a
  phone.
- The moments, in the script: `draw` sets `pathLength="1"` on each stroked shape and animates
  `stroke-dashoffset` from 1 to 0; `reveal` shows `.r1`, `.r2`, ... about 0.7 seconds apart by
  fading their opacity; `fill` animates `clip-path: inset(100% 0 0 0)` to `inset(0)` on `.f`;
  `count` counts the headline's first figure up from zero in about 1.3 seconds, then shows the
  measure exactly. Each ends in the complete picture.
- On the card, under the comparison, the stop's tip in a tinted box, labelled once for the journey
  ("Say it at the counter", "Try it"). The best tips are what to do when it goes wrong ("Sour and
  fast? Grind finer.") and the words to use with a customer.
- "Check yourself (N)" in the controls, glowing when the last stop arrives, and the key Q. One
  question at a time; after a choice, mark the right one and the wrong one picked, show "Right." or
  "Not quite. It is ...", then the quote and source that back the answer, with "Next question" and
  "Go to this stop". At the end, the score and "Try again".
- Controls: back to the start, previous, Play or Pause, next, speed (1×, 1.5×, 2×). A strip of every
  stop as buttons. Every button, the facts button included, at least 44 pixels high on a phone.
- On a phone, keep the controls in reach: stick them to the bottom of the screen. Keep the frame in view: when the title screen closes or a stop changes, move focus
  with `focus({ preventScroll: true })` and never scroll the frame off screen. Scroll the strip of
  stops sideways with `strip.scrollTo({ left })`, never `scrollIntoView`, which moves the page too.
- The camera: the new picture arrives from a little larger and blurred, the old one shrinks and
  fades, in under a second. It must be safe to interrupt: when the reader asks for another stop
  mid-move, cancel the running move, timers and moment, remove every old picture, and always end
  with the current picture fully shown. Test it by holding an arrow key down. Each stop stays for its narration's reading time (about 2.6 words a
  second, plus 2.5 seconds, at least 5), with a thin progress line.
- Links: a source link only if its address starts with http:// or https://.
- Keys: Left and Right step, Space plays or pauses, F opens the facts, Q opens the quiz. Each stop's link (#check-in)
  opens on it, and the address updates as the reader moves.
- For everyone: with `prefers-reduced-motion`, no camera moves, no moments, no typing, no autoplay;
  every picture and figure appears complete. A polite
  `aria-live` line reads each stop's name, measure and narration.
- A footer: the tally from the check, and, for invented examples, a line saying so.

## The page's own check

Put this in the script, run it once at load, and print its tally in the footer. It applies fixed
rules: a fact's number must be in its quote or be its worked result; a number on screen that no
such fact on its stop gives is not yet checked; a quiz's right answer is backed by its stop, and no
wrong answer is.

```js
function checkStops(stops, quiz = []) {
  const nums = t => [...String(t || '').replace(/[⁰¹²³⁴⁵⁶⁷⁸⁹⁻]/g, c => '0123456789-'['⁰¹²³⁴⁵⁶⁷⁸⁹⁻'.indexOf(c)]).matchAll(/(\d[\d,]*(?:\.\d+)?)(?:\s*(%|per\s?cent|percent|thousand|million|billion|trillion|quadrillion|k\b))?|([¼½¾⅓⅔⅛⅜⅝⅞①-⑳])/gi)].map(m => { if (m[3]) return m[3]; let n = m[1].replace(/,/g, ''); if (n.includes('.')) n = n.replace(/0+$/, '').replace(/\.$/, '') || '0'; const sc = (m[2] || '').toLowerCase().replace(/\s+/g, ' '); return n + ({'%': '%', 'percent': '%', 'per cent': '%', 'k': ' thousand'}[sc] ?? (sc ? ' ' + sc : '')); });
  const near = (a, b) => Math.abs(a - b) <= Math.max(0.005 * Math.abs(a), 0.005);
  let figures = 0, backed = 0; const open = [];
  for (const s of stops) {
    const ok = new Set();
    const onStop = new Set((s.facts || []).flatMap(f => nums(f.quote)));
    for (const f of s.facts || []) {
      if (!f.source || f.source === '[check]') continue;
      const quoted = new Set(nums(f.quote));
      const r = f.calc && /^[\d\s+\-*/().]+$/.test(f.calc) ? Function('return (' + f.calc + ')')() : null;
      if (r !== null) for (const x of nums(f.calc))   // a calculation's inputs are quoted on the stop, or are units
        if (!onStop.has(x) && !['60', '24', '7', '12', '365', '100', '1000'].includes(x)) open.push(s.name + ': ' + x + ' in ' + f.calc + ' is not quoted');
      for (const n of nums(f.says)) {
        if (quoted.has(n) || (r !== null && near(+n, r))) ok.add(n);   // in the quote, or the worked result
        else open.push(s.name + ': ' + n + ' is not in its quote');
      }
    }
    for (const field of ['name', 'measure', 'plain', 'comparison', 'narration', 'tip'])
      for (const n of nums(s[field])) { figures++; if (ok.has(n)) backed++; else open.push(s.name + ': ' + n); }
    s.backed = ok;
  }
  const low = t => String(t || '').toLowerCase().replace(/["'`’‘“”]/g, '').replace(/\s+/g, ' ').replace(/\.$/, '').trim();
  const units = c => [...String(c).matchAll(/\d[\d,.]*\s*(?:(?:to|and|or|of|a|the|per)\s+)*([a-z]+)/gi)].map(m => m[1].toLowerCase().slice(0, 4));
  for (const q of quiz) {     // a choice is true when the stop backs it: its figures with their units, or its words in a quote
    const s = stops.find(x => x.id === q.stop);
    if (!s) { open.push('Quiz: no stop ' + q.stop); continue; }
    const sourced = (s.facts || []).filter(f => f.source && f.source !== '[check]');
    const said = sourced.map(f => low(f.says + ' ' + f.quote)).join(' ');
    const holds = c => nums(c).length ? nums(c).every(n => s.backed.has(n)) && units(c).every(u => new RegExp('\\b' + u).test(said))
      : /[a-z]{3}/.test(low(c)) && sourced.some(f => new RegExp('(^|[^a-z0-9])' + low(c).replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '([^a-z0-9]|$)').test(low(f.quote)));
    q.choices.forEach((c, k) => { if (holds(c) !== (k === q.answer))
      open.push('Quiz on ' + s.name + ': "' + c + '" ' + (k === q.answer ? 'is not backed by the stop' : 'is true, but marked wrong')); });
  }
  return { figures, backed, open };  // footer: "31 figures on screen, 31 backed by a quoted fact · 5 quiz questions"
}
```

Mark every stop that has an open item with "Not yet checked" on its card.

## Deliver

The page first: as an artifact, a canvas, or a file the person can open. Under it, a short note:

1. The journey you chose, and why, in one line.
2. The check's tally: figures on screen, how many are backed by a quoted fact, the quiz questions,
   and every item still open, by stop.
3. Which sources you opened, and which figures you could not check.
4. What to check before sharing: every "Not yet checked" figure, and any comparison that is a
   judgement rather than a fact.

## Rules that never bend

1. Invent no facts, numbers, sources or quotes. Unchecked is shown as unchecked.
2. Use only the person's material, pages you opened, or figures marked [check].
3. No real person's image. Pictures are drawn in code.
4. The person checks and shares. Never publish, post or send.

Part of [Practical AI](https://github.com/bar181/practical-ai) by Bradley Ross. Free under the
Apache 2.0 licence. The full method, a checker and a builder are in the
[project folder](https://github.com/bar181/practical-ai/tree/main/projects/cinematic-explainer).
