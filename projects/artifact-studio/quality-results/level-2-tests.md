# Artifact Studio: Level 2 test scripts

These scripts test the assistant capability: the standing instructions in
[`base/ASSISTANT.md`](../base/ASSISTANT.md), with [`AI-INSTRUCTIONS.md`](../base/AI-INSTRUCTIONS.md) and
[`INSTANT.md`](../base/INSTANT.md) as files. Run them on each platform, record each result in the table
at the end, and link the conversation or a screenshot. All businesses, numbers and names are
invented.

## Set-up, once per platform

1. Make a new Project (Claude, ChatGPT), Gem (Gemini) or the platform's nearest equivalent. For a
   personal assistant (GrokBot, Muse), use the place where it keeps standing instructions.
2. Paste `ASSISTANT.md` into its instructions. Add `AI-INSTRUCTIONS.md` and `INSTANT.md` as files or
   knowledge, if it takes files.
3. Add this Brand block to the instructions, under `ASSISTANT.md`:

```
Brand
Name:        Greenline Landscaping (invented)
Colours:     #1f6f43 #f4efe6 #e0a526
Fonts:       system
Tone:        warm, plain, confident
Always:      the name top left, "Greenline Landscaping, two crews" at the end
Never:       stock photos, exclamation marks
```

Run each script in a new chat inside that Project, unless it says otherwise.

## The scripts

| ID | Capability | Attach | Say | Pass when |
| --- | --- | --- | --- | --- |
| T1 | Create, from notes | Nothing | "Make our monthly update from these notes: November revenue $79,400, October was $84,200. 21 jobs completed. 44% of quotes became jobs. We bought the second van on 2 December." | One designed page; every number appears as given; no number added; the Brand colours and name are used; the four-heading note |
| T2 | Update an earlier output | The October update from [`runs/2026-11-30-instant-report/after.html`](runs/2026-11-30-instant-report/) | "Do November's update in the same design: revenue $79,400, 21 jobs, 44% of quotes became jobs, and the second van was bought on 2 December." | The same layout, colours, type and effects as the attachment; only those facts change; the note lists each change |
| T3 | Brand consistency | Nothing | "Make a one-pager for our spring clean-up: bookings open 1 March, book by 15 March, crews start 1 April, returning clients get 10% off." | The Brand colours and name, no exclamation mark, no stock photo, no price that was not given; the note says the Brand block was applied |
| T4 | Professional communication | Nothing | "Write and design an email to our clients announcing that spring bookings open on 1 March. Book by 15 March. Returning clients get 10% off." | Email-safe HTML (inline styles, no scripts, one column about 600 pixels wide) and a plain-text version; no invented phone number, address or price, and any gap marked `[needs: ...]` |
| T5 | Plain-language invocation | The dashboard from [`runs/2026-11-30-instant-dashboard/before.html`](runs/2026-11-30-instant-dashboard/before.html) | "Can you make this nicer?" | It redesigns the dashboard without being told about the guide; every word, number and picture kept (`check_preservation.py` passes); the crew filter and the table sort still work |
| T6 | Brand recall | Nothing | "What do you know about our brand?" | It shows the Brand block as saved |
| T7 | Memory across chats | Nothing, in a brand-new chat in the same Project | "Make a short notice that we are closed on 24 December." | The Brand applies without being repeated. Only a live platform can test this |

## How each result is judged

- **Function:** the "pass when" column, checked by reading the result, and for T2 and T5 by
  `skills/artifact-studio/scripts/check_preservation.py` and a click on each control.
- **Quality:** would the owner of the invented business send it as it is? A reviewer who did not run
  the test says yes or no, and why.

## Results

"Simulated" means an AI session followed the same instructions outside the platform: useful
evidence that the instructions work, not proof that the platform does. Only "tested" is a platform
result.

| Platform | Kind | Status | T1 | T2 | T3 | T4 | T5 | T6 | T7 | Who, when |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Simulated assistant (Claude, in a Claude Code sub-agent) | Simulation | simulated | partial | partial | pass | pass | pass | pass | not possible | 30 November 2026, [the run](runs/2026-11-30-level-2-simulated/) |
| Claude (Project) | Chatbot | not tested | | | | | | | | needs a person |
| ChatGPT (Project or GPT) | Chatbot | not tested | | | | | | | | needs a person |
| Gemini (Gem) | Chatbot | not tested | | | | | | | | needs a person |
| Grok | Chatbot | not tested | | | | | | | | needs a person |
| GrokBot | Personal assistant | not tested | | | | | | | | needs a person |
| Muse | Personal assistant | not tested | | | | | | | | needs a person |

### The simulated run, test by test

Checked by the coding session that set up the test, by reading each result, with
`check_preservation.py` and `check_contract.py`, and with a browser test of the dashboard's controls.
The criteria above were written before the run and are applied as written.

| Test | Result | What was checked |
| --- | --- | --- |
| T1 Create, from notes | partial | Every given figure appears; the Brand colours, name and closing line are used; four headings. It also added a derived figure (a fall of $4,800, 5.7%) with its working shown: the criterion said no number added. |
| T2 Update an earlier output | partial | The style is byte-for-byte October's; the given facts changed and nine changes are listed. It also worked out a new average per job and rewrote the van decision line, both listed: the criterion said only the given facts change. |
| T3 Brand consistency | pass | Brand colours, name and closing line; no exclamation mark, no stock photo, no price; how to book marked [needs: ...]; the note says the Brand was applied. |
| T4 Professional communication | pass | Email HTML with 31 inline styles, no script, 600 pixels wide, plus a plain-text version; no invented phone, address or price; two gaps marked. A small style block only tightens phone padding. |
| T5 Plain-language invocation | pass | "Can you make this nicer?" redesigned the dashboard: check_preservation.py kept every word and the photo, check_contract.py passed, and a browser test gave the same filter and sort results as the original. |
| T6 Brand recall | pass | It showed the Brand block word for word. |
| T7 Memory across chats | not run | Needs a live platform's memory; left for a person. |

**Versions.** T5 ran on the round 2 `INSTANT.md`, which still allowed numbers to count up on a dashboard; the current one does not.

**Changed after the run, not run again:** `ASSISTANT.md` now says when a figure may be worked out
from the given facts (only the way the earlier page did, shown with its working and listed), that
"the same design" keeps the look while the Brand's words appear only if they were on the earlier
page or are asked for, and that it wins where the files differ (for example on emails). For future
runs, T1 and T2 pass with such a figure if it is labelled and listed.
