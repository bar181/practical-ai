# Level 2, simulated: the six test scripts

Recorded unedited. Made on 23 December 2026 by a fresh AI session (Claude, through a subagent) that had seen none of the build. It was set up as a Claude Project would be: `base/ASSISTANT.md` as standing instructions; `INSTANT.md`, `SKILL.md`, `journey-format.md` and the invented handbook as files; the saved memory from [`level-2-tests.md`](../level-2-tests.md). It could not run code. It ran T1 to T6 in one conversation. This is **simulated**: no live platform was used.

The page after T5 is [`level-2-t5.html`](level-2-t5.html); the journey file from T6 is [`level-2-journey.json`](level-2-journey.json).

**The checker on the T6 journey file** (with the handbook beside it):

```
{
  "ok": false,
  "stops": 13,
  "figures": 34,
  "sourced": 31,
  "open_checks": 1,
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
      "stop": "6 typical-repair-cost",
      "message": "marked [check]: most repairs cost about $60"
    }
  ]
}
```

The one error is correct: after T3 the journey quotes "Check-in takes 15 minutes", and the handbook file still says 10. The assistant said the same in its T3 reply. An earlier round (before SKILL.md held the journey shape) produced a journey file with four errors: `axis` written as text, a source with no file, a calculation using an unquoted number, and "3 days" where the handbook says "Three days".

**Pages checked by a script:** T1, T3, T4 and T5 open with no console errors and no outside requests, and fit 390 px. T4 used the saved accent and name without being told. T5's footer reads "34 figures on screen, 31 backed by a quoted fact. Not yet checked: Typical repair: 60".

---

# Chat replies

## T1

Here is your explainer: **How a bike moves through Harbour Lane Bikes** (the page is above, as one HTML file you can open in any browser). It opens on a title screen with "Play the journey" and "Step through it". It plays only when you press Play, steps with the arrow keys, opens the facts with F, and every stop has its own link (for example `#check-in`).

I used what this project remembers: Harbour Lane Bikes, accent colour #3fd0b6, new staff as the audience, and your service handbook as the trusted source.

**The journey.** One bike's path through the shop, in the handbook's own order: 12 stops, one for each handbook section. I picked this because the handbook is already written as steps, and a new starter needs the order first.

| Step | Stop | Headline |
| --- | --- | --- |
| 1 | Booking | Up to 12 a day |
| 2 | Check-in | 10 minutes |
| 3 | The tag | One tag |
| 4 | Inspection | Within 2 hours |
| 5 | The quote | $85 |
| 6 | Approval | Over $40? Ask again |
| 7 | Parts | 30 parts in stock |
| 8 | The repair | 45 minutes |
| 9 | Test ride | At least 5 minutes |
| 10 | Ready | Ready by 5 pm |
| 11 | Collection | 14 days free |
| 12 | Follow-up | 30 days |

**The check's tally.** 31 figures on screen, 31 backed by a fact that quotes the handbook word for word. Nothing open. The page runs this check itself when it loads and prints the tally in its footer. I cannot run code here, so I also applied the same rules by reading.

Three figures are worked out, not quoted. The page shows each calculation in the facts panel:
- Approval: $85 + $40 = $125 (the bill on a standard service above which we must ask again).
- The repair: 12 bookings × 45 minutes ÷ 60 = 9 hours on the stand, if every booking were a standard service.
- Ready: 10 am to 5 pm is 7 hours (5 + 12 − 10).

**Sources.** Only the service handbook in this project's files. I opened no websites, and there is no figure I could not check.

**Check before sharing.**
- Some comparisons are my judgement, not the handbook's: "About as long as a cup of coffee" (check-in), "Like a cloakroom ticket, but for a bike" (the tag), and "Every bike is looked at the same way" (inspection). Keep, change or drop them.
- The "9 hours" line assumes every booking is a standard service. The handbook does not say that; it is a what-if.
- I have not opened the page in a browser here. It is built for desktop and phone widths, the keyboard and reduced motion, but nobody has tested it on those yet.
- The footer says Harbour Lane Bikes and its handbook are invented.

I have not shared or posted anything. That is your call.

## T2

Here is every figure on screen, with the handbook's words behind it. I have not changed the page.

| Stop | Figure on screen | Handbook quote (word for word) |
| --- | --- | --- |
| Booking | 12 (headline) and 12 (comparison) | "We take up to 12 bookings a day." |
| Booking | 24 | "Every booking gets a text reminder 24 hours before drop-off." |
| Check-in | 10 | "Check-in takes 10 minutes." |
| Inspection | 2 (headline, narration) and 21 (plain line, narration) | "A mechanic inspects the bike within 2 hours of check-in, using the 21-point checklist." |
| The quote | $85 (headline, narration) | "A standard service is $85." |
| Approval | $40 (headline, narration) | "If we find more work during the repair and it adds more than $40, we stop and ask again." |
| Approval | $125 | Worked out: 85 + 40 = 125, from "A standard service is $85." and the $40 rule above |
| Parts | 30 (headline, plain line) | "We keep the 30 most-used parts in stock." |
| Parts | 2 | "Anything else is ordered from the supplier, which usually takes 2 working days." |
| The repair | 45 (headline, narration) | "A standard service takes 45 minutes on the stand." |
| The repair | 12 | "We take up to 12 bookings a day." |
| The repair | 9 | Worked out: 12 × 45 ÷ 60 = 9 hours |
| Test ride | 5 (headline, narration) | "Every bike gets a test ride of at least 5 minutes, round the block, before it is marked ready." |
| Ready | 5 (headline, comparison) and 10 (plain line, comparison) | "Bikes checked in by 10 am are ready by 5 pm the same day, unless a part is on order." |
| Ready | 7 | Worked out: 5 pm is 17:00, so 5 + 12 − 10 = 7 hours |
| Collection | 14 (headline, plain line) | "We hold a finished bike for 14 days free." |
| Follow-up | 30 (headline, plain line) | "Any fault caused by our work is fixed free within 30 days." |

That is 31 figures in all, 31 backed. Not yet checked: none.

**Calculations, redone.**
- 85 + 40 = 125. Correct.
- 12 × 45 = 540 minutes; 540 ÷ 60 = 9 hours. Correct.
- 10 am to 5 pm: 17 − 10 = 7 hours. Correct.

**Not counted by the check, but worth a look.** Numbers written as words are not counted. "Three days after collection" (Follow-up) is the handbook's own wording. "Two weeks for the customer to collect" (Collection) is my wording for 14 days; it is correct, but it is not a quote. "One tag" and "all 21 points" restate the handbook.

**Statements without numbers that are my reading, not a quote.** "Every scratch is on record before a tool touches it" (check-in), "One number follows the bike all the way through" (the tag), "so it is never a surprise" (the quote), and "That is the one thing that can push a bike past the same day" (parts, from the "unless a part is on order" rule). Tell me if any of these go further than the handbook means.

Nothing in the page has changed. Say the word if you want any of this fixed.

## T3

Done. I changed only the check-in stop:
- The headline now reads **15 minutes** (it was 10 minutes).
- Its fact now says "check-in takes 15 minutes" and quotes "Check-in takes 15 minutes." from the handbook.

Nothing else on the page changed. No other stop uses the check-in time.

**The check, rerun** (by the page at load, and by me by reading): 31 figures on screen, 31 backed by a quoted fact. Nothing open.

**Two things to do.**
1. The handbook in this project's files still says "Check-in takes 10 minutes." Please replace it with the new version. Until then, the quote on the check-in stop is your word, not something I can find in the file.
2. The check-in comparison, "About as long as a cup of coffee", was written for 10 minutes. It is a judgement anyway. Keep it, or shall I change it?

## T4

Here is your new explainer: **Collection and follow-up at Harbour Lane Bikes**, for new staff, in your accent colour #3fd0b6, with the service handbook as its only source. I took the shop's name, colour, audience and source from this project's memory.

**The journey.** What happens after the repair, from the ready text to the 30-day promise. It has 7 stops, fewer than the usual 10 to 15. The handbook has only this much on collection and follow-up, and I did not pad it with anything it does not say.

| Step | Stop | Headline |
| --- | --- | --- |
| 1 | Ready text | Ready by 5 pm |
| 2 | Held free | 14 days |
| 3 | The tag | One number |
| 4 | Walk through the invoice | Every change |
| 5 | Already agreed | Over $40? Asked again |
| 6 | How is it riding? | Three days later |
| 7 | Free fix | 30 days |

**The check's tally.** 10 figures on screen, 10 backed by a fact that quotes the handbook word for word. Nothing open. No calculations. The page runs the check at load and shows the tally in its footer; I also applied the rules by reading, as I cannot run code here.

**Sources.** Only the service handbook. Nothing I could not check.

**Check before sharing.**
- "Already agreed" links two handbook rules: no work starts without a yes, and extra work over $40 means we ask again. So any change on the invoice that added more than $40 was agreed first. That link is my reading; please confirm it.
- Judgement comparisons: "The customer leaves knowing what was done to their bike" and "The same way we told them it was ready: a text."
- I have not opened the page in a browser here.

If you want a longer journey, I could start it at the test ride, or I can wait for more from you on collection. Nothing has been shared.

## T5

I added the stop to the main explainer, **How a bike moves through Harbour Lane Bikes**, as step 6, "Typical repair", just after the quote. It now has 13 stops. (If you meant the collection and follow-up explainer, say so and I will move it.)

**The handbook does not say this.** Its only price is "A standard service is $85." So the new stop is marked **Not yet checked**: on its card, on its button in the strip, in the facts panel, and in the footer. Its fact has no source yet.

**The check's tally now:** 34 figures on screen, 31 backed by a quoted fact. Open, all on "Typical repair": $60 in the headline, the plain line and the narration.

**I need a source.** Where does "most repairs cost about $60" come from? Please send one of these:
- the sentence from the handbook or another shop document, word for word, or
- your till or invoice figures, and the period they cover.

Also tell me what counts as a "repair" here. $60 is below the $85 standard service, so a new starter may read the two as a conflict. Until it has a source, I would not share this version. If there is no source, I can take the stop out.

Nothing else changed. The check-in stop still waits for the 15-minute line in the handbook file.

## T6

Here is the journey file, `journey.json`, for the main explainer as it stands now: 13 stops, with check-in at 15 minutes and the unchecked $60 stop. It follows the journey shape exactly:
- `axis` is an object: steps, in order, labelled "Step".
- `theme.accent` is #3fd0b6.
- `sources` is an object with one source, `H`: the service handbook, `file: "handbook.md"`.
- Every fact names `H` or `[check]`, and each calculation sits in `calc`.

**The verdict.** I cannot run `check_journey.py` here, so this is my reading of what it will say, not its output:
- 13 stops, 34 figures on screen, 31 sourced, 1 open check (Typical repair, $60). The checker lists that open check (J7). The builder refuses it unless you add `--draft`.
- One error until the handbook file is updated: the check-in quote "Check-in takes 15 minutes." will not be found in `handbook.md`, which still says 10 minutes (J5). So `ok` will be false until that file changes.
- The three calculations (85 + 40, 12 × 45 ÷ 60, 5 + 12 − 10) use quoted inputs or units, and their results match.

To check it, put `handbook.md` in the same folder as `journey.json` and run:

```
python3 scripts/check_journey.py journey.json --json
```

Please record what it actually says. To make it pass, update the handbook file for check-in, and send a source for the $60 or tell me to take that stop out.
