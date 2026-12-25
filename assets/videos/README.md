# Videos

Films shared across the repository. The website copies this folder to `media/videos/` when it builds.

## AISP milestone 2: can one AI teach another?

<a href="aisp-milestone-2.mp4"><img src="aisp-milestone-2-poster.webp" width="640" alt="A paper plane flying through a hangar toward a low sun, the opening of the AISP milestone 2 film"></a>

Bradley Ross's film of AISP's second milestone, 2 minutes 40 seconds. It opens
[Bradley Academy](https://bar181.github.io/practical-ai/) and is on
[YouTube](https://www.youtube.com/watch?v=_vpwk-SB5oE).

| File | What it is |
| --- | --- |
| [`aisp-milestone-2.mp4`](aisp-milestone-2.mp4) | The film for the web: 1280 by 582, H.264 with AAC sound, about 25 MB. Made from Bradley's original (1920 by 872, 141 MB), which he keeps |
| [`aisp-milestone-2-poster.webp`](aisp-milestone-2-poster.webp), [`-poster-800.webp`](aisp-milestone-2-poster-800.webp) | The picture shown before the film plays: its frame at 7 seconds, 1600 and 800 pixels wide |
| [`aisp-milestone-2.en.vtt`](aisp-milestone-2.en.vtt) | English captions, from the film's own caption track |

### What the film shows

The figures below are the ones on screen in the film, with its own labels. They are Bradley's
results, not checked by an independent group.

- **Teacher offline** (labelled "IAB-1, single-computer pilot"): 18,000 repeated trials per approach.
  The student given answers solved 6,439 (36%). The student given the method solved 18,000 (100%).
- **First skill transfer:** a median time of 1.125 ms, on one computer.
- **Irrigation simulation** (labelled "CCX-1"): six Cells, one method, 16 of 16 new cases solved, with
  no language model at runtime.

Additional research capabilities and technical findings are available for discussion with qualified
research partners.

### Transcript

You know how to fold a paper airplane. But can you make it fly around a corner? And once you've figured it out, could you give another mind that skill? That's the challenge behind AISP's second milestone.

It starts with a single Cell. Think of a whole science department in miniature. A Cell packages up a little piece of expertise. Inside are tiny facts we call atoms of knowledge. Connections show how they fit together. And there's something else. A tool that can use what it knows to make a decision.

Take our plane. Air flowing over the wings creates lift. Bend this little edge up, and that wing can produce less lift. The plane banks. Now some of the lift pulls sideways. And around you go.

So how do you pass that on? You could tell a student what to do on this turn. Or give them the method. We tried both approaches in a computer experiment with a simple rule. While the students could reach their teacher, both got every job right. Then we cut the connection. We ran 18,000 follow-up trials. The student given answers could handle 36% on its own. The one given the method? Every single one.

Then give them a brand new course. Can they fly it? Can they teach you a better way?

Now, what happens when the teacher is a whole team? In a simulated irrigation challenge, six Cells each held a different piece of the puzzle. No one had enough. Together they found a method for two types of soil. They passed it to a fresh student. Sixteen new cases. Sixteen right. Zero attempts to rediscover the method. And no large language model needed to run it.

Imagine thousands of experiments running in parallel. One team checks a discovery. The next starts right there. What could they learn in a day, if every little breakthrough gave everyone a head start?

We don't know yet. But it might start with one little fold.

### To make the web copy again

```sh
ffmpeg -i original.mp4 -map 0:v:0 -map 0:a:0 -vf "scale=1280:-2:flags=lanczos" \
  -c:v libx264 -preset slow -crf 24 -pix_fmt yuv420p -c:a aac -b:a 128k \
  -movflags +faststart -map_metadata -1 aisp-milestone-2.mp4
```
