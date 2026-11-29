"""measure_readmes.py [README ...]: how a README reads to a first-time visitor, as numbers.

With no arguments it measures the repository's README and every project's. For each file:
  words        prose words: code blocks, HTML tags, alt text and link addresses are not counted
  seen         the same, without what is folded away in <details>
  to picture   words before the first picture of the tool or its result (icons, buttons, badges and avatars skipped)
  to prompt    words before the first code block: the prompt to paste, or the first command
  sections     headings that start with '## '
A dash means the file has none. The plan in workshop/plans/project-format/ uses these numbers, and
check_project.py enforces the limit on 'seen' for a project that has a guides/ folder.
Reads files only. Exit code 0.
"""
import glob, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NOT_A_PICTURE = re.compile(r"icon|btn-|avatar|bradley-ross|/tiles/|shields\.io|badge", re.I)


def prose(text):
    text = re.sub(r"<!--.*?-->|```.*?```", " ", text, flags=re.S)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", text)                # a picture: its alt text is not read on the page
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)             # a link reads as its words
    text = re.sub(r"<[^>]+>|https?://\S+|[#*_`>|~-]+", " ", text)
    return re.findall(r"[A-Za-z0-9][A-Za-z0-9'’./%$-]*", text)


def measure(path):
    raw = open(path, encoding="utf-8").read()
    picture = next((m for m in re.finditer(r"<img[^>]*?src=\"([^\"]+)\"|!\[[^\]]*\]\(([^)\s]+)", raw) if not NOT_A_PICTURE.search(m.group(1) or m.group(2))), None)
    code = re.search(r"^```", raw, re.M)
    return [len(prose(raw)), len(prose(re.sub(r"<details>.*?</details>", " ", raw, flags=re.S))),
            len(prose(raw[:picture.start()])) if picture else "-", len(prose(raw[:code.start()])) if code else "-",
            len(re.findall(r"^## ", raw, re.M))]


files = sys.argv[1:] or [os.path.join(ROOT, "README.md")] + sorted(glob.glob(os.path.join(ROOT, "projects", "*", "README.md")))
rows = [["README", "words", "seen", "to picture", "to prompt", "sections"]]
for f in files:
    folder = os.path.basename(os.path.dirname(os.path.abspath(f)))
    rows.append([folder if folder != os.path.basename(ROOT) else "(repository)"] + [str(v) for v in measure(f)])
widths = [max(len(r[i]) for r in rows) for i in range(len(rows[0]))]
for r in rows:
    print("  ".join(c.ljust(widths[i]) if i == 0 else c.rjust(widths[i]) for i, c in enumerate(r)))
