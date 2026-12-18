"""number_comments.py INPUT [--column NAME] [--lines] [--source TEXT] [--out FILE]

Turns raw feedback into numbered comments, C1, C2, ..., in the feedback-themes/1 format, so a model
and the checker agree on what "comment 7" is before any theme is named.

INPUT is a .csv or .tsv file (one comment per row, separated by commas, semicolons or tabs; --column names the text column, else the first column
whose header contains "comment", "review", "feedback", "text", "answer" or "response"), or a text
file. A text file is split on blank lines, or on every line with --lines. "-" reads standard input:
as text, or as a CSV when --column is given.
Empty comments are dropped and counted. Nothing else changes: the text is kept exactly as given.
A CSV's other columns (an issue number, a date, a rating) are kept beside each comment as "meta".

Writes JSON to --out (or standard output) with "format", "source" and "comments", and prints a
one-line summary to standard error. Exit 1 when no comment is found, 2 when the input cannot be read,
including a CSV row with more cells than headings: a comma outside quotes would cut the comment short.
"""
import csv
import io
import json
import re
import sys

from fb_common import FORMAT, cannot_read, options, read_text

GUESS = ("comment", "review", "feedback", "text", "answer", "response", "verbatim", "body")


def from_csv(raw, column=None, keep_meta=False):
    """Rows of a comma, semicolon or tab separated file, whichever its heading line uses."""
    head = raw.split("\n", 1)[0]
    mark = max(",;\t", key=head.count)
    rows = list(csv.DictReader(io.StringIO(raw), delimiter=mark))
    if not rows:
        return ([], None, []) if keep_meta else ([], None)
    headers = [h for h in rows[0] if h]
    extra = [i + 1 for i, r in enumerate(rows) if r.get(None)]
    if extra:
        cannot_read("the CSV", f"data row {', '.join(map(str, extra[:5]))} has more cells than headings. "
                    "A comment with the separator in it needs quotes round it")
    if column is None:
        named = [h for h in headers if any(g in h.lower() for g in GUESS)]
        words = [h for h in named if not re.search(r"(?:^|[^a-z])(?:id|no|number|date|count|title|subject|type)$", h.lower())]
        column = (words or named or headers)[0]
    if column not in headers:
        cannot_read("the CSV", f"no column {column!r}. Columns: {', '.join(headers)}")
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
    args, opts = options(argv, ("--lines",), ("--column", "--source", "--out"), __doc__)
    if len(args) != 1:
        print(__doc__, file=sys.stderr)
        return 2
    raw = read_text(args[0])
    column, meta = None, None
    if args[0].lower().endswith((".csv", ".tsv")) or (args[0] == "-" and "--column" in opts):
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
