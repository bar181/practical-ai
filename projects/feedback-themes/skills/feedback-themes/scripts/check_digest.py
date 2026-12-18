"""check_digest.py DIGEST.json [--comments COMMENTS.json] [--strict] [--json]

Checks a feedback digest in the feedback-themes/1 format (../references/digest-format.md) against
its own comments. It never rewrites the digest; it reports.

Errors (exit 1):
  E1  the format is not feedback-themes/1, comments or themes are missing, or a field has the wrong
      type (a percent written "20%", a quote written as plain text), or a field is not in the format
      (a misspelt "urgent" would lose every urgent comment). Your own fields may start with "x_"
  E2  a comment id is repeated or empty
  E3  a comment is not coded, or is coded to a theme that does not exist (OTHER and URGENT are
      reserved main themes: no theme fits, or an urgent comment that fits no theme)
  E4  the coding or "looked_at" names a comment that does not exist
  E5  a theme's stated count or percent does not match the coding (a percent must be the share
      rounded to the nearest whole number)
  E6  a theme with comments has no quote
  E7  a quote is not word for word in the comment it names: in a theme, in other_quotes, or written
      "words" (C4) in any line of text, a theme's definition included
  E8  a quote names a comment that is not coded to that theme (as its main theme or in "also")
  E9  an urgent entry names a missing comment, or its quote is not word for word, or a comment
      coded URGENT is not in the urgent list, or an entry is repeated, gives no "why", or is coded OTHER
  E10 the headline's total, top theme or top count does not match the coding
  E11 a theme id or name is repeated, a theme has no name or is called "Other" or "Act today", or "also" repeats the main theme or names a missing theme
  E12 a key is repeated inside one JSON object, for example a comment coded twice in "coding"
  E13 with --comments: the digest's comments are not the ones collected (dropped, added or reworded).
      Without --comments the checker can only trust the digest's own copy
Warnings (errors with --strict):
  W1  a comment uses words that often need action today (safety, legal, money or leaving,
      privacy) and is not in the urgent list. A person should look; the words may be harmless. Once
      someone has, record it: "looked_at": {"C6": "a moan about password rules"}; every entry is printed, so
      nobody can clear a warning unseen. The reverse is
      not checked: a danger in quiet words ("it doesn't sit flat any more") raises no warning
  W2  more than one comment in eight, and more than two, are coded OTHER: there may be a theme among them
  W3  two comments are word for word the same: a paste may have doubled them
  W4  a theme has no comments this time (kept from a saved theme list)
  W5  too long: a next step over eight words, a move over twenty, more than four notes or three quotes
  W6  a theme has only one comment: a theme needs two (an urgent one belongs under URGENT, the rest
      under OTHER)
  A theme marked "saved": true came from the person's saved list, so W4 and W6 do not apply to it:
  a quiet week for a saved theme is news, not a fault.

  W8  a quote starts straight after "not", "nobody", "if" or the like, or its "..." leaves one out, so it may
      say the opposite
  W9  a mood is not unhappy, happy, mixed or asking
  W10 words in quotation marks, with no comment number, that are in no comment (three words or more; two in
      an urgent entry's "why"), or words in italics beside a comment number that are not in that comment
  W13 an urgent entry has no suggested move
  W16 an urgent comment is counted under a theme whose mood is happy: its danger is filed as praise
  W19 a theme is named for a kind of comment ("General", "Complaints"), or there are fewer than 4 or more than
      10 themes for 20 comments or more, with no saved list
  W15 a line of text names a comment that does not exist (or last week's)
(W7, W11, W12, W14, W17, W18 and W20 belong to check_reply.py.)

DIGEST.json may be "-" to read standard input. Prints a short report; --json prints the report as
JSON. Exit 0 when there are no errors, 1 when there are, 2 when the input cannot be read.
"""
import json
import re
import sys
from collections import Counter

from fb_common import (DUPLICATES, FORMAT, OTHER, RESERVED, URGENT, cut_warning, italic_quotes, load, loose_quotes, norm,
                       numbered_quotes, options, pct, quote_in, urgent_hits, wrong_part)

MOODS = ("unhappy", "happy", "mixed", "asking")
FIELDS = ("format", "source", "comments", "themes", "coding", "urgent", "keep_doing", "quiet_signal", "other_quotes",
          "other_next_step", "headline", "notes", "looked_at", DUPLICATES)
# Words a digest may quote that are not a customer's: the tool's own.
OWN_WORDS = ("keep these themes", "my feedback themes", "act today", "last time", "draft: not sent")


def lines_of_text(d):
    """(where, line) for every line of prose in a digest that may quote or name a comment."""
    for u in d.get("urgent") or []:
        for field in ("why", "move"):
            yield f"urgent {u.get('comment')} {field}", str(u.get(field) or "")
    for t in d.get("themes") or []:
        yield f"{t.get('id')} next_step", str(t.get("next_step") or "")
        yield f"{t.get('id')} definition", str(t.get("definition") or "")
    yield "other_next_step", str(d.get("other_next_step") or "")
    for field in ("keep_doing", "quiet_signal", "notes"):
        value = d.get(field) or ""
        for line in (value if isinstance(value, list) else value.splitlines()):
            yield field, str(line)


def shape(d):
    """Fields of the wrong type, as E1 messages: the rest of the checks can then rely on them."""
    bad = [f"E1 {k!r} is not a field of {FORMAT}" for k in d if k not in FIELDS and not str(k).startswith("x_")]

    def need(value, kind, where, optional=True):
        if value is None and optional:
            return False
        ok = isinstance(value, kind) and not (kind is int and isinstance(value, bool))
        if not ok:
            names = {dict: "an object", list: "a list", str: "text", int: "a whole number", bool: "true or false"}
            bad.append(f"E1 {where} must be {names[kind]}, not {value!r}"[:160])
        return ok

    for field, kind in (("comments", list), ("themes", list), ("coding", dict), ("urgent", list), ("headline", dict),
                        ("notes", list), ("other_quotes", list), ("looked_at", dict), ("keep_doing", str),
                        ("quiet_signal", str)):
        need(d.get(field), kind, field)
    if bad:
        return bad
    for i, c in enumerate(d.get("comments") or []):
        if need(c, dict, f"comments[{i}]", False):
            need(c.get("text"), str, f"comments[{i}].text", False)
    quotes = [("other_quotes", q) for q in d.get("other_quotes") or []]
    for where, entries, allowed in (
            ("themes", d.get("themes"), ("id", "name", "definition", "mood", "count", "percent", "next_step", "saved", "quotes")),
            ("urgent", d.get("urgent"), ("comment", "why", "quote", "move"))):
        for i, entry in enumerate(entries or []):
            if isinstance(entry, dict):
                bad += [f"E1 {k!r} is not a field of {where}[{i}]" for k in entry if k not in allowed and not str(k).startswith("x_")]
    for i, t in enumerate(d.get("themes") or []):
        if need(t, dict, f"themes[{i}]", False):
            for field, kind in (("name", str), ("definition", str), ("count", int), ("percent", int), ("mood", str),
                                ("next_step", str), ("saved", bool), ("quotes", list)):
                if need(t.get(field), kind, f"themes[{i}].{field}") and field == "quotes":
                    quotes += [(f"themes[{i}].quotes", q) for q in t["quotes"]]
    for where, q in quotes:
        if need(q, dict, where, False):
            need(q.get("text"), str, where + ".text", False)
            need(q.get("comment"), str, where + ".comment", False)
            bad += [f"E1 {k!r} is not a field of {where}" for k in q if k not in ("comment", "text") and not str(k).startswith("x_")]
    for cid, entry in (d.get("coding") or {}).items():
        if isinstance(entry, dict):
            bad += [f"E1 {k!r} is not a field of coding {cid}" for k in entry if k not in ("theme", "also") and not str(k).startswith("x_")]
            need(entry.get("theme"), str, f"coding {cid} theme", False)
            if need(entry.get("also"), list, f"coding {cid} also"):
                for a in entry["also"]:
                    need(a, str, f"coding {cid} also", False)
        else:
            need(entry, str, f"coding {cid}", False)
    need((d.get("headline") or {}).get("top_theme"), str, "headline.top_theme")
    bad += [f"E1 {k!r} is not a field of headline" for k in d.get("headline") or {}
            if k not in ("total", "top_theme", "top_count", "urgent") and not str(k).startswith("x_")]
    for i, u in enumerate(d.get("urgent") or []):
        if need(u, dict, f"urgent[{i}]", False):
            need(u.get("quote"), str, f"urgent[{i}].quote")
            need(u.get("comment"), str, f"urgent[{i}].comment", False)
    for field in ("total", "top_count", "urgent"):
        need((d.get("headline") or {}).get(field), int, f"headline.{field}")
    return bad


def check(d):
    errors, warnings = [], []
    E = lambda code, msg: errors.append(f"{code} {msg}")
    W = lambda code, msg: warnings.append(f"{code} {msg}")

    for k in d.get(DUPLICATES, []):
        E("E12", f"the key {k!r} is repeated inside one object; the JSON reader keeps only the last")
    if d.get("format") != FORMAT:
        E("E1", f"format is {d.get('format')!r}, not {FORMAT!r}")
    errors += shape(d)
    if errors:
        return {"ok": False, "errors": errors, "warnings": warnings, "tally": {}}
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

    names, seen_names = {}, {}
    for t in themes:
        tid = str(t.get("id", "")).strip()
        plain = norm(t.get("name", "")).lower().strip(" .")
        if not plain:
            E("E11", f"{tid or 'a theme'} has no name")
        if plain in ("other", "others", "act today"):
            E("E11", f"a theme is called {t.get('name')!r}: use {OTHER} or {URGENT} in the coding instead")
        elif re.fullmatch(r"(?:general|misc\w*|various|mixed|everything else|complaints?|praise|requests?)(?: (?:comments?|feedback|things|points))?", plain):
            W("W19", f"a theme is called {t.get('name')!r}, which says what kind of comment it is, not what people are saying")
        if plain and plain in seen_names:
            E("E11", f"two themes are called {t.get('name')!r}: their counts are split")
        seen_names[plain] = True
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
        if n == 1 and not t.get("saved"):
            W("W6", f"{tid} {t.get('name')!r} has one comment: a theme needs two; use {URGENT} or {OTHER}")
        if n == 0 and not t.get("saved"):
            W("W4", f"{tid} {t.get('name')!r} has no comments coded to it as their main theme")
        if "count" in t and t["count"] != n:
            E("E5", f"{tid} {t.get('name')!r} says {t['count']} comments; the coding gives {n}")
        if "percent" in t and total and t["percent"] != pct(n, total):
            E("E5", f"{tid} {t.get('name')!r} says {t['percent']}%; the coding gives {pct(n, total)}%")
        if t.get("mood") and t["mood"].strip().lower() not in MOODS:
            W("W9", f"{tid} mood is {t['mood']!r}, not one of {', '.join(MOODS)}")
        quotes = t.get("quotes") or []
        if n and not quotes:
            E("E6", f"{tid} {t.get('name')!r} has no quote")
        if len(str(t.get("next_step", "")).split()) > 8:
            W("W5", f"{tid} next step has more than eight words: {t['next_step']!r}")
        if len(quotes) > 3 or len({(q.get("comment"), norm(q.get("text", ""))) for q in quotes}) < len(quotes):
            W("W5", f"{tid} has more than three quotes, or the same quote twice")
        for q in quotes:
            cid, words = q.get("comment"), q.get("text", "")
            if cid not in text:
                E("E7", f"{tid} quotes {cid}, which is not a comment")
            elif not quote_in(words, text[cid]) or not re.search(r"\w\w", words):
                E("E7", f"{tid} quote is not word for word in {cid}: {words!r}")
            elif main.get(cid) != tid and tid not in also.get(cid, set()):
                E("E8", f"{tid} quotes {cid}, but {cid} is coded to {main.get(cid)}")
            elif cut_warning(words, text[cid]):
                W("W8", f"{tid} quote {cut_warning(words, text[cid])} in {cid}: {words!r}")

    urgent = d.get("urgent") or []
    flagged = set()
    for u in urgent:
        cid = u.get("comment")
        if cid not in text:
            E("E9", f"urgent entry names {cid}, which is not a comment")
            continue
        if cid in flagged:
            E("E9", f"{cid} is in the urgent list twice")
        flagged.add(cid)
        if not str(u.get("move") or "").strip():
            W("W13", f"the urgent entry for {cid} suggests no move")
        elif len(str(u["move"]).split()) > 20:
            W("W5", f"the move for {cid} has {len(str(u['move']).split())} words; the limit is 20")
        if not re.search(r"\w\w", str(u.get("why") or "")):
            E("E9", f"the urgent entry for {cid} does not say why")
        if any(t.get("id") == main.get(cid) and str(t.get("mood") or "").strip().lower() == "happy" for t in themes):
            W("W16", f"{cid} is urgent but counted under a happy theme: code it {URGENT}")
        if main.get(cid) == OTHER:
            E("E9", f"{cid} is urgent but coded {OTHER}: code it {URGENT}, or to the theme it fits")
        if u.get("quote") and not quote_in(u["quote"], text[cid]):
            E("E9", f"urgent quote is not word for word in {cid}: {u['quote']!r}")
        elif u.get("quote") and cut_warning(u["quote"], text[cid]):
            W("W8", f"urgent quote {cut_warning(u['quote'], text[cid])} in {cid}: {u['quote']!r}")

    for q in d.get("other_quotes") or []:
        if q.get("comment") not in text:
            E("E7", f"other_quotes quotes {q.get('comment')}, which is not a comment")
        elif not quote_in(q["text"], text[q["comment"]]):
            E("E7", f"other_quotes is not word for word in {q['comment']}: {q['text']!r}")
        elif main.get(q["comment"]) != OTHER:
            E("E8", f"other_quotes quotes {q['comment']}, but it is coded to {main.get(q['comment'])}")
    known = [norm(n).lower() for n in names.values()]
    for where, line in lines_of_text(d):
        for cid in sorted(set(re.findall(r"\bC\d+\b", line)) - set(text)):
            W("W15", f"{where} names {cid}, which is not a comment here")
        for words, cid in numbered_quotes(line):
            wrong = cid in text and wrong_part(words, text[cid], prose=True)
            if wrong:
                E("E7", f"{where} quote is not word for word in {cid}: {wrong!r}")
            elif cid in text and cut_warning(words, text[cid]):
                W("W8", f"{where} quote {cut_warning(words, text[cid])} in {cid}: {words!r}")
        for words, cid in italic_quotes(line):
            if cid in text and not quote_in(words, text[cid]):
                W("W10", f"{where} has words in italics beside {cid} that are not in it: {words!r}")
        for words in loose_quotes(line, text.values(), at_least=2 if where.endswith(" why") else 3):
            said = re.sub(r"\s*\([^)]*\)", "", norm(words).lower()).strip(" .,;:!?")
            if any(said in k for k in known) or any(said in k for k in OWN_WORDS):
                continue  # a theme's own name, or the tool's words
            W("W10", f"{where} has words in quotation marks that are in no comment: {words!r}")
    for cid in d.get("looked_at") or {}:
        if cid not in text:
            E("E4", f"looked_at names {cid}, which is not a comment")
    if total >= 20 and not 4 <= len(themes) <= 10 and not any(t.get("saved") for t in themes):
        W("W19", f"there are {len(themes)} themes; 4 to 8 is the rule when no list is saved")
    if len(d.get("notes") or []) > 4:
        W("W5", f"there are {len(d['notes'])} notes; the limit is four")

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
        if cid in flagged or len(str((d.get("looked_at") or {}).get(cid) or "").split()) > 1:
            continue
        hits = urgent_hits(body)
        if hits:
            what = ", ".join(f"{cat} ('{w}')" for cat, w in hits)
            W("W1", f"{cid} is not in the urgent list but mentions {what}. Look before you send the digest")
    if total and tally.get(OTHER, 0) > 2 and tally[OTHER] * 8 > total:
        W("W2", f"{tally[OTHER]} of {total} comments are {OTHER}, more than one in eight: look again for a theme among them")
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


def same_comments(mine, collected):
    """E13 for every comment the digest dropped, added or reworded since it was collected."""
    a = {str(c.get("id")): norm(c.get("text", "")) for c in mine}
    b = {str(c.get("id")): norm(c.get("text", "")) for c in collected}
    return ([f"E13 {i} was collected but is not in the digest" for i in b if i not in a]
            + [f"E13 {i} is in the digest but was not collected" for i in a if i not in b]
            + [f"E13 {i} was reworded: {a[i]!r} was collected as {b[i]!r}" for i in a if i in b and a[i] != b[i]])


def main(argv):
    args, opts = options(argv, ("--strict", "--json"), ("--comments",), __doc__)
    if len(args) != 1:
        print(__doc__, file=sys.stderr)
        return 2
    d = load(args[0])
    report = check(d)
    if "--comments" in opts and "total" in report:
        report["errors"] += same_comments(d["comments"], load(opts["--comments"]).get("comments") or [])
        report["ok"] = not report["errors"]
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
        for cid, why in (d.get("looked_at") or {}).items() if report.get("total") else ():
            print(f"LOOKED {cid} was judged not urgent: {why}")
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
