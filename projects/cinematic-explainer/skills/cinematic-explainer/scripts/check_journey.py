#!/usr/bin/env python3
"""Check a cinematic explainer's journey file before anything is drawn.

A journey is one JSON file: the stops, and the facts behind every figure on them.
This script gives the same verdict every time. It checks that:

  J1  the file has a title, an axis and 3 or more stops (10 to 40 recommended)
  J2  every stop has a unique id that works as a link (#planck-length)
  J3  on a log or linear axis, every stop has a value and the values run one way; with a
      yardstick, each value is stated by a fact, since the page computes ratios from it
  J4  every number a reader sees (name, measure, plain, comparison, narration, picture
      text) appears in one of that stop's facts; the title, question, closing, footer note
      and yardstick name hold none
  J5  every fact names a known source, quotes it, and the quote holds the fact's
      numbers with their scale (10 is not 10 million); a quote from a local file must
      appear in that file word for word
  J6  every calculation is redone here: it uses at least one quoted figure, its other inputs
      are quoted on the stop or are units such as 60 or 1000, and its result matches
  J7  anything marked [check] is listed as open; a build refuses it unless --draft
  J8  narration is short enough to read while the stop is on screen (40 words)
  J9  pictures are plain SVG drawing: no script, style, event handler, link, url() or embed;
      theme.accent is a hex colour; a source url is http or https;
      digits drawn in a picture's <text> count as figures on screen (J4)

Usage:
  python3 check_journey.py journey.json            # a report for a person
  python3 check_journey.py journey.json --json     # the same verdict for a program

Exit code 0 when there are no errors, 1 when there are, 2 when the file cannot be read.
Standard library only. Written for Python 3.9 or later; run on 3.13.
"""
from __future__ import annotations

import ast
import json
import operator
import re
import sys
from pathlib import Path

SUPERSCRIPT = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "0123456789-")
NUMBER = re.compile(r"\d[\d,]*(?:\.\d+)?")
HEX = re.compile(r"^#[0-9a-fA-F]{3}(?:[0-9a-fA-F]{3})?$")
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
TEXT_FIELDS = ("name", "measure", "plain", "comparison", "narration")
KINDS = {"size", "time", "steps", "layers", "other"}
SCALES = {"log", "linear", "order"}
MAX_NARRATION_WORDS = 40
CHECK_MARK = "[check]"
UNSAFE_PICTURE = re.compile(r"<\s*(script|style|foreignobject|iframe|object|embed|image|use|a)\b|\bon[a-z]+\s*=|javascript:|href\s*=|url\s*\(|@import", re.I)
PICTURE_TEXT = re.compile(r"<\s*(?:text|title|desc|tspan)\b[^>]*>(.*?)<\s*/\s*(?:text|title|desc|tspan)\s*>", re.I | re.S)
# Numbers a calculation may use without a quote: units of time, the clock and measure.
# A limit: one of these used as a real count is not caught.
UNIT_CONSTANTS = {"60", "24", "7", "12", "365", "100", "1000"}


SCALE = {"%": "%", "percent": "%", "per cent": "%", "k": " thousand", "thousand": " thousand",
         "million": " million", "billion": " billion", "trillion": " trillion", "quadrillion": " quadrillion"}
FIGURE = re.compile(r"(\d[\d,]*(?:\.\d+)?)(?:\s*(%|per\s?cent|percent|thousand|million|billion|trillion|quadrillion|k\b))?"
                    r"|([¼½¾⅓⅔⅛⅜⅝⅞①-⑳])", re.I)


def numbers(text: str) -> list[str]:
    """Every figure a reader sees, as plain digits with its scale: '1,000' -> '1000',
    '10 million' -> '10 million', '45%' -> '45%', '10⁻³⁵' -> '10', '35', '½' -> '½'."""
    if not text:
        return []
    out = []
    for raw, scale, glyph in FIGURE.findall(str(text).translate(SUPERSCRIPT)):
        if glyph:
            out.append(glyph)
            continue
        n = raw.replace(",", "")
        if "." in n:
            n = n.rstrip("0").rstrip(".") or "0"
        out.append(n + SCALE.get(re.sub(r"\s+", " ", scale.lower()), "") if scale else n)
    return out


def value_of(token: str) -> float | None:
    m = re.match(r"[\d.]+", token)
    return float(m.group(0)) if m else None


def normalise(text: str) -> str:
    text = str(text).lower()
    for a, b in (("’", "'"), ("‘", "'"), ("“", '"'), ("”", '"'), ("–", "-"), ("—", "-"), ("\u00a0", " ")):
        text = text.replace(a, b)
    text = re.sub(r"[*_`#>|]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


_OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
        ast.Div: operator.truediv, ast.Pow: operator.pow, ast.USub: operator.neg, ast.UAdd: operator.pos}


def calculate(expression: str) -> float:
    """Arithmetic only: numbers, + - * / ** and brackets. Anything else is refused."""
    def walk(node):
        if isinstance(node, ast.Expression):
            return walk(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in _OPS:
            return _OPS[type(node.op)](walk(node.left), walk(node.right))
        if isinstance(node, ast.UnaryOp) and type(node.op) in _OPS:
            return _OPS[type(node.op)](walk(node.operand))
        raise ValueError("only numbers and + - * / ** ( ) are allowed")
    return float(walk(ast.parse(str(expression), mode="eval")))


def matches(result: float, shown: str) -> bool:
    """True when result, rounded to the places shown, equals the number shown."""
    value = value_of(shown)
    if value is None:
        return False
    digits = re.match(r"[\d.]+", shown).group(0)
    places = len(digits.split(".")[1]) if "." in digits else 0
    if round(result, places) == value:
        return True
    return value != 0 and abs(result - value) / abs(value) <= 0.005


def check(journey: dict, base: Path | None = None) -> dict:
    base = base or Path(".")
    errors: list[dict] = []
    warnings: list[dict] = []
    open_checks: list[dict] = []

    def err(rule, stop, message):
        errors.append({"rule": rule, "stop": stop, "message": message})

    def warn(rule, stop, message):
        warnings.append({"rule": rule, "stop": stop, "message": message})

    # J1: the frame of the journey
    if not isinstance(journey, dict):
        return {"ok": False, "stops": 0, "figures": 0, "sourced": 0, "open_checks": 0,
                "errors": [{"rule": "J1", "stop": None, "message": "a journey is one JSON object"}], "warnings": []}
    for field in ("title", "question"):
        if not str(journey.get(field, "")).strip():
            err("J1", None, f"the journey needs a {field}")
    axis = journey.get("axis") or {}
    if not isinstance(axis, dict):
        err("J1", None, 'axis must be an object, like {"kind": "steps", "scale": "order"}')
        axis = {}
    kind, scale = axis.get("kind"), axis.get("scale", "order")
    if kind not in KINDS:
        err("J1", None, f"axis.kind must be one of {sorted(KINDS)}")
    if scale not in SCALES:
        err("J1", None, f"axis.scale must be one of {sorted(SCALES)}")
    stops = journey.get("stops") or []
    if not isinstance(stops, list) or not all(isinstance(x, dict) for x in stops):
        err("J1", None, "stops must be a list of objects")
        stops = [x for x in stops if isinstance(x, dict)] if isinstance(stops, list) else []
    if len(stops) < 3:
        err("J1", None, f"a journey needs at least 3 stops; it has {len(stops)}")
    elif not 10 <= len(stops) <= 40:
        warn("J1", None, f"{len(stops)} stops: 10 to 40 reads best")

    for field in ("title", "question", "closing", "invented"):
        for n in numbers(journey.get(field, "")):
            err("J4", None, f"the journey's {field} shows {n}: put figures on a stop, where a fact backs them")
    for n in numbers(axis.get("label", "")):
        err("J4", None, f"axis.label shows {n}: a label carries no figures")
    accent = (journey.get("theme") or {}).get("accent") if isinstance(journey.get("theme"), dict) else None
    if accent is not None and not HEX.match(str(accent)):
        err("J9", None, "theme.accent must be a hex colour like #3fd0b6")
    yardstick = journey.get("yardstick")
    if isinstance(yardstick, dict):
        for n in numbers(yardstick.get("name", "")):
            err("J4", None, f"yardstick.name shows {n}: the name carries no figures")

    sources = journey.get("sources") or {}
    if isinstance(sources, list):
        sources = {str(x.get("id", k)): x for k, x in enumerate(sources) if isinstance(x, dict)}
        warn("J5", None, "sources should be an object keyed by id; read the list by each item's id")
    if not isinstance(sources, dict):
        err("J5", None, "sources must be an object keyed by id")
        sources = {}
    source_text: dict[str, str] = {}
    for sid, src in sources.items():
        if not isinstance(src, dict):
            err("J5", None, f"source {sid} must be an object")
            continue
        if not (src.get("url") or src.get("file")):
            err("J5", None, f"source {sid} needs a url or a file")
        if src.get("url") and not re.match(r"^https?://", str(src["url"]), re.I):
            err("J9", None, f"source {sid}: a url must start with http:// or https://")
        for n in numbers(src.get("title", "")):
            if not re.search(r"\b(19|20)\d\d\b", str(n)):
                warn("J4", None, f"source {sid}'s title shows {n}: titles are shown on the page; make sure it is the source's own title")
        if src.get("file"):
            path = (base / src["file"]).resolve()
            if not path.is_file():
                err("J5", None, f"source {sid}: file not found: {src['file']}")
            else:
                source_text[sid] = normalise(path.read_text(encoding="utf-8"))
        elif src.get("url") and not src.get("opened"):
            warn("J5", None, f"source {sid} has no 'opened' date: open it and record the day")

    seen_ids: set[str] = set()
    figures = sourced = 0
    previous_value = None
    direction = 0

    for index, stop in enumerate(stops, start=1):
        sid = stop.get("id") or f"stop-{index}"
        label = f"{index} {sid}"

        # J2: ids
        if not SLUG.match(str(stop.get("id", ""))):
            err("J2", label, "id must be lowercase words joined by hyphens, like planck-length")
        if stop.get("id") in seen_ids:
            err("J2", label, f"id {stop.get('id')} is used twice")
        seen_ids.add(stop.get("id"))
        for field in ("name", "narration"):
            if not str(stop.get(field, "")).strip():
                err("J1", label, f"the stop needs a {field}")

        # J3: values on a measured axis
        if scale in ("log", "linear"):
            value = stop.get("value")
            if not isinstance(value, (int, float)):
                err("J3", label, f"a {scale} axis needs a numeric value on every stop")
            elif scale == "log" and value <= 0:
                err("J3", label, "a log axis needs values above zero")
            else:
                if previous_value is not None and value != previous_value:
                    step = 1 if value > previous_value else -1
                    if direction and step != direction:
                        err("J3", label, "values change direction: the journey must run one way along its axis")
                    direction = direction or step
                elif previous_value is not None:
                    err("J3", label, "two stops share the same value")
                previous_value = value

        # J4, J5, J6: facts behind the figures
        facts = stop.get("facts") or []
        if not isinstance(facts, list):
            err("J5", label, "facts must be a list")
            facts = []
        facts = [x for x in facts if isinstance(x, dict)]
        backed: set[str] = set()
        pending: set[str] = set()
        stated: list[float] = []
        stop_quoted: set[str] = set()
        for fact in facts:
            stop_quoted.update(numbers(fact.get("quote", "")))
        for f_index, fact in enumerate(facts, start=1):
            where = f"{label}, fact {f_index}"
            says = str(fact.get("says", ""))
            src_id = fact.get("source")
            quote = str(fact.get("quote", ""))
            if CHECK_MARK in says or CHECK_MARK in quote or src_id in (None, "", CHECK_MARK):
                open_checks.append({"stop": label, "says": says})
                pending.update(numbers(says))
                continue
            backed.update(numbers(says))
            stated.extend(v for v in (value_of(x) for x in numbers(says)) if v is not None)
            if src_id not in sources:
                err("J5", where, f"unknown source '{src_id}'")
                continue
            if not quote.strip():
                err("J5", where, "a fact needs a quote: the source's own words")
                continue
            if src_id in source_text and normalise(quote) not in source_text[src_id]:
                err("J5", where, f"quote not found word for word in {sources[src_id]['file']}: \"{quote[:60]}\"")
            quoted = set(numbers(quote))
            if fact.get("calc"):
                try:
                    result = calculate(fact["calc"])
                except (ValueError, SyntaxError, ZeroDivisionError) as e:
                    err("J6", where, f"cannot calculate '{fact['calc']}': {e}")
                    continue
                inputs = set(numbers(fact["calc"]))
                missing = sorted(inputs - stop_quoted - UNIT_CONSTANTS)
                if not (inputs - UNIT_CONSTANTS):
                    err("J6", where, "a calculation needs at least one quoted figure, not only units such as 60 or 1000")
                if missing:
                    err("J6", where, f"calculation uses {', '.join(missing)}, which no quote on this stop holds")
                shown = numbers(says)
                stated.append(result)
                hits = [n for n in shown if matches(result, n)]
                if not shown:
                    err("J6", where, "a calculated fact must say its result")
                elif not hits:
                    err("J6", where, f"'{fact['calc']}' = {result:g}, but the fact says {says!r}")
                else:
                    extra = sorted(set(shown) - {hits[0]} - stop_quoted)
                    if extra:
                        err("J6", where, f"the fact also says {', '.join(extra)}, which no quote on this stop holds")
            else:
                missing = sorted(set(numbers(says)) - quoted)
                if missing:
                    err("J5", where, f"the quote does not hold {', '.join(missing)}: quote the words that give it, or add a calc")

        # J3: with a yardstick, the page computes ratios from value, so value needs a fact too
        if yardstick and isinstance(stop.get("value"), (int, float)):
            v = float(stop["value"])
            if not any(x and abs(x - v) <= 0.005 * abs(v) for x in stated):
                err("J3", label, f"value {v:g} drives the yardstick ratio but no fact on this stop states it: add a fact, or a calc such as \"1.6 * 10 ** -35\"")

        shown_text = {field: str(stop.get(field, "")) for field in TEXT_FIELDS}
        shown_text["picture text"] = " ".join(re.sub(r"<[^>]+>", " ", t) for t in PICTURE_TEXT.findall(str(stop.get("picture", ""))))
        for field, text in shown_text.items():
            if CHECK_MARK in text:
                open_checks.append({"stop": label, "says": f"{field}: {text}"})
            for n in numbers(text):
                figures += 1
                if n in backed:
                    sourced += 1
                elif n in pending or CHECK_MARK in text:
                    pass  # shown as "Not yet checked"; listed under J7
                else:
                    err("J4", label, f"{field} shows {n}, which none of this stop's facts gives")

        # J9: pictures are drawings, not code
        picture = str(stop.get("picture", ""))
        if picture and UNSAFE_PICTURE.search(picture):
            err("J9", label, "picture holds a script, an event handler, a link or an embed: use plain SVG shapes")

        # J8: reading time
        words = len(str(stop.get("narration", "")).split())
        if words > MAX_NARRATION_WORDS:
            warn("J8", label, f"narration is {words} words; keep it to {MAX_NARRATION_WORDS} so it can be read on screen")

    for item in open_checks:
        warn("J7", item["stop"], f"marked [check]: {item['says'][:80]}")

    return {
        "ok": not errors,
        "stops": len(stops),
        "figures": figures,
        "sourced": sourced,
        "open_checks": len(open_checks),
        "errors": errors,
        "warnings": warnings,
    }


def report(result: dict, name: str) -> str:
    lines = [f"Journey check: {name}",
             f"{result['stops']} stops, {result['figures']} figures on screen, "
             f"{result['sourced']} traced to a quoted source, {result['open_checks']} marked [check]."]
    for kind in ("errors", "warnings"):
        for item in result[kind]:
            where = f" stop {item['stop']}:" if item["stop"] else ""
            lines.append(f"  {kind[:-1].upper()} {item['rule']}{where} {item['message']}")
    lines.append("PASS: every figure is traced to its source." if result["ok"] else
                 f"FAIL: {len(result['errors'])} error(s). Fix them before building.")
    return "\n".join(lines)


def main(argv: list[str]) -> int:
    import argparse
    parser = argparse.ArgumentParser(description="Check a cinematic explainer's journey file. Exit 0: pass; 1: errors; 2: unreadable.")
    parser.add_argument("journey", type=Path, help="the journey file, journey.json")
    parser.add_argument("--json", action="store_true", help="print the verdict as JSON for a program")
    args = parser.parse_args(argv)
    try:
        journey = json.loads(args.journey.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        print(f"Cannot read {args.journey}: {e}", file=sys.stderr)
        return 2
    result = check(journey, args.journey.parent)
    print(json.dumps(result, indent=2) if args.json else report(result, args.journey.name))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
