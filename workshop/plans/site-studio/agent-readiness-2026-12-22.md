# Agent readiness: the scan of 22 December 2026, and the plan

**The core idea:** the site already reads well for AI agents. What was missing was the signposts: a
few small files that tell an agent what is here and where, and links that lead to them.

**Think of it as** a good shop with no sign in the window. Nothing inside needed rebuilding.

The scan was ARW's AX Score of `bradley.academy`: 4 out of 10, "reachable by agents", and all three
AgentReady requirements that apply passed. `bar181.github.io/practical-ai` redirects to the same site,
so one fix covers both.

**Status:** built and checked on a local copy by Claude. It goes live when a person merges it. No
second scan has been run.

## Fixed

| The scan said | What was done |
| --- | --- |
| AI crawlers not addressed in `robots.txt` | Thirteen AI crawlers are named and allowed: search, assistants and training |
| No content signals | `search=yes, ai-input=yes, ai-train=yes` in `robots.txt` and the manifest. Bradley's decision, 22 December 2026: invite AI, and serve agents and people alike |
| No `arw.json`, no `site`, `version`, `content` or signals | `/.well-known/arw.json`, made at each build from the built pages |
| Nothing links to the discovery files | `rel="arw"`, `rel="ai-catalog"` and `rel="describedby"` in the head of every page, and an `llms.txt` link in the footer |
| `llms.txt` is not an ARW document | The short ARW block added. Its website links now go to `bradley.academy` and no longer redirect |
| No Markdown pages | Each of the 22 pages has one, linked from its head and listed in the manifest |
| No AI Catalog | `/.well-known/ai-catalog.json` lists the skills, and names `llms.txt` as the documentation |
| No Agent Skills index | `/.well-known/agent-skills/index.json` lists 16 skills with checksums |

**Found on the way, not in the scan:**

- The Pages upload leaves out folders that start with a dot, so `.well-known/` would never have been
  published. `include-hidden-files: true` in `pages.yml` fixes it.
- Links between pages had no closing slash, so GitHub Pages answered each with a redirect. Fixed.
- The example pages outside the React site had no canonical address, preview or, mostly, description.
  `build_site.py` now adds them as it assembles the site, and lists 19 in `sitemap-examples.xml`.
- 27 sample pages, about invented businesses or made to compare, could be found in search and quoted as
  real. They are now `noindex`; every link to them still works. `SAMPLES` in `build_site.py` holds the list.
- Research jumped as it loaded on a phone (layout shift 0.189; under 0.1 is good), because the bold font came
  late. It is now fetched early: 0.001.
- Each skill in the AI Catalog now carries the phrases people use to ask for it, from its own description.
- Pictures in the example tabs had no size. They now take it from the file.
- The home and About descriptions were cut off in search results. Shortened, with no new claims.
- `check_built_site.py` runs in the Pages workflow, so a broken address, checksum or missing description
  stops the publish.

**Lighthouse 13.9.1,** phone settings, on the final local build served with compression: 100 for
performance, accessibility, best practices, SEO and agentic browsing on home, Research and About.
These are laptop figures; the live site will differ. The Artifact Studio showcase, a demonstration page
with every effect on it, scores about 40 for performance and was left as it is.

## Left out, because the site does not have it

An agent that trusts a false signpost fails. AgentReady says the same: do not invent tools to chase a
score. The site is for reading, so it declares no API catalog, MCP server, WebMCP tools, OAuth, Web Bot
Auth, integrations or payments (x402, MPP, UCP, ACP). These stay red in the scan's 24 checks.

## Not possible on GitHub Pages

GitHub Pages serves files and cannot set response headers or choose a format per request. So there is
no `Link` header, no `Content-Signal` header, no `Accept: text/markdown`, and no security headers. A
service in front of the site, such as Cloudflare, could add them. The links in each page's head do the
same job for an agent that reads the page.

## Known limits

- The manifest claims the lowest profile, ARW-1, and marks the Markdown `authored: false`, because it is
  made from the page and not written by hand.
- ARW says an AI Catalog should follow from a declared MCP server. The AI Catalog and AgentReady
  specifications allow one without, and this follows them.
- ARW asks a skill's folder address to answer with its `SKILL.md`. GitHub Pages cannot; the full
  address works.

## Looked at, and left

- **Older Lighthouse versions** (12 and before) mark the `Content-Signal` line in `robots.txt` as an unknown
  directive, and score SEO 92. Version 13.9 accepts it. Crawlers skip lines they do not know.
- **Dates in the sitemap.** The build has no true last-changed date for a page, and a false one is worse
  than none.
- **Smaller card pictures on phones,** about 79 KB on the home page. Worth doing with the next picture change.

## After it is live

- [ ] Open `https://bradley.academy/.well-known/arw.json` and one Markdown page.
- [ ] Run the scan again and record the score here.

## Sources

Checked 22 December 2026.

- [ARW 1.0 specification](https://arw-marketing.vercel.app/docs/spec)
- [AgentReady 2.0.1](https://agentready.org/)
- [Agent Skills Discovery 0.2.0](https://github.com/cloudflare/agent-skills-discovery-rfc), a draft
- [AI Catalog 0.9](https://github.com/Agent-Card/ai-catalog), a release candidate
- [upload-pages-artifact v5](https://github.com/actions/upload-pages-artifact/blob/v5/action.yml)
