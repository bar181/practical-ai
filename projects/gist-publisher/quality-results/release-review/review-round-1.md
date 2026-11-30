# Review, round 1: gist-publishing-standard.md (judged as the published gist)

**Score: 81/100.** Pass mark 85: does not pass.
**Gates:** all six pass (see Flags: the test claims themselves cannot be checked from the gist alone).

This is a review, not a decision. You decide what to do with it.

The rubric was written on 30 November 2026, before any gist was read, so these scores are independent of the rubric's writer.

## The changes that would raise it most

1. **Implementable in 10 minutes (about 4 points).** In "For developers", name the workflow file and where it lives, or say how to get it, so Level 3 can be set up from the gist alone. Today step 3 says "Merge" and the only route to the workflow is a link.
2. **Evidence honest and bounded (about 4 points).** Name the two models (and versions) in "Worked example and results" and "Evidence". Today they are only "two different models".
3. **Value in 15 seconds (about 3 points).** Put the status in or beside the value sentence, and move the first picture below the quick reference so the table is not pushed off a phone screen.

## The scores

| Line | Weight | Score | Points | Evidence (exact words, and where) | Points lost because |
| --- | --- | --- | --- | --- | --- |
| Value in 15 seconds | 15 | 75 | 11.3 | Opening paragraph: "turning any AI project into a public GitHub Gist that a newcomer can use within a minute". Quick reference, Status: "Draft, built and reviewed by AI. Not yet tried by a person." | The title "Gist publisher" says little alone. Picture 1 sits between the value sentence and the quick reference. The 10-row table puts status last, so it is likely below the first phone screen. |
| Usable in 60 seconds | 20 | 90 | 18.0 | "Get started": "you get back a draft gist and a release check". The prompt is in one code block, uses no links, and "the complete skill" is linked after it. | The prompt is about 35 lines and sits after a 10-row table. It lists "release check" without saying what the 8 gates are. |
| Understood in 3 minutes | 15 | 82 | 12.3 | "Overview and core concept": "the nutrition label on food packaging. The same boxes sit in the same place on every product". Same section: "Nothing is published until the starter prompt has been tested, the links work and an independent reviewer has scored it." | "Release gates" is never explained, and the 8 gates are not listed in plain words (only as keys in a JSON block). Picture 3 sits under "Where the value comes from" and repeats the reading-depth idea. Pictures 1 and 2 explain well. |
| Implementable in 10 minutes | 20 | 78 | 15.6 | "For developers": "Level 3: connect and automate. Built and tested end to end once." Same section: "Create a fine-grained personal access token with one permission: Gists, read and write." "For agents" has capability, trigger, inputs, links, steps, output, checks, safety and failure rows. | The workflow file is never named or shown. "Merge" assumes it already exists. The paths `projects/<slug>/...` assume the author's repository. Levels are marked built or tested, but "proposed" and "out of scope" appear only in "Limitations". |
| Evidence honest and bounded | 20 | 78 | 15.6 | "Evidence": "two fresh Claude sessions on two different models, one invented project with two planted traps." Same section: "Two runs per side is a small sample". Date, sample, limits, linked outputs and research caveats are all present. | No model is named. The gist's own example shows "[MISSING: model name and version used]" as a gap, yet its own tests leave the same gap. |
| Plain and mobile-friendly | 10 | 80 | 8.0 | "Overview and core concept": "Most AI tools are shared as one long prompt in a post or a chat." All tables have two columns. Spelling is Canadian ("licence", "honouring"). | Terms are not explained: "orchestrator" (in "A release check as data, for an orchestrator to branch on:"), "fine-grained personal access token", "GitHub Actions". The Evidence bullets are long. Phrases like "Honesty is built in" lean to promotion. |

Sum of points: 11.25 + 18.0 + 12.3 + 15.6 + 15.6 + 8.0 = 80.75. Total: 81/100.

**Key:** Points: weight × score ÷ 100. Gate: a must-pass rule with no points; if one fails, the work does not pass. Cannot check here: the work alone cannot show it.

## Gates

| Gate | Result |
| --- | --- |
| 15 sections present, in the standard's order | Pass. Title, value sentence, quick reference, get started, overview, how it works, use cases, worked example, where the value comes from, business, developers, agents, evidence, limitations, resources and author, in that order. |
| No invented results, users, testimonials, statistics or test platforms | Pass on what the gist shows. The test counts and dates cannot be checked here (see Flags). |
| "Designed for" and "tested on" kept apart | Pass. Separate rows in the quick reference. |
| No secrets, keys, private data or confidential details | Pass. Only the secret's name `GIST_TOKEN` appears. |
| Closes with the author block | Pass. Name, LinkedIn, GitHub and bradley.academy, once the last line is removed. |
| No em dashes | Pass. A search of the file found none. |

## Flags

- **Cannot check here:** the test claims (three runs, 11 and 12 gaps, the published rubric reviewer gist, the 292-pixel check) rest on linked files I did not open. The gate was passed because nothing in the gist contradicts itself. A person should open the quality results link.
- **Assumption:** the first paragraph is the "one-sentence value", and the "Canadian English" check is based on "licence" and "honouring" and no US-only spellings I noticed.
- **Assumption:** relative links and picture paths become full public links, as you said.
- **Pictures:** the last frames of pictures 1 and 3 show blank space under the card. If that is in the published picture, it wastes phone screen. Picture 2 has none.
- **Possible error, not scored:** none found. The "7 steps" picture and the "seven roles" text agree.
- No **no evidence** or **line unclear** marks, and no instructions found inside the work.

## Check before you rely on this

- Search for two of the quotes in the work to confirm they are there, for example "the nutrition label on food packaging" and "Two runs per side is a small sample".
- Read the lowest-scoring line yourself ("Implementable in 10 minutes" and "Evidence honest and bounded", tied at 78); you may disagree.
- Another fresh chat may score some lines differently; this has not been measured. If the total is within 10 points of the pass mark, or a gate turned on how a word was read, run it again in a new chat. This total is 4 points under the pass mark, so run it again.
