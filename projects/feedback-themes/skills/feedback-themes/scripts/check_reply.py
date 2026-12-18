"""check_reply.py COMMENTS REPLY.md [--lines] [--skip N] [--saved] [--looked-at C6,C20] [--strict]
               [--block LAST.md] [--json] [--save DIGEST.json]

Checks a digest a chatbot wrote in Markdown (the Level 1 or Level 2 reply) against the comments it
was given, with the same rules as check_digest.py. Use it to check a chat reply before you rely on it.

COMMENTS is a JSON file from number_comments.py, or a text file numbered the same way: split on
blank lines, or on every line with --lines; --skip N drops N heading lines first. The numbering must
match the reply's: C1 is the first comment. REPLY.md may be "-" to read standard input.

It rebuilds the digest in the feedback-themes/1 format from the bold headline, the Act today table,
the themes table, the "Every comment, sorted" lines and the tally, and runs check_digest.py's checks on
it. It also checks:
  E5  the number written on a sorted line, the "of N" in a row, and the Other row with its share, against the comments listed; a count it
      cannot read ("14 comments, 31%" for "14 (31%)") is an error
  E7  every quote with a comment number, anywhere in the reply; and in the themes table's "In their
      words", every quote it cannot read or that has no number and is in no comment
  E9  every Act today row names a comment and quotes it
  E10 there is one headline, with the right totals, share and tie; the tally's numbers are those of the
      lines above it, and add up
  E10 (also) a "just ahead of" in the headline that does not match the themes one or two comments behind
  E14 the "Last time" line of a saved theme list in the reply has this digest's counts, total and urgent total.
      Next week's comparison rests on that line alone, so a list without one fails. Each theme in the list
      is in the digest
  E15 with --block, the saved list as it was before this reply: every line the person keeps (the source, each
      theme, "Urgent for us", "Replies") is in the new one word for word, each saved theme is in the digest, and any
      other theme is marked "(new)". Leave --block out when they asked for a change to the list
  E16 with --block, a "Since last time" table: last time's counts, this digest's, the labels, and no theme left
      out. When the comparison was a second message, put the two messages in one file
Warnings of its own (errors with --strict):
  W7  a part is missing: Act today, Keep doing, Worth watching or Notes
  W13 a theme's row has no next step
  W11 a longer bar on a smaller theme, or one far out of proportion
  W17 one biggest theme is named while another is level, or one or two comments behind, and the headline does
      not say so
  W20 words outside the quotation marks in Act today's "Their words"
  W18 a saved list that marks a theme "(new)", or leaves out the number of comments or of urgent ones
  W21 a saved list whose "Watching" line holds one of its own themes: a theme's count already tracks it, so
      the line is for small signs that have no theme. It matches words, so a theme in other words passes
  W12 a "Since last time" table that could not be checked, because --block was not given or has no counts
  W14 out of order: a smaller theme above a larger one, Other not last, or the parts not in their order

Elsewhere, words in double quotation marks with no number, three words or more and in no comment, are a
warning (W10). Words in single marks or italics with no number are not read at all.

--saved says the themes came from a saved list: every theme not marked "new" may have one comment or
none this time (no W4 or W6). --looked-at names comments a person has read and judged not urgent (no
W1). --save writes the rebuilt digest, whole, so render_digest.py can write the reply again. A reply
with errors is not saved.

Exit 0 when the reply passes, 1 when it has errors, 2 when it cannot be read.
"""
import json
import re
import sys

from check_digest import check
from fb_common import (FORMAT, OTHER, URGENT, cannot_read, close_behind, cut_warning, label, load, loose_quotes, moved, norm, numbered_quotes, options, pct,
                       quote_in, read_text, wrong_part)
from number_comments import from_text, number

ROW = re.compile(r"^\s*\|(.+?)(?<!\\)\|?\s*$")
PARTS = ("Act today", "Keep doing", "Worth watching", "Notes")
# What may stand before a title: "## ", "## 2. ", "**", an emoji.
LEAD = r"[^\w\n|]*(?:\d+[.)]\s*)?[^\w\n|]*"


def cells(line):
    """The cells of a table row. A "\\|" is a bar inside a cell, not a new cell."""
    return [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", ROW.match(line).group(1))]


def section(reply, title):
    """The lines under a heading (any level, or a bold line) that starts with title, to the next heading."""
    m = re.search(r"^(?=\s*(?:#|\*\*|\d+[.)]\s*\*\*))" + LEAD + re.escape(title) + r".*$", reply, re.M | re.I)
    if not m:
        return []
    rest = reply[m.end():]
    end = re.search(r"^\s*(?:#+\s|(?:\d+[.)]\s*)?\*\*[^*\d][^*]*:?\*\*\s*$)", rest, re.M)
    return (rest[:end.start()] if end else rest).splitlines()


def part(reply, title):
    """The text of a one-line part, under its heading or after a bold label ("**Keep doing:** ...").
    None when the reply has no such part."""
    m = re.search(r"^" + LEAD + re.escape(title) + r"\b:?(?:\*\*)?:?[ \t]*(.*)$", reply, re.M | re.I)
    if not m:
        return None
    if m.group(1).strip(" *"):
        return m.group(1).strip()
    return "\n".join(l.strip() for l in section(reply, title) if l.strip() and not re.match(r"^-{3,}$", l.strip()))


def table(lines):
    rows = [cells(l) for l in lines if ROW.match(l)]
    return [r for r in rows[1:] if not all(set(c) <= set("-: ") for c in r)] if rows else []


def key(name, loose=False):
    """A theme name as matched between the table and the sorted lines: case, punctuation and marks such
    as "(new)" ignored. loose drops everything in round brackets."""
    marks = r"\([^)]*\)" if loose else r"\((?:[^)]*\b(?:new|saved|urgent)\b[^)]*)\)"
    name = re.sub(marks, "", re.sub(r"[*_`]", "", name))
    return re.sub(r"[\W_]+", " ", name.lower()).strip()


def find(ids, name):
    """The id of a theme named in the table, the sorted lines or the headline."""
    if key(name) in ids:
        return ids[key(name)]
    near = {i for k, i in ids.items() if k and k == key(name, loose=True)}
    return near.pop() if len(near) == 1 else None


def act_today_quotes(cell):
    """The quoted pieces of an Act today "Their words" cell, or the whole cell when it has no marks."""
    cell = cell.strip(" *_")
    whole = re.match(r"^[\"“'‘](.+)[\"”'’]$", cell)
    pieces = re.findall(r"[\"“]([^\"“”]+)[\"”]", cell)
    if not pieces:
        pieces = [m for m in re.findall(r"(?<!\w)['‘](.+?)['’](?!\w)", cell)]
    return (whole.group(1) if whole else cell), pieces


WORDS = {w: str(i) for i, w in enumerate("one two three four five six seven eight nine ten".split(), 1)}


def digits(text):
    """"four others" as "4 others"."""
    return re.sub(r"^(\w+)(?= others?$)", lambda m: WORDS.get(m.group(1).lower(), m.group(1)), text)


def parse(reply):
    d = {"themes": [], "coding": {}, "urgent": [], "headline": {}, "_problems": [], "_warnings": []}
    wrong = d["_problems"].append
    h = re.search(r"\*\*(\d+) comments read\. (None|\d+) needs? action today\. The biggest theme: (.+?) "
                  r"\((\d+) of (\d+)(?: each)?, (\d+)\s*%(?: each)?\)(?:,? tied with (.+?))?(?:, just ahead of (.+?))?\.?\*\*", reply)
    top_name = tied = ahead = None
    if h:
        d["headline"] = {"total": int(h.group(1)), "urgent": 0 if h.group(2) == "None" else int(h.group(2)),
                         "top_count": int(h.group(4))}
        d["_headline"] = (int(h.group(5)), int(h.group(6)))
        top_name, *rest = re.split(r",? tied with ", h.group(3).strip())
        rest = rest[0] if rest else h.group(7)  # "X, tied with Y (3 of 17, 18%)" or "X (3 of 17, 18%), tied with Y"
        tied = digits(rest) if rest else None
        ahead = digits(h.group(8)) if h.group(8) else None
    else:
        wrong("E10 no bold headline in the form '**N comments read. U need action today. "
              "The biggest theme: X (n of N, p%).**'")

    if len(re.findall(r"\*\*\d+ comments read\b", reply)) > 1:
        wrong("E10 there are two headlines")

    ids, found, sizes = {}, False, []
    for l in section(reply, "Every comment"):
        m = re.match(r"^\s*(?:[-*•]\s+|\d+[.)]\s+)?(?:\*\*)?(\S.*?)\s*\((\d+)\):?(?:\*\*)?\s*[:–—-]?\s*(.*)$", l)
        if not m or (m.group(3) and not re.match(r"^(?:C\d+|none|no comments|\(none)", m.group(3).strip(" *"), re.I)):
            continue
        found = True
        name = m.group(1).strip().rstrip(":").strip()
        reserved = {"other": OTHER, "act today": URGENT, "act today only": URGENT}.get(key(name))
        if not reserved and key(name) in ids:
            wrong(f"E11 two sorted lines are for {name!r}")
        tid = reserved or ids.setdefault(key(name), f"T{len(ids) + 1}")
        listed = re.findall(r"C\d+", m.group(3))
        if int(m.group(2)) != len(listed):
            wrong(f"E5 the sorted line for {name!r} says ({m.group(2)}) but lists {len(listed)} comments")
        sizes.append(int(m.group(2)))
        for cid in listed:
            if cid in d["coding"]:
                wrong(f"E3 {cid} is listed under two themes in 'Every comment, sorted'")
            d["coding"][cid] = {"theme": tid}
    d["_sorted"] = dict(ids)
    if not found:
        raise LookupError("no 'Every comment, sorted' lines found, in the form '<Theme> (n): C1, C4'")
    tally = re.search(r"((?:\d+\s*\+\s*)+\d+)\s*=\s*(\d+)", "\n".join(section(reply, "Every comment")).replace("*", ""))
    if tally:
        parts = [int(x) for x in re.findall(r"\d+", tally.group(1))]
        d["_tally"] = (sum(parts), int(tally.group(2)))
        if sorted(p for p in parts if p) != sorted(s for s in sizes if s):
            wrong(f"E10 the tally line adds {' + '.join(map(str, parts))}, but the lines above it are "
                  f"{' + '.join(map(str, sizes))}")
        if sum(parts) != int(tally.group(2)):
            wrong(f"E10 the tally line adds up to {sum(parts)} but says {tally.group(2)}")
    else:
        wrong("E10 no tally line ('a + b + ... = N') under 'Every comment, sorted'")

    rows = table(section(reply, "What people are saying"))
    if not rows:
        raise LookupError("no themes table under 'What people are saying'")
    bars = []
    for r in rows:
        name = re.sub(r"\*", "", r[0]).strip()
        other = key(name) == "other"
        how, words = r[1] if len(r) > 1 else "", r[3] if len(r) > 3 else ""
        cnt = re.search(r"(\d+)(?:\s+of\s+(\d+))?\s*\((\d+)\s*%\)", how)
        if cnt and cnt.group(2) and int(cnt.group(2)) != len(d["coding"]):
            wrong(f"E5 the row for {name!r} says 'of {cnt.group(2)}'; {len(d['coding'])} comments are sorted")
        quotes = [{"comment": c, "text": q} for q, c in numbered_quotes(words)]
        if not cnt:
            wrong(f"E5 the count for {name!r} cannot be read: {how!r}. Write it as 12 (30%)")
        elif "█" in how:
            bars.append((int(cnt.group(1)), how.count("█"), name))
        d["_loose"] = d.get("_loose", []) + [(name, words)]
        if cnt:
            d.setdefault("_order", []).append((other, int(cnt.group(1)), name))
        # A row may mention a comment outside a quote: `"falling apart" (C14, on picture books)`.
        unread = len(set(re.findall(r"C\d+", words)) - {q["comment"] for q in quotes})
        if unread:
            wrong(f"E7 the row for {name!r} names {unread} comment{'s' if unread > 1 else ''} with no quote this can "
                  "read. Write each quote as \"words\" (C4)")
        if other:
            if quotes:
                d["other_quotes"] = quotes
            if len(r) > 4 and r[4]:
                d["other_next_step"] = r[4]
            listed = sum(e["theme"] == OTHER for e in d["coding"].values())
            if cnt and int(cnt.group(1)) != listed:
                wrong(f"E5 the Other row says {cnt.group(1)} comments; the sorted lines give {listed}")
            elif cnt and int(cnt.group(3)) != pct(listed, len(d["coding"])):
                wrong(f"E5 the Other row says {cnt.group(3)}%; {listed} of {len(d['coding'])} is {pct(listed, len(d['coding']))}%")
            continue
        if key(name).startswith("act today"):
            wrong(f"E5 {name!r} is a row in the themes table: an urgent comment that fits no theme is shown once, "
                  "in Act today")
            continue
        tid = find(ids, name) or ids.setdefault(key(name), f"T{len(ids) + 1}")
        t = {"id": tid, "name": name, "quotes": quotes}
        if cnt:
            t["count"], t["percent"] = int(cnt.group(1)), int(cnt.group(3))
        if len(r) > 2:
            t["mood"] = r[2].lower()
        if len(r) > 4:
            t["next_step"] = r[4]
        if len(r) < 5 or not re.search(r"\w", r[4]):
            d["_warnings"].append(f"W13 the row for {name!r} has no next step")
        d["themes"].append(t)
    for n, size, name in bars:
        longer = next((b for b in bars if b[0] > n and b[1] < size), None)
        if longer:
            d["_warnings"].append(f"W11 the bar for {name!r} ({n}) is longer than the bar for {longer[2]!r} ({longer[0]})")
        most, long = max(b[0] for b in bars), max(b[1] for b in bars)
        if not longer and most and abs(size - long * n / most) > 1 + long / 8:
            d["_warnings"].append(f"W11 the bar for {name!r} has {size} blocks; {n} beside {most} at {long} is about {round(long * n / most)}")
    order = d.pop("_order", [])
    for (o1, n1, _), (o2, n2, b) in zip(order, order[1:]):
        if o1 or (not o2 and n2 > n1):
            d["_warnings"].append(f"W14 the themes table is out of order at {b!r}: largest first, Other last")
            break
    places = [m.start() for m in (re.search(r"^" + LEAD + re.escape(t), reply, re.M | re.I) for t in
              ("Act today", "What people are saying", "Keep doing", "Worth watching", "Every comment", "Notes")) if m]
    if places != sorted(places):
        d["_warnings"].append("W14 the parts of the reply are not in their order")
    if top_name is not None:
        d["headline"]["top_theme"] = find(ids, top_name) or top_name
    if tied:
        counts = {t["id"]: t.get("count") for t in d["themes"]}
        level = [i for i, n in counts.items() if n == d["headline"]["top_count"]]
        listed = named(d, tied)
        others = re.match(r"^(\d+) others?$", tied)
        if (others and int(others.group(1)) != len(level) - 1) or (
                not others and (not listed or not listed <= set(level) or len(listed) != len(level) - 1)):
            wrong(f"E10 the headline says 'tied with {tied}', but {len(level)} theme{'s have' if len(level) != 1 else ' has'} "
                  f"{d['headline']['top_count']} comments")

    elif h:
        level = [t["name"] for t in d["themes"] if t.get("count") == d["headline"]["top_count"]]
        if len(level) > 1:
            d["_warnings"].append(f"W17 the headline names one biggest theme, but {len(level)} are level at {d['headline']['top_count']}: "
                                  "say 'tied with ...'")
    if h:
        check_close(d, ids, ahead, wrong)

    act = section(reply, "Act today")
    rows = table(act)
    if not rows and d["headline"].get("urgent"):
        wrong("E9 the Act today part is not a table this can read (Comment, Their words, Why today, Suggested move)")
    d["_act_quotes"] = []
    for r in rows:
        cids = re.findall(r"C\d+", r[0])
        for cid in cids:
            d["urgent"].append({"comment": cid, "why": r[2] if len(r) > 2 else "", "move": r[3] if len(r) > 3 else ""})
        if cids:
            d["_act_quotes"].append((cids, r[1] if len(r) > 1 else ""))
            outside = re.sub(r"[\"\u201c][^\"\u201c\u201d]*[\"\u201d]|\(?C\d+\)?", " ", r[1] if len(r) > 1 else "")
            if outside != r[1] and len(re.findall(r"[^\W\d_]{2,}", re.sub(r"<br\s*/?>", " ", outside))) > 2:
                d["_warnings"].append(f"W20 the Act today row for {cids[0]} has words outside the quotation marks under "
                                      f"'Their words': {' '.join(outside.split())!r}")
        elif any(re.search(r"\w{2}", c) for c in r):
            wrong(f"E9 an Act today row names no comment: {' | '.join(r)[:80]!r}")
    d["_missing"] = [p for p in PARTS if part(reply, p) is None]
    for field, title in (("keep_doing", "Keep doing"), ("quiet_signal", "Worth watching")):
        if part(reply, title):
            d[field] = part(reply, title)
    notes = [re.sub(r"^[-*]\s+", "", l) for l in (part(reply, "Notes") or "").splitlines()]
    notes = [n for n in notes if n and not n.startswith("Want to see what changes next time")]
    if re.search(r"^\s*[-*]\s", part(reply, "Notes") or "", re.M):  # only the bullets: a closing line is not a note
        notes = [re.sub(r"^[-*]\s+", "", l) for l in part(reply, "Notes").splitlines() if re.match(r"^[-*]\s", l)]
    if notes:
        d["notes"] = notes
    if rows and re.search(r"^\W*None found\b", "\n".join(act), re.M | re.I):
        wrong("E9 Act today says 'None found' above a table of urgent comments")
    saved = saved_block(reply)
    block = LAST.search(saved)
    if saved and not block:
        wrong("E14 the saved list has no 'Last time (..., N comments, U urgent in all): <Theme> <n>; ...' line: next week "
              "cannot be compared")
    if block:
        check_block(d, ids, block.group(1), block.group(2).replace("*", ""), wrong)
        for name in block_themes(saved):
            if find(ids, name) is None:
                wrong(f"E14 the saved list has a theme {name!r} that is not in this digest's sorted lines")
        if re.search(r"\(new\)", saved, re.I):
            d["_warnings"].append("W18 the saved list marks a theme '(new)': next week it is not new")
        for sign, theme in watching_themes(saved):
            d["_warnings"].append(f"W21 the saved list's 'Watching' line has {sign!r}, which is the theme {theme!r}: its "
                                  "count already tracks it. Watch a sign that has no theme of its own")
    if re.search(r"^\s*(?:#+\s*|\*\*)" + r"Since last", reply, re.M | re.I):
        d["_since"] = table(section(reply, "Since last"))
    return d


def named(d, text):
    """The themes whose names are in a line such as "X (7) and Y (7)". Longest first, so "Late" is not found in "Late pick-ups"."""
    left, out = " " + key(re.sub(r"\(\d+\)", " ", text)) + " ", set()
    for t in sorted(d["themes"], key=lambda t: -len(key(t["name"]))):
        for k in (key(t["name"]), key(t["name"], loose=True)):
            if k and f" {k} " in left:
                left = left.replace(f" {k} ", " | ", 1)
                out.add(t["id"])
                break
    return out if not set(left.split()) - {"|", "and"} else set()


def check_close(d, ids, ahead, wrong):
    """The headline's "just ahead of" against the themes: a lead of one or two comments is not a ranking."""
    counts = {t["id"]: t.get("count", 0) for t in d["themes"]}
    near = close_behind(counts)
    names = {t["id"]: t["name"] for t in d["themes"]}
    if ahead is None:
        if near:
            d["_warnings"].append("W17 the headline names one biggest theme, but "
                                  + (f"{names[near[0]]!r} is" if len(near) == 1 else f"{len(near)} others are")
                                  + " one or two comments behind: add 'just ahead of ...'")
        return
    several = re.match(r"^(\d+) others?$", ahead)
    if several:
        good = int(several.group(1)) == len(near)
    else:
        said = [int(n) for n in re.findall(r"\((\d+)\)", ahead)]
        good = named(d, ahead) == set(near) and (not said or sorted(said) == sorted(counts[t] for t in near))
    if not good:
        wrong(f"E10 the headline says 'just ahead of {ahead}', but the themes one or two comments behind are: "
              + (", ".join(f"{names[t]} ({counts[t]})" for t in near) or "none"))


def own_lines(block):
    """A saved list's lines that belong to the person: not its title, its "Last time" or "Watching" line or its fences.
    Theme numbers and a "(new)" mark may change."""
    out = []
    for l in block.splitlines():
        l = re.sub(r"\s*\(new\)", "", re.sub(r"^\d+[.)]\s*", "", norm(l).strip("`")), flags=re.I).strip()
        if l and not re.match(r"^(?:My feedback themes|Last time|Watching:|Example:)", l.strip("* ")):
            out.append(l)
    return out


def saved_block(text):
    """The saved theme list in a reply or a file, from its title to its "Last time" line or a closing fence."""
    m = re.search(r"^\W*My feedback themes \(saved.*?(?=^\s*```|\Z)", text, re.M | re.S)
    return m.group(0) if m else ""


LAST = re.compile(r"^[ \t*_>-]*Last time[*_]*\s*\(([^)]*)\)[*_]*:[*_]*(.*)$", re.M)


def block_themes(block):
    """The theme names of a saved list: "1. <Theme>: <what belongs in it>"."""
    return [m.group(1).replace("*", "").strip() for m in re.finditer(r"^\s*\d+[.)]\s*(.+?)\s*[*_]*:(?:\s|\*|$)", block, re.M)]


SMALL = set("a an and are as at by for from in is it its of on or our the their they to too was were with not no "
            "when who what about after before over under get got any all one two this that last week weeks time "
            "comment comments said says".split())


def stems(text):
    """The words that carry the meaning, with a plain plural "s" dropped and hyphens joined: "late pick-ups" is
    {late, pickup}. It reads words, not meaning: a theme in other words ("dogs kept waiting") passes."""
    return {w[:-1] if len(w) > 3 and w.endswith("s") and not w.endswith("ss") else w
            for w in re.findall(r"[a-z]+", re.sub(r"(?<=[a-z])-(?=[a-z])", "", text.lower())) if w not in SMALL and len(w) > 1}


def watching_themes(block):
    """The small signs on a saved list's "Watching" line that are already one of its themes: two meaning words in
    common, or every meaning word of the sign in the theme's name. The urgent ones are left out: an urgent comment
    may sit in a theme and still be watched."""
    m = re.search(r"^[ \t*_>-]*Watching[*_]*:(.*)$", block, re.M)
    if not m:
        return []
    found = []
    for sign in re.split(r";", m.group(1)):
        sign = re.sub(r"\(.*?\)", "", sign).strip(" .*_")
        if not sign or re.match(r"^(?:urgent\b|none\b|nothing\b)", sign, re.I):
            continue
        words = stems(re.split(r",", sign)[0])
        for name in block_themes(block):
            common = words & stems(name)
            if words and (len(common) >= 2 or common == words):
                found.append((sign, name))
                break
    return found


def check_against_last(d, before, wrong):
    """With --block: the themes used are the saved ones or marked new, and a "Since last time" table has last
    time's counts, this digest's, and the right labels."""
    old = {key(n): n for n in block_themes(before)}
    now = {key(t["name"]): t for t in d["themes"]}
    sorted_names = d.get("_sorted", {})
    for k, n in old.items():
        if k not in now and k not in sorted_names:
            wrong(f"E15 the saved theme {n!r} is missing: a quiet one stays in the sorted list, at 0")
    for k, t in now.items():
        if k not in old and not re.search(r"\bnew\b", t["name"], re.I):
            wrong(f"E15 the theme {t['name']!r} is not in the saved list and is not marked (new)")
    last = LAST.search(before)
    if not d.get("_since"):
        return
    if not last or not re.search(r"(\d+) comments", last.group(1)):
        d["_warnings"].append("W12 the 'Since last time' table was not checked: last time's list has no counts")
        return
    total = int(re.search(r"(\d+) comments", last.group(1)).group(1))
    was = {key(m.group(1)): int(m.group(2)) for p in re.split(r";|(?<=\d),", last.group(2).replace("*", ""))
           if (m := re.match(r"^\s*(.+?)\s+(\d+)\s*\.?$", p))}
    tally = {}
    for e in d["coding"].values():
        tally[e["theme"]] = tally.get(e["theme"], 0) + 1
    this = {**{k: tally.get(i, 0) for k, i in sorted_names.items()}, "other": tally.get(OTHER, 0), "act today": tally.get(URGENT, 0)}
    size, seen = len(d["coding"]), set()
    for r in d["_since"]:
        k = key(r[0], loose=True)
        if k not in this and k not in was:
            if k not in ("total", "all comments", "comments", "urgent in all"):
                wrong(f"E16 the 'Since last time' table has a theme {r[0]!r} that is in neither list")
            continue
        seen.add(k)
        a, b = was.get(k, 0), this.get(k, 0)
        said = [int(m.group(1)) for c in r[1:3] if (m := re.match(r"^\D*(\d+)\s*(?:of \d+\s*)?\(", c))]
        if len(said) == 2 and said != [a, b]:
            wrong(f"E16 'Since last time' gives {r[0]!r} {said[0]} then {said[1]}; the lists give {a} then {b}")
        elif len(said) < 2:
            said = [int(m.group(1)) for c in r[1:3] if (m := re.match(r"^\D*(\d+)\s*%", c))]
            if said and said != [pct(a, total), pct(b, size)]:
                wrong(f"E16 'Since last time' gives {r[0]!r} {'% then '.join(map(str, said))}%; the lists give "
                      f"{pct(a, total)}% then {pct(b, size)}%")
            elif not said:
                d["_warnings"].append(f"W12 the 'Since last time' row for {r[0]!r} was not checked: write it as 4 (25%)")
                continue
        label_ = (moved if k in ("other", "act today") else label)(a, total, b, size)
        words = re.findall(r"\b(new|rising|falling|gone|steady)\b", " ".join(r[3:]).lower())
        if words and words[0] != label_:
            wrong(f"E16 'Since last time' calls {r[0]!r} {words[0]}; {a} of {total} then {b} of {size} is {label_}")
    for k in sorted({k for k, n in {**was, **this}.items() if was.get(k) or this.get(k)} - seen):
        wrong(f"E16 the 'Since last time' table leaves out {k!r}")


def check_block(d, ids, about, counts, wrong):
    """The saved list's "Last time" line against the sorted lines of the same reply."""
    tally = {}
    for e in d["coding"].values():
        tally[e["theme"]] = tally.get(e["theme"], 0) + 1
    said = {}
    for piece in re.split(r";|(?<=\d),", counts):
        m = re.match(r"^\s*(.+?)\s+(\d+)\s*\.?$", piece)
        if m:
            tid = {"other": OTHER, "act today": URGENT}.get(key(m.group(1))) or find(ids, m.group(1))
            if tid is None and int(m.group(2)):
                wrong(f"E14 the saved list's 'Last time' line counts {m.group(1)!r}, which is not a theme here")
            elif tid:
                said[tid] = int(m.group(2))
    for tid in sorted(set(said) | set(tally)):
        if said.get(tid, 0) != tally.get(tid, 0):
            name = {OTHER: "Other", URGENT: "Act today"}.get(tid) or next((t["name"] for t in d["themes"] if t["id"] == tid), tid)
            wrong(f"E14 the saved list's 'Last time' line gives {name!r} {said.get(tid, 'no count')}; this digest has {tally.get(tid, 0)}")
    total = re.search(r"(\d+) comments", about)
    if total and int(total.group(1)) != len(d["coding"]):
        wrong(f"E14 the saved list says {total.group(1)} comments; this digest has {len(d['coding'])}")
    urgent = re.search(r"(\d+|none|no) urgent", about, re.I)
    if not total or not urgent:
        d["_warnings"].append("W18 the saved list's 'Last time' line does not say how many comments, or how many urgent in all")
    if urgent and (int(urgent.group(1)) if urgent.group(1).isdigit() else 0) != len(d["urgent"]):
        wrong(f"E14 the saved list says {urgent.group(1)} urgent in all; this digest has {len(d['urgent'])}")


def check_act_today(d, text):
    """Each Act today row quotes its comment, word for word. Sets the quote on the urgent entries."""
    problems, checked = [], 0
    for cids, cell in d["_act_quotes"]:
        bodies = {c: text[c] for c in cids if c in text}
        if not bodies:
            continue  # a comment that does not exist: check() reports it
        whole, pieces = act_today_quotes(cell)
        for cid, body in bodies.items():
            joined = " ... ".join(pieces)
            good = next((q for q in (whole, joined) if q and quote_in(q, body)), None)
            if good is None and pieces and all(quote_in(p, body) for p in pieces):
                good = pieces[0]
            if good:
                checked += 1
                for u in d["urgent"]:
                    if u["comment"] == cid:
                        u["quote"] = good
                continue
            bad = [p for p in pieces if not quote_in(p, body)]
            problems.append(f"E9 the Act today quote is not word for word in {cid}: {(bad or [whole])[0]!r}")
    return problems, checked


def load_comments(path, lines=False, skip=0):
    if path.lower().endswith(".json"):
        comments = load(path).get("comments")
        if not comments:
            cannot_read(path, "no comments in it: make it with number_comments.py")
        return comments
    raw = read_text(path).splitlines()[skip:]
    return number(from_text("\n".join(raw), lines))[0]


def main(argv):
    args, opts = options(argv, ("--lines", "--saved", "--strict", "--json"), ("--skip", "--save", "--looked-at", "--block"), __doc__)
    if len(args) != 2:
        print(__doc__, file=sys.stderr)
        return 2
    if not str(opts.get("--skip", 0)).isdigit():
        cannot_read("--skip", "give a number of lines")
    comments = load_comments(args[0], "--lines" in opts, int(opts.get("--skip", 0)))
    reply = re.sub("[\u00a0\u2007\u202f]", " ", read_text(args[1]))
    try:
        d = parse(reply)
    except LookupError as e:
        print(f"CANNOT READ: {e}")
        return 2
    if "--block" in opts:
        before, now = saved_block(read_text(opts["--block"])), saved_block(reply)
        if not before:
            cannot_read(opts["--block"], "no saved list in it: it starts 'My feedback themes (saved ...)'")
        kept = own_lines(now)
        check_against_last(d, before, d["_problems"].append)
        d["_problems"] += ([f"E15 the saved list lost or changed a line the person keeps: {l!r}" for l in own_lines(before)
                            if l not in kept] if now else ["E15 the reply does not give the saved list again"])
    elif d.get("_since"):
        d["_warnings"].append("W12 the 'Since last time' table was not checked: give last time's saved list with --block")
    text = {c["id"]: c["text"] for c in comments}
    act_problems, checked = check_act_today(d, text)
    d.update({"format": FORMAT, "source": args[0], "comments": comments})
    if "--looked-at" in opts:
        d["looked_at"] = {c.strip(): "read by a person: not urgent" for c in opts["--looked-at"].split(",")}
    if "--saved" in opts:
        for t in d["themes"]:
            if not re.search(r"\bnew\b", t["name"], re.I):
                t["saved"] = True
    private = {k: d.pop(k) for k in list(d) if k.startswith("_")}
    report = check(d)
    errors, warnings = report["errors"], report["warnings"]
    errors += act_problems + private["_problems"]
    warnings += private["_warnings"] + [f"W7 the reply has no '{p}' part" for p in private["_missing"]]
    in_themes = {(q["comment"], q["text"]) for t in d["themes"] for q in t["quotes"]}
    for line in reply.splitlines():
        for q, cid in numbered_quotes(line):
            checked += 1
            if (cid, q) in in_themes:
                continue
            bad = cid in text and wrong_part(q, text[cid], prose=not ROW.match(line))
            said = any(m.endswith(f"in {cid}: {bad!r}") for m in errors)
            if cid not in text:
                errors.append(f"E7 the reply quotes {cid}, which is not a comment")
            elif bad and not said:
                errors.append(f"E7 quote is not word for word in {cid}: {bad!r}")
            elif cut_warning(q, text[cid]) and not any(repr(q) in w for w in warnings):
                warnings.append(f"W8 quote {cut_warning(q, text[cid])} in {cid}: {q!r}")
    for name, words in private.get("_loose", []):
        errors += [f"E7 the row for {name!r} quotes words that are in no comment: {q!r}"
                   for q in loose_quotes(words, text.values(), at_least=1)]
    for cid in sorted(set(re.findall(r"\bC\d+\b", reply)) - set(text)):
        if not any(cid in m for m in errors + warnings):
            warnings.append(f"W15 the reply names {cid}, which is not a comment here")
    if "_tally" in private and private["_tally"][1] != len(text):
        errors.append(f"E10 the tally line says {private['_tally'][1]}; there are {len(text)} comments")
    if "_headline" in private:
        said_total, said_pct = private["_headline"]
        n = d["headline"]["top_count"]
        if said_total != len(text):
            errors.append(f"E10 the headline says 'of {said_total}'; there are {len(text)} comments")
        if text and said_pct != pct(n, len(text)):
            errors.append(f"E10 the headline says {said_pct}%; {n} of {len(text)} is {pct(n, len(text))}%")
    if "--strict" in opts:
        errors += [f"(strict) {w}" for w in warnings]
    report["errors"] = errors = list(dict.fromkeys(errors))
    report["ok"] = not errors
    report["quotes_checked"] = checked
    if "--save" in opts and report["ok"]:
        with open(opts["--save"], "w", encoding="utf-8") as f:
            json.dump(d, f, indent=2, ensure_ascii=False)
    if "--json" in opts:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(f"{'OK' if report['ok'] else 'FAILED'}: {report.get('total', 0)} comments, {report.get('coded', 0)} coded, "
              f"{checked} quotes checked, {len(errors)} errors, {len(warnings)} warnings")
        for e in errors:
            print("ERROR  " + e)
        for w in warnings:
            print("WARN   " + w)
    if "--save" in opts and not report["ok"]:
        print(f"NOT SAVED: {opts['--save']} was not written, because the reply has errors", file=sys.stderr)
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
