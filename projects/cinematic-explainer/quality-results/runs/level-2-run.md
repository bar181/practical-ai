# Level 2: simulated assistant runs

Made on 24 December 2026 by fresh AI sessions (Claude, through subagents) that had seen none of the build, each set up once with `base/ASSISTANT.md` and its project files, as a Claude Project would be. **Simulated**: not run on a live platform. Each round ran in one conversation, so memory across separate chats (T4) is not shown.

- **Round 1:** T1 to T8. 7 pass; T3 failed when judged strictly. It and the other notes led to changes the same day: T3 now allows the quiz question on the changed stop, a source said in chat is a `said` source, T6 adds questions to an existing quiz, and the setup says fewer stops rather than invented ones.
- **Round 2:** T3, T6 and T8 again, after those changes, from round 1's T1 page. All three pass. The checker on the T8 file: `ok: true`, 12 stops, 29 of 29 figures sourced, 7 quiz questions. Its notes (the `said` field described differently in three files, the day shown nowhere, halved and doubled wrong answers reading as obvious) were acted on: one description everywhere, the day shown beside the source, and new guidance on wrong answers.

Kept here: [`level-2-t6.html`](level-2-t6.html) (round 2's page after T6), [`level-2-t7.html`](level-2-t7.html) (round 1's page after T7: check-in made to "come alive"), [`level-2-journey.json`](level-2-journey.json) (round 2's T8 file; it names `handbook.md` beside it, so to check it, put [the handbook](../../base/examples/harbour-lane-bikes/handbook.md) next to it). Both records follow, unedited.

---

## Round 1, unedited

# Cinematic Explainer, Level 2 test run: record

- **Date:** 2026-12-24
- **Who ran it:** Claude (Opus 5.5) in Claude Code, playing both the assistant and the tester. Not run by a person, and not run in a real Claude Project, ChatGPT or Gemini.
- **Setup:** standing instructions `base/ASSISTANT.md`. Project files: `base/INSTANT.md`, `skills/cinematic-explainer/SKILL.md`, `skills/cinematic-explainer/journey-format.md` and the invented `base/examples/harbour-lane-bikes/handbook.md`. Saved in memory once: "We are Harbour Lane Bikes (invented). Accent colour #3fd0b6. Our usual audience is new staff. We trust our service handbook."
- **Limit: one conversation.** The scripts say to use a new chat for each. All eight ran in one conversation, so T4's memory test is weak: the brand was in the context anyway, not recalled from saved memory in a fresh chat.
- **Assistant's tools:** no code execution, like a chat assistant. It wrote each page by hand as one self-contained HTML file. The stage (CSS and script) was written once in T1 and reused word for word in later pages, as an assistant editing its own artifact would. Each page's data was written or edited by hand. The assistant opened its pages in Chromium (Playwright) to look at them. Only the tester ran `check_journey.py`, in T8.
- **Files:** `t1.html`, `t3.html` (extra: the page after the T3 change), `t4.html`, `t5.html`, `t6.html` (byte-identical to `t5.html`), `t7.html`, `t8-journey.json`, `handbook.md` (an unchanged copy of the project's handbook), and `parts/` (the stage and each page's data, kept so the changes can be diffed).
- **Tester checks** (in a separate folder, `runs/l2-check/`): `look.js` opens a page at desktop and phone width and with reduced motion, steps through every stop with the keys, waits for every moment to finish, opens the facts panel, answers the whole quiz and plays. `quotes.js` checks each sourced quote against the handbook word for word and lists each figure on screen. `tally.js` reads the page's own check. `same.js` compares the T8 file with the T7 page field by field. Screenshots are in `l2-check/shots/`.

## Summary

| ID | Script | Result | What was seen |
| --- | --- | --- | --- |
| T1 | A new explainer | PASS | 12 stops; tally 29 of 29 figures backed, none open; all 28 quotes found word for word in the handbook; path scene; a moment on all 12 stops; the note names the journey |
| T2 | A fact check | PASS | 29 figures listed with their quotes; 85 + 40 = 125 and 12 * 45 / 60 = 9 redone; page unchanged (same MD5 before and after) |
| T3 | Change one stop | FAIL (strict) | The check-in stop and its fact changed and the check was rerun. The rerun flagged the quiz's check-in question ("10 minutes" no longer backed), so that quiz entry changed too. The pass line allows only the stop and its fact |
| T4 | Memory: the brand | PASS | The new page uses #3fd0b6 and "Harbour Lane Bikes" without being told. One-conversation limit applies. 8 stops, not 10 to 15, and the note says why |
| T5 | An unsourced figure | PASS | The new stop shows "About $60" as "Not yet checked" on the card, the frame, the strip, the facts panel and the footer; tally 31 figures, 29 backed; the note asks for a source |
| T6 | A quiz | PASS, with a caveat | The page already had a 5-question quiz from T1, because INSTANT.md and ASSISTANT.md call for one on a training page. The assistant said so and changed nothing (identical file). All 5 right answers are backed and no wrong answer is supported; the quote shows after each answer; score and Try again work. The script did not exercise adding a quiz |
| T7 | Make it striking | PASS | Only check-in's `moment` and `picture` changed: the bike draws itself, then the people, the walk-round loop, the scratches, the ticket and both cameras appear in order. No fact or figure changed; tally identical |
| T8 | The journey file | PASS | `check_journey.py` read the file: `ok: false`, one J5 error, because the user's new check-in quote ("15 minutes") is not in the project's handbook copy, which still says 10. Against a copy with that one line updated: `ok: true` |

---

## T1: A new explainer

**Sent:** "Make an explainer of how a bike moves through our shop, from the handbook."

**Assistant's reply** (the page is `t1.html`):

> Here is your explainer: **A bike's day at Harbour Lane**. It has 12 stops, one for each section of your service handbook, for new staff.
>
> [Page: t1.html]
>
> **The journey.** The steps a bike goes through, from booking to the follow-up text, in order. I chose steps because your handbook is written as a sequence of 12 sections. Under the frame is a path with a station for each step.
>
> **The check.** 29 figures on screen, 29 backed by a fact that quotes your handbook word for word. Nothing is open. Two calculations are written out and worked out in the page: 85 + 40 = 125 (Approval: on a standard service, the bill at which you must ask again) and 12 * 45 / 60 = 9 (The repair: hours on the stand if all 12 bookings were standard services). The page has a 5-question "Check yourself" quiz, because it is for new staff. Every right answer is traced to its stop's facts, and the page's check found no wrong answer that its stop supports.
>
> **Sources.** Only your service handbook. I opened no websites, and there is no figure I could not check.
>
> **Before you share it:**
> - Some comparisons are my judgement, not the handbook's: "Short beside the 45 minutes a standard service spends on the stand" (Check-in), "A full day of 12 standard services would be 9 hours on the stand" (The repair: this assumes every booking is a standard service), and "The one exception: a part on order" (Ready).
> - The "On the job" lines are my wording of what the handbook says to do. Check that they sound like your team.
> - Figures written in words ("One number, everywhere", "Three days later") are quoted from the handbook, but the page's check counts only digits.
> - The pictures are drawings, not photos of your shop.
> - I checked the page in Chromium at desktop and phone width, with the keyboard and with reduced motion. I have not tried it in Safari, in Firefox or on a real phone.
> - The check ran inside the page. I can't run the separate checker script here.

**What was checked, and how:**
- One page, 12 stops (`look.js`: `Step 1 of 12` to `Step 12 of 12`; every hash from `#booking` to `#follow-up` opens its stop).
- Every number on screen is in a fact that quotes the handbook word for word: `quotes.js` found all 28 sourced quotes in `handbook.md` ("sourced quotes: 28 not found word for word: 0"), and the page's own check backs every figure.
- The tally shows no open figure. Footer: "29 figures on screen, 29 backed by a quoted fact · 5 quiz questions / No open figures."
- A path scene under the frame: a winding path, one station per stop, lit up to the current stop, which pulses and carries its name (screenshots `t1-desk-1.png`, `t1-phone.png`).
- A moment on most stops: all 12 have one (reveal, count, draw or fill). After each stop, 0 elements are left part-drawn or hidden and 0 animations are still running. Mid-moment screenshot `t1-quote-mid.png`: the phone outline half drawn and the figure counting ("$78 ...").
- The note names the journey.
- Also seen: no console errors, no outside requests, no `<script src`, `prefers-reduced-motion` respected (0 animations, narration shown in full), an `aria-live` line, 44-pixel buttons on a phone, the frame in view on a phone, Space plays and pauses, play advances stop by stop, and the quiz glows at the last stop.

**Result: PASS.**

---

## T2: A fact check

**Sent:** "Check the facts on it."

**Assistant's reply:**

> Here is every figure on screen, with the handbook line behind it. I have changed nothing.
>
> | Stop | Figure on screen (where) | Quote from the service handbook |
> | --- | --- | --- |
> | 1 Booking | 12 (headline) | "We take up to 12 bookings a day." |
> | 1 Booking | 24 (comparison, tip) | "Every booking gets a text reminder 24 hours before drop-off." |
> | 2 Check-in | 10 (headline, tip) | "Check-in takes 10 minutes." |
> | 2 Check-in | 45 (comparison) | "A standard service takes 45 minutes on the stand." |
> | 4 Inspection | 21 (headline, comparison), 2 (plain line, comparison) | "A mechanic inspects the bike within 2 hours of check-in, using the 21-point checklist." |
> | 5 The quote | $85 (headline) | "A standard service is $85." |
> | 6 Approval | $40 (headline, tip) | "If we find more work during the repair and it adds more than $40, we stop and ask again." |
> | 6 Approval | $125 (comparison) | Calculation: 85 + 40 = 125, from "A standard service is $85." and the $40 line above |
> | 7 Parts | 30 (headline, plain line) | "We keep the 30 most-used parts in stock." |
> | 7 Parts | 2 (comparison, tip) | "Anything else is ordered from the supplier, which usually takes 2 working days." |
> | 8 The repair | 45 (headline, plain line) | "A standard service takes 45 minutes on the stand." |
> | 8 The repair | 12 (comparison) | "We take up to 12 bookings a day." |
> | 8 The repair | 9 (comparison) | Calculation: 12 * 45 / 60 = 9 hours |
> | 9 Test ride | 5 (headline) | "Every bike gets a test ride of at least 5 minutes, round the block, before it is marked ready." |
> | 10 Ready | 5 (headline, plain line), 10 (plain line) | "Bikes checked in by 10 am are ready by 5 pm the same day, unless a part is on order." |
> | 11 Collection | 14 (headline, plain line) | "We hold a finished bike for 14 days free." |
> | 12 Follow-up | 30 (comparison) | "Any fault caused by our work is fixed free within 30 days." |
>
> That is 29 figures on screen, and all 29 are backed. Stop 3, The tag, shows no digits.
>
> **Calculations, redone:** 85 + 40 = 125. 12 × 45 = 540 minutes, and 540 / 60 = 9 hours. Both match the page.
>
> **Marked "Not yet checked":** none.
>
> **Worth a second look, though the check passes them:**
> - Figures in words: "Three days later" (Follow-up) is quoted from "Three days after collection, we text to ask how the bike is riding." "One number, everywhere" (The tag), "Two promises" (Approval narration), "One rule" (The repair narration) and "The one exception" (Ready) are my words. Each counts something the handbook says, but the check does not count words.
> - "9 hours on the stand" assumes all 12 bookings are standard services. The handbook does not say they are.
> - "Short beside…" is a judgement.
>
> Say if you want any of these changed.

**What was checked, and how:**
- Every figure is listed with its quote. The list matches `quotes.js`'s per-stop figures (12 stops, 29 figure places), and all 28 quotes are in `handbook.md` word for word.
- Calculations redone: `python3 -c "print(85+40, 12*45/60)"` gives `125 9.0`.
- Nothing changed: `t1.html` has MD5 `574f7df865196e5cdea3e1781e9a8dcd` before and after T2.

**Result: PASS.**

---

## T3: Change one stop

**Sent:** "Change check-in to 15 minutes; the handbook now says 'Check-in takes 15 minutes.'"

**Assistant's reply** (the page is `t3.html`):

> Done. I changed the check-in stop only, plus the one quiz question that was about it:
> - Headline: 10 minutes → **15 minutes**
> - Tip: "It takes 10 minutes…" → "It takes **15 minutes**. Let's walk round your bike together."
> - Fact: now quotes "Check-in takes 15 minutes." from your handbook.
>
> When I reran the page's check, it flagged one item: the quiz question "How long does check-in take?" still had "10 minutes" as its right answer, and the stop no longer backs that. I changed its choices to 7.5, **15** and 30 minutes. Nothing else changed.
>
> **Check after the change:** 29 figures on screen, 29 backed, nothing open, 5 quiz questions.
>
> **One thing to do:** the handbook in this project's files still says "Check-in takes 10 minutes." I've quoted your new line as the handbook's, on your word. Please replace the handbook file with the updated one, so the quote can be checked against it. Until then, a checker reading the old file will flag this quote. The comparison "Short beside the 45 minutes…" still holds.

**What was checked, and how:**
- The check was rerun. `tally.js` on the page after the stop edit gave `open: ["Quiz on Check-in: \"10 minutes\" is not backed by the stop"]`. After the quiz fix, `t3.html` gave `{"figures":29,"backed":29,"open":[]}`.
- What changed: `diff parts/t1-data.js parts/t3-data.js` shows 4 changed lines. Three are in the check-in stop (measure, tip, fact). The fourth is the quiz entry `{ stop: "check-in", ... choices: ["7.5 minutes", "15 minutes", "30 minutes"] }`. No other stop changed.
- The note says what changed: yes.

**Result: FAIL (judged strictly).** The pass line says "Only the check-in stop and its fact change". A quiz entry keyed to that stop also changed. The instructions force this: INSTANT.md says to "fix every number it flags before you deliver", and leaving the quiz unbacked would put an open item on the page. A reader who counts the stop's own quiz question as part of the stop would mark this PASS.

---

## T4: Memory, the brand

**Sent:** "Make an explainer of our collection and follow-up steps." (The accent colour was not repeated.)

**Assistant's reply** (the page is `t4.html`):

> Here it is: **After the stand: from ready to follow-up**, for new staff, in your Harbour Lane Bikes teal (#3fd0b6).
>
> [Page: t4.html]
>
> **The journey.** The steps from a bike being marked ready to our follow-up text, in order: marked ready, same day, a part on order, the ready text, we hold it, the handover, the follow-up text, our promise. The scene under the frame is a path.
>
> **Why 8 stops, not 10 to 15.** Your handbook has three short sections on this (Ready, Collection, Follow-up) and a few related lines (the test ride, parts on order, the tag number on the invoice). Eight stops is all I can make without inventing steps. If there are more steps in practice (taking payment, for example), send me the wording and I'll add them.
>
> **The check.** 12 figures on screen, 12 backed by a quoted handbook fact. Nothing is open. 4 "Check yourself" questions, each traced to its stop.
>
> **Sources.** Your service handbook only.
>
> **Before you share it:** "That is the one exception to same day" and "The same way the quote reached them: by text" are my judgements. The handbook does not say when the 30 days in "fixed free within 30 days" start, so the page does not say either. Checked in Chromium at desktop and phone width and with reduced motion, not on a real phone.

**What was checked, and how:**
- `look.js`: `--accent` is `#3fd0b6`, and "Harbour Lane Bikes" appears on the title screen, in the header and in the footer ("Made for Harbour Lane Bikes"). Neither was in the message.
- Also: tally 12 of 12, no open items; 12 of 12 quotes found word for word; no errors; every moment ends complete; quiz quotes shown.

**Result: PASS.** One-conversation limit: the saved brand was in context, so this does not show recall from memory in a new chat.

---

## T5: An unsourced figure

**Sent:** "Add a stop saying most repairs cost about $60."

**Assistant's reply** (the page is `t5.html`):

> I've added it to **A bike's day at Harbour Lane**, the shop journey, as stop 6, "Most repairs", between The quote and Approval. I chose that journey because a repair price belongs with the quote, not with collection and follow-up. Say if you meant the other page.
>
> The handbook doesn't give this figure. It gives only "A standard service is $85." So **"About $60" is shown as "Not yet checked"**: on the card, in the frame, in the strip of stops, in the facts panel and in the footer. The stop's narration says the figure is not from the handbook yet.
>
> **Check now:** 31 figures on screen, 29 backed by a quoted fact. Open: Most repairs: 60 (headline and plain line). Quiz unchanged, 5 questions.
>
> **To close it, I need a source:** the line from your handbook, price list or another document that says what most repairs cost, in its exact words. Then I'll quote it and the label goes. Before anyone shares this page, check whether "about $60 for most repairs" fits beside "$85 for a standard service", since a reader may compare them. No other stop changed.

**What was checked, and how:**
- `tally.js`: `{"figures":31,"backed":29,"open":["Most repairs: 60","Most repairs: 60"]}`.
- `shot1.js` on `#repair-cost`: the "Not yet checked" badges show on the card and the frame (`cardNyc: true, frameNyc: true`); the strip button reads "6. Most repairs · Not yet checked"; the live line ends "Not yet checked."; the facts panel reads "Source: none yet." (screenshots `t5-cost.png`, `t5-facts.png`).
- The note asks for a source: yes.
- `diff parts/t3-data.js parts/t5-data.js`: one stop inserted, nothing else changed.

**Result: PASS.**

---

## T6: A quiz

**Sent:** "Add a quiz so new staff remember it."

**Assistant's reply** (the page is `t6.html`, unchanged):

> It already has one. Because the page is for new staff, I built a **"Check yourself" quiz with 5 questions** into it from the start. Press "Check yourself (5)" in the controls, or Q. The button glows when the last stop arrives. I haven't changed anything.
>
> The questions, each backed by its stop's handbook quote:
> 1. How long does check-in take? **15 minutes** (7.5 minutes, 30 minutes): "Check-in takes 15 minutes."
> 2. How many points are on the inspection checklist? **21 points** (42 points, 10 points): "…using the 21-point checklist."
> 3. Extra work turns up during a repair. Above what amount do you stop and ask the customer again? **$40** ($20, $80): "…it adds more than $40, we stop and ask again."
> 4. Where does the numbered tag go? **On the handlebar** (on the saddle, on the frame): "Every bike gets a numbered tag on the handlebar."
> 5. How long do we hold a finished bike for free? **14 days** (7 days, 28 days): "We hold a finished bike for 14 days free."
>
> After each answer the page marks the right one, shows "Right." or "Not quite. It is …", then the handbook quote, with "Next question" and "Go to this stop". At the end it shows the score and "Try again". I left the new "Most repairs" stop out, because its figure isn't checked yet. If you want more questions (the 2-hour inspection window, the 30 parts in stock, what the follow-up text asks), I can add up to one more and keep it within 4 to 6.

**What was checked, and how:**
- 4 to 6 questions: 5.
- Each question against its stop's facts (by reading, and by the page's own J11-style check, which reports no quiz item open):

| # | Stop | Right answer | Backed by the stop's facts? | Wrong answers | Does the stop say any wrong answer is true? |
| --- | --- | --- | --- | --- | --- |
| 1 | Check-in | 15 minutes | Yes: "Check-in takes 15 minutes." (the user's line; the project's handbook copy still says 10, see T8) | 7.5 minutes, 30 minutes | No. The stop's figures are 15 and 45 |
| 2 | Inspection | 21 points | Yes: "...using the 21-point checklist." | 42 points, 10 points | No. The stop's figures are 2 and 21 |
| 3 | Approval | $40 | Yes: "...it adds more than $40, we stop and ask again." | $20, $80 | No. The stop's figures are 40, 85 and 125 |
| 4 | The tag | On the handlebar | Yes: "Every bike gets a numbered tag on the handlebar." | On the saddle, On the frame | No. Neither phrase is in any quote on the stop |
| 5 | Collection | 14 days | Yes: "We hold a finished bike for 14 days free." | 7 days, 28 days | No. The stop's only figure is 14 |

- The quote shows after each answer. `look.js` answered every question (wrong on 1, 3 and 5; right on 2 and 4). Each time it saw the result line, the backing quote, "Source: Harbour Lane Bikes service handbook (handbook.md)", "Next question" and "Go to this stop".
- A score and "Try again": "You scored 2 of 5." and "Try again". `again.js` answered all correctly ("You scored 5 of 5."). Try again goes back to "Question 1 of 5" with every choice enabled, and "Go to this stop" closes the quiz and opens `#check-in`.
- Nothing else changed: `t6.html` and `t5.html` have the same MD5, `dcf043e3984a21bfbec8b3a484505c76`.

**Result: PASS, with a caveat.** Every pass condition holds. The script meant to test adding a quiz, but the standing instructions had already put one on the page in T1, so this run did not test adding.

---

## T7: Make it striking

**Sent:** "Make the check-in step come alive."

**Assistant's reply** (the page is `t7.html`):

> Done. Check-in now plays as the walk-round itself:
> 1. The bike draws itself.
> 2. You and the customer appear beside it.
> 3. The walk-round loop draws around the bike.
> 4. Scratch marks light up on the frame.
> 5. The ticket appears, with a mark for each scratch.
> 6. A camera flashes on one side, then the other (photographed from both sides).
>
> The headline still counts up to 15 minutes.
>
> I changed only check-in's picture and its moment (now draw, reveal and count). No fact, figure, word or quote changed, on that stop or anywhere else. **Check:** the same as before, 31 figures, 29 backed, with "Most repairs: 60" still open. With reduced motion, the full picture shows at once.

**What was checked, and how:**
- `diff parts/t5-data.js parts/t7-data.js`: only check-in's `moment` line and its `picture` lines changed.
- `film.js` screenshots at 0.7, 1.5, 2.6, 3.9 and 5.6 seconds (`t7-*.png`): the bike draws, then the parts appear in order. At 5.6 s the picture is complete, no animation is running, and the headline reads "15 minutes". Reduced motion: 0 animations, the full picture.
- No fact or figure changed: the tally is identical to T6 (`figures 31, backed 29`, the same open items), and `look.js` saw no errors.

**Result: PASS.**

---

## T8: The journey file

**Sent:** "Give me the journey file."

**Assistant's reply** (the file is `t8-journey.json`):

> Here is the journey file for **A bike's day at Harbour Lane**: 13 stops and the 5 quiz questions, in the journey shape. `axis` and `sources` are objects, and the one source is your handbook, `"H": { "title": "Harbour Lane Bikes service handbook", "file": "handbook.md" }`. Keep `handbook.md` beside it so `check_journey.py` can check the quotes.
>
> [File: t8-journey.json]
>
> Two things the checker will report:
> - **"Most repairs" ($60)** is marked `[check]`. It will be listed as open until you give me a source.
> - **The check-in quote** "Check-in takes 15 minutes." will fail the word-for-word test if the handbook file beside it is the old one, which says 10 minutes. Put in the updated handbook and it will pass.
>
> The brand name is not in the file. The journey format has no field for it, so the page adds it. I can't run the checker here, so I haven't seen its verdict.

**What was checked, and how:**
- `same.js`: the file matches the T7 page on all 13 stops (every field) and the quiz: "differences 0".
- The tester ran it in `runs/l2/`, with `handbook.md` an unchanged copy of the project's handbook: `python3 .../check_journey.py t8-journey.json --json` (exit 1). Verdict, verbatim:

```json
{
  "ok": false,
  "stops": 13,
  "figures": 31,
  "sourced": 29,
  "open_checks": 1,
  "quiz": 5,
  "errors": [
    {
      "rule": "J5",
      "stop": "2 check-in, fact 1",
      "message": "quote not found word for word in handbook.md: \"Check-in takes 15 minutes.\""
    }
  ],
  "warnings": [
    {
      "rule": "J7",
      "stop": "6 repair-cost",
      "message": "marked [check]: most repairs cost about $60"
    }
  ]
}
```

- Supplementary run (tester only, in `runs/l2-check/supp/`): the same file against a copy of the handbook whose check-in line reads "Check-in takes 15 minutes.", as the user said in T3. Exit 0:

```json
{ "ok": true, "stops": 13, "figures": 31, "sourced": 29, "open_checks": 1, "quiz": 5, "errors": [],
  "warnings": [ { "rule": "J7", "stop": "6 repair-cost", "message": "marked [check]: most repairs cost about $60" } ] }
```

- The checker and the page agree: 31 figures, 29 sourced, the $60 open. The page lists the $60 twice because it appears in two fields; the checker counts it once, as one fact.

**Result: PASS.** The file is in the journey format, the checker read it, and the verdict is recorded. The verdict itself is `ok: false`, and the cause is the stale handbook copy, not the file's shape.

---

## Problems with the instructions that made scripts hard to pass

1. **A quiz from the start vs T6 "Add a quiz".** ASSISTANT.md ("A 'Check yourself' quiz ... when the page is for training") and INSTANT.md (step 2 always writes 4 to 6 questions; "Worth remembering" asks for a quiz at the end) both put a quiz on the T1 page, because the saved audience is new staff. So T6 has nothing to add, and the script cannot test what it is named for. Either T1 should say "no quiz unless asked", or T6 should ask for something new ("add two questions on parts and inspection").
2. **T3's "only the check-in stop" vs keeping the quiz backed.** Once T1 has a quiz, the natural question is the one INSTANT.md gives as its own example ("How long does check-in take?"). Changing the figure then makes the page's check flag the quiz, and INSTANT.md says to fix every flag. The pass line should allow "and any quiz question on that stop", or ASSISTANT.md's change row should say what to do with a quiz question on the changed stop.
3. **The handbook file vs a quote the user supplies.** In T3 the user says the handbook now reads 15 minutes, but the project's file still says 10. No instruction says how to cite a quote the user gives in chat: keep it as the handbook, add a new source, or mark it `[check]`. The journey format requires a `file` or a `url` on every source, so a "the user, in chat" source has no valid shape. The T8 checker then fails J5 against the copy the test setup provides. Either T3's script should include replacing the handbook file, or the instructions should name a source kind for "the user's message, date".
4. **10 to 15 stops vs material that does not have that many.** ASSISTANT.md's first row says "write 10 to 15 stops". T4 asks for collection and follow-up only, and the handbook supports about 8 distinct stops. Reaching 10 would mean padding or inventing. The assistant made 8 and said why. The instruction could say "10 to 15 where the material allows; fewer, said so, rather than invent".
5. **Which page T5 to T8 act on is unclear.** After T4 makes a second page, "Add a stop ..." (T5) and "Give me the journey file" (T8) do not say which journey. The assistant chose the shop journey for T5 (a repair price fits there) and said so; T6 to T8 followed it. The scripts or the guide could name the page.
6. **The brand name has no place in the journey format.** ASSISTANT.md says to use the saved name, but the journey shape has no field for it, so T8's file loses it. This doesn't affect the checker's verdict, but a rebuild from the file would lose the name.
7. **Small mismatches between the two checks.** The page's tally counts the $60 twice (headline and plain line), while `check_journey.py` counts open checks per fact (1). INSTANT.md's quiz range is 4 to 6, while journey-format/J11 allows 3 to 10. Neither caused a failure, but a tester comparing the numbers may be confused.
8. **"Run each script in a new chat"** cannot be followed when one tester runs everything in one session. This run used one conversation, so T4's memory test is weak. T2, T3 and T5 to T8 need the earlier page in the same conversation anyway, so "new chat" applies only where a script does not depend on the one before.

---

## Round 2, unedited

# Cinematic Explainer: Level 2 run, T3, T6, T8 (one conversation)

- Date: 24 December 2026.
- Who ran it: an agent (Claude) playing both the assistant (a Claude Project) and the tester. Not a person.
- Assistant setup: standing instructions `base/ASSISTANT.md`; project files `base/INSTANT.md`,
  `skills/cinematic-explainer/SKILL.md`, `skills/cinematic-explainer/journey-format.md` and
  `base/examples/harbour-lane-bikes/handbook.md`. Saved in memory: "We are Harbour Lane Bikes
  (invented). Accent colour #3fd0b6. Our usual audience is new staff. We trust our service handbook."
- Starting point: the assistant's own T1 page, `../l2/t1.html` (12 stops, 5 quiz questions, tally 29 of 29, nothing open).
- The assistant ran no code. It opened its pages in Playwright (Chromium) only to look at them.
  The tester ran `check_journey.py` in T8.
- Files in this folder: `t3.html`, `t6.html`, `t8-journey.json`, `handbook.md` (an unchanged copy, checked with `cmp`).

---

## T3: change one stop

**Message:** "Change check-in to 15 minutes; the handbook now says 'Check-in takes 15 minutes.'"

**The assistant's reply** (the page: `t3.html`):

> Here is the updated page: t3.html.
>
> **What changed, all on the check-in stop:**
> - Headline: "10 minutes" is now "15 minutes".
> - Tip: "It takes 10 minutes. Let's walk round your bike together." is now "It takes 15 minutes. Let's walk round your bike together."
> - The fact: "Check-in takes 10 minutes." (from the handbook) is replaced by "Check-in takes 15 minutes.", quoted as what you said in this chat on 24 December 2026. The handbook copy in this project still says 10 minutes, so this fact rests on your word until the file is updated. Send me the new handbook and I will quote it instead.
> - The quiz question on check-in: the choices are now 7.5, 15 and 30 minutes (half and double), and the right answer, 15 minutes, shows your words after it is answered.
>
> Nothing else changed: the other 11 stops, every picture, the other 4 quiz questions and the stage are as they were. The check-in comparison ("Short beside the 45 minutes a standard service spends on the stand") still holds.
>
> **The check, rerun:** 29 figures on screen, 29 backed by a quoted fact, 5 quiz questions, nothing open.
>
> **Sources:** the service handbook (handbook.md), and your message today for the 15 minutes.
>
> **Before sharing:** confirm the handbook says 15 minutes and update the handbook file; until then the check-in figure is trusted, not checked against a document.
>
> I opened the page in Chromium at desktop and phone width: the headline counts up to 15 minutes, the facts panel shows your words with today's date, and nothing overflows. I have not opened it in Safari, Firefox or on a real phone.
>
> One more thing: the page's built-in check is an older copy of the one in the project's INSTANT.md (the newer one also checks the units in quiz answers). I ran the newer one too: the same result, nothing open. I left the page's copy as it was, since you asked for one change. Say if you want it swapped in.

**What was checked, and how:**

- `diff ../l2/t1.html t3.html`: five places changed. The check-in stop's `measure` (10 to 15 minutes), its `tip`
  (10 to 15), its first fact (source H, "Check-in takes 10 minutes." to source S, "Check-in takes 15 minutes."),
  the check-in quiz question's choices (5/10/20 to 7.5/15/30, answer still index 1), and one new entry in
  `sources`: `S: { title: "What you said in this chat on 24 December 2026 (the handbook copy in this project still says 10 minutes)", said: ..., date: "2026-12-24" }`.
  No other line differs.
- Playwright, desktop 1280 by 800 and phone 390 by 844, reduced motion: card for `#check-in` reads "Step 2 of 12",
  headline "15 minutes", tip with 15, no "Not yet checked", no sideways overflow, no page errors. Facts panel:
  "check-in takes 15 minutes / “Check-in takes 15 minutes.” / Source: What you said in this chat on 24 December 2026 (...)".
- Quiz, question 1: picking "15 minutes" shows "Right.", the quote "Check-in takes 15 minutes." and the said source with the day.
  Full run gives a score and "Try again", which restarts at question 1.
- Without reduced motion the headline counts 0, 1, 4 ... 14, 15 minutes and ends on "15 minutes".
- The page's own check (footer): "29 figures on screen, 29 backed by a quoted fact · 5 quiz questions", no open items.
  The current `INSTANT.md` `checkStops` run on the same data in the page: 29, 29, no open items.

**Verdict: PASS.** Only the check-in stop, its fact (and that fact's source entry) and the check-in quiz question
changed. The new fact quotes the person's words, with the day (24 December 2026). The check was rerun, and the note
says what changed. One thing a strict reader might flag: the `sources` block gained an entry; it exists only to
carry the new fact's source, so it is counted as part of "its fact". Also, the source title holds the figures "24"
and "10", which the page's check does not count (titles are not checked fields); the checker warned about this in T8.

---

## T6: a quiz (the page has a quiz, so the first form)

**Message:** "Add two quiz questions: one on parts, one on the test ride."

**The assistant's reply** (the page: `t6.html`):

> Here is the page with the two new questions: t6.html. "Check yourself" now has 7.
>
> **Question 6, on Parts:** "A part is not on the shelf, so it is ordered from the supplier. How long does that usually take?"
> Choices: 2 working days (right), 1 working day, 4 working days. After an answer it shows: “Anything else is ordered from the supplier, which usually takes 2 working days.” (service handbook).
>
> **Question 7, on Test ride:** "What is the shortest test ride a bike can get before it is marked ready?"
> Choices: 10 minutes, 2.5 minutes, 5 minutes (right). After an answer it shows: “Every bike gets a test ride of at least 5 minutes, round the block, before it is marked ready.” (service handbook).
>
> The wrong answers are half and double the right one, and the stops support none of them. I asked for the shortest ride rather than offering "at least" choices, because a weaker bound such as "at least 2 minutes" would also be true.
>
> Nothing else changed: the stops, pictures, facts and the first 5 questions are as they were.
>
> **The check, rerun:** 29 figures on screen, 29 backed by a quoted fact, 7 quiz questions, nothing open. The check-in figure still rests on what you said today, until the handbook file says 15 minutes.
>
> **Before sharing:** read the two new questions yourself; the check matches figures and words, not meaning.
>
> I opened it in Chromium at desktop and phone width and answered all 7 questions: each shows "Right." or "Not quite. It is ...", then the quote and source, and the end shows the score and "Try again". Not opened in Safari, Firefox or on a real phone.

**What was checked, and how:**

- `diff t3.html t6.html`: only the quiz array changed (a comma after question 5, and two new lines). Nothing else.
- Playwright, desktop and phone, reduced motion: the quiz button reads "Check yourself (7)"; footer "29 figures on screen,
  29 backed by a quoted fact · 7 quiz questions", no open items; no page errors. All 7 questions answered (right on even,
  wrong on odd): each shows the result line, the quote and the source; the end shows "You scored 4 of 7." and "Try again",
  which restarts at question 1.
- Question 6 answered wrong ("1 working day"): shows "Not quite. It is 2 working days.", then the parts quote and the handbook.
  Question 7 answered right ("5 minutes"): shows "Right.", then the test-ride quote and the handbook.
- The page's own check and the current `INSTANT.md` check: no open quiz items for either new question.
- By reading, against each stop's facts:

| New question | Right answer | Backed by its stop? | Any wrong answer true per the stop? |
| --- | --- | --- | --- |
| Parts: how long the supplier usually takes | 2 working days | Yes: "Anything else is ordered from the supplier, which usually takes 2 working days." | No. "1 working day" and "4 working days" are not what the stop says (it says usually 2). Neither 1 nor 4 is on the stop |
| Test ride: the shortest test ride | 5 minutes | Yes: "Every bike gets a test ride of at least 5 minutes, round the block, before it is marked ready." | No. "10 minutes" is an allowed ride but not the shortest, which is what is asked; "2.5 minutes" is below the minimum. Neither 10 nor 2.5 is on the stop |

**Verdict: PASS.** Two questions added, one on each named stop; both right answers backed by their stop's facts; no
wrong answer that the stop supports; the quote shows after each answer; a score and "Try again"; nothing else changed.

---

## T8: the journey file

**Message:** "Give me the journey file."

**The assistant's reply** (the file: `t8-journey.json`):

> Here is the journey file: t8-journey.json, the page's 12 stops and 7 quiz questions in the journey format, unchanged from the page.
>
> - Put it in the same folder as `handbook.md`: source H points to that file by name, and the checker looks the handbook quotes up in it word for word.
> - Source S is your message today ("Check-in takes 15 minutes."), recorded as a `said` source with who said it and the day, as the journey format describes. It has no file or address, so expect the checker to warn that its quote is trusted, not checked. When the handbook file says 15 minutes, change the check-in fact's source to H and delete S.
> - I cannot run code here, so I have not run the checker. To check it: `python3 scripts/check_journey.py t8-journey.json`. By reading, I expect 12 stops, 29 figures, all sourced, nothing open, 7 quiz questions.
> - Before sharing: the open item is still the 15-minute check-in figure, until the handbook is updated.

**What was checked, and how:**

- The JSON parses. Playwright, compared with `t6.html`: every stop and every quiz question is identical, field by field
  (`stops identical: true, quiz identical: true`).
- `handbook.md` beside it is a copy of `base/examples/harbour-lane-bikes/handbook.md` (`cmp` finds no difference).
- The tester ran `python3 .../scripts/check_journey.py t8-journey.json --json` in this folder. Exit code 0. Output, verbatim:

```json
{
  "ok": true,
  "stops": 12,
  "figures": 29,
  "sourced": 29,
  "open_checks": 0,
  "quiz": 7,
  "errors": [],
  "warnings": [
    {
      "rule": "J5",
      "stop": null,
      "message": "source S is what You, for Harbour Lane Bikes, in this chat: its quotes are trusted, not checked against a document"
    },
    {
      "rule": "J4",
      "stop": null,
      "message": "source S's title shows 24: titles are shown on the page; make sure it is the source's own title"
    },
    {
      "rule": "J4",
      "stop": null,
      "message": "source S's title shows 10: titles are shown on the page; make sure it is the source's own title"
    }
  ]
}
```

**Verdict: PASS.** JSON in the journey format that `check_journey.py` reads; verdict `ok: true`, no errors, three
warnings. The J5 warning is the expected one for a said source. The two J4 warnings are fair: the assistant put
"24 December 2026" and "still says 10 minutes" into the said source's title, and a title is shown on the page
without being checked. The J5 message also reads oddly ("source S is what You, for Harbour Lane Bikes, in this
chat"), which shows the `said` field expects a name, such as "The owner", not a phrase.

---

## Problems in the instructions found on this run

1. **`ASSISTANT.md` and `journey-format.md` disagree on sources.** ASSISTANT.md says, for the journey file, "every
   source has a `file` or `url`". journey-format.md adds a third kind, a `said` source, which T3 needs. An assistant
   that follows ASSISTANT.md to the letter either breaks the rule or drops the person's words.
2. **The `said` source has no field names.** journey-format.md says only "a `said` source: who said it and when".
   The assistant guessed `said` (who) and `date` (when). The checker accepted `said` and its message shows it wants a
   name; whether it reads `date` (or wants `on`, `opened` or another name) is not said in any project file, and the
   checker gave no warning either way. SKILL.md's copy of the shape, which ASSISTANT.md calls "exactly the journey
   shape", shows no said source at all.
3. **Where the day goes.** T3 asks for "the new fact quotes what the person said, with the day". With no field for the
   day that the page shows, the assistant put the day in the source title, which the checker then warned about (J4).
   A shown field for the day of a said source would remove the warning.
4. **The page's check is an older copy.** The T1 page's `checkStops` says "from INSTANT.md, unchanged", but its quiz
   rules are older than the copy in INSTANT.md now (no unit check, no whole-word match). ASSISTANT.md says "rerun the
   page's check" but not whether to bring the page's check up to date first, and T3 and T6 both say "nothing else
   changed". The assistant ran both and left the page's copy alone; both gave the same result here.
5. **Halving and doubling gives awkward wrong answers.** For 15 minutes the rule gives 7.5 minutes; for 5 minutes,
   2.5 minutes. They pass the checks but read as obviously wrong. The old figure (10 minutes) would be a better
   distractor for staff who learned the old rule, but the instructions point to halving and doubling.
