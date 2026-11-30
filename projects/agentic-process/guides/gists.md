# Agentic Process: publish a paper as a gist

> Write a short technical paper about your tool, preview it privately, then share it as a public gist. Step by step, on the website or from the command line.

A gist is a small shareable page of files on GitHub. Every tool in this repository can have one: a
900 to 1,500 word paper that says what the tool does, for whom, how it works and what has been
checked, with an animated picture. Use it to share the tool with people who will never open the
repository.

- **You need:** a GitHub account. For the command line, the [`gh` CLI](https://cli.github.com/) on
  your own computer, signed in with `gh auth login`.
- **Tested:** not yet followed by a person. Written from GitHub's documentation, linked at each step.
  A cloud coding session cannot create gists; run these steps on your own computer.

> [!NOTE]
> **In this repository you do not run these steps for a tool's paper.** Merging its pull request is
> the approval: the [`Publish papers as gists`](../../../.github/workflows/publish-gists.yml) workflow
> copies `quality-results/paper.md`, or an idea file in `level-2-files/gist/`, to a public gist on the
> owner's account. [`publish_gist.py`](../../../workshop/tools/publish_gist.py) drops the paper's last
> `Gist:` line, turns relative links into links to `main`, and updates the same gist on a later merge.
> The owner sets up its token once, from the steps at the top of the workflow. Use the steps below
> for a gist of your own, or to preview a paper before its pull request is merged.

## 1. Write the paper

Copy [`templates/gist-paper.md`](../templates/gist-paper.md) and fill it in. In this repository it
goes in `projects/<slug>/quality-results/paper.md` and ends with `Gist: not yet published`. Its sections are the
ones the daily builder writes: the one-line summary, the North Star, the three ways to use the tool,
the value for business people and for engineers, how it works, the evidence and its limits, and how
to try it. Keep to facts that are already public, with links; for anything more, use the sentence the
template gives.

## 2. Make the picture

Copy [`templates/gist-visual.svg`](../templates/gist-visual.svg), change its words to your tool's,
and open it in a browser: it should play once and end on a frame that reads on its own. In this
repository save it as `projects/<slug>/_build/img/gist-visual.svg` and show it in the paper as
`../_build/img/gist-visual.svg`; the workflow links it from `main`. On your own, upload it beside
the paper and keep the template's `gist-visual.svg`. Check
[which visuals render](visuals.md) before you rely on any other kind.

## 3. Preview it as a secret gist

A secret gist is not listed or searchable, but anyone with its link can open it: it is
["not private"](https://docs.github.com/en/get-started/writing-on-github/editing-and-sharing-content-with-gists/creating-gists).
Use it to check how your files look before anyone sees them.

**On the website** ([GitHub's steps](https://docs.github.com/en/get-started/writing-on-github/editing-and-sharing-content-with-gists/creating-gists)):

1. Sign in, and go to [gist.github.com](https://gist.github.com/).
2. Type a description, for example "Practical AI: Artifact Studio".
3. Type the file name with its extension: `paper.md`.
4. Paste the paper, or drag the file into the editor.
5. Choose **Create secret gist**.

**From the command line** ([`gh gist create`](https://cli.github.com/manual/gh_gist_create)), which
makes a secret gist unless you say otherwise:

```sh
gh gist create --desc "Practical AI: Artifact Studio" paper.md gist-visual.svg
```

## 4. Check it

Open the link it gives you. Read the paper as a stranger would, and check each visual you used shows
as you expect. For a gist people should be able to try within a minute and agents follow on their own,
check it against [Gist publisher's guide](../../gist-publisher/level-2-files/gist/gist-best-practices.md):
its sections, its checks before publishing, and gaps marked rather than filled. GitHub documents maps for gists, and documents diagrams, maths and the rest for
Markdown files in repositories, not for gists: [the visuals guide](visuals.md) says which is which.
If something does not show, use a picture instead.

## 5. Make it public

When it reads well, make it public. On the gist's page, use its option to make it public. GitHub
notes that a secret gist can be made public, and a public gist cannot be made secret again
([creating gists](https://docs.github.com/en/get-started/writing-on-github/editing-and-sharing-content-with-gists/creating-gists)).

To publish in one step instead, once you have previewed it:

```sh
gh gist create --public --desc "Practical AI: Artifact Studio" paper.md gist-visual.svg
```

## 6. Link it back

Put the gist's link where people will find it: the last line of the paper in the repository becomes
`Gist: <link>`, and the tool's README links to it. In this repository the daily builder does this for
you: it reads the link from the `publish` check on the merge commit and opens a small pull request.

## 7. Update it later

```sh
gh gist list                          # find its id
gh gist edit <id> paper.md            # edit a file
gh gist edit <id> --add gist-visual.svg  # add a file
gh gist view <id>                     # read it back
```

Every gist is also a Git repository: from its page you can clone it and push changes like any other
repository ([forking and cloning gists](https://docs.github.com/en/get-started/writing-on-github/editing-and-sharing-content-with-gists/forking-and-cloning-gists)).

## 8. Show it on a website

A web page that runs JavaScript can embed a gist with the code from the gist's **Embed** menu. Add
`?file=paper.md` to show one file. A README on GitHub runs no scripts, so link to the gist there
instead.

---

**Agentic Process guides:** [Level 1, instant](1-instant.md) · [Level 2, business](2-business.md) · [Level 3, engineers](3-engineers.md) · Gists · [Visuals](visuals.md) ·
[Back to the README](../README.md)
