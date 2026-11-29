"""make_videos.py CAPTURE.webp ... : make a light video and a still for each animated capture.

For NAME.webp it writes NAME.mp4 (H.264), NAME.webm (VP9) and NAME-poster.webp (the first frame) beside it.
The website plays the video, with a pause control; GitHub, which cannot, keeps showing the WebP.
Run it again after a capture changes, from the repository root, for example:
    python3 workshop/tools/make_videos.py projects/artifact-studio/_build/img/before-plain.webp
Needs Pillow and ffmpeg.
"""
import os, subprocess, sys, tempfile
from PIL import Image

for path in sys.argv[1:]:
    im = Image.open(path)
    n = getattr(im, "n_frames", 1)
    if n < 2:
        print(os.path.basename(path), "is a still; skipped"); continue
    stem = path[:-5]
    with tempfile.TemporaryDirectory() as tmp:
        lines = []
        for i in range(n):
            im.seek(i)
            frame = os.path.join(tmp, f"{i:04d}.png")
            im.convert("RGB").save(frame)
            lines += [f"file '{frame}'", f"duration {im.info.get('duration', 100) / 1000:.3f}"]
        lines.append(f"file '{frame}'")                                  # the concat demuxer needs the last frame named twice
        listing = os.path.join(tmp, "frames.txt")
        open(listing, "w").write("\n".join(lines) + "\n")
        base = ["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", listing, "-vf", "fps=20,scale=trunc(iw/2)*2:trunc(ih/2)*2", "-an"]
        subprocess.run(base + ["-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "31", "-preset", "slow", "-movflags", "+faststart", stem + ".mp4"], check=True)
        subprocess.run(base + ["-c:v", "libvpx-vp9", "-pix_fmt", "yuv420p", "-crf", "44", "-b:v", "0", "-row-mt", "1", stem + ".webm"], check=True)
    im.seek(0)
    im.convert("RGB").save(stem + "-poster.webp", "WEBP", quality=78, method=6)
    size = lambda p: f"{os.path.getsize(p) // 1024} KB"
    print(f"{os.path.basename(path)}: {n} frames, {size(path)} -> mp4 {size(stem + '.mp4')}, webm {size(stem + '.webm')}, poster {size(stem + '-poster.webp')}")
