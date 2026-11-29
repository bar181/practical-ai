# Tools

Small scripts that keep the repository honest, and two that make pictures for the website. The checks need Python 3 and nothing else.

| Script | What it does | Run |
| --- | --- | --- |
| [`check_links.py`](check_links.py) | Finds broken links in every Markdown file | `python3 workshop/tools/check_links.py .` |
| [`check_skills.py`](check_skills.py) | Checks every skill against the published authoring rules: name, description, length, references, test cases | `python3 workshop/tools/check_skills.py skills` |
| [`check_project.py`](check_project.py) | Checks that a project folder follows the layout: a landing page, agent instructions, a licence, a small `base/` and the optional guides and level folders. For a project with `guides/` it also checks the short README: a picture before the first heading, at most 450 words outside the prompt and the folded answers, and the same prompt in the quick start | `python3 workshop/tools/check_project.py projects/artifact-studio` |
| [`measure_readmes.py`](measure_readmes.py) | Measures how each README reads to a first-time visitor: words, words before the first picture of the result, words before the prompt, sections. It reports and never fails | `python3 workshop/tools/measure_readmes.py` |
| [`make_videos.py`](make_videos.py) | Makes a light video (`.mp4`, `.webm`) and a still (`-poster.webp`) beside an animated capture, so the website can play it with a pause button. Needs Pillow and ffmpeg | `python3 workshop/tools/make_videos.py projects/<name>/_build/img/<capture>.webp` |
| [`make_cards.py`](make_cards.py) | Makes each project's `card.webp`: a 640 by 480 still of what the tool makes, for the tools page and the home page. Needs Pillow | `python3 workshop/tools/make_cards.py` |

Run the first and the third before saying a project is ready.
