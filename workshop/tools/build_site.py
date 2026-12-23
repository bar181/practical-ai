"""build_site.py OUT_FOLDER: assemble the Practical AI web site that GitHub Pages publishes.

Copies the finished pages out of the repository and writes two small index pages. Nothing is
generated from scratch: every page on the site is a file already checked in.

  /                                   the Bradley Academy site, added on top by the workflow (projects/site-studio/)
  /artifact-studio/                   index for the two master pages and the worked examples
  /artifact-studio/showcase.html      master 1: photo, scroll and cinematic effects, layouts, social picture sizes, voices
  /artifact-studio/components.html    master 2: pages, decks, parts, design ideas, the picker, the skill
  /artifact-studio/base/examples/     the worked examples (same path as the repository, so their links work); instant/ holds the Level 1 runs
  /artifact-studio/try-it-keynote.html  the page the README's try-it prompt made
  /tone-studio/                       the seven tone landing pages and the examples page that shows them all
  /web-sections/                      the section library, the post previews and the four sample sites (same paths as the repository's base/)
  /rare-find/                         the game, and how-it-was-made.html
  /website-audit/                     the report template and the worked example report (same paths as the repository's base/)
  /reports/                           one explainer page per project
  /llms.txt                           the index for AI agents, from projects/practical-ai-guide/

The home page and the tool pages are the React site in projects/site-studio/, which the workflow
builds and copies over this folder.

Last, every page here gets what a search engine and a link preview need: a canonical address, a
description, an icon and a preview picture. The sample pages, about invented businesses, are marked noindex, so
no search or AI answer takes them for real; their links still work. The rest go in /sitemap-examples.xml.
The site's address is SITE_URL, as in site.config.ts.
Run: python3 workshop/tools/build_site.py _site
"""
import html, os, re, shutil, sys

if len(sys.argv) != 2:
    sys.exit(__doc__)
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.abspath(sys.argv[1])
STUDIO = os.path.join(ROOT, "projects", "artifact-studio")
REPO = "https://github.com/bar181/practical-ai"
SITE = os.environ.get("SITE_URL", "https://bar181.github.io/practical-ai").rstrip("/")

# Sample pages about invented businesses, courses and people, or copies made to compare.
SAMPLES = re.compile(r"""artifact-studio/(try-it-keynote|base/examples/(report|voice-(?!explainer|visionary)[a-z]+|before-after/.+|instant/.+-(before|after)))\.html
    |tone-studio/base/examples/[a-z-]+/landing\.html
    |web-sections/base/examples/(?!index)[a-z-]+\.html
    |website-audit/base/report-template\.html""", re.X)
# The same page at two addresses: the one to list.
SAME_AS = {"reports/rare-find.html": "rare-find/how-it-was-made.html"}
# Descriptions for pages that do not carry their own.
ABOUT = {
    "artifact-studio/showcase.html": "Artifact Studio's showcase: photo, scroll and cinematic effects, layouts, social picture sizes and seven voices, live on one page.",
    "artifact-studio/components.html": "Artifact Studio's components: four pages, four decks, every part, the design ideas, the picker and the skill, live on one page.",
    "artifact-studio/base/examples/photo-effects.html": "One picture shown three ways: a page an AI assistant made from one prompt, unedited, with the prompt to make your own.",
    "artifact-studio/base/examples/voice-explainer.html": "How to use Artifact Studio, as a page an AI assistant made from one prompt, unedited, with the prompt to make your own.",
    "rare-find/index.html": "Rare Find: the daily trivia game where the right answer nobody else thought of wins. Free, in your browser.",
    "rare-find/how-it-was-made.html": "How to build a game like Rare Find with an AI agent.",
    "reports/2026-11-15-artifact-studio-library.html": "How Artifact Studio became a library: what was built on 15 November 2026, how to use it, and what was not checked.",
    "reports/2026-11-15-artifact-studio-library-deck.html": "How Artifact Studio became a library: the slide deck of the 15 November 2026 report.",
    "website-audit/base/examples/bradley-academy-report.html": "A worked Website audit report: this site, checked and scored on 22 November 2026, with the fixes in order.",
    "web-sections/base/template/post-previews.html": "Web Sections: preview frames that show a social post as it will look before you publish it.",
}


def copy(src, dst):
    dst = os.path.join(OUT, dst)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copyfile(os.path.join(ROOT, src), dst)


def title(path):
    text = open(os.path.join(ROOT, path), encoding="utf-8").read(20000)
    start = text.find("<title>") + 7
    return html.unescape(text[start:text.find("</title>", start)]).strip()


def page(name, heading, intro, sections):
    body = "".join(
        f"<h2>{html.escape(h)}</h2><ul>"
        + "".join(f'<li><a href="{href}">{html.escape(text)}</a>{": " + html.escape(note) if note else ""}</li>' for href, text, note in links)
        + "</ul>"
        for h, links in sections
    )
    out = os.path.join(OUT, name)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(f"""<!DOCTYPE html>
<!-- Generated by workshop/tools/build_site.py. Change that script, not this file. -->
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(heading)}</title>
<meta name="description" content="{html.escape(intro)}">
<style>
body{{font:400 17px/1.55 system-ui,-apple-system,"Segoe UI",sans-serif;color:#1b2228;background:#f6f8fb;margin:0}}
main{{max-width:620px;margin:0 auto;padding:44px 20px 60px}}
h1{{font-size:2rem;line-height:1.15;margin:0 0 10px}} h2{{font-size:1.15rem;margin:34px 0 8px}}
p{{margin:0 0 12px}} ul{{padding-left:1.2em;margin:0}} li{{margin:8px 0}}
a{{color:#1f4f8a;font-weight:600}} a:focus-visible{{outline:3px solid #d2b78c;outline-offset:2px}}
footer{{margin-top:44px;padding-top:16px;border-top:1px solid #d6dfea;font-size:.92rem;color:#4b596e}}
</style></head><body><main>
<h1>{html.escape(heading)}</h1><p>{html.escape(intro)}</p>{body}
<footer><a href="{REPO}">The tools on GitHub</a>. Made by Bradley Ross: <a href="https://www.linkedin.com/in/bradaross/">LinkedIn</a>.</footer>
</main></body></html>
""")


if os.path.exists(OUT):
    shutil.rmtree(OUT)

# Artifact Studio: the two master pages, the worked examples, and the page the try-it prompt made
copy("projects/artifact-studio/showcase.html", "artifact-studio/showcase.html")
copy("projects/artifact-studio/components.html", "artifact-studio/components.html")
copy("projects/artifact-studio/quality-results/runs/2026-11-17-try-it-keynote-photo/report.html", "artifact-studio/try-it-keynote.html")
examples, lesson = [], []
for dirpath, _, files in os.walk(os.path.join(STUDIO, "base", "examples")):
    for f in sorted(files):
        rel = os.path.relpath(os.path.join(dirpath, f), STUDIO)
        copy(os.path.join("projects", "artifact-studio", rel), os.path.join("artifact-studio", rel))
        if f.endswith(".html"):
            stem = f[:-5]
            note = ("the " + stem[6:] + " voice" if stem.startswith("voice-") else
                    {"photo-effects": "photo effects", "report": "a one-page report",
                     "2-teacher": "the teacher version", "3-story": "the story version"}.get(stem, ""))
            if "/instant/" in rel:
                continue                                  # the Level 1 runs: one page, instant/index.html, presents them
            (lesson if "before-after" in rel else examples).append((rel, title(os.path.join("projects", "artifact-studio", rel)), note))

# Web Sections: the section library, its photos, the post previews and the worked example, at the same relative paths
for dirpath, _, files in os.walk(os.path.join(ROOT, "projects", "web-sections", "base")):
    for f in files:
        if f.endswith((".html", ".jpg", ".svg", ".webp")):
            rel = os.path.relpath(os.path.join(dirpath, f), os.path.join(ROOT, "projects", "web-sections"))
            copy(os.path.join("projects", "web-sections", rel), os.path.join("web-sections", rel))

# Tone Studio: the seven tone landing pages and their photos, at the same relative paths
for dirpath, _, files in os.walk(os.path.join(ROOT, "projects", "tone-studio", "base", "examples")):
    for f in files:
        if f.endswith((".html", ".jpg")):
            rel = os.path.relpath(os.path.join(dirpath, f), os.path.join(ROOT, "projects", "tone-studio"))
            copy(os.path.join("projects", "tone-studio", rel), os.path.join("tone-studio", rel))

# The index for AI agents, at the site root (see projects/practical-ai-guide/)
copy("llms.txt", "llms.txt")

# Website audit: the report template and the worked example report
copy("projects/website-audit/base/report-template.html", "website-audit/base/report-template.html")
copy("projects/website-audit/base/examples/bradley-academy-report.html", "website-audit/base/examples/bradley-academy-report.html")

# Rare Find: the game and how it was made
copy("projects/rare-find/base/game.html", "rare-find/index.html")
copy("docs/reports/rare-find.html", "rare-find/how-it-was-made.html")

# One explainer page per project
for f in sorted(os.listdir(os.path.join(ROOT, "docs", "reports"))):
    if f.endswith(".html"):
        copy(os.path.join("docs", "reports", f), os.path.join("reports", f))

page("artifact-studio/index.html", "Artifact Studio: every example",
     "Professional design for your AI-generated content: pages, decks and posts, made in the chatbot you already use. Open any page below in your browser.",
     [("The two master pages", [
         ("showcase.html", "1. The showcase", "photo, scroll and cinematic effects, layouts, social picture sizes and seven voices"),
         ("components.html", "2. The components", "four pages, four decks, every part, the design ideas, the picker and the skill")]),
      ("Level 1: one message on a page you already have", [("base/examples/instant/index.html", "Three artifacts, before and after", "a report, a training document and a dashboard, live")]),
      ("Made by an AI from one prompt, unedited", [("try-it-keynote.html", "The page the try-it prompt made", "a scrolling keynote")] + sorted(examples)),
      ("One client lesson, made by the author from one source", lesson),
      ("Make your own", [(f"{REPO}/tree/main/projects/artifact-studio#try-it-now", "Copy the try-it prompt into your chatbot", "")])])

def finish(rel):
    """Add the canonical address, description and preview to one page. Returns its address if it should be listed."""
    path = os.path.join(OUT, rel)
    text = open(path, encoding="utf-8").read()
    head = text[:text.lower().find("</head>")]
    listed = SAME_AS.get(rel, rel)
    address = f"{SITE}/" + re.sub(r"(^|/)index[.]html$", r"\1", listed)
    own = re.search(r'<meta name="description" content="([^"]*)"', head)
    about = own.group(1) if own else html.escape(ABOUT.get(listed, ""))
    hidden = bool(SAMPLES.fullmatch(rel)) or 'name="robots"' in head
    if not about and not hidden:
        sys.exit(f"{rel}: add a description to the page, or to ABOUT in build_site.py")
    name = html.escape(html.unescape(re.search(r"<title>(.*?)</title>", head, re.S).group(1)).strip())
    project = rel.split("/")[0] if not rel.startswith("reports/") else os.path.basename(rel)[:-5]
    card = f"{project}/card.webp" if os.path.exists(os.path.join(ROOT, "projects", project, "_build", "img", "card.webp")) else "shared/bradley-ross-avatar.webp"
    tags = []
    if hidden:
        if 'name="robots"' not in head: tags.append('<meta name="robots" content="noindex, follow">')
    else:
        tags.append(f'<link rel="canonical" href="{address}">')
    if 'rel="icon"' not in head: tags.append(f'<link rel="icon" href="{SITE}/favicon.svg" type="image/svg+xml">')
    if about and not own: tags.append(f'<meta name="description" content="{about}">')
    if 'property="og:' not in head:
        tags += ['<meta property="og:type" content="website">', '<meta property="og:site_name" content="Bradley Academy">',
                 f'<meta property="og:title" content="{name}">', f'<meta property="og:url" content="{address}">',
                 f'<meta property="og:image" content="{SITE}/media/{card}">', '<meta name="twitter:card" content="summary">']
        if about: tags.append(f'<meta property="og:description" content="{about}">')
    at = text.index("</title>") + len("</title>")
    open(path, "w", encoding="utf-8").write(text[:at] + "\n" + "\n".join(tags) + text[at:])
    return None if hidden or rel in SAME_AS else address


pages = sorted(os.path.relpath(os.path.join(d, f), OUT) for d, _, fs in os.walk(OUT) for f in fs if f.endswith(".html"))
listed = [a for a in map(finish, pages) if a]
open(os.path.join(OUT, "sitemap-examples.xml"), "w", encoding="utf-8").write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{html.escape(a)}</loc></url>\n" for a in listed) + "</urlset>\n")
print(f"search: {len(listed)} pages listed, {len(pages) - len(listed)} samples and copies left out")

count = sum(len(fs) for _, _, fs in os.walk(OUT))
print(f"site: {count} files -> {OUT}")
