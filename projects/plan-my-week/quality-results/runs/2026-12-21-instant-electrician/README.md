# How these runs were made: a week with Christmas Day in it

Level 1, 21 December 2026, on a sixth week. Everyone in it is invented.

- **The message** was written by a separate Claude session that opened no files and never saw the
  instructions. It was asked for an ordinary job not used before, sent on a Sunday evening. It chose an
  electrician. Nobody mentioned a holiday to it. The builder added the README's prompt above the
  message and changed nothing in it.
- **The date** given to every run was Sunday 20 December 2026, in the UK, so the week planned is Monday
  21 to Friday 25 December.
- **Each run** was one fresh Claude subagent playing a chat app that cannot draw, told to read only the
  message and the page, and to run no code. The repository's `CLAUDE.md` and `AGENTS.md` were in its
  context and it was told to set them aside. `reply.md` and `note.md` are its own, unedited.
- **`before-1` and `before-2`** used the 15 December text. **`after-1` and `after-2`** used the text with
  the public holiday rule, which is the text now in `base/INSTANT.md`.

## What it found

| | before-1 | before-2 | after-1 | after-2 |
| --- | --- | --- | --- | --- |
| Christmas Day counted as free | 6 h 50 | 6 h 50 | none | none |
| Free hours in the headline | 19 h | 19 h | 13.5 h | 15 h |
| The VAT return, due Friday, is finished | Friday, Christmas Day | Wednesday | Wednesday | Wednesday |
| Items kept | 14 of 14 | 14 of 14 | 14 of 14 | 14 of 14 |
| `check_plan.py --strict` | exit 1 | exit 1 | exit 0 | exit 0 |

Both "before" replies said that Friday was Christmas Day, and both still planned work on it. Their
notes say why: "The page says nothing about public holidays." The instructions told the model to use the
hours the person gave, and it did.

## A comparison nobody planned

Two sessions were first asked to answer the same message by opening the link themselves. The link was
not opened: this environment asks a person to approve each new address, and nobody was there. Both
said so and answered with no instructions at all. **Both left Christmas Day out of the free hours.** On
this one point a plain chatbot did better than the tool did before the fix. They did not state one
figure for the hours over, or give a draft message for each task that did not fit. Their replies were
seen by the builder only and are not saved here, so treat this as a note, not as evidence.

The separate check is [`../2026-12-21-function-check/results.md`](../2026-12-21-function-check/results.md).
