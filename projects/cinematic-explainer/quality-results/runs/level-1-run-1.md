# Level 1, run 1: the baseline's request, through the project

Recorded unedited. Made on 24 December 2026 by a fresh AI session (Claude, through a subagent) that had seen none of the build. The same topic and audience as [the baseline](baseline-explainer.md). The session could search and open web pages, as a chat assistant with web access can. The link in the prompt cannot be fetched in the test environment, so the session read the same file, `base/INSTANT.md` as of this milestone, from disk, and no other file in the repository. The page is [`level-1-run-1.html`](level-1-run-1.html), unedited.

**The message:**

```
Make a cinematic explainer with this guide:
https://raw.githubusercontent.com/bar181/practical-ai/main/projects/cinematic-explainer/base/INSTANT.md
About: the life of a coffee bean, from the cherry on the tree to the cup they serve. Include real numbers (times, temperatures, distances) so they learn something.
For: new staff at my café
```

**Checked by a script (Playwright, Chromium):** no console errors, no outside requests, no sideways scroll at 390 px, a reduced-motion rule and an `aria-live` line present. The page's own check prints "79 figures on screen, 79 backed by a quoted fact · 6 quiz questions · nothing open". The blind reviewer opened four of its sources and found the quotes exact ([the verdict](blind-review.md)).

**Seen in the page:** a path scene with 14 stations; the cherry cut open with its layers shown one by one; a cup filling under the portafilter; "At the counter" lines on the last four stops; a six-question quiz that quotes the source after each answer, with "Try again".

---

**The reply, besides the page:**

Here is your cinematic explainer: **From cherry to cup** (one HTML file, `l1-coffee.html`). Open it in any browser. Press "Play the journey" to watch it like a film, or "Step through it" to go at your own pace with the arrow keys. Each stop has its own link (for example `#espresso`), so you can send a new starter straight to the step they need. When the last stop arrives, "Check yourself" glows: a 6-question quiz that shows the source behind every answer.

**1. The journey I chose.** The steps of a process, in 14 stops: the tree, flower to ripe cherry, inside the cherry, picking, soaking and fermenting, drying, hulling, shipping, roasting, resting, grinding, pulling the shot, steaming the milk, and the cup. A coffee bean's life is a sequence. The last four stops are the ones your staff do every day, so those carry an "At the counter" line: check the roast date, grind to order, weigh and time the shot, stop the milk before 70°C.

**2. The page's own check.** 79 figures on screen, 79 backed by a quoted fact · 6 quiz questions · nothing open. No stop is marked "Not yet checked". One figure is worked out rather than quoted: "about 30 pounds" of roasted coffee from a 300-pound picking day (300 / 10). The facts panel shows the sum.

**3. Sources I opened** (every figure on the page quotes one of these):
- [Coffee: The Journey From Mountainside to Mug](https://rainforest-alliance.org/kids/coffee-from-mountainside-to-mug) (Rainforest Alliance): years to first cherries, soak time, turning while drying, roast times
- [Coffee plants: how many types exist?](https://coffeelounge.delonghi.com/en-int/academy/coffee-journey/coffee-plant/) (De'Longhi Coffee Lounge): about 9 months to ripen
- [How Coffee Is Processed](https://www.ift.org/food-technology-magazine/how-coffee-is-processed) (Institute of Food Technologists): colour change, picking rounds, drying to 11%, 60 kg bags, roasting at 180°C to 230°C
- [Inside the Coffee Cherry](https://bachacoffee.com/coffee-stories/detail/inside-the-coffee-cherry) (Bacha Coffee): the layers of the cherry
- [The Journey of The Bean from Farm to Cup](https://konacoffeeandtea.com/blogs/kona-blog/farm-coffee-kona) (Kona Coffee & Tea): picking 200 to 300 lb a day, 10 lb of cherry to 1 lb roasted, parchment weight, 11.5% moisture
- [One coffee's transit story](https://www.sustainableharvest.com/blog/one-coffees-transit-story) (Sustainable Harvest): 3,621 miles, 6 weeks and 3 days port to port, 3 months harvest to arrival
- [How Coffee Is Roasted](https://www.seattlecoffeegear.com/blogs/learning-center/how-coffee-is-roasted) (Seattle Coffee Gear): first and second crack temperatures
- [Coffee Decoded: What is "freshly roasted" coffee?](https://sca.coffee/sca-news/coffee-decoded-9-fresh-coffee) (Specialty Coffee Association): 20 days of fast degassing, about three weeks fresh, about an hour once ground
- [Barista Cheat Sheet](https://www.wholelattelove.com/blogs/support-articles/barista-cheat-sheet) (Whole Latte Love): 18 g in, 36 g out, 25 to 30 seconds
- [Barista Technique: Better Extraction, Better Espresso](https://www.home-barista.com/espresso-guide-better-extractions.html) (Home-Barista.com): 8 to 10 bar, 90°C to 96°C
- [What Should Your Cappuccino Milk Temperature Be?](https://perfectdailygrind.com/2019/02/what-temperature-should-your-cappuccino-milk-be/) (Perfect Daily Grind): 55 to 65°C, under 70°C, 100°C
- [From crop to cup](https://weforum.org/stories/2020/08/from-bean-to-brew-the-coffee-supply-chain) (World Economic Forum): 70 beans a cup, 2.25 billion cups a day, 7.2 million tonnes exported in 2018

Every figure on screen is checked. I could not open the National Coffee Association's seed-to-cup page or Wikipedia's coffee production page, so nothing on the page comes from them. My web tool read the pages and passed me their sentences. It is worth opening two or three links and checking a quote word for word.

**4. What to check before you share it with staff:**
- **Your house recipe.** The espresso stop uses a common guide: 18 g in, 36 g out, 25 to 30 seconds. If your café uses a different dose, yield or time, change it to yours before training anyone. Sources also differ. Home-Barista gives 20 to 25 seconds, for example. The milk stop gives the published 55 to 65°C range, not your house rule.
- **Sources that disagree.** Ripening: De'Longhi says about 9 months and IFT says about eight. Fermenting: Rainforest Alliance says 12 to 48 hours, IFT says 16 to 36, and one Hawaii farm uses about 15. The page shows about 9 months for ripening. For fermenting it shows 12 to 48 hours, and the Hawaii farm's 15 hours as an example. Every figure shown is quoted. Change them if you prefer the others.
- **Single examples, not averages.** The picking rate comes from one farm in Hawaii. The 3,621 miles and 6 weeks come from one tracked shipment. The page says so, and staff should not quote them as world averages.
- **My judgement, not facts.** "Close to the length of a human pregnancy" (stop 2). "Four wrappers" is my count of the layers the source lists (stop 3). "A lot of work for a little coffee", "Hotter is not better" and "Serve it like you know that" are my lines too. Keep them or cut them.
- **Units.** Some sources use pounds and °F and others use °C and kg. The page keeps each source's own units: the roasting stop gives both °F and °C, and the milk stop gives both. If your staff think only in metric, say so and I will convert the rest, with the sums shown.

Nothing has been sent or published. You decide who sees it.
