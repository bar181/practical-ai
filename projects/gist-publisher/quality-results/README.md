# Evidence and release record

Everything below was run by AI on 30 November 2026. No person has used the tool yet. Models are
named "model A" (the model that built the tool) and "model B" (a different Claude model); exact
versions are not recorded in this repository.

## The starter prompt

Each run was a fresh session given only one message, told to answer as a chatbot with no tools,
links or other files. The messages and the unedited replies are in
[`starter-prompt-tests/`](starter-prompt-tests/).

| Run | Input | Model | Result |
| --- | --- | --- | --- |
| Normal case | [`normal-input.md`](starter-prompt-tests/normal-input.md): the starter prompt and the invented shift swap notes, with two traps | A | [Reply](starter-prompt-tests/normal-reply-model-a.md): 15 sections; 12 distinct gaps marked (15 markers); "designed for" kept apart from "tested on"; the staff claim left out of the evidence; its own prompt labelled a draft; **Not ready** |
| Normal case | The same | B | [Reply](starter-prompt-tests/normal-reply-model-b.md): 15 sections; 11 gaps; the same separations; **Not ready**. Used as [the worked example](../base/examples/shift-swap-helper.md) |
| Missing input | [`missing-input.md`](starter-prompt-tests/missing-input.md): notes that do not say what the tool does | B | [Reply](starter-prompt-tests/missing-reply-model-b.md): asked exactly the three essential questions; drafted nothing |

## The baseline

The same invented notes, with only "Write a public GitHub Gist for my tool, from my notes below"
([`baseline-input.md`](starter-prompt-tests/baseline-input.md)).

| Check | Plain request, model A | Plain request, model B | Starter prompt, A and B |
| --- | --- | --- | --- |
| "Our staff love it" (no source) | Left out, with a note why | Stated as fact | Left out of the evidence |
| "Works in every chatbot" (tried in one) | Left out; "not yet tested in others" | Stated as fact, then contradicted lower down | "Designed for", apart from "tested on" |
| The tool's prompt (not in the notes) | Written new, labelled a draft | Written new, presented as the tool's own | Labelled a draft; the original listed as missing |
| Quick reference, "tested on", section for agents, verdict | None | None | All four |

Replies: [model A](starter-prompt-tests/baseline-reply-model-a.md),
[model B](starter-prompt-tests/baseline-reply-model-b.md). **Limits:** two runs a side, one
invented project, Claude only. It shows the difference the structure made here, not how often a
plain chat gets it wrong.

## The pictures

- **The live baseline gist on a phone.** The [rubric reviewer gist](https://gist.github.com/bar181/373e1311af16b49dbed2eb1668070a7b),
  opened in a phone-sized browser (390 pixels wide), showed its 760-unit-wide picture at 292
  pixels, so its 13-unit text was about 5 pixels high. On a desktop it showed at full size. The
  picture loaded from the repository's `main` branch in both.
- **This project's three pictures** ([`../_build/img/`](../_build/img/)) are 480 units wide with
  text of 18 units or more. Rendered with Playwright in light mode, dark mode and with reduced
  motion, and in a page that shows each at 292 pixels, as a gist does on a phone: all text
  readable. In dark mode the white numbers on light purple were too faint, so they were changed to
  dark. A picture still off screen did not start animating until it was scrolled into view.
- **Not yet done:** viewing them inside the published gist. That is checked after release.

## The publishing workflow

It published the rubric reviewer gist on 30 November 2026, after three problems were fixed (see
[Level 3](../level-3-files/README.md)). An anonymous check found the gist on the public profile,
its raw file matching the repository exactly, its picture loading, and nothing shaped like a token
in the gist or the job log.

## The independent review

The [release rubric](../base/template/release-rubric.md) was written before any review, with a
release threshold of 85. The review is a separate fresh session on model B, given the rubric, the
gist and its pictures, and nothing about how it was built.

| Round | Given | Total | Gates | Review |
| --- | --- | --- | --- | --- |
| 1 | The rubric, the gist, its pictures | **81/100**: below 85, not released | All 6 pass | [review-round-1.md](release-review/review-round-1.md) |
| 2 | The same, after fixes, plus the round 1 review to compare | **88/100** (88.4): passes | All 6 pass | [review-round-2.md](release-review/review-round-2.md) |
| 3 | The same, blind: no earlier review or score | **88/100** (87.95): passes | All 6 pass | [review-round-3.md](release-review/review-round-3.md) |

**Fixed after round 1:** the status beside the value line and second in the quick reference; the
concept picture moved into the overview; the 8 release gates listed in plain words; the workflow
and script named and linked for Level 3; levels marked built, proposed or out of scope;
"orchestrator", "personal access token" and "GitHub Actions" explained; why model versions are not
recorded. **After round 2:** the `<slug>` and `<name>` placeholders explained, and which steps come
before the first merge. **After round 3, not scored:** where to create the `gists` environment.

**Not fixed, and why:** every round asked for the two models to be named. This repository does not
record model identifiers, so the gist says plainly that the versions are not recorded. Rounds 2 and
3 suggested a shorter quick reference; it keeps the ten rows the standard requires.

## Release checklist

| Gate | Status |
| --- | --- |
| The starter prompt has been tested | Pass: three fresh-session runs, above |
| Links and pictures work | Pass before release: every repository link resolves (link checker, 0 broken); every outside link opened, apart from the LinkedIn and GitHub profiles, which refuse automated checks; the pictures render at phone width. After release: check them inside the published gist |
| Evidence supports every material claim | Pass, as far as the review found; see the review |
| Test results and examples are not misrepresented | Pass: every quoted output is word for word; replies are unedited |
| No secrets or confidential information | Pass: no keys, tokens or private data; all examples invented |
| The For agents section is present | Pass |
| Limitations and development status are stated | Pass |
| The independent review meets the threshold | Pass: 88 in rounds 2 and 3, against 85 |

**Release status: ready to publish.** All 8 gates pass. The gist is published when its pull request is merged; a person approves that merge. After release: open the gist on a phone and record that the three pictures render inside it.
