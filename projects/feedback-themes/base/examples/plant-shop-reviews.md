# Example: 26 plant shop reviews, sorted into themes

This is what a good result looks like. Made on 1 December 2026 by a fresh AI session (Claude) playing
a plain chatbot, given only the message below and the text of
[`INSTANT.md`](../INSTANT.md), which the message links to. It ran on the version before the last three
small wording changes; [the run on the final file](../../quality-results/runs/2026-12-01-instant-plant-shop/round-6/reply.md)
gives the same headline and urgent comments. The shop, its reviews and the names in them
are invented. Nothing below the line is edited. A script checked it afterwards: every comment counted
once, the tally adds up, and all 20 quotes are word for word in the comments they name
([`check_reply.py`](../../skills/feedback-themes/scripts/check_reply.py), recorded in
[the evidence](../../quality-results/README.md)).

**The message:**

```
Find the themes in this feedback with Feedback themes:
https://raw.githubusercontent.com/bar181/practical-ai/main/projects/feedback-themes/base/INSTANT.md
Count them, quote people's own words, and
put anything urgent first.

The feedback (reviews, survey answers,
tickets, as rough as it is):
November reviews for our online plant shop, copied from the site
★★★★★ Monstera arrived huge and healthy, better than the photos. - Priya
★★ Took 11 days to arrive. The order page said 3-5 working days.
★★★★★ Packaging was brilliant, every pot wrapped in paper not plastic
★ Fiddle leaf fig arrived with half the leaves snapped off. Sent photos, no reply yet.
★★★★ Lovely plants, delivery a bit slow though
★★★★★ The care card that came with it is so useful, finally kept a calathea alive!
★ I was charged twice for one order (two payments of £42.50 on my card statement). Emailed twice, nothing back. Will do a chargeback if I don't hear by Friday.
★★★ Plant fine but the pot was cracked
★★★★★ Fast delivery, 2 days, great condition
★★ Waited nearly two weeks. No tracking updates after it left the warehouse.
★★★★★ Best snake plant I've ever bought. Will order again.
★ Bought the peace lily for my flat. Nothing on the listing said it is toxic to cats. My cat chewed a leaf and has been at the emergency vet overnight. Please put warnings on these.
★★★★ Great selection of rare plants, prices a bit high
★★★★★ Customer service sorted a wrong plant in a day, really kind - Tom
★★ Pothos arrived with yellow leaves and soggy soil, smelled of rot
★★★★★ Paper packaging, no plastic, plants perfect. This is how it should be done.
★★★ Delivery was late but the plant was ok
★★★★ Good plants, wish there was a cheaper delivery option, £6.99 for one small plant is a lot
★★ Ordered a bundle for a gift, one of the three plants was missing and the gift note wasn't included
★★★★★ My second order, both times perfect
★ No reply to three emails about a damaged plant. Really poor.
★★★★★ The care card QR code video helped me repot without killing it
★★★ Nice plant, but 9 days for delivery is too long in 2026
★★★★ Rubber plant was smaller than the listing photo suggested but healthy
★★★★★ Arrived in two days, beautifully packed, and a handwritten thank you note!
★★ Leaves broken on arrival, the box had been crushed
```

---

**26 comments read. 2 need action today. The biggest theme: Delivery took too long (5 of 26, 19%).**

### Act today

| Comment | Their words | Why today | Suggested move |
| --- | --- | --- | --- |
| C12 (★) | "My cat chewed a leaf and has been at the emergency vet overnight." | An animal is hurt, and the listing gives no pet toxicity warning. | Contact the customer today; add pet toxicity warnings to the peace lily and similar listings. |
| C7 (★) | "I was charged twice for one order (two payments of £42.50 on my card statement)." | Money taken wrongly, two emails unanswered, chargeback threatened by Friday. | Check the payments, refund the duplicate £42.50 and reply to the customer today. |

### What people are saying

| Theme | How many | Mood | In their words | Next step |
| --- | --- | --- | --- | --- |
| Delivery took too long | `████████████████████` 5 (19%) | unhappy | "Took 11 days to arrive. The order page said 3-5 working days." (C2); "No tracking updates after it left the warehouse." (C10) | Check courier times against the promised 3-5 days |
| Arrived damaged or unhealthy | `████████████████` 4 (15%) | unhappy | "Fiddle leaf fig arrived with half the leaves snapped off." (C4); "Pothos arrived with yellow leaves and soggy soil, smelled of rot" (C15) | Review box strength and pre-dispatch plant checks |
| Healthy, beautiful plants | `████████████` 3 (12%) | happy | "Monstera arrived huge and healthy, better than the photos." (C1); "Best snake plant I've ever bought." (C11) | Feature these reviews on product pages |
| Arrived fast | `████████` 2 (8%) | happy | "Fast delivery, 2 days, great condition" (C9); "Arrived in two days, beautifully packed" (C25) | Find what made these orders arrive quickly |
| Paper packaging, no plastic | `████████` 2 (8%) | happy | "every pot wrapped in paper not plastic" (C3); "This is how it should be done." (C16) | Mention paper packaging on the order page |
| The care card helped | `████████` 2 (8%) | happy | "finally kept a calathea alive!" (C6); "The care card QR code video helped me repot without killing it" (C22) | Keep the care card and QR videos |
| Getting a reply from customer service | `████████` 2 (8%) | mixed | "Customer service sorted a wrong plant in a day, really kind" (C14); "No reply to three emails about a damaged plant." (C21) | Reply to every open email this week |
| Prices and delivery cost | `████████` 2 (8%) | asking | "prices a bit high" (C13); "£6.99 for one small plant is a lot" (C18) | Consider a cheaper delivery option for small orders |
| Other | `████████` 2 (8%) | mixed | "one of the three plants was missing and the gift note wasn't included" (C19); "smaller than the listing photo suggested" (C24) | Check gift bundle packing and listing photos |

**Keep doing:** customers love how healthy and big the plants are: "Monstera arrived huge and healthy, better than the photos." (C1)

**Worth watching:** unanswered emails come up in three comments (C4 "Sent photos, no reply yet.", C7, C21), and in two of them the customer is already angry; this could grow fast.

### Every comment, sorted

- Delivery took too long (5): C2, C5, C10, C17, C23
- Arrived damaged or unhealthy (4): C4, C8, C15, C26
- Healthy, beautiful plants (3): C1, C11, C20
- Arrived fast (2): C9, C25
- Paper packaging, no plastic (2): C3, C16
- The care card helped (2): C6, C22
- Getting a reply from customer service (2): C14, C21
- Prices and delivery cost (2): C13, C18
- Act today (2): C7, C12
- Other (2): C19, C24

5 + 4 + 3 + 2 + 2 + 2 + 2 + 2 + 2 + 2 = 26. Every comment counted once.

### Notes

- One review per line, numbered C1 to C26 in the order pasted; the line "November reviews for our online plant shop, copied from the site" is a heading, not a comment.
- C7 (charged twice) and C12 (cat at the vet) fit no theme, so they are counted once under Act today. Second themes noted but not counted: C4 and C7 also mention no reply; C25 also praises packaging; C16 also says the plants were perfect.
- Shares are rounded half up, so they add to 102% here rather than exactly 100%.
- Check any quote against the original review before using it in public. No replies have been written or sent; you decide what goes out.

Want to see what changes next time? Say 'keep these themes', then paste the next batch of comments.
