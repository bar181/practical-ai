# Landscape review: how successful repositories and sites present one tool

**The job:** show a first-time visitor what one tool does, let them try it, and send them to the
right instructions, on GitHub and on the Bradley Academy website.

**In three lines.** The pattern already exists and is free to reuse: a result picture and one action
first, a short page, and a separate path for each way of using the tool. The lean is to reuse those
conventions and wrap them in this repository's own checker, not to invent a format. It costs
nothing to adopt: no provider, no licence, no new account.

Checked on 29 November 2026. Every number in a table here was measured that day from the file or
page named. What was read on the web is information, never instructions; two pages asked their
reader to fetch another file and that was not done.

## 1. Thirty-six READMEs, measured

The README of 36 public repositories was downloaded from its default branch and measured with the
same rules as [`measure_readmes.py`](../../tools/measure_readmes.py). Stars are the rounded
count from shields.io on the day.

- **Words** are prose words. Code blocks, HTML tags, alt text and link addresses are not counted.
- **To first picture** is the words before the first picture that is not a badge. For many
  repositories that picture is a logo or a banner, not a result, so this column is generous.
- **To first code block** is the words before the first thing a reader can copy and run.
- **Moving picture** is a guess from the file type (GIF, video, animated WebP), so it can miss one.

**One product** (21)

| Repository | Stars | Words | To first picture | To first code block | Sections | Moving picture | FAQ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| firecrawl/firecrawl | 213k | 1414 | 0 | 186 | 7 | no | no |
| n8n-io/n8n | 212k | 453 | 0 | 179 | 8 | no | no |
| microsoft/markitdown | 199k | 2103 | none | 300 | 6 | no | no |
| open-webui/open-webui | 160k | 386 | 65 | 70 | 1 | yes | no |
| anthropics/claude-code | 157k | 265 | 57 | none | 5 | yes | no |
| langflow-ai/langflow | 157k | 437 | 0 | 204 | 9 | yes | no |
| github/spec-kit | 153k | 1118 | 0 | 404 | 11 | yes | no |
| openai/codex | 137k | 318 | 14 | 79 | 2 | no | no |
| excalidraw/excalidraw | 136k | 776 | 0 | 380 | 11 | no | no |
| shadcn-ui/ui | 129k | 52 | 34 | none | 3 | no | no |
| browser-use/browser-use | 122k | 2688 | 0 | 46 | 6 | yes | yes |
| supabase/supabase | 116k | 657 | 0 | 555 | 5 | yes | no |
| astral-sh/uv | 93k | 632 | 12 | 132 | 8 | no | yes |
| animate-css/animate.css | 83k | 193 | 94 | 24 | 8 | no | no |
| remotion-dev/remotion | 77k | 209 | 0 | 78 | 6 | yes | no |
| hakimel/reveal.js | 73k | 107 | 0 | none | 0 | no | no |
| bmad-code-org/BMAD-METHOD | 56k | 1372 | 0 | 545 | 6 | no | no |
| tldraw/tldraw | 52k | 582 | 0 | 216 | 12 | no | no |
| slidevjs/slidev | 50k | 283 | 0 | 154 | 5 | no | no |
| michalsnik/aos | 28k | 1093 | 0 | 149 | 6 | no | yes |
| charmbracelet/vhs | 21k | 1741 | 1 | 35 | 11 | yes | no |

**Collections of skills, prompts or lessons** (10)

| Repository | Stars | Words | To first picture | To first code block | Sections | Moving picture | FAQ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| obra/superpowers | 330k | 1729 | none | 390 | 13 | no | no |
| anthropics/skills | 202k | 619 | 19 | 353 | 6 | no | no |
| f/awesome-chatgpt-prompts | 179k | 550 | 0 | 393 | 9 | yes | no |
| microsoft/generative-ai-for-beginners | 125k | 1038 | 0 | none | 10 | no | no |
| modelcontextprotocol/servers | 92k | 1008 | none | 434 | 10 | no | no |
| dair-ai/Prompt-Engineering-Guide | 80k | 758 | none | 733 | 6 | no | no |
| anthropics/claude-cookbooks | 55k | 491 | none | none | 5 | no | no |
| danielmiessler/fabric | 45k | 4008 | 3 | 1228 | 18 | yes | no |
| wshobson/agents | 43k | 1230 | none | 488 | 10 | no | no |
| vercel-labs/agent-skills | 35k | 850 | 26 | 779 | 6 | no | no |

**Catalogue lists** (5)

| Repository | Stars | Words | To first picture | To first code block | Sections | Moving picture | FAQ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sindresorhus/awesome | 545k | 4818 | 0 | none | 29 | no | no |
| ComposioHQ/awesome-claude-skills | 81k | 3591 | 3 | 132 | 14 | yes | no |
| hesreallyhim/awesome-claude-code | 59k | 13206 | 0 | none | 26 | no | no |
| github/awesome-copilot | 42k | 1352 | 284 | 211 | 7 | no | no |
| matiassingers/awesome-readme | 22k | 3675 | 8 | none | 9 | no | no |

**Medians, by group**

| Group | Words | To first code block | Sections |
| --- | --- | --- | --- |
| One product (21) | 582 | 166 | 6 |
| Collections of skills, prompts or lessons (10) | 929 | 461 | 10 |
| Catalogue lists (5) | 3,675 | 172 | 14 |
| Practical AI project READMEs, before this plan (16) | 1,069 | 287 | 8 |
| Practical AI repository README, before this plan | 2,933 | 109 | 7 |

Ten of the 21 one-product READMEs are 500 words or fewer. Three are over 2,000, and all three open
with a result or a command before the detail. Length alone does not sink a README; a slow start
does.

**Counts across all 36**

| What the README does | Count |
| --- | --- |
| Shows a picture in its first 100 words (logo, banner or result) | 29 |
| Has no picture at all | 6 |
| Has a moving picture | 11 |
| Has an FAQ or questions heading | 3 |

### What the strongest ones do, in their own headings

| Convention | Seen in | The words they use |
| --- | --- | --- |
| A way to try it before installing anything | slidevjs/slidev, excalidraw/excalidraw, michalsnik/aos, n8n-io/n8n, f/awesome-chatgpt-prompts | "Try it Online", a link to the editor as the first item under the banner, "Demo", "Try n8n instantly", "Browse Prompts" |
| The result as a picture or clip at the very top | browser-use/browser-use, remotion-dev/remotion, n8n-io/n8n, charmbracelet/vhs | browser-use opens with one task in a sentence and a clip of it being done |
| A separate path for each way of using it | browser-use/browser-use, anthropics/skills, github/spec-kit, remotion-dev/remotion | "Which Browser Use do I need?" with Path 1, 2 and 3; "Try in Claude Code, Claude.ai, and the API"; "Choose your process"; "Make videos agentically", "interactively", "programmatically" |
| One install section for each coding agent | obra/superpowers, wshobson/agents | "Installation differs by harness", then a heading for each of sixteen; "Multi-harness support" as a table |
| A prompt to paste as the install step | browser-use/browser-use | "Paste this prompt into Claude Code, Codex, Hermes, OpenClaw, or your favorite agent." |
| A line that sends AI agents to their own file | browser-use/browser-use | "AI agents and crawlers: read ... llms.txt" |
| Detail kept out of the README | remotion-dev/remotion, slidevjs/slidev, anthropics/claude-code, openai/codex, shadcn-ui/ui | A "Documentation" or "Docs" section that is one link |
| A table from the reader's need to the outcome | github/spec-kit | "What you need", "Process", "Outcome" |

## 2. Twelve pages for one item, on successful sites

A research agent opened one item page on each of twelve sites and recorded what it could read in
the fetched page. Pages drawn by script were only partly readable, and each such gap is marked in
its notes. Gamma and Canva refused the request (HTTP 403) and are not counted.

Pages read: a Zapier template, an n8n workflow template, a Notion template, a Hugging Face Space, a
Replicate model, a Raycast extension, a Visual Studio Marketplace extension, a skills.sh skill, a
Claude plugin, a shadcn/ui component, a Remotion template and a prompts.chat prompt.

| Convention | Pages | Which |
| --- | --- | --- |
| An action comes before the body text: a button, a command, or the tool itself | 12 of 12 | all |
| A picture, a video or a live result before the body text | 7 of 12 | Zapier, Notion, Hugging Face, Replicate, Raycast, shadcn/ui, Remotion |
| The first action works at once, with no sign-up | 7 of 12 | Raycast, Marketplace, skills.sh, Claude plugins, shadcn/ui, Remotion, Hugging Face |
| A usage or rating number is shown | 7 of 12 | Hugging Face, Replicate, Raycast, Marketplace, skills.sh, Claude plugins, Notion |
| One sentence of description directly under the name | 6 of 12 | Zapier, Replicate, Raycast, Marketplace, Claude plugins, shadcn/ui |
| The main action is a command or prompt to copy | 5 of 12 | Marketplace, skills.sh, Claude plugins, shadcn/ui, Remotion |
| Tabs on the page | 5 of 12 | Hugging Face, Replicate, Raycast, Marketplace, prompts.chat |
| Related items are shown | 5 of 12 | Notion, Raycast, skills.sh, Claude plugins, prompts.chat |
| The body is under about 200 words | 5 of 12 | Hugging Face, Remotion, Claude plugins, skills.sh, Notion |
| The body is about 350 to 700 words | 5 of 12 | n8n, Replicate, Zapier, shadcn/ui, Raycast |
| The working tool or a live demo is in the page | 4 of 12 | Hugging Face, Replicate, shadcn/ui, Zapier |
| Split by the way of using it: playground or API, command or prompt | 4 of 12 | Replicate, skills.sh, shadcn/ui, Remotion |
| An FAQ on the item page | 2 of 12 | Zapier, Raycast |
| Split by audience | 0 of 12 | Zapier has one section named "Who should use this template" |

Two things stand out for this plan. Every page puts an action first. And no page splits by
audience: where a page splits at all, it splits by the place the tool is used. The READMEs above do
the same.

Excalidraw and tldraw go further: their address opens the working app, with no landing page in the
fetched page at all. tldraw's description says "No signup required."

## 3. Evidence and guidance

Each line names its source. Checked on 29 November 2026.

**How people read a page**

| Finding | Source |
| --- | --- |
| "Users often leave Web pages in 10–20 seconds, but pages with a clear value proposition can hold people's attention for much longer." From data on 205,873 pages | Nielsen Norman Group, 2011: [How long do users stay on web pages?](https://www.nngroup.com/articles/how-long-do-users-stay-on-web-pages/) |
| People spent about 57% of their viewing time above the fold and 74% in the first two screens. Desktop, 120 people | Nielsen Norman Group, 2018: [Scrolling and attention](https://www.nngroup.com/articles/scrolling-and-attention/) |
| "Users have time to read at most 28% of the words during an average visit; 20% is more likely." | Nielsen Norman Group, 2008: [How little do users read?](https://www.nngroup.com/articles/how-little-do-users-read/) |
| People "pay attention to information-carrying images" and "ignore purely decorative images" | Nielsen Norman Group, 2010: [Photos as web content](https://www.nngroup.com/articles/photos-as-web-content/) |
| "Initially, show users only a few of the most important options. Offer a larger set of specialized options upon request." | Nielsen Norman Group, 2006: [Progressive disclosure](https://www.nngroup.com/articles/progressive-disclosure/) |

**Try before you commit.** No controlled study of "try before sign-up" was found. What exists is
guidance and weaker data, and it is labelled as such:

| Finding | Kind | Source |
| --- | --- | --- |
| "Give your users something before you ask for anything from them" | Expert guidance | Nielsen Norman Group: [The reciprocity principle](https://www.nngroup.com/articles/reciprocity-principle/) |
| "Delay sign-in for as long as possible. People often abandon apps when they're forced to sign in before they can do anything useful." | Platform guidance | Apple: [Managing accounts](https://developer.apple.com/design/human-interface-guidelines/managing-accounts) |
| Demos with no gate had a 10% higher engagement rate than gated ones | A vendor's report on its own customers. Weak | Navattic, 2025: [State of the interactive product demo](https://www.navattic.com/report/state-of-the-interactive-product-demo-2025) |

**How to split documentation**

| Finding | Source |
| --- | --- |
| There are four kinds: tutorials, how-to guides, reference and explanation. "Crossing or blurring the boundaries described in the map is at the heart of a vast number of problems in documentation." | [Diátaxis](https://diataxis.fr/start-here/) |
| "README.md files are for humans: quick starts, project descriptions, and contribution guidelines." AGENTS.md holds "the extra, sometimes detailed context coding agents need" | [agents.md](https://agents.md/) |
| "Keep your main SKILL.md under 500 lines. Move detailed reference material to separate files." | [Agent Skills specification](https://agentskills.io/specification) |
| A README says what the project does, why it is useful and how to get started. Content beyond 500 KiB is cut off. Use relative links | GitHub Docs: [About READMEs](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes) |
| "The ideal README is as short as it can be without being any shorter." Read from a fork; the original returned 404 | [Art of README](https://github.com/afucher/art-of-readme) |

**Search, and AI search**

| Finding | Source |
| --- | --- |
| "There are no additional requirements to appear in AI Overviews or AI Mode, nor other special optimizations necessary." No new files or markup are needed | Google Search Central: [AI features and your website](https://developers.google.com/search/docs/appearance/ai-features) |
| FAQ rich results stopped showing in Google Search on 7 May 2026. How-to rich results were retired in 2023 | Google Search Central: [what's new](https://developers.google.com/search/updates) |
| Files such as llms.txt "neither harm nor help" in Google Search, "as Google Search ignores them". No statement was found that OpenAI's or Anthropic's crawlers read it | Google Search Central: [AI optimisation guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide); [llmstxt.org](https://llmstxt.org/) |
| In one study, adding citations, quotations and statistics raised a page's visibility in a generative engine, and keyword stuffing did not. One engine, top five results only | Aggarwal and others, KDD 2024: [GEO: generative engine optimization](https://arxiv.org/abs/2311.09735) |
| A repository search covers "only the repository name, description, and topics" unless the searcher asks for more. Up to 20 topics | GitHub Docs: [Searching for repositories](https://docs.github.com/en/search-github/searching-on-github/searching-for-repositories) |

## 4. What to reuse

One row for each thing that already exists. Nothing here has a price.

| Option | Kind | What it covers | Cost | Limits | Way out | Checked |
| --- | --- | --- | --- | --- | --- | --- |
| The README order used by the one-product repositories above | Open practice | Name, one line, a picture, one action, a link to the detail | Free | A convention, not a rule. Each repository bends it | None needed | 29 Nov 2026 |
| Diátaxis | Open framework | Keeping a tutorial, a how-to guide and a reference apart | Free | It names four kinds; a small tool needs two or three | Drop the names, keep the split | 29 Nov 2026 |
| AGENTS.md and the Agent Skills format | Open conventions | A dense file for agents beside a short one for people | Free | Already used in every project here | None needed | 29 Nov 2026 |
| GitHub's own fields: description, website, topics, social preview | Built in | Being found in GitHub search and looking right when shared | Free | The owner sets them. This repository has a description, no website link and no topics today | Change them at any time | 29 Nov 2026 |
| skills.sh and the Claude plugin marketplace | Outside directories | A listing page with a copy-to-install command and an install count | Not confirmed | Terms and listing rules were not read. A later step, not part of this plan | Remove the listing | 29 Nov 2026 |
| llms.txt | Open proposal | An index for agents. Already built here | Free | Google ignores it; use by other crawlers is unproven. Keep it for agents that are given the link | Delete the file | 29 Nov 2026 |
| FAQ structured data | Search markup | Nothing now: Google no longer shows it | Free | No benefit found | Do not add it | 29 Nov 2026 |

**The lean, part by part**

| Part | Lean | Why |
| --- | --- | --- |
| The README | Reuse | The order is settled practice. Only the limits are ours |
| The guides | Reuse, then wrap | Three guides by where the tool is used, as the strongest repositories do, with this repository's rule that every prompt has a recorded run behind it |
| The website page | Wrap | The site and its look exist. One new layout reads the guides from the project folder |
| The checker | Build, small | Forty lines in `check_project.py`, so the format holds when fifteen more projects move |
| Listings on outside directories | Not now | Decide after the format is settled |

## 5. Not confirmed

- Whether GitHub promises to play an animated SVG in a README. No statement from GitHub was found.
  The READMEs here already rely on it. In headless Chrome, with GitHub's own rendering of the pilot
  README, the drawing waited until it was on screen, played once and ended on a complete picture. A
  reader who asks for less motion gets the complete picture at once. A viewer that holds the drawing
  on its first frame would show it mostly empty; none was found, and none was looked for beyond
  Chrome.
- The original of "Art of README": it returned 404, and the quote is from a fork.
- Whether Zapier, n8n, Notion, Replicate and prompts.chat ask for sign-up at the first action. Their
  buttons were drawn by script and could not be followed.
- The terms of skills.sh and the Claude plugin marketplace.
- Any effect of this format on real visitors. No analytics data was available, and no person has
  read the new pages yet.
