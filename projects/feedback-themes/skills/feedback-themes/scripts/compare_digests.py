"""compare_digests.py LAST.json THIS.json [--step N] [--least N] [--json]

Sets this period's digest beside the last one, theme by theme, so a person sees what is new, rising,
falling or gone. Both files are in the feedback-themes/1 format. Themes are matched by name, ignoring
case, spacing, the kind of apostrophe, a "(new)" mark and a full stop at the end, so keep the theme
list the same from week to week. A renamed theme shows as one gone and one new.

Counts come from each digest's coding, not from its stated counts. Both files are checked first, and
a digest with errors is refused (exit 1). A theme is "rising" or "falling" when its share of comments moves by at least --step
percentage points (default 5) and by at least --least comments' worth in the smaller period (default 2; 0 turns
this off), worked out from the exact shares, else "steady". So in a small week one comment never makes a trend.
Other and Act today are only rising, falling or steady. The report says how many points one comment is worth this time. "new" is a theme only in THIS; "gone" only in LAST.

Prints a table, then how many urgent comments each period had. Exit 0, 1 for a digest with errors, 2
for a file or option it cannot read.
"""
import json
import re
import sys
from collections import Counter

from check_digest import check
from fb_common import OTHER, URGENT, cannot_read, label, load, moved, options, pct, same


def match(name):
    """A theme's name as matched from one period to the next."""
    return re.sub(r"\s*\((?:new|saved)\)", "", same(name).lower()).strip(" .")


def shares(d):
    names = {t["id"]: t.get("name", t["id"]) for t in d.get("themes") or []}
    names[OTHER] = "Other"
    names[URGENT] = "Act today"
    tally = Counter()
    for entry in (d.get("coding") or {}).values():
        th = entry.get("theme") if isinstance(entry, dict) else entry
        tally[names.get(th, th)] += 1
    total = len(d.get("comments") or [])
    out = {}
    for k, n in tally.items():  # two spellings of one name add up; neither hides the other
        out[match(k)] = (k, n + out.get(match(k), (k, 0))[1])
    return out, total


def compare(last, this, step=5, least=2):
    a, ta = shares(last)
    b, tb = shares(this)
    rows = []
    for key in list(b) + [k for k in a if k not in b]:
        name = (b.get(key) or a.get(key))[0]
        na = a[key][1] if key in a else 0
        nb = b[key][1] if key in b else 0
        pa, pb = pct(na, ta), pct(nb, tb)
        exact = (100 * nb / tb if tb else 0) - (100 * na / ta if ta else 0)
        word = (moved if key in ("other", "act today") else label)(na, ta, nb, tb, step, least)
        rows.append({"theme": name, "last": na, "last_percent": pa, "this": nb, "this_percent": pb,
                     "change_points": round(exact, 1), "label": word})
    order = {"new": 0, "rising": 1, "falling": 2, "gone": 3, "steady": 4}
    rows.sort(key=lambda r: (order[r["label"]], -r["this"]))
    return {"last_total": ta, "this_total": tb, "step": step, "least": least, "rows": rows,
            "one_comment_points": round(100 / tb, 1) if tb else None,
            "urgent_last": len(last.get("urgent") or []), "urgent_this": len(this.get("urgent") or [])}


def main(argv):
    args, opts = options(argv, ("--json",), ("--step", "--least"), __doc__)
    if len(args) != 2:
        print(__doc__, file=sys.stderr)
        return 2
    try:
        step, least = float(opts.get("--step", 5)), float(opts.get("--least", 2))
    except ValueError:
        step = least = 0
    if least < 0:
        cannot_read("--least", "give a number of comments, 0 or more")
    if not 0 < step <= 100:
        cannot_read("--step", "give a number of points above 0, for example 5")
    digests = [load(a) for a in args]
    for path, d in zip(args, digests):
        errors = check(d)["errors"]
        if errors:
            print(f"REFUSED: {path} has errors, so its counts cannot be compared:", file=sys.stderr)
            print("\n".join(errors), file=sys.stderr)
            return 1
    report = compare(*digests, step, least)
    if "--json" in argv:
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0
    print(f"Last: {report['last_total']} comments. This: {report['this_total']} comments. Step: {step:g} points, and {least:g} comments' worth.")
    print(f"{'Theme':<34} {'Last':>9} {'This':>9} {'Change':>7}  Label")
    for r in report["rows"]:
        print(f"{r['theme'][:34]:<34} {r['last']:>3} ({r['last_percent']:>2}%) {r['this']:>3} ({r['this_percent']:>2}%) "
              f"{r['change_points']:>+6.1f}  {r['label']}")
    print(f"Urgent: {report['urgent_last']} last, {report['urgent_this']} this.")
    if report["one_comment_points"]:
        print(f"One comment is worth {report['one_comment_points']} points of share this time: read small changes with care.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
