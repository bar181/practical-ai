# Landscape review: Feedback themes

Written by the daily builder on 1 December 2026, with the
[landscape-review skill](../../skills/landscape-review/SKILL.md). It covers the top two candidates of
the day's scored list. Every fact carries the date it was checked; prices that could not be
confirmed say so.

**Summary.**

1. **Does it already exist?** In parts. Feedback platforms (Thematic, Enterpret, Dovetail and
   others) do theme analysis at scale for a fee. Free prompts ask a chatbot for themes, counts and
   quotes. None read checks that the quotes are really in the comments, that the counts add up, or
   lifts out the one comment that needs action today.
2. **Lean for the level being built:** wrap, then build. Chatbots already sort text into themes;
   the tool adds a fixed output shape, an "act today" list and a checker for quotes and counts.
3. **Cost:** nothing beyond the chatbot the person already uses. Level 3 scripts need Python 3,
   standard library only.

## The job, in one sentence

A person with a pile of comments (reviews, survey answers, support tickets, course feedback, app
store reviews or issues) wants to know what people are saying, how many said it, in their own
words, and which single comment needs action today.

## Candidate 1: Feedback themes

### What exists

| Option | Kind | What it covers | Cost | Limits | Licence or terms | Way out | Source | Checked |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A chatbot asked plainly ("summarise these reviews") | Built in | Themes and a summary in any chatbot | Free tier or the person's plan | Counts and quotes are not checked; the shape changes every time; rare urgent comments are easy to miss | The chatbot's terms | Nothing to lose | Known from using the products, not researched today | 1 Dec 2026 |
| `design:research-synthesis`, a skill in Anthropic's design plugin | Built in (Claude, with the plugin) | Turns interview notes, survey results, support tickets or NPS answers into themes, insights and recommendations | Included where the plugin is available | Read from its one-line description only; not read in full. Claude only | Anthropic's terms | Use any chatbot | The skill listing in a Claude session | 1 Dec 2026 |
| "Best Claude prompts for analyzing customer feedback", a vendor guide by Enterpret | Prompt guide | A prompt that clusters answers into 8 to 15 themes, ranked by count, with sentiment and three quotes per theme; a separate prompt for signs a customer will leave | Free to read | The guide itself says: no stable theme list, so themes drift between runs; no memory across sessions; no link back to each customer; a practical limit of about 500 answers. No check of counts or quotes | Vendor page | Nothing to lose | [enterpret.com](https://www.enterpret.com/guides/best-claude-prompts-for-analyzing-customer-feedback), dated 15 May 2026 | 1 Dec 2026 |
| "Customer Feedback Analyst", a prompt in useful-ai-prompts | Open source | Themes with a count or percentage, sentiment, 2 or 3 quotes per theme, promoters against detractors | Free | Warns against ignoring rare but serious signals, but has no separate list for them; no check of counts or quotes | MIT | Copy it | [aj-geddes.github.io](https://aj-geddes.github.io/useful-ai-prompts/prompts/customer-feedback-analyst), updated 28 Feb 2026 | 1 Dec 2026 |
| Thematic | Provider | Theme analysis of open-text feedback at scale | Custom, by data volume; a free trial mentioned | An account and data import | Vendor terms | Export the data | [zonkafeedback.com list](https://www.zonkafeedback.com/blog/thematic-analysis-software), a page by a competitor, updated 12 Nov 2026 | 1 Dec 2026 |
| Enterpret | Provider | Feedback analysis across sources for product teams | Custom | An account and connected sources | Vendor terms | Export the data | Same list | 1 Dec 2026 |
| Dovetail | Provider | Research and feedback analysis, tagging and themes | A free plan; Pro from $30 per user per month (as listed by a competitor; not confirmed on Dovetail's own page) | An account and a workspace | Vendor terms | Export the data | Same list | 1 Dec 2026 |
| Zonka Feedback, Kapiche, Usercall, NVivo, MAXQDA, ATLAS.ti, Delve, Dedoose, Taguette and others | Provider or open source | Survey platforms with AI themes, or research coding tools | Not confirmed; the list gives conflicting prices for Zonka | An account, a licence or a desktop install | Mixed | Export | Same list | 1 Dec 2026 |
| Claude's use-case page "Analyze patterns in user feedback" | Guide | Not read: the page redirects to academy.claude.com, which this session could not open | Not confirmed | Not confirmed | Not confirmed | Not confirmed | [claude.com](https://claude.com/resources/use-cases/analyze-patterns-in-user-feedback) | 1 Dec 2026 |

### Established practice

1. Read everything once before naming themes, then code each comment against a fixed list (a
   codebook), so this week's counts can be set beside last week's.
2. Count comments, not mentions, so one long complaint does not count five times.
3. Keep the customer's own words beside each theme. A summary in the analyst's words loses trust.
4. Lift out low-frequency, high-severity comments: safety, legal threats, data exposure, someone
   leaving. The prompt above names this risk and the vendor guide has a separate prompt for people
   leaving.
5. Keep "other" visible. Comments that fit no theme are often the early sign of a new one.

### The lean, level by level

| Level | Lean | Why |
| --- | --- | --- |
| 1. Instant experience | Wrap | Every chatbot can sort text. The gap is the shape: counts that add up, quotes that are real, and "act today" first |
| 2. Assistant capability | Wrap | A saved theme list (codebook) answers the drift the vendor guide names, so weeks can be compared |
| 3. Engineering toolkit | Build | No open checker was found that tests quotes against the comments and counts against the coding. Small, standard library, easy to maintain |

**Stop rule:** not met. The platforms do the whole job only with an account, an import and a fee;
the free prompts do not check their own output. Nothing could not be avoided: there is a free route
at every level.

### Dependencies and pricing for the level being built

| Dependency | What for | Cost | Who pays | Way out |
| --- | --- | --- | --- | --- |
| Any chatbot | Levels 1 and 2 | The person's existing free tier or plan | Each user | Any other chatbot |
| Python 3, standard library | Level 3 scripts | Free | Nobody | Any language; the format is plain JSON |

## Candidate 2: Team handbook knowledge base

The job: a team lead wants their handbook, policies and how-tos turned into short entries a chatbot
answers from, naming the entry it used.

| Option | Kind | What it covers | Cost | Limits | Licence or terms | Way out | Source | Checked |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| NotebookLM (Google) | Built in, Google Workspace | Answers questions from uploaded sources, with citations to the passage used; an Enterprise edition exists | Not confirmed today | Google account; the sources stay in its notebook | Google's terms | Keep the source files | [workspace.google.com](https://workspace.google.com/intl/en_au/products/notebooklm), [Google Cloud docs](https://docs.cloud.google.com/gemini/enterprise/notebooklm-enterprise/docs) | 1 Dec 2026 |
| Claude Projects, ChatGPT Projects, Gemini Gems | Built in | Answer from files added as project knowledge | The person's plan | Citations vary by product; not checked today | Each product's terms | Keep the source files | Known from using the products, not researched today | 1 Dec 2026 |
| Team knowledge-base Q&A recipe | Open guide | A recipe for an agent that answers team questions from a knowledge base | Free | Not read in full | Not confirmed | Not confirmed | [rkalani1.github.io](https://rkalani1.github.io/agent-builder-field-guide/recipes/team-knowledge-qa/) | 1 Dec 2026 |

**Lean: reuse as is, for most of the job.** Answering from uploaded documents with the passage
named is what NotebookLM and chatbot projects already do. What would remain to build (an owned
entry format and a list of unanswered questions) is a thin layer, and it overlaps the policy book in
the open Customer issue helper pull request (#34) and the planned [Core memory](../core-memory/).
This candidate was not taken today.

## Decision

Feedback themes is built today: wrap for Levels 1 and 2, build the checker for Level 3.

## The scored list, 1 December 2026

The daily builder's eight candidates, each with its three levels, scored before this review.

| Candidate | Level 1 | Level 2 | Level 3 | Score |
| --- | --- | --- | --- | --- |
| **Feedback themes** (new) | Paste comments: counted themes in their own words, urgent first | The same themes each week, a comparison, replies drafted | Digest format, a checker for every quote and count, a reply checker, a comparison | **92** |
| Team handbook knowledge base (new; 84 in the last run) | Paste a handbook: short entries with sources, three answers that cite them | Answers team questions naming the entry | Entry format and a source-quote checker | 84 |
| Task and dependency graph (plans) | A goal becomes tasks, with what is ready and what is blocked | Keeps a project's graph current | Ready set, cycles and critical path by script | 83 |
| Receipts into an expense sheet (plans) | Receipt photos become a table, unclear ones flagged | Monthly expenses in a saved format | A totals and tax checker | 83 |
| Retrospective writer (new) | Notes from a sprint or incident become a timeline, what went well and badly, and actions | Runs each retro and keeps last time's actions in view | Timeline and action checker | 82 |
| Ask your spreadsheet (early draft) | A CSV gives what changed and the rows behind it | A weekly numbers check | A row-citation checker | 77 |
| Lead responder (plans) | One enquiry becomes a qualified reply draft | Replies in the house style | None beyond Level 2 (would be left out) | 77 |
| Inbox triage and replies (early draft) | Pasted emails sorted, two replies drafted | Daily triage | None beyond Level 2 (would be left out) | 77 |

Score out of 100: repeatable (20), easy to understand (15), real Level 1 (15), Level 2 (10), Level 3 (10), finishable today (10), two or more working files (10), reuse (5), safe (5). Feedback themes: 18, 14, 14, 9, 9, 9, 9, 5, 5. Skipped: anything with a folder in `projects/` or `docs/`, Customer issue helper (#34), Delegation brief (#35), Plan my week (#40), and Quote a job (dropped by the last run's landscape review).
