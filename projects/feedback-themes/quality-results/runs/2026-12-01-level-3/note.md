# Run note: Level 3, 2026-12-01

Invented data: 20 invented GitHub issues for an invented command-line tool (`issues.csv`). A coding
agent (Claude, new to the project) followed `guides/3-engineers.md`, loaded `SKILL.md` and
`references/digest-format.md`, and read the scripts it ran. It did not read `base/` or other runs.
No person has reviewed this run yet.

## What was run

| Step | Command | Result |
| --- | --- | --- |
| Tests | `python3 $S/test_scripts.py` | 29 tests, OK ([`tests.txt`](tests.txt)) |
| Number | `number_comments.py issues.csv --column body --source "..." --out comments.json` | 20 comments, C1 to C20, 0 dropped ([`comments.json`](comments.json)) |
| Digest | Written by the agent, 8 themes plus Other, C5 urgent ([`digest.json`](digest.json)) | |
| Check, round 1 | `check_digest.py digest.json` | Exit 0, 0 errors, 0 warnings, first try ([`check-round-1.txt`](check-round-1.txt)) |
| Check, round 2 | `check_digest.py digest.json` and `--strict`, after shortening one 9-word next step found in the contract check | Exit 0 both ([`check-round-2.txt`](check-round-2.txt)) |
| Render | `render_digest.py digest.json --out digest.md`, then a Notes section added by hand | Exit 0 ([`digest.md`](digest.md)) |
| Round trip | `check_reply.py comments.json digest.md` | Exit 0, 17 quotes checked |
| Contract | Item by item against `digest-format.md` and `AGENTS.md` | 7 of 7 parts and 5 of 5 rules met; part 7 only by hand ([`contract-check.md`](contract-check.md)) |
| Break | 12 wrong copies in `break/` | 5 caught, 7 missed ([`break-attempts.md`](break-attempts.md)) |

## What passed

- All 29 unit tests.
- The digest passed the checker on the first run, with and without `--strict`.
- The checker caught a paraphrased quote, a quote spliced from two comments, a stated count off by
  one, and (in a reply) a comment listed under two themes.
- The rendered Markdown reads back through `check_reply.py` with no errors.

## What was unclear in the guide or skill

1. **Notes have no home in the pipeline.** The contract has seven parts; `render_digest.py` writes
   six. The format reference says "The notes are the writer's", but the JSON format has no notes
   field and the guide's step-by-step pipeline does not say to add them. Following the guide
   exactly gives a digest without part 7. Here they were added to `digest.md` by hand.
2. **A one-comment theme.** `SKILL.md` step 3 says "A theme needs at least two comments" and, in the
   next sentence, "An urgent comment is coded like any other, to its own theme if nothing fits."
   Read here as an exception for urgent comments, so C5 has a one-comment theme. The checker accepts
   either reading.
3. **Mood values differ.** `SKILL.md` allows unhappy, happy, mixed or asking; `digest-format.md`
   lists `unhappy | happy | mixed`. "asking" was used for the feature requests; the checker does not
   check mood.
4. **Ties in the headline.** Four themes tie at 3 of 20. The format allows ties, but the headline
   names one theme as "the biggest" with no word that it is a tie, and `render_digest.py` picks the
   first by sort order and ignores `headline.top_theme`. Said in Notes instead.
5. **The issue number is lost.** `SKILL.md` says to keep a name, date or rating with its comment.
   `number_comments.py` keeps only the `--column` text, so C1 maps to issue 101 only by row order.
   There is no option to carry an id or title column. Written down in Notes.
6. **Urgent words miss the developer case.** The guide's Level 3 audience is developers theming
   issues, and the most urgent item here was a secret leaked into public logs (C5). The word list in
   `fb_common.py` has "password" but not "api key", "token", "secret" or "credential", so W1 is
   silent on it. The guide does say the list is not a classifier.
7. **"Next step, eight words or fewer"** is in `SKILL.md` but not in the contract or any script.
   The first draft broke it with 9 words and every script passed.

## Bugs

1. **`check_reply.py` does not check the Act today quote** (break attempt bad-12). It reads only the
   comment and "why" from that table, and the renderer writes the quote without "(Cn)" after it, so
   its quote pattern skips it. An invented quote in the most important row passes. The guide says
   the reply checker checks "every quote anywhere in the reply".
2. **`check_reply.py` ignores the "(n)" on each sorted line and the tally line** (bad-8). A reply can
   say "(3)" over two ids, and a tally that adds to 21 but says 20, and pass. The contract item
   "a tally that equals N" is not checked for a reply.
3. **A dropped urgent comment passes** when its words are not on the list (bad-4, bad-9). Documented
   as a limit, but in this file it is the one comment that matters most.
4. **Minor: a stated percent can be off by one point** (bad-6) because of the rounding tolerance,
   even when the share is exact.
5. **Minor: duplicate keys in `coding`** are resolved silently, last one wins (bad-10, bad-11). Caught
   only when stated counts exist.
6. **Minor: `number_comments.py --help`** crashes with `FileNotFoundError: ... '--help'` instead of
   printing usage. The other scripts print their usage.
7. **Minor: the Other row** in the rendered table has a count and share but no bar.

## Repository checks

Run at the end, as the repository's `AGENTS.md` asks. Both fail, for reasons outside this run's
folder; none of the broken links are in this folder.

- `python3 workshop/tools/check_links.py .`: exit 1, 3 broken links, all to the missing worked
  example `base/examples/plant-shop-reviews.md` (from `README.md`, `guides/1-instant.md`,
  `guides/2-business.md`).
- `python3 workshop/tools/check_project.py projects/feedback-themes`: exit 1, `base/examples/` is
  empty, and `skills/feedback-themes` is not in `.claude-plugin/marketplace.json`. So the guide's
  install line, `/plugin install feedback-themes@practical-ai`, would not find the skill yet.

No script was changed in this run.
