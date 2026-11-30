Here's a ready-to-paste Gist. I've set it up as two files: a `README.md` that explains the tool, and a `shift-swap-helper-prompt.md` holding the prompt itself. Your notes didn't include the prompt text, so I drafted one from your description. Swap in your own version if you have one.

---

**Gist description** (the one-line field at the top of the Gist):

> Shift swap helper: a free copy-and-paste prompt that turns a café or shop rota and staff swap requests into a table of agreed swaps, and flags any shift left without a key holder.

---

### File 1: `README.md`

```markdown
# Shift swap helper

A free prompt for small cafés and shops that sorts out shift swaps in a minute.

Paste in the week's rota and the swap requests from your staff group chat. You get back:

- a table of the swaps that were actually agreed (both people said yes), and
- a warning for any swap that would leave a shift without a key holder.

No app, no sign-up, nothing to install. It's just a prompt you copy into the AI chatbot you already use.

## Who it's for

Managers and owners of small cafés, shops and other small teams who run a weekly rota and handle swaps in a group chat (WhatsApp, Messenger, Slack and so on).

## How to use it

1. Open your AI chatbot (Claude, ChatGPT, Gemini, Copilot or similar) and start a new chat.
2. Copy the whole prompt from `shift-swap-helper-prompt.md` and paste it in.
3. Under **ROTA**, paste this week's rota. A copied table, a list or plain text is fine. Mark who holds a key, for example `Sam (key)`.
4. Under **SWAP MESSAGES**, paste the swap messages from your staff chat.
5. Send it, then read the table and any warnings.
6. Check the result against the original messages before you update the rota. The prompt helps you sort; you still make the call.

## What you get back

| Day | Shift | Original | Covering | Agreed by both? | Key holder still on shift? |
| --- | --- | --- | --- | --- | --- |
| Sat | 8am to 2pm | Alex | Jo | Yes | No: no key holder |

Plus a short list of:

- swaps that were asked for but not confirmed,
- anything unclear that you should check with staff.

## Has it been tested?

Lightly. So far it has been tried once, in Claude, on invented messages for a 9-person rota. In that test it caught one swap that would have left Saturday without a key holder.

It is written to work in any mainstream chatbot, but it has not yet been tested in others. If you try it, a comment below saying what worked and what didn't would really help.

## Privacy

Rotas and staff chats contain people's names and sometimes personal details. Before pasting, check your workplace rules and your chatbot's privacy settings. You can swap names for initials if you prefer.

## Made by

Priya at Cedar Lane Café.

## Licence

Free to use, share and adapt under the Apache License 2.0. See https://www.apache.org/licenses/LICENSE-2.0
```

---

### File 2: `shift-swap-helper-prompt.md`

```markdown
You are helping the manager of a small café or shop sort out shift swaps for the week.

I will give you two things:
1. ROTA: this week's rota. Staff marked "(key)" are key holders.
2. SWAP MESSAGES: messages from our staff group chat about swapping shifts.

Please do the following:

1. Read the swap messages and work out which swaps were actually agreed. A swap counts as agreed only if the person giving up the shift asked AND the person taking it clearly said yes. Do not guess.
2. Apply the agreed swaps to the rota.
3. For every shift in the updated rota, check there is at least one key holder on it.
4. Reply with:
   - A table of agreed swaps with these columns: Day | Shift | Original | Covering | Agreed by both? | Key holder still on shift?
   - A clear warning for every shift that would be left without a key holder, saying which swap caused it.
   - A short list of swaps that were requested but not confirmed.
   - A short list of anything unclear (for example, a message that could mean two different shifts) that I should check with the staff.
5. Only use the names, days and times that appear in what I paste. If something is missing or unclear, say so rather than filling it in.

ROTA:
[paste the rota here]

SWAP MESSAGES:
[paste the swap messages here]
```

---

### A few things to check before you publish

- **"(invented)" next to Priya and Cedar Lane Café.** I wasn't sure if that meant the name is a placeholder. If it is, replace the "Made by" line with the real credit you want, or remove it. If the café really is invented, it's worth saying so in the README so nobody goes looking for it.
- **"Our staff love it" and "works in every chatbot."** I left these out of the README because there's only one test so far, in one chatbot, on invented messages. Claims a reader can't check tend to put people off. Once real staff have used it, a short quote from one of them would work well. Once you've tried it in two or three other chatbots, you can name them under "Has it been tested?".
- **Public Gist.** Anyone with the link can see it, and public Gists show up in search. Don't include real rotas or real staff messages in it.
- **Licence file.** If you want it spelled out, add a third file called `LICENSE` with the full Apache 2.0 text from the link above.

Want me to write a short worked example to add as a third file, with an invented rota and chat messages showing the Saturday key-holder catch?
