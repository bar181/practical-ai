#!/usr/bin/env python3
"""Build a cinematic explainer: one self-contained HTML page from a checked journey file.

The journey is checked first (check_journey.py). The page is not built while any check fails,
or while a fact is still marked [check], unless --draft is given; a draft says so on screen.

Usage:
  python3 build_explainer.py journey.json -o explainer.html [--draft] [--json]

The page has no outside files: the stage, the pictures, the data and the sources are inside it.
Standard library only. Written for Python 3.9 or later; run on 3.13.
"""
from __future__ import annotations

import argparse
import html
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from check_journey import check, report  # noqa: E402

STAGE = HERE.parent / "assets" / "stage.html"
MARK = "/*JOURNEY_DATA*/null"


def build(journey: dict, base: Path, draft: bool = False) -> tuple[str | None, dict]:
    result = check(journey, base)
    if not result["ok"] or (result["open_checks"] and not draft):
        return None, result
    data = json.loads(json.dumps(journey))
    # The page shows "Not yet checked" on exactly the facts the checker holds open, including a figure
    # worked out from an open one, so the page never claims more than the checker does.
    for stop_index, fact_index in result.get("open_facts", []):
        data["stops"][stop_index]["facts"][fact_index]["open"] = True
    for stop_index in result.get("open_value_stops", []):
        data["stops"][stop_index]["value_open"] = True  # the "times larger than you" line says "not yet checked"
    if draft and result["open_checks"]:
        data["invented"] = (str(data.get("invented", "")) + " DRAFT: some facts are not yet checked.").strip()
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    page = STAGE.read_text(encoding="utf-8")
    if MARK not in page:
        raise RuntimeError(f"{STAGE} has lost its data mark {MARK}")
    page = page.replace(MARK, payload, 1)
    page = page.replace("{{TITLE}}", html.escape(str(journey.get("title", "")), quote=True))
    page = page.replace("{{QUESTION}}", html.escape(str(journey.get("question", "")), quote=True))
    return page, result


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Build one self-contained explainer page from a checked journey file.")
    parser.add_argument("journey", type=Path, help="the journey file, journey.json")
    parser.add_argument("-o", "--out", type=Path, required=True, help="the page to write, explainer.html")
    parser.add_argument("--draft", action="store_true", help="build even with facts marked [check]; the page says DRAFT")
    parser.add_argument("--json", action="store_true", help="print the checker's verdict as JSON")
    args = parser.parse_args(argv)
    try:
        journey = json.loads(args.journey.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        print(f"Cannot read {args.journey}: {e}", file=sys.stderr)
        return 2
    page, result = build(journey, args.journey.parent, draft=args.draft)
    print(json.dumps(result, indent=2) if args.json else report(result, args.journey.name))
    if page is None:
        why = "fix the errors above" if not result["ok"] else "check the facts marked [check], or build with --draft"
        print(f"Not built: {why}.", file=sys.stderr)
        return 1
    args.out.write_text(page, encoding="utf-8")
    print(f"Built {args.out} ({len(page.encode('utf-8')) // 1024} KB, one file, no outside requests).", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
