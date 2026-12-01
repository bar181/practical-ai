"""compare_digests.py LAST.json THIS.json [--step N] [--json]

Sets this period's digest beside the last one, theme by theme, so a person sees what is new, rising,
falling or gone. Both files are in the feedback-themes/1 format. Themes are matched by name, ignoring
case and spaces at the ends, so keep the theme list (the codebook) the same from week to week.

Counts come from each digest's coding, not from its stated counts: run check_digest.py on each
first. A theme is "rising" or "falling" when its share of comments moves by at least --step
percentage points (default 5), worked out from the exact shares, else "steady". Other is compared
like any theme. The report says how many points one comment is worth this time. "new" is a theme only in THIS; "gone" only in LAST.

Prints a table, then the urgent comments in each period. Exit 0.
"""
import json
import sys
from collections import Counter

from fb_common import OTHER, URGENT, load, pct


def shares(d):
    names = {t["id"]: t.get("name", t["id"]) for t in d.get("themes") or []}
    names[OTHER] = "Other"
    names[URGENT] = "Act today"
    tally = Counter()
    for entry in (d.get("coding") or {}).values():
        th = entry.get("theme") if isinstance(entry, dict) else entry
        tally[names.get(th, th)] += 1
    total = len(d.get("comments") or [])
    return {k.strip().lower(): (k, n) for k, n in tally.items()}, total


def compare(last, this, step=5):
    a, ta = shares(last)
    b, tb = shares(this)
    rows = []
    for key in list(b) + [k for k in a if k not in b]:
        name = (b.get(key) or a.get(key))[0]
        na = a[key][1] if key in a else 0
        nb = b[key][1] if key in b else 0
        pa, pb = pct(na, ta), pct(nb, tb)
        exact = (100 * nb / tb if tb else 0) - (100 * na / ta if ta else 0)
        if key not in a:
            label = "new"
        elif key not in b:
            label = "gone"
        elif exact >= step:
            label = "rising"
        elif -exact >= step:
            label = "falling"
        else:
            label = "steady"
        rows.append({"theme": name, "last": na, "last_percent": pa, "this": nb, "this_percent": pb,
                     "change_points": round(exact, 1), "label": label})
    order = {"new": 0, "rising": 1, "falling": 2, "gone": 3, "steady": 4}
    rows.sort(key=lambda r: (order[r["label"]], -r["this"]))
    return {"last_total": ta, "this_total": tb, "step": step, "rows": rows,
            "one_comment_points": round(100 / tb, 1) if tb else None,
            "urgent_last": len(last.get("urgent") or []), "urgent_this": len(this.get("urgent") or [])}


def main(argv):
    step = 5
    if "--step" in argv:
        i = argv.index("--step")
        step = int(argv[i + 1])
        argv = argv[:i] + argv[i + 2:]
    args = [x for x in argv if not x.startswith("--")]
    if len(args) != 2:
        sys.exit(__doc__)
    report = compare(load(args[0]), load(args[1]), step)
    if "--json" in argv:
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0
    print(f"Last: {report['last_total']} comments. This: {report['this_total']} comments. Step: {step} points.")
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
