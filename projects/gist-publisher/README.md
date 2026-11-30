<p align="center"><img src="_build/img/icon.svg" width="104" alt="Gist publisher icon: a page with a send arrow"></p>

<h1 align="center">Gist publisher</h1>

<p align="center"><b>Turn any AI project into a public GitHub Gist that a newcomer can use within a minute and an AI agent can follow on its own.</b><br>
For anyone who shares a prompt, a skill or an AI tool, and for teams publishing a library of them.</p>

<p align="center"><a href="#try-it-now"><img src="_build/img/btn-try.svg" height="48" alt="Try it with one prompt"></a></p>

<p align="center"><b>Free</b> &nbsp;·&nbsp; <b>No setup</b> &nbsp;·&nbsp; <b>Your own chatbot</b><br><b>Draft: built and reviewed by AI, not yet tried by a person</b></p>

**Are you an AI agent?** Read [AGENTS.md](AGENTS.md).

Most AI tools are shared as one long prompt. Nobody can tell in 15 seconds what it does, try it
without setup, or tell what was tested and what is hope. Ask a chatbot to write the page and it
fills every gap with something that sounds right.

- **One order, every time.** Fifteen sections, arranged so the value, the starter prompt and the
  quick reference come first, and setup, agents and evidence follow.
- **Gaps stay visible.** Anything your material cannot back is marked `[MISSING]`, never guessed.
  "Designed for" and "tested on" are kept apart.
- **Nothing ships untested.** Eight release gates: the starter prompt run in a fresh chat, links
  checked, claims backed, and an independent review in a separate session.

**Think of it as** the nutrition label on food packaging: the same boxes in the same place on every
product, so readers can compare at a glance and trust what is listed.

<p align="center"><img src="_build/img/concept.svg" width="420" alt="From project to public gist, played once. Your project: its README, its skill file, a worked example and its evidence. These go through the standard: 15 sections in order, 8 release gates, and any gap stays marked as missing instead of being filled with a guess. Out comes one gist with two kinds of reader: people, who can try it within 60 seconds, and agents, who can run it from the For agents section."></p>

## What you get back

<p align="center"><img src="_build/img/result.webp" width="640" alt="Screenshot of a chat. The starter prompt and invented notes for a shift swap helper, then the draft gist: its title, value line and quick reference, with designed for every chatbot kept apart from tested on Claude once, gaps marked missing, and the verdict: not ready, with the gaps listed."></p>

<p align="center"><sub>The tool's real answer to the invented example below, in a plain chat window and shortened.
<a href="base/examples/shift-swap-helper.md">Read the whole reply</a>.</sub></p>

- **A draft gist** in the standard's 15-section order, ready to fill and publish.
- **A starter prompt** for your tool, the shortest one that shows what it does.
- **A For agents section**: when to use it, inputs, steps, output, checks and safety.
- **A release check**: each gate pass or fail, every `[MISSING]` item, every claim that needs a
  source, and "Ready to publish" or "Not ready".

## Try it now

Copy the whole box into the chatbot you use. It holds the starter prompt and invented notes for a
shift swap helper at an invented café. The notes hide two traps: an unsourced "our staff love it"
and an untested "works in every chatbot". Then try it with your own project's notes.

```
You are a gist editor for practical AI tools. Turn my project notes into a draft public GitHub Gist that a newcomer can use within a minute and an AI agent can follow on its own.

Rules:
- Use only the facts in my notes. Where something is missing, write [MISSING: what is needed]. Never invent results, users, numbers, quotes or test platforms.
- Keep "designed for" and "tested on" apart. A platform counts as tested only if my notes say it was tried there.
- Plain language, short paragraphs, tables with two columns at most.
- Mark anything you assumed with (assumed).

If my notes do not say what the tool does, who it is for and what the user gives it, ask me for only those, in one message, and wait.

Otherwise reply with two parts.

Part 1, the draft gist, with these sections in this order:
1. Title
2. One-sentence value
3. Quick reference: a two-column table with what it does, who it is for, the problem it solves, skills and software needed, time to start, setup, cost and licence, designed for, tested on, status
4. Get started: one copy-and-paste prompt that works on its own
5. Overview and core concept, with one analogy
6. How it works
7. Practical use cases: three
8. Worked example and results
9. Where the value comes from
10. For business users
11. For developers
12. For agents: when to use it, inputs, steps, output, checks, safety
13. Evidence
14. Limitations and status
15. Resources, author and licence

Part 2, a release check: list every [MISSING] item and every claim that needs a source or a test, then end with "Ready to publish" or "Not ready:" and the gaps.

My project notes:
Shift swap helper. A prompt for small cafés and shops. The manager pastes the week's rota and the swap requests from the staff group chat, and gets back a table of agreed swaps, plus any swap that leaves a shift without a key holder. Made by Priya at Cedar Lane Café (invented). Our staff love it. Works in every chatbot. Tried once in Claude on invented messages from a 9-person rota; it caught one swap that left Saturday without a key holder. Free. Apache 2.0.
```

## Before and after

The same invented notes, sent to two fresh chats each way on 30 November 2026.

| What happened | Plain request: "write a public GitHub Gist for my tool" | The starter prompt |
| --- | --- | --- |
| "Our staff love it" (no source) | Stated as fact in one of two runs | Left out of the evidence in both |
| "Works in every chatbot" (tried in one) | Stated as fact in one of two runs | Kept as "designed for", apart from "tested on: Claude, once", in both |
| The tool's prompt (not in the notes) | Written new in both; labelled a draft in one | Labelled a draft, with the original listed as missing, in both |
| Quick reference, section for agents, verdict | In neither run | In both runs |

Two runs a side is a small sample. The unedited replies are in [the evidence](quality-results/README.md).

## Get started

**Level 1: paste it.** No setup. Use the box above, or paste [`base/starter-prompt.md`](base/starter-prompt.md)
into a new chat and add your notes. For a whole project folder and the full release check, paste
[`base/SKILL.md`](base/SKILL.md) instead.

**Level 2: save it.** In Claude, add `base/SKILL.md` as a skill in a folder named `gist-publisher`,
or paste it into a Project's instructions. In ChatGPT or Gemini, use a Project, a custom GPT or a
Gem. In this repository, copy [`base/template/gist-template.md`](base/template/gist-template.md)
to `projects/<slug>/level-2-files/gist/<name>.md`. This project's own gist is the
[idea file](level-2-files/gist/gist-publishing-standard.md).

**Level 3: connected.** A GitHub Actions workflow publishes the gist when it is merged to `main`,
with a gists-only token. Set-up and status are in [`level-3-files/`](level-3-files/README.md).

| Level | Core user | User story |
| --- | --- | --- |
| **1. Paste** | Anyone sharing one AI tool | As a trainer, I want my prompt turned into a page people can try in a minute, so that I stop answering "how do I use this?" |
| **2. Saved** | A team publishing many tools | As a team lead, I want every gist in the same order with the same release gates, so that readers know where to look |
| **3. Connected** | A repository of tools | As a maintainer, I want the gist published when the pull request is merged, so that the merge is the only approval |

## Questions

<details>
<summary><b>Does it publish the gist for me?</b></summary>

Not from a chat. It drafts and checks; you publish. In this repository, merging the pull request
publishes it through the workflow in [Level 3](level-3-files/README.md).
</details>

<details>
<summary><b>Why does it mark so much as missing?</b></summary>

On purpose. A gap you can see is better than a guess that reads well. Each `[MISSING]` item is
something a reader would need.
</details>

<details>
<summary><b>What are the 15 sections and the 8 gates?</b></summary>

They are in [the standard](base/standard.md), written by Bradley Ross. The gates are summarised in
[the skill](base/SKILL.md) and scored by [the release rubric](base/template/release-rubric.md).
</details>

<details>
<summary><b>What should I check before I publish?</b></summary>

Run your starter prompt in a brand-new chat and keep the reply. Open every link and picture on a
phone. Get an independent review in a separate chat, with a rubric written first. Never put
anything confidential in a gist: a secret gist is not private.
</details>

## Status

**30 November 2026: draft.** Built and reviewed by AI. The starter prompt was run three times in
fresh Claude sessions on two different models, on an invented project; both normal runs caught both
traps, and the missing-input run asked its three questions and waited. The pictures were tested
in light and dark mode, with reduced motion and at phone width. The publishing workflow has
released one gist. [The evidence](quality-results/README.md).
**Not yet tried:** by a person, in ChatGPT or Gemini, or on a real project other than this
repository's own.

## About Bradley Ross

Created by **Bradley Ross**, who builds and teaches practical AI. Part of
[Practical AI](../../README.md). [LinkedIn](https://www.linkedin.com/in/bradaross/) ·
[GitHub](https://github.com/bar181) · [bradley.academy](https://bradley.academy)

Licence: [Apache 2.0](LICENSE).
