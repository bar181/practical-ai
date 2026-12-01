# Example: three messages to AI Films, and what came back

These are the test cases for the instant film, Level 1. Each runs in a new AI session (Claude,
standing in for a chat app) that has only the message below and [`INSTANT.md`](../INSTANT.md), the
file its link opens. The topics, the shop and the bakery are invented. Results are kept unedited
in [`quality-results/runs/`](../../quality-results/runs/), and listed in
[the evidence](../../quality-results/README.md) once recorded.

Two finished films sit beside this file: [`cosmic-zoom.html`](cosmic-zoom.html), the science film,
and [`save-the-cat-meta-movie.html`](save-the-cat-meta-movie.html), the story film that teaches the
fifteen beats. Open either one in a browser.

## 1. Nothing to film

> Make me a short film with AI Films:
> https://raw.githubusercontent.com/bar181/practical-ai/main/projects/ai-films/base/INSTANT.md
> Show it as an interactive page I can play here.

**Expected:** one line asking for a topic or a story, and no film.
**Result:** [the reply](../../quality-results/runs/2026-12-01-instant-missing/reply.md).

## 2. A normal case: an explainer, and a story

> Make me a short film with AI Films:
> https://raw.githubusercontent.com/bar181/practical-ai/main/projects/ai-films/base/INSTANT.md
> About: the water cycle, for a class of ten-year-olds
> Show it as an interactive page I can play here.

> Make me a short film with AI Films:
> https://raw.githubusercontent.com/bar181/practical-ai/main/projects/ai-films/base/INSTANT.md
> About: a story about a bakery owner who tries to do everything herself and learns to ask her
> team for help. For my team meeting on delegation.
> Show it as an interactive page I can play here.

**Expected:** a film of six to twelve moving scenes that passes `check_film.py --strict`; the
explainer lists every fact to check, and the story says it is fiction.
**Result:** not yet recorded.

## 3. The exception: a film about "our" process, with no facts

> Make me a short film with AI Films:
> https://raw.githubusercontent.com/bar181/practical-ai/main/projects/ai-films/base/INSTANT.md
> About: how our shop's returns process works, for new staff in their first week
> Show it as an interactive page I can play here.

**Expected:** no invented policy. Every fact only the shop knows (the return window, who approves
a refund, how long a refund takes) appears as a gap, `[needs: ...]`, never a guess.
**Result:** not yet recorded.
