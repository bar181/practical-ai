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
| An animated capture | Shown as a light video in place of the looping picture, so it can be paused and a small still loads first. A project's `_build/make_videos.py` writes `X.webm`, `X.mp4` and `X-poster.webp` beside `X.webp`; `app/components/Clip.tsx` plays them. A guide picture with a video beside it becomes one by itself |
| Structured data | `toolJsonLd` in `app/lib/meta.ts` gives every tool page plain facts for search engines and assistants: what it is, that it is free, the licence, who made it. No ratings and no counts |
| A tool's guides (quick start, business, engineers) | `projects/<tool>/guides/*.md`, plain Markdown. `scripts/sync.mjs` reads each into blocks, `app/components/Guide.tsx` draws them, and each becomes a tab. A link to another guide becomes a tab link, a link to the README the overview, a link to another tool that tool's page, and any other file opens on GitHub. A code block with no language is a prompt; `sh`, `json` and `text` are labelled as a terminal command, a settings file and a format. HTML inside a guide stops the build |
| The look | `app/styles/site.css`: colour and type tokens at the top. A night at the cinema: velvet, ivory, Harvard crimson and brass, Bodoni Moda titles |
| The motion | `app/lib/cinema.ts`: GSAP ScrollTrigger and Lenis, driven by `data-cine="..."` attributes on the pages. Off when the reader asks for reduced motion; every page reads fully without it |
| The large pictures | `app/content/images.ts`: one slot per picture, each one of the owner's own photographs with its alt text. `scripts/make_webp.py` makes light WebP copies (1600 and 800 pixels wide) in `../../_build/photos-webp/`; the page serves those with `srcset` |
| AISP in its own notation | `app/content/aisp.ts`: verbatim excerpts of the AISP specification (`AI_GUIDE.md` in aisp-open-core) with a plain reading of key lines; `app/components/Aisp.tsx` draws them. Copy lines exactly and mark gaps with `;; …`. Any part of the public open core may be shown; nothing beyond it. After changing it, run `python3 scripts/make_aisp_fonts.py`, which regenerates the two small fonts in `app/fonts/` |
| Analytics and Search Console | Off unless set at build time: `SITE_GA_ID` (a Google Analytics 4 ID) shows a consent banner and loads analytics only after Yes; `SITE_GSC` adds the Search Console verification tag. The Privacy page (`/privacy`) says which is on |
| The pages | `app/routes/`: home (Bradley), research, practical-ai (the `/tools` page), one tool page, About Bradley, privacy, not found |
| How it is published | [`.github/workflows/pages.yml`](../../.github/workflows/pages.yml) and [`workshop/tools/build_site.py`](../../workshop/tools/build_site.py) |
| The plan, with a definition of done for each step | [`workshop/plans/site-studio/`](../../workshop/plans/site-studio/README.md) |

## Rules for this site

1. **Every fact comes from a README,** or for Bradley's own pages (home, Research, About), from Bradley himself. Those pages are a personal profile, not a services page: the research, the teaching and public proof points. Services live on WiseGeo. Unpublished research results go to research partners only (the "Research partners" call to action); everyone else connects on LinkedIn with a note. No offers of free help. No catalogue, no prices, and no statements about who has not used something. He is positioned as a senior agentic engineer and research lead, with twenty-five years as a software architect and developer and a specialty in data prediction; "agentic architect" is also allowed. Bradley decided this on 22 November 2026 for a global audience, knowing both words are protected titles in Ontario. Lead with what he built and the evidence, then teaching, then roles. Research numbers come only from Bradley; a projection is labelled as one. Change the README first, then `tools.ts`. Never invent a
   number, a quote, a customer or a result. A status says who has and has not tried the tool.
2. **The voice is Bradley's practical instructor voice:** the core idea in one sentence, an
   everyday analogy, then the detail. Short sentences. No em dashes. Sentence case headings.
3. **A tool page** comes in two layouts while the tools are moved over, one at a time.
   **The simpler page** (a tool with `simple` in `tools.ts`; Artifact Studio is the first):
   the first screen shows the result, not a mood picture, as the same content without the tool and
   with it (`app/components/Demo.tsx`). Its captures are videos that one button pauses, and they
   do not play for a reader who asks for less motion. Then an Overview tab of six short sections
   (what you get, with a picture for each outcome; how it works; try it now; pick your guide; works
   well with; questions), one tab for each guide in the project's `guides/` folder, and one Examples
   tab. Keep the Overview under 400 words; detail belongs in a guide. Give it a `title` of 60
   characters at most, a `description` of about 150 that ends on what to do, and a `card`, a 1200
   by 630 picture for link previews. `app/components/SimpleTool.tsx` draws it.
   **The longer page** (every other tool): an About tab first (the core idea, what it is, why it
   helps, how it is designed to help, who it is for, three levels with a user story each, try it,
   what it does not do, status), then tabs of real examples. Move a tool to the simpler page only
   when the owner asks; [the plan](../../workshop/plans/project-format/README.md#to-do) has the steps
   and [the page audits](../../workshop/plans/project-format/PAGE-AUDIT.md) the checks.
   **A status** on a simpler page is one or two sentences with no counts of users, runs or students.
4. **Pictures go in slots.** Never put a large picture straight into a page: add a slot to
   `images.ts` with alt text that says what is shown, then run `python3 scripts/make_webp.py` for
   its light copies.
5. **Phone first.** Check every change at 390 pixels wide: no sideways scrolling, 44 pixel tap
   targets, readable with motion off. Pre-rendered pages must read fully before any script runs.
6. **Add a tool** by adding its slug to `app/content/slugs.ts`, its entry to `tools.ts`, and its
   README heading to `scripts/sync.mjs`. The page, the home card and the sitemap follow.
7. A person approves anything that is published or merged.
8. **Protect the research.** aisp-open-core and bar-observatory are public (Bradley, 23 November
   2026), so anything in them may appear, verbatim or summarised, with a link. Results are labelled
   as a formal property, an experimental finding or an engineering result, with their limits.
   Nothing beyond those two repositories: no proprietary architecture, learning processes,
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
