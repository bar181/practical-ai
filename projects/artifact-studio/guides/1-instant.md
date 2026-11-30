# Artifact Studio: instant artifact transformation

> Already have a page, a report or a deck in your chat? One message makes it look professionally designed. No setup, no sample data.

## See it first

![Before: an animated phone capture of a plain monthly update a chatbot made for an invented landscaping company, with a green header, a garden photo, four number boxes, a table, two bars and a note about a second van](../_build/img/enhance-before.webp) ![After: an animated phone capture of the same update after one message, with the garden photo as a slow pan and zoom, numbers that count up, a chart that draws itself and the van decision on its own screen](../_build/img/enhance-after.webp)

On the left, an update a chatbot made from a landscaping company's October numbers. On the right,
the same artifact after the prompt below, in one try. Every number, the photo and the October and
September switch are still there. The company and its numbers are invented.

## Try it now

1. Open the chat where your page, report or deck already is.
2. Copy the prompt below and send it there.
3. Read the page that comes back, then the short note under it.

```
Enhance my existing artifact using
Artifact Studio:
https://raw.githubusercontent.com/bar181/practical-ai/main/projects/artifact-studio/base/AI-INSTRUCTIONS.md
Preserve all existing information and
functionality. Add professional
photography effects, appropriate
animations, visual depth and improved
presentation. Update the artifact
directly.
```

No artifact in your chat yet? Paste a page's code, attach a file, or start with a page from your
notes: the [business guide](2-business.md#your-first-page-from-sample-notes) has a tested prompt.

## What comes back

The same artifact, redesigned. Your words, numbers, links and pictures stay as they were, and every
button, tab and form still works. Your own photos get the photography treatment; with no photos, the
page uses type, colour and drawn parts, never a stock picture.

Under the page you get a short note with four headings: **Chose**, **Assumed**, **Missing** and
**Check before sharing**. It says what changed.

## Check before you share

- Every number and name matches the original.
- Every button, tab and link still works.
- Nothing is on the page that was not there before.

## If something goes wrong

| You see | Do this |
| --- | --- |
| Code, not a page | Reply "show this as an artifact" in Claude, or "show it as a preview" in ChatGPT. Or save the code as a file ending in `.html` and double-click it |
| "I cannot open links" | Open [`base/AI-INSTRUCTIONS.md`](../base/AI-INSTRUCTIONS.md), copy all of it, and paste it in place of the link |
| Something is missing | Reply "You dropped [the item]. Put it back as it was." The guide treats every item as fixed |
| `[needs: ...]` on the page | That is a gap that was already in your page, now marked. Add the fact and ask again |

## Next

- Use it every week: the [business guide](2-business.md) sets it up once in your assistant.
- Build it into an agent: the [engineer guide](3-engineers.md).

---

**Artifact Studio guides:** Level 1, instant · [Level 2, business](2-business.md) · [Level 3, engineers](3-engineers.md) ·
[Back to the README](../README.md) · [On the website](https://bar181.github.io/practical-ai/tools/artifact-studio/#instant)
