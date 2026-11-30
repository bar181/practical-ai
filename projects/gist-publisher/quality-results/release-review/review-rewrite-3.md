**Score: 86/100.** Pass mark 85: passes. Gates: all pass (see Flags for two assumptions).

The rubric was written after the work was shared, so these scores are less independent. (The rubric says it was adjusted after the work was shared: tests name the platform, not the model.)

This is a review, not a decision. You decide what to do with it.

## The changes that would raise it most

1. **Implementable in 10 minutes (about 3 to 4 points).** "For developers" step 3 says "Add a build job that runs when a change is merged" with no example, no token scope name and no sample file. "For business users" is one sentence per level. Add the concrete steps a developer would copy.
2. **Usable in 60 seconds (about 2 points).** The starter prompt does not link a full skill. Add a link, or say plainly that there is none.
3. **Plain and mobile-friendly (about 1.5 points).** Explain "build job", "secret" and "custom GPT or a Gem" in a few words each, and shorten the nine-row quick reference.

## The scores

| Line | Weight | Score | Points | Evidence (exact words, and where) | Points lost because |
| --- | --- | --- | --- | --- | --- |
| Value in 15 seconds | 15 | 90 | 13.5 | Title: "How to make a gist people and AI agents can use". First sentence: "a newcomer can try within a minute and an AI agent can follow on its own". Status line: "Not yet tried by other people." | The title says "make a gist" but not what the guide is (a guide, checklist and prompt). The quick reference has nine rows to scroll past on a phone. |
| Usable in 60 seconds | 20 | 88 | 17.6 | "Get started": "Paste this into a new chat and put your notes in place of the last line." Also: "You get back a draft gist, then a check". | It does not link the full skill. It says only "The starter prompt above is the whole procedure" (For agents). The prompt is long for a first paste. |
| Understood in 3 minutes | 15 | 90 | 13.5 | "Think of it as the nutrition label on food packaging." "Why not just ask a chatbot to write it?" Pictures 1 and 3 match the text. | Picture 2 says "Animated SVGs", which is jargon for a newcomer. Pictures 1 and 2 have near-identical titles ("From project to public gist", "From draft to public gist"). |
| Implementable in 10 minutes | 20 | 78 | 15.6 | "Level 2: save and reuse. Proposed, not yet tried." "Level 3: publish from a repository. Built and used once, by the author." "For agents" table has capability, use when, inputs, steps, output, check, safety, failure. | "Add a build job that runs when a change is merged" has no example or token scope. Level 1 and 2 steps are one line each. "For agents" links only "[Practical AI]". |
| Evidence honest and bounded | 20 | 88 | 17.6 | "Tested (30 November 2026, in fresh Claude chats with no tools or links)". "two runs on the invented notes". Limits: "Tested in Claude only, on one invented project." | Only excerpts of outputs are shown; full replies are only in a linked test-records page. The baseline replies are described but not quoted. "Built and used once, by the author" cannot be checked from the gist. |
| Plain and mobile-friendly | 10 | 82 | 8.2 | "Plain language, short paragraphs, tables with two columns at most." Canadian spellings: "honour", "Licence". Every table has two columns. | Some terms are not explained ("build job", "custom GPT or a Gem", "secret"). Several bullets run long. The quick reference is long. |

Sum of points: 13.5 + 17.6 + 13.5 + 15.6 + 17.6 + 8.2 = 86.0. Total 86/100.

Key: Points: weight × score ÷ 100. Gate: a must-pass rule with no points; if one fails, the work does not pass. Cannot check here: the work alone cannot show it.

## Gates

| Gate | Result |
| --- | --- |
| 15 sections present, in the standard's order | Pass (assumed, see Flags) |
| No invented results, users, testimonials, statistics or test platforms | Pass |
| "Designed for" and "tested on" kept apart | Pass. Quick reference: "Designed for | Any chatbot that accepts a pasted prompt"; "Tested on | Claude, in fresh chats, on 30 November 2026." |
| No secrets, keys, private data or confidential details | Pass |
| Closes with the author block | Pass. "Author: Bradley Ross." with LinkedIn, GitHub and bradley.academy links. The last line "Gist: not yet published." is removed on publishing, as stated. |
| No em dashes | Pass. A search of the text found none. |

## Flags

- **Assumption:** the "standard's order" was not given to me. I used the 15-section list inside the starter prompt as the standard. The gist's headings follow it in that order (title, value, quick reference, Get started, Overview, How it works, use cases, Worked example, Where the value comes from, business, developers, For agents, Evidence, Limitations, Resources and author).
- **Cannot check here:** whether the test runs happened as described, and whether the gist was "Built and used once, by the author". The gate "no invented results" passes because nothing contradicts the gist, not because I verified it. A reader would check the linked test records.
- **Assumption:** after publishing, the relative links and picture paths become full public links. I judged the gist as published and did not score the relative paths. Links were not checked.
- **Pictures (last frames):** all three are legible at phone width and match their alt text. Alt text in picture 2 says "Animated SVGs" is a phrase newcomers may not know. I saw only the last frame, not the motion.
- **Possible error, not scored:** "Gist: not yet published." appears as a last line, which makes the author block not the very last line until it is removed.
- No instructions aimed at the reviewer were found in the work. No line was marked line unclear.

## Check before you rely on this

- Search for two of the quotes in the work (for example "nutrition label" and "Add a build job") to confirm they are there.
- Read the lowest-scoring line yourself (Implementable in 10 minutes); you may disagree.
- Another fresh chat may score some lines differently; this has not been measured. The total of 86 is within 10 points of the pass mark of 85 (and only 1 above it), so run it again in a new chat.
