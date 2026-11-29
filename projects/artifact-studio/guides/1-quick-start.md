# Artifact Studio: quick start

> See what it does, then make your first page in a few minutes. No setup and no design skill.

## See it first

![Without Artifact Studio: an animated phone capture of a plain white document titled AI as a Smart Intern, with headings, bullet lists and two small tables](../_build/img/before-plain.webp) ![With Artifact Studio: an animated phone capture of the same lesson as a designed page, with a robot clip, frosted cards over painted scenes and the word Launch filled with a picture](../_build/img/scroll-lesson.webp)

One lesson, written once for a client's course. On the left is what a chatbot gives you by default.
On the right is the same content through Artifact Studio. The facts are the same.

Open the finished pages:
[the lesson](https://bar181.github.io/practical-ai/artifact-studio/base/examples/before-after/2-teacher.html)
and [the same lesson as a story](https://bar181.github.io/practical-ai/artifact-studio/base/examples/before-after/3-story.html).

## Make your first page

1. Copy the prompt below.
2. Paste it into your chatbot and send it. Keep the sample notes for your first try.
3. Read the page that comes back.

```
Make my information look stunning. Use
the Artifact Studio design guide at
https://raw.githubusercontent.com/bar181/practical-ai/main/projects/artifact-studio/base/AI-INSTRUCTIONS.md
Make it a scrolling keynote page: huge
numbers that count up, a chart that
draws itself as I scroll, and my photo
as a slow pan and zoom. No photo? Use a
line drawing that draws itself.

My information:
- We are a landscaping company with
  two crews
- October revenue $84,200.
  September was $71,500
- Jobs completed: 23 in October,
  19 in September
- Quotes that became jobs: 46%,
  up from 38%
- Need to decide about a second van
  by 5 December

Who reads it: my business partner,
on her phone.
```

It works without a photo. Attach one of your own and the page opens on it.

## What comes back

![The page the prompt made, as an animated phone capture: a garden picture in a slow pan and zoom under the words Two crews, October revenue counting up to 84,200 dollars, a bar chart against September, 23 jobs, 46 percent of quotes won and the van decision due 5 December](../_build/img/example-tryit.webp)

A scrolling page like [this one](https://bar181.github.io/practical-ai/artifact-studio/try-it-keynote.html).
A fresh Claude session made it from this prompt and one photo, in one try, unedited. The
landscaping company and its numbers are invented.

Under the page you get a short note with four headings: **Chose**, **Assumed**, **Missing** and
**Check before sharing**.

## Make it yours

Swap the sample notes for your own. Then change the page in one sentence:

- `Now tell it as a story`
- `Fill the word October with my photo`
- `Show it as a keynote deck`

## Check before you share

- Every number matches your notes.
- Nothing is on the page that you did not write.
- The headline says what you want the reader to take away.

## If something goes wrong

| You see | Do this |
| --- | --- |
| Code, not a page | Reply "show this as an artifact" in Claude, or "show it as a preview" in ChatGPT. Or save the code as a file ending in `.html` and double-click it |
| "I cannot open links" | Open [`base/AI-INSTRUCTIONS.md`](../base/AI-INSTRUCTIONS.md), copy all of it, and paste it in place of the link |
| `[needs: ...]` on the page | That is a gap in your notes, marked and not guessed. Add the fact and ask again |

## Next

- [Business guide](2-business.md): six everyday jobs, step by step.
- [Engineer guide](3-engineers.md): the skill and the MCP server, for coding agents.

---

**Artifact Studio guides:** Quick start · [Business guide](2-business.md) · [Engineer guide](3-engineers.md) ·
[Back to the README](../README.md) · [On the website](https://bar181.github.io/practical-ai/tools/artifact-studio/#quick-start)
