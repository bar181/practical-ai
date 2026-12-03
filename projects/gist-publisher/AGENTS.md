# Gist publisher: instructions for agents

You are here because a person wants a public gist for an AI tool: "make a gist for this", "write
the public gist", or "check this gist before publishing". People start at the [README](README.md).

## The path

| You are asked to | Do this |
| --- | --- |
| Write or check a gist for anyone | Follow [the guide](level-2-files/gist/gist-best-practices.md): its starter prompt is the whole procedure |
| Write a Practical AI gist in this repository | Also follow Bradley's [gist publishing standard](level-2-files/standard.md). Put the gist in `projects/<slug>/level-2-files/gist/<name>.md`, ending with the line `Gist: not yet published.` |
| Run the independent review | A separate fresh session, the [rubric reviewer](../rubric-reviewer/base/SKILL.md) and the [release rubric](level-2-files/release-rubric.md). Give it nothing about how the gist was built |
| Publish | Do not. A person merges the pull request; the [publishing workflow](../../workshop/tools/README.md#publishing-a-paper-as-a-gist) publishes |

## Rules that never bend

1. Invent no results, users, testimonials, statistics or test platforms. Mark gaps `[MISSING]`.
2. Keep "designed for" and "tested on" apart.
3. Run the starter prompt in a fresh session and keep the actual reply before calling it tested.
4. A public gist is a general guide for readers: no repository paths, internal files or model names in it.
5. Close every Practical AI gist with the author block: Bradley Ross, LinkedIn, GitHub, bradley.academy.
6. Leave published gists as they are unless a person explicitly asks for an update.
7. Never publish or merge without a person's approval.

## Where things are

| You need | Go to |
| --- | --- |
| The gist | [`level-2-files/gist/gist-best-practices.md`](level-2-files/gist/gist-best-practices.md) |
| The standard and the release rubric | [`level-2-files/`](level-2-files/README.md) |
| The pictures | [`_build/img/`](_build/img/) |
| The evidence | [`quality-results/`](quality-results/README.md) |
