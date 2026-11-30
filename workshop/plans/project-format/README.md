# Plan: one simple page for each project, with a guide for each reader

Written on 29 November 2026 at the owner's request, by an AI coding session. It covers a review of
how every project is presented today, what the most successful repositories and sites do, the
format proposed, a pilot on one project and its website page, and the order for the rest.

**Where it stands:** the owner reviewed the first pilot on 29 November 2026 and decided the open
points (below). Artifact Studio, its website page and the repository README are now in the final
format, with the final folder layout. Two independent reviewers then scored the old format 51 out of
100 and the new one 84: see [the review](#the-review-old-format-against-new). It found seven things
to fix first. The other fifteen projects are on [the to-do list](#to-do). The same day the owner asked for the
whole website to follow, with fewer words and more pictures: see
[the website, second round](#the-website-second-round). Then a structure sprint: four more AI reviewers scored the
website, the READMEs, the folder and the guides at 77.8, then 82.3 after fixes to the reference. The
proposal for the final structure waits for the owner's approval: [`PROPOSAL.md`](PROPOSAL.md) and
[the sprint review](sprint-review.html).

**Think of it as** a shop window. Today each project meets the visitor at the door with the whole
stockroom catalogue. A shop window shows one thing working, has one door to walk through, and has
staff inside who know where everything else is kept.

## The answer in one minute

**What visitors meet today**

- A project README has a median of 1,069 words. The READMEs of 21 successful one-product
  repositories have a median of 582.
- On the website, no tool page shows a picture of its result on the first screen of a phone. The
  first one is 1.6 to 3.7 screens down. The first screen is a mood photograph.
- The prompt, which is the product, sits 4.8 to 7.1 phone screens down on every tool page.
- One page speaks to four readers at once: someone curious, a business user, an engineer and an AI
  agent.

**What successful repositories and sites do**

- They put an action before the body text: 12 of 12 item pages.
- They show the result before the words: 7 of 12 item pages, and the strongest READMEs.
- They stay short and send detail one click away.
- When they split a page, they split by where the tool is used, never by job title: 4 of 12 item
  pages, and the top agent repositories give each coding agent its own install section.

**The format proposed**

1. **The README is a product page for people.** The result as a picture, one prompt, three guides, a
   short FAQ and one status paragraph. At most 450 words outside the prompt and the folded answers.
2. **Three guides replace the three levels.** A quick start anyone can follow, a business guide for
   a person in a chatbot, and an engineer guide for a person in a coding agent. Not every project
   has all three.
3. **The dense files stay for agents:** `AGENTS.md`, `SKILL.md` and the reference cards.
4. **The website page opens on the result,** then shows the same guides, read from the project
   folder so the two never drift.
5. **The checker enforces it,** so the format holds when the other fifteen projects move.

**The pilot, measured**

| | Before | After |
| --- | --- | --- |
| Artifact Studio README, words a visitor sees | 1,110 | 350 |
| Artifact Studio README, words before the first picture | 203 | 0: it opens on an animated title card |
| Artifact Studio README, words before the prompt | 274 | 141 |
| Repository README, words | 2,933 | 604 |
| Website, where the first result picture is (phone screens down) | 1.7 | 0.4, on the first screen |
| Website, where the prompt is (phone screens down) | 5.3 | 2.3 |
| Website, sections on the first tab | 11 | 6 |
| Website, weight of the pictures on the first screen | 1.9 MB | 52 KB, then 0.6 MB of video |

<p align="center"><img src="img/first-screen-phone.webp" width="640" alt="The first screen of the Artifact Studio page on a phone, before and after. Before: a photograph of a light bulb splashed with paint, the name, the promise, three lines of text and one button. After: the name, the promise, two buttons, then two phone screens side by side, the plain version without Artifact Studio and the designed lesson with it."></p>

## Decided by the owner, 29 November 2026

| Point | Decision | What it changed |
| --- | --- | --- |
| Guide names | Agreed: quick start, business guide, engineer guide, each labelled with where it is used | Nothing more to do |
| Folders | Review best practice and what a user expects, and do it properly once. Moving files is acceptable | The level folders are gone from the pilot. See [the folder layout](#the-folder-layout) |
| User numbers | Publish none. Treat the tools as in use | Status lines are one short sentence. No counts of runs, users or students on the pages changed here |
| The live website | Link to the GitHub Pages site. `bradley.academy` follows when the site is fully updated | Every link points at the live site |
| The README | It should have the impact of a product website | An animated title card, pictures for each outcome, and the same order as the website page |

## What to review

| Look at | Where |
| --- | --- |
| The new README | [`projects/artifact-studio/README.md`](../../../projects/artifact-studio/README.md) |
| The three guides | [`instant`](../../../projects/artifact-studio/guides/1-instant.md), [`business`](../../../projects/artifact-studio/guides/2-business.md), [`engineers`](../../../projects/artifact-studio/guides/3-engineers.md) |
| The website page | `cd projects/site-studio/base/examples/bradley-academy && npm install && npm run dev`, then open `/practical-ai/tools/artifact-studio/`. The pictures open; the links to published examples load only on the live site |
| The repository README | [`README.md`](../../../README.md) |
| The first screens, side by side | [phone](img/first-screen-phone.webp), [laptop](img/first-screen-laptop.webp) |
| The audits of the page: search, AI search, accessibility, design, copy | [`PAGE-AUDIT.md`](PAGE-AUDIT.md) |
| What other projects do | [`LANDSCAPE.md`](LANDSCAPE.md) |

## Evaluation of the format today

**Score: 54 out of 100.** The projects are honest and well illustrated. They lose the visitor
because the result and the first step arrive late, and one page serves four readers.

The scores are the author's judgement, set against the measurements below. The pilot column is
scored by the session that built it, so read it as a claim to test, not a result. It was tested the
same day: [the review](#the-review-old-format-against-new) has the scores of two independent
reviewers.

| Item | Weight | Today | Pilot | Why |
| --- | --- | --- | --- | --- |
| The result is seen before the words | 20 | 35 | 90 | Today no website page shows a result on its first screen, and a README has a median of 193 words before its first picture of the tool. The pilot shows two results on the first screen |
| Time to a first try | 15 | 55 | 80 | A copy button is on the first screen today, which is good. The prompt itself is 4.8 to 7.1 screens down, and a README has a median of 287 words before it, against 166 in successful repositories |
| Length and focus | 15 | 45 | 85 | 1,069 words against 582. Eight sections in a README and ten to twelve on a website tab. The repository README is 2,933 words |
| A path for each reader | 15 | 50 | 85 | The three levels sort by setup, from paste to save to connect. Nothing is written for the jobs a business user does, or as one page for an engineer |
| Pages for people and files for agents kept apart | 5 | 70 | 88 | Every project has an `AGENTS.md`, which is right. The README still carries test history, file maps and dated notes |
| Pictures that carry information | 10 | 70 | 88 | Strong on GitHub: every README has pictures, most have an animated how-it-works drawing, all have alt text. Weak on the website, where the top of each page is a mood photograph |
| Trust: status, evidence, limits | 5 | 85 | 85 | The best part of the repository. Every page says who has and has not tried the tool. It is long and said more than once |
| Search and AI search | 5 | 70 | 80 | Pages are pre-rendered, each with its own title and description. The title is the name alone. The repository has no topics and no website link on GitHub |
| Stands alone, in a familiar layout | 5 | 70 | 80 | Each folder works when copied alone. `level-2-files` tells a newcomer nothing |
| The next step, and related tools | 5 | 55 | 80 | Three projects name their set. The rest end at the status |
| **Weighted total** | **100** | **54** | **85** | |

**Areas for improvement, in order of effect**

1. Show the result on the first screen, on GitHub and on the website.
2. Cut each README to a product page and move the rest one click away.
3. Give each reader one guide of their own.
4. Do the same to the repository README and the tools page, which are the front door.

## What the measurements show

### Every project, before this plan

README numbers are from [`measure_readmes.py`](../../tools/measure_readmes.py). Website numbers were
measured in a headless browser at 390 by 844 pixels, with the site built from the commit before
this plan. "Screens down" is the distance from the top of the page in phone screens.

| Project | README words | Before a result picture | Before the prompt | Page length, screens | Result picture, screens down | Prompt, screens down |
| --- | --- | --- | --- | --- | --- | --- |
| Web Sections | 1,089 | 49 | 558 | 7.6 | 1.6 | 4.8 |
| Tone Studio | 1,085 | 48 | 435 | 9.1 | 1.8 | 6.3 |
| Artifact Studio | 1,440 | 203 | 274 | 7.8 | 1.7 | 5.3 |
| Site Studio | 677 | 210 | 269 | 8.5 | 3.4 | 5.8 |
| Website audit | 825 | 123 | 159 | 8.2 | 3.4 | 5.7 |
| Document to action brief | 1,239 | 51 | 187 | 8.8 | 3.7 | 6.4 |
| Meeting notes to actions | 688 | 197 | 281 | 8.7 | 3.6 | 6.2 |
| Write and edit in my voice | 673 | 189 | 275 | 8.6 | 3.5 | 6.1 |
| Weekly status update | 1,053 | 227 | 386 | 9.2 | 2.0 | 6.6 |
| Research brief | 928 | 209 | 320 | 9.5 | 1.8 | 6.9 |
| Decision support | 1,644 | 255 | 346 | 9.8 | 2.0 | 7.1 |
| Rubric reviewer | 1,154 | 216 | 402 | 9.4 | 2.0 | 6.8 |
| Learnings database | 927 | 48 | 293 | 8.7 | 3.7 | 6.1 |
| Practical AI guide | 789 | 138 | 187 | 8.0 | 3.3 | 5.6 |
| Rare Find | 1,935 | 59 | 525 | 8.5 | 3.6 | 6.0 |
| Agentic Process | 1,095 | 289 | 176 | 8.3 | 3.6 | 6.0 |
| **Median** | **1,069** | **193** | **287** | **8.65** | **3.35** | **6.15** |
| Successful one-product repositories, median of 21 | 582 | not comparable | 166 | | | |

The repository README is 2,933 words, with 27 pictures and a table of 13 rows and 4 columns.

### Why these numbers matter

- People often leave a page in 10 to 20 seconds unless its value is clear (Nielsen Norman Group,
  2011).
- People spend about 74% of their viewing time in the first two screens (Nielsen Norman Group, 2018,
  on desktop). On nine of the sixteen tool pages the first result picture is past the third screen.
- People read about 20% to 28% of the words on a page (Nielsen Norman Group, 2008).
- People look at pictures that carry information and ignore decorative ones (Nielsen Norman Group,
  2010). The top of every tool page is a decorative photograph.

The sources, with links, are in [`LANDSCAPE.md`](LANDSCAPE.md).

### Five things a visitor meets

1. **A mood photograph where the result should be.** The best pictures in the repository, the
   before and after captures, are behind a tab.
2. **A button that copies a prompt the visitor has not seen,** with no picture of what it makes.
3. **Four readers on one page.** The pitch, the lesson, the setup for engineers, the test history
   and the file map share one scroll.
4. **Levels that describe setup, not the reader.** "Paste, save, connect" says how deep to install
   it. It does not say "this page is for you".
5. **The owner's notes in the visitor's way.** Dated status history, "a one-line version (not yet
   tested)" and file layouts belong in the evidence page or the agent file.

## What successful repositories and sites do

Counted on 29 November 2026. The full tables are in [`LANDSCAPE.md`](LANDSCAPE.md).

| Convention | How common | What it means here |
| --- | --- | --- |
| An action before the body text | 12 of 12 item pages | The copy button stays on the first screen |
| The result before the words | 7 of 12 item pages; 29 of 36 READMEs show a picture in their first 100 words | The hero is the result, as a picture that moves |
| A way to try it before installing | slidev, Excalidraw, AOS, n8n and prompts.chat link a live demo first | "See the live demo" is the first button |
| Short, with detail one click away | 10 of 21 one-product READMEs are 500 words or fewer | A limit of 450 words a visitor sees |
| A path for each way of using it | 4 of 12 item pages; browser-use, Anthropic's skills, Spec Kit and Remotion in their READMEs | Guides named for the place: a chatbot, a coding agent |
| A split by audience | 0 of 12 item pages | Name the place in every guide's label, not only the job title |
| A line that sends agents to their own file | browser-use; the agents.md convention | One line in the README, then `AGENTS.md` |
| An FAQ | 3 of 36 READMEs, 2 of 12 item pages | Keep it, folded and short. It answers cost and privacy. It is not what keeps a visitor |
| A usage number | 7 of 12 item pages | The owner decided: publish none at this stage |

**One finding goes against the brief.** The request was for levels by audience: business users and
agentic engineers. No successful page splits that way. They split by where the tool is used. The two
line up in practice, because a business user works in a chatbot and an engineer in a coding agent.
So the guides keep the owner's three levels and name the place as well: "A business user, in a
chatbot" and "An agentic engineer, in a coding agent".

**On search and AI search.** Google says no special file or markup is needed to appear in its AI
answers, that it ignores `llms.txt`, and that FAQ rich results stopped on 7 May 2026. One study
found that specific numbers, quotations and citations made a page more visible in a generative
engine, and that keyword stuffing did not. So the work is plain: a clear title and first sentence,
pre-rendered text, real numbers with their source, and GitHub's own fields. No FAQ markup.

## The proposed format

### The README: a product page for people

In this order. Budgets are checked by `check_project.py` for any project with a `guides/` folder.

| Part | What it holds | Limit |
| --- | --- | --- |
| 1. The title card | An animated picture across the page: the name, the promise, and the result arriving. It links to the live page | Before the first heading |
| 2. Name and promise | The name, one line of promise, one line of what goes in and what comes out, as real text | |
| 3. Two buttons | "See the live demo", then "Try it with one prompt" | |
| 4. See the difference | Captures of the real result, beside the plain version where there is one | |
| 5. What you get | Three outcomes, with a picture for each | Three bullets |
| 6. How it works | The animated how-it-works drawing | |
| 7. Try it now | The one tested prompt, and one line on what comes back | The prompt is repeated word for word in the quick start |
| 8. Get started: pick your guide | A table of up to three guides: who you are, where you work, what you will do | |
| 9. Works well with | Two or three other projects, by need | |
| 10. Questions | Cost, privacy, which chatbots, what it does not do | Folded |
| 11. Status | One or two sentences, and a link to what was checked. No counts | |
| 12. For agents, and who made it | One line each, with the install line for a coding agent | |
| **Whole page** | | **At most 450 words outside the prompt and the folded answers** |

The animated how-it-works drawing stays. It is the best explanation each project has. Each one
plays once when it comes on screen and ends on a complete picture. A reader who asks for less
motion sees the complete picture at once.

What leaves the README: the test history (to `quality-results/`), the file map (to `AGENTS.md`),
long worked examples and galleries (to the guides), setup steps (to the guides), and anything
untested.

### The guides: one for each reader

The three levels become three guides in a `guides/` folder. A level used to say how deep the setup
went. A guide says who it is for.

| Guide | For | Where they work | It holds | Was |
| --- | --- | --- | --- | --- |
| `1-instant.md` (was `1-quick-start.md` until 30 November 2026) | Everyone | The chat already open | One message on something the person already has: an immediate result, no setup | Level 1 |
| `2-business.md` | A business user | Claude, ChatGPT, Gemini and the like | The jobs a person does with it, each with a picture, the request to paste and a worked example. The last job is "make it your standard" | Level 2, plus the gallery |
| `3-engineers.md` | An agentic engineer | Claude Code, Codex, plugins, MCP | Install the skill, connect the server, the output contract, where the evidence is | Level 3, plus the skill |

Rules for a guide:

- **Plain Markdown.** The website reads it, so no HTML.
- **Every prompt has a recorded run behind it,** or says it is untested. The pilot's business guide
  uses the request lines of the recorded worked examples.
- **A guide exists only where there is something to say.** Most projects get a quick start and a
  business guide. A project gets an engineer guide when it has code, a skill for a coding agent or a
  connection.
- **A project may add jobs for different readers inside one guide.** Tone Studio's business guide
  would have one job for each reader: investor, board, customer.

### The files for agents

Unchanged in role, and now the only home for dense detail: `AGENTS.md` (the path, the output
contract, the rules, the file map, when to hand off to another project), `SKILL.md` and its
reference cards. The README sends agents there in one line. The pilot's `AGENTS.md` gained a
hand-off table and a note on how to change the README and the guides.

### The website page

| Part | What it shows |
| --- | --- |
| The first screen | The name, the promise, "Copy the prompt", and the result: the same content without the tool and with it, as two captures that play by themselves and can be paused. A switch changes the designed version |
| Overview tab | Six short sections: what you get, with a picture for each outcome; how it works; try it now; pick your guide; works well with; questions. Then the status |
| One tab for each guide | The guide from the project's `guides/` folder, drawn in the site's own look. Prompts and commands have a copy button |
| Examples tab | Pictures that open the live pages |

The site reads the guides when it builds. A guide is written once, in the project folder, and shows
in both places. A link to a guide, such as `/tools/artifact-studio/#business`, opens at that guide.

### The folder layout

Decided once, from the standards the tools themselves follow. A project sorts its files by what
they are, and the guides say who each is for.

```
a-project/
  README.md             the product page, for people
  AGENTS.md             the dense file, for agents
  CLAUDE.md, LICENSE
  guides/               1-instant.md, 2-business.md, 3-engineers.md (one per level), and any extra guide for one reader
  base/                 the one file a chatbot reads from a link, and the worked examples
  skills/<name>/        the skill, in the Agent Skills layout: SKILL.md, references/, assets/, evals/
  templates/            files a person copies and fills in
  mcp/                  an MCP server, where there is one
  quality-results/      the evidence
  _build/               what it is built from, and its pictures
.claude-plugin/marketplace.json   at the repository root: one entry for each skill
```

| Rule | Why | Source |
| --- | --- | --- |
| A skill lives in a folder with its own name | "Must match the parent directory name" is in the specification. A skill at `base/SKILL.md` breaks it | [Agent Skills specification](https://agentskills.io/specification) |
| Skills sit under `skills/` | It is where a Claude Code plugin keeps them and the first place the open installer looks | [Claude Code plugin reference](https://code.claude.com/docs/en/plugins-reference), [skills installer](https://github.com/vercel-labs/skills/blob/main/docs/creating-skills.md) |
| The repository has a marketplace file | It lets each project stay a folder of its own and still be found: both installers read it. The entry points at the skill folder, so an install copies 216 KB, not the 22 MB project | [Claude Code marketplaces](https://code.claude.com/docs/en/plugin-marketplaces) |
| `level-2-files/` and `level-3-files/` go | A level used to mean how deep the setup went. The guides now carry "who is this for", and a skill is used by two kinds of reader, so it cannot sit under one of them | The review in this plan |
| `base/` stays, and never moves | Every prompt in use links to a file inside it, and the published examples live under it. An address on `raw.githubusercontent.com` cannot be redirected | This repository's own prompts |
| Where a skill is one file, `base/SKILL.md` and `skills/<name>/SKILL.md` are the same file at two addresses | Old prompts keep working, and installers find the skill. The checker fails if the two differ | `check_project.py` |

**Tested on 29 November 2026.** `claude plugin validate` passed on the marketplace file. From a
local copy of the repository, in a throwaway configuration, Claude Code 2.1.332 added the
marketplace, installed `artifact-studio` and loaded its skill. The open `skills` installer was not
run: this session was not allowed to run it. Its documentation says it reads the same marketplace
file.

### The repository front page and the tools page

- **The repository README: done.** From 2,933 words to 604. An animated title card, the starter
  prompt, the sixteen tiles in the website's three groups, the animated drawing kept under "How it
  works", three ways to use a tool, and five folded questions.
- **The tools page on the website: to do.** Each card should gain a small picture of its result.

## The pilot: Artifact Studio

Chosen because it is the first tool people open, it has the strongest pictures, and it is the
hardest case: all three guides apply, and it has generated files.

| Changed | What |
| --- | --- |
| [`README.md`](../../../projects/artifact-studio/README.md) | Rewritten as a product page. The try-it prompt is unchanged, so its test runs still stand |
| [`guides/`](../../../projects/artifact-studio/guides/) | Three guides and the lesson plan. The business guide has six jobs, each with the request that made its worked example |
| The folders | `level-2-files/artifact-studio/` is now `skills/artifact-studio/`, `level-2-files/preferences.md` is `templates/preferences.md`, and `level-3-files/mcp/` is `mcp/`. The build, the server and every link follow. `base/` did not move |
| [`.claude-plugin/marketplace.json`](../../../.claude-plugin/marketplace.json) | New. Lists the skill, so it installs with two commands in Claude Code |
| [`AGENTS.md`](../../../projects/artifact-studio/AGENTS.md) | A hand-off table to four other projects, the folder map, and how to change the README |
| `_build/img/` | An animated title card, an animated how-it-works drawing, an icon, two buttons, a share card, two stills of worked examples, and a light video with a still for each of four captures |
| The generated pages | The "How to use" tab of the components page speaks of three ways in, not three levels. Rebuilt from source |
| The website | A simpler page for any tool marked for it: a demo on the first screen that can be paused, pictures for each outcome, the guides read from the project folder, structured data and a share card. The other fifteen pages are untouched but for structured data |
| [`check_project.py`](../../tools/check_project.py) | Checks the short README, the skill folders, the marketplace entry, and that no level folder sits beside `guides/` |
| [`measure_readmes.py`](../../tools/measure_readmes.py) | New. The numbers in this plan |

**Checked:** every link, the layout of all sixteen projects, Artifact Studio's own build and its
server check in the new folders, and the site's type check and build. In a headless browser at
phone and laptop width: an automated accessibility scan of every tab, no sideways scrolling down to
320 pixels, no script errors, the keyboard order, the pause button, the switch, the copy button,
links to a guide and inside one, arriving at a guide's address, every tab readable with scripts off,
and nothing moving for a reader who asks for less motion. Three older tool pages still open their
tabs. The plugin installed and loaded in Claude Code. The findings are in
[`PAGE-AUDIT.md`](PAGE-AUDIT.md).

**Not checked:** see the last section.

## The review: old format against new

**Score: 84 out of 100 for the new format. The old format scored 51.** Two independent reviewers,
29 November 2026. The report with the pictures and charts is [`review.html`](review.html), one
self-contained page. GitHub shows a page as code, so download it and open it in a browser.

**Think of it as** a second marker on an exam. The session that built the format marked it first.
Two fresh readers then marked both versions without seeing that mark.

**How it was done**

- The old format is commit `6ff99fa`. The new format is commit `555b07e`. The old website was
  rebuilt from the old commit, and both were captured by one script at the same sizes.
- The rubric is the ten lines of [the evaluation above](#evaluation-of-the-format-today), with
  anchors for full, half and low marks. It was written before either version was scored.
- The two reviewers were fresh AI agents. One read as a busy operations manager who has never used
  GitHub. One read as a senior agentic engineer. Each got both versions labelled A and B, the rubric
  and the measurements. Neither was told which version was newer or what the builder thought.
- Each followed the evidence rules of [Rubric reviewer](../../../projects/rubric-reviewer/README.md):
  every score needs evidence quoted from the work.
- The headline score is the mean of the two reviewers. The builder's scores are shown beside them
  and left out of the mean, because the builder made the new format.

| Line | Weight | Business, old | Engineer, old | Builder, old | Business, new | Engineer, new | Builder, new |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1. The result is seen before the words | 20 | 38 | 40 | 35 | 88 | 88 | 88 |
| 2. Time to a first try | 15 | 62 | 58 | 55 | 85 | 78 | 82 |
| 3. Length and focus | 15 | 42 | 35 | 45 | 85 | 85 | 85 |
| 4. A path for each reader | 15 | 50 | 48 | 50 | 92 | 88 | 88 |
| 5. Pages for people and files for agents kept apart | 5 | 55 | 60 | 70 | 92 | 90 | 90 |
| 6. Pictures that carry information | 10 | 62 | 66 | 70 | 84 | 86 | 88 |
| 7. Trust: status, evidence, limits | 5 | 80 | 80 | 85 | 55 | 60 | 72 |
| 8. Search and AI search | 5 | 48 | 48 | 70 | 74 | 72 | 88 |
| 9. Stands alone, in a familiar layout | 5 | 50 | 50 | 70 | 84 | 80 | 90 |
| 10. The next step, and related tools | 5 | 58 | 55 | 55 | 86 | 85 | 85 |
| **Weighted total** | **100** | **51** | **50** | **54** | **85** | **83** | **86** |

Before rounding, the reviewers' totals are 51.45 and 50.4 for the old format, and 84.85 and 83.2
for the new. Their means are 50.9 and 84.0.

**Key summary**

- **The result now shows before the words.** Both reviewers scored that line 88, up from 38 and 40.
  It is the heaviest line. On the README, 203 words came before the first picture of a result. Now
  none do.
- **Nine of the ten lines rose.** The four heaviest lines, worth 65 points, rose by 49, 21.5, 46.5
  and 41 points.
- **Trust fell, from 80 to 57.5.** It is the one line where the old format is better. "In use.
  Tested in Claude so far." replaced dated facts, the Claude-only limit moved away from the prompt,
  and on a phone the status left the first screen. Both reviewers read it as a stronger claim with
  less behind it.
- **The builder's bias shows in one place.** The builder gave the new trust line 72, where the
  reviewers gave 55 and 60.

**Areas for improvement** are the first block of [the to-do list](#to-do).

**What the reviewers got wrong, checked against the files:** the two generated pages they could not
see in the folder list do exist, and so does version 2 of the MCP package.

**What the review does not show**

- **Whether people stay.** No person has scored the new format. The feedback that started this plan
  came from people.
- **Motion and speed.** The reviewers saw still pictures, not the videos or the animated cards.
- **Search.** There is no data on search results, AI answers or how many visitors leave.
- **The other fifteen projects.** Some have no visual result to put on a first screen.
- **A neutral rubric.** The builder wrote it, before scoring, after designing the new format. The
  reviewers were not told which version was newer, but dates inside the files could give it away.

## The website, second round

Asked for by the owner on 29 November 2026: more pictures and fewer words; each tool page explains the
value, shows the output, names the tools it works best with, then offers two actions; Research
showcases the work for a business reader; questions are written for AI search; and each README reads
like its page.

**Think of it as** a shop with one window per product: the product working in the window, a card
saying why it matters, and two doors, one for you and one for your agent.

| What changed | How |
| --- | --- |
| Every tool page, all sixteen | One short layout: the output on the first screen, what it is in 40 to 60 words, why it matters with the gain of each part, how it works, works best with, then **Use this prompt to get started** and **The details, for you and your agents**. Questions last. The longer layout is gone |
| The output, on the first screen | Each tool shows its own captures: before and after, phone captures side by side, or a reply in a window. Seven more captures became light videos with a pause button |
| The tools page | A picture of what each tool makes on every card, and six of them beside the promise. [`make_cards.py`](../../tools/make_cards.py) makes them |
| Home | Three doors: AI research, agentic architecture, and the tools as proof. The research in two or three lines for each body of work |
| Research | The work in brief, what it shows, the background, and a way to ask about the closed research. The walk-through of the notation is gone, with its fonts |
| Questions for AI search | Each README's `## Questions` section, as plain headings with the answer first; the website reads it and adds FAQPage structured data. Home, Research and the tools page have their own |
| The READMEs, all sixteen and the root | A direct answer near the top, "Works best with" and "For your agents" sections, and the questions late, with no fold-outs |

**Measured,** words a visitor meets on a phone, main content, before and after this round, by the same script:

| Page | Before | After | Budget set by the owner |
| --- | --- | --- | --- |
| Home | 1,090 | 422 | 300 to 600 |
| Research | 1,474 | 351 | 300 to 600 |
| The tools page | 1,645 | 521 | 300 to 600 |
| A tool page, range of sixteen | 355 to 891 | 448 to 551 | 400 to 800 |
| All twenty pages together | 16,247 | 9,749 | |

The questions fold on the website, so a tool page's HTML holds more than a visitor first sees: about
1,600 words on Meeting notes to actions, for search engines and AI assistants.

**Checked:** in headless Chrome at 390 and 1,280 pixels, an automated accessibility scan of every page
and every tab with no violations; no sideways scrolling down to 320 pixels; every button, tab and
listed link at least 44 pixels tall; captures paused for a reader who asks for less motion, and one
button pausing them otherwise. **Not checked:** a real phone, Safari or Firefox; any person's reading
of the new pages; how search engines or AI assistants use the questions.

## Every project: what it would open with, and its guides

Proposals from each project's own pictures and files, to confirm when each is moved. "Engineers"
is listed only where the project has code, a skill for a coding agent or a connection today.

| Project | The demo it could open with | Quick start | Business | Engineers |
| --- | --- | --- | --- | --- |
| Web Sections | The section library and a sample site, side by side | Yes | Yes: sections for a site, post sizes, your own section set | Not yet: nothing built |
| Tone Studio | The same facts in seven tones, with a switch | Yes | Yes: one job for each reader, and a brand tone file | Not yet: nothing built |
| Artifact Studio | Done: without it and with it | Done | Done | Done |
| Site Studio | The Bradley Academy site itself | Yes: share a page as a link | Yes: GitHub Pages, your own domain | Yes: the React site, other hosts, a database |
| Website audit | The worked scorecard, 71 out of 100 | Yes | Yes: audit your own site | Yes: the checker script |
| Document to action brief | A notice beside its brief, with the quotes marked | Yes | Yes: contract, tender, policy, bill, and house rules | Not yet: planned only |
| Meeting notes to actions | A transcript beside its actions, with the unowned item flagged | Yes | Yes: transcript or notes, and names from house rules | Not yet |
| Write and edit in my voice | A draft beside the same draft in the writer's voice | Yes | Yes: the voice guide, saved | Not yet |
| Weekly status update | Rough notes beside the two-minute update | Yes | Yes: one Project for each piece of work | Not yet |
| Research brief | A claim beside the page that contradicts it | Yes | Yes: compare options, check a report | Not yet |
| Decision support | The one-page brief | Yes | Yes: a brief for an executive | Yes: a decision record, seven step skills, the link checker |
| Rubric reviewer | A draft beside its score and top fix | Yes | Yes: for managers and teachers, with rubric templates | Yes: scoring AI output in a fresh sub-agent |
| Learnings database | "Log that", then the rule coming back before the next job | Yes | Yes: a Project, and the weekly review | Yes: the Claude plugin, the idea file, the Supabase schema |
| Practical AI guide | A question, and the answer with its file named | Yes | Yes: ask about any tool | Yes: the index and GitMCP |
| Rare Find | The game itself, playable on the page | "Play" is the quick start | No | How it was made |
| Agentic Process | The two briefs from the pilot, side by side: 93 and 73 out of 100 | Yes | Yes: set up a job you repeat | Yes: the builder skill and the template |

## To do

**First, from [the review](#the-review-old-format-against-new), on the pilot**

Fix these on Artifact Studio before the next project is moved, so no project copies them.

- [ ] **Say what was tested, beside the prompt.** Keep "In use" and publish no user numbers. Add one
      line next to the prompt: tested in Claude, not yet in ChatGPT or Gemini, with a link to what
      was checked. Put the source back on the repository README's status. The owner approves the
      wording.
- [ ] **Put one plain sentence back on the phone's first screen** of the website page, with the word
      Free. The page hides both on a small screen today.
- [ ] **Give engineers an install block near the top of the README.** The two plugin commands sit
      inside a sentence in the last section.
- [ ] **Show the range under "What you get".** Use pictures that read at README size, and picture
      the deck the promise names.
- [ ] **Make the MCP setup standard:** the one-line command for Claude Code, the settings for Codex,
      and a requirements file with a pinned version. Test each before it is written down. Say
      plainly that the plugin installs the skill and not the server.
- [ ] **Cut the repeated promise at the top of the README.** The title card already says it. Keep
      the heading for search. The owner decides.
- [ ] **Restore two small helps and soften two claims.** Put "Chatbot cannot open links?" back under
      the README prompt, and link a demo made with no photo. Change "Nothing is invented" to say the
      tool is told to invent nothing. Make the one-minute and five-minute lines say what each
      measures.
- [x] **The lesson plan's address.** Moved back to `base/TEACH-IN-30-MINUTES.md` on 29 November 2026:
      `base/` never moves, and its address was public on `main`. The business guide links to it.
- [x] **Three errors in the engineer guide,** fixed on 29 November 2026: each command says which
      folder it runs from, the plugin route no longer asks for a clone, and the plugin check carries
      its date and says no person has installed it yet.

One project to a pull request, as the first build taught. Each is smaller than the pilot, because
none of the others has a generated library.

**For each of the fifteen projects**

- [ ] Write `_build/site.json` with the three levels (`projects/agentic-process/base/LEVELS.md`), then `guides/1-instant.md`, `2-business.md` and `3-engineers.md` for the levels that apply.
      Every prompt has a recorded run behind it, or says it has none.
- [ ] Move the skill to `skills/<name>/`. Where the skill is `base/SKILL.md`, keep that file as the
      same skill at its old address.
- [ ] Move the files a person fills in to `templates/`, and a server to `mcp/`. Delete
      `level-2-files/` and `level-3-files/`.
- [ ] Add the skill to `.claude-plugin/marketplace.json`.
- [ ] Rewrite the README to the format above: a title card, the result, one prompt, the guides, a
      short status with no counts.
- [ ] Mark the tool for the simpler website page, with a demo, a title and a description of its
      own, and a share card.
- [ ] Make a video and a still for any animated capture the page uses.
- [ ] Run `check_project.py`, `check_links.py` and `measure_readmes.py`, and the page checks in
      [`PAGE-AUDIT.md`](PAGE-AUDIT.md).

**The order proposed**

| Step | What |
| --- | --- |
| 1 | Tone Studio and Web Sections, the other two of the design set |
| 2 | The three starting tools on the website: Meeting notes to actions, Write and edit in my voice, Document to action brief |
| 3 | Website audit, Site Studio, Learnings database, Practical AI guide, Research brief, Decision support. Agentic Process moved on 30 November 2026 |
| 4 | Rubric reviewer, Weekly status update, Gist publisher, then Rare Find, whose quick start is "Play" |

**Once, for the whole repository**

- [ ] A title-card maker: a small script that draws a project's animated title card from its name,
      promise and colour, so fifteen cards do not have to be drawn by hand.
- [x] The tools page on the website: a picture of the result on each card. Done in the second round.
- [x] Remove the longer page layout from the website and its unused fields. Done in the second round:
      every tool page uses the short layout. The project folders still move one at a time.
- [ ] Make the checker require the short README and the new folders everywhere, and drop the two
      level folders from what it allows.
- [x] Update the Agentic Process template and builder skill, so a new tool starts in this format.
      Done on 30 November 2026 (#39), when Agentic Process moved to the final layout itself.
- [x] Update `projects/README.md` and `docs/README.md`, which still described three tools and three
      levels. Done on 30 November 2026: `projects/README.md` lists all seventeen.
- [ ] Decide whether the MCP server should install with the plugin. Today the plugin installs the
      skill, and the server is set up by hand from the engineer guide.

**For the owner**

- [ ] On GitHub: set the repository's website link, add topics, and upload the share card as the
      social preview.
- [ ] Publish to `bradley.academy` when the site is ready, then check Search Console.
- [ ] The website's own pages, home and About, still show course and student numbers. They were not
      touched. Say if those should go too.

## Still open

1. **The demo's weight.** The four captures are videos now, about half the size in WebM. The stills
   show first. No further work is planned unless a real phone shows a problem.
2. **Listing on outside directories,** such as skills.sh or the Claude plugin directory. Not now.
   The marketplace file is the first step either would need.
3. **The site's review skills.** The React review skills named in the site's `CLAUDE.md` are not
   installed in this workspace. Add them, or take them out of the file.

## What was not checked

- **No person has read the new pages.** Two AI reviewers have. That the pages keep a visitor longer
  is still a claim. The site's
  analytics are off unless the owner turns them on, so there is no bounce rate to compare. A fair
  test: show five people the first screen for ten seconds and ask what the tool does and what they
  would click.
- **The READMEs were not opened on github.com in a browser.** GitHub's own rendering of each was
  fetched after the push and drawn with GitHub's stylesheet.
- **Nothing was tried in ChatGPT or Gemini,** and no prompt was run in any chatbot for this plan.
  The prompts are the ones already tested.
- **The skill was installed in Claude Code, not used there.** The plugin loaded; no page was made
  with it in this session.
- **The plugin installs from a local copy.** Installing from `bar181/practical-ai` on GitHub works
  only once this change is on the main branch.
- **The open `skills` installer was not run.** The session was not allowed to.
- **The website was checked in headless Chrome only.** Not on a real phone, in Safari or Firefox, or
  with a screen reader. Video in WebM plays in current browsers; MP4 is the fallback.
- **The "See the live demo" button** points at the live site. Its `#demo` target exists only after
  this change is merged and published.
- **The fifteen proposals in the table above** come from each project's file list and summary, not
  from a full read of each README.
