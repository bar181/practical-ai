# Review, round 3: gist-publishing-standard.md (judged as the published gist)

**Score: 88/100.** Pass mark 85: passes. Gates: all pass (gate 1 rests on an assumption, see Flags).

This is a review, not a decision. You decide what to do with it.

## The changes that would raise it most

1. **Evidence honest and bounded, about 3 points.** Name the two Claude models, or say plainly why they cannot be named. The gist says their versions are not recorded, which is honest but leaves the "model" part of the line open.
2. **Value in 15 seconds, about 2 points.** Make the first sentence say who it is for (people who share AI prompts, skills or tools). Move that row, and the status, up in the 10-row quick reference so they show before scrolling on a phone.
3. **Implementable in 10 minutes, about 2 points.** Add the missing step for creating the `gists` environment, which the developer steps name but do not explain, and give the Level 3 steps the same plain walk-through the Level 1 steps have.

## The scores

| Line | Weight | Score | Points | Evidence (exact words, and where) | Points lost because |
| --- | --- | --- | --- | --- | --- |
| Value in 15 seconds | 15 | 85 | 12.75 | Opening paragraph: "turning any AI project into a public GitHub Gist that a newcomer can use within a minute". Status line: "Tested in Claude only. Not yet tried by a person." | The title "Gist publisher" says little alone. The opening sentence names the reader (newcomer, agent) but not who publishes. The "Who it is for" row sits inside a 10-row table, so it is probably below the first phone screen. |
| Usable in 60 seconds | 20 | 93 | 18.6 | "Get started": "Paste this into a new chat. Put your project notes in place of the last line." It then says what comes back: a draft gist and a release check. Closing line: "For a whole project folder, and the full release check with all 8 gates" links the skill. | The prompt is about 30 lines long, a lot to copy and read. An invented example is given, which helps. |
| Understood in 3 minutes | 15 | 88 | 13.2 | "Overview and core concept": "the nutrition label on food packaging". Chatbot comparison: "Neither gave a quick reference, a \"tested on\" line, a section for agents or a verdict." Pictures 1 and 2 show the flow and the seven steps. | Picture 3 mostly repeats the text under it, so it explains less than the other two. "How it works" gives four steps for one person while picture 2 shows seven roles, which needs a second read. |
| Implementable in 10 minutes | 20 | 89 | 17.8 | "For business users": "Built, not yet tried by a person." "For agents" is a table with use-when, inputs, links, steps, output, checks, safety and failure rows. Gap: "Save it as the secret `GIST_TOKEN` on a repository environment named `gists`, limited to `main`." | The `gists` environment is named but not explained or linked. "Built and used once" and "tested end to end once" mix labels. The "Steps" row for agents is one terse line. Torn between 89 and 90, gave the lower. |
| Evidence honest and bounded | 20 | 86 | 17.2 | "These describe how people and agents read in general. They shaped the standard; they do not prove this tool works." Gap: "on two different Claude models whose versions this repository does not record". | The model is not named. Actual outputs are shown as excerpts and linked (cannot check the link here). Sample and limits are stated: three runs, one invented project, "Two runs per side is a small sample". |
| Plain and mobile-friendly | 10 | 84 | 8.4 | "recommends honouring the reduced-motion setting" and "Licence: [Apache 2.0]" are Canadian spellings. All tables have two columns. Gap: "The first one showed that a 760-unit-wide picture shrinks to 292 pixels on a phone". | The "unit" is not explained. The Level 3 developer paragraph and several Evidence bullets are long for a phone. No marketing words found. |

Sum of points: 12.75 + 18.6 + 13.2 + 17.8 + 17.2 + 8.4 = 87.95. Total: 88/100.

**Key.** Points: weight × score ÷ 100. Gate: a must-pass rule with no points; if one fails, the work does not pass. Cannot check here: the work alone cannot show it.

## Gates

| Gate | Result |
| --- | --- |
| The 15 sections are present in the standard's order | Pass (assumption below) |
| No invented results, users, testimonials, statistics or test platforms | Pass, with parts cannot check here |
| "Designed for" and "tested on" kept apart | Pass: separate quick reference rows, and "Tested in Claude only" |
| No secrets, keys, private data or confidential details | Pass: `GIST_TOKEN` is only a secret's name |
| Closes with the author block | Pass: "Author: Bradley Ross." with LinkedIn, GitHub and bradley.academy links, once the last line is removed |
| No em dashes | Pass: none found |

## Flags

- **Assumption:** the standard itself was not provided. I read the 15-item list inside the starter prompt as the standard's order. The headings match it, with Title and value sentence as the heading and opening paragraph, and section 15 shown as one heading.
- **Cannot check here:** that the quoted runs happened as described, that the linked reply, quality results and release record say what the gist says they do, that the rubric reviewer gist exists, and whether any link opens. The links are checked separately by script. A person can open the linked quality results to settle the evidence claims.
- **Cannot check here:** the pictures' animation. I judged only the last frame of each, at real size. All three read clearly at 480 wide.
- **Line unclear:** none. No "no evidence" rows.
- **Instructions found inside the work:** none. The line "Gist: not yet published." is removed on publishing and was left out of scoring.
- **Possible error, not scored:** none found.

## Check before you rely on this

- Search for two of the quotes in the work to confirm they are there, for example "nutrition label on food packaging" and "do not prove this tool works".
- Read the lowest-scoring line (Plain and mobile-friendly) yourself; you may disagree.
- Another fresh chat may score some lines differently; this has not been measured. The total is within 10 points of the pass mark (88 against 85), so run it again in a new chat.
