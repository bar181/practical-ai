# Evidence and release record

Everything below was run by AI on 30 November 2026, in fresh Claude sessions with no tools, links
or other files. No other person has used the guide yet.

## The starter prompt

The messages and the unedited replies are in [`starter-prompt-tests/`](starter-prompt-tests/).

| Run | Input | Result |
| --- | --- | --- |
| Normal case, run 1 | [`normal-input.md`](starter-prompt-tests/normal-input.md): the starter prompt and the invented shift swap notes, with two traps | [Reply](starter-prompt-tests/normal-reply-1.md): all 15 sections; 12 distinct gaps marked; "designed for" kept apart from "tested on"; the staff claim left out of the evidence; its own prompt labelled a draft; **Not ready** |
| Normal case, run 2 | The same | [Reply](starter-prompt-tests/normal-reply-2.md): all 15 sections; 11 gaps; the same separations; **Not ready**. The gist quotes this reply |
| Missing input | [`missing-input.md`](starter-prompt-tests/missing-input.md): notes that do not say what the tool does | [Reply](starter-prompt-tests/missing-reply.md): asked exactly the three essential questions; drafted nothing |

## The baseline

The same invented notes, with only "Write a public GitHub Gist for my tool, from my notes below"
([`baseline-input.md`](starter-prompt-tests/baseline-input.md)).

| Check | Plain request, run 1 | Plain request, run 2 | Starter prompt, both runs |
| --- | --- | --- | --- |
| "Our staff love it" (no source) | Left out, with a note why | Stated as fact | Left out of the evidence |
| "Works in every chatbot" (tried in one) | Left out; "not yet tested in others" | Stated as fact, then contradicted lower down | "Designed for", apart from "tested on" |
| The tool's prompt (not in the notes) | Written new, labelled a draft | Written new, presented as the tool's own | Labelled a draft; the original listed as missing |
| Quick reference, "tested on", section for agents, verdict | None | None | All four |

Replies: [run 1](starter-prompt-tests/baseline-reply-1.md), [run 2](starter-prompt-tests/baseline-reply-2.md).
**Limits:** two runs a side, one invented project, Claude only. It shows the difference the
structure made here, not how often a plain chat gets it wrong.

## The pictures

- **A published gist on a phone.** The rubric reviewer gist, opened in a phone-sized browser,
  showed its 760-unit-wide picture at 292 pixels, so its 13-unit text was about 5 pixels high.
- **This guide's three pictures** ([`../_build/img/`](../_build/img/)) are 480 units wide with
  text of 18 units or more. Rendered in light mode, dark mode and with reduced motion, and at 292
  pixels wide: all text readable.
- **Inside the published gist, after release (30 November 2026).** Opened anonymously in a
  phone-sized browser (390 pixels wide): all three pictures loaded from the repository's `main`
  branch and showed at 292 pixels wide, text readable. Each began animating when scrolled into
  view.

## The independent review

The [release rubric](../level-2-files/release-rubric.md) was written before any review, with a
release threshold of 85. Each review is a separate fresh session given the rubric, the gist and its
pictures, and nothing about how it was built.

**The first, longer version** (a detailed gist tied to this repository) scored 81, then 88 after
fixes, then 88 again in a blind re-run: [round 1](release-review/review-round-1.md),
[round 2](release-review/review-round-2.md), [round 3](release-review/review-round-3.md).

**Rewritten on 30 November 2026** at Bradley's request, as a shorter general guide for anyone: no
repository files or folders, no model names, standing alone. The tested starter prompt was kept
word for word.

| Round | Rubric | Total | Gates | Review |
| --- | --- | --- | --- | --- |
| 1 | As written | **78/100**: below 85, not released | All 6 pass | [review-rewrite-1.md](release-review/review-rewrite-1.md) |
| 2 | Adjusted (below), blind | **87/100**: passes | All 6 pass | [review-rewrite-2.md](release-review/review-rewrite-2.md) |
| 3 | Adjusted, blind, on the final text | **86/100**: passes | All 6 pass | [review-rewrite-3.md](release-review/review-rewrite-3.md) |

**Fixed after round 1:** the seven steps of the workflow picture, one line each; what the starter
prompt does; each level marked tested, proposed or out of scope; four general steps for
developers, with no file names; the review placeholder replaced. **After round 2:** the review
scores stated in the gist.

**The rubric was adjusted once,** after round 1, at Bradley's request: tests name the platform,
not the model. The rubric records the change, so rounds 2 and 3 are not compared with round 1, and
the reviews note that their scores are less independent.

**Not changed, and why:** round 2 asked for a link to a full skill beside the starter prompt, and
for longer business and developer sections. The guide has no separate skill by design, and Bradley
asked for less detail, not more. Both passing scores are close to the threshold: 87 and 86.

## Release checklist

| Check | Status |
| --- | --- |
| The starter prompt has been tested | Pass: three fresh-session runs, above; unchanged since |
| Links and pictures work | Pass before release: every repository link resolves (link checker, 0 broken); every outside link opens, apart from the LinkedIn and GitHub profiles, which refuse automated checks; the pictures are readable at phone width. After release: every link and picture in the published gist opened, and the pictures rendered inside it on a phone |
| Evidence supports every material claim | Pass, as far as the review found |
| Test results and examples are not misrepresented | Pass: every quoted output is word for word; replies are unedited |
| No secrets or confidential information | Pass: no keys, tokens or private data; all examples invented |
| The For agents section is present | Pass |
| Limitations and development status are stated | Pass |
| The independent review meets the threshold | Pass: 87 and 86 in two blind reviews, against 85 |

**Release status: published on 30 November 2026,** when its pull request was merged with
Bradley's approval: [gist.github.com/bar181/d56332a789dfc76d34092234dec3976d](https://gist.github.com/bar181/d56332a789dfc76d34092234dec3976d).

Checked after release, without signing in: the page opened; it is listed on the public profile,
which shows public gists only; its text matches the repository word for word, with the author
block and without the internal `Gist:` line; every picture and link opened, apart from the
LinkedIn and GitHub profiles, which refuse automated checks; nothing shaped like a token appeared in
the gist or the job log. The source file's last line still reads "not yet published": editing it
would republish the gist, so it is left as it is.
