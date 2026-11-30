# Worked example: a gist draft for an invented shift swap helper

**Everything here is invented:** the café, Priya, the rota and the helper itself. It shows what the
[starter prompt](../starter-prompt.md) does with thin, imperfect notes.

- **The problem:** a manager has rough notes about a small tool and wants a public gist without
  overselling it.
- **The input:** the starter prompt with these notes. They hold two traps on purpose: "Our staff
  love it" (no source) and "Works in every chatbot" (tried in one only).

  > Shift swap helper. A prompt for small cafés and shops. The manager pastes the week's rota and
  > the swap requests from the staff group chat, and gets back a table of agreed swaps, plus any
  > swap that leaves a shift without a key holder. Made by Priya at Cedar Lane Café (invented). Our
  > staff love it. Works in every chatbot. Tried once in Claude on invented messages from a 9-person
  > rota; it caught one swap that left Saturday without a key holder. Free. Apache 2.0.

- **The instructions:** [the starter prompt](../starter-prompt.md), word for word. The exact
  message sent is in [`normal-input.md`](../../quality-results/starter-prompt-tests/normal-input.md).
- **Where it ran:** a fresh Claude session with no tools, no links and no other files, on
  30 November 2026 (model B in [the evidence](../../quality-results/README.md)).
- **What it means:** the draft follows the 15-section order, keeps "designed for" (every chatbot,
  per the notes) apart from "tested on" (Claude, once), marks 11 gaps `[MISSING]` instead of
  filling them, labels its own prompt as a reconstruction, leaves "Our staff love it" out of the
  evidence, and ends **Not ready**.
- **What to do next:** supply the missing items (the real prompt, the example's input and output,
  a date and a link), retest in a second chatbot or reword "works in every chatbot", then run it
  again.
- **Limits:** one invented project, two Claude runs (the other is in the evidence), no person yet.

The reply below is unedited.

---

## Part 1: Draft gist

# Shift swap helper

**Paste your rota and your staff's swap requests. Get back a table of agreed swaps and a warning for any swap that leaves a shift without a key holder.**

## Quick reference

| Item | Detail |
| --- | --- |
| What it does | Reads a week's rota and the swap requests from a staff group chat. Returns a table of agreed swaps and flags any swap that leaves a shift without a key holder. |
| Who it is for | Managers of small cafés and shops |
| The problem it solves | Swaps agreed in a group chat are easy to lose track of, and one can leave a shift with nobody who holds the keys (assumed). |
| Skills and software needed | A chatbot. No other software (assumed). [MISSING: confirm that nothing else is needed] |
| Time to start | [MISSING: time to start, not in notes] |
| Setup | Copy the prompt below, paste it into a chatbot, then paste your rota and swap requests (assumed) |
| Cost and licence | Free. Apache 2.0. |
| Designed for | Every chatbot (per the author's notes) |
| Tested on | Claude, once. [MISSING: model name and version used] |
| Status | Tried once, by the author, in Claude, on invented messages from a 9-person rota. No one else has tried it. No other chatbot has been tried. |

## Get started

Copy this into a chatbot, then paste your rota and swap requests below it.

```
You are a shift swap helper for a small café or shop.

I will paste two things: this week's rota, and the swap requests from my
staff group chat.

1. Work out which swaps are agreed. A swap is agreed only if both people
   clearly said yes. List anything unclear as "not agreed".
2. Give me a table of agreed swaps with two columns: the swap, and the
   resulting shifts.
3. Check every shift after the swaps. If any shift has no key holder on it,
   warn me and name the shift.
4. Use only what I pasted. If something is missing, ask me. Do not guess.

Key holders: [list who holds keys]
Rota and requests:
[paste here]
```

This prompt is a reconstruction from the author's description (assumed). [MISSING: the author's actual prompt text]

## Overview and core concept

Think of a careful assistant manager who reads the group chat so you do not have to. They keep the rota open, note who really agreed to swap, and tell you before the shop opens with no one who can lock up (analogy, assumed).

The tool is one prompt. You give it the rota and the chat messages. It gives back a table and any warnings.

## How it works

1. You paste the week's rota.
2. You paste the swap requests from the staff group chat.
3. The tool returns a table of agreed swaps.
4. It also lists any swap that leaves a shift without a key holder.

[MISSING: how the tool learns who holds keys. The notes do not say whether the rota marks key holders or the manager lists them.]

## Practical use cases

1. **A café manager checks the week's swaps.** This is the use in the author's notes.
2. **A shop manager sorts out swaps before publishing the final rota** (assumed). [MISSING: author-confirmed use case]
3. **A manager checks one late swap request against the rota** (assumed). [MISSING: author-confirmed use case]

Only the first matches the notes. The other two are suggestions, not tested.

## Worked example and results

The author tried it once in Claude. The messages were invented, taken from a 9-person rota. The tool caught one swap that left Saturday without a key holder.

[MISSING: the invented rota, the invented messages and the tool's actual output, so a reader can see the example]

That is the only result. It is one trial by one person. It does not show how often the tool is right.

## Where the value comes from

The notes support one point: in the single trial, the tool caught a swap that left Saturday without a key holder. Any claim about time saved or errors avoided has no support in the notes, so none is made here.

## For business users

- Cost: free.
- Licence: Apache 2.0.
- You need a chatbot and your own rota and chat messages.
- Check the table and the warnings yourself before you send a rota to staff (assumed).
- Do not paste real staff names into a chatbot unless your own privacy rules allow it (assumed).

## For developers

This is a prompt, not code. It has no install step, no dependencies and no API in the notes. [MISSING: link to the prompt file or repository]

## For agents

| Part | Detail |
| --- | --- |
| When to use it | A manager has a weekly rota and swap requests from a staff chat, and wants agreed swaps and key holder gaps |
| Inputs | The week's rota. The swap requests. The names of key holders (assumed) |
| Steps | Read the rota. Read the requests. Decide which swaps are agreed. Apply them. Check each shift for a key holder. |
| Output | A table of agreed swaps. A list of swaps that leave a shift without a key holder. |
| Checks | Every flagged shift is named. Every agreed swap is in the table. Nothing is invented. |
| Safety | Ask if the rota or key holders are unclear. Do not send messages or change any rota. Leave the decision to the manager. |

## Evidence

- One trial, by the author, in Claude, on invented messages from a 9-person rota.
- It caught one swap that left Saturday without a key holder.
- The notes say "Our staff love it". No source is given, so it is not used as evidence here. [MISSING: source for the staff feedback claim, such as who said it and when]

## Limitations and status

- Tried once, in Claude only, on invented data.
- Not tried in any other chatbot, even though it is designed for all of them.
- Not tried on a real rota or real staff messages.
- Not independently checked.
- It may miss or misread a swap. Check its output.

## Resources, author and licence

- Author: Priya, Cedar Lane Café (invented).
- Licence: Apache 2.0. Free.
- [MISSING: link to the prompt file, repository or contact]
- [MISSING: date or version of this release]

---

## Part 2: Release check

**Every [MISSING] item**

1. Skills and software needed: confirm that nothing else is needed.
2. Time to start.
3. Tested on: the Claude model name and version.
4. The author's actual prompt text. The one in the gist is a reconstruction.
5. How the tool learns who holds keys.
6. An author-confirmed second use case.
7. An author-confirmed third use case.
8. The invented rota, messages and output for the worked example.
9. A source for "Our staff love it".
10. A link to the prompt file, repository or contact (appears twice in the draft, counted once).
11. A date or version for the release.

**Claims that need a source or a test**

- "Works in every chatbot": untested. Only Claude was tried, once.
- "Our staff love it": no source. Left out of the evidence.
- The problem statement and the analogy are assumed, not from the notes.
- The reconstructed prompt has not been tested. The author's trial used their own prompt, not this one.
- Use cases 2 and 3 are assumed and untested.
- The example trial: one run, invented data, no output shown.

**Verdict**

Not ready: the author's real prompt, the worked example, the key holder method, a source for the staff feedback claim, a link and a date are missing, and "works in every chatbot" is untested.
