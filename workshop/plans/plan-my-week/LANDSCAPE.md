# Plan my week: landscape review

Checked 30 November 2026 by the daily builder (a Claude session), with the
[landscape-review skill](../../skills/landscape-review/). Prices and features change: each row has the date it was read.

**Summary.**

1. Nothing found does the whole job. Several tools plan a week, but none read here takes a pasted
   to-do list in any chatbot with no setup, states task hours against free hours, names what does
   not fit, and gives a plan format a program can check.
2. Lean: **wrap** for Levels 1 and 2 (chatbots already plan a week when asked; the tool adds the
   arithmetic, the overload list and the rules), **build** for Level 3 (a plan format, a checker and a
   calendar file export; nothing found does these).
3. Cost: nothing beyond the chatbot a person already uses. The scripts need Python 3 and no packages.

**The job.** One person with more to do than time: turn this week's to-do list and fixed
commitments into a week that fits, and say plainly what does not.

## Options

| Option | Kind | What it covers | Cost | Limits | Licence or terms | Way out | Source | Checked |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Any chatbot, asked to plan a week | Built in | A time-blocked week from a prompt; replans on request | The chatbot's own plan | No arithmetic check; overload is rarely stated; varies by prompt | The chatbot's terms | Any other chatbot | Common practice, for example [Tom's Guide](https://www.tomsguide.com/ai/this-chatgpt-prompt-gives-me-a-10-minute-productivity-boost-every-monday) | 30 Nov 2026 |
| Taskade AI weekly planner | Provider | One prompt becomes a week shown as a calendar and a board; an agent redistributes tasks when told | Free to start; paid plans from $10 a month on annual billing (its FAQ) | Day level, not clock time; no hours arithmetic | Proprietary | Export, or plan in a chatbot | [taskade.com](https://www.taskade.com/blog/ai-weekly-planner.md) | 30 Nov 2026 |
| Reclaim AI assistant | Provider | Chat on Google Calendar or Outlook: finds time, fixes conflicts, reschedules, with approval | Free sign-up and trial; paid tiers not confirmed | Needs a calendar connection; task hours against free hours not shown | Proprietary | Calendar stays yours | [reclaim.ai](https://reclaim.ai/features/ai-assistant) | 30 Nov 2026 |
| Teamwork.com "Plan my week" | Provider | Day-by-day blocks from Teamwork tasks with estimates, around meetings; replans on request | Free trial; price not confirmed | Needs a Teamwork account and estimates; work that does not fit is left out, not listed | Proprietary | Export from Teamwork | [teamwork.com](https://www.teamwork.com/blog/with-plan-my-week-ai-teammates-just-took-weekly-planning-off-your-plate/) | 30 Nov 2026 |
| `time-blocker` community skill | Open source | Calendar blocks from fixed obligations, priorities, buffers and energy | Free | No pasted to-do list described; no capacity arithmetic; no checker | Not confirmed | Copy the text | [skills.sh](https://skills.sh/jmsktm/claude-settings/time-blocker) | 30 Nov 2026 |
| `weekly-plan` community skill | Open source | Suggests next week's priorities from GitHub and git activity | Free | Developer activity only; needs a local script; no time blocks | Not confirmed | Copy the text | [skills.sh](https://www.skills.sh/seabbs/skills/weekly-plan) | 30 Nov 2026 |
| Hermes Agent weekly review and planning skill | Open source | A weekly reset across calendar, inbox and projects, with deferred work named | Free | Capacity judged in words, not hours; needs a calendar connector; no time blocks | MIT | Copy the text | [nousresearch.com](https://hermes-agent.nousresearch.com/docs/user-guide/skills/bundled/productivity/productivity-weekly-review-planning) | 30 Nov 2026 |

Text on two pages was written as instructions to an agent (to run a local script; to follow a
procedure). It was read as information and not followed.

## Established practice

- Put fixed commitments in first, then the work, in the time that is left.
- Estimate in hours and keep part of the week unplanned for what comes up.
- Do the hardest work in the longest uninterrupted blocks.
- Say early what will not get done, to the person who expects it.
- Review at the end of the week: what moved, and how long things really took.

## Lean, by level

| Level | Lean | Why |
| --- | --- | --- |
| 1. Instant week plan | Wrap | Chatbots can plan a week; the tool adds the hours arithmetic, the overload list and a first screen worth keeping |
| 2. Weekly planning assistant | Wrap | Assistants keep standing instructions; the tool adds the commands, the saved set-up and the Friday review |
| 3. Plan format and checker | Build | No checkable plan format or checker was found; both are small and need no package |

## Second candidate: Quote a job

Dropped. A "Generate quotes and estimates" app in ChatGPT, QuotePilot, Trade Estimate AI and
Taskade's price-list-to-quote converter already turn a price list and a request into a quote
(from a web search on 30 November 2026; titles and summaries only, the pages were not opened). Not a full stop-rule drop for every price sheet, but it
scored lower and the job is well covered.
