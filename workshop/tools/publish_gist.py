"""publish_gist.py FILE [FILE ...] [--dry-run] [--skip-unmarked] [--root DIR]: publish a paper or an idea file as a public gist.

Run by .github/workflows/publish-gists.yml when one of these is merged to main. Merging is the
approval; this script never decides what to publish, it only copies what main already holds.

Two kinds of file, and nothing else:
  - a technical paper: docs/<slug>/paper.md or projects/<slug>/quality-results/paper.md.
    Gist file practical-ai-<slug>.md, described "Practical AI: <tool name>".
  - an idea file: projects/<slug>/level-2-files/gist/<name>.md.
    Gist file <name>.md, described "<title>: <the line under the title>".
Its last line is "Gist: not yet published." or "Gist: <link>". Without it the file is refused, or
skipped with --skip-unmarked (the workflow uses this on merge, so files not meant for a gist pass).

What goes into the gist:
  - the file without its last "Gist:" line, which only means something inside the repository;
  - relative links made absolute on main (pictures to raw.githubusercontent.com, other files to github.com);
  - a hidden comment at the top naming the source file.
Running again updates the same gist: the one the "Gist:" line links to, or else the owner's gist
that holds the same file name and that hidden comment. A gist with the same file name but without
the comment was not published from here, so it is never touched: the script stops and says so.
It never makes a second gist for the same file.

Needs GIST_TOKEN: a token that can write gists for the account that will own them. --dry-run needs
no token and publishes nothing; it prints what would be sent. Python 3 standard library only.
"""
import argparse, json, os, posixpath, re, sys, urllib.error, urllib.request

REPO = os.environ.get("GITHUB_REPOSITORY", "bar181/practical-ai")
BRANCH = "main"
API = os.environ.get("GITHUB_API_URL", "https://api.github.com").rstrip("/")
PAPER = re.compile(r"^(?:docs/(?P<a>[a-z0-9-]+)/paper\.md|projects/(?P<b>[a-z0-9-]+)/quality-results/paper\.md)$")
IDEA = re.compile(r"^projects/[a-z0-9-]+/level-2-files/gist/(?P<name>[a-z0-9-]+)\.md$")
GIST_LINE = re.compile(r"^Gist:\s*(.*?)\s*$")
GIST_ID = re.compile(r"gist\.github\.com/(?:[\w-]+/)?([0-9a-f]{20,})")
LINK = re.compile(r"(\]\()([^)\s]+)(\))|(\bsrc=\")([^\"]+)(\")")
PICTURE = (".svg", ".png", ".webp", ".jpg", ".jpeg", ".gif")


class Refused(Exception):
    pass


class Unmarked(Refused):
    pass


def plain(md):
    """Markdown link text and emphasis as plain text, for a gist description."""
    md = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", md)
    return re.sub(r"[*_`]", "", md).strip()


def absolute(target, folder, root):
    """A relative link from the paper's folder, as an absolute link to the same thing on main."""
    if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I) or target.startswith(("#", "/")):
        return target
    path, hash_, fragment = target.partition("#")
    resolved = posixpath.normpath(posixpath.join(folder, path))
    if resolved.startswith(".."):
        raise Refused(f"link leaves the repository: {target}")
    if not os.path.exists(os.path.join(root, resolved)):
        raise Refused(f"broken link: {target}")
    if os.path.isdir(os.path.join(root, resolved)):
        url = f"https://github.com/{REPO}/tree/{BRANCH}/{resolved}"
    elif resolved.lower().endswith(PICTURE):
        url = f"https://raw.githubusercontent.com/{REPO}/{BRANCH}/{resolved}"
    else:
        url = f"https://github.com/{REPO}/blob/{BRANCH}/{resolved}"
    return url + hash_ + fragment


def prepare(rel, root):
    """Read one paper or idea file and return what the gist should hold. Raises Refused if it is neither."""
    m, idea = PAPER.match(rel), IDEA.match(rel)
    if not (m or idea):
        raise Refused("not a paper or an idea file: expected docs/<slug>/paper.md, "
                      "projects/<slug>/quality-results/paper.md or projects/<slug>/level-2-files/gist/<name>.md")
    slug = (m.group("a") or m.group("b")) if m else None
    lines = open(os.path.join(root, rel), encoding="utf-8").read().rstrip().splitlines()
    last = GIST_LINE.match(lines[-1]) if lines else None
    if not last:
        raise Unmarked('the last line must be "Gist: not yet published." or "Gist: <link>"')
    known = GIST_ID.search(last.group(1))
    body = "\n".join(lines[:-1]).rstrip() + "\n"

    folder = posixpath.dirname(rel)
    parts = re.split(r"(```.*?```)", body, flags=re.S)                 # leave code blocks exactly as written
    for i in range(0, len(parts), 2):
        parts[i] = LINK.sub(lambda x: (x.group(1) or x.group(4)) + absolute(x.group(2) or x.group(5), folder, root) + (x.group(3) or x.group(6)), parts[i])
    source = f"https://github.com/{REPO}/blob/{BRANCH}/{rel}"
    content = f"<!-- Published from {source} on merge. Edit the source there; the next merge updates this gist. -->\n\n" + "".join(parts)

    at = next((i for i, l in enumerate(lines) if l.startswith("# ")), None)
    if at is None:
        raise Refused("no title: the file needs a '# ' heading")
    title = lines[at][2:].strip()
    if idea:
        under = []
        for l in lines[at + 1:]:
            if not l.strip() and under:
                break
            if l.strip() and not l.startswith(("!", "<", "#")):
                under.append(l.strip())
        filename, description = f"{idea.group('name')}.md", f"{plain(title)}: {plain(' '.join(under)).split('. ')[0].rstrip('.')}"
    else:
        filename, description = f"practical-ai-{slug}.md", f"Practical AI: {title.split(':')[0].strip()}"
    return {
        "path": rel,
        "source": source,
        "filename": filename,
        "description": description[:300],
        "content": content,
        "known_id": known.group(1) if known else None,
    }


def call(method, path, token, body=None):
    req = urllib.request.Request(API + path, method=method, data=json.dumps(body).encode() if body is not None else None)
    req.add_header("Authorization", f"Bearer {token}")
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "practical-ai-publish-gist")
    if body is not None:
        req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.loads(r.read() or b"null")
    except urllib.error.HTTPError as e:
        detail = e.read().decode(errors="replace")[:300]
        raise Refused(f"GitHub said {e.code} to {method} {path}: {detail}") from None


def find_existing(paper, token):
    """The owner's gist that this repository published from the same file, if any."""
    marker, page = f"Published from {paper['source']} ", 1
    while True:
        gists = call("GET", f"/gists?per_page=100&page={page}", token)
        if not gists:
            return None
        for g in gists:
            if paper["filename"] in (g.get("files") or {}):
                held = call("GET", f"/gists/{g['id']}", token)["files"][paper["filename"]].get("content") or ""
                if marker in held:
                    return g["id"]
                raise Refused(f"a gist with the file name {paper['filename']} already exists and was not published "
                              f"from here: {g.get('html_url', g['id'])}. Nothing was changed. Put its link on the "
                              f"file's last line (Gist: <link>) to replace it, or rename the file.")
        page += 1


def publish(paper, token):
    files = {paper["filename"]: {"content": paper["content"]}}
    gist_id = paper["known_id"] or find_existing(paper, token)
    if gist_id:
        g = call("PATCH", f"/gists/{gist_id}", token, {"description": paper["description"], "files": files})
        return "updated", g["html_url"]
    g = call("POST", "/gists", token, {"description": paper["description"], "public": True, "files": files})
    return "published", g["html_url"]


def report(line, summary=None):
    print(line)
    if summary and os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
            f.write(summary + "\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("papers", nargs="+")
    ap.add_argument("--dry-run", action="store_true", help="print what would be sent; publish nothing")
    ap.add_argument("--skip-unmarked", action="store_true", help='skip a file without a last "Gist:" line instead of refusing it')
    ap.add_argument("--root", default=".", help="the repository root (default: the current folder)")
    args = ap.parse_args()
    token = os.environ.get("GIST_TOKEN", "")
    if not token and not args.dry_run:
        sys.exit("GIST_TOKEN is not set. Nothing was published. See the setup notes in .github/workflows/publish-gists.yml.")
    in_actions = os.environ.get("GITHUB_ACTIONS") == "true"
    failed = 0
    for rel in args.papers:
        rel = rel.strip()
        rel = rel[2:] if rel.startswith("./") else rel
        if not rel:
            continue
        try:
            paper = prepare(rel, args.root)
            if args.dry_run:
                where = f"gist {paper['known_id']}" if paper["known_id"] else "the owner's gist with this file name, or a new public gist"
                report(f"DRY RUN {rel}: would send {paper['filename']} ({len(paper['content'].split())} words) to {where}, described \"{paper['description']}\"",
                       f"### Dry run: `{rel}`\n\nWould send `{paper['filename']}` to {where}, described \"{paper['description']}\". Nothing was published.\n\n<details><summary>The gist's content</summary>\n\n````markdown\n{paper['content']}````\n\n</details>\n")
                if not in_actions:
                    print(paper["content"])
                continue
            action, url = publish(paper, token)
            report(f"{action.upper()} {rel} -> {url}", f"- {action} `{rel}`: {url}")
            if in_actions:
                print(f"::notice title=Gist {action}::{rel} {url}")
        except Unmarked as e:
            if not args.skip_unmarked:
                failed += 1
                report(f"REFUSED {rel}: {e}", f"- refused `{rel}`: {e}")
                if in_actions:
                    print(f"::error title=Gist not published::{rel}: {e}")
            else:
                report(f"SKIPPED {rel}: no last \"Gist:\" line, so not meant for a gist", f"- skipped `{rel}`: no last `Gist:` line")
        except (Refused, OSError) as e:
            failed += 1
            report(f"REFUSED {rel}: {e}", f"- refused `{rel}`: {e}")
            if in_actions:
                print(f"::error title=Gist not published::{rel}: {e}")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
