# Level 1, run 2: the baseline's request, through the project

Recorded unedited. Made on 23 December 2026 by a fresh AI session (Claude, through a subagent) that had seen none of the build. The same topic and audience as [the baseline](baseline-explainer.md), sent with the README's prompt and the text of `base/INSTANT.md` pasted (the round 1 version, whose in-page check did not yet require a fact's number to be in its quote). The session could search and open web pages, as a chat assistant with web access can. The page is [`level-1-run-2.html`](level-1-run-2.html), unedited.

**The message:** the README's prompt with "About: the life of a coffee bean, from the cherry on the tree to the cup they serve. Include real numbers (times, temperatures, distances) so they learn something." and "For: new staff at my café".

**Checked by a script:** no console errors, no outside requests, no sideways scroll at 390 px, reduced motion and `aria-live` present. The page's check prints "82 figures on screen, 82 backed by a quoted fact". The round 1 reviewer opened 8 of its quoted sources and found all 8 quotes exact.

**Blind comparison** with the baseline: see [`blind-review.md`](blind-review.md).

---

**The reply, besides the page:**

Here's your cinematic explainer: **From cherry to cup**. It's one self-contained HTML file, so you can open it in any browser, on a laptop, a tablet or the back-office screen. Press **Play the journey** to watch it like a short film (about 3 minutes), or **Step through it** to go at your own pace with the arrow keys. Space plays or pauses, F opens the facts, and every stop has its own link (for example `explainer.html#the-shot`), so you can send a new starter straight to one step.

**1. The journey I chose.** The steps of the process, from blossom to the cup on your counter, in 15 stops: blossom, where it grows, picking, fermenting, drying, hulling, bagging, the voyage, roasting, first crack, resting, grinding, the shot, steaming milk and served. I picked it because new staff need the story in the same order the bean lives it, and the last four stops are the numbers they'll actually use behind the bar.

**2. The check's tally.** The page checks itself: **82 figures on screen, 82 backed by a quoted fact. Nothing left open.** Every conversion (°F to °C, feet to metres, pounds to kilograms, bags per container) is worked out in the page and shown in the facts panel.

**3. Sources I opened** (each fact in the page quotes one of these):
- [From Seed to Cup: How Do Producers Grow Coffee?](https://perfectdailygrind.com/2018/09/from-seed-to-cup-how-do-producers-grow-coffee/), Perfect Daily Grind: 9 months from flower to harvest, 18 to 21 °C
- [Coffee production](https://en.wikipedia.org/wiki/Coffee_production), Wikipedia: ripening, fermentation hours, drying moisture, the tonne-to-200 kg yield, picker rotation
- [Where Coffee Grows: The Coffee Belt](https://www.seattlecoffeegear.com/blogs/learning-center/where-coffee-grows-coffee-belt), Seattle Coffee Gear: more than 40 countries
- [A Reflection on Coffee Pickers During this Time of Harvest](https://dailycoffeenews.com/2015/11/09/a-reflection-on-coffee-pickers-during-this-time-of-harvest/), Daily Coffee News: the lata, latas per day
- [Coffee](https://www.tis-gdv.de/?p=4116), Transport Information Service (GDV): 60 kg bags, loading moisture, transport temperature
- [One coffee's transit story](https://www.sustainableharvest.com/blog/one-coffees-transit-story), Sustainable Harvest: 3,621 miles, 6 weeks 3 days, 3 months, container weight, farm altitude
- [How Coffee Is Roasted](https://www.seattlecoffeegear.com/blogs/learning-center/how-coffee-is-roasted), Seattle Coffee Gear: roast time, first and second crack
- [Blue Bottle Explains: Espresso De-gassing](https://blog.bluebottlecoffee.com/posts/what-is-espresso-degassing), Blue Bottle: resting days
- [Grind Size for Espresso](https://www.seattlecoffeegear.com/blogs/scg-blog/espresso-grind-size-the-complete-guide), Seattle Coffee Gear: shot timing, first drops
- [Espresso Machine Pressure Explained](https://www.seattlecoffeegear.com/blogs/scg-blog/espresso-machine-pressure-explained), Seattle Coffee Gear: 9 bar
- [Barista Cheat Sheet](https://www.wholelattelove.com/blogs/support-articles/barista-cheat-sheet), Whole Latte Love: 18 g in, 36 g out, 200 °F
- [The Ideal Temperature For The Best Tasting Steamed Milk](https://www.tastingtable.com/1787335/best-temperature-steamed-milk/), Tasting Table: 145 °F

I couldn't open the National Coffee Association's "10 steps from seed to cup" page or Wikipedia's "Coffee roasting" and "Espresso" articles, so nothing on screen comes from them. No figure is marked "Not yet checked", because I left out anything I couldn't source.

**4. What to check before you share it:**
- **Your house recipe comes first.** The shot (18 g in, 36 g out, 25 to 30 seconds, about 93 °C) and the milk (about 63 °C) are common published targets, not your café's settings. If your recipe differs, change those stops so staff aren't trained on two numbers.
- **About 93 °C comes from one logged example shot** in the cheat sheet's table (200 °F), not from a stated rule. Swap in your machine's set temperature if you know it.
- **Some quotes are excerpts.** The page reader I used trims long sentences, so a few Wikipedia quotes are parts of sentences. Open the links and confirm the wording before you share.
- **Some lines are judgements, not facts:** "About as long as a human pregnancy" (blossom), "this wait is the longest step" (blossom), "Hotter is not better: overheated milk tastes burnt" (my wording; the source only says overheated milk burns) and "one of the quiet steps that shapes how the coffee will taste" (fermenting).
- **Context to keep in mind:** the picking figures are from Nicaragua in 2015. The voyage is one Peruvian coffee's trip to the U.S., not a typical route. "284 to 322 bags per container" is my arithmetic, combining one source's container weight with another's 60 kg bag.

The pictures are all drawn in code, with no photos and no people. Nothing has been published or sent; it's yours to check and share.
