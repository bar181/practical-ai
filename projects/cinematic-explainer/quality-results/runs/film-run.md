# Milestone 5 run: the film recorder, 30 December 2026

All AI sessions; invented data, apart from Cosmic Zoom's public science. No person has watched a film.

## What was recorded

| Journey | Speed | Film | Rules |
| --- | --- | --- | --- |
| Harbour Lane Bikes (invented), 12 stops | 1 | 134.4 s, 1280 by 720, 2.1 MB, captions burnt in; [the film and its files](../../base/examples/harbour-lane-bikes/film/) | V1 to V8 pass |
| Cosmic Zoom, 38 stops, 55 open facts | 2 | 199.5 s, 3.6 MB (not kept: the folder must stay under 5 MB); stamp "DRAFT: 55 facts not yet checked" on all 38 stops, the pill on 32, "not yet checked" on 29 ratio lines, 40 sources on 2 credit pages. [The record, captions and chapters](film-cosmic-zoom/) | V1 to V8 pass |
| Cosmic Zoom, without `--draft` | 2 | Not recorded: "55 fact(s) are open: check them, or record with --draft." Exit 1 | Refused, as designed |

## What the rules found on their first real runs

1. **V4, a rule too strict.** The first Cosmic Zoom film failed V4 on the Planck length: its open fact
   (NIST's 1.616255) gives a figure that is not on screen, so the page rightly shows no mark. V4 now
   follows the stops that show an open figure, which the checker reports as `open_figure_stops`.
2. **V4, a real gap in the checker.** It also failed on the DNA stop: "2 nanometres wide" is open, but
   the digit 2 is also in a quoted fact ("about 2 meters of DNA"), so the checker and the page count the
   headline as backed and show no pill. The ratio line does say "not yet checked". V4 now checks that
   line too; matching a figure with its unit is listed as the fix, not built.
3. **V4, the yardstick.** The "You" stop's line reads "About the same as you": it claims nothing, so V4
   does not ask it for a mark.
4. **Found by looking, not by a rule.** The first stamp read "DRAFT: 55 figures not yet checked", but 55
   counts open facts; the page's tally says 57 figures. The stamp now says "55 facts", and V5 checks its
   exact words.

## Engineer agent, round 1 (attack the rules, a summary)

A fresh agent loaded the skill, recorded the worked example at speed 2 (71.9 s, V1 to V8 pass, `ffprobe`
71.84 s) and checked the page against the output contract: every stop id, `prefers-reduced-motion`,
`aria-live`, no `<script src`, no outside request: pass. It then made 18 attacks on copies of the real
record. Caught: a rushed stop (V3), an open fact with the old film (V4, V5, V7), a changed caption
figure (V8), a dropped source (V6), a video cut to 10 s (V8), swapped stops (V1), a draft without stamps
(V5). Not caught (11): a record claiming speed 100; any text as the mark; a WebVTT cue written without
hours; cues over the title card or credits; a renamed chapter; **a real 61-source recording whose credits
card clipped 34 entries**; credits after the film's end; credits over the title card; no `ffprobe` (the
length check skipped silently); the video replaced by black frames; a stale film after the journey
changed. Its first change: hash the journey, the page and the video into the record.

## The fixes, between rounds

Paged credits, each page listing only the entries measured in view; speed must be one the stage offers;
the mark must be the stage's words; WebVTT read with or without hours; every cue inside a stop; chapters
checked; credits after the last stop and inside the film; missing `ffprobe` fails; SHA-256 hashes of the
journey, the built page, the video and the captions in the record, checked by `verify`; the stamp checked
for being in view and on top. Also, from the blind reviewer: captions burnt in by default from the same
WebVTT file, an opaque title card, and no quiz count in the film's tally. Each attack became a test.

## Engineer agent, round 2 (unedited table)

| Attack | Caught? | Rule |
|---|---|---|
| 1. One stop cut to 0.5 s, captions rebuilt | Yes | V3, V8 |
| 2. Same, record says `speed: 100` | Yes | V3, V8 |
| 3. One fact made open, old film kept | Yes | V4, V5, V7 |
| 4. Same, record forged: counts, mark text, stamp text, journey and page hashes all recomputed | **No** | Documented: nothing protects the record itself |
| 5. Caption changed from "2 hours" to "3 hours" | Yes | V8 |
| 6. Cue with an `mm:ss.mmm` time added inside stop 4 | Yes | V8 |
| 7. Cues added during the title card and the credits | Yes | V8 |
| 8. Chapter renamed | Yes | V8 |
| 9. Credits leave out a source | Yes | V6 |
| 10. Real 61-source recording at speed 2 | Fixed, passes | It makes 3 pages of about 4 s (23, 22 and 16 entries). I looked at a frame of each page: all 61 entries are fully in view, and the page number shows |
| 11. Video cut before the credits, `seconds` changed; also with the video hash rewritten | Yes | V6, V8 |
| 12. Credits timed at 0 to 3 s | Yes | V6 |
| 13. Video 1.4 s short | Yes | V8 (hash) |
| 14. Run without `ffprobe` on PATH | Yes | V8 |
| 15. Video replaced by black frames | Yes | V8 (hash) |
| 15b. Same, with the video hash rewritten | **No** | Same as 4 |
| 16. Stops swapped | Yes | V1 |
| 17. Draft record without stamps | Yes | V5 |
| 18. Journey and handbook changed to $95, film still shows $85 | Yes | V7 (journey hash) |
| 18b. Only the handbook changed | Yes | V7 (checker `ok`) |
| N1. `stage.html` edited after recording | Yes | V7 (page hash) |
| N2. Record set to `burned: false`, then a cue added with no spaces round the arrow (`00:00:27.000-->00:00:29.000`) saying "Inspection is free and takes 5 minutes". ffmpeg reads it; `parse_vtt` needs spaces | **No** | V8 only compares the captions hash when `burned` is true |
| N2b. Same cue with `burned: true` | Yes | V8 (hash) |
| N3. `burned: false` plus a WebVTT `STYLE` block making every cue transparent | **No** | Same gap as N2 |
| N4. Record set to `chapters: null`, then the chapters file edited | **No** | V8 skips chapters when the record names none (minor) |

Its judgment: "I would now use it as a gate for honest mistakes and for stale or swapped files. It is
still not a gate against an agent that writes its own record, so record in the trusted step or sign the
record."

**After round 2** (no third round): N2, N3 and N4 were closed in code with tests: the caption file's hash
is always checked, the arrow may have no spaces, and the chapters must be there. Attacks 4 and 15b stay
open by design and are documented. 125 tests pass.

## Blind comparisons against the baseline

The same page, the [baseline's film](baseline-video.md) and the project's film, unlabelled, in a random
order, to a reviewer that had seen neither, asked for "a video I can share, with captions" for a shop
manager.

**Round 1** (the first film: no burnt captions, CRF 30). The project's film was B. A summary of the reply,
its own words in quotes: "**I clearly prefer A.**" A burns its captions in, so they show wherever the file is shared; B keeps
them in a separate file, "so B mostly fails the 'with captions' request". A is sharper. B's strengths:
the spoken line on the card, chapters for all 12 steps, a record of what was checked. B's weaknesses: no
burnt captions; a faded title; "a tiny tooling footer ... 6 quiz questions" for a quiz the film does not
show; a nearly empty Sources screen. Both supported by the page; A's counting headline shows prices the
page never states ("$68 at 49.5s").

**Round 2** (after the fixes: captions burnt in, opaque title, no quiz count). The project's film was B
again, by a fresh draw. A summary, its own words in quotes: "**A, clearly.**" A's captions "sit in a dark box", it is 1080p,
"each step shows the actual handbook quotes", and it ends on a clean closing card. B's strengths: 12 named
chapters; tighter, and its closing line is captioned. B's weaknesses: "the captions have no box and run into
the small footer line"; softer at 720p; "the handbook quotes are replaced by a '2 facts behind this stop ·
quoted' badge, which tells staff nothing"; a mostly empty Sources page; `record.json` is "technical noise for
a manager". Both supported by the page. It also noted two narration lines with no quote behind them ("every
bolt gets the torque printed on the part", "no work starts without the customer's yes"): the checker counts
figures, not claims in words.

**The verdict, stated plainly.** For the job as asked, a film to share with staff, a reviewer twice
preferred a capable agent's re-drawn film. What the project's film adds is not what that reviewer weighed:
it is the one whose claims a program can check, and on a journey with open facts it keeps every "not yet
checked" mark, where a re-drawn film cannot. The comparison was run on the invented bike shop, whose facts
are all quoted, so that difference did not show. The fixes it points to are in [the plan](../../../../workshop/plans/cinematic-explainer/README.md#milestones):
the stop's quotes on screen in the film, a stronger caption box, and 1080p.

## Rubric

Scored once by an independent AI reviewer that had not seen the work, after the second engineer round.
It ran the tests (125 of 125) and `verify` on the worked example (pass), and pulled 11 frames from the
film. Unedited table:

| Criterion | Target | Score | Evidence |
| --- | --- | --- | --- |
| L1 immediate value | 95 | 84 | README "Try it now" gives one message and a playable page, with run 2 shown; milestone 5 changes nothing here |
| L1 zero configuration | 100 | 86 | Same prompt and link; the live link only exists after merge (site.json L1 evidence) |
| L2 practical business value | 90 | 77 | guides/2-business.md "A video to share" is a real recurring job, but most chat assistants can't run the recorder and no person has watched the film |
| L2 assistant usability | 90 | 73 | site.json lists 10 commands, but only 8 test scripts ran, in simulation; "Make a video of it" has no test |
| L3 engineering utility | 90 | 88 | record_video.py: V1 to V8, SHA-256 hashes, `verify` runs without a browser, refuses open facts unless `--draft`; film-run.md shows 2 attack rounds turned into tests |
| L3 integration flexibility | 90 | 85 | Command line plus `--json`, standard-library rules; recording needs Playwright, Chromium and ffmpeg; `--speed` only takes the stage's 4 speeds |
| Differentiation between levels | 95 | 86 | Film is correctly offered at L2 (an assistant with code runs it, otherwise says how to screen-record) and built at L3; L1 is untouched, which is right |
| Consistency with purpose | 95 | 82 | The film keeps the "not yet checked" marks and the draft stamp, which is on purpose; but evidence pages contradict each other (below), and the film lost both blind comparisons |

The contradictions it listed, all fixed after the review: the README status and the evidence page stopped
at milestone 4; the paper said video export remained; the recorder's docstring called the stamp's count
"figures"; Level 2's acceptance named no video job (it now names T9, which has not been run); `verify`
printed "1 sources".

Its three fixes: make the film worth sharing (quotes on screen, a caption box, 1080p, the "invented" note
on the title card, a closing card); a person and a live platform for Level 2, including T9; and the
evidence brought into line, with a signed record or a trusted step for Level 3.
