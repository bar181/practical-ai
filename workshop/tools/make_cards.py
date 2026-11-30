"""make_cards.py : make each project's card picture, a small still of what the tool makes.

For each project below it writes projects/<name>/_build/img/card.webp, 640 by 480 pixels. The website
shows it on the tools page and the home page, so a visitor sees a tool's output before opening it.
A wide capture fills the card. A tall capture shows its top. Phone captures stand side by side on a mat.
Run it from the repository root after a source picture changes:  python3 workshop/tools/make_cards.py
Name projects to make only theirs:  python3 workshop/tools/make_cards.py gist-publisher
A card is a picture of a real output. Where a tool has none yet, its card is a still of the drawing its
README shows (a -poster.webp beside it). Needs Pillow.
"""
import os, sys
from PIL import Image

W, H, MAT = 640, 480, (36, 18, 26)          # the mat is the site's second velvet, #24121a

# The picture or pictures each card is made from, in the project's _build/img/. More than one: phones on a mat.
SOURCES = {
    "agentic-process": ["pilot-brief.webp"],
    "artifact-studio": ["before-plain-poster.webp", "scroll-lesson-poster.webp"],
    "decision-support": ["result.webp"],
    "document-to-action-brief": ["example-brief.webp"],
    "gist-publisher": ["concept-poster.webp"],             # the last frame of concept.svg: no output captured yet
    "learnings-database": ["example-reply.webp"],
    "meeting-notes-to-actions": ["result.webp"],
    "practical-ai-guide": ["result.webp"],
    "rare-find": ["store-1-today.webp", "store-2-result.webp", "store-3-scorecard.webp"],
    "research-brief": ["result.webp"],
    "rubric-reviewer": ["result.webp"],
    "site-studio": ["result.webp"],
    "tone-studio": ["tone-visionary-poster.webp", "tone-storyteller-poster.webp", "tone-analyst-poster.webp"],
    "web-sections": ["sample-sites-poster.webp"],
    "website-audit": ["report.webp"],
    "weekly-status-update": ["result.webp"],
    "write-in-my-voice": ["result.webp"],
}


def first_frame(path):
    im = Image.open(path)
    im.seek(0)
    return im.convert("RGB")


def card(pictures):
    if len(pictures) == 1:
        im = pictures[0]
        scale = max(W / im.width, H / im.height)                 # fill the card
        im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
        return im.crop((0, 0, W, H))                              # keep the top left: the answer comes first
    out = Image.new("RGB", (W, H), MAT)
    gap, pad = 20, 28
    # Phones side by side, as tall as the card allows, then shrunk together to fit its width; centred.
    hh = H - 2 * pad
    sized = [im.resize((round(im.width * hh / im.height), hh), Image.LANCZOS) for im in pictures]
    total = sum(im.width for im in sized) + gap * (len(sized) - 1)
    if total > W - 2 * pad:
        k = (W - 2 * pad) / total
        sized = [im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS) for im in sized]
        total = sum(im.width for im in sized) + gap * (len(sized) - 1)
    x = (W - total) // 2
    for im in sized:
        out.paste(im, (x, (H - im.height) // 2)); x += im.width + gap
    return out


root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "projects")
only = sys.argv[1:]
unknown = [n for n in only if n not in SOURCES]
if unknown:
    sys.exit("No card source for: " + ", ".join(unknown))
for name, files in sorted(SOURCES.items()):
    if only and name not in only:
        continue
    folder = os.path.join(root, name, "_build", "img")
    missing = [f for f in files if not os.path.exists(os.path.join(folder, f))]
    if missing:
        sys.exit(f"{name}: no {', '.join(missing)} in _build/img/")
    out = os.path.join(folder, "card.webp")
    card([first_frame(os.path.join(folder, f)) for f in files]).save(out, "WEBP", quality=80, method=6)
    print(f"{name}: card.webp {os.path.getsize(out) // 1024} KB")
