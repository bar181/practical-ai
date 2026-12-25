# Site Studio: instructions for agents

You are here to help someone publish a website, to change the Bradley Academy website or the
WiseGeo page, or to help someone build a site like either. This file is written for you. People start at the [README](README.md).

## Publishing a website

The lesson has three levels. Use [`base/SKILL.md`](base/SKILL.md) as the guide: it picks the
smallest level that does the job.

| Level | Guide |
| --- | --- |
| 1. Share a chatbot artifact or canvas as a link | [`base/SKILL.md`](base/SKILL.md) |
| 2. GitHub Pages, your own domain, Vercel | [`level-2-files/README.md`](level-2-files/README.md), and [`base/BUILD-YOUR-OWN-SITE.md`](base/BUILD-YOUR-OWN-SITE.md) for a React site |
| 3. Cloudflare, Google Cloud (Firebase Hosting), Supabase database and login | [`level-3-files/README.md`](level-3-files/README.md) |

The person publishes, buys domains, changes DNS and creates accounts. You never do, and you never
handle a password or a secret key. Copy DNS values from the host's screen, never from memory.

## What the site is

A React site (React Router, every page pre-rendered to HTML) published free by GitHub Pages. It
lives in [`base/examples/bradley-academy/`](base/examples/bradley-academy/). Its readers are business
people who never open GitHub, so every page is written for them, not for developers.

## The second example: WiseGeo

[`base/examples/wisegeo/`](base/examples/wisegeo/README.md) is Bradley's company site: one static
page, no build step, deployed as its own Vercel project for `wisegeo.com`. Its README has the
Vercel settings and its own rules. Bradley Academy links to it through `SITE_WISEGEO_URL`.

## Where things are

| You need | Go to |
| --- | --- |
| The words on every page | `app/content/`: `brand.ts` (Bradley's home page and Research), `site.ts` (the brand, the Practical AI page, About Bradley) and `tools.ts` (one entry per tool) |
| The try-it prompts, the pictures and the guides | Not stored here. `scripts/sync.mjs` copies the prompts from each project's README, the pictures from `_build/img/` and the guides from `guides/` before every build, so the site never drifts from the project folders |
| An animated capture | Shown as a light video in place of the looping picture, so it can be paused and a small still loads first. [`workshop/tools/make_videos.py`](../../workshop/tools/make_videos.py) writes `X.webm`, `X.mp4` and `X-poster.webp` beside `X.webp`; `scripts/sync.mjs` notes which pictures have one in `app/content/generated/pictures.json`, and `app/components/Stage.tsx` and `Clip.tsx` play them |
| A tool's card picture | `projects/<tool>/_build/img/card.webp`, a 640 by 480 still of what the tool makes, written by [`workshop/tools/make_cards.py`](../../workshop/tools/make_cards.py). The tools page, its opening wall and the home page show it. Run it again after a source picture changes |
| Structured data | `toolJsonLd` in `app/lib/meta.ts` gives every tool page plain facts for search engines and assistants: what it is, that it is free, the licence, who made it. No ratings and no counts |
| A page's questions | A tool page's come from its README's `## Questions` section, one `### question` each: `scripts/sync.mjs` reads them into `app/content/generated/questions.json`, and the tools page reads the repository README's. Home and Research keep theirs in `faq` in `app/content/brand.ts`. `app/components/Questions.tsx` shows them, and `faqJsonLd` in `app/lib/meta.ts` gives them to search engines and AI assistants as FAQPage structured data |
| A tool's guides (one per level: `1-instant.md`, `2-business.md`, `3-engineers.md`) | `projects/<tool>/guides/*.md`, plain Markdown. `scripts/sync.mjs` reads each into blocks, `app/components/Guide.tsx` draws them, and each becomes a tab. A link to another guide becomes a tab link, a link to the README the overview, a link to another tool that tool's page, and any other file opens on GitHub. A code block with no language is a prompt; `sh`, `json` and `text` are labelled as a terminal command, a settings file and a format. HTML inside a guide stops the build |
| The files for AI agents | `scripts/agent-files.mjs` writes them after each build, from the built pages and the projects' `SKILL.md` files: every page as Markdown (`/index.md`, `/tools/<slug>.md`), the skills (`/skills/<name>/SKILL.md`), and `/.well-known/` (`arw.json`, `agent-skills/index.json`, `ai-catalog.json`). `app/root.tsx`, `app/lib/meta.ts` and the footer link to them. Declare an API, an MCP server or payments only when the site really has one. What was fixed, left out and why: [`agent-readiness-2026-12-22.md`](../../workshop/plans/site-studio/agent-readiness-2026-12-22.md) |
| What AI crawlers may do | `contentSignals` and `aiCrawlers` in `site.config.ts`, written to `robots.txt` and `arw.json`. All yes, training included (Bradley, 22 December 2026) |
| Search tags on the pages outside the app | [`workshop/tools/build_site.py`](../../workshop/tools/build_site.py) adds them and keeps invented samples out of search (`SAMPLES`). [`check_built_site.py`](../../workshop/tools/check_built_site.py) checks the assembled site before it is published |
| The look | `app/styles/site.css`: colour and type tokens at the top. A night at the cinema: velvet, ivory, Harvard crimson and brass, Bodoni Moda titles |
| The motion | `app/lib/cinema.ts`: GSAP ScrollTrigger and Lenis, driven by `data-cine="..."` attributes on the pages. Off when the reader asks for reduced motion; every page reads fully without it |
| The large pictures | `app/content/images.ts`: one slot per picture, each one of the owner's own photographs with its alt text. `scripts/make_webp.py` makes light WebP copies (1600 and 800 pixels wide) in `../../_build/photos-webp/`; the page serves those with `srcset` |
| The research film | `showcase` in `app/content/brand.ts`: the AISP milestone 2 film on the home page's opening scene and on Research, with its title, one line, two figures and two links (YouTube, and `assets/videos/` on GitHub). `app/components/Showcase.tsx` plays the site's own copy from [`assets/videos/`](../../assets/videos/README.md), which `scripts/sync.mjs` copies to `media/videos/`; nothing loads from YouTube. Every figure is one the film shows on screen, with the film's own limit beside it |
| The research in brief | `works` in `app/content/brand.ts`: each body of work in two or three lines, whether it is open, and one link. `app/components/Works.tsx` draws them, with a small drawing each, on the home page and on Research |
| Analytics and Search Console | Off unless set at build time: `SITE_GA_ID` (a Google Analytics 4 ID) shows a consent banner and loads analytics only after Yes; `SITE_GSC` adds the Search Console verification tag. The Privacy page (`/privacy`) says which is on |
| The pages | `app/routes/`: home (Bradley), research, practical-ai (the `/tools` page), one tool page, featured (the featured explainer), About Bradley, privacy, not found |
| The featured explainer | A band on the `/tools` page (`app/components/Featured.tsx`) and its own page, `/featured/cosmic-zoom` (`app/routes/featured.tsx`): the hook, the explainer behind one play control, and the prompt to build one. The words are `featured` in `site.ts`, from the plan [`workshop/plans/cinematic-explainer/`](../../workshop/plans/cinematic-explainer/README.md). `scripts/sync.mjs` copies the explainer to `/featured/cosmic-zoom.html` and its pictures to `media/featured/`, and reads the prompt from the plan's `## Try it now`. Change the plan first |
| How it is published | [`.github/workflows/pages.yml`](../../.github/workflows/pages.yml) and [`workshop/tools/build_site.py`](../../workshop/tools/build_site.py) |
| The plan, with a definition of done for each step | [`workshop/plans/site-studio/`](../../workshop/plans/site-studio/README.md) |

## Rules for this site

1. **Every fact comes from a README,** or for Bradley's own pages (home, Research, About), from Bradley himself. Those pages are a personal profile, not a services page: the research, the teaching and public proof points. Services live on WiseGeo. Unpublished research results go to research partners only (the "Research partners" call to action); everyone else connects on LinkedIn with a note. Home and Research are short and visual, for a business reader deciding how advanced the work is (Bradley, 29 November 2026): each body of work in two or three lines, what is open to view, that the primary research is closed with a way to ask, and a few results a technical reviewer can check. No notation walk-through, no long evidence lists. No offers of free help. No catalogue, no prices, and no statements about who has not used something. He is positioned as a senior agentic engineer and research lead, with twenty-five years as a software architect and developer and a specialty in data prediction; "agentic architect" is also allowed. Bradley decided this on 22 November 2026 for a global audience, knowing both words are protected titles in Ontario. Lead with what he built and the evidence, then teaching, then roles. Research numbers come only from Bradley; a projection is labelled as one. Change the README first, then `tools.ts`. Never invent a
   number, a quote, a customer or a result. A status says who has and has not tried the tool.
2. **The voice is Bradley's practical instructor voice:** the core idea in one sentence, an
   everyday analogy, then the detail. Short sentences. No em dashes. Sentence case headings.
3. **A tool page** has one layout, for every tool, and is short on purpose (Bradley, 29 November 2026:
   "explain the value, show the output, the core value with the tools it works best with, then two
   calls to action"). In order: the promise as the main heading with one line under it; the tool's
   output on the first screen, never a mood picture (`stage` in `tools.ts`, drawn by
   `app/components/Stage.tsx`: the same content without the tool and with it, two or three phone
   captures, or one capture in a window). Then an Overview: **What is it?**, the README's first
   question, answered in 40 to 60 words; **Why it matters**: the comparison, who it is for, and three
   items, each with the gain it brings (saves time, fewer mistakes, better quality); how it works as
   the README's animated drawing; works best with (up to three other tools, each with one line); and
   **Start here**, with two cards: **Use this prompt to get started**, and **The details, for you and
   your agents** (the guides and example tabs for a person; `AGENTS.md`, the skill file and
   `llms.txt` for an agent). Then the README's other questions, folded, and the status.
   **A tool with levels of use** (Bradley, 30 November 2026; the standard is
   [`projects/agentic-process/base/LEVELS.md`](../agentic-process/base/LEVELS.md)) carries them in its
   `_build/site.json`, which `scripts/sync.mjs` reads into `app/content/generated/levels.json`. Its
   Overview then opens with **Three ways to use <tool>** (`app/components/Ways.tsx`: Level 1 instant
   experience, Level 2 assistant capability, Level 3 engineering toolkit, each with the project's
   own headline, line, audience and call to action), then **Try it now**: the Level 1 prompt beside
   the same artifact before and after (`app/components/BeforeAfter.tsx`, a toggle that turns to After
   once when it comes into view). The two Start here cards give way to a footer of links: how it
   works, worked examples, works best with, questions, GitHub. Its guides' tabs are named for who
   they serve: Instant, Business, Developers. Change the words in the project's `_build/site.json`,
   never here. Guides from
   the project's `guides/` folder and the example tabs follow as tabs. `app/components/ToolPage.tsx`
   draws it. Each tool has a `title` of 60 characters at most and a `description` of about 150 that
   ends on what to do. **Word budget** (Bradley, 29 November 2026): a tool page 400 to 800 words,
   home and Research 300 to 600. Detail belongs in the project folder, a guide or a tab. Show the
   output with the project's own captures, and make a video for any animated one. A status is one
   line beside the prompt, with no counts.
4. **Pictures go in slots.** Never put a large picture straight into a page: add a slot to
   `images.ts` with alt text that says what is shown, then run `python3 scripts/make_webp.py` for
   its light copies.
5. **Phone first.** Check every change at 390 pixels wide: no sideways scrolling, 44 pixel tap
   targets, readable with motion off. Pre-rendered pages must read fully before any script runs.
6. **Link to a page with its closing slash** (`/tools/rare-find/`). GitHub Pages answers the address without it with a redirect. `SmartLink` adds it; a plain `Link` needs it written.
7. **Add a tool** by adding its slug to `app/content/slugs.ts` and to a group in `site.ts`, its glyph to
   `app/components/Glyph.tsx`, its entry to `tools.ts`, and its
   README heading to `scripts/sync.mjs`. The page, the home card and the sitemap follow. Then make its card
   picture (`python3 workshop/tools/make_cards.py <slug>`) and its tile in the repository README
   (`python3 workshop/tools/make_readme_art.py`), which reads the new entry.
8. A person approves anything that is published or merged.
9. **Protect the research.** aisp-open-core and bar-observatory are public (Bradley, 23 November
   2026), so anything in them may appear, verbatim or summarised, with a link. So is the AISP milestone 2
   film (Bradley, 25 December 2026): what it says and shows on screen may appear, with its own limits. Research is shown to
   showcase the work for a business reader (Bradley, 29 November 2026), not as a checklist for
   reviewers: each figure is stated exactly as its public source states it ("stated in the paper
   draft", "in a pilot"), with a link to the source, where its limits are.
   Nothing beyond those two repositories, the ACL gist and the film: no proprietary architecture, learning processes,
   formulas, thresholds, settings or unpublished results, here or in comments, generated files,
   commits or pull requests. Make no guarantees about AI reliability. Unpublished work is "available for
   discussion with qualified research partners", and is never described as validated.

## Run it

```sh
cd base/examples/bradley-academy
npm install
npm run dev        # http://localhost:5173/practical-ai/
npm run build      # pre-renders every page into build/client/
npm run typecheck
```

Pages outside the app (the Artifact Studio master pages, Rare Find, the explainers) are added by
`build_site.py` in the workflow, so in `npm run dev` their links and embeds do not load.

**Custom domain:** set `SITE_BASE=/` and `SITE_URL=https://your-domain` for the build, and add the
domain in the repository's Pages settings. In this repository the Pages workflow reads them from
repository variables (`SITE_BASE`, `SITE_URL`, and optionally `SITE_WISEGEO_URL`, `SITE_GA_ID`,
`SITE_GSC`); unset, it builds for `bar181.github.io/practical-ai/`. For `bradley.academy`, the owner
sets `SITE_BASE=/` and `SITE_URL=https://bradley.academy` when the domain is added.

## Plugins and skills

| For | Use |
| --- | --- |
| Design | `frontend-design`; `theme-factory` and `brand-guidelines` from `example-skills` |
| Modern CSS and HTML | `modern-web-guidance` |
| React | Vercel's `react-best-practices`, `composition-patterns` and `react-view-transitions`: `npx skills add vercel-labs/agent-skills` |
| Review | `web-design-guidelines` and `writing-guidelines` (Vercel), `design:accessibility-review`, `design:ux-copy` |
| Checking in a browser | `playwright`, `webapp-testing` |
| Library docs | `context7` |
