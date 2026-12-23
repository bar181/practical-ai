# Cinematic Explainer: Instant cinematic explainer

> One message, one playable page, and every figure shows where it came from.

## Try it now

1. Open Claude, ChatGPT or Gemini: an assistant that can show a web page (a Claude artifact, or a canvas).
2. Paste your notes or a process first if you want the explainer made from them. Otherwise just name a topic.
3. Copy the prompt below, fill in the brackets and send it.

```
Make a cinematic explainer with this guide:
https://raw.githubusercontent.com/bar181/practical-ai/main/projects/cinematic-explainer/base/INSTANT.md
About: [your topic, or "the notes above"]
For: [who will watch it]
```

## What comes back

A page with a title screen and Play. Each stop has a picture drawn in code, a headline figure, a
comparison and a caption, and the camera moves between stops. Press F, or the "facts behind this
stop" button, to see every figure with the words it was quoted from. The footer counts the figures
on screen and how many are backed by a quoted fact. Under the page, a short note says what was
chosen and what is still open.

Recorded runs, unedited: [invented coffee shop notes](../quality-results/runs/level-1-run-1.md) and
[a topic with real figures](../quality-results/runs/level-1-run-2.md).

## Check before you use it

- Every figure marked "Not yet checked": find its source, or take it out.
- Every comparison: some are judgements ("about as long as a coffee"), not facts.
- Your own figures: the quotes come from what you pasted, so a mistake in your notes is kept.
- Play it once on a phone and once with the keyboard.

## If something goes wrong

| You see | Do this |
| --- | --- |
| "I cannot open links" | Open [`INSTANT.md`](../base/INSTANT.md), copy all of it, and paste it in place of the link |
| Code, but no page | Ask "show it as an artifact" (Claude) or "open it in canvas" (ChatGPT, Gemini), or save the code as `explainer.html` and open it in a browser |
| Many "Not yet checked" figures | Ask "open a source for each figure marked Not yet checked and quote it", or paste your own source |
| A picture that does not read | Ask "redraw the picture for stop 4 so a newcomer recognises it" |

---

**Cinematic Explainer guides:** Level 1, instant · [Level 2, business](2-business.md) · [Level 3, engineers](3-engineers.md) ·
[Back to the README](../README.md)
