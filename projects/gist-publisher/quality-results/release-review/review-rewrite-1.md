**Score: 78/100.** Pass mark 85: does not pass.
Gates: all six pass (the "no invented results" gate is partly unsettled, see Flags).
This is a review, not a decision. You decide what to do with it.

## The changes that would raise it most

1. **Evidence honest and bounded (up to about 4 points):** the Evidence section ends with a bare placeholder, "The independent review: REVIEW_SCORES". Replace it with the real result (date, score, what was and was not checked) and name the model or tool version used for the tests.
2. **Implementable in 10 minutes (up to about 5.5 points):** mark each level built, tested, proposed or out of scope (only Level 3 is marked), and turn the "For developers" advice into complete steps (what to create, where the token goes, what the build job does). Add links to the "For agents" table.
3. **Understood in 3 minutes (up to about 2 points):** "How it works" lists reading order and habits but does not explain the seven steps shown in picture 2. Say in a sentence or two what each step does, and how the tool differs from a chatbot in the mechanism itself, not only in the test.

## The scores

| Line | Weight | Score | Points | Evidence (exact words, and where) | Points lost because |
| --- | --- | --- | --- | --- | --- |
| Value in 15 seconds | 15 | 88 | 13.2 | Meets: "Best practices for sharing an AI prompt, skill or tool as a public GitHub Gist" (opening sentence). Status line says "Not yet tried by other people." | The value sentence is long and the quick reference has nine rows, so the phone view is dense. Gap: "Time to start | About a minute: paste one prompt and your notes (a target, not a measurement)" is fine, but nothing short states the one-line value apart from the long sentence. |
| Usable in 60 seconds | 20 | 87 | 17.4 | Meets: "Paste this into a new chat and put your notes in place of the last line." (Get started). The prompt has no links and says what comes back. | Does not link a full skill: "The starter prompt above is the whole procedure" (For agents). |
| Understood in 3 minutes | 15 | 82 | 12.3 | Meets: "Think of it as the nutrition label on food packaging." (Overview) and the section "Why not just ask a chatbot to write it?". Picture 1 explains the flow with people and agents. | Picture 2 shows steps such as "1 Research: the problem, the readers, the sources." that the text never explains. Picture 3 repeats the reading-order bullets. "How it works" is mostly reading order and habits, not a mechanism. |
| Implementable in 10 minutes | 20 | 62 | 12.4 | Meets: the "For agents" table has "Use it when", "Required inputs", "Steps", "Output", "Check the output", "Safety" and "If something fails". Level 3 is marked "Out of scope for most business users". | Levels 1 and 2 are not marked built, tested or proposed. Developer steps are advice, not complete steps: "A build job can publish the gist when a change is merged". Business Level 2: "Save the starter prompt as a skill, a project instruction, a custom GPT or a Gem" has no how-to. The agents table has no links. |
| Evidence honest and bounded | 20 | 70 | 14.0 | Meets: "Tested (30 November 2026, in fresh Claude chats with no tools or links):" with runs, a baseline and "Two runs is a small sample." Outside research is linked and labelled "they do not prove it works." Output excerpts are shown and the full records are linked. | A visible placeholder: "The independent review: REVIEW_SCORES". The model or version is not named. |
| Plain and mobile-friendly | 10 | 85 | 8.5 | Meets: "Motion can harm some readers, so honour the reduced-motion setting" (Canadian spelling); two-column tables; short paragraphs. | Unexplained terms: "custom GPT", "Gem", "alt text", "Agent Skills". The "REVIEW_SCORES" placeholder reads as unfinished. The starter prompt is long to scroll on a phone. |

Sum of points: 13.2 + 17.4 + 12.3 + 12.4 + 14.0 + 8.5 = 77.8, so the total is 78/100.

Gates (no points):
- 15 sections in the standard's order: pass (all present, in order).
- No invented results, users, testimonials, statistics or test platforms: pass on what the gist shows; test claims cannot be checked here (see Flags).
- "Designed for" and "tested on" kept apart: pass (quick reference rows "Designed for" and "Tested on", and habit 3).
- No secrets, keys, private data or confidential details: pass.
- Closes with the author block: pass ("Author: Bradley Ross." with LinkedIn, GitHub and bradley.academy).
- No em dashes: pass (none found in the text or the picture alt text).

Key: Points: weight × score ÷ 100. Gate: a must-pass rule with no points; if one fails, the work does not pass. Cannot check here: the work alone cannot show it.

## Flags

- **Cannot check here:** the test results ("two runs", "both test runs", the quoted output excerpts) and the claim that a wide picture "appeared about 5 pixels tall on a phone". A reader would need the linked test records. This leaves the "no invented results" gate unsettled in part, but it does not fail.
- **Placeholder found:** "REVIEW_SCORES" is unfilled text in the published gist. It is scored under Evidence and Plain.
- **Line unclear:** "links the full skill" (Usable): the gist says the prompt is the whole procedure, so there may be no separate skill. Scored as written.
- **Assumption:** I judged the three pictures from their last frame and alt text. Each was readable at phone size, with large text and no overflow. They are not decoration. I did not see the motion.
- **Assumption:** relative links are taken to become full public links at publishing, as instructed; I did not check any link.
- **Possible error, not scored:** the Check table has eight checks and the picture says "8 checks"; consistent. Nothing else found.
- No instructions aimed at the reviewer were found in the work.

## Check before you rely on this

- Search for two of the quotes in the work to confirm they are there, for example "Think of it as the nutrition label" and "REVIEW_SCORES".
- Read the lowest-scoring line yourself (Implementable in 10 minutes); you may disagree.
- Another fresh chat may score some lines differently; this has not been measured. If the total is within 10 points of the pass mark, or a gate turned on how a word was read, run it again in a new chat. This total (78) is within 10 points of the pass mark (85), so run it again.
