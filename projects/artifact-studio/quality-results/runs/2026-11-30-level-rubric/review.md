<!-- The independent review against the level rubric, 30 November 2026. Written by a separate AI reviewer; copied here unedited. -->

# Independent rubric review: Artifact Studio against the level standard

Reviewer: an independent AI reviewer who did not build the tool. Date: 30 November 2026.
Standard: `projects/agentic-process/base/LEVELS.md`. No repository file was changed.

## What I did

- Read the README, `_build/site.json`, `base/INSTANT.md`, `base/ASSISTANT.md`, the three guides, `AGENTS.md`,
  `SKILL.md`, the scripts, `quality-results/README.md`, `level-2-tests.md`, every Level 1 run (top level,
  `round-1/` and `round-2/`), the earlier quality review (`2026-11-30-instant-quality/round-2.md`) and the
  Level 2 simulated run. I also glanced at the template in `agentic-process/base/template/`.
- Ran `test_checks.py`: 15 tests pass. `check_project.py`: "layout ok". `check_links.py`: 0 broken links.
  `mcp/test_client.py`: it passes, and its error cases are the intended ones.
- Ran both checkers on all three round 3 Level 1 runs, on Level 2 T1 to T5, and on inputs I made to break them.
- Rendered the before and after pages in Chromium with Playwright at 390 by 844 and at 1440 by 900, with
  motion reduced and with scripts off. I clicked every control on the before and the after pages: the report's
  month switch, the training page's answers and checklist, and the dashboard's crew filter and value sort.
  I also clicked T5's controls.
- Loaded the live demo (`base/examples/instant/index.html`) and the website tool page (localhost:4321) at
  390 and 1280 pixels. Neither had script errors or sideways scrolling.

**Note on rounds.** The top-level files in each Level 1 run folder are round 3. The git history says so
("round 3 Level 1 results"), and so do the timestamps: round 1 at 01:17, round 2 at 01:26, top level at 01:56.
The run notes say "Two rounds ... This folder's top-level files are round 2". The earlier independent review
(scores of 69, 70 and 58; "None of the three reaches striking"; the dashboard "No") judged round 2. **No
recorded quality review covers round 3, which is what the README and the demo now show.** Part of this
review fills that gap.

## Scores

| Criterion | Target | Score | Points lost for |
| --- | --- | --- | --- |
| Level 1: immediate value | 95 | **80** | See below |
| Level 1: zero configuration | 100 | **85** | See below |
| Level 2: practical business value | 90 | **77** | See below |
| Level 2: personal assistant usability | 90 | **68** | See below |
| Level 3: engineering utility | 90 | **79** | See below |
| Level 3: integration flexibility | 90 | **82** | See below |
| Differentiation between levels | 95 | **85** | See below |
| Consistency with product purpose | 95 | **84** | See below |

None of the eight reaches its target. The two lowest scores are Level 2 usability and Level 3 utility.

### Level 1: immediate value, 80 of 95

**Seen.** In round 3, all three pages keep everything. `check_preservation.py` kept 25 of 25, 45 of 45 and 64 of 64
pieces of text, and the one picture in each. `check_contract.py` passed each page and its reply. My browser test
gave the same results before and after:

- Report: September shows $71,500, 19, 38% and $3,763.
- Training: an answer opens, and the checklist reads "2 of 5 done".
- Dashboard: Crew A shows 5, 118, $9,830 and 80% with 5 rows; sorting by value puts Client 05 at $480 first.

With scripts off, no text is hidden. Round 3 fixed most of round 2's defects:

- The report's phone opening is 506 px of 844, so the title and the first two figures are on the first screen.
  The figures are 33 px, up from 26.
- The dashboard now has a slim header (98 px), and its four figures lead the first screen. There is no
  count-up, and the table shows each job as a card on a phone.
- The training page's comparison table is stacked pairs, with no sideways scroll.

My quality judgement of round 3: the report about 78 and worth keeping; the training page about 74 and worth
keeping; the dashboard about 70 and worth keeping, but restrained.

**Lost (15):**

- (-5) The wow is moderate. The before pages are already tidy chatbot output, and the dashboard change reads as
  a neat dark restyle, not a striking one. Each figure card is half empty: the label sits at the top and the
  figure at the bottom.
- (-4) All three inputs carry an embedded photo, and all three come from one invented landscaping business.
  Most chatbot artifacts have no picture. The no-photo path (`ak-field`) was called "a murky, nearly empty
  gradient" in round 2 and has not been run since.
- (-3) No run happened in a chat app, and no person has looked at a result. The before pages have no recorded
  source, yet the captions say "a page a chatbot made".
- (-2) The training page breaks the guide's own length rule. On a phone it is 1.61 times the old length
  (2,321 px to 3,730 px); `INSTANT.md` line 65 allows "no more than about half again".
- (-1) Small faults: the report's table header pills look like buttons but do nothing; the training page's
  "UP FROM" label reads awkwardly.

### Level 1: zero configuration, 85 of 100

There is no install and no account, and the setting is `"configuration": "none"`. It is one message, sent in
the chat that already has the artifact (README lines 26 to 40).

**Lost (15):**

- (-10) The prompt works only if the chat app fetches an 18 KB raw GitHub file and uses its kit's style and
  script word for word. No run has fetched it. Each run note says the link "was read as this branch's
  `base/INSTANT.md`" and that the session "fetched nothing". The earlier `link-run` used `curl` in a coding
  session, not a chat app's browsing tool.
- (-3) The fallback (paste the file) appears only in `guides/1-instant.md` line 58, not on the README.
- (-2) "Update the artifact directly" depends on each app's artifact or canvas feature. That is untested.

### Level 2: practical business value, 77 of 90

The six commands cover the recurring jobs: enhance, create, update, brand, communicate and reshape
(`ASSISTANT.md` lines 17 to 25). The simulated outputs look business-ready. I rendered T1, T3 and T4, and each
is branded, dense and with gaps marked `[needs: ...]`. T2 kept October's design byte for byte. T5 keeps every
word and control; I re-ran its controls myself.

**Lost (13):**

- (-4) Simulation only. T1 and T2 were partial: each added a derived figure that the criterion did not allow.
- (-3) `ASSISTANT.md` changed after the run and was not run again. `INSTANT.md` also changed: T5 counted up
  dashboard figures, which the current guide forbids. That second change is not disclosed.
- (-3) No reviewer gave the "would the owner send it?" verdict that `level-2-tests.md` line 45 requires.
- (-2) The business guide demonstrates only create-from-notes jobs. The update, brand and client email outputs
  exist in the run but are not shown.
- (-1) T3's friction notes say the rules forced the storyteller voice onto four logistics facts. The "Turn this
  into a deck" command was never tested.

### Level 2: personal assistant usability, 68 of 90

**Lost (22):**

- (-10) No live platform has run it. Every one of the six named platforms is "not tested", and T7 (memory
  across chats) was not run.
- (-4) The set-up is heavier than "paste once". It means 4,358 characters of instructions, two files (22.5 KB
  and 18 KB) and a Brand block. No platform's limits were checked. The acceptance line "under 4,000 characters"
  holds only if the header paragraph is dropped: 3,936 without it, 4,358 as shipped.
- (-3) The guidance for GrokBot and Muse is generic ("wherever it keeps standing instructions"), with no
  confirmed place to put it.
- (-3) Only one paraphrase was tested ("Can you make this nicer?"). The simulation ran in a Claude Code
  sub-agent whose harness also loaded `CLAUDE.md` and `AGENTS.md`; the friction notes disclose this.
- (-2) The rules still clash. The artifact's own brand and the saved Brand both apply (T5). On how many moving
  parts a page may have, the "at least five moves" rule meets a cap of three.

### Level 3: engineering utility, 79 of 90

The parts:

- The skill folder is in the Agent Skills layout, with its references, assets, scripts and evals inside it.
- The checkers use the standard library only. They return clear exit codes (0, 1 or 2), offer `--json` and an
  importable `compare()`, and their 15 tests pass.
- The instant kit can be reused.
- The reference runs carry friction notes.
- The scored library and the MCP server's tools pass the test client.

**Lost (11):**

- (-5) The checkers promise more than they check. I built inputs to break them.
  - `check_preservation.py` said KEPT, exit 0, when a duplicate table row was dropped, when values were swapped
    between rows, and when an invented sentence was added ("up 40%, says owner Jane Doe"). It checks whether
    each piece of text appears somewhere, not how often or in which cell. It has no check for added content,
    even though the tool's main promise is "invents no facts".
  - `check_contract.py` passed a page that loads outside files through `@import`, a CSS `url()`, `srcset`,
    `<audio>` and `<link rel=preload>`. The same page hides content with `display:none` and with an inline
    `opacity:0`, and has a reduced-motion rule that covers none of its animations.
- (-3) The browser control test that the Level 1 and T5 evidence rests on is not shipped, so an engineer cannot
  repeat "every working part still works".
- (-2) `evals.json` has no runner and is scored by hand, and 5 of its 7 cases were never run.
- (-1) `site.json` says "13 unit tests"; 15 run.

### Level 3: integration flexibility, 82 of 90

The routes are a skill folder, a Claude Code plugin, an optional MCP server (with `--read-only`), the command
line, a Python import, a GitHub Actions step and a single-file fallback. Each part works alone, and the MCP
server is optional, as the standard asks.

**Lost (8):**

- (-3) Untested routes:
  - Codex
  - the open skills installer
  - installing the plugin from GitHub (only a local copy was tried)
  - the MCP server inside a desktop client
  - the Actions snippet
- (-3) The checkers have no package (for example on pip) and no Node or JavaScript version for web pipelines.
- (-2) The output contract and the `--json` report have no version number and no schema, so a program cannot
  pin them.

### Differentiation between levels, 85 of 95

Each level has its own file, guide, audience and card: `INSTANT.md`, `ASSISTANT.md`, and the skill with its
checkers. `check_project.py` enforces the difference.

**Lost (10):**

- (-5) The business guide's "Pick your job" section is mostly one-shot raw-URL prompts, which are the shape of
  Level 1, not commands to an assistant that has been set up.
- (-3) Level 2's distinct value (updating in the same design, brand recall, the client email) is not shown to
  a reader.
- (-2) Level 3's "Neither" route and its reference runs reuse Level 1 and Level 2 material.

### Consistency with product purpose, 84 of 95

All three levels serve one job: design the person's own content and lose nothing. **Lost (11):**

- (-4) Scope spreads past the one job: emails, decks, social pictures, inspiration filing and a scored library.
  `AI-INSTRUCTIONS.md` says emails belong to Web Sections, while `ASSISTANT.md` takes them on and says "this
  file wins".
- (-7) The status and evidence have drifted out of step with the work:
  - README line 130 and the website say "Tested in Claude so far", but `site.json` marks Claude "not tested".
  - README line 131 says "one fresh AI session" ran the prompt; the runs show three artifacts over three
    rounds.
  - The run notes call round 3 "round 2", and `site.json` says "Round 2, all three".
  - Three `note.md` files link to `quality-results/README.md#three-levels-30-november-2026`, a section that
    does not exist. `check_links.py` does not check anchors.
  - `quality-results/README.md` has no rows for the 30 November level runs or for the Level 2 run.
  - `AGENTS.md` line 59 says "five jobs"; the business guide lists six.

## Does each level deliver distinct, demonstrable value?

- **Level 1: partly.** It is distinct and has been shown. I reproduced three recorded runs that keep every word
  and working part, with an obvious redesign. It has not been shown where it is meant to work: in a chat app
  that fetches the link, on an artifact with no picture, by a person. No recorded quality review covers the
  shipped round 3.
- **Level 2: partly.** The capability is distinct: a saved brand, updating last month's page in its design, and
  a client email. Its evidence is one simulation run on earlier versions of the instructions, with T7 not run,
  no "would send" verdict and none of the six platforms tested. A reader of the guide cannot see the distinct
  value.
- **Level 3: yes, with a caveat.** The parts work alone, are tested and give what Level 2 does not: exact
  scripts, a kit, a library and an MCP server. The checkers are shallower than their descriptions, and the
  browser test is missing.

## Is the evidence honest?

**Mostly, yes.** Tested, simulated and not tested are kept apart:

- Every platform is "not tested" except a clearly labelled "Simulated assistant".
- The partial results for T1 and T2 are recorded against criteria written before the run.
- Changes made after the run are disclosed as not run again.
- Each run note says "not run in a chat app, in ChatGPT or Gemini, or by a person".
- The earlier, critical quality review is kept unedited.
- Function claims I re-ran held exactly.

**Claimed but not run or not recorded:**

1. `site.json` Level 2 `quality` says "the independent rubric review scored Level 2's business value and
   assistant usability". Level 3 `quality` says an independent reviewer "scored engineering utility and
   integration flexibility ... see quality-results/README.md". No such review is recorded there. These fields
   claim a result before it exists.
2. "Tested in Claude so far" (README line 130, the website status) reads as a platform test. The runs were Claude
   models in Claude Code sub-agents playing a chat app; the standard's own word for that is "simulated". The demo
   page's title, "three real runs", invites the same reading.
3. The run notes call the shipped round 3 "round 2", which makes it easy to read the round 2 review as covering
   the current demo pictures.
4. The browser control tests and the checker runs by "the coding session that set up the test" left no raw
   output in the repository. I re-ran them and they hold, but they are recorded only as summaries.
5. `level-2-tests.md` does not say that `INSTANT.md` changed after T5.

## The five changes that would raise the scores most, most valuable first

1. **Run the Level 2 test scripts T1 to T7 on live platforms: at least a Claude Project and a ChatGPT Project
   or GPT, then Gemini.** Use the current `ASSISTANT.md`. Have a separate reviewer give the "would the owner
   send it?" verdict for each. *Needs the owner or a person.* An engineer can first re-run the simulation on the
   current text. This raises Level 2 usability and business value most.
2. **Run the Level 1 prompt in real Claude.ai, ChatGPT and Gemini chats, with the raw link fetched.** Use at
   least one artifact the chatbot made itself with no embedded picture, and a person judging the result. Record
   the conversation links, what each app fetched, and both checkers' results. Add the fallback ("can't open
   links? paste the file") to the README. *Needs the owner or a person* for the platforms; an engineer can tune
   the no-photo opening and add a no-photo run first.
3. **Harden the checkers and ship the browser test.** *An engineer can do it.*
   - Preservation: count repeated text, keep table cells in their rows and columns, and report added text
     (new numbers, names, dates) as "added: check".
   - Contract: catch `@import`, CSS `url()`, `srcset`, media, preload, `display:none` and inline hiding, and
     check that the reduced-motion rule covers each animation.
   - Ship the Playwright control-parity test as an optional `scripts/check_controls`.
   - Add a test for each case above, version the `--json` output, and add a runner for `evals.json`.
4. **Show Level 2's distinct value in the business guide.** Add before and after pictures of "do this month's
   update" (T2), "use our brand" (T3) and the client email (T4) from the recorded run. Recast "Pick your job" as
   plain-word requests to an assistant that has been set up, with the one-shot prompts as a fallback. *An
   engineer can do it*; the owner approves the words.
5. **Repair the evidence drift.** *An engineer can do it.*
   - Write the round 3 quality review into `quality-results/README.md` under the heading the run notes link to.
   - Fix "two rounds / round 2" in the notes and in `site.json`, and change "13" tests to 15.
   - Replace "Tested in Claude so far" with "run by Claude AI sessions; no platform tested".
   - Remove the forward claims from the Level 2 and Level 3 `quality` fields until a review is recorded.
   - Make `check_links.py` check anchors.
   - Trim `ASSISTANT.md` under 4,000 characters as shipped.
   - Fix "five jobs".

## The single biggest gap

No live platform has run either the Level 1 prompt, including fetching its link, or the Level 2 standing
instructions. All the functional evidence comes from Claude sessions in Claude Code playing a chat app.
