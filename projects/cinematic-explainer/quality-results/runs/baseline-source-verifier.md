# Baseline for the second candidate: a plain chatbot asked to check links

Recorded unedited. Made on 23 December 2026 by a fresh AI session (Claude, through a subagent) that had seen none of the build. The second candidate, the source and link verifier, was dropped; this is its baseline.

**The message:** "Check that every link in this paragraph from our newsletter supports the sentence it sits beside:" followed by four sentences, each with a link (NASA's Sun facts, the Eiffel Tower's official site, JPL on Voyager 1, a PNAS paper on ants; the Voyager sentence says 2025).

---

I can't open the links from here, so I've checked each sentence against what I know about the source and the claim. Treat this as a first pass. Before you send, click each link and confirm that the page says what the sentence says.

**1. The Sun holds about 99.8% of the mass in the Solar System**
- **Claim:** Correct. The usual figure is about 99.8% (sometimes given as 99.86%).
- **Link:** Probably supports it. NASA's Sun facts page normally gives this figure.
- **Verdict:** Likely fine. Check that the page still loads and still gives the figure.

**2. The Eiffel Tower has stood 330 metres tall since 2022**
- **Claim:** Correct. In March 2022 a new digital radio antenna added about 6 metres, which took the tower from 324 m to 330 m.
- **Link:** Probably does not support it. Going by its title, the "Why does the Eiffel Tower change size?" article is about the metal expanding in summer heat and shrinking in the cold, which moves the tower by a few centimetres. It may not mention the 2022 antenna or the 330 m figure at all.
- **Verdict:** Likely mismatch. Open the page and check. If it doesn't mention the antenna, link to a source that does, such as the tower's own figures page or a news report from March 2022.

**3. In 2025 Voyager 1 became the first spacecraft to reach one light-day from Earth**
- **Claim:** The year looks wrong. Voyager 1 was expected to reach one light-day (about 25.9 billion km, or 16.1 billion miles) in **November 2026**, not 2025. It is the first spacecraft to get that far.
- **Link:** I can't confirm that this JPL article exists at this exact address. If it does, check the date it gives.
- **Verdict:** Likely error. Change "In 2025" to "In November 2026", if that's when it happened, and test the link. If the page doesn't load, find the real NASA or JPL announcement.

**4. There are about 20 quadrillion ants on Earth, according to a 2022 study**
- **Claim:** Correct. Schultheiss and colleagues estimated about 20 quadrillion (2 × 10¹⁶) ants in *PNAS* in September 2022.
- **Link:** Plausibly that paper. The PMC number fits the timing, but I can't confirm the ID from memory.
- **Verdict:** Likely fine. Check that the link opens "The abundance, biomass, and distribution of ants on Earth".

**Summary**

| # | Claim | Link supports it? | Action |
|---|---|---|---|
| 1 | Sun 99.8% | Likely yes | Quick check |
| 2 | Eiffel Tower 330 m since 2022 | Likely no (the page is about heat expansion) | Replace the link |
| 3 | Voyager 1 in 2025 | Year likely wrong | Fix the year and test the link |
| 4 | 20 quadrillion ants | Likely yes | Confirm the PMC ID |

If you paste the text of each page here, I can confirm each one properly.
