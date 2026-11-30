# Tools

Small scripts that keep the repository honest, and three that make pictures for the website and the README. The checks need Python 3 and nothing else.

| Script | What it does | Run |
| --- | --- | --- |
| [`check_links.py`](check_links.py) | Finds broken links in every Markdown file | `python3 workshop/tools/check_links.py .` |
| [`check_skills.py`](check_skills.py) | Checks every skill against the published authoring rules: name, description, length, references, test cases | `python3 workshop/tools/check_skills.py skills` |
| [`check_project.py`](check_project.py) | Checks that a project folder follows the layout: a landing page, agent instructions, a licence, a small `base/` and the optional guides and level folders. For a project with `guides/` it also checks the short README: a picture before the first heading, at most 450 words outside the prompt and the folded answers, and the same prompt in the quick start | `python3 workshop/tools/check_project.py projects/artifact-studio` |
| [`measure_readmes.py`](measure_readmes.py) | Measures how each README reads to a first-time visitor: words, words before the first picture of the result, words before the prompt, sections. It reports and never fails | `python3 workshop/tools/measure_readmes.py` |
| [`make_videos.py`](make_videos.py) | Makes a light video (`.mp4`, `.webm`) and a still (`-poster.webp`) beside an animated capture, so the website can play it with a pause button. Needs Pillow and ffmpeg | `python3 workshop/tools/make_videos.py projects/<name>/_build/img/<capture>.webp` |
| [`make_cards.py`](make_cards.py) | Makes each project's `card.webp`: a 640 by 480 still of what the tool makes, for the tools page and the home page. Name projects to make only theirs. Needs Pillow | `python3 workshop/tools/make_cards.py [name ...]` |
| [`make_readme_art.py`](make_readme_art.py) | Makes the repository README's pictures in the website's look, from the website's own words, glyphs, card pictures and fonts: the opening title card, the three-ways statement, the two buttons and one tile per tool. Run it after a tool's name, card line or card picture changes. Needs Pillow, fontTools with brotli, and `npm install` in the site folder for its fonts | `python3 workshop/tools/make_readme_art.py` |

Run the first and the third before saying a project is ready.

## Publishing a paper as a gist

[`publish_gist.py`](publish_gist.py) copies one of two kinds of file to a public gist:

- a tool's technical paper (`docs/<slug>/paper.md` or `projects/<slug>/quality-results/paper.md`),
  as `practical-ai-<slug>.md`;
- an idea file (`projects/<slug>/level-2-files/gist/<name>.md`), as `<name>.md`. The first is
  [`rubric-review.md`](../../projects/rubric-reviewer/level-2-files/gist/rubric-review.md).

Either is published only if its last line is `Gist: not yet published.` or `Gist: <link>`. The
script drops that line, turns relative links into links on `main`, and updates the same gist on
every later run instead of making a new one. It never touches a gist it did not publish, even one
with the same file name.

The workflow [`publish-gists.yml`](../../.github/workflows/publish-gists.yml) runs it when a paper
is merged to `main`; merging is the approval. Claude sessions in the cloud cannot reach gists, so
this is the only way they get published from here. The one-time setup (a token that can write
gists only, saved as an environment secret) is at the top of the workflow.

See what a gist would hold, without publishing or a token:

```bash
python3 workshop/tools/publish_gist.py projects/rubric-reviewer/level-2-files/gist/rubric-review.md --dry-run
```
