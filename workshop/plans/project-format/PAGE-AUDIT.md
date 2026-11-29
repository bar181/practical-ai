# The pilot page, audited: search, AI search, accessibility, design and copy

Five audits of the Artifact Studio page on Bradley Academy and its README, run on 29 November 2026
with the design, marketing and web skills installed for this repository. Each finding says what was
done about it. Use the tables as the checklist when the next project is moved.

**In short:** the page had four real problems. Its title was too long, it had no structured data,
its share picture was an avatar, and its first screen loaded 1.9 megabytes of looping pictures that
could not be paused. All four are fixed. What is left is for the owner or for every page at once.

## 1. Search

No search tool was connected, so there is no data on how often a phrase is searched. The phrases
below are what a business user would plausibly type; treat them as guesses, not measurements.

| Check | Before | Now |
| --- | --- | --- |
| Title | 87 characters, the name first | 60: "Artifact Studio: designer-quality AI reports from your notes" |
| Description | 144 characters, no next step | 153, with the chatbots named and one action: "Copy one prompt and see the result in a minute" |
| Main heading | The name alone | The name and the promise in one heading, written once |
| First 100 words | The promise, with no chatbot named | The promise, then "Paste your notes into Claude, ChatGPT or Gemini" |
| Structured data | None on any tool page | `SoftwareApplication` and `BreadcrumbList` on all sixteen tool pages: what it is, that it is free, the licence, who made it. No ratings or counts, because there are none |
| Share picture | The author's avatar, small | A 1200 by 630 card made from the README hero |
| Picture sizes | 6 of 20 pictures with no width and height | All sized, so nothing shifts as the page loads |
| First-screen weight | Two looping pictures, 1.9 MB | Two stills, 52 KB together, then two videos, 0.6 MB together in WebM |
| Text without script | Every tab is in the page | The same: 2,768 words |
| Address, sitemap, robots | Clean | Unchanged |

**Phrases to cover, in plain words on the page:** make an AI report look professional; turn notes
into a presentation with Claude or ChatGPT; a design prompt for Claude artifacts; a one-page report
template for a chatbot. The page now says "Claude, ChatGPT or Gemini", "page, deck or report" and
"designed" in its first two lines. Nothing was stuffed in.

**Left to do**

| What | Who | Why |
| --- | --- | --- |
| Set the repository's website link, topics and social preview on GitHub | The owner | GitHub search reads only the name, the description and the topics. The share card is ready: `projects/artifact-studio/_build/img/social-card.png` |
| Give the other fifteen tool pages a title and description of their own | With each move | They still use the name alone as the title |
| Publish on `bradley.academy`, then check Search Console | The owner | A site's own domain is where its standing builds |

## 2. AI search

The rule for this audit: make the page easy to find, read and quote correctly. Nothing here tries
to change what an assistant recommends.

| Check | Result |
| --- | --- |
| Crawlers allowed | Yes. `robots.txt` allows every crawler, so ClaudeBot, GPTBot and PerplexityBot are not blocked |
| Readable without script | Yes. Every page is pre-rendered and every tab is in the HTML |
| `llms.txt` | Present at the site root and in the repository, built from the READMEs. Google ignores it; keep it for an agent that is handed the link |
| Structured data | Added: see above |
| Facts stated plainly, in one place | Price, licence, which chatbots and what it does not do are each one short answer under Questions |
| Presence off the site | The GitHub repository. Its own fields are not filled in yet |
| What an assistant says when asked | Not tested. One run proves little, and results change from run to run |

One study found that specific numbers, quotations and citations helped a page in a generative
engine. The page keeps its checked specifics: the invented figures in the example, and the link to
what was checked.

## 3. Accessibility, WCAG 2.1 AA

An automated scan (axe-core) of every tab at phone and laptop width, then the checks a scan cannot
make. No screen reader was used.

| Finding | Criterion | Severity | Done |
| --- | --- | --- | --- |
| The two captures on the first screen looped for ever with no way to stop them | 2.2.2 Pause, stop, hide | Major | Fixed. They are videos now, with one "Pause the demo" button. A reader who asks for less motion gets stills and a "Play the demo" button |
| Lower on the page, captures also looped | 2.2.2 | Major | Fixed for the four long captures: each is a video that waits to be played. One short looping picture remains, in the business guide and the Examples tab |
| The header link's label did not include its visible words | 2.5.3 Label in name | Serious, on every page | Fixed in the site header |
| Guide tables were all labelled "Table" | 1.3.1 | Minor | Fixed. Each is named by its column headings |
| The main heading was the name only | 2.4.6 Headings | Minor | Fixed |

| Checked | Result |
| --- | --- |
| Automated scan, five tabs, two widths | No violations left |
| Keyboard | Every control is reached in reading order and shows a focus ring |
| Touch targets | Buttons, tabs, links in lists and folded answers are at least 44 pixels tall |
| Reflow at 320 pixels | No sideways scrolling in any tab |
| Motion | Nothing moves by itself for a reader who asks for less motion |

| Colour pair | Ratio | Needs |
| --- | --- | --- |
| Body text, ivory on velvet | 16.0 to 1 | 4.5 |
| Secondary text, dim ivory on velvet | 10.5 to 1 | 4.5 |
| Labels and status, brass on velvet | 9.0 to 1 | 4.5 |
| Button text, velvet on ivory | 16.0 to 1 | 4.5 |
| Rules and link underlines, crimson on velvet | 4.1 to 1 | 3 |

## 4. Design critique

**First two seconds.** The eye goes to the headline, then to the lit phone. The page says what it
is and shows what you get before any scrolling. That was the aim.

| Finding | Severity | Done |
| --- | --- | --- |
| "What you get" was three lines of text | Moderate | Each outcome now has a picture that proves it. The second shows the two gaps the tool marked and did not fill |
| The headline broke after "Designer-" | Minor | A hyphenated word now stays on one line |
| The switch sat under the wrong screen on a laptop | Minor | The controls line up under the two screens |
| The buttons were below the fold on a phone | Moderate | They sit above the demo; name, promise, both buttons and both screens fit the first screen |
| Nothing moved with intent | Minor | One opening: the promise rises word by word, then the designed screen lights up. The screens are never hidden while it plays |

**What works well:** one promise, one primary action, a real result. The site's own look carries
through: velvet, ivory, brass and the title face.

**Still open:** the page has no proof from other people. That is the owner's choice for now.

## 5. Copy

| Element | Words | Why |
| --- | --- | --- |
| Promise | Designer-quality reports, made by you. | Unchanged. It is the name the tool is known by |
| Line under it | Paste your notes into Claude, ChatGPT or Gemini. Get back a page, a deck or a report that looks designed. | What goes in, where, and what comes out |
| First button | Copy the prompt | A verb and its object. After it: "Copied. Paste it into your chatbot." |
| Second button | See the prompt | Says what happens. It replaced "Read it first" |
| Demo labels | Without Artifact Studio, With Artifact Studio | The same two words everywhere |
| Demo control | Pause the demo, Play the demo | The button names what it will do |
| Guides | Quick start, Business guide, Engineer guide | Each with who it is for and where they work |
| Status | In use. Tested in Claude so far. | Short, and true |

## The tools used

| For | Skill or tool |
| --- | --- |
| Layout, type and motion | `frontend-design`, and Artifact Studio's own effects index for the film-style opening |
| Copy | `design:ux-copy` |
| Critique | `design:design-critique` |
| Accessibility | `design:accessibility-review`, with axe-core in a headless browser |
| Search | `marketing:seo-audit` |
| AI search | `small-business:seo-ai-visibility` |
| Video and loading | `modern-web-guidance`, its guide on loading video |
| Layout of skills and plugins | The Agent Skills specification, the Claude Code plugin reference and the Codex skills page, read on the day |

The motion plugin for making videos was not used. The captures are recordings of real pages, which
is the point of them; ffmpeg turned them into video.
