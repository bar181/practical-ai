# AI Films: A film from one message

> Name a topic or a story, and watch it play with a narrator, captions and music. No setup.

## Try it now

1. Open Claude, ChatGPT or Gemini.
2. Copy the prompt below. Replace the words in brackets with your topic or story, and who will watch it.
3. Send it. The film plays in the chat. Press Play, then turn on Narration and Music if you want them.

```
Make me a short film with AI Films:
https://raw.githubusercontent.com/bar181/practical-ai/main/projects/ai-films/base/INSTANT.md
About: [a topic to explain, or a story
to tell, and who will watch it]
Show it as an interactive page I can
play here.
```

Some ideas for the last lines: "the water cycle, for a class of ten-year-olds", "how a parcel gets
from our warehouse to a customer, for new staff", "a story about a shop owner who learns to ask for
help, for a team meeting".

## What comes back

A film of six to twelve scenes, one to two minutes long. Each scene is a picture that moves, with a
title card and a caption. A narrator reads each scene in one of your device's own voices once you
turn it on, and music composed in the page plays once you tap. Under the film, a short note: the
shape it chose (an explainer or a story), the scenes in one line each, and for an explainer, every
fact to check. In the test runs, a fresh AI session made [a water-cycle explainer](../quality-results/runs/2026-12-01-instant-explainer/),
[a story about a bakery](../quality-results/runs/2026-12-01-instant-story/) and
[a shop's returns process](../quality-results/runs/2026-12-01-instant-gaps/), each from one message.

Two finished films show what the method can do:

![Cosmic Zoom, the science film: Earth at ten to the seven metres, with its card and caption](../_build/img/cosmic-zoom.webp)

- [Cosmic Zoom](https://bar181.github.io/practical-ai/ai-films/cosmic-zoom/): an explainer, 38 steps from the Planck length to the edge of the observable universe.
- [Save the Cat, the meta-movie](https://bar181.github.io/practical-ai/ai-films/save-the-cat/): a story film that teaches the fifteen story beats by acting them out.

## Check before you use it

- **The facts.** Read the fact list. Anything marked "check" needs a source before you teach from it.
- **The names.** A story's characters are invented. Make sure none is a real person by accident.
- **The sound.** Narration uses your device's voices, so it sounds different on a phone and a laptop.

## If something goes wrong

| You see | Do this |
| --- | --- |
| "I cannot open links" | Open [`INSTANT.md`](../base/INSTANT.md), copy all of it, and paste it in place of the link |
| Code, not a film | Reply "show this as an artifact" in Claude, or "show it as a preview" in ChatGPT. Or save the code as `film.html` and double-click it |
| No narrator voice | Your device has no English voice installed, or the chat app blocks speech. Save the film as `film.html` and open it in your browser |
| It looks like slides | Reply "make every scene a moving picture, drawn in SVG, not text on a slide" |

---

**AI Films guides:** Level 1, instant · [Level 2, business](2-business.md) · [Level 3, engineers](3-engineers.md) ·
[The story guide](story.md) · [Back to the README](../README.md)
