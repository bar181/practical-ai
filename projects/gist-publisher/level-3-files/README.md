# Level 3: publish on merge

A gist written in this repository is published when its pull request is merged to `main`. Nobody
runs a command, and no AI session needs access to your gists: merging is the approval.

**Think of it as** a letterbox with one key. Claude can write the letter, but only the merge drops
it in, and the key opens nothing else.

## What runs

- [`.github/workflows/publish-gists.yml`](../../../.github/workflows/publish-gists.yml) runs on every
  merge to `main` that adds or changes `projects/*/level-2-files/gist/*.md`, `docs/*/paper.md` or
  `projects/*/quality-results/paper.md`. It can also be run by hand, with a dry run.
- [`workshop/tools/publish_gist.py`](../../../workshop/tools/publish_gist.py) does the work. It
  drops the file's last `Gist:` line, turns relative links and pictures into full public
  addresses on `main`, and publishes. A later merge updates the same gist. It never touches a gist
  it did not create, even one with the same file name, and it skips a file without a last `Gist:`
  line.
- The gist link is posted as a notice on the `publish` check of the merge commit.

## One-time setup

1. Create a fine-grained personal access token with one permission: **Gists, read and write**.
2. In the repository's settings, create the environment `gists`, limit it to `main`, and add the
   token as the environment secret `GIST_TOKEN`.
3. Optional: add yourself as a required reviewer on `gists`, for a second approval after the merge.

Never paste the token into a chat. Cloud AI sessions cannot write gists in any case; GitHub refuses
them.

## Status

**Built and tested end to end once.** On 30 November 2026 the workflow published the rubric
reviewer gist. The first run failed because the token was not yet saved; a second release stopped
because an older gist on the account had the same file name, so the file was renamed. A third
problem was found by testing the same change locally: a renamed file was not seen as changed, which
was fixed before the merge. An anonymous check then found the gist on the public profile, matching
the repository exactly, with its picture loading. One release is not a track record.
