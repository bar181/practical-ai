# Milestone 4 reviews, 29 December 2026

Round 1: two AI agents that had not seen the work, before the fixes. Round 2: a fresh AI reviewer,
after them. Their reports are below, unedited apart from this heading and the section headings. What was fixed after them is in
[`sources-run.md`](sources-run.md#review-two-agents-that-had-not-seen-the-work).

## The rubric reviewer

## Review: Cinematic Explainer, milestone 4 (uncommitted work on daily/cinematic-explainer)

**What I ran:** `test_journey.py` (102 pass), `check_journey.py` on both examples, `open_sources.py worklist/apply`, and `check_project.py` and `check_links.py`, which both pass. I replayed `sources-opened.json` on milestone 3's journey from git (HEAD): apart from the quiz, the result is identical to the working-tree journey, so the "record replays" claim holds. I opened the Cosmic Zoom page in Playwright with F and Q. It made no outside requests and threw no errors. Its tally reads "87 figures on screen, 30 backed by a quoted fact · 57 not yet checked · 10 quiz questions".

**One real defect, which I reproduced.** O5 is skipped for any replacement that cites a different source (`if r["source"] != sid: continue` in `apply`). I wrote a record with an empty `sentences` list for S25. Its replacement cites S21 (Snopes) with a made-up quote: "The Sun is 1.39 million km ... about 109 Earths." `apply` printed APPLIED and exit 0, and traced figures rose from 30 to 32. The same skip happens with `--pages`. The record is at /tmp/claude-0/-home-claude-practical-ai/580e75f8-0c71-50d5-bfb0-42be242fb629/scratchpad/review/forged.json. This breaks the Level 3 acceptance line ("writes back only quotes found in the page's record") and the README's answer "takes back only quotes copied from those pages".

### Rubric scores

| Criterion | Score | Evidence |
| --- | --- | --- |
| L1 immediate value | 84 | Unchanged by milestone 4. Level 1 evidence in site.json: 3 runs, and the blind reviewer preferred it only slightly. The live link has never been sent. |
| L1 zero configuration | 86 | Unchanged. One message plus a link. Untested in ChatGPT and Gemini. |
| L2 practical business value | 75 | ASSISTANT.md's "Check the facts on it" only lists figures and opens nothing. Milestone 4 adds no Level 2 job, even though the README question implies source checking. |
| L2 assistant usability | 73 | Only Claude was tried, simulated, in one conversation (quality-results/README.md platform table). |
| L3 engineering utility | 88 | The worklist, record and all-or-nothing gate give a deterministic replay (verified). `differs` is kept open, not fixed. Marked down for the O5 bypass, and because `fetch`/`--pages` was never used on real pages: "matched against the saved page: 0". |
| L3 integration flexibility | 84 | The record format is documented in journey-format.md, uses the standard library only, and works with any agent. The search-then-open workaround is written down. It is a command-line tool only. |
| Differentiation | 86 | Milestone 4 sharpens only Level 3. The levels stay distinct. |
| Consistency with purpose | 79 | Milestone 4 serves "a source behind every figure" directly, but the evidence pages are stale or contradict each other (below). |

**Distinct, demonstrable value by level:**
- **Level 1:** yes. Three recorded runs and a blind review, though the margin over a plain chatbot is thin.
- **Level 2:** distinct in design (one-stop changes, quiz upkeep) but only simulated, so not yet demonstrated.
- **Level 3:** yes, clearly. Open figures carry through arithmetic, and now there is a replayable source record. Neither exists elsewhere in the tool.

### Is milestone 4 worth showing?

**Yes, with fixes.**
- **For a senior engineer:** the pattern is worth reusing. An agent reads, a program judges, the write is all-or-nothing, the record is dated and replayable, and a contradiction is recorded, never silently fixed. Engineers would put that pattern in their own agents. They would not take this implementation as-is. The trust boundary is only "the quote matches what the agent says it saw". `--pages` has never run against real pages. The bypass above lets a replacement skip the check altogether.
- **For a business reader:** two sentences work. "An agent opens every page your figures cite and copies what it actually says. A script accepts only quotes that hold the figure, keeps a dated record, and flags any page that says something different instead of changing your numbers." The Cosmic Zoom result (0 to 30 of 87 traced) makes it concrete.

There is no baseline for this milestone. Nobody asked a plain web agent to "check these 37 sources", so the gain over that is argued, not shown.

### Claims beyond the evidence

1. **"Takes back only quotes copied from those pages"** (README question) and the Level 3 acceptance line. Both are false given the bypass, and unproven without saved pages.
2. **The 10-quote re-check.** site.json Level 3 `function` and guides/3-engineers.md say fresh agents "re-opened" 10 pages and all quotes were word for word. sources-run.md's own limits say the re-check used the same tool and mostly the same stored copy, so it "shows faithful copying, not independent retrieval". The Cosmic README gives that caveat; site.json and the guide drop it.
3. **"Refused nothing"** (Cosmic README) contradicts sources-run.md step 4. There `apply` refused the first attempt under O8, and the checker was then changed before the second attempt applied.
4. **"20 gave a different figure"** (root README caption).
   - By the record's own notes, most of the 20 are units, rounding, a range, a number in words, or "twice the orbit". Only a few are real disagreements: the carbon nucleus, hair width, Eiffel 42 vs 40 years, Voyager 73,000 vs 75,000 years.
   - The Cosmic README's table of "the 20 places" lists the Sun, the Milky Way and Virgo. The record marks those as `partly`, not `differs`.
5. **Stale statements that now contradict milestone 4:**
   - quality-results/README.md has no milestone 4 section. It still says "0 traced" and "Cosmic Zoom's 38 source pages: not opened". The README's status line links there.
   - site.json Level 3 `quality` still says "nothing opens url sources yet".
6. **Page labels.** The Planck stop's NIST fact still names Fermilab as its source, though the record's note says the figure is not on that page.

### The three most important fixes

1. **Close the O5 bypass.** Every quoted replacement must match the sentences, or with `--pages` the saved page, of an opened page in this record for the source it cites. Otherwise it must cite a source already quoted on the stop. Add the forged-record case as a test. Until `--pages` has been run on real pages, reword the README answer and the acceptance line to "quotes the agent reports copying".
2. **Make the evidence match the run.**
   - Add a milestone 4 section to quality-results/README.md and update its "Not yet checked" list.
   - Fix site.json Level 3 `quality`.
   - Keep the same-tool caveat wherever the 10-quote re-check is cited.
   - Fix "refused nothing".
   - Split the 20 differs into real disagreements and format or unit differences, and reclassify the Sun, Milky Way and Virgo headline entries as `differs`.
3. **Put the finding on the page.**
   - A fact whose page was opened and disagrees now shows "Not yet checked · No quote yet". That hides the most valuable output of milestone 4 from the viewer.
   - Show the page's words and the day it was opened in the facts panel, for example "Source says 1.4 million km (opened 29 Dec 2026)".
   - Have the tally count "opened, disagrees" apart from "never opened".

Nothing in this report came from memory.

## The engineer agent

## Summary
`apply` can be broken. A quote from no page, or a cut-down quote, can be written back and counted as traced. The two worst holes are cross-source laundering (H1) and cutting a figure mid-number (H2). I edited no repository file and made no commit. Everything I made is in /tmp/claude-0/-home-claude-practical-ai/580e75f8-0c71-50d5-bfb0-42be242fb629/scratchpad/attack: the journey, the record, the harness/ scripts, and repro/ with the command-line reproductions.

## Step 1: my own journey
- **The journey:** journey.json is invented ("Gull Point lighthouse"): 4 stops, 6 `[check]` facts citing two url sources (T, L) and one `said` source (O).
- **Worklist:** it grouped 6 facts on 2 pages with the right figures.
- **Dry run:** it wrote nothing, but it still prints "APPLIED." (L5).
- **Apply:** 4 facts quoted, 1 differs, 1 not found. Traced figures went from 1 of 12 to 9 of 12; open facts from 6 to 2.
- **Contract:** the verdict JSON matches the contract: `ok` true, the 3 untraced figures are all open, `open_facts` lists [[1,1],[3,0]]. The `--draft` page has every stop id, `prefers-reduced-motion` and `aria-live`, and no `<script src`.

## Step 2: holes, most severe first

**H1 (O5, also O1). Laundering through another source. High.**
- **Input:** a page entry for L, `sentences: ["This page says nothing about height."]`, with an entry `{"stop":"tower","fact":0,"result":"quoted","replace":[{"says":"the tower is 125 m above the sea","source":"T","quote":"The tower is 125 m above the sea."}]}`. The same works with `"source":"O"` (the `said` source). It also works when the same record lists T as `"status":"failed"`, and with `--pages` (repro/a3-record.json, repro/a4-record.json).
- **What happened:** APPLIED. Traced figures rose from 1 to 3. The invented quote is written, and the report counts it in neither "matched on page" nor "matched in record" (0 and 0).
- **Cause:** open_sources.py line 285, `if r["source"] != sid: continue`, skips O5 and O6. The checker never opens url sources and trusts `said` ones.
- **Should:** a replacement must cite the page it came from. A different source is allowed only if it is a `file` source the checker verifies, or a fact that is already quoted on the stop.

**H2 (O5 and O6). A quote cut in the middle of a number. High.**
- **Input:** the page sentence is "The lamp stands 125 m above the sea." The open fact and the screen say 12 m. The replacement is `{"says":"the tower is 12 m above the sea","quote":"lamp stands 12"}` (repro/a1-*.json).
- **What happened:** APPLIED, even with `--pages`, where the saved page holds 125: "matched against the saved page: 1". 12 m is counted as traced.
- **Should:** a quote must start and end on a word boundary, and never inside a figure.

**H3 (O2). One record can give a source two pages. Medium.**
- **Input:** two page entries with `"source":"L"`. The first quotes from the real address. The second has `url: "https://unrelated.example.net/blog"`, `opened: "2020-01-01"` and quotes another fact.
- **What happened:** APPLIED. L ends up pointing at the blog, with the blog's title and date, so the first page's quotes are credited to the blog.
- **Should:** refuse a source that appears twice in one record.

**H4 (O2). Moving a source moves quotes that were already traced. Medium.**
- **Input:** on the applied journey, quote T's one remaining open fact from `https://other.example.net/x`.
- **What happened:** T moves. The car-park quote, taken from the original trail page, is now credited to the other site.
- **Should:** refuse the move while the source has quoted facts from the old address, or split it into a new source.

**H5 (O5 with `--pages`). Nothing proves where a saved page came from. Medium.**
- **Planted file wins:** a planted `L.txt` is read before the fetched `L.html`, and the quote counts as "matched on page".
- **No provenance:** the folder holds no address, date or hash, so any file there passes.
- **Fetch reads local files:** `fetch` accepts `file://` (file:///etc/hostname was saved).
- **Fetch writes outside the folder:** a source id of `"../escaped"` writes outside DIR (confirmed).
- **Hidden text counts:** text inside `display:none` counts as on the page.
- **Should:** fetch writes the address, date and hash with each page and `apply` checks them. Refuse `file://`, refuse any source id that is not a plain name, and refuse a `.txt` that `fetch` did not write.

**H6 (J6, the result). A calculated result ignores its scale word. Medium.**
- **Input:** a quote "There are 10 lamps and 2 doors.", then a fact with calc `10 * 2` and says "20 million visitors" (or "20%").
- **What happened:** ok, and the figure is traced. The control, "21 million", fails.
- **Opposite false negative:** `10000000 * 2` does not match "20 million", because `matches()` uses `value_of`, not `full_value`.
- **Effect on apply:** O6 skips every figure of a calc replacement, so this goes straight through `apply` as well.

**H7 (the new calc-input rule). A percentage matches a plain input. Medium.**
- **Input:** the only quote on the stop is "About 10% of walkers turn back." A calc `10 * 1000` passes.
- **Control:** with "5%" quoted instead, it fails.
- **Cause:** MULTIPLIER has `%` set to 1.0, so "10%" matches plain 10 by exact value, against J4's own "10% is not 10".
- **What held in this rule:** 10000000 against "10 million" works, 10000001 is refused, and an open "10 million" still taints 10000000. 1.1, 4.3 and 0.7 million compare exactly.

**H8 (O7). A figure can keep its digits but change its unit. Medium.**
- **Input:** the open fact says "30 km", the screen says "visible for 30 km", and the replacement says "seen for 30 m" with a quote holding 30 m.
- **What happened:** APPLIED, and the screen's "30 km" is counted as traced.

**H9 (O5). A fragment can drop the meaning. Medium.**
- **Input:** the sentence is "The lamp is not 125 m above the sea, as often claimed; it is 98 m." The quote is "125 m above the sea".
- **What happened:** APPLIED. "A part of one" sentence allows any fragment.

**L1 (O8). Traced figures can be traded.** A `partly` replacement adds an open fact, "about 60 minutes [check]". That turns a traced `2 * 60` result open while 45 becomes traced. The count stays at 2, so O8 passes, though "nothing traced becomes untraced" is false. Low: it errs on the open side.

**L2 (J6). An exponent literal reads as units.** In `5 * 1e12`, the inputs read as 1 and 12, and 12 is a unit. It passes with only 5 and 1 quoted. Low.

**L3 (O1). Very old days are accepted.** `opened: "1900-01-01"` is accepted. Low.

**L4 (exit code). A malformed record crashes.** A list as a page source, a replacement source or a stop crashes with a TypeError and exit 1, which is the "rule failed" code; 2 is the right one. Nothing is written. Low.

**L5 (wording and docs).**
- **Dry run:** `--dry-run` prints "APPLIED.".
- **Differs notes:** the notes are not written into journey.json. They exist only in the report, though the engineers' guide says the fact is kept open "with the page's own words in the note".
- **Partly with an open source:** a `partly` replacement with `"source":"[check]"` is refused as an unknown source.
- **Saved page with no `</head>`:** the whole body is skipped, so a real quote fails (a false negative).

## What held
- **O1:** a future day (2026-12-30), an impossible date (2026-02-30), a day with a time or a leading space, `"Opened"` in capitals, an unknown source, and a failed page that carries facts are all refused.
- **O2:** an `ftp://` address is refused.
- **O3:** a fact citing another page, a fact already quoted, and a fact that does not exist are refused. Answering one fact twice is refused, by reading the code.
- **O4:** a `differs` with a replacement, a `partly` without an open part, and an entry without a note are refused.
- **O6 and O7:** a quote missing a figure, and a dropped figure, are refused.
- **O8:** arithmetic errors are caught.
- **All or nothing:** every refusal and every crash left the journey byte for byte unchanged. `--dry-run` writes nothing.
- **Injection:** a page title holding HTML or `</script>` is escaped in the built page.
- **Tests:** the 102 tests pass.

## Step 3: the real Cosmic Zoom record
- **Command:** `apply` on `git show HEAD:.../journey.json` (milestone 3: 0 of 87 traced, 69 open) with sources-opened.json, `-o` to the scratch folder.
- **Result:** exit 0. 12 quoted, 7 partly, 20 differ, 16 not found, 2 failed. 30 of 87 figures traced, 55 open.
- **Comparison:** the output equals the committed journey.json apart from `"quiz"`: the committed journey has 10 questions, the applied one none. It reproduces.
- **Quote scan:** none of the 25 written quotes cuts a figure, and no replacement cites another source. All 25 were matched only against the record's sentences, never against saved pages.

## Round 2: a fresh AI reviewer, after the fixes

## Review: Cinematic Explainer, milestone 4 (second independent review)

**What I ran:** `test_journey.py` (111 pass) and `check_project.py` (pass). `check_links.py` shows 12 broken links, all inside a gitignored website build copy (`projects/site-studio/.../build/client/skills/cinematic-explainer/SKILL.md`, made 29 Dec 07:10). That is a local leftover, not this change. Replaying `sources-opened.json` on HEAD's journey gives exactly the committed journey apart from the quiz. I replayed both earlier reviewers' reproductions against the current `open_sources.py` and wrote new probes. In Playwright, the page made no outside requests and threw no errors.

### Fix table

| Issue | Status | Evidence |
| --- | --- | --- |
| O5 cross-source bypass (rubric H, engineer H1) | Fixed | forged.json and a3/a4 are now refused under O5 ("quote each page in its own entry"). A same-source forgery with empty `sentences` is refused too |
| H2 quote cut inside a figure | Fixed | "lamp stands 12" refused |
| H3 one source, two pages | Fixed | O1 refusal |
| H4 moving a quoted source | Fixed | O2 refusal |
| H5 fetch safety | Partly | `file://` and `../esc` are refused, and `.txt` is no longer read. But the hash is self-attested: I planted an `L.html` and an `L.json` with my own hash, and apply printed "matched against the saved page: 1, APPLIED". Hidden text still counts (documented) |
| H6 calc scale word | Partly | `10*2` is refused as "20 million" but still passes as "20%" |
| H7 % matches a plain input | Fixed | refused |
| H8 unit change | Fixed | O7 refusal |
| H9 fragment drops meaning | Not fixed (documented) | Still APPLIED |
| L1/L2 trading, `1e12` | Not fixed (documented) | — |
| L3, L4, L5 (dry-run text, `</head>`, notes) | Fixed | exit 2, "CHECKED:", HTMLParser, `found` written |
| Stale evidence, site.json "nothing opens", same-tool caveat, "refused nothing", Planck/NIST label | Fixed | grep plus the page capture |
| Split the 20 differs into real and format | Partly | The prose splits them. The page label and the tally ("24 facts where the source gives another figure") still lump units and halved distances in with real disagreements |
| Put the finding on the page | Fixed, but with a new bug (below) | The facts panel shows the page's words and the day |

### Scores (quality judged apart from function)

| Criterion | Score | Evidence |
| --- | --- | --- |
| L1 immediate value | 84 | Unchanged. Thin blind-review margin |
| L1 zero configuration | 86 | Unchanged. Untested in ChatGPT and Gemini |
| L2 practical business value | 76 | Adds a "Check the sources" command, honestly marked not yet run |
| L2 assistant usability | 73 | Still simulated only, in Claude |
| L3 engineering utility | 87 | The gate and replay are solid. Marked down for the new placement bug and because `--pages` has never been run on real pages |
| L3 integration flexibility | 85 | Standard library only, documented record format, exit codes now right |
| Differentiation | 86 | The levels stay distinct |
| Consistency with purpose | 82 | The page now shows sources disagreeing. Labels and two claims overstate (below) |

**Paper:** it describes only this tool and this repository. I found no private research. It makes no claim of outside validation, though "Two blind reviewers" and site.json's "independent reviewer" should say AI.

### The three most important remaining issues

1. **New bug: findings land on the wrong fact.** `apply` replaces facts first (line 405), then writes the `found` marks by their old index (line 408-409). A quoted fact that expands into two facts shifts the indexes. In the committed journey, 2 of the 40 findings sit on already-quoted facts:
   - Earth #1: "12,742 km is 1.2742 × 10⁷ m" shows "Not on the page… drive time… belongs in a calc". The open fact "about 17 days" shows only "No quote yet".
   - E. coli #1: the same shift.

   This is visible in the facts panel, the tests do not catch it, and "40 of them with what the opened page said" (site.json) is really 38. Fix: write the marks before replacing, or by object rather than index. Add a test.
2. **Claims ahead of the evidence:**
   - **"9 holes, each closed with a test; 4 limits documented"** (site.json, guide 3, quality-results README) and **"all are closed with tests"** (paper.md line 103). H9 is itself one of the documented limits, and H5 and H6 are only partly closed.
   - **"`apply --pages DIR` closes that gap"** (guide 3). It does not: the hash proves only that two files agree, which anyone who can write the folder can forge, and it has never run on a real page.
3. **Labels that overstate what the source says:**
   - **"Not on the page"** is shown for DNA, red blood cell and ant, though the notes say only that the figure was not "in the part read" (pages read only to about 40,000 characters).
   - **"The page gives another figure"** is shown for unit-only cases, such as 55 Å for 5.5 nm, and for consistent half-distances.
   - **Builder jargon reaches viewers**, for example "it belongs in a calc" and "the checker cannot read".

   Use distinct labels: "Not in the part read", "Same figure, other units", "Page disagrees". The tally should count only real disagreements.

Captures and probe scripts: /tmp/claude-0/-home-claude-practical-ai/580e75f8-0c71-50d5-bfb0-42be242fb629/scratchpad/review2/ (sun-facts.png, phone-facts.png, star-facts.png, t.py, t2.py, planted/). I edited no repository file and made no commit. Nothing came from memory.
