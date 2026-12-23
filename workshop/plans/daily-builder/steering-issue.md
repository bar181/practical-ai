This issue is the daily builder's memory and your controls. The builder reads it at the start of every run, keeps the Backlog and Lessons below up to date, and adds one log comment per run. Nothing here is merged or published.

## How to steer

Write a comment, in plain words. These mean:

- **pause**: do nothing until you write **resume**. A paused run reads this issue and stops, with no comment and no message.
- **next: an idea or a plan**: build this next if it clears the bar. If it does not, the log says why, with the plain chatbot's reply.
- **never: an idea**: add it to Lessons as rejected; it is never proposed again.
- **why: a pull request or a decision**: the next log comment answers.

Anything else you write is followed when it breaks no rule of the prompt or the repository. Your words come before the builder's scoring. The prompt is [`workshop/plans/daily-builder/scheduled-task-prompt.md`](https://github.com/bar181/practical-ai/blob/main/workshop/plans/daily-builder/scheduled-task-prompt.md).

## Backlog

Ranked by score out of 100; a candidate needs 75 or more to be built. Each one records the gap a plain chatbot leaves, what a program would check, the baseline verdict and its date, and its status. Seeded on 23 December 2026 from the plans; none is scored or tested yet.

| Candidate | From | Score | Baseline | Status |
| --- | --- | --- | --- | --- |
| Cinematic explainer | [plan](https://github.com/bar181/practical-ai/tree/main/workshop/plans/cinematic-explainer), with Cosmic Zoom as the example | not yet | not yet | Plan on main |
| AI Films | branch `claude/kind-bell-a34gv7`, 1 December 2026, no pull request | not yet | not yet | Overlaps the cinematic explainer: Bradley to decide |
| Source and link verifier | [plan](https://github.com/bar181/practical-ai/tree/main/workshop/plans/source-verifier) | not yet | not yet | Plan |
| Task and dependency graph | [plan](https://github.com/bar181/practical-ai/tree/main/workshop/plans/task-graph) | not yet | not yet | Plan |
| Core memory | [plan](https://github.com/bar181/practical-ai/tree/main/workshop/plans/core-memory) | not yet | not yet | Plan |
| Connections hub | [plan](https://github.com/bar181/practical-ai/tree/main/workshop/plans/connections-hub) | not yet | not yet | Plan |
| Estimator | [draft](https://github.com/bar181/practical-ai/tree/main/workshop/drafts/estimator) | not yet | not yet | Draft |
| Website chatbot | [plan](https://github.com/bar181/practical-ai/tree/main/workshop/plans/website-chatbot) | not yet | not yet | Plan |

## Lessons

- Rubric reviewer and Weekly status update: merged on 24 November 2026.
- Customer issue helper (#34), Delegation brief (#35), Plan my week (#40) and Feedback themes (#44): closed unmerged on 23 December 2026 as "far too easy and not valuable". Each took one input and gave one tidy result, which a chatbot already does when asked in one sentence.
- Plan my week (#40) waited three weeks for a review while daily runs added 17 commits and 13 comments to it. A draft waiting for review is left alone; waiting days go to groundwork for the next candidate.
