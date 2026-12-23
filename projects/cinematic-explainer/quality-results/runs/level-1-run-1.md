# Level 1, run 1: invented café notes

Recorded unedited. Made on 23 December 2026 by a fresh AI session (Claude, through a subagent) that had seen none of the build. The session could not open links, so the README's prompt was sent with the text of `base/INSTANT.md` (as of commit ad61109 plus the round 2 change to its check) pasted in place of the link, as the README's fallback says. Corner Pot Café is invented. The page is [`level-1-run-1.html`](level-1-run-1.html), unedited.

**The message:** the notes below, then the README's prompt with "About: the notes above" and "For: new baristas on their first opening shift".

> Corner Pot Café, opening shift notes (I wrote these for new baristas):
> - Arrive 6:15. Doors open at 7:00.
> - The grinder warms up for 20 minutes before the first dial-in.
> - Dial-in: 18 g in, 36 g out, 27 to 32 seconds.
> - The milk fridge must read 4°C or below. Log it on the sheet.
> - Pastry delivery arrives at 6:40. Check the count against the 48-item order.
> - The till float is $150, counted twice.
> - Taste the first three shots, then bin them.
> - Clean the steam wand after every drink.
> - The first rush runs 7:30 to 9:00, about 120 drinks.
> - Wipe the tables every 30 minutes.

**Checked by a script (Playwright, Chromium):** no console errors, no outside requests, no sideways scroll at 390 px, a reduced-motion rule and an `aria-live` line present, a link for each stop. The page's own check prints "55 figures on screen, 55 backed by a quoted fact".

---

**The reply, besides the page:**

Here's your cinematic explainer: **"Your first opening shift"**. It's one self-contained HTML file. Save it and open it in any browser. Press **Play the journey** to watch it, or **Step through it** to go at your own pace. The arrow keys step, Space plays or pauses, and F opens the facts. Every step has its own link, so you can send a new barista straight to one step, for example `explainer.html#dial-in`.

**1. The journey I chose.** It follows the opening shift in the same order as your notes, from arriving at 6:15 to wiping tables through the rush. That's 11 steps: one for each note, plus "Doors open" as its own step just before the rush. A new barista learns the shift as a sequence, so that's the order I used.

**2. The check.** 55 figures on screen, 55 backed by a quoted fact. Nothing is left open, and no step is marked "Not yet checked."

**3. Sources.** I opened no outside pages. Every figure comes from your notes, quoted word for word. Some figures are simple sums from your own times, and the page shows the working for each one:
- 45 minutes from arriving to doors open
- 6:35 for the first dial-in, if the grinder goes on at 6:15
- the shot weighs 2 times the dose
- the pastry arrives 20 minutes before opening
- the rush starts 30 minutes after the doors open
- the rush lasts 90 minutes
- about one drink every 45 seconds
- 3 rounds of table wiping during the rush

No figure needed a "[check]" mark.

**4. What to check before you share it:**
- **The order.** Your notes give times only for arriving, the pastry delivery, doors open and the rush. Steps 3, 4, 6, 7 and 8 follow your list's order, not a schedule. If the real order is different, tell me and I'll reorder the steps.
- **Some lines are my judgement, not your notes:**
  - the grinder line assumes it goes on when you arrive (it's worded "If you switch it on at 6:15")
  - "a drink about every 45 seconds" is an average across the rush
  - "count it again from the start" is how I read "counted twice"
  - "No exceptions" on the steam wand is my emphasis
- **Gaps in the notes.** They don't say what to do if:
  - the fridge reads above 4°C (the page says so and tells them to ask)
  - the pastry count doesn't match the 48-item order
  - the float doesn't come to $150

  Worth adding before a new barista meets any of those on their own.
- **The pictures** are simple line drawings made in code, not photos of your café.
