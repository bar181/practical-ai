# Blind comparison: the baseline against the project

Made on 23 December 2026 by a fresh AI session that had seen neither the build nor which reply was
which. It got the two replies and their pages as X and Y, in an order set by a seeded shuffle,
opened both in Chromium at desktop and 390 px phone width, used the keyboard, and judged as the café
owner who will train staff with it. The key, revealed only here: **X is the project's reply**
([Level 1, run 2](level-1-run-2.md)); **Y is the plain chatbot's** ([the baseline](baseline-explainer.md)).

**Its verdict: X, slightly.** Not clearly, so the pull request is opened as a draft.

Its reply, unedited:

---

**Choice: X, slightly.**

I opened both pages in Chromium at 1280 px and at a 390 px phone width, and used the keyboard on each. I stepped through all 15 stops of X with the arrow keys, played it, and opened the facts panel with F. I scrolled Y from start to end and answered its quiz. Neither page threw a console error, and neither scrolls sideways on a phone.

**Why X.** My name is on this, and the brief asked for real numbers. On every stop of X, the "facts behind this stop" button opens the exact quote and a link to its source. Examples:
- 9 bar comes from Seattle Coffee Gear.
- "18 g in, 36 g out, 25 to 30 seconds" comes from Whole Latte Love.
- Unit changes are worked out on screen, such as (145−32)×5/9 = 63 °C.

The reply is also honest about weak spots. It says the 93 °C comes from one logged example shot, the picking figures are from Nicaragua in 2015, and the 284 to 322 bags per container is its own arithmetic. I could check the whole page in an evening. It is also easy to run in a training session:
- It plays like a short film (about 3 minutes) with a speed button.
- The arrow keys and Space work.
- Every stop has its own link, so I can send a new starter straight to "#the-shot".
- On a phone it stacks cleanly.

Y's numbers mostly match what I know, but nothing on the page links to a source. Its footer only says figures come from sources "such as the SCA and ICO". That leaves about 50 figures for me to check by hand. A few are loose: the opening says the bean "spent about ten minutes at over 200°C", but its own roast curve has the beans under 200°C for most of the roast.

Y also has two usability flaws:
- Its fixed bar at the bottom of the screen covers body text. On a phone it hides the third fact in chapter 1. On desktop it hides the "Say it at the bar" tip in chapter 2.
- The quiz has no retry button. A low score just says "try again tomorrow", and you have to reload the page to answer again.

X's weaknesses: its pictures are simple line drawings inside a frame. Some of its numbers matter less behind the bar, like a 20-litre picking box or one Peruvian shipment's 3,621 miles to the U.S. It has no quiz. A self-check line also shows on screen for staff ("82 figures on screen, 82 backed").

**The strongest point for Y.** It is more striking and teaches better:
- Each chapter's background colour changes as you scroll.
- A coffee cherry cut in half has its layers labelled one by one.
- A roast curve draws itself, with first crack marked.
- An espresso glass fills while a shot timer counts.
- "Say it at the bar" tips give staff words to use, and "sour shot? grind finer" is real troubleshooting.
- A six-question quiz checks what they learned.
- An "Our café" box has gaps for my own beans and house recipe.

Staff would probably remember Y better. I would still have to check every number myself before training anyone with it.
