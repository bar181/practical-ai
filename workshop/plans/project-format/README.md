# Plan: one simple page for each project, with a guide for each reader

Written on 29 November 2026 at the owner's request, by an AI coding session. It covers a review of
how every project is presented today, what the most successful repositories and sites do, the
format proposed, a pilot on one project and its website page, and the order for the rest.

**Where it stands:** the pilot is built on Artifact Studio and waits for the owner's review. No
other project has been changed. No person has read the new pages yet.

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

| Artifact Studio | Before | After |
| --- | --- | --- |
| README, words a visitor sees | 1,110 | 439 |
| README, words before the first picture of a result | 203 | 42 |
| README, words before the prompt | 274 | 148 |
| Website, where the first result picture is (phone screens down) | 1.7 | 0.4, on the first screen |
| Website, where the prompt text is (phone screens down) | 5.3 | 2.0 |
| Website, sections on the first tab | 11 | 5 |

<p align="center"><img src="img/first-screen-phone.webp" width="640" alt="The first screen of the Artifact Studio page on a phone, before and after. Before: a photograph of a light bulb splashed with paint, the name, the promise, three lines of text and one button. After: the name, the promise, two buttons, then two phone screens side by side, the plain version without Artifact Studio and the designed lesson with it."></p>

## What to review

| Look at | Where |
| --- | --- |
| The new README | [`projects/artifact-studio/README.md`](../../../projects/artifact-studio/README.md) |
| The three guides | [`quick start`](../../../projects/artifact-studio/guides/1-quick-start.md), [`business`](../../../projects/artifact-studio/guides/2-business.md), [`engineers`](../../../projects/artifact-studio/guides/3-engineers.md) |
| The website page | `cd projects/site-studio/base/examples/bradley-academy && npm install && npm run dev`, then open `/practical-ai/tools/artifact-studio/`. The pictures open; the links to published examples load only on the live site |
| The first screens, side by side | [phone](img/first-screen-phone.webp), [laptop](img/first-screen-laptop.webp) |
| What other projects do | [`LANDSCAPE.md`](LANDSCAPE.md) |

## Evaluation of the format today

**Score: 54 out of 100.** The projects are honest and well illustrated. They lose the visitor
because the result and the first step arrive late, and one page serves four readers.

The scores are the author's judgement, set against the measurements below. The pilot column is
scored by the session that built it, so read it as a claim to test, not a result.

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
| A usage number | 7 of 12 item pages | The repository records none. Do not invent one. See the decisions below |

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
| 1. Name and promise | The icon, the name, one line of promise, one line of what goes in and what comes out | |
| 2. Two buttons | "See the live demo", then "Try it with one prompt" | |
| 3. The result | The strongest picture of what you get, moving if it can. For most projects this is the animated how-it-works drawing or a capture of the result | Before the first heading |
| 4. What you get | Three outcomes | Three bullets |
| 5. Try it now | The one tested prompt, and one line on what comes back | The prompt is repeated word for word in the quick start |
| 6. Get started: pick your guide | A table of up to three guides: who you are, where you work, what you will do | |
| 7. Works well with | Two or three other projects, by need | |
| 8. Questions | Cost, privacy, which chatbots, what it does not do | Folded |
| 9. Status | One paragraph: who has and has not tried it, and a link to the evidence | |
| 10. For agents, and who made it | One line each | |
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
| `1-quick-start.md` | Anyone | Any chatbot | See the result, paste one prompt, check it, fix what goes wrong. A demo with no skill needed | Level 1 |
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
| The first screen | The name, the promise, "Copy the prompt", and the result: the same content without the tool and with it, as two captures that play by themselves. A switch changes the designed version |
| Overview tab | Five short sections: what you get, try it now, pick your guide, works well with, questions. Then the status |
| One tab for each guide | The guide from the project's `guides/` folder, drawn in the site's own look. Prompts and commands have a copy button |
| Examples tab | Pictures that open the live pages |

The site reads the guides when it builds. A guide is written once, in the project folder, and shows
in both places. A link to a guide, such as `/tools/artifact-studio/#business`, opens at that guide.

### The folder layout

Keep what exists and add one folder.

```
a-project/
  README.md          the product page, for people
  AGENTS.md          the dense file, for agents
  CLAUDE.md, LICENSE
  base/              the tool and its examples. Unchanged: prompts in use link here
  guides/            new: 1-quick-start.md, 2-business.md, 3-engineers.md
  level-2-files/     the files a guide sets up
  level-3-files/     connections for agents
  quality-results/   the evidence
  _build/            what it is built from
```

`base/` must not move. Every try-it prompt links to a file inside it, and people have saved those
prompts. The two level folders keep their names for now, for the reason in the decisions below.

### The repository front page and the tools page

Not part of the pilot. Proposed for the step after it, because they are where a visitor starts.

- **The repository README:** from 2,933 words to about 400. The promise, the animated drawing, the
  grid of tiles, the starter prompt, three tools to start with, and a link to the website. The
  sixteen descriptions leave; each tile already opens its project.
- **The tools page on the website:** each card gains a small picture of its result.

## The pilot: Artifact Studio

Chosen because it is the first tool people open, it has the strongest pictures, and it is the
hardest case: all three guides apply, and it has generated files.

| Changed | What |
| --- | --- |
| [`README.md`](../../../projects/artifact-studio/README.md) | Rewritten to the format above. The try-it prompt is unchanged, so its test runs still stand |
| [`guides/`](../../../projects/artifact-studio/guides/) | Three new guides. The business guide has six jobs, each with the request that made its worked example |
| [`AGENTS.md`](../../../projects/artifact-studio/AGENTS.md) | A hand-off table to four other projects, the guides in the file map, and how to change the README |
| `level-2-files/README.md`, `level-3-files/README.md` | New titles and first lines that point to the guides. The steps are unchanged |
| `_build/img/` | An icon, two buttons, an animated how-it-works drawing, and two stills of worked examples |
| The website | A simpler page for any tool marked for it, a demo on the first screen, and guides read from the project folder. The other fifteen pages are untouched |
| [`check_project.py`](../../tools/check_project.py) | Checks the short README for a project with `guides/` |
| [`measure_readmes.py`](../../tools/measure_readmes.py) | New. The numbers in this plan |

**Checked:** every link, the layout of all sixteen projects, the site's type check and build. In a
headless browser at phone and laptop width: no sideways scrolling, no script errors, buttons and
tabs at least 44 pixels tall, the switch, the copy button, links to a guide, links inside a guide, arriving at a
guide's address, and every tab readable with scripts off. Three older tool pages still open their
tabs. The MCP check and the skill copy in the engineer guide were run again and worked.

**Not checked:** see the last section.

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

## Rollout

One project to a pull request, as the first build taught. Each is smaller than the pilot, because
none of the others has a generated library.

| Step | What | Done when |
| --- | --- | --- |
| 0 | The pilot: Artifact Studio and its page. **This change** | The owner has reviewed it and said what to change |
| 1 | Fix the format from the review. Then the front door: the repository README and the tools page | The repository README is under 450 words seen, and each card on the tools page shows a result |
| 2 | The other two of the design set: Tone Studio, Web Sections | Each passes the checker and shows a result on its first screen |
| 3 | The three starting tools on the website: Meeting notes to actions, Write and edit in my voice, Document to action brief | The same |
| 4 | The rest, with the two drafts and the game last: Website audit, Site Studio, Learnings database, Agentic Process, Practical AI guide, Research brief, Decision support, Rubric reviewer, Weekly status update, then Rare Find | The same |
| 5 | Remove the longer page from the website and its unused fields. Make the checker require the short README everywhere. Update the Agentic Process template and builder skill, so a new tool starts in this format | Every project passes one checker, and the builder makes this format |

**Done, for one project:** `check_project.py` and `check_links.py` pass; `measure_readmes.py` shows
at most 450 words seen and a result picture in the first 60 words; the website page shows a result
on the first phone screen; every prompt in a guide has a run behind it or says it has none; the
status says who has followed the new guides.

## Decisions for the owner

Each has a recommendation, given first.

1. **Guide names.** Recommended: "Quick start", "Business guide", "Engineer guide", each labelled
   with the place it is used. The other choice is to name them by place only: "In a chatbot", "In a
   coding agent". The evidence leans to place; the owner's audience knows itself by role.
2. **Folder names.** Recommended: keep `level-2-files/` and `level-3-files/`, and add `guides/`. A
   rename to something plainer would read better, but it breaks links people have saved, the Pages
   paths and the plugin path, and the first build recorded that changing the layout four times cost
   more than anything else. Decide again after the review if the names get in a reader's way.
3. **The FAQ.** Recommended: keep it, six questions at most, folded. It is rare on successful pages
   and earns no search feature now. It does answer cost and privacy, which a business reader asks.
4. **A usage number.** Seven of twelve successful pages show one. The repository records none, and
   says so. Recommended: do not show one until a real count exists. The courses' numbers are real
   and are already on the website.
5. **GitHub's own fields.** The repository has a description, no website link and no topics.
   Recommended, as an owner step: set the website link to the site, add topics, and add a social
   preview picture. GitHub search reads only the name, the description and the topics.
6. **The demo captures are heavy.** The three on the first screen are 0.7 to 1.2 megabytes each.
   Recommended: keep them for the review, then try them as short videos, which are lighter.
7. **Listing on outside directories,** such as skills.sh or the Claude plugin marketplace. Not now.
   Decide once the format is settled.

## What was not checked

- **No person has read the new README, the guides or the page.** That it keeps a visitor longer is
  a claim. The site's analytics are off unless the owner turns them on, so there is no bounce rate
  to compare. A fair test: show five people the first screen for ten seconds and ask what the tool
  does and what they would click.
- **The README was not seen on github.com in a browser.** GitHub's own rendering of it was fetched
  after the push and drawn with GitHub's stylesheet: seven pictures, six folded answers, both tables
  and the alignment all came through, and no picture was broken.
- **Nothing was tried in ChatGPT or Gemini.** No prompt was run in any chatbot for this plan; the
  prompts are the ones already tested.
- **The skill was not loaded into Claude Code** for the engineer guide. The copy command and the
  MCP check were run.
- **The website was checked in headless Chrome only,** at 390 and 1,440 pixels wide. Not on a real
  phone, in Safari or Firefox, or with a screen reader.
- **The "See the live demo" button** points at the live site. Its `#demo` target exists only after
  this change is merged and published.
- **The site's React review skills** named in its `CLAUDE.md` were not available in this session.
  The design skill was used.
- **The fifteen proposals in the table above** come from each project's file list and summary, not
  from a full read of each README.
