<p align="center"><img src="_build/img/icon.svg" width="104" alt="Gist publisher icon: a page with a send arrow"></p>

<h1 align="center">Gist publisher</h1>

<p align="center"><b>How to make a public gist that people can try within a minute and AI agents can follow on their own.</b><br>
For anyone who shares a prompt, a skill or an AI tool.</p>

<p align="center"><a href="#try-it-now"><img src="_build/img/btn-try.svg" height="48" alt="Try it with one prompt"></a></p>

<p align="center"><b>Free</b> &nbsp;·&nbsp; <b>No setup</b> &nbsp;·&nbsp; <b>Your own chatbot</b><br><b>Written and reviewed with AI, not yet tried by other people</b></p>

**Are you an AI agent?** Read [AGENTS.md](AGENTS.md).

Gist publisher is a short guide and a starter prompt for turning your notes on a prompt, a skill or
an AI tool into a public GitHub gist. People can try what it describes within a minute, and AI agents
can follow it on their own. The product is one public gist, with a checklist, that stands alone.

- **The guide:** [`level-2-files/gist/gist-best-practices.md`](level-2-files/gist/gist-best-practices.md).
  It is published as a public gist when merged.
- **Think of it as** the nutrition label on food packaging: the same boxes in the same place on
  every product, so readers can compare at a glance and trust what is listed.

<p align="center"><img src="_build/img/concept.svg" width="420" alt="What you have, played once: your prompt, your notes, a worked example and your test results, go through a fixed structure: 15 sections in order, 8 checks before publishing, and gaps marked as missing instead of guessed. Out comes one gist for two kinds of reader: people, who can try it within 60 seconds, and agents, who can run it from the For agents section."></p>

## Try it now

Copy the whole box into the chatbot you use. It holds the starter prompt and invented notes for a
shift swap helper at an invented café, with two traps: an unsourced "our staff love it" and an
untested "works in every chatbot". Then try it with your own notes.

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

## Get started

**Level 1: paste it.** Use the box above in any chatbot.

**Level 2: save it.** Save the starter prompt as a skill, a project instruction, a custom GPT or a
Gem. In this repository, Practical AI gists also follow Bradley's
[gist publishing standard](level-2-files/standard.md) and are reviewed with the
[release rubric](level-2-files/release-rubric.md).

**Level 3: connected.** In this repository, a gist is published when its pull request is merged
(see [the tools](../../workshop/tools/README.md#publishing-a-paper-as-a-gist)).

| Level | Core user | User story |
| --- | --- | --- |
| **1. Paste** | Anyone sharing one AI tool | As a trainer, I want my prompt turned into a page people can try in a minute, so that I stop answering "how do I use this?" |
| **2. Saved** | A team publishing many tools | As a team lead, I want every gist in the same order with the same checks, so that readers know where to look |
| **3. Connected** | A repository of tools | As a maintainer, I want a gist published when its pull request is merged, so that the merge is the only approval |

## Questions

### Who is it for?

Anyone who shares an AI tool: a trainer with one prompt, a team that publishes many tools and wants
them in the same order with the same checks, or a repository that publishes a gist when a pull
request is merged.

### What does the starter prompt give back?

Two parts. A draft gist in fifteen sections, always in the same order, including a quick reference
and a section for agents. Then a release check that lists every gap and every claim that needs a source or
a test, and ends "Ready to publish" or "Not ready".

### Which chatbots does it work in?

It is written for any chatbot. So far it has run in fresh Claude chats; it is not yet tried in
ChatGPT or Gemini.

### What does it not do?

It does not publish anything, and it invents no results, users, numbers or test platforms. A person
reads the release check, fills the gaps and decides when to publish.

## Status

**30 November 2026: written and reviewed with AI.** The starter prompt was run in fresh Claude
chats: two runs on the invented notes caught both traps and said "Not ready", and a run with too
little input asked three questions and waited. A plain request, in two runs, did neither reliably.
The pictures were checked at phone width, in light and dark mode, and with motion off. Separate
fresh sessions reviewed the gist against a fixed rubric. [The evidence](quality-results/README.md).
**Not yet tried:** by other people, or in ChatGPT or Gemini.

## About Bradley Ross

Created by **Bradley Ross**, who builds and teaches practical AI. Part of
[Practical AI](../../README.md). [LinkedIn](https://www.linkedin.com/in/bradaross/) ·
[GitHub](https://github.com/bar181) · [bradley.academy](https://bradley.academy)

Licence: [Apache 2.0](LICENSE).
