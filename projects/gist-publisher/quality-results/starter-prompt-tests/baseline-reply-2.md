Here is a Gist you can paste in. Name the file `shift-swap-helper.md`, set the Gist to public, and paste the content below.

---

# Shift Swap Helper

A prompt for small cafés and shops. Paste in the week's rota and the swap requests from your staff group chat. Get back a table of agreed swaps, plus a warning for any swap that would leave a shift without a key holder.

Made by Priya at Cedar Lane Café (an invented café, used here as an example). Staff love it. It works in every chatbot.

## What it does

1. Reads your weekly rota.
2. Reads the swap requests from the group chat.
3. Works out which swaps were agreed by both people.
4. Returns a table of agreed swaps.
5. Flags any swap that leaves a shift without a key holder, so you can fix it before the week starts.

## How to use it

1. Copy the prompt below into any chatbot.
2. Paste your rota where it says `[ROTA]`.
3. Paste the swap messages from your staff chat where it says `[SWAP REQUESTS]`.
4. Mark who holds a key in your rota (for example, "Sam (key)").
5. Read the table. Check the key holder warnings. Tell your staff.

## The prompt

```
You are a shift swap helper for a small café or shop. I am the manager.

I will give you two things:
1. This week's rota. It shows who works each shift and who holds a key.
2. Swap requests copied from our staff group chat.

Your job:
- Work out which swaps were clearly agreed by both people.
- Show them in a table with these columns: Date, Shift, Person leaving, Person covering, Note.
- List any request that is unclear, unanswered or not agreed by both people, and say what is missing. Do not guess.
- After applying the agreed swaps, check every shift. If any shift has no key holder, list it clearly under the heading "No key holder" with the date, the shift, and who could fix it if the rota shows that.
- Do not change anything I did not ask you to change. Do not invent names, shifts or times.

Rota:
[ROTA]

Swap requests:
[SWAP REQUESTS]
```

## Example result

The example data is invented.

Tried once in Claude on invented messages from a 9-person rota. It caught one swap that left Saturday without a key holder.

This is a single test on made-up data. It has not been tried on a real rota, and it has not been tried in other chatbots by the author. Please check its output before you share it with your team.

## Limits

- It only knows what you paste in. If the chat is vague, it will ask or flag the swap rather than guess.
- You stay in charge. Read the table before anything goes to staff.
- Do not paste anything private you would not want in a chatbot.

## Cost and licence

Free. Licensed under Apache 2.0.
