# Review, round 2: gist-publishing-standard.md (judged as the published gist)

**Score: 88/100.** Pass mark 85: passes.
**Gates:** all six pass (the test claims themselves cannot be checked from the gist alone; see Flags).

This is a review, not a decision. You decide what to do with it.

The rubric was written on 30 November 2026, before any gist was read, so these scores are independent of the rubric's writer.

## The changes that would raise it most

1. **Evidence honest and bounded (about 3 points).** Name the two Claude models (and versions) in "Worked example and results" and "Evidence". Today they are only "two different models" and "whose versions this repository does not record".
2. **Implementable in 10 minutes (about 2.4 points).** In "For developers", make Level 3 fully followable from the gist: say what "Merge" needs to have set up first (the `gists` environment is created before the merge, with what limit), and give the target paths without the `<slug>` placeholder or say what to put there.
3. **Value in 15 seconds (about 1.5 points).** The title "Gist publisher" says little alone, and the quick reference is ten rows. Put the status in the value sentence itself, or shorten the table's first rows so the key facts fit one phone screen.

## The scores

| Line | Weight | Score | Points | Evidence (exact words, and where) | Points lost because |
| --- | --- | --- | --- | --- | --- |
| Value in 15 seconds | 15 | 90 | 13.5 | Opening paragraph: "turning any AI project into a public GitHub Gist that a newcomer can use within a minute". Status line directly below: "draft, built and reviewed by AI on 30 November 2026." | The title is a bare name. The quick reference is ten rows and "Tested on" is last, likely below the first phone screen. |
| Usable in 60 seconds | 20 | 92 | 18.4 | "Get started": "You get back a draft gist, then a release check". The prompt is one code block with no links, then an invented example and "[the complete skill]" link. | The prompt is about 35 lines and sits after the ten-row table. It names a "release check" but does not list the gates (they are listed later). |
| Understood in 3 minutes | 15 | 90 | 13.5 | "Think of it as the nutrition label on food packaging." "How it differs from asking a chatbot" gives a two-run comparison. "How it works" lists the 8 gates in a table. | Picture 3 mostly repeats the sentence under it. Pictures 1 and 2 explain well and are readable at phone width. |
| Implementable in 10 minutes | 20 | 88 | 17.6 | "For developers": "publishes the gist when the file is merged to `main`". It names `publish-gists.yml` and `publish_gist.py`, then three numbered steps. "For agents" has capability, use, inputs, links, steps, output, checks, safety and failure rows. | Step 3 is only "Merge". `projects/<slug>/level-2-files/gist/<name>.md` assumes the author's repository layout. Levels are marked built, tested, proposed and out of scope, but the workflow's repository permissions are not stated. |
| Evidence honest and bounded | 20 | 84 | 16.8 | "Evidence": "**Tested** (by AI, 30 November 2026, on two different Claude models whose versions this repository does not record". Same section: "Two runs per side is a small sample". Actual output is excerpted and linked; research is linked with why it matters and "they do not prove this tool works". | No model is named. The rubric asks for the model, and the gist leaves the same gap its own example flags. Held to the lower score because of this. |
| Plain and mobile-friendly | 10 | 86 | 8.6 | "Most AI tools are shared as one long prompt in a post or a chat." Spelling is Canadian ("licence", "honouring"). Terms such as "orchestrator" and "fine-grained personal access token" are explained in place. | The quick reference cells and the Evidence bullets are long for a phone. A JSON block is wide. "It gets better with use" leans to promotion. |

Sum of points: 13.5 + 18.4 + 13.5 + 17.6 + 16.8 + 8.6 = 88.4. Total: 88/100.

**Key:** Points: weight × score ÷ 100. Gate: a must-pass rule with no points; if one fails, the work does not pass. Cannot check here: the work alone cannot show it.

## Gates

| Gate | Result |
| --- | --- |
| 15 sections present, in the standard's order | Pass. Title, value sentence, quick reference, get started, overview, how it works, use cases, worked example, where the value comes from, business, developers, agents, evidence, limitations, resources and author, in that order. |
| No invented results, users, testimonials, statistics or test platforms | Pass on what the gist shows. Test counts and dates cannot be checked here (see Flags). The café and Priya are labelled invented. |
| "Designed for" and "tested on" kept apart | Pass. Separate rows in the quick reference. |
| No secrets, keys, private data or confidential details | Pass. Only the secret's name `GIST_TOKEN` appears. |
| Closes with the author block | Pass. Name, LinkedIn, GitHub and bradley.academy, once the last line is removed. |
| No em dashes | Pass. A search found none. |

## Flags

- **Cannot check here:** the test claims (three runs, 11 and 12 gaps, the published rubric reviewer gist, the 292-pixel check) rest on linked files I did not open. The gate passes because nothing in the gist contradicts itself. A person should open the quality results link.
- **Assumption:** the paragraph under the title is the "one-sentence value". Canadian English is judged from "licence" and "honouring", with no US-only spellings noticed.
- **Assumption:** relative links and picture paths become full public links, as you said.
- **Pictures:** the last frames of all three fit their content with no blank space. Text is large at 480 units wide. Picture 3 repeats text, so it is partly redundant.
- **Possible error, not scored:** none found. The seven steps in picture 2 match "the seven roles". Picture 1 says "8 release gates", matching the table.
- No **no evidence** or **line unclear** marks, and no instructions found inside the work.

## Compared with the last round

The rubric's lines and weights are the same. The previous review's points add up to its total (80.75, shown as 81).

| Line | Previous points | Points now | What changed |
| --- | --- | --- | --- |
| Value in 15 seconds | 11.3 | 13.5 | Status line now sits right under the value sentence and the first picture no longer sits before the quick reference. |
| Usable in 60 seconds | 18.0 | 18.4 | The prompt now says what comes back and has an invented example to paste. |
| Understood in 3 minutes | 12.3 | 13.5 | The 8 gates are listed in a table and the chatbot comparison is explained with a baseline. |
| Implementable in 10 minutes | 15.6 | 17.6 | The workflow and script are named with paths and the token steps are explained. Levels now include proposed and out of scope. |
| Evidence honest and bounded | 15.6 | 16.8 | Limits and the small sample are clearer and research is tied to its relevance. The models are still not named. |
| Plain and mobile-friendly | 8.0 | 8.6 | Terms are explained in place. Long cells remain. |
| Total | 81 (80.75) | 88 (88.4) | Up 7 points; now over the pass mark. |

## Check before you rely on this

- Search for two of the quotes in the work to confirm they are there, for example "Think of it as" and "Two runs per side is a small sample".
- Read the lowest-scoring line yourself ("Evidence honest and bounded", 84); you may disagree.
- Another fresh chat may score some lines differently; this has not been measured. If the total is within 10 points of the pass mark, or a gate turned on how a word was read, run it again in a new chat. This total is 3 points over the pass mark, so run it again before release.
