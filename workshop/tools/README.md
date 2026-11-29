# Tools

Three small scripts that keep the repository honest. They need Python 3 and nothing else.

| Script | What it does | Run |
| --- | --- | --- |
| [`check_links.py`](check_links.py) | Finds broken links in every Markdown file | `python3 workshop/tools/check_links.py .` |
| [`check_skills.py`](check_skills.py) | Checks every skill against the published authoring rules: name, description, length, references, test cases | `python3 workshop/tools/check_skills.py skills` |
| [`check_project.py`](check_project.py) | Checks that a project folder follows the layout: a landing page, agent instructions, a licence, a small `base/` and the optional level folders | `python3 workshop/tools/check_project.py projects/artifact-studio` |

Run the first and the third before saying a project is ready.

## Publishing a paper as a gist

[`publish_gist.py`](publish_gist.py) copies a tool's technical paper (`docs/<slug>/paper.md` or
`projects/<slug>/quality-results/paper.md`) to a public gist named `practical-ai-<slug>.md`. It
drops the paper's last `Gist:` line, turns relative links into links on `main`, and updates the
same gist on every later run instead of making a new one.

The workflow [`publish-gists.yml`](../../.github/workflows/publish-gists.yml) runs it when a paper
is merged to `main`; merging is the approval. Claude sessions in the cloud cannot reach gists, so
this is the only way they get published from here. The one-time setup (a token that can write
gists only, saved as an environment secret) is at the top of the workflow.

See what a paper's gist would hold, without publishing or a token:

```bash
python3 workshop/tools/publish_gist.py docs/<slug>/paper.md --dry-run
```
