# AI Films: A film toolkit for agents

> A skill, a film checker and two reference films an agent can build on.

- **For:** agentic developers and coding agents: Claude Code, Codex and others.
- **You need:** an agent that loads Agent Skills, and Python 3 for the checker. No key, no network.
- **Tested:** the checker ran on both reference films and on the three films from the Level 1 runs ([reference films](../quality-results/runs/2026-12-01-checker-reference-films.txt), [Level 1 films](../quality-results/runs/2026-12-01-checker-level-1-films.txt)). The skill has not yet been installed by a person.

## What you get

| Part | Where | What it gives you |
| --- | --- | --- |
| Agent skill | [`skills/ai-films/SKILL.md`](../skills/ai-films/SKILL.md) | The method and the page contract, portable to any agent that reads skills, or pasted into a chatbot |
| Film checker | [`skills/ai-films/scripts/check_film.py`](../skills/ai-films/scripts/check_film.py) | Checks a film page against the twelve contract lines. Text or JSON out; exit 1 on any failure |
| Reference explainer | [`base/examples/cosmic-zoom.html`](../base/examples/cosmic-zoom.html) | 38 steps from the Planck length to the observable universe, drawn from one data list. Passes the checker |
| Reference story film | [`base/examples/save-the-cat-meta-movie.html`](../base/examples/save-the-cat-meta-movie.html) | The fifteen beats acted out by a story that teaches them. Loads its styles from the web, so it fails C1 |
| Story guide | [`guides/story.md`](story.md) | The beats, the short forms and the explainer journey |

## Install the skill

In Claude Code, inside a session:

```claude-code
/plugin marketplace add bar181/practical-ai
/plugin install ai-films@practical-ai
```

In any agent that reads skill folders, copy [`skills/ai-films/`](../skills/ai-films/) into its skills folder.

## Check a film

```sh
python3 skills/ai-films/scripts/check_film.py film.html --strict
python3 skills/ai-films/scripts/check_film.py film.html --strict --json
```

Without `--strict`, a page with no film script gets a warning for C3 and C4, so older films can be
checked too. In a pipeline, use `--strict`: a film your agent made must carry its film script.

## The output contract

Every film is one HTML file. The checker reads it as text and runs nothing.

| ID | Check | Passes when |
| --- | --- | --- |
| C1 | one-file | No script, stylesheet, font or picture loads from another site |
| C2 | page | It has a title and a viewport meta tag |
| C3 | script | `<script type="application/json" id="film-script">` parses, with a title, a kind (explainer or story) and three or more scenes, each with a unique id, a title, a caption, narration and seconds |
| C4 | facts | An explainer's film script lists facts, each with a claim and a source ("check" allowed) |
| C5 | captions | A region with `aria-live` |
| C6 | narration | If it speaks, a button names the narration or voice |
| C7 | sound-waits | No `autoplay`; if it makes music, a button names it |
| C8 | controls | Buttons for previous, play or pause, and next |
| C9 | keys | A keydown or keyup listener |
| C10 | less-motion | It uses `prefers-reduced-motion` |
| C11 | scene-links | It reads or writes `location.hash` |
| C12 | size | Under 2 MB (a warning above) |

The JSON form, for a program:

```json
{"file": "film.html", "pass": true, "checks": [{"id": "C1", "name": "one-file", "result": "pass", "detail": ""}]}
```

## What the checker cannot see

It reads the page; it does not play it. It cannot tell whether a scene looks good, whether the
narration matches the caption, or whether a fact is true. Watch the film once at phone width and
once with reduced motion, and give the fact list to a person.

---

**AI Films guides:** [Level 1, instant](1-instant.md) · [Level 2, business](2-business.md) · Level 3, engineers ·
[The story guide](story.md) · [Back to the README](../README.md)
