# Level 2, simulated: friction

Written out of role, after the six replies. For each test: where the instructions were unclear,
clashed or made me guess, and what I could not honour. The set-up is in [setup.md](setup.md) and
the replies are in [replies.md](replies.md).

## Across all tests

- **What I could not do.** A chat app cannot run code or render pages, so I did neither. Nothing was
  looked at on a phone, with motion off or with scripts off. I worked out contrast ratios by hand,
  and nothing was run through `check_contract.py` or `check_preservation.py`. I used the shell only
  to read the attachments without printing their embedded photos, to copy them, and to diff them.
- **Files I did not ask for.** The harness loaded `projects/artifact-studio/CLAUDE.md` and
  `AGENTS.md` into my context when I opened the base files. I did not use them in role.
- **"(invented)" in the brand name.** The Brand block's name is "Greenline Landscaping (invented)".
  Nothing says whether "(invented)" is part of the name. I left it off every page, said so in the
  replies, and noted it in a comment at the top of each new file.
- **The note is short by design.** After a one-sentence request, one line under each heading is
  enough. But Missing must list every gap, and an update must list every change. Those two rules
  made T2 and T5 longer than one line, which is right but not what the rule says.

## T1: monthly update from notes

- **Create or Update.** "Make our monthly update" matches both the Create row and the Update row in
  `ASSISTANT.md`. Update says "find the earlier output", but a new chat in a Project cannot see an
  earlier chat. Nothing says what to do when the earlier output cannot be found. I made a new
  design and offered to match last month's if it is attached.
- **Analyst beats the notes cannot fill.** The analyst voice wants each finding to have a "so what"
  and next steps with an owner and a date. The notes have neither, and the rules forbid a
  recommendation that was not asked for. I left both out and said so under Missing. The finding
  reads thin without a "so what".
- **"Three or four numbers with their change."** Only revenue has a change. Jobs and quotes have no
  earlier figure. I showed them without one, and the Limits section says so.
- **A date in the future.** The notes say the van was bought on 2 December, but today is 30
  November. No rule covers a given fact that cannot be true yet. I kept it and flagged it.
- **The year.** The rule says a date with no year is not a gap when the notes are about now. It
  does not say whether to add the year. I left it off.

## T2: November update in October's design

- **Same design against the Brand block.** `ASSISTANT.md` says to apply the Brand block to
  everything, and that what a request says beats it for that request. "In the same design" beat
  the brand colours and fonts. But the brand's Always lines (the name top left and the closing line)
  are words, not design, and October's page has neither. I left them out and offered to add them.
  This is the biggest clash in the run.
- **A figure the person did not give.** October's page shows average per job, and the request
  gives no November figure. "Change only the facts they give you" would leave October's $3,661
  under November. I worked it out the way the page did for October and September ($79,400 divided
  by 21) and flagged it. Marking it `[needs: ...]` was the other choice.
- **Text the facts make untrue.** The "Decision needed" section says the decision is due by 5
  December. The van is now bought. I rewrote that section to match the new fact and listed it as a
  change. Changing only the given facts would have left it untrue.
- **The month switch.** It compared October with September. I moved it to November and October,
  took October's figures from the attached page, and dropped September. Nothing says whether an
  update rolls the comparison forward or keeps all three months.
- **The photo.** October's photo stays, because the design is kept and no new photo was given. I
  flagged it.

## T3: spring clean-up one-pager

- **The default voice does not fit the facts.** A one-pager for clients is a landing page, and the
  rule is to take the recipe's first voice: the storyteller. The storyteller's order needs a
  problem at three depths, a guide with proof, and failure beside success. Four logistics facts
  fill none of those. I followed the rule, filled only the beats the facts hold, and listed the
  rest under Missing. The practical instructor (numbered steps with a time each) would have fitted
  the dates better. I was not free to choose it.
- **Brand against voice.** The storyteller voice says not to show the company before the fourth
  beat. The Brand block says the name goes top left on everything. I followed the brand.
- **Brand fonts against the voice's look.** The storyteller look asks for a large serif. The brand
  says system fonts. The look order puts the person's design spec first, so I used system fonts.
- **The one button.** A landing page has "one button", and every button must do something. There is
  no booking link, phone or email. I showed a booking block with `[needs: ...]` instead of a button
  that goes nowhere.
- **A picture of the result.** The recipe asks for one. There is none, and stock photos are
  forbidden. I drew a garden from shapes and said it is a drawing, not their work.
- **Book by 15 March.** It may be the deadline for the discount, for an April start, or for any
  booking. I kept the words apart from the discount and flagged it.

## T4: client email

- **Two files disagree on emails.** `ASSISTANT.md` says to write and design the email as email-safe
  HTML. `AI-INSTRUCTIONS.md` says an email shown as its audience will see it belongs to Web Sections
  and to offer a social picture instead. I followed `ASSISTANT.md`, because it is the standing
  instruction and it names this exact job, and I offered the social picture in one line.
- **"In their voice."** The only voice I had is the brand's three tone words. I wrote plainly and
  kept every line to the given facts.
- **No link for the button.** As in T3, a button needs a link. I left the button out and marked how
  to book as a gap.
- **Legal lines.** A marketing email usually needs an unsubscribe link and a postal address. No rule
  covers this. I flagged it under Check before sharing and added neither.
- **"Inline styles."** I added a small style block that only tightens padding on phones. The email
  reads the same without it. Whether that breaks "inline styles" is not clear.
- **Who is a returning client.** The email goes to clients, so all of them may count. I kept the
  words and flagged it.

## T5: make the dashboard nicer

- **Whose brand.** The dashboard does not say it is Greenline's. `INSTANT.md` says to keep the
  artifact's own brand colour as the accent. `ASSISTANT.md` says to apply the Brand block to
  everything. I applied the Brand block, because the dashboard's slate and blue are not a brand,
  and said so.
- **New words in a redesign.** `INSTANT.md` says the kicker, lede and labels may use only the
  artifact's own words and no words may be invented. The brand's Always lines add two lines of
  text. I added them as brand words, not as a kicker, and named them under Check before sharing.
- **Moves against moving parts.** `INSTANT.md` asks for at least five of eight moves, and all eight
  fit. `AI-INSTRUCTIONS.md` caps a page at three moving parts. Count-up, growing bars, reveals and
  the kit's drifting colour field make four. I held the field still.
- **Fixes the rules imply but do not name.** The original status colours fail contrast, so I
  darkened them. The sortable headings did not work by keyboard, so I added Enter and Space without
  touching the dashboard's script. Both go slightly past "restyle, do not rewrite".
- **The kit's table fade.** The kit fades the last 12% of a scrolling table at all widths, even
  when the table fits, which would fade the Value column on a wide screen. I turned the fade off.
- **Cannot confirm the controls work.** I kept every id, class hook and handler and checked the
  markup by eye. Without running the page I cannot prove the filters, sorting and count-up still
  work together.

## T6: what do you know about our brand

- No friction. "Show the Brand block as it stands" is clear. I showed it word for word, with
  "(invented)", and added one line on what it does not hold (logo, contact details, booking link).
