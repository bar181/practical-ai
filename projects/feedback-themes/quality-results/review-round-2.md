# Quality review, round 2: Feedback themes

Reviewed on 1 December 2026 by an independent AI reviewer (Claude). I did not build the tool and did
not see how it was built. I scored it against the rubric and acceptance table in
`projects/agentic-process/base/LEVELS.md` before I read round 1. No person has reviewed it yet.
Bradley Ross has the last word. All inputs in the evidence are invented.

**What I read:** README, AGENTS.md, `_build/site.json`, `base/INSTANT.md`, `base/ASSISTANT.md`, the
worked example, the three guides, `templates/my-themes.md`, `SKILL.md`, the three references, the
scripts, `quality-results/README.md`, `level-2-tests.md`, `function-checks.md`, the latest Level 1
replies (plant shop round 5, evening class round 5, budget app rounds 1 and 2), Level 2 round 3 (T1
to T7), the Level 3 note, break attempts, recheck and test output, and the five captures.

**What I ran:** `test_scripts.py` (44 tests, OK). `check_reply.py` on the four latest Level 1 replies
and the worked example (all pass but budget app round 1, which fails as recorded). `check_reply.py`
on Level 2 round 3 T1 and T3 (both pass), and `compare_digests.py` on them (matches the record).
`check_digest.py` and `render_digest.py` on `sample-digest.json`. A `--save` round trip of the worked
example through the renderer. 12 break attempts of my own on the plant shop reply. `check_project.py`
(layout ok) and `check_links.py` (only broken link: this file, before I wrote it).

## 1. Scores

| Criterion | Target | Score | Evidence |
| --- | --- | --- | --- |
| Level 1: immediate value | 95 | 86 | The result is real and worth keeping. Three inputs, all passing `check_reply.py` on the latest round. Every buried urgent comment is found: the cat at the vet (C12) and the chargeback deadline (C7) in 26 reviews, the accent harassment (C10) in 24 survey answers, another person's account (C37) and a charge after cancelling (C64) in 80 reviews. Urgent comments now appear once; Other is 8%; notes are four bullets. Held back by: no chat app has fetched the link; `INSTANT.md` and `SKILL.md` were changed about a minute after the last runs (file times 07:19:29 against replies at 07:18), with no record of what changed; visible mis-theming in a linked run (evening class: parking, C17, sits under "The room is freezing"); a third Act today row in the budget run (C13, "Uninstalled", move "Note as lost to price") that is not an action for today and dilutes the list |
| Level 1: zero configuration | 100 | 86 | One message, no account, no file (`README.md` Try it now; `site.json` `configuration: none`). The fallback for a chatbot that cannot open links now sits right under the prompt. But every run was handed the text of `INSTANT.md`, so the path a newcomer takes (the chatbot opening a raw GitHub address) is untested, and the address returns nothing until merge. Nothing tells the person if the chatbot silently failed to load it |
| Level 2: practical business value | 90 | 82 | Three simulated rounds of seven test scripts (`runs/2026-12-01-level-2-simulated/`). Round 3: saved themes used as written (T3), labelled comparison with the "one comment is worth 7 points" caution (T4), careful drafts that promise nothing and flag a data-breach duty (T6), a topic answer with every quote (T7). The weekly memory, the point of Level 2, is still unseen: T2 says "I can't keep it between chats here", and T3 pastes the block back by hand |
| Level 2: personal assistant usability | 90 | 68 | All six platforms "not tested" (`guides/2-business.md`, `site.json`), correctly marked. Set-up is one generic step for every platform; nothing specific for a Gem, a Project's files, GrokBot or Muse, or where each keeps the theme list. Round 3 shows `ASSISTANT.md` alone holds the substance (counts, quotes, urgent) but drifts in form: moods "Negative" and "Positive" instead of unhappy and happy, bars not scaled (4 blocks for the top theme), no tie wording in the headline, a theme block with no date and no urgent line, and Other labelled "Rising" instead of "new" (the instruction was added after the run, so it is untested) |
| Level 3: engineering utility | 90 | 87 | 44 standard library tests pass. The checker is strong: of my 12 break attempts it caught every one that matters (a lowercased quote, a quote moved to another theme, a wrong biggest theme, a comment that does not exist, a deleted theme row, an altered Act today quote, a CRLF reply passed cleanly). It does not check mood words, bar length or a one-word quote ("prices" passes). The earlier agent's 7 misses are down to 1 documented limit and 2 warnings, but that recheck was run by the builder, not a fresh agent. Gaps: the renderer runs two quotes together with no separator and writes Other as "See the list below" with no quote; a `--save` round trip loses the Act today quote (renders the whole comment, stars included), Keep doing, Worth watching and Notes; `sample-digest.json` breaks the skill's own rule (below) |
| Level 3: integration flexibility | 90 | 83 | Versioned format (`feedback-themes/1`), JSON Schema and sample in `references/`, exit codes, `--json`, `--strict`, CSV columns kept as `meta`, a marketplace entry. Missing: standard input for the checkers (`check_reply.py comments.json -` crashes with a Python traceback; `check_digest.py -` says it cannot read "-"); the sample has no `notes`, so it renders six of the seven contract parts; no plugin install by anyone |
| Differentiation between levels | 95 | 90 | Each level does a different thing for one job: a one-off digest, a standing assistant with saved themes, comparison and drafts, and a proof a program can run. Script references are gone from the everyone-level trouble table. The Level 2 and Level 3 comparisons now agree on rounding; they disagree on one label only in a run made before the fix |
| Consistency with the tool's purpose | 95 | 88 | Fixed since round 1: `site.json` evidence and demos are filled, `quality-results/README.md` is real, the tool is in the root `AGENTS.md`, `docs/README.md` and `llms.txt`. Left: `sample-digest.json` gives the urgent C5 its own one-comment theme, T8, so it shows twice (Act today and a 5% row), against `SKILL.md` steps 3 and 4 and the round 1 fix; `function-checks.md` says "Ten of the eleven replies pass" over a list of twelve (`site.json` says 11 of 12); `guides/3-engineers.md` links the evidence page twice in three lines |

## 2. Does each level deliver distinct, demonstrable value?

**Level 1: yes.** One message gives a digest a shop owner or course lead would use the same day, and
the urgent lift is the moment that makes someone sit up. Every count and quote is proved by script on
three inputs up to 80 comments. It is not yet seen through the real path: a chat app opening the link.

**Level 2: partly.** The jobs beyond Level 1 are shown, in simulation: saved themes, a labelled
comparison, safe drafts, topic questions. What makes it a capability rather than a saved prompt, the
assistant keeping the themes from week to week, has not been seen anywhere, and no platform has run it.

**Level 3: yes.** An engineer gets parts Level 2 cannot give: a numberer, a checker that exits 1 on a
false quote, count, tally or Act today quote, a reply checker that proves a chatbot's Markdown, a
renderer, a comparison, a schema and a sample, each tested and broken on purpose. Not yet installed as
a plugin.

## 3. Quality findings, apart from function

Ranked by how much a real person would stumble.

1. **A wrong theme in a showcase run.** The evening class reply, linked from guide 1 as a recorded run,
   files parking (C17) and a broken coffee machine (C24) under "The room is freezing", and praise for
   worked examples (C1) under a request theme. The note admits it. A teacher reading the table sees a
   heading that does not fit its comments. This is the limit no checker catches, and it shows.
2. **"Someone leaving" can fill Act today with things that cannot be acted on today.** In the 80-review
   run, C13 ("Uninstalled") sits beside a data exposure and a wrongful charge, with the move "Note as
   lost to price". Its quote ("Doubled the price with no warning.") does not show the leaving. One weak
   row makes the urgent list feel less urgent.
3. **A mixed theme blurs the sharpest story.** In the worked example, "Getting a reply from customer
   service" holds one praise (C14) and one complaint (C21), while unanswered emails also sit in C4 and
   C7 as second themes. Worth watching rescues it, but the table alone misleads.
4. **The captures are rendered mock-ups, not chat-app screenshots.** They are labelled "A chat with the
   tool · invented example", which is honest, and the bars are the real █ characters styled red. A
   real chat shows grey code spans, and every bar is red whatever the mood. Fine for now; replace with a
   real capture once a person runs it.
5. **The count wraps under the bar.** In the plant shop and evening captures, "4 (15%)" breaks onto a
   second line in the How many column. Small, but it is the column people read first.
6. **The reply is still long for an 80-comment input.** The budget reply's sorted list is a wall of
   numbers. It is the proof, and it belongs there, but it pushes Notes off a phone's second screen.
7. **What is striking.** The hero is strong: the pile on the left, the headline, a red Act today card,
   bars and a tally with a tick. The first screen of a real reply (headline and Act today) earns the
   "sit up" test. Keep the honest status line and the "Draft: not sent" drafts.

## 4. Round 1 findings: fixed, partly or not

| Round 1 finding | Now |
| --- | --- |
| Evidence pages empty (`site.json`, `quality-results/README.md`) | Fixed |
| The try-it link does not open, and no chatbot was seen opening it | Not fixed. Needs a person and real chat apps |
| The reply is long; eight note bullets | Partly fixed. Four bullets, about 50 lines for 26 comments; the count still wraps under the bar |
| Urgent comments shown twice | Fixed in Level 1 and 2 replies. Not fixed in `sample-digest.json` (T8) |
| "Other" hides the sharpest pattern | Partly fixed. Other is 8%; the email theme now exists but mixes praise and complaint |
| Long table cells | Fixed. The C10 move is now one sentence of 16 words |
| Closing line does not fit every source | Fixed ("Want to see what changes next time?") |
| Mismatches between levels (rounding, renderer's Other row) | Partly fixed. Half-up rounding (2 of 16 is 13), tie headline and `--save` move kept; Other still has no quote, quotes still run together |
| Claims outrun the runs ("Forty comments") | Fixed. "Dozens", and an 80-comment run |
| Small wording (hero, test count, guide 1 link) | Fixed |
| Fix 3: Level 2 in a real Project, with memory | Not fixed. Needs a person or a platform |
| Fix 4: re-run Level 1 on the final instructions, about 100 comments | Partly fixed. Rounds 4 and 5 and an 80-comment run, but the instructions changed again after round 5 |
| Fix 6: `ASSISTANT.md` without files; per-platform steps | Partly fixed. An inline digest section, run in round 3, which drifted in form; no per-platform steps |
| Fix 8: schema, sample, standard input, plugin install | Partly fixed. Schema and sample shipped; standard input only in the numberer; no install |
| Fix 9: routing tables and `llms.txt` | Fixed |
| Fix 10: script references in everyone-level text | Fixed |

## 5. Remaining fixes, ranked

| Rank | Fix | Raises | Who |
| --- | --- | --- | --- |
| 1 | Send the exact try-it prompt in at least Claude and ChatGPT (and Gemini if it can), with the raw address of the pushed branch, on two inputs. Record whether each opened the link, keep the replies unedited, run `check_reply.py` | Level 1 both criteria | [person or platform] |
| 2 | Run T1 to T7 in a real Claude Project and a real ChatGPT Project, including a new chat a week later that must find the theme list without pasting it. Mark those platforms tested | Level 2 both criteria | [person or platform] |
| 3 | Re-run Level 1 on the final `INSTANT.md` (plant shop and evening class) and Level 2 T1, T3, T4 on the final `ASSISTANT.md` without the skill, so every claimed run matches the files that ship; or record what changed after round 5 and why it needs no run | Level 1 value, Consistency | [agent] |
| 4 | Make `ASSISTANT.md` hold its form alone: name the four moods, the 20-block bar scale and the tie wording in its digest section; add one short set-up line per platform, including where the theme list is kept, and say plainly what GrokBot and Muse need | Level 2 usability | [agent], then [person] to confirm |
| 5 | Fix `sample-digest.json`: code C5 to `URGENT` (or fold T8 into a two-comment theme) and add `notes`, so the sample obeys the skill and renders all seven parts. Consider a warning for a one-comment theme | Level 3 utility, Consistency | [agent] |
| 6 | Tighten the instructions where the runs went wrong: a theme's name must fit every comment in it (or the comment goes to Other); "someone leaving" goes in Act today only when something can still be done today, otherwise in Worth watching | Level 1 value | [agent] |
| 7 | Renderer and round trip: separate quotes with "; ", give Other a quote from `other_quotes` or its first comment, and keep the Act today quote, Keep doing, Worth watching and Notes in `check_reply.py --save` | Level 3 utility | [agent] |
| 8 | Accept "-" for standard input in `check_reply.py` and `check_digest.py`, and print a one-line message with exit 2 instead of a traceback on a missing file | Level 3 flexibility | [agent] |
| 9 | Fix "Ten of the eleven" in `function-checks.md` and the doubled evidence link in `guides/3-engineers.md` | Consistency | [agent] |
| 10 | A fresh coding agent re-runs the 12 break files and one end-to-end pipeline on the fixed scripts; a person installs the plugin once with `/plugin install feedback-themes@practical-ai` | Level 3 both criteria | [agent]; the install by a [person] |
| 11 | After a person runs it, replace the mock captures with real chat screenshots | Level 1 value | [person or platform] |

## 6. Overall

**Overall score: 84 out of 100** (round 1: 79).

The tool does its one job well and proves its own words and numbers; the urgent lift is the real win,
and nearly every agent-side gap from round 1 is closed. Open it as a **draft** pull request, not a
ready one: no chat app has opened the link, no platform has run Level 2, no person has tried any
level, and the last instruction edits have no run behind them.
