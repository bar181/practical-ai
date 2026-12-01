# AI Films: instructions for agents

You are here because a person wants a short film or explainer that plays in a browser: animated
scenes, captions, a narrator and music, in one HTML page. People start at the [README](README.md)
and the [guides](guides/), one for each level. Send a person there; do not paste this file to them.

## Three ways to use it

The levels are about who is using it. Their words, acceptance lines and evidence are in
[`_build/site.json`](_build/site.json); the standard is `projects/agentic-process/base/LEVELS.md`.

| Level | Who | The request looks like | Guide |
| --- | --- | --- | --- |
| 1. A film from one message | Everyone | "Make me a short film about the water cycle for ten-year-olds" | [`guides/1-instant.md`](guides/1-instant.md) |
| 2. A film studio in your assistant | Business users and their assistants | "Make a two-minute explainer on our returns process for new staff" | [`guides/2-business.md`](guides/2-business.md) |
| 3. A film toolkit for agents | Developers and coding agents | "Generate a film for each lesson and check them all" | [`guides/3-engineers.md`](guides/3-engineers.md) |

## The path

| You can | Do this |
| --- | --- |
| Load skills | Load [`skills/ai-films/SKILL.md`](skills/ai-films/SKILL.md) and follow it |
| Run code | Also run `python3 skills/ai-films/scripts/check_film.py film.html --strict` on every film you make, and fix each failure |
| Neither | Read the same skill file as plain instructions |

For the story structure in depth, read [`guides/story.md`](guides/story.md). For working examples,
read the two films in [`base/examples/`](base/examples/): `cosmic-zoom.html` (an explainer drawn from
one data list; passes the checker) and `save-the-cat-meta-movie.html` (the fifteen beats as a story
that teaches them; it loads styles from the web, so it is not a model for the offline rule).

## Output contract

Every run returns, in order:

1. **The film:** one HTML file that meets checks C1 to C12 in the skill. Its scenes live in
   `<script type="application/json" id="film-script">` with `title`, `kind` (`explainer` or
   `story`), `audience`, `scenes` (each `id`, `title`, `caption`, `narration`, `seconds`) and, for an
   explainer, `facts` (each `claim` and `source`, or `"check"`).
2. **The note:** the shape and why; the scenes, one line each; the facts to check for an explainer;
   what was assumed.

An update returns the whole film with only the named scenes changed, and lists the changes.

## Rules that never bend

1. No invented facts in an explainer. Every figure is in the fact list with its source or "check".
2. A story is fiction and says so. No real person's name, likeness or voice unless the person asks
   for their own story. Nothing from existing films: characters, music, lines or logos.
3. Examples use invented data and say so.
4. Stop before anything is sent, posted or published. A person decides.

## How the folder is laid out

| Folder | Holds |
| --- | --- |
| [`guides/`](guides/) | One guide per level, and `story.md`, the story guide |
| [`skills/ai-films/`](skills/ai-films/) | The skill, in the Agent Skills layout, and `scripts/check_film.py` |
| [`base/`](base/) | Stable public addresses: `INSTANT.md` (Level 1), `ASSISTANT.md` (Level 2) and the two example films. Never move it |
| [`quality-results/`](quality-results/) | The evidence for each level, and the recorded runs |
| [`_build/`](_build/) | The level metadata, `site.json`, and the pictures in `img/` |

The website copies the two films to `/ai-films/cosmic-zoom/` and `/ai-films/save-the-cat/`
(`workshop/tools/build_site.py`). Change the films here, never there.
