"""render_digest.py DIGEST.json [--out FILE]

Writes a checked feedback-themes/1 digest as Markdown, in the same order as the Level 1 reply:
the headline, act today, the themes with a bar and their words, keep doing, worth watching, every comment
sorted, the tally, and the notes if the JSON has them. Tied biggest themes are named together, and a theme
one or two comments behind is named as close. Counts and percentages come from the coding, never from stated numbers.
Run check_digest.py first: this script refuses a digest with errors (exit 1).
"""
import sys

from check_digest import check
from fb_common import OTHER, URGENT, close_behind, load, options, pct

BAR = 20  # the widest bar, in blocks


def cell(text):
    """Text safe inside a table cell: one line, and a "|" written as "\\|"."""
    return " ".join(str(text or "").split()).replace("|", "\\|")


def render(d):
    report = check(d)
    if not report["ok"]:
        raise ValueError("the digest has errors:\n" + "\n".join(report["errors"]))
    total = report["total"]
    themes = {t["id"]: t for t in d["themes"]}
    tally = {tid: r["count"] for tid, r in report["tally"].items()}
    ranked = sorted(themes, key=lambda t: -tally.get(t, 0))
    top = ranked[0]
    urgent = d.get("urgent") or []
    text = {c["id"]: c["text"] for c in d["comments"]}
    out = []
    u = len(urgent)
    ties = [themes[t]["name"] for t in ranked[1:] if tally.get(t, 0) == tally[top]]
    tied = (f", tied with {' and '.join(ties)}" if 1 <= len(ties) <= 2 else f", tied with {len(ties)} others" if ties else "")
    near = close_behind({t: tally.get(t, 0) for t in ranked})
    ahead = (", just ahead of " + " and ".join(f"{themes[t]['name']} ({tally[t]})" for t in near) if 1 <= len(near) <= 2
             else f", just ahead of {len(near)} others" if near else "")
    out.append(f"**{total} comments read. {u if u else 'None'} {'needs' if u == 1 else 'need'} action today. "
               f"The biggest theme: {themes[top]['name']}{tied} ({tally[top]} of {total}, {pct(tally[top], total)}%){ahead}.**")
    out.append("")
    out.append("## Act today")
    if urgent:
        out.append("")
        out.append("| Comment | Their words | Why today | Suggested move |")
        out.append("| --- | --- | --- | --- |")
        for e in urgent:
            words = e.get("quote") or text[e["comment"]]
            out.append(f"| {e['comment']} | \"{cell(words)}\" | {cell(e.get('why'))} | {cell(e.get('move'))} |")
        if tally.get(URGENT):
            out.append("")
            out.append(f"Counted once, here: {tally[URGENT]} urgent {'comment fits' if tally[URGENT] == 1 else 'comments fit'} no theme below.")
    else:
        out.append("")
        out.append("None found: no comment mentions safety, legal action, money taken, privacy or someone leaving.")
    out.append("")
    out.append("## What people are saying")
    out.append("")
    out.append("| Theme | How many | Mood | In their words | Next step |")
    out.append("| --- | --- | --- | --- | --- |")
    most = max(tally.values()) or 1
    for tid in ranked:
        t, n = themes[tid], tally.get(tid, 0)
        bar = "█" * max(1, round(BAR * n / most))
        words = "; ".join(f"\"{cell(q['text'])}\" ({q['comment']})" for q in t.get("quotes", [])[:2])
        out.append(f"| {cell(t['name'])} | `{bar}` {n} ({pct(n, total)}%) | {cell(t.get('mood'))} | {words} | {cell(t.get('next_step'))} |")
    if tally.get(OTHER):
        bar = "\u2588" * max(1, round(BAR * tally[OTHER] / most))
        words = "; ".join(f"\"{cell(q['text'])}\" ({q['comment']})" for q in (d.get("other_quotes") or [])[:2]) or "See the list below"
        out.append(f"| Other | `{bar}` {tally[OTHER]} ({pct(tally[OTHER], total)}%) | mixed | {words} | {cell(d.get('other_next_step'))} |")
    k = d.get("keep_doing")
    if k:
        out.append("")
        out.append("## Keep doing")
        out.append("")
        out.append(k)
    q = d.get("quiet_signal")
    if q:
        out.append("")
        out.append("## Worth watching")
        out.append("")
        out.append(q)
    out.append("")
    out.append("## Every comment, sorted")
    out.append("")
    groups = {}
    for cid, entry in d["coding"].items():
        th = entry["theme"] if isinstance(entry, dict) else entry
        groups.setdefault(th, []).append(cid)
    key = lambda c: int(c[1:]) if c[1:].isdigit() else 0
    extra = [r for r in (URGENT, OTHER) if r in groups]
    for tid in ranked + extra:
        name = {OTHER: "Other", URGENT: "Act today only"}.get(tid) or themes[tid]["name"]
        ids = sorted(groups.get(tid, []), key=key)
        out.append(f"- **{name} ({len(ids)}):** {', '.join(ids)}")
    parts = " + ".join(str(len(groups.get(t, []))) for t in ranked + extra)
    out.append("")
    out.append(f"Tally: {parts} = {total}. Every comment counted once, under its main theme.")
    notes = d.get("notes") or []
    if notes:
        out.append("")
        out.append("## Notes")
        out.append("")
        out += [f"- {n}" for n in notes]
    return "\n".join(out) + "\n"


def main(argv):
    args, opts = options(argv, (), ("--out",), __doc__)
    if len(args) != 1:
        print(__doc__, file=sys.stderr)
        return 2
    try:
        md = render(load(args[0]))
    except ValueError as e:
        print(e, file=sys.stderr)
        return 1
    if "--out" in opts:
        with open(opts["--out"], "w", encoding="utf-8") as f:
            f.write(md)
    else:
        sys.stdout.write(md)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
