# Level 2: save it once

Level 1 is the starter prompt pasted into a chat. Level 2 saves the full skill where you work, so
every project gets the same gist structure and the same release gates.

**Think of it as** keeping the house style guide on the shelf instead of photocopying it each time.

| Where | What to do | Status |
| --- | --- | --- |
| Claude | Add [`../base/SKILL.md`](../base/SKILL.md) as a skill, in a folder named `gist-publisher`, or paste it into a Project's instructions | Built, not yet tried by a person |
| ChatGPT or Gemini | Paste the skill into a Project, a custom GPT or a Gem | Built, not yet tried |
| Claude Code or another coding agent | Copy the skill to `.claude/skills/gist-publisher/SKILL.md`, or point `AGENTS.md` at it | Built, not yet tried |
| This repository | Copy [`../base/template/gist-template.md`](../base/template/gist-template.md) to `projects/<slug>/level-2-files/gist/<name>.md` | Used for this project's own gist |

Add your own author block to the saved copy. For Practical AI gists it is Bradley Ross, with
[LinkedIn](https://www.linkedin.com/in/bradaross/), [GitHub](https://github.com/bar181) and
[bradley.academy](https://bradley.academy).

## This project's own gist

| File | What it is |
| --- | --- |
| [`gist/gist-publishing-standard.md`](gist/gist-publishing-standard.md) | The public gist for this project, written to the standard it describes: the 15 sections, three animated pictures from [`../_build/img/`](../_build/img/), a tested starter prompt and the author block |

It is published as a public gist when it is merged to `main`, by [the publish workflow](../level-3-files/README.md).
Merging is the approval. Its last line says whether it is published yet; the published copy
leaves that line out.
