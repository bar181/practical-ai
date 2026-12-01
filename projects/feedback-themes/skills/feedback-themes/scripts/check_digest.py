"""check_digest.py DIGEST.json [--strict] [--json]

Checks a feedback digest in the feedback-themes/1 format (../references/digest-format.md) against
its own comments. It never rewrites the digest; it reports.

Errors (exit 1):
  E1  the format is not feedback-themes/1, or comments or themes are missing
  E2  a comment id is repeated or empty
  E3  a comment is not coded, or is coded to a theme that does not exist (OTHER and URGENT are
      reserved main themes: no theme fits, or an urgent comment that fits no theme)
  E4  a coding entry names a comment that does not exist
  E5  a theme's stated count or percent does not match the coding (a percent must be the share
      rounded to the nearest whole number)
  E6  a theme with comments has no quote
  E7  a quote is not word for word in the comment it names
  E8  a quote names a comment that is not coded to that theme (as its main theme or in "also")
  E9  an urgent entry names a missing comment, or its quote is not word for word, or a comment
      coded URGENT is not in the urgent list
  E10 the headline's total, top theme or top count does not match the coding
  E11 a theme id is repeated, or "also" repeats the main theme or names a missing theme
  E12 a key is repeated inside one JSON object, for example a comment coded twice in "coding"
Warnings (errors with --strict):
  W1  a comment uses words that often need action today (safety, legal, money or leaving,
      privacy) and is not in the urgent list. A person should look; the words may be harmless
  W2  more than a quarter of the comments are coded OTHER: the themes may be too narrow
  W3  two comments are word for word the same: a paste may have doubled them
  W4  a theme has no comments this time (kept from a saved theme list)
  W5  a next step is longer than eight words
  W6  a theme has only one comment: a theme needs two (an urgent one belongs under URGENT, the rest
      under OTHER)

Prints a short report; --json prints the report as JSON. Exit 0 when there are no errors.
"""
import json
import sys
from collections import Counter

from fb_common import DUPLICATES, FORMAT, OTHER, RESERVED, URGENT, load, norm, pct, quote_in, urgent_hits


def check(d):
    errors, warnings = [], []
    E = lambda code, msg: errors.append(f"{code} {msg}")
    W = lambda code, msg: warnings.append(f"{code} {msg}")

    for k in d.get(DUPLICATES, []):
        E("E12", f"the key {k!r} is repeated inside one object; the JSON reader keeps only the last")
    if d.get("format") != FORMAT:
        E("E1", f"format is {d.get('format')!r}, not {FORMAT!r}")
    comments = d.get("comments") or []
    themes = d.get("themes") or []
    if not comments:
        E("E1", "no comments")
    if not themes:
        E("E1", "no themes")
    if errors:
        return {"ok": False, "errors": errors, "warnings": warnings, "tally": {}}

    text = {}
    for c in comments:
        cid = str(c.get("id", "")).strip()
        if not cid:
            E("E2", "a comment has no id")
            continue
        if cid in text:
            E("E2", f"comment id {cid} is repeated")
        text[cid] = c.get("text", "")

    names = {}
    for t in themes:
        tid = str(t.get("id", "")).strip()
        if not tid or tid in names or tid in RESERVED:
            E("E11", f"theme id {tid!r} is empty, repeated or reserved")
        names[tid] = t.get("name", tid)

    coding = d.get("coding") or {}
    main = {}
    for cid, entry in coding.items():
        if cid not in text:
            E("E4", f"coding names {cid}, which is not a comment")
            continue
        entry = entry if isinstance(entry, dict) else {"theme": entry}
        th = entry.get("theme")
        if th not in RESERVED and th not in names:
            E("E3", f"{cid} is coded to {th!r}, which is not a theme")
            continue
        main[cid] = th
        for a in entry.get("also") or []:
            if a == th or a not in names:
                E("E11", f"{cid}: also {a!r} repeats the main theme or is not a theme")
    for cid in text:
        if cid not in coding:
            E("E3", f"{cid} is not coded: every comment has one main theme, {OTHER} or {URGENT}")

    total = len(text)
    tally = Counter(main.values())
    also = {cid: set((coding[cid] if isinstance(coding[cid], dict) else {}).get("also") or []) for cid in main}

    for t in themes:
        tid = t.get("id")
        n = tally.get(tid, 0)
        if n == 1:
            W("W6", f"{tid} {t.get('name')!r} has one comment: a theme needs two; use {URGENT} or {OTHER}")
        if n == 0:
            W("W4", f"{tid} {t.get('name')!r} has no comments coded to it as their main theme")
        if "count" in t and t["count"] != n:
            E("E5", f"{tid} {t.get('name')!r} says {t['count']} comments; the coding gives {n}")
        if "percent" in t and total and abs(t["percent"] - 100 * n / total) > 0.5 + 1e-9:
            E("E5", f"{tid} {t.get('name')!r} says {t['percent']}%; the coding gives {pct(n, total)}%")
        quotes = t.get("quotes") or []
        if n and not quotes:
            E("E6", f"{tid} {t.get('name')!r} has no quote")
        if len(str(t.get("next_step", "")).split()) > 8:
            W("W5", f"{tid} next step has more than eight words: {t['next_step']!r}")
        for q in quotes:
            cid, words = q.get("comment"), q.get("text", "")
            if cid not in text:
                E("E7", f"{tid} quotes {cid}, which is not a comment")
            elif not quote_in(words, text[cid]):
                E("E7", f"{tid} quote is not word for word in {cid}: {words!r}")
            elif main.get(cid) != tid and tid not in also.get(cid, set()):
                E("E8", f"{tid} quotes {cid}, but {cid} is coded to {main.get(cid)}")

    urgent = d.get("urgent") or []
    flagged = set()
    for u in urgent:
        cid = u.get("comment")
        if cid not in text:
            E("E9", f"urgent entry names {cid}, which is not a comment")
            continue
        flagged.add(cid)
        if u.get("quote") and not quote_in(u["quote"], text[cid]):
            E("E9", f"urgent quote is not word for word in {cid}: {u['quote']!r}")

    h = d.get("headline") or {}
    if "total" in h and h["total"] != total:
        E("E10", f"headline says {h['total']} comments; there are {total}")
    for cid, th in main.items():
        if th == URGENT and cid not in flagged:
            E("E9", f"{cid} is coded {URGENT} but is not in the urgent list")
    ranked = [(n, tid) for tid, n in tally.items() if tid not in RESERVED]
    if ranked:
        top_n = max(n for n, _ in ranked)
        tops = {tid for n, tid in ranked if n == top_n}
        if "top_theme" in h and h["top_theme"] not in tops:
            E("E10", f"headline's top theme is {h['top_theme']}; the largest is {', '.join(sorted(tops))} with {top_n}")
        if "top_count" in h and h["top_count"] != top_n:
            E("E10", f"headline's top count is {h['top_count']}; the largest theme has {top_n}")
    if "urgent" in h and h["urgent"] != len(flagged):
        E("E10", f"headline says {h['urgent']} urgent; the urgent list has {len(flagged)}")

    for cid, body in text.items():
        if cid in flagged:
            continue
        hits = urgent_hits(body)
        if hits:
            what = ", ".join(f"{cat} ('{w}')" for cat, w in hits)
            W("W1", f"{cid} is not in the urgent list but mentions {what}. Look before you send the digest")
    if total and tally.get(OTHER, 0) * 4 > total:
        W("W2", f"{tally[OTHER]} of {total} comments are {OTHER}: the themes may be too narrow")
    seen = {}
    for cid, body in text.items():
        key = norm(body).lower()
        if key and key in seen:
            W("W3", f"{cid} is word for word the same as {seen[key]}")
        seen.setdefault(key, cid)

    label = {OTHER: "Other", URGENT: "Act today"}
    rows = {tid: {"name": names.get(tid, label.get(tid)), "count": tally.get(tid, 0), "percent": pct(tally.get(tid, 0), total)}
            for tid in list(names) + [r for r in RESERVED if tally.get(r)]}
    return {"ok": not errors, "errors": errors, "warnings": warnings, "total": total,
            "coded": len(main), "urgent": sorted(flagged), "tally": rows}


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    if len(args) != 1:
        sys.exit(__doc__)
    report = check(load(args[0]))
    if "--strict" in argv and report["warnings"]:
        report["errors"] += [f"(strict) {w}" for w in report["warnings"]]
        report["ok"] = False
    if "--json" in argv:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(f"{'OK' if report['ok'] else 'FAILED'}: {report.get('total', 0)} comments, {report.get('coded', 0)} coded, "
              f"{len(report['errors'])} errors, {len(report['warnings'])} warnings")
        for tid, r in sorted(report.get("tally", {}).items(), key=lambda x: -x[1]["count"]):
            print(f"  {tid:>6}  {r['count']:>4}  {r['percent']:>3}%  {r['name']}")
        for e in report["errors"]:
            print("ERROR  " + e)
        for w in report["warnings"]:
            print("WARN   " + w)
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
