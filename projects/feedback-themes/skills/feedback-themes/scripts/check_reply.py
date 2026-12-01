"""check_reply.py COMMENTS REPLY.md [--lines] [--skip N] [--json] [--save DIGEST.json]

Checks a digest a chatbot wrote in Markdown (the Level 1 or Level 2 reply) against the comments it
was given, with the same rules as check_digest.py. Use it to check a chat reply before you rely on it.

COMMENTS is a JSON file from number_comments.py, or a text file numbered the same way: split on
blank lines, or on every line with --lines; --skip N drops N heading lines first. The numbering must
match the reply's: C1 is the first comment.

From the reply it reads: the bold headline, the "Act today" table (and checks its quotes against
the comment in the same row), the themes table (name, count, percent, mood, next step), the "Every
comment, sorted" lines (the coding, and the number written on each line), the tally line, and every
quote written as "words" (C7) anywhere in the reply. It rebuilds the digest in the feedback-themes/1 format and
checks it. A reply it cannot read (no sorted lines, no themes table) fails with a message.

REPLY.md may be "-" to read the reply from standard input.

Exit 0 when the reply passes, 1 when it has errors, 2 when it cannot be read.
"""
import json
import re
import sys

from check_digest import check
from fb_common import FORMAT, OTHER, URGENT, load, quote_in
from number_comments import from_text, number

QUOTE = re.compile(r"[\"“]([^\"“”]+)[\"”]\s*\((C\d+)[^)]*\)")
ROW = re.compile(r"^\|(.+)\|\s*$")


def cells(line):
    return [c.strip() for c in ROW.match(line).group(1).split("|")]


def section(reply, title):
    """The lines under a heading (any level, or a bold line) that starts with title, to the next heading."""
    m = re.search(r"^(?:#+\s*|\*\*)" + re.escape(title) + r".*$", reply, re.M | re.I)
    if not m:
        return []
    rest = reply[m.end():]
    end = re.search(r"^(?:#+\s|\*\*[A-Z][^*]*:?\*\*\s*$)", rest, re.M)
    return (rest[:end.start()] if end else rest).splitlines()


def table(lines):
    rows = [cells(l) for l in lines if ROW.match(l)]
    return [r for r in rows[1:] if not all(set(c) <= set("-: ") for c in r)] if rows else []


def key(name):
    """A theme name as matched between the table and the sorted lines: case, marks such as
    "(urgent)" or "(new)", and punctuation ignored."""
    name = re.sub(r"\([^)]*\)", "", re.sub(r"[*_`]", "", name))
    return re.sub(r"[^a-z0-9]+", " ", name.lower()).strip()


def parse(reply):
    d = {"themes": [], "coding": {}, "urgent": [], "headline": {}}
    h = re.search(r"\*\*(\d+) comments read\. (None|\d+) needs? action today\. The biggest theme: (.+?) \((\d+) of (\d+), (\d+)%\)\.?\*\*", reply)
    top_name = None
    if h:
        d["headline"] = {"total": int(h.group(1)), "urgent": 0 if h.group(2) == "None" else int(h.group(2)),
                         "top_count": int(h.group(4))}
        top_name = re.split(r",? tied with ", h.group(3).strip())[0].strip()

    sorted_lines = [l for l in section(reply, "Every comment") if re.match(r"^\s*[-*]\s", l)]
    if not sorted_lines:
        raise LookupError("no 'Every comment, sorted' lines found")
    ids = {}
    for l in sorted_lines:
        m = re.match(r"^\s*[-*]\s+(?:\*\*)?(.+?)\s*\((\d+)\):?(?:\*\*)?:?\s*(.*)$", l)
        if not m:
            continue
        name = m.group(1).strip().rstrip(":").strip()
        reserved = {"other": OTHER, "act today": URGENT}.get(key(name))
        tid = reserved or ids.setdefault(key(name), f"T{len(ids) + 1}")
        listed = re.findall(r"C\d+", m.group(3))
        if int(m.group(2)) != len(listed):
            d.setdefault("_problems", []).append(
                f"E5 the sorted line for {name!r} says ({m.group(2)}) but lists {len(listed)} comments")
        for cid in listed:
            if cid in d["coding"]:
                d.setdefault("_problems", []).append(f"E3 {cid} is listed under two themes in 'Every comment, sorted'")
            d["coding"][cid] = {"theme": tid}
    tally = re.search(r"((?:\d+\s*\+\s*)+\d+)\s*=\s*(\d+)", "\n".join(section(reply, "Every comment")))
    if tally:
        parts = [int(x) for x in re.findall(r"\d+", tally.group(1))]
        d["_tally"] = (sum(parts), int(tally.group(2)))
        if sum(parts) != int(tally.group(2)):
            d.setdefault("_problems", []).append(
                f"E10 the tally line adds up to {sum(parts)} but says {tally.group(2)}")
    else:
        d.setdefault("_problems", []).append("E10 no tally line ('a + b + ... = N') under 'Every comment, sorted'")

    rows = table(section(reply, "What people are saying"))
    if not rows:
        raise LookupError("no themes table under 'What people are saying'")
    for r in rows:
        name = re.sub(r"\*", "", r[0]).strip()
        if key(name) == "other":
            continue
        tid = ids.get(key(name))
        if tid is None:
            tid = ids.setdefault(key(name), f"T{len(ids) + 1}")
        t = {"id": tid, "name": name, "quotes": []}
        cnt = re.search(r"(\d+)\s*\((\d+)%\)", r[1]) if len(r) > 1 else None
        if cnt:
            t["count"], t["percent"] = int(cnt.group(1)), int(cnt.group(2))
        if len(r) > 2:
            t["mood"] = r[2]
        if len(r) > 3:
            t["quotes"] = [{"comment": c, "text": q} for q, c in QUOTE.findall(r[3])]
        if len(r) > 4:
            t["next_step"] = r[4]
        d["themes"].append(t)
    if top_name is not None:
        d["headline"]["top_theme"] = ids.get(key(top_name), top_name)

    for r in table(section(reply, "Act today")):
        cid = re.search(r"C\d+", r[0])
        if cid:
            d["urgent"].append({"comment": cid.group(0), "why": r[2] if len(r) > 2 else "",
                                "move": r[3] if len(r) > 3 else ""})
            # Every quoted piece in "Their words" must be in this comment.
            words = r[1] if len(r) > 1 else ""
            for q in re.findall(r"[\"\u201c]([^\"\u201c\u201d]+)[\"\u201d]", words):
                d.setdefault("_urgent_quotes", []).append((cid.group(0), q))
    return d


def load_comments(path, lines=False, skip=0):
    if path.lower().endswith(".json"):
        return load(path)["comments"]
    raw = open(path, encoding="utf-8").read().splitlines()[skip:]
    return number(from_text("\n".join(raw), lines))[0]


def main(argv):
    lines, skip, save, args, i = "--lines" in argv, 0, None, [], 0
    while i < len(argv):
        if argv[i] in ("--skip", "--save"):
            if argv[i] == "--skip":
                skip = int(argv[i + 1])
            else:
                save = argv[i + 1]
            i += 2
        elif argv[i].startswith("--"):
            i += 1
        else:
            args.append(argv[i]); i += 1
    if len(args) != 2:
        sys.exit(__doc__)
    comments = load_comments(args[0], lines, skip)
    reply = sys.stdin.read() if args[1] == "-" else open(args[1], encoding="utf-8").read()
    try:
        d = parse(reply)
    except LookupError as e:
        print(f"CANNOT READ: {e}")
        return 2
    d.update({"format": FORMAT, "source": args[0], "comments": comments})
    report = check(d)
    text = {c["id"]: c["text"] for c in comments}
    # Every quote anywhere in the reply, attributed to a comment, must be word for word.
    in_themes = {(q["comment"], q["text"]) for t in d["themes"] for q in t["quotes"]}
    checked = len(in_themes)
    for q, cid in QUOTE.findall(reply):
        if (cid, q) in in_themes:
            continue
        in_themes.add((cid, q))
        checked += 1
        if cid not in text:
            report["errors"].append(f"E7 the reply quotes {cid}, which is not a comment")
        elif not quote_in(q, text[cid]):
            report["errors"].append(f"E7 quote is not word for word in {cid}: {q!r}")
    for cid, q in d.get("_urgent_quotes", []):
        checked += 1
        if cid in text and not quote_in(q, text[cid]):
            report["errors"].append(f"E9 the Act today quote is not word for word in {cid}: {q!r}")
    report["errors"] += d.get("_problems", [])
    if "_tally" in d and d["_tally"][1] != len(text):
        report["errors"].append(f"E10 the tally line says {d['_tally'][1]}; there are {len(text)} comments")
    report["errors"] = list(dict.fromkeys(report["errors"]))
    report["ok"] = not report["errors"]
    report["quotes_checked"] = checked
    if save:
        for k in ("_problems", "_tally", "_urgent_quotes"):
            d.pop(k, None)
        with open(save, "w", encoding="utf-8") as f:
            json.dump(d, f, indent=2, ensure_ascii=False)
    if "--json" in argv:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(f"{'OK' if report['ok'] else 'FAILED'}: {report.get('total', 0)} comments, {report.get('coded', 0)} coded, "
              f"{checked} quotes checked, {len(report['errors'])} errors, {len(report['warnings'])} warnings")
        for e in report["errors"]:
            print("ERROR  " + e)
        for w in report["warnings"]:
            print("WARN   " + w)
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
