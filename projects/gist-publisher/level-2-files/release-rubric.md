# Release rubric

For the independent review in section 13 of [the standard](standard.md): a separate reviewer,
in a fresh session, scores the finished gist with the
[rubric reviewer](../../rubric-reviewer/base/SKILL.md). Give the reviewer this rubric, the gist
and its pictures, and nothing about how it was built or any earlier score. Written on 30 November
2026, before any gist was scored against it.

```
Rubric: a public gist for one Practical AI project
Written: 30 November 2026, before any gist was read
Adjusted: 30 November 2026, after the work was shared, at the owner's request: tests name the platform, not the model
For: a newcomer and an AI agent who receive only the gist link. Both should understand the concept, decide if it fits, try it, judge whether to trust it, and set it up without other help.
Pass mark: 85 (the release threshold)

| Line | Weight | Full marks looks like | Evidence to look for |
| --- | --- | --- | --- |
| Value in 15 seconds | 15 | The title, the value sentence and the quick reference say what it does, for whom and its status, before any scrolling on a phone | The title, the first sentence, the quick reference |
| Usable in 60 seconds | 20 | One self-contained starter prompt near the top works with no links, says what to paste and what comes back, and links the full skill | "Get started" |
| Understood in 3 minutes | 15 | The concept, one analogy, how it works and how it differs from an ordinary chatbot are clear to a newcomer; pictures explain rather than decorate | "Overview", "How it works", the pictures |
| Implementable in 10 minutes | 20 | Business and developer steps are complete; levels are marked built, tested, proposed or out of scope; "For agents" has trigger, inputs, links, steps, output, checks, safety and failure handling | "For business users", "For developers", "For agents" |
| Evidence honest and bounded | 20 | Tests name the date, the platform, the sample and the limits; actual outputs are shown or linked; outside research is linked with why it is relevant and is not treated as proof | "Worked example", "Evidence", "Limitations" |
| Plain and mobile-friendly | 10 | Canadian English, short paragraphs, terms explained, tables of two columns at most, no marketing words | Any section |

Gates (pass or fail, no points):
- The 15 sections are present in the standard's order, or a missing one is marked as missing.
- No invented results, users, testimonials, statistics or test platforms.
- "Designed for" and "tested on" are kept apart.
- No secrets, keys, private data or confidential business details.
- It closes with the author block: name, LinkedIn, GitHub and website links.
- No em dashes.

A reviewer also needs: the gist's pictures (or their alt text). The links can be checked separately by script.
```

A gist below 85, or with a failed gate, is not released. Record the score, every point lost and
what was changed in the project's `quality-results/`.
