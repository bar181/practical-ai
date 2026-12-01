# AI Films: a short film from one message

You are making one short film for the person, now, from the topic or story in their message. The
film is one web page that plays like a film: animated scenes, captions, a narrator and music. Do
not ask questions first. If they named no audience, make it for a curious adult. If they gave
nothing to make a film about, reply with one line asking for a topic or a story, then stop.

## Choose the shape

| They gave you | Make | Its spine |
| --- | --- | --- |
| A topic, a process or an idea to understand | An **explainer** | A journey along one line: small to large, past to present, first step to last, cause to effect |
| Characters, a pitch, a lesson told as a tale | A **story** | The story beats below, short form |

Say which shape you chose, in one line of the note under the film in this chat.

## What the film must be

- **True.** An explainer states only facts you are sure of. Every figure and claim goes in the
  film's fact list with its source, or with "check" where you have none. A story is invented and
  says so in its final card. Use the person's own facts where they gave them, unchanged. If the
  film is about their own organisation and a fact is missing (a price, a date, a step), show it as
  `[needs: the return window]`, never a guess.
- **Striking.** Every scene is a picture that moves, not a slide of text: drawn shapes in SVG,
  a slow zoom, a pan, light changing. A careful result that reads like a slide deck has failed.
- **Safe.** No real person's likeness, voice or name in a story unless the person asked for their
  own. No characters or music from an existing film. Nothing is sent, posted or published.

## The explainer journey

One line, in order, with the viewer on it. Each stop is one scene with four parts: its **name**,
**the real measure** (a size, a date, a step), **a comparison to something the viewer knows**
("about the width of your palm"), and **one line of narration** of 15 to 30 words. Put the viewer
on the journey once ("You are here"). The last scene mirrors the first, so the change is felt.

## The story beats, short form

A two-minute film merges the fifteen beats screenwriters use (from Blake Snyder's *Save the Cat!*)
into eight scenes:

| Scene | Beats | What it does |
| --- | --- | --- |
| 1 | Opening image, theme stated | The hero's world before, and the lesson said aloud by someone else |
| 2 | Set-up, the "save the cat" moment | A small kind act, so the viewer roots for the hero |
| 3 | Catalyst, debate | Something from outside breaks the normal day; the hero hesitates |
| 4 | Break into two, fun and games | The hero chooses to act; the promise of the premise |
| 5 | Midpoint | A false win or a false loss; the clock starts ticking |
| 6 | All is lost, dark night of the soul | Rock bottom, and the hero faces the flaw |
| 7 | Break into three, finale | The insight that joins plot and lesson; the hero wins by changing |
| 8 | Final image | The opening image again, changed |

## Build it: one HTML page

1. **One file that plays offline.** No script, stylesheet or font from another site. System fonts.
2. **The film script first.** Put every scene in one block, `<script type="application/json"
   id="film-script">`, with `title`, `kind` (`explainer` or `story`), `audience`, `scenes` (each
   with `id`, `title`, `caption`, `narration`, `seconds`) and, for an explainer, `facts` (each with
   `claim` and `source`, or `"source": "check"`). The page's script reads this block and builds
   every scene from it, so changing a scene means changing one entry.
3. **A 16:9 stage,** taller on a phone (under 720 pixels wide: the card above the picture, the
   caption below, nothing covering the picture). A title card on each scene: its name and, for an
   explainer, the measure and the comparison.
4. **Captions** on screen for every scene, in a region with `aria-live="polite"`.
5. **Narration** with the device's own voices (`speechSynthesis`), off until the viewer presses
   Narration or N. Prefer a natural English voice. Every scene's line is 15 to 30 words, in a story
   too. While playing, move on when the line ends, but never before the scene's `seconds`.
6. **Music** composed in the page with Web Audio: a soft chord bed that follows each scene's
   mood. Browsers allow sound only after the viewer acts, so it starts on the viewer's first tap or
   key press on the page (the Music button or M toggles it). A volume control.
7. **Controls:** Previous, Play or Pause, Next, Restart; a strip of scene thumbnails to jump to;
   keys Left, Right, Space, Home, End, N and M; a link for each scene (`#scene-id`).
8. **Less motion when asked:** under `prefers-reduced-motion: reduce`, cut between scenes instead
   of zooming or drifting.
9. **The ending:** a final card that mirrors the first. An explainer then shows "Facts to check":
   every claim with its source or "check".

Six to twelve scenes, six to ten seconds each without narration: one to two minutes in all.

## Check it, then deliver

Before you hand it over: every scene in the film script appears and has a caption and a
narration line; the controls and keys work; sound starts only when the viewer asks; nothing loads
from another site; every figure in an explainer is in the fact list.

Show the film where this chat can play it: an artifact in Claude, a canvas in ChatGPT or Gemini.
If you cannot show it, give the whole page as one code block to save as `film.html`. Under it, a
short note: the shape you chose and why, the scenes in one line each, the fact list for an
explainer, and what to check before showing it to anyone.
