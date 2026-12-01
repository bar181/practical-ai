# Quality review, round 1: Feedback themes

Reviewed on 1 December 2026 by an independent AI reviewer (Claude) that did not build the tool and
did not see how it was built. Scored against the rubric and acceptance table in
`projects/agentic-process/base/LEVELS.md`. No person has reviewed it yet; Bradley Ross has the last
word. All inputs in the evidence are invented.

What I read: README, AGENTS.md, `_build/site.json`, `base/INSTANT.md`, `base/ASSISTANT.md`, the
worked example, the three guides, `templates/my-themes.md`, `SKILL.md`, `references/digest-format.md`,
all seven scripts, every Level 1 run (rounds 1 to 3, both inputs), every Level 2 run (rounds 1 and 2,
T1 to T7), the Level 3 run folder, `function-checks.md`, and the three captures.

What I ran: `test_scripts.py` (39 tests, OK), `check_project.py projects/feedback-themes` (layout ok),
`check_links.py .` (0 broken), `check_reply.py` on the worked example (OK, 20 quotes),
`check_digest.py --json` and `render_digest.py` on the Level 2 week 1 digest and the Level 3 digest,
and a request for the raw GitHub address in the try-it prompt (404 today; the folder is not merged).

## 1. Scores

| Criterion | Target | Score | Evidence |
| --- | --- | --- | --- |
| Level 1: immediate value | 95 | 82 | The plant shop reply (`base/examples/plant-shop-reviews.md`, same as `runs/2026-12-01-instant-plant-shop/round-3/reply.md`) is a real result: the cat at the emergency vet (C12) and the chargeback deadline (C7) are lifted to the top from 26 rough lines, every theme is counted with a bar, and the tally adds up. The evening class run (round 3) finds the accent harassment comment (C10) and handles it with care. All six Level 1 replies pass `check_reply.py` (`function-checks.md`). Held back by: no run on the final `INSTANT.md` (wording changed after round 3); the runs were given the file's text, so no chatbot has yet fetched the link, and the link returns 404 until merge; the reply is long (60 lines, 8 note bullets); urgent comments appear twice (Act today and again as 4% rows); "Other" is 15% in the plant shop run while a clearer theme (emails left unanswered: C4, C7, C21) sits in second themes and Worth watching |
| Level 1: zero configuration | 100 | 85 | One message, no account, no file (`README.md` Try it now, `site.json` level 1 `configuration: none`). But the prompt depends on the chatbot opening a raw GitHub link, which no run tested; the fallback (paste all of `INSTANT.md`) is a second step a newcomer must notice. The link is dead until the folder is merged |
| Level 2: practical business value | 90 | 80 | Simulated round 2 (`runs/2026-12-01-level-2-simulated/round-2/`) covers the weekly jobs well: T3 keeps the saved themes, holds "Dog hurt" at 0 and marks one new theme; T4's comparison matches `compare_digests.py` on every label but one; T6's drafts are careful, promise no refund and flag a possible data breach report; T7 answers the booking question with every quote. The week-to-week memory, the point of Level 2, is untested: T2 says "I can't keep it between chats myself" and T3 pastes the block back by hand |
| Level 2: personal assistant usability | 90 | 66 | No platform tested (`guides/2-business.md` "Where it is tested": all six "not tested"; `site.json` the same). No platform-specific set-up steps, and none at all for GrokBot or Muse. `ASSISTANT.md` leans on `SKILL.md` being attached for the output shape (the bars, the headline wording, the tally line); an assistant that takes no files gets only "The digest: headline, act today, themes counted..." and may drift. Where memory is missing, the person pastes the theme block every week |
| Level 3: engineering utility | 90 | 84 | 39 standard library tests pass. The Level 3 agent found real bugs (`break-attempts.md`) and `recheck-after-fixes.md` shows 10 of 12 break files now caught; the two misses are documented limits (a meaning-changing "..." cut, and an urgent comment with no listed words, which now raises W1). `number_comments.py` keeps CSV columns as `meta`. Gaps I found: `render_digest.py` writes Other with no bar, no mood and "See the list below" instead of a quote, and runs two quotes together with no separator; `pct()` rounds half to even, so 2 of 16 renders as 12% where the chat reply said 13%; a four-way tie gives a 40-word headline; `check_reply.py --save` drops the Suggested move column, so a round trip renders an empty cell |
| Level 3: integration flexibility | 90 | 78 | Python 3 standard library, no network, exit codes 0, 1, 2, `--json` and `--strict` on the checker, CSV or text in, a versioned format (`feedback-themes/1`), a marketplace entry in `.claude-plugin/marketplace.json`. Missing: a JSON Schema file for the format, a sample `digest.json` inside the skill folder (the only ones are in `quality-results/`), stdin or piping notes, and any install of the plugin by anyone (`guides/3-engineers.md` says so) |
| Differentiation between levels | 95 | 86 | Each level does a different thing for the same job: Level 1 the one-off digest, Level 2 the saved themes, comparison and drafts, Level 3 the proof a program can run. The README's three-ways table says this clearly. Blurred in places: the README Questions and `guides/1-instant.md` "If something goes wrong" send an everyone-level reader to `check_reply.py`, a Python script, and Level 2's comparison and Level 3's `compare_digests.py` give slightly different answers on the same data (Other "rising" against "new", 13% against 12%) |
| Consistency with the tool's purpose | 95 | 72 | All three levels serve the one job, and the rules (count comments, quote word for word, urgent first, send nothing) are the same in every file. But the "All" acceptance line fails today: `_build/site.json` says every level is "not yet tested", "Not yet run", with empty `function`, `quality`, `runs` and `demos`, while the guides describe simulated and scripted runs; `quality-results/README.md` is still the unfilled template titled "Tool name"; the worked example says its check is "recorded in the evidence" and links to that empty page. The website, which reads `site.json`, would show no evidence and no demo. The tool is also missing from the root `AGENTS.md` routing table, `docs/README.md` and `llms.txt` |

## 2. Does each level deliver distinct, demonstrable value?

**Level 1: yes.** Two different inputs, three rounds each, all checked by script, and the result is
one a shop owner or a course lead would act on today. The urgent lift is the moment that makes
someone sit up. It is not yet proved on the final instructions, on a real chatbot that opens the
link, or on more than 26 comments.

**Level 2: partly.** The behaviours are shown, and they go beyond Level 1: a saved theme list,
labelled week-on-week shares, careful drafts and topic questions. All of it was simulated outside
any platform. The thing that makes it a standing capability rather than a saved prompt (the
assistant keeping the themes) has not been seen working anywhere.

**Level 3: yes.** An engineer gets parts Level 2 does not give: a numberer, a checker that exits 1 on
a false quote, count or tally, a reply checker that proves a chatbot's Markdown, a renderer and a
comparison, each with tests and a recorded break run. It is not yet installed as a plugin by anyone.

## 3. Quality findings, apart from function

Ranked by how much a real user would stumble.

1. **The evidence a person clicks to is empty.** The README's Status links "What was checked" to a
   template page titled "Tool name" with every cell blank. The worked example promises the check is
   recorded there. A careful reader concludes nothing was checked, which is the opposite of the truth.
2. **The try-it link does not open yet, and no chatbot was seen opening it.** Every Level 1 run was
   given the file's text. If ChatGPT, Gemini or Claude declines to fetch the raw address, the
   newcomer gets a generic summary or a refusal, with nothing to say the tool did not load.
3. **The reply is long for a first look.** The plant shop reply runs to about 60 lines, with eight
   note bullets that mostly restate the coding. On a phone the bar and count wrap onto two lines
   (visible in `plant-capture.png`). The first screen is strong; the second half reads like working.
4. **Urgent comments are shown twice.** C12 and C7 appear in Act today, then again as "(urgent)"
   rows at 4% near the bottom of the themes table. The evening class row says "Act today: see the
   table above". It keeps the tally honest but looks like a mistake to a newcomer.
5. **"Other" can hide the sharpest pattern.** In the plant shop run, Other is 4 of 26 (15%), as big
   as the second theme, and the real story (emails left unanswered in C4, C7 and C21) is only in
   second themes and Worth watching. A reader scanning the table misses it.
6. **Some cells are too long.** The evening class Suggested move for C10 is five sentences in one
   table cell (`evening-capture.png`). It is good advice in the wrong place.
7. **The closing line does not fit every source.** "Want this every week?" ends an end-of-term
   course survey that will not recur.
8. **Small mismatches between levels.** The same digest says 13% in chat and 12% from the renderer
   and comparison script. The renderer's Other row has no bar and no quote, unlike the chat reply.
9. **Claims outrun the runs.** "Forty comments read" in What you get: the largest run was 26. No
   run shows what happens at 200 comments, and the guide's advice ("send them in two halves") is
   untested.
10. **Small wording.** The hero's left panel says "Rough, in no order", but the comments are in
    order C1 to C26. Guide 3 says 38 tests; 39 run. Guide 1 links the round 2 evening class reply,
    not the latest.

What is good, and should stay: the bold headline with counts, the Act today table, quotes that
are provably word for word, the tally line, the careful handling of the harassment comment, the
draft replies that promise nothing, and the honest "not yet tried by a person" status.

## 4. Fixes, for each criterion more than 10 points below target

Ranked by how much they raise the scores. [Agent] means the builder can close it; [Person] or
[Platform] means only a person or a real platform run can.

| Rank | Fix | Raises | Who |
| --- | --- | --- | --- |
| 1 | Fill `_build/site.json` evidence for all three levels (status, text, function, quality, runs) and the Level 1 `demos` with the two captures; fill `quality-results/README.md` from the template with the real runs and this review; keep the worked example's link pointing at a page that holds its check | Consistency (+15), Differentiation | Agent |
| 2 | After merge, send the exact try-it prompt in at least two real chatbots (for example Claude and ChatGPT) on both invented inputs, unedited, and run `check_reply.py` on each. Record whether each opened the link | Level 1 immediate value, zero configuration | Person or Platform |
| 3 | Run the Level 2 test scripts T1 to T7 in a real Claude Project and a real ChatGPT Project, including a new chat a week later that must find the saved themes without pasting them. Mark those two platforms tested | Level 2 both criteria | Person or Platform |
| 4 | Re-run Level 1 in fresh sessions on the final `INSTANT.md` (it changed after round 3), on both inputs and one larger input of about 100 comments; point `guides/1-instant.md` at the newest runs; say the tested size in the README instead of "Forty" | Level 1 immediate value | Agent (fresh sessions) |
| 5 | Tighten the Level 1 reply: in the themes table, show urgent one-comment rows as one line ("Urgent, see Act today: C7, C12") or only in the sorted list; when Other is over about 12%, look again for a theme in the second themes; keep a Suggested move to about 20 words; cap Notes at four bullets; make the closing line say "next time" rather than "every week" | Level 1 immediate value | Agent |
| 6 | Make `ASSISTANT.md` work without attached files: inline the headline wording, the bar rule and the tally line in a few lines. Add short set-up steps per platform in `guides/2-business.md`, including where the theme list is kept on each, and say plainly what GrokBot and Muse need | Level 2 personal assistant usability | Agent, then Person to confirm |
| 7 | Bring the renderer and comparison in line with the chat reply: round half up (2 of 16 is 13%), give Other a bar, mood and quote, separate quotes with "; ", write ties of three or more as "4 themes tie at 3 of 20 (15%)", and keep the Suggested move in `check_reply.py --save` | Level 3 engineering utility, Differentiation | Agent |
| 8 | Ship `references/digest.schema.json` and a sample `digest.json` in the skill folder; document stdin or file use for each script; install the plugin once from the marketplace in Claude Code and record it | Level 3 integration flexibility | Agent; the install by a Person |
| 9 | Add Feedback themes to the root `AGENTS.md` routing table and `docs/README.md`, and run `build_index.py` to add it to `llms.txt` | Consistency | Agent |
| 10 | Move script references out of the everyone-level text (README Questions "Can I trust the counts?", guide 1's trouble table), or label them "for developers" | Differentiation | Agent |

## 5. Overall

**Overall score: 79 out of 100.**

The tool does its job well and proves its own words and numbers; the Level 1 result is worth
keeping and the urgent lift is the real win. It is not ready to merge: the evidence pages are
empty, no real chatbot or assistant has run it, and the final instructions have no fresh run.
