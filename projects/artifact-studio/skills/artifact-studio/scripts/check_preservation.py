#!/usr/bin/env python3
"""check_preservation.py BEFORE.html AFTER.html [--json]: did a redesign keep everything?

The content-preservation check for "enhance something already made". It reads both files as HTML,
with no browser and no network, and reports:

  text      every piece of text in BEFORE appears in AFTER, word for word (only spacing may differ)
  pictures  every picture in BEFORE is in AFTER, with the same source and the same alt text
  links     every link target in BEFORE is still a link target in AFTER
  controls  every element id, form field name and script function in BEFORE is still in AFTER
  counts    a piece of text that appears several times in BEFORE appears at least as often in AFTER
  rows      each table row of BEFORE keeps its cells together in one row of AFTER (no values swapped
            between rows), when AFTER still has tables
  added     text in AFTER that is nowhere in BEFORE, for a person to check: a redesign may repeat
            the artifact's own words as labels, but should add no facts
Order is not checked: a redesign may reorder sections for the reader.

Text inside <script>, <style>, <noscript> and <template> is not page text and is skipped. Text the
page hides until a click (an answer behind a button) is still page text and is checked.

Exit code 0 when text, counts, rows, pictures and links are all kept. Missing controls are reported as warnings:
a rebuilt control can work with a new id, so a person or a browser test decides. Exit code 1 when
anything is lost, 2 when a file cannot be read. Standard library only, Python 3.8 or later.
"""
import hashlib
import json
import re
import sys
from html.parser import HTMLParser

SKIP = {"script", "style", "noscript", "template"}
# Tags that start a new line of text in a browser. Inline tags (span, b, a, em...) add no space, so a
# sentence split by a new <span> still reads as one sentence.
BLOCK = {"p", "div", "li", "td", "th", "tr", "h1", "h2", "h3", "h4", "h5", "h6", "section", "article", "header", "footer",
         "br", "ul", "ol", "table", "thead", "tbody", "figure", "figcaption", "label", "button", "main", "nav", "aside",
         "blockquote", "pre", "dt", "dd", "dl", "option", "select", "summary", "details", "caption", "hr", "img", "input", "textarea"}
FIELDS = {"input", "select", "textarea", "button"}


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.skip = 0
        self.texts, self.pictures, self.links = [], [], set()
        self.flow = []                            # the page text as a browser lays it out
        self.rows, self._row, self._cell = [], None, None
        self.ids, self.names, self.scripts = set(), set(), []
        self._script = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in BLOCK:
            self.flow.append(" ")
        if tag == "tr":
            self._row = []
        if tag in ("td", "th") and self._row is not None:
            self._cell = []
        if tag in SKIP:
            self.skip += 1
            if tag == "script":
                self._script = []
        if a.get("id"):
            self.ids.add(a["id"])
        if tag in FIELDS and a.get("name"):
            self.names.add(a["name"])
        if tag == "img":
            src = a.get("src") or ""
            self.pictures.append({"src": src, "key": key(src), "alt": a.get("alt", "")})
        if tag == "a" and a.get("href") and not a["href"].startswith("javascript:"):
            self.links.add(a["href"])
        for k, v in attrs:                       # inline handlers name functions too: onclick="setCrew('a', this)"
            if k.startswith("on") and v:
                self.scripts.append(v)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag in SKIP:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if tag in BLOCK:
            self.flow.append(" ")
        if tag in ("td", "th") and self._cell is not None and self._row is not None:
            self._row.append(norm("".join(self._cell))); self._cell = None
        if tag == "tr" and self._row is not None:
            if any(self._row): self.rows.append(tuple(self._row))
            self._row = None
        if tag in SKIP and self.skip:
            self.skip -= 1
            if tag == "script" and self._script is not None:
                self.scripts.append("".join(self._script))
                self._script = None

    def handle_data(self, data):
        if self._script is not None:
            self._script.append(data)
            return
        if self.skip:
            return
        self.flow.append(data)
        if self._cell is not None:
            self._cell.append(data)
        t = norm(data)
        if t:
            self.texts.append(t)


def norm(s):
    return re.sub(r"\s+", " ", s.replace(" ", " ")).strip()


def key(src):
    """A picture's identity: a data: address by the hash of its bytes, anything else by its address."""
    return "sha256:" + hashlib.sha256(src.encode()).hexdigest()[:16] if src.startswith("data:") else src


def functions(scripts):
    found = set()
    for s in scripts:
        found |= set(re.findall(r"\bfunction\s+([A-Za-z_$][\w$]*)", s))
        found |= set(re.findall(r"\b(?:const|let|var)\s+([A-Za-z_$][\w$]*)\s*=\s*(?:function\b|\([^)]*\)\s*=>|[A-Za-z_$][\w$]*\s*=>)", s))
    return found


def read(path):
    p = Page()
    with open(path, encoding="utf-8") as f:
        p.feed(f.read())
    p.close()
    return p


def compare(before_path, after_path):
    b, a = read(before_path), read(after_path)
    whole = " " + norm("".join(a.flow)) + " "
    missing_text = []
    for t in dict.fromkeys(b.texts):            # each distinct piece once, in page order
        if t not in whole:
            missing_text.append(t)
    after_pics = {p["key"]: p for p in a.pictures}
    missing_pics, changed_alt = [], []
    for p in b.pictures:
        if p["key"] not in after_pics:
            missing_pics.append(p["alt"] or p["src"][:60])
        elif after_pics[p["key"]]["alt"] != p["alt"]:
            changed_alt.append({"before": p["alt"], "after": after_pics[p["key"]]["alt"]})
    bflow, aflow = " " + norm("".join(b.flow)) + " ", whole
    fewer = [t for t in dict.fromkeys(b.texts) if t not in missing_text and len(t) > 3 and aflow.count(t) < bflow.count(t)]
    row_text = [" | ".join(r) for r in a.rows]
    broken_rows = []
    if a.rows:
        for r in b.rows:
            cells = [c for c in r if c]
            if not any(all(c in " | ".join(ar) for c in cells) for ar in a.rows):
                broken_rows.append(" | ".join(cells))
    added = [t for t in dict.fromkeys(a.texts) if len(t) > 2 and t not in bflow and not re.fullmatch(r"[\W\d]+", t)]
    used = " ".join(a.scripts)
    report = {
        "text": {"checked": len(dict.fromkeys(b.texts)), "missing": missing_text},
        "pictures": {"checked": len(b.pictures), "missing": missing_pics, "alt_changed": changed_alt},
        "links": {"checked": len(b.links), "missing": sorted(b.links - a.links)},
        "counts": {"fewer": fewer},
        "rows": {"checked": len(b.rows) if a.rows else 0, "broken": broken_rows, "note": "" if a.rows else "AFTER has no tables, so rows were not checked: check by hand"},
        "added": added,
        "controls": {
            "ids_missing": sorted(b.ids - a.ids),
            "field_names_missing": sorted(b.names - a.names),
            "functions_missing": sorted(f for f in functions(b.scripts) if not re.search(r"\b" + re.escape(f) + r"\b", used)),
        },
    }
    report["version"] = "1.1"
    report["kept"] = not (missing_text or missing_pics or changed_alt or report["links"]["missing"] or fewer or broken_rows)
    return report


def main(argv):
    args = [x for x in argv if not x.startswith("--")]
    if len(args) != 2:
        print(__doc__)
        return 2
    try:
        r = compare(*args)
    except (OSError, UnicodeDecodeError) as e:
        print(f"cannot read: {e}")
        return 2
    if "--json" in argv:
        print(json.dumps(r, indent=2))
    else:
        t, p, l, c = r["text"], r["pictures"], r["links"], r["controls"]
        print(f"text      {t['checked'] - len(t['missing'])} of {t['checked']} kept")
        for m in t["missing"]:
            print(f"  missing: {m[:100]}")
        print(f"pictures  {p['checked'] - len(p['missing'])} of {p['checked']} kept" + (f", {len(p['alt_changed'])} with a changed alt" if p["alt_changed"] else ""))
        for m in p["missing"]:
            print(f"  missing: {m}")
        print(f"links     {l['checked'] - len(l['missing'])} of {l['checked']} kept")
        for m in l["missing"]:
            print(f"  missing: {m}")
        for m in r["counts"]["fewer"]:
            print(f"  fewer times than before: {m[:100]}")
        rw = r["rows"]
        print(f"rows      {rw['checked'] - len(rw['broken'])} of {rw['checked']} kept together" + (f"  ({rw['note']})" if rw["note"] else ""))
        for m in rw["broken"]:
            print(f"  cells no longer in one row: {m[:100]}")
        if r["added"]:
            print(f"added     {len(r['added'])} new pieces of text, check by hand: " + "; ".join(x[:50] for x in r["added"][:8]))
        warn = c["ids_missing"] + c["field_names_missing"] + c["functions_missing"]
        print("controls  " + ("all ids, field names and functions kept" if not warn else "check by hand: " + ", ".join(warn)))
        print("KEPT" if r["kept"] else "LOST: see above")
    return 0 if r["kept"] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
