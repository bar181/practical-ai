# Blind comparison: the baseline against the project

Two rounds on 24 December 2026, each by a fresh AI session: [round 1](#round-1) judged Level 1's run 1, and [round 2](#round-2) judged run 3, made after the review fixes.

## Round 1

Made on 24 December 2026 by a fresh AI session that had seen neither the build nor which reply was which. It got the two replies and their pages as X and Y, in an order set by a seeded shuffle (seed 20261224), opened both in Chromium at 1280 px and 390 px, used the keyboard and the quizzes, and judged as the café owner who will train staff with it. One line was removed from X's page for the comparison only: its footer credit, "Made with the Cinematic Explainer guide from Practical AI", which would have named it. The key, revealed only here: **X is the project's reply** ([Level 1, run 1](level-1-run-1.md)); **Y is the plain chatbot's** ([the baseline](baseline-explainer.md)).

**Its verdict: X, slightly.** The same as milestone 1: not clearly, so the pull request stays a draft.

**What changed since milestone 1.** Then, the reviewer chose X only for its sources and found its pages thin: "simple line drawings", "no quiz". Now it names X's playback, quiz with quotes and "Try again", and the "At the counter" lines among its reasons, and finds defects in Y that X does not have (a quiz with no reset, a fixed bar that covers text, a claim its own roast curve contradicts). It still finds Y more striking and deeper as teaching: nine chapters of content, a map, a container drawn square by square, troubleshooting. Its points against X were acted on the same day: controls kept in reach on a phone, and quiz guidance against guessable choices (the middle answer was right in 5 of 6).

Its reply, unedited:

---

1. **Choice:** X, slightly.

2. **Why**

The owner asked for real numbers so staff learn something. If I put my name on this and train staff with it, I need to be able to show where each number came from. X lets me do that. Y asks me to take its numbers on trust. That is what decides it. On looks and depth of teaching, Y is the better page.

- **I can check X's numbers.** "5 facts behind this stop" (or press F) opens a panel. Each figure there has the exact sentence it came from and a link to the page. The footer says "79 figures on screen, 79 backed by a quoted fact · nothing open". The one worked-out figure shows its sum: 300 / 10 = 30 lb. I opened four of its sources, and the quotes matched word for word:
  - SCA: fast degassing for "the first 20 days", fresh "within about three weeks", ground coffee fresh "for about an hour".
  - World Economic Forum: "70 roasted beans", "2.25 billion cups per day", "7.2 million tonnes".
  - Sustainable Harvest: "3,621 miles", "6 weeks, 3 days", "3 months from harvest".
  - Perfect Daily Grind: milk at 55–65°C, below 70°C, and what goes wrong at 100°C.

  X's reply also says where sources disagree (ripening 8 or 9 months; fermenting 12–48 or 16–36 hours). It says which figures are one-off examples (one Hawaii farm, one shipment) and which lines are its own wording.
- **Y's numbers have no sources on the page.** The only note is one footer line: "widely published industry sources, such as the Specialty Coffee Association and the International Coffee Organization." Most of Y's figures match standard industry numbers as far as I know:
  - 320 bags × 60 kg = 19,200 kg, and the page shows the sum.
  - A screen 18 bean is 18/64 inch, about 7.1 mm.
  - Specialty grade is 80+ points with no major defects in a 350 g sample.
  - First crack at 196–205°C matches the 385–400°F in X's source.

  But the first thing staff read is wrong. The opening says the bean "spent about ten minutes at over 200°C". Y's own roast curve shows the bean below 200°C for nearly the whole roast. It only reaches about 196°C at first crack, near the end. The same opening calls the ~10,000 km "farm to roaster". In Chapter 6 it is Santos to Hamburg, which is port to port. I could not trace any of Y's figures to a source.
- **X is easier to run in a training session.**
  - "Play the journey" moves on by itself, with a zoom-and-blur move between stops. "Step through it" works with the arrow keys.
  - Space plays or pauses, F opens the facts and Q opens the quiz. There is a speed button.
  - Each stop has its own link: opening the page at `#espresso` went straight to stop 12 of 14.
  - The quiz quotes the source after every answer, has "Go to this stop", and offers "Try again" at the end.
  - The last four stops carry "At the counter" lines, for example "Asked for extra hot? Still stop before 70°C".
- **Y teaches more and looks better.** I give it that in point 3. X's stops are thin by comparison: one big figure, two lines of text and a line drawing.

3. **The strongest point for Y**

Y is the more striking page, and staff will remember more of it. You scroll through nine chapters, and the background colour changes with each one. The headlines are large serif type: "Ten minutes of fire.", "Then it all comes down to about 25 seconds." The pictures carry real information:
- a map of the growing belt with origins marked
- a coloured cut-through of the cherry, layer by layer
- a 320-bag container drawn square by square
- a roast curve that draws itself
- an espresso glass that fills while a timer counts to 27 s

A bar fixed at the bottom of the screen keeps a running count of When, Distance and Heat. Y also teaches the things a barista actually gets asked:
- washed, natural and honey processing, and how each tastes
- peaberries
- "Strong" means coffee strength, not roast
- a sour fast shot means grind finer; a slow bitter one means grind coarser
- a filter recipe and a storage rule

The "Say it at the bar" lines and the "Our café" box (for your own origin, roaster and recipe) make it easy to turn into your café's own page. On a phone it simply scrolls.

4. **Defects found**

**X**
- No console errors. No sideways scrolling at 1280 px or 390 px.
- On a 390 px phone, the Play, back and next buttons sit about 1,000 px down the page, below the first screen. The page height changes from stop to stop (1,829 to 1,980 px), so the buttons move up and down.
- The last stop says "About 70 roasted beans went into this cup". The WEF quote is real, but it means an average cup. X's own espresso stop uses an 18 g double. At my rough estimate of 0.12–0.15 g per roasted bean, that is about 120–150 beans. Staff would be repeating the wrong number for the drink they serve.
- The quiz can be guessed. Wrong answers are half or double the right one (4.5/9/18 months, 5.5/22/11%, 35/70/140 beans). The middle value is right in 5 of the 6 questions. "140°C" for milk is not a real option.
- Units are mixed. The roast stop's big number is in °F (385–400°F), and °C appears only in the next line.
- Some sources are weak or dated:
  - roast times come from a Rainforest Alliance page for children
  - the picking rate comes from one Hawaii farm (the page says so)
  - "about 150 million bags a year" is an older figure; current estimates are nearer 170 million

**Y**
- No console errors. No sideways scrolling at page level.
- At 390 px, the cherry label "Mucilage (sticky, sweet)" runs off the screen and shows as "Mucilage (sticky, swe".
- At 1280 px, the fixed When/Distance/Heat bar covers text below it. It hides the cherry caption ("Inside a coffee cherry, about 1.5 cm ac…") and part of the figures under the shipping chapter.
- Its numbers have no sources, as set out in point 2.
- The opening claim "about ten minutes at over 200°C" contradicts its own roast curve.
- "Flatter within about 15–30 minutes" for ground coffee does not match the SCA, one of the two sources it names. The SCA says ground coffee is fresh for "about an hour".
- Water temperature appears three ways: 93°C in the recipe tile, 92–94°C in the bottom bar, and 92–96°C for filter.
- The quiz cannot be reset without reloading the page. It ends with "Scroll up and try again tomorrow."
- The "Our café" box goes out with visible placeholders such as "[add your roaster]" unless someone edits the file.
- On a phone, the bottom bar drops the Stage field.


## Round 2

Made on 24 December 2026 by another fresh AI session that had seen neither the build, the first verdict, nor which reply was which, with the same instructions as round 1. The order came from a seeded shuffle (seed 40523449). Nothing was removed from either page. The key, revealed only here: **X is the plain chatbot's reply** ([the baseline](baseline-explainer.md)); **Y is the project's** ([Level 1, run 3](level-1-run-3.md)).

**Its verdict: Y, the project's, slightly.** Still not clearly, so the pull request stays a draft. **What changed from round 1:** this reviewer found the project's page **more striking** ("every stop has its own line drawing that draws or fills itself, with a big serif headline figure"), where round 1 and milestone 1 found the plain page more striking. The plain page now wins only on teaching depth: processing methods, milk, grind, a filter recipe, distances.

Its reply, unedited:

---

1. **Choice:** Y, slightly.

2. **Why**

I tested both pages in Chromium at 1280 px and 390 px. I scrolled or stepped from start to end, used the keyboard, took every quiz and opened every sources panel.

- **I can check Y's numbers. I can't check X's.** In Y, each stop has a "N facts behind this stop" button, and F opens "Every fact, with its source". Each figure sits next to a short quote and a link to the page it came from (34 links, 9 sources). Even the quiz feedback shows the quote and the link. X gives one footer line: "typical ranges from widely published industry sources, such as the Specialty Coffee Association and the International Coffee Organization". It links to nothing and doesn't say which figure came from where. If I'm putting my name on this, I need to be able to answer a new starter who asks "says who?". With Y I can. With X I can't.
- **Y is easier to run in a training session.** It works like a slide show with 13 stops. Left and Right arrows step, Space plays and pauses, there is a speed button, and you can tap any stop on the winding map. Each stop has its own link, so `#the-shot` opened straight on "The shot". All of these worked, and a held-down arrow key left only one picture on screen. Autoplay takes about 2 minutes and pauses cleanly. The quiz shows the source after each answer and has "Go to this stop" and "Try again" buttons. X is one long scrolling article: 12,400 px tall on desktop and 17,600 px on a phone. Its quiz has no retry button, so once answered it can only be reset by reloading the page. Its end message is "Scroll up and try again tomorrow".
- **Y is more striking.** Every stop has its own line drawing that draws or fills itself, with a big serif headline figure such as "First crack at 196 °C" or "25–30 seconds, 1:2". The cup fills on "The shot". Each stop has one number and one picture, which is easy to remember. X looks good too. The background colour changes with each chapter, a strip at the bottom shows when, how far and how hot, and there is a cherry cross-section, a labelled roast curve and a filling espresso glass. But it reads more like a handsome long article than a film.
- **Spot-checks on Y.** Four figures checked against the quotes on the page:
  - The shot: 18 g in, 36 g out, 25–30 s, 9 bar. The quotes back the 18 g basket, the 1:2 ratio and the 25–30 s. 36 g is shown as a worked sum, 18 × 2. The 9 bar quote only mentions 9 bar in passing, inside a sentence about pre-infusion.
  - First crack at 196 °C (385 °F): matches the quote, and 385 °F does convert to 196 °C.
  - 70 beans per cup and 2.25 billion cups a day: both match the World Economic Forum quotes.
  - 4–12 weeks shipping and 59–70 kg bags: both match the Cafe Imports quote.

  Every figure I checked matched its quote. I couldn't open the live source pages from here because the network blocked them, so I checked against the quotes on the page only.
- **Spot-checks on X.** X names no source for any figure, so I could only test them against the page itself and common knowledge:
  - 320 bags × 60 kg = 19,200 kg: the sum is right.
  - Screen 18 is about 7 mm: right, since 18/64 inch is 7.1 mm.
  - First crack at 196–205 °C and second crack at about 225 °C: standard figures.
  - Santos to Hamburg about 10,000 km: about right.
  - The opening line fails: "spent about ten minutes at over 200°C". X's own roast curve shows the beans below 200 °C until first crack at about 9 minutes. The figures look sensible, but I have only X's word for them.

3. **The strongest point for X**

X teaches more, and more of it is what a barista uses. It covers the washed, natural and honey processes and how each tastes. It has milk at 55–65 °C (not above 70 °C), grind sizes in millimetres, a filter recipe in grams per litre, and how specialty grading works. It has a "Say it at the bar" line in every chapter. It ends with an "Our café" box for my own origin, roaster and house recipe. It also gives real distances, which the request asked for: about 10,000 km by sea and screen sizes in mm. Y has no shipping distance, and its reply admits it. Y also has nothing on milk, grind or natural processing, and it mixes units: feet for altitude; °F, tablespoons and ounces for filter. If the sources didn't matter to me, X would be the better teaching page.

4. **Defects found**

- **No console errors in either page**, at either width. Neither page scrolls sideways on a phone.
- **X:**
  - The opening line "spent about ten minutes at over 200°C" is contradicted by its own roast curve.
  - The "Mucilage (sticky, sweet)" label on the cherry diagram is cut off at both widths. On a phone it runs past the screen edge to 406 px.
  - The fixed status bar at the bottom covers the last lines of body text as you scroll, most of all on a phone. The bean-belt map's labels are very small on a phone.
  - The status bar says "92–94°C water", but the body says 93 °C for espresso and 92–96 °C for filter.
  - "~170 m bags" and "~12.5 m farms" use "m" for million on a page that also uses "m" for metres.
  - The quiz has no reset. Sources are not checkable at all.
- **Y:**
  - The arrow keys do nothing on the title screen. You must press Enter or click "Play the journey" or "Step through it" first.
  - The counting headline only animates the first number of a range, so mid-count it shows things like "12–30 seconds". This is cosmetic and settles within about 4 s.
  - The roast picture has no axis numbers, so it is decoration rather than a chart.
  - On a phone the title label wraps with "STAFF" alone on its own line. The fixed control bar sits over the journey map until you scroll.
  - Some sourced figures are weak or dated. "150 million bags" comes from a 2017 article, and current estimates are higher. "4–7 years to the first crop" is longer than the 3–4 years most sources give. Rest times come from one roaster's blog.
  - Mixed imperial and metric units: 1,800–6,000 feet, 195–205 °F, tablespoons per 6 oz.
