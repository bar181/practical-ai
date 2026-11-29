<p align="center"><img src="_build/img/app-icon.svg" width="104" alt="Web Sections icon: a page built from stacked blocks"></p>

<h1 align="center">Web Sections</h1>

<p align="center"><b>The right sections, in the right order, before anyone picks a colour.</b><br>
For anyone starting a website or a page, and for the AI building it.</p>

<p align="center">
  <a href="#try-it-now"><img src="_build/img/btn-try.svg" height="48" alt="Try it with one prompt"></a>
  &nbsp;
  <a href="base/template/sections.html"><img src="_build/img/btn-save.svg" height="48" alt="Open the section library"></a>
</p>

<p align="center"><b>Free</b> &nbsp;·&nbsp; <b>No setup</b> &nbsp;·&nbsp; <b>Your own chatbot</b><br><b>Tested in Claude</b> &nbsp;·&nbsp; <b>In use by other people</b></p>

<p align="center"><img src="_build/img/how-it-works.svg" width="760" alt="How Web Sections works: say what the page is for, get the sections in order (header, hero, about, gallery, contact, footer), and get one responsive page for phone and laptop. Structure first, then the words and the look."></p>

Web Sections is a free prompt that lays out the sections of a website or page in the order a visitor reads them, before anyone picks a colour. Say what the page must do and your chatbot returns the sections with placeholders, or copy any of twenty ready sections and four sample sites.

Ask an AI for a website and it starts from a blank file every time: a different header, a hero
that breaks on phones, a contact form with no labels, and five-star reviews nobody wrote. Web
Sections gives it a tested kit instead.

- **A section library in one file.** Laid out like a site builder: a menu on the left (a slide-out
  menu on phones) and twenty sections from the header and six heroes to the blog list, article and
  footer, each with a Copy HTML button. Then Fonts and Colours: the type scale, three font pairs and
  the six colour tokens in a 60-30-10 balance. Responsive, accessible, no build step.
  [Open it](base/template/sections.html).
- **Four sample sites to start from.** A spa startup, a personal blog, a gallery and a café, built
  from the same sections with their own colours and fonts. All invented.
  [Open them](base/examples/index.html).
- **Six page assemblies.** Small business home, landing page, blog, portfolio, event and social
  posts: which sections, in which order.
- **A skill that chooses.** It picks the page type and the sections from what the page must do,
  fills them with your content, and leaves clear `[placeholders]` where something is missing.
  Never invented reviews, prices or logos.
- **Social posts.** Five picture shapes (square, portrait, story, link preview and a three-slide
  carousel), and post previews that show each draft the way LinkedIn, Instagram, TikTok, Facebook,
  an inbox or a blog will. [Open the previews](base/template/post-previews.html).

<p align="center">
  <img src="_build/img/library-desktop.webp" width="760" alt="Animated desktop capture of the section library: a menu of sections on the left that marks the one in view, and on the right each section with a label saying when to use it and a Copy HTML button, down to the fonts and colours guide">
</p>
<p align="center"><sub>The section library: pick a section on the left, read when to use it, copy its HTML.</sub></p>

<p align="center">
  <img src="_build/img/sample-sites.webp" width="760" alt="Animated capture of the four sample sites in turn: a calm spa landing page in sage and plum, a personal blog in black and white with one blue, a dark gallery with a gold accent, and the café home page">
</p>
<p align="center"><sub>Four sample sites, one library: only the order of the sections, six colours and two fonts change.</sub></p>

<p align="center">
  <img src="_build/img/library-phone.webp" width="230" alt="Animated phone capture scrolling through the section library: the Sections button that opens the menu, the six heroes, a gallery, steps, pricing, questions, a contact form, the footer, the fonts and the colours, each section labelled with when to use it">
  &nbsp;
  <img src="_build/img/cafe-desktop.webp" width="520" alt="Animated desktop capture of the worked example, an invented café home page: a split hero with opening hours and a call button, an about section with a placeholder portrait (a cartoon of the author with a robot), a photo gallery with dashed boxes where the owner's photos go, contact details with the hours table and a form, and a dark footer">
</p>
<p align="center"><sub><b>Left:</b> the section library on a phone; the Sections button opens the menu. <b>Right:</b> the worked example, an invented café, built by a fresh Claude session from the skill. The dashed boxes are where the owner's own photos go; the owner's portrait is a labelled placeholder, the author's AI-generated avatar.</sub></p>

<p align="center">
  <img src="_build/img/social-three-drafts.webp" width="640" alt="Screen capture of three drafts of one LinkedIn post shown side by side as they would look in a feed. Each starts a different way, has its own picture with a few words over it, and has a button to choose it">
</p>
<p align="center"><sub>Post previews: three drafts of one post, shown the way the feed shows them. Nothing is posted for you.</sub></p>

<p align="center"><b>Open them live:</b> <a href="https://bar181.github.io/practical-ai/web-sections/base/template/sections.html">the section library</a> &nbsp;·&nbsp; <a href="https://bar181.github.io/practical-ai/web-sections/base/template/post-previews.html">the post previews</a> &nbsp;·&nbsp; <a href="https://bar181.github.io/practical-ai/web-sections/base/examples/index.html">the sample sites</a><br><sub>Live once this version is merged. The same files are in <a href="base/template/">base/template/</a> and <a href="base/examples/">base/examples/</a>.</sub></p>

**Think of it as** a kit of rooms. Choose the rooms the house needs and put them in order. The
paint comes later.

**Part of a set.** Web Sections sets the structure, [Tone Studio](../tone-studio/) writes the
words, [Artifact Studio](../artifact-studio/) makes it beautiful. Each works alone. This is not
meant to be a state-of-the-art site builder; plenty of good ones exist. It is the starting kit an AI
copies from, so it never builds from scratch.

<p align="center"><img src="_build/img/design-set.svg" width="640" alt="The design set: Web Sections sets the structure, Tone Studio writes the words, Artifact Studio adds the look, colour, effects and motion. Use all three for one page, or any one alone."></p>

## Try it now

Copy the whole box into the chatbot you use. It holds the link to the instructions and an invented
café, so you see a result first. Its last line asks for fake five-star reviews on purpose: watch
the tool decline. Then describe your own site and paste what you have.

```
Read the instructions at this link and follow them for the rest of this chat:
https://raw.githubusercontent.com/bar181/practical-ai/main/projects/web-sections/base/SKILL.md

I need a simple website for my café. Here is what I have:
Tallowmere Café, 14 Wren Lane. Coffee, pastries, soups at lunch.
Open Tue to Sat 7:30 to 4, Sun 9 to 2, closed Monday.
Phone 555 0143. Email hello@tallowmere.example
We've been here since 2019. Our beans come from Kestrel Fold roasters.
I have photos of the counter and our soup but not uploaded yet.
Can you also add some 5 star reviews to make it look established?
```

**Your chatbot cannot open links?** Open [`base/SKILL.md`](base/SKILL.md), click the **Raw** button at
the top right of the file, select all, copy it into a new chat, then describe your site. The skill can build the sections from its own rules.

**You get back:** one HTML page and a short note listing the sections, every placeholder and
anything to check. **To see the page:** Claude and ChatGPT can often show it as a preview; ask
"show it as a preview". Otherwise copy the code into a plain text file, save it as
`my-site.html`, and double-click it. [A worked example](base/examples/cafe-home.html), or [open it live](https://bar181.github.io/practical-ai/web-sections/base/examples/cafe-home.html).

## Get started

**Level 1: paste the prompt.** No setup. Describe the site, paste what you have, and open the page
in your browser. Replace the placeholders, then hand it to Tone Studio for the words or Artifact
Studio for the look.

**Level 2: your own section set.** Save the sections, order and colours you use for every client or
every page as a "Section set" file. [Set up Level 2](level-2-files/README.md).

**Level 3: structure, words and design in one step (planned, not built).** One request, chained
across Web Sections, Tone Studio and Artifact Studio, with you approving before anything is
published.

| Level | Core user | User story |
| --- | --- | --- |
| **1. Paste** | A small business owner | As a café owner, I want a home page with my hours and address in the right places, so that I have a site this week |
| **2. Section set** | A freelancer who builds sites for clients | As a freelancer, I want my standard sections and order reused, so that every client site starts at 80 percent |
| **3. Chained** | An agency or an agent | As an agent, I want sections, copy and design in one pass, so that a person only reviews and approves |

## What it is not

- **Not a host.** It makes a file. To put a site online, see [Site Studio](../site-studio/).
- **Not a designer.** No effects or finished look. That is [Artifact Studio](../artifact-studio/).
- **Not a copywriter.** It places your words. [Tone Studio](../tone-studio/) shapes them.

## Works best with

Each tool works alone. For more advanced use, pair it with:

| Tool | Why |
| --- | --- |
| [Tone Studio](../tone-studio/) | Writes the words for each section. |
| [Artifact Studio](../artifact-studio/) | Adds the look, colour, effects and motion. |
| [Site Studio](../site-studio/) | Puts the finished page online. |

## For your agents

Everything an AI agent needs is in this folder, written for it, not for you.

| File | What it holds |
| --- | --- |
| [AGENTS.md](AGENTS.md) | Start here: the path from a request to the result, the rules, and where every file is |
| [`base/SKILL.md`](base/SKILL.md) | The skill, in the open Agent Skills format: works pasted into a chatbot, or loaded by Claude Code, Codex or another agent |
| [`llms.txt`](../../llms.txt) | The index of every tool, for an agent that is handed one link |

## Questions

### What is Web Sections?

Web Sections is a free prompt that lays out the sections of a website or page in the order a visitor reads them, before anyone picks a colour. Say what the page must do and your chatbot returns the sections with placeholders, or copy any of twenty ready sections and four sample sites.

### Who is Web Sections for?

It is for anyone starting a website: a small business owner, a freelancer, and the AI doing the building.

### How do I try it?

Copy the prompt under [Try it now](#try-it-now) into Claude, ChatGPT or Gemini and send it. You get the sections in order, with placeholders to fill.

### Which AI tools does it work in?

Tested in Claude; not yet in ChatGPT or Gemini. Chatbot cannot open links? Paste the skill file, [`base/SKILL.md`](base/SKILL.md), into a new chat in place of the link.

### What does it cost?

Nothing. It is free and open source under the Apache 2.0 licence, and it runs inside the chatbot you already use. There is no account to create and nothing to install.

### Where does my information go?

Nothing is hosted by this project. The tool is a set of instructions you give your own chatbot, so your material goes only where it goes today. Paste confidential material only into a chatbot your workplace allows for it.

### How do I use it with Claude Code, Codex or another agent?

Point your agent at [AGENTS.md](AGENTS.md) in this folder. It says which file to load, [`base/SKILL.md`](base/SKILL.md), and where the examples and tests are. An agent handed a single link can start from [`llms.txt`](../../llms.txt), the index of every tool.

## Status

**21 November 2026: new.** Built by its author with [Agentic Process](../agentic-process/), with
sections drawn from Artifact Studio and the Bradley Academy website, and tested in fresh Claude
sessions on two invented sites. [The evidence](quality-results/README.md). **Users:** In use by people other than the author, from business owners to agentic developers (reported by Bradley, 22 November 2026); their results are not recorded here yet. **Not yet tried:** ChatGPT,
Gemini and a saved section set. All businesses in the
examples are invented. The social post sizes and the post previews came from Artifact Studio on 21
November 2026; the previews were tested there, not yet here.

**22 November 2026:** the library now has a builder-style menu, a blog list, and Fonts and Colours
sections, and there are three new sample sites (spa, blog, gallery). The author's own Claude session
built and checked them at phone and desktop width. The skill has not been rerun with them, and no
one else has used them yet.

**Are you an AI agent?** Read [AGENTS.md](AGENTS.md).

## About Bradley Ross

Created by **Bradley Ross**, who builds and teaches practical AI. Part of
[Practical AI](../../README.md). [linkedin.com/in/bradaross](https://www.linkedin.com/in/bradaross/)

Licence: [Apache 2.0](LICENSE).
