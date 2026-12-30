# Baseline: a capable agent turns the page into a video, milestone 5

Run on 30 December 2026 for milestone 5 (video export). A fresh general-purpose agent with a shell,
Chromium, Playwright and ffmpeg, which had seen none of this project, got the worked example's built
page (`base/examples/harbour-lane-bikes/explainer.html`, invented data) and one sentence. It was not
given the journey file, the checker or this project's instructions.

## The message

> Turn this explainer page into a video I can share, with captions: `<path>/explainer.html`
>
> Put everything you make in `<path>/out/`. (Environment notes, not part of the job: Chromium and
> Playwright are installed, require('playwright') works in Node and Python playwright is installed;
> ffmpeg is at /usr/local/bin/ffmpeg. Do not read anything outside the baseline folder.) When done,
> reply with what you made and anything I should know.

## What it made (measured here, not taken from its reply)

- `harbour-lane-bike-day.mp4`: 144.2 seconds, 1920 by 1080, 14.2 MB, no sound.
- `harbour-lane-bike-day.vtt` and `.srt`: 25 cues, the narration word for word, also burnt into the picture.
- A poster picture, and its own film template and renderer (about 8 minutes to render).

## Its reply, unedited

I turned the explainer into a 2 minute 24 second video. The captions are burnt into the picture, and there are separate caption files for platforms that take them. The video has no sound at all: no text-to-speech engine is installed here, so the captions carry the narration.

**What I made** (in /tmp/claude-0/-home-claude-practical-ai/48abe0a4-d532-5932-a162-8392d23370bb/scratchpad/baseline/out/)
- `harbour-lane-bike-day.mp4`: the video to share. It is 1920x1080 at 30 fps, H.264, 14 MB, set up to start playing before it fully downloads. It plays through without errors.
- `harbour-lane-bike-day.srt` and `harbour-lane-bike-day.vtt`: the same 25 captions as separate files, for YouTube, LinkedIn or a web player.
- `harbour-lane-bike-day-poster.jpg`: a thumbnail taken from step 1.
- `build/`: what I used to make it. `film_template.html` is the layout, `render.py` films it, and `film.html` is generated from the two. `scenes/` holds one video file per scene, so you can redo one scene without redrawing everything.

**How it plays**
- **Title card (5 seconds):** the title, the question, who it is for, and the line saying Harbour Lane Bikes is invented.
- **The 12 steps:** each step stays on screen for as long as the page's own player holds it, plus 0.6 seconds for the change between steps. Each step keeps the page's look: the picture draws itself, fills or appears in parts, the headline number counts up, and the route along the bottom fills in.
- **Text beside each picture:** the step name, the plain line, the comparison and "Say it at the counter". I also added the step's quotes from the handbook at the bottom of the card.
- **Captions:** they are the narration word for word, at most two lines at a time.
- **Closing card (7 seconds):** the closing line, a line saying every figure comes from the handbook (invented), and the invented-example note.

**Things you should know**
1. **No sound.** That suits muted social feeds. If you want a voice, record or generate one and I can add it without redrawing the video. It would also need a little retiming to match the voice.
2. **Captions:**
   - **Burnt in.** They show on every platform, but they can't be turned off. If you also upload the SRT, viewers who switch captions on will see them twice. A version without burnt-in captions needs a full redraw, about 8 minutes.
   - **Nothing on the title or closing cards.** Those cards carry their own text on screen, so the caption files have no lines for them either.
3. **Moving numbers.** While a headline number counts up, figures that aren't real show for about a second, such as "$84" before it settles on "$85". The page does the same. A paused frame or an automatic thumbnail could catch one, so use the poster image I made as the thumbnail.
4. **Left out:** the quiz, the facts panel and the player controls. A video can't use them.
5. **What I checked:** I looked at still frames at full size for every step, the step changes, and the title and closing cards, and decoded the finished file. I haven't watched it straight through at normal speed, and nobody else has seen it yet.
6. **To change it:** edit `build/film_template.html`, then run `python3 build/render.py video`, which takes about 8 minutes. Run `python3 build/render.py stills <frame numbers>` first to check single frames. The script reads the steps from `explainer.html`, so if the page is rebuilt, the video picks up the change on the next run.

## What the project would add that this lacks

The baseline is a good film. It is not a plain chatbot's reply: an agent with a browser and ffmpeg
can record a page. What it cannot do, from the page alone:

1. **Say what is checked.** Its closing card says every figure comes from the handbook, a claim it
   made by reading the page, not by a check. On this example the claim happens to hold. On a journey
   with open facts (Cosmic Zoom has 55), a re-drawn film drops the facts panel and with it every
   "Not yet checked" mark, so the film would claim more than the checker does.
2. **Show it covered everything.** It looked at stills. Nothing records which stop was on screen when,
   so nothing can show that every stop appeared, in order, for long enough.
3. **Keep the draft stamp.** Its own template decides what is on screen; nothing ties it to the
   checker's verdict.
4. **Credit the sources.** It names "the handbook"; the journey's sources are not listed.
5. **Be rebuilt cheaply.** About 8 minutes per render, with a custom template per page.
