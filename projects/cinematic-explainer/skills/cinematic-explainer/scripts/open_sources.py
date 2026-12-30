#!/usr/bin/env python3
"""Close a journey's open facts from the pages they cite, with a dated record. Python 3.9+, standard library only.

Three commands:

  worklist JOURNEY            Which pages to open and what to find on each: every open fact that cites
                              a `url` source, grouped by page, with the figures its quote must hold.
                              --prompt prints the same as instructions for a web-reading agent.
  fetch RECORD --pages DIR    For a run whose shell can reach the web: save each page in the record as
                              text in DIR, so `apply --pages DIR` can match every quote against the page.
  apply JOURNEY RECORD        Write the record's quotes into the journey. All or nothing: the journey is
                              written only if every rule below holds and check_journey.py still passes.

The record is what a person or an agent saw, page by page, on the day (see journey-format.md):

  { "opened_by": "who opened the pages", "method": "how", "pages": [
      { "source": "S25", "url": "https://science.nasa.gov/sun/facts/", "opened": "2026-12-29",
        "status": "opened", "title": "Sun: Facts - NASA Science",
        "sentences": ["Its diameter is about 865,000 miles (1.4 million kilometers)."],
        "facts": [ { "stop": "the-sun", "fact": 0, "result": "differs",
                     "note": "the page gives 1.4 million kilometers, the stop shows 1.39 million km" } ] } ] }

A fact's `result` is `quoted` (every figure now has a quote), `partly` (some figures quoted, the rest
kept open), `differs` (the page gives another figure) or `not-found`. `quoted` and `partly` carry
`replace`: the facts that take the open fact's place, each quoted or still marked [check].

Rules (O1 to O8), the same verdict every time:
  O1  every page names a known `url` source, once; an opened page has a date (YYYY-MM-DD, from 1990,
      not after today)
  O2  an opened page's address is http(s); if it is not the source's address, the source moves to it
      and the report says so, unless facts already quote the source at its old address
  O3  every entry names a stop and a fact that exist, that is open, and that cites this page's source
  O4  `quoted` replaces with quoted facts only; `partly` with at least one quoted and one open;
      `differs` and `not-found` replace nothing and say why in `note`
  O5  every quoted replacement cites this page, and its quote is one of the page's `sentences`, or a
      part of one that starts and ends on a word, never inside a figure. With --pages, it must also be
      found, the same way, in the page `fetch` saved from this address
  O6  a quoted fact's quote holds every figure in its `says`
  O7  no figure is lost: every figure the open fact stated, with the word after it, is stated again
      by a replacement
  O8  the journey still passes check_journey.py, and no figure that was traced becomes untraced

A `differs`, `not-found` or `partly` entry may carry `words`: the page's own sentence, one of its
`sentences`. The fact that stays open keeps it as `found`, so the page shows what the source says and
the day it was opened.

Limits: a part of a sentence may drop its meaning ("not 125 m" quoted as "125 m"); text a page hides
still counts as on the page; O8 counts traced figures, so one traced figure can be traded for another.
A person reads the record.

Exit 0: applied (or nothing to do); 1: a rule failed, nothing written; 2: unreadable input.
"""
from __future__ import annotations

import copy
import hashlib
import datetime as dt
import html.parser
import json
import re
import sys
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from check_journey import CHECK_MARK, SKIP_UNIT, check, normalise, numbers, plain  # noqa: E402

RESULTS = {"quoted", "partly", "differs", "not-found"}
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
SOURCE_ID = re.compile(r"^[A-Za-z0-9_-]+$")
EARLIEST = dt.date(1990, 1, 1)  # no web page was opened before the web


def found_in(quote: str, text: str) -> bool:
    """The normalised quote occurs in the normalised text, starting and ending on a word, never inside
    a figure: 'stands 12' is not in 'stands 125 m', and '6 m' is not in '1.6 m'."""
    if not quote:
        return False
    pattern = r"(?<![\w])(?<!\d[.,])" + re.escape(quote) + r"(?![\w])(?![.,]\d)"
    return re.search(pattern, text) is not None


def figures_with_units(text: str) -> list[tuple[str, str]]:
    """Each figure with the word after it: '30 km' -> ('30', 'km'), so '30 m' is not '30 km'."""
    from check_journey import FIGURE
    flat = plain(text)
    pairs = []
    for fig, m in zip(numbers(text), FIGURE.finditer(flat)):
        words = [w for w in re.findall(r"[a-z]+", flat[m.end():m.end() + 30].lower()) if w not in SKIP_UNIT]
        pairs.append((fig, words[0][:4] if words and not m.group(2) else ""))
    return pairs


def is_open(fact: dict) -> bool:
    return any(CHECK_MARK in str(fact.get(k, "")) for k in ("source", "says", "quote"))


def unmarked(text: str) -> str:
    return re.sub(r"\s*\[check\]\s*", " ", str(text)).strip()


def same_page(a: str, b: str) -> bool:
    def key(u: str) -> str:
        u = re.sub(r"^https?://(www\.)?", "", str(u).strip().lower())
        return u.rstrip("/")
    return key(a) == key(b)


# ---------- worklist ----------

def worklist(journey: dict) -> dict:
    """Every open fact that cites a url source, grouped by page. Facts citing a file or `said` are listed apart."""
    sources = journey.get("sources") or {}
    pages: dict[str, dict] = {}
    elsewhere = []
    for stop in journey.get("stops") or []:
        for n, fact in enumerate(stop.get("facts") or []):
            if not isinstance(fact, dict) or not is_open(fact):
                continue
            sid = str(fact.get("source", "")).replace(CHECK_MARK, "").strip()
            src = sources.get(sid) if isinstance(sources, dict) else None
            item = {"stop": stop.get("id"), "fact": n, "says": unmarked(fact.get("says", "")),
                    "figures": numbers(unmarked(fact.get("says", "")))}
            if isinstance(src, dict) and src.get("url"):
                page = pages.setdefault(sid, {"source": sid, "title": src.get("title", ""), "url": src["url"], "facts": []})
                page["facts"].append(item)
            else:
                elsewhere.append({**item, "source": sid or None})
    return {"pages": list(pages.values()), "not_a_page": elsewhere,
            "open_facts": sum(len(p["facts"]) for p in pages.values()) + len(elsewhere)}


def prompt(work: dict) -> str:
    lines = ["Open each page below. For each claim, copy the sentence from the page that states its figures,",
             "character for character: no paraphrase, no corrected spelling, numbers exactly as the page writes",
             "them. If the page gives a different figure, copy the sentence it does give. If the page will not",
             "open, say what happened and do not retry. Report the page title and the day you opened it.", ""]
    for page in work["pages"]:
        lines.append(f"## {page['source']}: {page['title']}\n{page['url']}")
        for f in page["facts"]:
            lines.append(f"- {f['stop']} #{f['fact']}: {f['says']}  (figures: {', '.join(f['figures']) or 'none'})")
        lines.append("")
    return "\n".join(lines)


# ---------- pages as text ----------

class _Text(html.parser.HTMLParser):
    SKIP = {"script", "style", "noscript", "svg", "template"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []
        self.depth = 0

    def handle_starttag(self, tag, attrs):
        if tag in self.SKIP:
            self.depth += 1

    def handle_endtag(self, tag):
        if tag in self.SKIP and self.depth:
            self.depth -= 1

    def handle_data(self, data):
        if not self.depth:
            self.parts.append(data)


def page_text(raw: str) -> str:
    """A page's words, normalised as the checker normalises quotes. HTML loses its tags; text stays text."""
    if re.search(r"<\s*(html|body|p|div)\b", raw, re.I):
        parser = _Text()
        parser.feed(raw)
        raw = " ".join(parser.parts)
    return normalise(raw)


def saved_page(pages: Path, sid: str, url: str) -> tuple[str | None, str]:
    """The text `fetch` saved for this source from this address, after checking its note of where it
    came from: (text, '') or (None, why not)."""
    if not SOURCE_ID.match(str(sid)):
        return None, f"source id {sid!r} is not a plain name"
    page, meta = pages / f"{sid}.html", pages / f"{sid}.json"
    if not page.is_file() or not meta.is_file():
        return None, f"{sid}.html and {sid}.json, written by fetch, are not both in {pages}"
    try:
        note = json.loads(meta.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None, f"{sid}.json cannot be read"
    raw = page.read_bytes()
    if note.get("sha256") != hashlib.sha256(raw).hexdigest():
        return None, f"{sid}.html is not the page fetch saved: its hash differs"
    if note.get("url") != url:
        return None, f"{sid}.html was fetched from {note.get('url')}, not {url}"
    return page_text(raw.decode("utf-8", errors="replace")), ""


def fetch(record: dict, pages: Path, opener=urllib.request.urlopen) -> list[str]:
    """Save each opened page in the record as DIR/<source>.html. Returns a line per page."""
    pages.mkdir(parents=True, exist_ok=True)
    out = []
    for page in record.get("pages") or []:
        sid, url = page.get("source"), str(page.get("url", ""))
        if page.get("status") != "opened":
            continue
        if not SOURCE_ID.match(str(sid)) or not re.match(r"^https?://", url, re.I):
            out.append(f"REFUSED {sid}: only http(s) pages, with a plain source id, are fetched")
            continue
        try:
            with opener(urllib.request.Request(url, headers={"User-Agent": "cinematic-explainer/1"}), timeout=30) as r:
                raw = r.read()
            (pages / f"{sid}.html").write_bytes(raw)
            (pages / f"{sid}.json").write_text(json.dumps({"url": url, "fetched": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
                                                           "sha256": hashlib.sha256(raw).hexdigest()}, indent=2) + "\n", encoding="utf-8")
            out.append(f"saved {sid}: {url}")
        except Exception as e:  # a page that will not open is recorded, never guessed
            out.append(f"FAILED {sid}: {url}: {e}")
    return out


# ---------- apply ----------

def apply(journey: dict, record: dict, base: Path | None = None, pages: Path | None = None,
          today: dt.date | None = None) -> dict:
    """Return {ok, journey, errors, changes, ...}. `journey` is the new journey only when ok."""
    today = today or dt.date.today()
    new = copy.deepcopy(journey)
    errors: list[dict] = []
    changes: list[str] = []
    summary = {"pages": 0, "opened": 0, "failed": 0, "quoted": 0, "partly": 0, "differs": 0, "not-found": 0,
               "matched_on_page": 0, "matched_in_record": 0}
    findings: list[dict] = []

    def err(rule, where, message):
        errors.append({"rule": rule, "where": where, "message": message})

    sources = new.get("sources") if isinstance(new.get("sources"), dict) else {}
    stops = {s.get("id"): s for s in new.get("stops") or [] if isinstance(s, dict)}
    plan: list[tuple[dict, int, list[dict]]] = []  # (stop, fact index, replacements), applied after all checks
    marks: list[tuple[dict, int, dict]] = []  # (stop, fact index, what the page gave): kept on the open fact
    taken: set[tuple[str, int]] = set()

    if not isinstance(record, dict) or not isinstance(record.get("pages"), list):
        err("O1", None, 'a record is one object with a list of "pages"')
        record = {"pages": []}

    seen_sources: set[str] = set()
    quoted_before = {str(f.get("source")) for s in stops.values() for f in s.get("facts") or []
                     if isinstance(f, dict) and not is_open(f)}
    for p, page in enumerate(record["pages"]):
        where = f"page {p + 1}"
        if not isinstance(page, dict):
            err("O1", where, "each page is an object")
            continue
        summary["pages"] += 1
        sid = page.get("source")
        where = f"page {p + 1} ({sid})"
        if not isinstance(sid, str) or sid in seen_sources:
            err("O1", where, "each source has one page in a record")
            continue
        seen_sources.add(sid)
        src = sources.get(sid)
        if not isinstance(src, dict) or not src.get("url"):
            err("O1", where, f"source {sid!r} is not a url source in the journey")
            continue
        status = page.get("status")
        if status not in ("opened", "failed"):
            err("O1", where, 'status must be "opened" or "failed"')
            continue
        if status == "failed":
            summary["failed"] += 1
            if page.get("facts"):
                err("O4", where, "a page that did not open closes no facts")
            findings.append({"source": sid, "result": "failed", "note": str(page.get("error", ""))})
            continue
        opened = str(page.get("opened", ""))
        try:
            day = dt.date.fromisoformat(opened) if DATE.match(opened) else None
        except ValueError:
            day = None
        if day is None or day > today or day < EARLIEST:
            err("O1", where, f"opened must be the day the page was opened, YYYY-MM-DD, from {EARLIEST} to {today}; got {opened!r}")
            continue
        url = str(page.get("url", ""))
        if not re.match(r"^https?://", url, re.I):
            err("O2", where, "an opened page's url must start with http:// or https://")
            continue
        summary["opened"] += 1
        sentences = [normalise(s) for s in page.get("sentences") or [] if str(s).strip()]
        on_page = None
        if pages:
            on_page, why = saved_page(pages, sid, url)
            if on_page is None:
                err("O5", where, f"--pages: {why}")

        entries = page.get("facts") or []
        quoted_here = False
        for e, entry in enumerate(entries):
            at = f"{where}, entry {e + 1}"
            if not isinstance(entry, dict):
                err("O3", at, "each entry is an object")
                continue
            stop, n = stops.get(entry.get("stop")), entry.get("fact")
            fact = stop["facts"][n] if stop and isinstance(n, int) and 0 <= n < len(stop.get("facts") or []) else None
            if not isinstance(fact, dict):
                err("O3", at, f"no fact {n!r} on stop {entry.get('stop')!r}")
                continue
            if (entry["stop"], n) in taken:
                err("O3", at, "this fact is already answered by another entry")
                continue
            taken.add((entry["stop"], n))
            if not is_open(fact):
                err("O3", at, "this fact is not open: it is already quoted")
                continue
            if str(fact.get("source", "")).replace(CHECK_MARK, "").strip() != sid:
                err("O3", at, f"this fact cites {fact.get('source')!r}, not {sid}")
                continue
            result = entry.get("result")
            if result not in RESULTS:
                err("O4", at, f"result must be one of {sorted(RESULTS)}")
                continue
            summary[result] += 1
            replace = entry.get("replace") or []
            if result in ("differs", "not-found"):
                if replace:
                    err("O4", at, f"a fact that {result} replaces nothing: it stays open")
                if not str(entry.get("note", "")).strip():
                    err("O4", at, f"say what the page gives instead, in note")
                words = str(entry.get("words", "")).strip()
                if words and not any(found_in(normalise(words), s) for s in sentences):
                    err("O5", at, f"words are not one of this page's sentences: {words!r}")
                found = {"result": result, "opened": opened, "note": str(entry.get("note", ""))}
                if words:
                    found["words"] = words
                marks.append((stop, n, found))
                findings.append({"source": sid, "stop": entry["stop"], "fact": n, "result": result,
                                 "says": unmarked(fact.get("says", "")), "note": str(entry.get("note", ""))})
                continue
            if not isinstance(replace, list) or not all(isinstance(r, dict) for r in replace) or not replace:
                err("O4", at, f"a {result} fact lists its replacement facts in replace")
                continue
            quoted = [r for r in replace if not is_open(r)]
            open_ = [r for r in replace if is_open(r)]
            if result == "quoted" and open_:
                err("O4", at, "quoted means every replacement is quoted; use partly to keep figures open")
            if result == "partly" and not (quoted and open_):
                err("O4", at, "partly means at least one quoted and one open replacement")
            for r in replace:
                r.setdefault("source", sid)
                if r["source"] not in sources and not (is_open(r) and CHECK_MARK in str(r["source"])):
                    err("O3", at, f"replacement cites unknown source {r['source']!r}")
            for r in quoted:
                if r["source"] != sid:
                    err("O5", at, f"a quoted replacement cites this page, {sid}, not {r['source']!r}: quote each page in its own entry")
                    continue
                q = normalise(r.get("quote", ""))
                if not q or not any(found_in(q, s) for s in sentences):
                    err("O5", at, f"quote is not one of this page's sentences, or starts or ends inside a word or figure: {r.get('quote', '')!r}")
                    continue
                if pages and on_page is not None:
                    if found_in(q, on_page):
                        summary["matched_on_page"] += 1
                    else:
                        err("O5", at, f"quote not found in the saved page {sid}: {r.get('quote', '')!r}")
                        continue
                else:
                    summary["matched_in_record"] += 1
                held = set(numbers(r.get("quote", "")))
                missing = [x for x in numbers(r.get("says", "")) if x not in held and not r.get("calc")]
                if missing:
                    err("O6", at, f"the quote does not hold {', '.join(missing)}: {r.get('says', '')!r}")
                quoted_here = True
            before = figures_with_units(unmarked(fact.get("says", "")))
            after = {x for r in replace for x in figures_with_units(unmarked(r.get("says", "")))}
            # the same figure with the same word after it, or the figure ending its sentence ("launched in 1977")
            lost = [f"{x} {u}".strip() for x, u in before if (x, u) not in after and (x, "") not in after]
            if lost:
                err("O7", at, f"figures stated by the open fact are not stated again with the same unit: {', '.join(lost)}")
            words = str(entry.get("words", "")).strip()
            if words:  # partly: what the page gives instead, kept on the facts that stay open
                if result != "partly":
                    err("O4", at, "words belong to a partly, differs or not-found entry")
                elif not any(found_in(normalise(words), s) for s in sentences):
                    err("O5", at, f"words are not one of this page's sentences: {words!r}")
                for r in open_:
                    r["found"] = {"result": "differs", "opened": opened, "note": str(entry.get("note", "")), "words": words}
            plan.append((stop, n, replace))
            if str(entry.get("note", "")).strip():
                findings.append({"source": sid, "stop": entry["stop"], "fact": n, "result": result,
                                 "says": unmarked(fact.get("says", "")), "note": str(entry["note"])})
        if quoted_here:
            if not same_page(url, src["url"]) and sid in quoted_before:
                err("O2", where, f"{sid} moved, but facts already quote it at {src['url']}: give the new page its own source")
            elif not same_page(url, src["url"]):
                changes.append(f"{sid}: moved from {src['url']} to {url}, the page that was opened")
                src["url"] = url
            src["opened"] = opened
            if str(page.get("title", "")).strip() and page["title"] != src.get("title"):
                changes.append(f"{sid}: title {src.get('title')!r} is now the page's own, {page['title']!r}")
                src["title"] = page["title"]

    before_check = check(journey, base)
    # mark the facts that stay open first, while every index still points at the fact it named
    for stop, n, found in marks:
        stop["facts"][n]["found"] = found
    # replace facts from the last index first, so the indexes of earlier facts on the same stop stay right
    for stop, n, replace in sorted(plan, key=lambda x: (id(x[0]), -x[1])):
        clean = [{k: v for k, v in r.items() if k in ("says", "source", "quote", "calc", "found")} for r in replace]
        stop["facts"][n:n + 1] = clean
    after_check = check(new, base)
    if not after_check["ok"]:
        for item in after_check["errors"]:
            err("O8", f"stop {item['stop']}" if item["stop"] else None, f"{item['rule']}: {item['message']}")
    if after_check["sourced"] < before_check["sourced"]:
        err("O8", None, f"traced figures fell from {before_check['sourced']} to {after_check['sourced']}")
    ok = not errors
    return {"ok": ok, "journey": new if ok else None, "errors": errors, "changes": changes if ok else [],
            "summary": summary, "findings": findings,
            "before": {k: before_check[k] for k in ("figures", "sourced", "open_checks")},
            "after": {k: after_check[k] for k in ("figures", "sourced", "open_checks")}}


def report(result: dict) -> str:
    s, b, a = result["summary"], result["before"], result["after"]
    lines = [f"{s['pages']} page(s) in the record: {s['opened']} opened, {s['failed']} failed.",
             f"Facts: {s['quoted']} quoted, {s['partly']} partly quoted, {s['differs']} differ from the page, "
             f"{s['not-found']} not found.",
             f"Quotes matched against the saved page: {s['matched_on_page']}; "
             f"matched only against the sentences in the record: {s['matched_in_record']}.",
             f"Figures on screen traced to a quote: {b['sourced']} of {b['figures']} before, "
             f"{a['sourced']} of {a['figures']} after. Open facts: {b['open_checks']} before, {a['open_checks']} after."]
    for c in result["changes"]:
        lines.append(f"  CHANGE {c}")
    for f in result["findings"]:
        if f["result"] in ("differs", "not-found", "failed"):
            lines.append(f"  {f['result'].upper()} {f['source']}" + (f" {f['stop']} #{f['fact']}" if "stop" in f else "")
                         + f": {f['note']}")
    for e in result["errors"]:
        lines.append(f"  ERROR {e['rule']}" + (f" {e['where']}:" if e["where"] else "") + f" {e['message']}")
    lines.append(("CHECKED: every rule holds." if result.get("dry_run") else "APPLIED.") if result["ok"]
                 else f"NOT APPLIED: {len(result['errors'])} error(s). Nothing was written.")
    return "\n".join(lines)


def main(argv: list[str]) -> int:
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    w = sub.add_parser("worklist", help="the pages to open and what to find on each")
    w.add_argument("journey", type=Path)
    w.add_argument("--prompt", action="store_true", help="print instructions for a web-reading agent")
    f = sub.add_parser("fetch", help="save each opened page in a record as text, for apply --pages")
    f.add_argument("record", type=Path)
    f.add_argument("--pages", type=Path, required=True)
    a = sub.add_parser("apply", help="write a record's quotes into the journey, all or nothing")
    a.add_argument("journey", type=Path)
    a.add_argument("record", type=Path)
    a.add_argument("--pages", type=Path, help="saved pages: every quote must be found in its page")
    a.add_argument("-o", "--out", type=Path, help="write here instead of over the journey")
    a.add_argument("--dry-run", action="store_true", help="check the record, write nothing")
    a.add_argument("--json", action="store_true", help="print the verdict as JSON")
    args = ap.parse_args(argv)
    try:
        if args.cmd == "worklist":
            work = worklist(json.loads(args.journey.read_text(encoding="utf-8")))
            print(prompt(work) if args.prompt else json.dumps(work, indent=2, ensure_ascii=False))
            return 0
        if args.cmd == "fetch":
            for line in fetch(json.loads(args.record.read_text(encoding="utf-8")), args.pages):
                print(line)
            return 0
        journey = json.loads(args.journey.read_text(encoding="utf-8"))
        record = json.loads(args.record.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        print(f"Cannot read input: {e}", file=sys.stderr)
        return 2
    try:
        result = apply(journey, record, args.journey.parent, args.pages)
    except (TypeError, AttributeError, KeyError, ValueError) as e:
        print(f"Cannot read the record: a field has the wrong shape ({type(e).__name__}: {e}). Nothing was written.", file=sys.stderr)
        return 2
    result["dry_run"] = args.dry_run
    if args.json:
        print(json.dumps({k: v for k, v in result.items() if k != "journey"}, indent=2, ensure_ascii=False))
    else:
        print(report(result))
    if result["ok"] and not args.dry_run:
        (args.out or args.journey).write_text(json.dumps(result["journey"], indent=2, ensure_ascii=False) + "\n",
                                              encoding="utf-8")
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
