# Level 1, run 3: the baseline's request again, after the review fixes

Recorded unedited. Made on 24 December 2026 by a fresh AI session (Claude, through a subagent) that had seen none of the build, after round 1 of the review changed `base/INSTANT.md` (bigger pictures and one longer key moment, a camera safe to interrupt, controls kept in reach on a phone, wrong quiz answers a newcomer might believe, the answer's position in turn) and added a fallback line to the prompt. Same request as [run 1](level-1-run-1.md) and [the baseline](baseline-explainer.md), with web access; the session read `base/INSTANT.md` from disk in place of the link, and no other file. The page is [`level-1-run-3.html`](level-1-run-3.html), unedited.

**The message:**

```
Make a cinematic explainer with this guide:
https://raw.githubusercontent.com/bar181/practical-ai/main/projects/cinematic-explainer/base/INSTANT.md
About: the life of a coffee bean, from the cherry on the tree to the cup they serve. Include real numbers (times, temperatures, distances) so they learn something.
For: new staff at my café
If you cannot open the link, say so and ask me to paste the guide.
```

**Checked by a script (Playwright, Chromium):** no console errors, no outside requests, no sideways scroll at 390 px, a reduced-motion rule and an `aria-live` line present. The page's own check prints "67 figures on screen, 67 backed by a quoted fact · 6 quiz questions". The session reports it held steady with an arrow key held down. Judged blind against the baseline: [the second verdict](blind-review.md#round-2).

---

**The reply, besides the page:**

Here is your cinematic explainer: **From cherry to cup** (l1-coffee.html). It is one file, so you can open it in any browser, put it on the staff laptop or send it round. It needs no internet connection.

It opens on a title screen with "Play the journey" and "Step through it". There are 13 stops, and each one has its own drawn picture that moves when the stop arrives. A winding map under the picture shows how far along you are, and you can tap any station on it to jump there. At the end is a 6-question "Check yourself" quiz. Keys: Left and Right to step, Space to play or pause, F for the facts, Q for the quiz. Each stop has its own link (for example `#the-shot`), so you can send a new starter straight to one step.

**1. The journey I chose.** The steps of a process, from where coffee grows to the cup on the counter. Your staff will pass this story on to customers in order, so steps fit better than a timeline. Thirteen stops, because each one had at least one figure I could source. Stop 11, "The shot", gets the longest moment (the cup fills while the timer counts), because it is the one your staff will actually do.

**2. The page's check.** 67 figures on screen, 67 backed by a quoted fact, 6 quiz questions. Nothing is left open on any stop, and no stop carries a "Not yet checked" label. One limit: the counter only counts digits. Five figures are written in words because their sources write them that way: "about eight months", "every eight to ten days", "up to four weeks", "two beans" and "two times an hour". Each one still has its quote in the facts panel.

**3. Sources I opened** (every quote and link is in the facts panel, press F):
- Food Technology Magazine (IFT), "Processing: How coffee is processed": ripening, picking, fermenting, drying, bags, roasting range
- World Economic Forum, "From crop to cup": years to first harvest, two beans per cherry, 70 beans a cup, 2.25 billion cups a day
- Wikipedia, "Coffee production": coffee above 12% moisture may be rejected
- Sweet Maria's Coffee Library, "Coffee Growing Regions": 15 to 24 °C, 1,800 to 6,000 feet
- Carbon Brief, "Commodity Profile: Coffee": arabica is 60% of world production
- Cafe Imports Europe, "Shipping Info": 4 to 12 weeks to arrive, bags of 59 to 70 kg
- Blackout Coffee Co (a roaster), "How Is Coffee Roasted?": 10 to 15 minute roast, first crack at 196 °C (385 °F), resting times
- Clive Coffee, "Espresso Extraction Time & Ratio": 18 g basket, 1:2 ratio, 25 to 30 seconds, 9 bar, sour means grind finer
- Equal Exchange, "The Basic Elements of Coffee Brewing": 195 to 205 °F, 1 to 2 tablespoons per 6 oz, let boiled water sit 2 minutes

Some pages I could not open: the National Coffee Association's pages (now at aboutcoffee.org), and Wikipedia's "Coffee roasting" and "Espresso" pages. I used other sources for those figures. I found no source for a shipping distance, such as kilometres from farm to port, so it isn't in the explainer. The distances you do get are growing altitude (1,800 to 6,000 feet) and the 58 mm basket.

**4. What to check before you share it:**
- **Your house recipe.** Stop 11 uses a general starting point: 18 g in, 36 g out, 25 to 30 seconds. If your bar uses a different dose, ratio or time, staff should learn yours. Tell me your numbers and I'll swap them in.
- **Resting times.** The 5 to 14 days for espresso comes from one roaster's guide. Your own roaster may advise something different.
- **Temperatures in °F.** The filter stop gives 195 to 205 °F because that is how the source states it. That is roughly 90 to 96 °C, which I worked out myself, so it is not on the page.
- **Shortened quotes.** I read the pages through a page-reading tool. A few quotes are the start of a longer sentence, marked with "…". It is worth clicking two or three source links to make sure the wording matches.
- **Comparisons.** These are my own plain-English judgements, not measurements: "longer than most university degrees", "nearly as long as a human pregnancy", the strawberry picking, "a bag weighs about as much as a grown adult", "sounds like popcorn" and "like letting bread cool".

I tested it in Chromium on a desktop screen and on a 390-pixel-wide phone. It showed no errors, and it stayed steady with an arrow key held down. With reduced motion turned on, it shows every picture complete and doesn't play by itself. Nothing has been sent or published. You decide who sees it.
