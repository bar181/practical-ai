#!/usr/bin/env python3
"""Check a cinematic explainer's journey file before anything is drawn.

A journey is one JSON file: the stops, and the facts behind every figure on them.
This script gives the same verdict every time. It checks that:

  J1  the file has a title, an axis and 3 or more stops (10 to 40 recommended); a scene, if
      named, is one the stage draws (path, timeline, stack, ruler)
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
  J7  anything marked [check] is listed as open; a build refuses it unless --draft. A figure
      worked out from an open figure is open too: the arithmetic is redone, the result not trusted
  J8  narration is short enough to read while the stop is on screen (40 words)
  J9  pictures are plain SVG drawing: no script, style, event handler, link, url() or embed;
      theme.accent is a hex colour; a source url is http or https;
      digits drawn in a picture's <text> count as figures on screen (J4)
  J10 a stop's moment is one the stage knows (draw, reveal, count, fill) and its picture or
      measure has what the moment moves: stroked lines, parts r1 and r2, a figure, a part f
  J11 every quiz question points at a stop; its right answer is traced to that stop's facts
      (its figures are backed, or its words are quoted); no wrong answer is one the stop's
      facts support; the question shows no figure the stop does not back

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
SUPER_RUN = re.compile(r"(?<=\d)(?=[⁻⁰¹²³⁴⁵⁶⁷⁸⁹])")


def plain(text: str) -> str:
    """Superscripts as plain digits, an exponent kept apart from its base: '10¹⁶' -> '10 16', not '1016'."""
    return SUPER_RUN.sub(" ", str(text)).translate(SUPERSCRIPT)
NUMBER = re.compile(r"\d[\d,]*(?:\.\d+)?")
HEX = re.compile(r"^#[0-9a-fA-F]{3}(?:[0-9a-fA-F]{3})?$")
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
TEXT_FIELDS = ("name", "measure", "plain", "comparison", "narration", "tip")
MOMENTS = {"draw", "reveal", "count", "fill"}
MAX_QUIZ = 10
COMMENT = re.compile(r"<!--.*?-->", re.S)
WORDS_IN_PICTURE = re.compile(r"<\s*(text|title|desc)\b.*?<\s*/\s*\1\s*>", re.I | re.S)
CLASS_ATTR = re.compile(r"\bclass\s*=\s*(?:'([^']*)'|\"([^\"]*)\"|([^\s'\">/]+))", re.I)
SHAPE = re.compile(r"<\s*(path|line|polyline|polygon|circle|rect|ellipse|g)\b([^>]*)>", re.I)
STROKED = re.compile(r"\bstroke\s*=\s*['\"]?(?!none\b)[^'\"\s>]", re.I)
# Words that make a weaker or stronger answer also true: "at least 7" is true when the rule is 14.
BOUNDS = re.compile(r"\b(at least|at most|up to|under|over|more than|less than|fewer than|within|below|above|no more than|minimum|maximum)\b", re.I)
SKIP_UNIT = {"to", "and", "or", "of", "a", "an", "the", "in", "on", "per", "for", "by", "at"}


def picture_parts(picture: str) -> tuple[set[str], str]:
    """The class names a picture uses, and its drawing without comments or words."""
    drawing = WORDS_IN_PICTURE.sub(" ", COMMENT.sub(" ", picture))
    classes: set[str] = set()
    for m in CLASS_ATTR.finditer(drawing):
        classes.update((m.group(1) or m.group(2) or m.group(3) or "").split())
    return classes, drawing


def unit_after(text: str) -> list[str]:
    """The word after each figure: '8 hours' -> ['hour'], '18 g in' -> ['g']."""
    out = []
    for m in FIGURE.finditer(plain(text)):
        words = re.findall(r"[a-z]+", plain(text)[m.end():m.end() + 30].lower())
        words = [w for w in words if w not in SKIP_UNIT]
        if words and not m.group(2):
            out.append(words[0][:4] if len(words[0]) > 4 else words[0])
    return out


def bare(text: str) -> str:
    """Text for matching words: lower case, no quote marks, single spaces, no closing full stop."""
    return re.sub(r"\s+", " ", re.sub(r"[\"'`]", "", normalise(text))).strip().rstrip(".").strip()
KINDS = {"size", "time", "steps", "layers", "other"}
SCALES = {"log", "linear", "order"}
SCENES = {"path", "timeline", "stack", "ruler"}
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
    for raw, scale, glyph in FIGURE.findall(plain(text)):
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


SCI = re.compile(r"(\d[\d,]*(?:\.\d+)?)\s*(?:×|x|\*)\s*10(?:\s*\^\s*\{?\s*([-−]?\d+)\}?|([⁻]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+))")
MULTIPLIER = {"%": 1.0, " thousand": 1e3, " million": 1e6, " billion": 1e9, " trillion": 1e12, " quadrillion": 1e15}


def sci_values(text: str) -> list[tuple[float, set[str]]]:
    """Figures in scientific notation, each as one value and the plain figures it is made of:
    '1.6 × 10⁻³⁵ m' -> [(1.6e-35, {'1.6', '10', '35'})]. Numbers like these are read whole for
    the yardstick (J3) and for a calculation's result (J6); on screen each part is still a figure."""
    out = []
    for m in SCI.finditer(str(text)):
        mantissa = float(m.group(1).replace(",", ""))
        exponent = (m.group(2) or m.group(3)).translate(SUPERSCRIPT).replace("−", "-")
        out.append((mantissa * 10 ** int(exponent), set(numbers(m.group(0)))))
    return out


def full_value(token: str) -> float | None:
    """A figure's value with its scale: '10 million' -> 10000000.0, '45%' -> 45.0."""
    v = value_of(token)
    if v is None:
        return None
    for suffix, factor in MULTIPLIER.items():
        if token.endswith(suffix):
            return v * factor
    return v


def values_in(text: str) -> list[float]:
    """Every value a text states: its figures with their scale, and its scientific notation read whole
    (the parts of '1.6 × 10⁻³⁵' are not values on their own)."""
    rest = SCI.sub(" ", str(text))
    vals = [v for v in (full_value(t) for t in numbers(rest)) if v is not None]
    return vals + [v for v, _ in sci_values(text)]


def calc_steps(expression: str) -> list[float]:
    """The value of every part of a calculation made only of unit numbers, and of the whole:
    '(24 + 24 + 12) * 7' -> [420, 60, 48, ...]. A figure spelled from units ('(24+24+12)' for 60)
    is found this way. A part that holds a quoted figure is not listed ('12 * 45' is not 540 here),
    so a correct sum is not marked open by an unrelated open figure."""
    out: list[float] = []
    whole = ast.parse(str(expression), mode="eval").body if str(expression).strip() else None

    def walk(node):
        leaves = [n.value for n in ast.walk(node) if isinstance(n, ast.Constant)]
        units_only = all(str(int(v)) in UNIT_CONSTANTS if float(v).is_integer() else False for v in leaves)
        if node is whole or units_only:
            try:
                out.append(calculate(ast.unparse(node)))
            except (ValueError, SyntaxError, ZeroDivisionError, OverflowError):
                pass
        for child in ast.iter_child_nodes(node):
            walk(child)
    if whole is not None:
        walk(whole)
    return out


def close(a: float, b: float) -> bool:
    return a == b or (b != 0 and abs(a - b) <= 0.005 * abs(b))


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
    """True when result, rounded to the places shown, equals the number shown, with its scale:
    '20 million' is 20000000, so 10 * 2 does not make it."""
    value = value_of(shown)
    full = full_value(shown)
    if full is not None and full != value:  # a scale word: compare the whole value
        return abs(result - full) <= 0.005 * abs(full)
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
    open_facts: list[list[int]] = []  # [stop, fact], counted from 0: the builder marks these on the page
    open_value_stops: list[int] = []  # stops whose value only an open fact states: the page marks the ratio
    open_figure_stops: list[int] = []  # stops that show a figure only an open fact gives: the page marks the stop

    def err(rule, stop, message):
        errors.append({"rule": rule, "stop": stop, "message": message})

    def warn(rule, stop, message):
        warnings.append({"rule": rule, "stop": stop, "message": message})

    # J1: the frame of the journey
    if not isinstance(journey, dict):
        return {"ok": False, "stops": 0, "figures": 0, "sourced": 0, "open_checks": 0, "quiz": 0, "open_facts": [], "open_value_stops": [], "open_figure_stops": [],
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
    if "scene" in axis and axis.get("scene") not in SCENES:
        err("J1", None, f"axis.scene must be one of {sorted(SCENES)}; leave it out to choose by kind")
    stops = journey.get("stops") or []
    if not isinstance(stops, list) or not all(isinstance(x, dict) for x in stops):
        err("J1", None, "stops must be a list of objects")
        stops = [x for x in stops if isinstance(x, dict)] if isinstance(stops, list) else []
    if len(stops) < 3:
        err("J1", None, f"a journey needs at least 3 stops; it has {len(stops)}")
    elif not 10 <= len(stops) <= 40:
        warn("J1", None, f"{len(stops)} stops: 10 to 40 reads best")

    for field in ("title", "question", "closing", "invented", "tip_label"):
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
        if not (src.get("url") or src.get("file") or src.get("said")):
            err("J5", None, f"source {sid} needs a url, a file, or who said it and when (said)")
        if src.get("said") and not (src.get("url") or src.get("file")):
            warn("J5", None, f"source {sid} is what {src['said']}: its quotes are trusted, not checked against a document")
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
    backed_on: dict[str, set[str]] = {}
    text_on: dict[str, str] = {}
    quotes_on: dict[str, list[str]] = {}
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
        for f_index, fact in enumerate(facts, start=1):
            if not isinstance(fact, dict):
                err("J5", f"{label}, fact {f_index}", "a fact must be an object with says, source and quote")
        backed: set[str] = set()
        pending: set[str] = set()
        stated: list[float] = []
        stop_quoted: set[str] = set()
        open_values: list[float] = []  # values stated by facts not yet checked: a calc from them stays open
        def is_open(fact: dict) -> bool:
            return CHECK_MARK in str(fact.get("says", "")) + str(fact.get("quote", "")) or fact.get("source") in (None, "", CHECK_MARK)
        for fact in facts:
            if not isinstance(fact, dict):
                continue
            if is_open(fact):  # an open fact's quote is not yet the source's words: it backs nothing
                open_values.extend(values_in(str(fact.get("says", ""))))
            else:
                stop_quoted.update(numbers(fact.get("quote", "")))
        for f_index, fact in enumerate(facts, start=1):
            if not isinstance(fact, dict):
                continue
            where = f"{label}, fact {f_index}"
            says = str(fact.get("says", ""))
            src_id = fact.get("source")
            quote = str(fact.get("quote", ""))
            if CHECK_MARK in says or CHECK_MARK in quote or src_id in (None, "", CHECK_MARK):
                open_checks.append({"stop": label, "says": says})
                open_facts.append([index - 1, f_index - 1])
                pending.update(numbers(says))
                if fact.get("calc"):  # open or not, arithmetic is redone
                    try:
                        result = calculate(fact["calc"])
                        if not ([n for n in numbers(says) if matches(result, n)] or [1 for v, _ in sci_values(says) if close(result, v)]):
                            err("J6", where, f"'{fact['calc']}' = {result:g}, but the fact says {says!r}")
                        open_values.append(result)
                    except (ValueError, SyntaxError, ZeroDivisionError) as e:
                        err("J6", where, f"cannot calculate '{fact['calc']}': {e}")
                continue
            if not fact.get("calc"):
                backed.update(numbers(says))
                stated.extend(values_in(says))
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
                # An input stated only by a fact marked [check] is allowed, and makes the result open too:
                # the arithmetic is still redone, but a figure worked out from an unchecked one is unchecked.
                # A unit such as 60 or 1000 counts as that figure when an open fact on the stop states it
                # ("60 AU", "1,000 light-years"), so an unchecked count cannot pass as a unit.
                # An input that an open fact states is open even when another quote on the stop holds the
                # same number; and a part of the sum that comes to an open figure ('(24+24+12)' for an open
                # 60) is open too.
                tainted = sorted(m for m in inputs if any(close(full_value(m) or 0, v) for v in open_values))
                spelled = [x for x in calc_steps(fact["calc"]) if any(close(x, v) for v in open_values if v)]
                if spelled and not tainted:
                    tainted = [f"{spelled[0]:g}"]
                # An input written plainly matches a quoted figure written with its scale, by exact value:
                # 10000000 in a calc is the "10 million" a quote gives. Exact, so no rounding slips through.
                quoted_values = {full_value(q) for q in stop_quoted if not q.endswith("%")} - {None}  # 10% is not 10
                missing = sorted(m for m in inputs - stop_quoted - UNIT_CONSTANTS - set(tainted)
                                 if full_value(m) not in quoted_values)
                if not (inputs - UNIT_CONSTANTS):
                    err("J6", where, "a calculation needs at least one quoted figure, not only units such as 60 or 1000")
                if missing:
                    err("J6", where, f"calculation uses {', '.join(missing)}, which no quote on this stop holds")
                shown = numbers(says)
                hits = [{n} for n in shown if matches(result, n)] + [parts for v, parts in sci_values(says) if close(result, v)]
                if not shown:
                    err("J6", where, "a calculated fact must say its result")
                elif not hits:
                    err("J6", where, f"'{fact['calc']}' = {result:g}, but the fact says {says!r}")
                else:
                    extra = sorted(n for n in set(shown) - hits[0] - stop_quoted
                                   if not (tainted and any(close(full_value(n) or 0, v) for v in open_values)))
                    if extra:
                        err("J6", where, f"the fact also says {', '.join(extra)}, which no quote on this stop holds")
                if tainted:
                    open_checks.append({"stop": label, "says": f"{says} (worked out from {', '.join(tainted)}, not yet checked)"})
                    open_facts.append([index - 1, f_index - 1])
                    pending.update(shown)
                    open_values.append(result)
                else:
                    backed.update(shown)
                    stated.append(result)
                    stated.extend(values_in(says))
            else:
                missing = sorted(set(numbers(says)) - quoted)
                if missing:
                    err("J5", where, f"the quote does not hold {', '.join(missing)}: quote the words that give it, or add a calc")

        facts = [x for x in facts if isinstance(x, dict)]  # refused above under J5; the rest is read as usual
        backed_on[str(stop.get("id"))] = set(backed)
        text_on[str(stop.get("id"))] = " ".join(bare(str(f.get("says", "")) + " " + str(f.get("quote", ""))) for f in facts
                                                if not (CHECK_MARK in str(f.get("says", "")) + str(f.get("quote", ""))
                                                        or f.get("source") in (None, "", CHECK_MARK)))
        quotes_on[str(stop.get("id"))] = [bare(f.get("quote", "")) for f in facts
                                          if not (CHECK_MARK in str(f.get("says", "")) + str(f.get("quote", ""))
                                                  or f.get("source") in (None, "", CHECK_MARK))]

        # J3: with a yardstick, the page computes ratios from value, so value needs a fact too
        if yardstick and isinstance(stop.get("value"), (int, float)):
            v = float(stop["value"])
            if any(x and close(x, v) for x in stated):
                pass
            elif any(x and close(x, v) for x in open_values):
                open_value_stops.append(index - 1)  # stated by a fact marked [check]: listed under J7
            else:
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
                    if index - 1 not in open_figure_stops:
                        open_figure_stops.append(index - 1)  # shown as "Not yet checked"; listed under J7
                else:
                    err("J4", label, f"{field} shows {n}, which none of this stop's facts gives")

        # J9: pictures are drawings, not code
        picture = str(stop.get("picture", ""))
        if picture and UNSAFE_PICTURE.search(picture):
            err("J9", label, "picture holds a script, an event handler, a link or an embed: use plain SVG shapes")

        # J10: moments, and what each one moves
        moment = stop.get("moment")
        if moment is not None:
            wanted = [moment] if isinstance(moment, str) else moment if isinstance(moment, list) else None
            if wanted is None or not all(isinstance(m, str) for m in wanted):
                err("J10", label, "moment must be a name or a list of names: draw, reveal, count, fill")
                wanted = []
            classes, drawing = picture_parts(picture)
            shapes = SHAPE.findall(drawing)
            for m in wanted:
                if m not in MOMENTS:
                    err("J10", label, f"unknown moment '{m}': use draw, reveal, count or fill")
                elif m == "draw" and not (any(STROKED.search(attrs) for _, attrs in shapes)
                                          and any(tag.lower() != "g" and "stroke-dasharray" not in attrs.lower() for tag, attrs in shapes)):
                    err("J10", label, "moment draw needs shapes drawn with a stroke (not stroke='none', not only dashed, not only text)")
                elif m == "reveal" and not {"r1", "r2"} <= classes:
                    err("J10", label, "moment reveal needs parts with class r1 and r2 (up to r6), shown in that order")
                elif m == "fill" and "f" not in classes:
                    err("J10", label, "moment fill needs a part with class f, which rises from the bottom")
                elif m == "count" and not re.search(r"\d", str(stop.get("measure", "")).translate(SUPERSCRIPT)):
                    err("J10", label, "moment count needs a figure written in digits in measure to count up to")

        # J8: reading time
        words = len(str(stop.get("narration", "")).split())
        if words > MAX_NARRATION_WORDS:
            warn("J8", label, f"narration is {words} words; keep it to {MAX_NARRATION_WORDS} so it can be read on screen")

    # J11: the quiz teaches only what the stops back
    quiz = journey.get("quiz")
    questions = 0
    if quiz is not None:
        if not isinstance(quiz, list) or not all(isinstance(q, dict) for q in quiz):
            err("J11", None, "quiz must be a list of questions")
            quiz = []
        if len(quiz) > MAX_QUIZ:
            err("J11", None, f"{len(quiz)} questions: at most {MAX_QUIZ}, so it stays a check, not a test")
        elif 0 < len(quiz) < 3:
            warn("J11", None, f"{len(quiz)} question(s): 3 to {MAX_QUIZ} makes a useful check")
        asked: set[tuple[str, str]] = set()
        for q_index, q in enumerate(quiz, start=1):
            where = f"quiz {q_index}"
            stop_id = str(q.get("stop", ""))
            if stop_id not in backed_on:
                err("J11", where, f"points at stop '{stop_id}', which the journey does not have")
                continue
            backed, quoted, said = backed_on[stop_id], quotes_on[stop_id], text_on[stop_id]
            ask = str(q.get("ask", "")).strip()
            if (stop_id, bare(ask)) in asked:
                err("J11", where, "the same question is asked twice")
            asked.add((stop_id, bare(ask)))
            choices = q.get("choices")
            answer = q.get("answer")
            if not ask:
                err("J11", where, "a question needs an ask")
            for n in numbers(ask):
                if n not in backed:
                    err("J11", where, f"the question shows {n}, which none of stop {stop_id}'s facts gives")
            if not isinstance(choices, list) or not 2 <= len(choices) <= 4 or not all(isinstance(c, str) and c.strip() for c in choices):
                err("J11", where, "a question needs 2 to 4 choices, each a line of text")
                continue
            if len({normalise(c) for c in choices}) != len(choices):
                err("J11", where, "two choices are the same")
            if not isinstance(answer, int) or isinstance(answer, bool) or not 0 <= answer < len(choices):
                err("J11", where, f"answer must be the number of the right choice, from 0 to {len(choices) - 1}")
                continue
            questions += 1

            if any(BOUNDS.search(c) for c in choices):
                warn("J11", where, "a choice says 'at least', 'under', 'within' or the like: a weaker bound may also be true; ask for the exact figure")

            def supported(text: str) -> bool:
                """True when the stop backs this choice: every figure is in a sourced fact and the
                word after each figure is found in those facts (8 minutes is not 8 hours); or, with no
                figures, its words are in a quote, whole words only."""
                figs = numbers(text)
                if figs:
                    return all(n in backed for n in figs) and all(re.search(r"\b" + re.escape(u), said) for u in unit_after(text))
                t = bare(text)
                return bool(re.search(r"[a-z]{3}", t)) and any(re.search(r"(?<![a-z0-9])" + re.escape(t) + r"(?![a-z0-9])", qt) for qt in quoted)

            if not supported(choices[answer]):
                err("J11", where, f"the right answer \"{choices[answer][:50]}\" is not traced to stop {stop_id}: "
                                  "its figures must be in a fact there, or its words in a quote there")
            for c_index, choice in enumerate(choices):
                if c_index != answer and supported(choice):
                    err("J11", where, f"wrong choice \"{choice[:50]}\" is supported by stop {stop_id}'s facts: a reader who picks it is right")

    for item in open_checks:
        warn("J7", item["stop"], f"marked [check]: {item['says'][:80]}")

    return {
        "ok": not errors,
        "stops": len(stops),
        "figures": figures,
        "sourced": sourced,
        "open_checks": len(open_checks),
        "quiz": questions,
        "open_facts": open_facts,
        "open_value_stops": open_value_stops,
        "open_figure_stops": open_figure_stops,
        "errors": errors,
        "warnings": warnings,
    }


def report(result: dict, name: str) -> str:
    lines = [f"Journey check: {name}",
             f"{result['stops']} stops, {result['figures']} figures on screen, "
             f"{result['sourced']} traced to a quoted source, {result['open_checks']} marked [check]"
             + (f", {result['quiz']} quiz question(s) traced." if result.get("quiz") else ".")]
    for kind in ("errors", "warnings"):
        for item in result[kind]:
            where = f" stop {item['stop']}:" if item["stop"] else ""
            lines.append(f"  {kind[:-1].upper()} {item['rule']}{where} {item['message']}")
    if not result["ok"]:
        lines.append(f"FAIL: {len(result['errors'])} error(s). Fix them before building.")
    elif result["open_checks"]:
        lines.append(f"PASS WITH OPEN CHECKS: no errors, but {result['open_checks']} fact(s) are marked [check]. "
                     "Their figures show as \"Not yet checked\"; the build needs --draft until each is quoted.")
    else:
        lines.append("PASS: every figure is traced to its source.")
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
