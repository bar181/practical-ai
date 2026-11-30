#!/usr/bin/env python3
"""check_contract.py PAGE.html [NOTE.md] [--json]: does a result meet Artifact Studio's output contract?

The contract (AGENTS.md, and the skill's last step): one self-contained HTML file, phone first,
readable with motion off and with scripts off, and a delivery note with four headings in order:
Chose, Assumed, Missing, Check before sharing.

Checks on the page, with no browser and no network:
  one file      nothing loaded from elsewhere: scripts, stylesheets, @import, CSS url(), frames, pictures,
                srcset, audio, video, sources, objects, preloads (web fonts are allowed)
  phone first   a viewport meta tag
  language      <html lang="...">
  motion off    any animation or transition has a prefers-reduced-motion rule
  scripts off   nothing is hidden by default in a way only a script undoes (opacity:0 or
                visibility:hidden on a class that is not scoped under a script-added class)
Checks on the note, when given: the four headings, each once, in order.

Exit code 0 when every check passes, 1 when one fails, 2 when a file cannot be read.
Standard library only, Python 3.8 or later.
"""
import json
import re
import sys
from html.parser import HTMLParser

FONT_HOSTS = ("fonts.googleapis.com", "fonts.gstatic.com", "use.typekit.net", "rsms.me")
HEADINGS = ["Chose", "Assumed", "Missing", "Check before sharing"]


class Scan(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.external, self.viewport, self.lang, self.css = [], False, "", []
        self._style = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang", "")
        if tag == "meta" and (a.get("name") or "").lower() == "viewport":
            self.viewport = True
        if tag == "style":
            self._style = True
        rel = (a.get("rel") or "").lower()
        srcs = [a.get("src"), a.get("data"), a.get("poster")] if tag in ("script", "img", "iframe", "video", "audio", "source", "embed", "object", "track", "input") else []
        if tag == "link" and any(k in rel for k in ("stylesheet", "preload", "prefetch", "modulepreload", "icon")):
            srcs.append(a.get("href"))
        for attr in ("srcset", "imagesrcset"):
            if a.get(attr):
                srcs += [part.strip().split(" ")[0] for part in a[attr].split(",")]
        for src in srcs:
            if src and re.match(r"^(https?:)?//", src) and not any(h in src for h in FONT_HOSTS):
                self.external.append(f"<{tag}> {src[:80]}")
        if a.get("style"):
            self.css.append(a["style"])

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)

    def handle_endtag(self, tag):
        if tag == "style":
            self._style = False

    def handle_data(self, data):
        if self._style:
            self.css.append(data)


def hidden_without_script(css):
    """Rules that hide content by default, unless scoped under a class a script adds (.js, .ak-js, ...)."""
    found = []
    flat = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    for sel, body in re.findall(r"([^{}@]+)\{([^{}]*)\}", flat):
        sel = sel.strip()
        if re.fullmatch(r"(from|to|[\d.]+%)(\s*,\s*(from|to|[\d.]+%))*", sel):
            continue                              # a keyframe step, not a rule that hides content
        if re.search(r"opacity\s*:\s*0(\.0+)?\s*(;|$)|visibility\s*:\s*hidden", body):
            if re.search(r"(^|[\s,])(html)?\.(js|ak-js|has-js|js-motion|js-ready|motion)\b", sel):
                continue
            if re.search(r":not\(|\[aria-hidden|\[hidden|\.is-hidden|\.hidden|:hover|:focus|::|\.answer|\.ba-|\[data-side", sel):
                continue                          # states that a click or a hover sets on purpose
            found.append(sel[:80])
    return found


def check_page(path):
    s = Scan()
    with open(path, encoding="utf-8") as f:
        text = f.read()
    s.feed(text)
    css = "\n".join(s.css)
    for u in re.findall(r"@import\s+(?:url\()?\s*['\"]?([^'\")\s;]+)", css) + re.findall(r"url\(\s*['\"]?((?:https?:)?//[^'\")\s]+)", css):
        if re.match(r"^(https?:)?//", u) and not any(h in u for h in FONT_HOSTS):
            s.external.append(f"css {u[:80]}")
    moves = bool(re.search(r"@keyframes|animation\s*:|transition\s*:", css))
    return {
        "one_file": {"ok": not s.external, "external": s.external},
        "phone_first": {"ok": s.viewport},
        "language": {"ok": bool(s.lang), "lang": s.lang},
        "motion_off": {"ok": (not moves) or "prefers-reduced-motion" in css, "has_motion": moves},
        "scripts_off": {"ok": not hidden_without_script(css), "hidden": hidden_without_script(css)},
    }


def check_note(path):
    with open(path, encoding="utf-8") as f:
        note = f.read()
    at = []
    for h in HEADINGS:
        m = [x.start() for x in re.finditer(r"(?im)^\s*(?:#+\s*|\*\*|__)?\s*" + re.escape(h) + r"\s*(?:\*\*|__)?\s*:?", note)]
        at.append(m)
    found = [m[0] if m else -1 for m in at]
    ok = all(len(m) >= 1 for m in at) and found == sorted(found)
    return {"ok": ok, "found": {h: (len(m) > 0) for h, m in zip(HEADINGS, at)}, "in_order": found == sorted(found)}


def main(argv):
    args = [x for x in argv if not x.startswith("--")]
    if not 1 <= len(args) <= 2:
        print(__doc__)
        return 2
    try:
        r = {"page": check_page(args[0])}
        if len(args) == 2:
            r["note"] = check_note(args[1])
    except (OSError, UnicodeDecodeError) as e:
        print(f"cannot read: {e}")
        return 2
    ok = all(v["ok"] for v in r["page"].values()) and r.get("note", {"ok": True})["ok"]
    r["ok"] = ok
    r["version"] = "1.1"
    if "--json" in argv:
        print(json.dumps(r, indent=2))
    else:
        for k, v in r["page"].items():
            extra = v.get("external") or v.get("hidden") or ""
            print(f"{k:12} {'ok' if v['ok'] else 'FAIL'}" + (f"  {extra}" if extra and not v["ok"] else ""))
        if "note" in r:
            n = r["note"]
            print(f"{'note':12} {'ok' if n['ok'] else 'FAIL'}" + ("" if n["ok"] else f"  found: {n['found']}, in order: {n['in_order']}"))
        print("MEETS THE CONTRACT" if ok else "DOES NOT MEET THE CONTRACT")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
