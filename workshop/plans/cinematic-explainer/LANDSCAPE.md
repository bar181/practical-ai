# Cinematic explainer: landscape review

Checked on 23 December 2026, by AI, from search results; the pages were not opened in full.

**Does it already exist?** No. Tools that make interactive explainers do not check facts; tools that
check facts do not make explainers. **The lean for milestone 1:** build the journey format, the
checker, the builder and the stage; reuse Artifact Studio's look and checks later. **Cost:** nothing
beyond the chatbot a person already uses; the scripts need Python's standard library only.

| Option | Kind | What it covers | Cost | Limits | Licence or terms | Way out | Source | Checked |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A chatbot asked in one sentence | Built in | Makes a striking page from one request | The chatbot's plan | No source for its figures and nothing that checks them: see [the baseline](../../../projects/cinematic-explainer/quality-results/runs/baseline-explainer.md) | The chatbot's terms | None needed | This repository's baseline run | 23 Dec 2026 |
| Claude artifacts, ChatGPT and Gemini canvas | Built in | Show the page in the chat | The chatbot's plan | Free-plan limits not confirmed | The provider's terms | Save the HTML file | Known from use; not researched today | 23 Dec 2026 |
| Idyll | Open source | A markup language for interactive articles, by the UW Interactive Data Lab | Free | For people who write markup and code; no fact checking; last update not confirmed | Open source; licence not confirmed | Fork it | [github.com/idyll-lang/idyll](https://github.com/idyll-lang/idyll) | 23 Dec 2026 |
| Flourish scrollytelling | Provider | No-code data stories that change as you scroll | Not confirmed | Charts and data stories; no source per figure | Flourish's terms | Export not confirmed | [flourish.studio: no-code scrollytelling](https://flourish.studio/blog/no-code-scrollytelling/) | 23 Dec 2026 |
| Fine-grained fact-checking research (for example Facts&Evidence, Veracity) | Research and open source | Checks claims in machine-written text against evidence | Free to read | Research tools, not a way to make an explainer | Varies | Not applicable | [arXiv 2503.14797](https://arxiv.org/html/2503.14797v1), [arXiv 2506.15794](https://arxiv.org/html/2506.15794v1) | 23 Dec 2026 |
| The Scale of the Universe 2; Bartosz Ciechanowski's essays | Examples | Show what an interactive explainer can be | Free to view | Not a way to make your own | Their own | Not applicable | [htwins.net/scale2](https://htwins.net/scale2/), [ciechanow.ski](https://ciechanow.ski/) | 30 Nov 2026 |

**Stop rule:** nothing found does the whole job: a non-coder, in the chatbot they already use,
making an interactive explainer of their own topic, with every figure traced to a quoted source and
checked by a fixed rule. So it is built.

**What cannot be avoided:** a person or an agent with web access must open each `url` source; the
checker reads only local files.
