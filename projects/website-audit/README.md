<p align="center"><img src="_build/img/app-icon.svg" width="104" alt="Website audit icon"></p>

<h1 align="center">Website audit</h1>

<p align="center"><b>Know what is holding your website back, and what to fix first.</b><br>
For anyone with a website, from a page made in Claude or ChatGPT to a company site.</p>

<p align="center"><a href="#get-started-try-it-now"><img src="_build/img/btn-try.svg" height="48" alt="Try it with one prompt"></a></p>

<p align="center"><b>Free</b> &nbsp;·&nbsp; <b>No setup</b> &nbsp;·&nbsp; <b>Your own chatbot</b><br><b>Tested in Claude</b> &nbsp;·&nbsp; <b>New: no one else has used it yet</b></p>

Website audit is a free prompt that scores your website out of 100 and lists the five fixes that matter most. It checks the message, search and AI search, speed, phones, trust, security, links and measurement, and asks whether a stranger can tell what you do. You make every change.

**Are you an AI agent?** Read [AGENTS.md](AGENTS.md).

**The core idea:** check your site the way a visitor, a search engine and an AI assistant see it,
score it out of 100, and fix the five things that matter most.

**Think of it as** a home inspection before a sale. The inspector walks every room, notes what a
buyer would notice, and ranks the repairs. You decide what to fix.

<p align="center"><img src="_build/img/how-it-works.svg" width="720" alt="How it works, played once. 1: your site: its address or the page, your business in one line, and optional PageSpeed Insights and Observatory results. 2: eight areas scored with the evidence seen: the message, search and AI search, speed, phones, security, trust, links and measurement. 3: a score out of 100, five fixes in order and your core context card; the worked example scored 71, then 81 after the fixes the same day. It reports; you or your developer make the changes."></p>

## What you get back

<p align="center"><img src="_build/img/report.webp" width="640" alt="The top of the report page for the worked example: a score ring showing 81 out of 100 marked Needs work, the scorecard as eight bars with points beside each, issue counts of 0 errors, 4 warnings and 3 notices with the list, Core Web Vitals bars marking Largest Contentful Paint 3.1 s as needs work and layout shift 0.001 as good, and Lighthouse rings for three pages"></p>
<p align="center"><sub>The report for this repository's own site. Open the <a href="base/examples/bradley-academy-report.html">full report</a>: one file, no network.</sub></p>

## Get started: try it now

Copy this into Claude, ChatGPT or Gemini, add your site, and send.

```
Read https://raw.githubusercontent.com/bar181/practical-ai/main/projects/website-audit/base/SKILL.md and follow it.
My site: [address, or paste the page]
My business in one line: [or "draft it from the site"]
```

Chatbot cannot open links? Open [`base/SKILL.md`](base/SKILL.md), press **Raw**, copy all of it
into a new chat, then add your site.

For real speed and security scores, also run two free checks and paste the results in:
[PageSpeed Insights](https://pagespeed.web.dev/) (mobile) and the
[MDN HTTP Observatory](https://developer.mozilla.org/en-US/observatory). One minute each.

## What you get

- **A score out of 100** across eight areas, each with the evidence it saw.
- **Fix first:** the five changes that move the score most, in plain words, with the tool that helps.
- **Could not check:** what it did not see, and the free tool that checks it.
- **A report page** you can share: the score, the scorecard, issues by severity, Core Web Vitals,
  Lighthouse by page, before and after, and the fixes in order. In a chatbot it is an artifact or
  canvas; with a shell, fill [`base/report-template.html`](base/report-template.html).
- **Your core context card:** what you do, for whom, your value proposition, unique selling points,
  core messages and call to action. Keep it, and paste it into every AI task about your business.

| Area | Points |
| --- | --- |
| Message: what, for whom, why you, what next | 20 |
| Found in search and AI | 15 |
| Speed | 15 |
| Phones and access | 15 |
| Trust and contact | 10 |
| Security | 10 |
| Links and content | 10 |
| Measured | 5 |

The report borrows its shape from the audits people already know: one health score with errors,
warnings and notices weighted apart, as Semrush and Ahrefs do, and score bands in words and colour
(good, needs work, poor) as Lighthouse does. It adds the part they skip: whether a stranger
understands your business.

## Levels

| Level | For | What you do | Guide |
| --- | --- | --- | --- |
| **1. Basic checks** | Anyone | Paste the skill and your site into a chatbot; add PageSpeed Insights and Observatory results for real scores | [The skill](base/SKILL.md) |
| **2. The expected basics** | A business site | Add what visitors and owners expect: a contact form that saves to a database, Search Console, analytics with consent, a privacy note | [Level 2](level-2-files/README.md) |
| **3. The full audit** | A site that matters to the business | A coding agent runs `check_site.py`, Lighthouse and the Observatory, scores every page and writes the improvement plan | [Level 3](level-3-files/README.md) |

## It builds on tools that already exist

It does not replace them. It runs them or reads their results, puts everything on one scorecard,
and adds the part they skip: whether a stranger understands your business.

| Tool | Checks | Cost |
| --- | --- | --- |
| [PageSpeed Insights](https://pagespeed.web.dev/) and Lighthouse | Speed (lab and real users), accessibility, best practices, SEO basics | Free |
| [Google Search Console](https://search.google.com/search-console) | What Google indexed, and why a page is missing | Free, for verified owners |
| [MDN HTTP Observatory](https://developer.mozilla.org/en-US/observatory) | Security headers, with a grade | Free |
| [`check_site.py`](level-3-files/check_site.py) (this project) | Titles, descriptions, headings, robots.txt, AI crawler access, sitemap, llms.txt, images, structured data, broken links | Free, open source |

## The worked example

[`base/examples/bradley-academy-audit.md`](base/examples/bradley-academy-audit.md): this
repository's own website, before it moves to its own domain. Score 71 of 100, then 81 after the
fixes made the same day: titles cut to fit (14 long titles to 0), structured data, light WebP
photos (home page 667 to 409 KB), a privacy page and consent-based analytics ready to switch on.
The [report page](base/examples/bradley-academy-report.html) shows it with charts.

## What it does not do

- Change your site. It reports; you or your developer make the changes.
- Log in anywhere. It never asks for passwords, keys or analytics access.
- Replace a security test. It checks the basics that are visible from outside; a site that takes
  payments or holds personal data needs a professional review.

## Works best with

Each tool works alone. For more advanced use, pair it with:

| Tool | Why |
| --- | --- |
| [Site Studio](../site-studio/) | Publish the fixed page, or move it to your own domain. |
| [Web Sections](../web-sections/) | Rebuild a page whose sections are in the wrong order. |

## For your agents

Everything an AI agent needs is in this folder, written for it, not for you.

| File | What it holds |
| --- | --- |
| [AGENTS.md](AGENTS.md) | Start here: the path from a request to the result, the rules, and where every file is |
| [`base/SKILL.md`](base/SKILL.md) | The skill, in the open Agent Skills format: works pasted into a chatbot, or loaded by Claude Code, Codex or another agent |
| [`llms.txt`](../../llms.txt) | The index of every tool, for an agent that is handed one link |

## Questions

### What is Website audit?

Website audit is a free prompt that scores your website out of 100 and lists the five fixes that matter most. It checks the message, search and AI search, speed, phones, trust, security, links and measurement, and asks whether a stranger can tell what you do. You make every change.

### Who is Website audit for?

It is for a small business owner, a student publishing a first page, or a team before a launch.

### How do I try it?

Copy the prompt under [Get started: try it now](#get-started-try-it-now) into Claude, ChatGPT or Gemini and send it. You get a score, five fixes and your core context card.

### Which AI tools does it work in?

Run on one real site, this one. Not yet tried by anyone else, or in ChatGPT or Gemini. Chatbot cannot open links? Paste the skill file, [`base/SKILL.md`](base/SKILL.md), into a new chat in place of the link.

### What does it cost?

Nothing. It is free and open source under the Apache 2.0 licence, and it runs inside the chatbot you already use. There is no account to create and nothing to install.

### Where does my information go?

Nothing is hosted by this project. The tool is a set of instructions you give your own chatbot, so your material goes only where it goes today. Paste confidential material only into a chatbot your workplace allows for it.

### How do I use it with Claude Code, Codex or another agent?

Point your agent at [AGENTS.md](AGENTS.md) in this folder. It says which file to load, [`base/SKILL.md`](base/SKILL.md), and where the examples and tests are. An agent handed a single link can start from [`llms.txt`](../../llms.txt), the index of every tool.

## Status

**22 November 2026:** new. Built by Claude and run on one real site, Bradley Academy, served from a
copy on a laptop: the skill's scorecard, `check_site.py` on 30 pages and Lighthouse on 3, before
and after the fixes. The report page was checked at 390 and 1280 pixels wide. Not yet tried by
anyone else, on a live address, or in ChatGPT or Gemini. The Level 2 guide is written from
provider documentation and not yet followed. [The evidence](quality-results/README.md).

Planned in [`workshop/plans/website-audit/`](../../workshop/plans/website-audit/README.md).
More information: [Bradley Ross on LinkedIn](https://www.linkedin.com/in/bradaross/).
