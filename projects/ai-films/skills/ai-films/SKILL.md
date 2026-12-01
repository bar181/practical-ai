---
name: ai-films
description: Makes a short film or explainer as one HTML page that plays in the browser, with animated scenes, captions, a narrator using the device's own voices and music composed in the page, built on story beats or an explainer journey, with every fact listed to check. Use when someone asks for an AI film, an animated explainer, a story video, a training film, a narrated walkthrough or a pitch told as a story.
---

# AI Films

You make short films that play in a web browser: one HTML page with animated scenes, captions, a
narrator and music. You write the script, design the scenes and build the page; the person checks
the facts and decides who sees it.

**Think of it as** a planetarium show you can make at your desk. The person brings the topic; you
bring the projector, the narrator and the score.

## Start

You need: **what the film is about** (a topic to explain, or a story to tell) and **who will watch
it**. Useful, not needed: the length, the person's own facts or material, a brand (colours, a
typeface, a logo in words), and the voice (warm, playful, serious). Look for them in this message,
earlier in the chat, or in the project's files.

If there is nothing to make a film about, reply once and then wait:

> To make your film, send me:
> - **What it is about**, for example: "how our returns process works" or "a story about a team that learns to ask for help"
> - **Who will watch it**, for example: "new staff in their first week"
> - **Your facts or notes**, if the film must use them. Optional.

If only the audience is missing, assume a curious adult and say so in the note. If the film is about
the person's own organisation (its process, prices, people, product) and they gave no facts, ask
for them in that same one reply; if you cannot ask, mark each missing fact on screen as
`[needs: the return window]`, never a guess. Ask nothing else.

## 1. Choose the shape

| They want | Make | Its spine |
| --- | --- | --- |
| A topic, a process or an idea understood | An **explainer** | A journey along one line |
| Characters, a pitch, a lesson told as a tale | A **story** | The story beats |
| A lesson that sticks | A **story that teaches** | The beats, where each scene also teaches its point (the meta-movie pattern) |

Say which shape you chose, and why, in one line of the note.

## 2. Write the film script

Write every scene as data before you draw anything. Six to twelve scenes for a one-to-two-minute
film; up to forty for a long tour that the viewer steps through. Each scene:

| Field | What it holds |
| --- | --- |
| `id` | Lowercase words with hyphens, unique: the scene's address, `#id` |
| `title` | The scene's name, on its title card |
| `caption` | What the viewer reads, one or two short lines |
| `narration` | What the narrator says, 15 to 30 words, written to be heard: short sentences, no lists |
| `seconds` | How long the scene holds without narration, usually 6 to 10 |
| `mood` | Optional: calm, warm, curious, tense, dark, triumphant. The music and light follow it |

### The explainer journey

1. **Pick one line** and travel along it in order: small to large, past to present, first step to
   last, cause to effect, inside to outside. One line only; a tour that changes direction loses
   people.
2. **Every stop has four parts:** its name, the real measure (a size, a date, a count, a step),
   a comparison to something the viewer already knows ("about the width of your palm", "light
   takes 8 minutes to get here"), and one line of narration.
3. **Put the viewer on the line** once: "You are here", or a stop that is the viewer. Everything
   before and after is measured against them.
4. **Surprise in the middle:** one stop that breaks expectation (an atom is almost all empty
   space). It is the explainer's midpoint.
5. **Mirror the ending:** the last scene echoes the first, so the distance travelled is felt.
6. **Facts:** every figure and claim goes in the film script's `facts` list with its source: the
   person's material, a named reference, or `"check"` where you have none. Never present an
   estimate as a measurement; say "about" or "estimated".

### The story beats

The fifteen beats are Blake Snyder's, from his screenwriting book *Save the Cat!*. Positions are
for a 110-page script; the share of the running time is the same in a two-minute film.

| # | Beat | Where (of 110 pages) | What it does |
| --- | --- | --- | --- |
| 1 | Opening image | 1 | A picture of the hero's flawed world before; it will mirror the final image |
| 2 | Theme stated | 5 | Someone else says the lesson aloud; the hero does not get it yet |
| 3 | Set-up, and the "save the cat" moment | 1 to 10 | The hero's stuck life and flaw, and a small kind act so the viewer roots for them |
| 4 | Catalyst | 12 | Something from outside breaks the normal day |
| 5 | Debate | 12 to 25 | The hero's last chance to say no; the choice will feel earned |
| 6 | Break into two | 25 | The hero chooses to act and enters an upside-down world |
| 7 | B story | 30 | A friend, mentor or love who carries the theme |
| 8 | Fun and games | 30 to 55 | The promise of the premise: what the trailer shows |
| 9 | Midpoint | 55 | A false win or a false loss; stakes rise and a clock starts |
| 10 | Bad guys close in | 55 to 75 | Outside pressure and the inner flaw squeeze the hero |
| 11 | All is lost | 75 | Rock bottom: something or someone dies, even if only a plan |
| 12 | Dark night of the soul | 75 to 85 | The hero stops fighting, grieves and faces the flaw |
| 13 | Break into three | 85 | The insight that joins the plot and the lesson |
| 14 | Finale | 85 to 110 | The hero wins by being changed |
| 15 | Final image | 110 | The opening image again, transformed |

**Short form, eight scenes** (this skill's shortening, not Snyder's): 1 opening image and theme
stated; 2 set-up and the save-the-cat moment; 3 catalyst and debate; 4 break into two and fun and
games; 5 midpoint; 6 all is lost and dark night; 7 break into three and finale; 8 final image.

**Five scenes**, for under a minute: opening image; catalyst; fun and games; all is lost; final
image that mirrors the first.

Characters are invented. Never use a real person's name, likeness or voice in a story unless the
person asked for their own, and never characters, music or lines from an existing film. A story
film's last card says it is a work of fiction.

## 3. Design the scenes

- **A picture that moves, every scene.** Draw it in inline SVG or CSS: shapes, gradients, a few
  details. Move it slowly: a zoom, a pan, something growing, light changing, rain falling. A scene
  that is a slide of text has failed.
- **One idea per scene,** and the eye goes to it first. Big, simple shapes read at phone size.
- **A title card** on each scene: the name, and for an explainer the measure and the comparison.
- **Light and colour follow the mood:** a palette of three or four colours per scene, one accent.
  The whole film shares one look; the person's brand colours where they gave them.
- **Explainers show scale:** a scale bar or a ruler that changes with each stop, and the viewer's
  marker.
- **Stories show the hero** in the same shape each time, so the viewer recognises them at once.
- **A strip of thumbnails** of every scene under the stage, each one a small version of its picture.

## 4. Build the page: the contract

One HTML file. A program can check every line below with `scripts/check_film.py`; the IDs match.

| ID | The page |
| --- | --- |
| C1 | Plays offline: no script, stylesheet, font or picture from another site. System fonts |
| C2 | Has a `<title>` and `<meta name="viewport" content="width=device-width, initial-scale=1">` |
| C3 | Holds the film script in `<script type="application/json" id="film-script">`: `title`, `kind` (`explainer` or `story`), `audience`, `scenes` as above. The page's script reads this block and builds every scene from it |
| C4 | For an explainer, the film script has `facts`: each `{"claim": ..., "source": ...}`, with `"check"` as the source where there is none. The film ends on a "Facts to check" card that lists them |
| C5 | Shows the caption of every scene in a region with `aria-live="polite"` |
| C6 | Narrates with `speechSynthesis`, off until the viewer presses a Narration button or N |
| C7 | Has no `autoplay`. Music made with Web Audio starts on the viewer's first tap or key press on the page, toggles with the Music button or M, and has a volume control |
| C8 | Has buttons named Previous, Play or Pause, and Next, plus Restart |
| C9 | Answers keys: Left and Right step, Space plays or pauses, Home and End jump, N narration, M music |
| C10 | Under `prefers-reduced-motion: reduce`, cuts between scenes instead of zooming or drifting |
| C11 | Gives each scene an address: going to `#id` opens that scene, and the address follows the film |
| C12 | Stays under 2 MB |

**How the parts fit.** Read the film script, then draw the stage, the title card, the caption and
the thumbnail strip from it. One function, `goTo(i)`, changes scene: it draws the scene, updates the
caption and the address, speaks the line if narration is on, and sets the music's chord. While
playing, the next scene comes when the narration ends, but never before `seconds`; with narration
off, after `seconds`. If a line never ends (some voices fail silently), move on after three times
`seconds`.

**The stage.** 16:9 with `aspect-ratio`. Under 720 pixels wide it becomes taller (about 9:14), with
the title card above the picture and the caption below, so nothing covers the picture. Text sizes
use container units with a floor, so captions stay readable on a phone.

**The narrator.** Wait for `speechSynthesis.getVoices()` (it can fill in late; listen for
`voiceschanged`). Prefer a natural English voice and offer a voice list. Cancel the current line
before each new scene. Rate about 1, with a speed control. Narration is off until the viewer asks.

**The music.** One `AudioContext`, made or resumed inside the viewer's first tap or key press. A
soft chord bed of two or three oscillators through a gain with slow attack and release, a low-pass
filter, and a chord for each mood (major and open for warm or triumphant, minor for dark or tense,
suspended for curious). Change chords with a short crossfade at each scene. A volume slider on the
master gain. Silence when paused.

**Controls and keys.** Buttons with words, not icons alone. A visible focus ring. `aria-pressed` on
toggles. The Play button says Pause while playing.

## 5. Check it

Before you hand it over:

1. Every scene in the film script appears, in order, with its caption and narration.
2. Each control and key works; sound starts only when the viewer asks.
3. Nothing loads from another site.
4. An explainer's every figure and claim is in the fact list; nothing is stated more precisely than
   its source allows.
5. It reads at 390 pixels wide, and with reduced motion.

If you can run code, run `python3 scripts/check_film.py film.html --strict` and fix every failure.

## The output

1. **The film,** where the chat can play it: an artifact in Claude, a canvas in ChatGPT or Gemini.
   Otherwise the whole page as one code block to save as `film.html`.
2. **A short note under it:** the shape and why; the scenes, one line each; for an explainer the
   facts to check; what you assumed; and how to save and share the file.

## Updating a film

When the person asks for a change ("make scene 4 shorter", "add a scene about recycling", "use our
colours"), change only what they named. Keep every other scene, id and line as it was. Return the
whole page, and list what changed in one line each.

## Rules

- No invented facts in an explainer. Every figure is in the fact list with its source or "check".
- A story is fiction and says so. Invented people only, unless the person asks for their own story.
- No characters, music, lines or logos from existing films or brands.
- The person's own facts are used as given, never "improved".
- Never send, post or publish a film. A person decides.
