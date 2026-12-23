"""check_built_site.py FOLDER: check the assembled site before it is published.

What a search engine or an AI agent relies on must be true: every address in the sitemaps, the
.well-known files, llms.txt and the Markdown pages exists; every skill's checksum matches its file; every
listed page has a title, a description, a canonical address and one language; no listed page is
marked noindex; and no link inside the site is a redirect, missing, or aimed at a part of a page that is gone.
Standard library only. Run it after build_site.py and the React build are both in FOLDER.
"""
import hashlib, html, json, os, re, sys
from urllib.parse import unquote, urljoin, urlsplit

if len(sys.argv) != 2:
    sys.exit(__doc__)
ROOT = os.path.abspath(sys.argv[1])
problems = []


def read(rel):
    if not os.path.isfile(os.path.join(ROOT, rel)):
        problems.append(f"{rel}: missing")
        return ""
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        return f.read()


robots = read("robots.txt")
maps = re.findall(r"^Sitemap: (\S+)$", robots, re.M)
SITE = maps[0].rsplit("/", 1)[0]                                # https://bradley.academy, or .../practical-ai
BASE = urlsplit(SITE).path


def file_of(address):
    """The file an address on this site is served from, or None when it is on another site."""
    parts = urlsplit(address)
    if parts.netloc and parts.netloc != urlsplit(SITE).netloc or parts.scheme not in ("", "http", "https"): return None
    if not (parts.path == BASE or parts.path.startswith(BASE + "/")): return None
    path = unquote(parts.path[len(BASE):]).lstrip("/")
    return path + "index.html" if path == "" or path.endswith("/") else path


def need(address, where):
    rel = file_of(address)
    if rel is not None and not os.path.isfile(os.path.join(ROOT, rel)):
        redirect = os.path.isdir(os.path.join(ROOT, rel))
        problems.append(f"{where}: {address} {'is a redirect: add the closing slash' if redirect else 'does not exist'}")


# 1. The sitemaps, and every page they list
listed = [a for m in maps for a in re.findall(r"<loc>([^<]+)</loc>", read(file_of(m)))]
for address in map(html.unescape, listed):
    need(address, "sitemap")
    rel = file_of(address)
    if not os.path.isfile(os.path.join(ROOT, rel)): continue
    head = read(rel).split("</head>")[0]
    for what, pattern in {"title": r"<title>[^<]+</title>", "description": r'name="description" content="[^"]+"', "language": r'<html[^>]* lang="',
                          "canonical address": rf'rel="canonical" href="{re.escape(address)}"'}.items():
        if not re.search(pattern, head): problems.append(f"{rel}: no {what}")
    if "noindex" in head: problems.append(f"{rel}: in a sitemap, but marked noindex")

# 2. The files for AI agents
def digest(address):
    with open(os.path.join(ROOT, file_of(address)), "rb") as f:
        return "sha256:" + hashlib.sha256(f.read()).hexdigest()

manifest = json.loads(read(".well-known/arw.json"))
skills = json.loads(read(".well-known/agent-skills/index.json"))["skills"]
catalog = json.loads(read(".well-known/ai-catalog.json"))["entries"]
for page in manifest["content"]:
    need(page["url"], "arw.json"); need(page["markdown_url"], "arw.json")
    if page["markdown_url"] not in read(file_of(page["url"])): problems.append(f"{page['url']}: does not link to its Markdown page")
    for address in re.findall(r"\]\(([^)\s]+)\)", read(file_of(page["markdown_url"]))): need(address, page["markdown_url"])
for entry in catalog: need(entry["url"], "ai-catalog.json")
for name, address, stated in [(s["name"], s["url"], s["digest"]) for s in skills] + [(s["name"], s["skill_doc"], s["digest"]) for s in manifest["skills"]]:
    need(address, "skills")
    if os.path.isfile(os.path.join(ROOT, file_of(address))) and digest(address) != stated: problems.append(f"skill {name}: the checksum does not match {address}")
for address in re.findall(r"https://[^)\s\"]+", read("llms.txt")): need(address, "llms.txt")
home = read("index.html")
for rel in ("arw", "ai-catalog", "describedby"):
    if f'rel="{rel}"' not in home: problems.append(f'index.html: no <link rel="{rel}">')

# 3. Links inside the site's own pages
for page in manifest["content"]:
    for href in re.findall(r'<a [^>]*href="([^"]+)"', read(file_of(page["url"]))):
        address, where = urljoin(page["url"], html.unescape(href)), file_of(page["url"])
        need(address, where)
        target, part = file_of(address), urlsplit(address).fragment
        if target and target.endswith(".html") and part and os.path.isfile(os.path.join(ROOT, target)) and not re.search(rf'id="(panel-)?{re.escape(unquote(part))}"', read(target)):  # a tab opens from its panel's name
            problems.append(f"{where}: {address} points to a part of the page that does not exist")

print(f"{len(listed)} pages listed, {len(manifest['content'])} with Markdown, {len(skills)} skills, {len(set(problems))} problems")
for p in sorted(set(problems)): print("-", p)
sys.exit(bool(problems))
