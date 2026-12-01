"""number_comments.py INPUT [--column NAME] [--lines] [--source TEXT] [--out FILE]

Turns raw feedback into numbered comments, C1, C2, ..., in the feedback-themes/1 format, so a model
and the checker agree on what "comment 7" is before any theme is named.

INPUT is a .csv file (one comment per row; --column names the text column, else the first column
whose header contains "comment", "review", "feedback", "text", "answer" or "response"), or a text
file. A text file is split on blank lines, or on every line with --lines. "-" reads standard input.
Empty comments are dropped and counted. Nothing else changes: the text is kept exactly as given.
A CSV's other columns (an issue number, a date, a rating) are kept beside each comment as "meta".

Writes JSON to --out (or standard output) with "format", "source" and "comments", and prints a
one-line summary to standard error. Exit 1 when no comment is found.
"""
import csv
import io
import json
import re
import sys

from fb_common import FORMAT

GUESS = ("comment", "review", "feedback", "text", "answer", "response", "verbatim", "body")


def read(path):
    if path == "-":
        return sys.stdin.read()
    with open(path, encoding="utf-8-sig") as f:
        return f.read()


def from_csv(raw, column=None, keep_meta=False):
    rows = list(csv.DictReader(io.StringIO(raw)))
    if not rows:
        return ([], None, []) if keep_meta else ([], None)
    headers = list(rows[0].keys())
    if column is None:
        column = next((h for h in headers if h and any(g in h.lower() for g in GUESS)), headers[0])
    if column not in headers:
        sys.exit(f"No column {column!r}. Columns: {', '.join(headers)}")
    texts = [r.get(column) or "" for r in rows]
    if keep_meta:
        return texts, column, [{k: v for k, v in r.items() if k != column and k} for r in rows]
    return texts, column


def from_text(raw, lines=False):
    parts = raw.splitlines() if lines else re.split(r"\n\s*\n", raw)
    return [p.strip() for p in parts]


def number(texts, meta=None):
    """Numbered comments, empty ones dropped. meta, if given, is one dict per text (the other CSV
    columns, such as an issue number or a date), kept beside its comment."""
    out = []
    for i, t in enumerate(texts):
        if t and t.strip():
            c = {"id": f"C{len(out) + 1}", "text": t.strip()}
            if meta and meta[i]:
                c["meta"] = meta[i]
            out.append(c)
    return out, len(texts) - len(out)


def main(argv):
    opts, args, i = {}, [], 0
    while i < len(argv):
        a = argv[i]
        if a in ("--column", "--source", "--out"):
            opts[a] = argv[i + 1]; i += 2
        elif a == "--lines":
            opts[a] = True; i += 1
        else:
            args.append(a); i += 1
    if "-h" in argv or "--help" in argv:
        args = ["--help"]
    if len(args) != 1 or args[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if args and args[0] in ("-h", "--help") else 2
    raw = read(args[0])
    column, meta = None, None
    if args[0].lower().endswith(".csv"):
        texts, column, meta = from_csv(raw, opts.get("--column"), keep_meta=True)
    else:
        texts = from_text(raw, opts.get("--lines", False))
    comments, dropped = number(texts, meta)
    out = {"format": FORMAT, "source": opts.get("--source", args[0]), "comments": comments}
    body = json.dumps(out, indent=2, ensure_ascii=False) + "\n"
    if "--out" in opts:
        with open(opts["--out"], "w", encoding="utf-8") as f:
            f.write(body)
    else:
        sys.stdout.write(body)
    where = f" from column {column!r}" if column else ""
    print(f"{len(comments)} comments numbered C1 to C{len(comments)}{where}; {dropped} empty dropped", file=sys.stderr)
    return 0 if comments else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
