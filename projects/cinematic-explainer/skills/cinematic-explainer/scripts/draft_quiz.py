#!/usr/bin/env python3
"""Draft a check-yourself quiz from a journey's own facts.

For each stop whose headline (measure) holds exactly one figure, it writes one question whose
right answer is that headline (bounds such as "at least 14" and a figure of 1 are skipped and
named, since a weaker wrong answer would also be true or the words would need changing), and two
wrong answers by a fixed rule. First, the figures of other stops in the same unit (the mix-ups a
newcomer makes: "45 minutes" is the repair, not the check-in). Then, if fewer than two, the figure
halved and doubled, rounded to look like a real figure. A wrong answer that the stop's facts
support is never used, so no reader is marked wrong for a true answer. The right answer is first, second and last in turn, so it is never mostly in one place.

Every drafted question is then run through check_journey.py's rule J11; any that fails is dropped
and named. The output is the journey's "quiz" list as JSON: read it, reword the asks in the
voice of the journey, and paste it into journey.json. The same journey gives the same quiz every
time.

Usage:
  python3 draft_quiz.py journey.json            # the quiz list, as JSON
  python3 draft_quiz.py journey.json --max 5    # at most five questions
  python3 draft_quiz.py journey.json --write    # put the quiz into journey.json (replaces any quiz)

Standard library only. Written for Python 3.9 or later; run on 3.13.
"""
from __future__ import annotations

import argparse
import copy
import json
import math
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from check_journey import BOUNDS, FIGURE, SUPERSCRIPT, check, numbers  # noqa: E402


def nice(x: float, like: str) -> str:
    """x rounded to look like the figure it replaces: whole numbers stay whole, and big numbers
    keep two significant figures."""
    decimals = len(like.split(".")[1]) if "." in like else 0
    if decimals:
        return f"{x:.{decimals}f}"
    if x >= 100:
        step = 10 ** (int(math.log10(x)) - 1)
        x = round(x / step) * step
    return str(max(1, int(round(x))))


def variants(raw: str, percent: bool = False) -> list[str]:
    value = float(raw.replace(",", ""))
    out = []
    for factor in (0.5, 2, 3, 1 / 3):
        out.append(nice(value * factor, raw))
    out.append(nice(value + 1, raw))
    seen, unique = {raw.replace(",", "")}, []
    for v in out:
        # "1" would need the words around it changed ("1 hour"), and a share cannot pass 100%.
        if v in ("0", "1") or (percent and float(v) > 100):
            continue
        if v not in seen:
            seen.add(v)
            unique.append(v)
    return unique


def unit_of(measure: str, match) -> str:
    words = re.findall(r"[a-z]+", measure[match.end():].lower())
    return words[0] if words else ""


def draft(journey: dict, base: Path, limit: int = 10) -> tuple[list[dict], list[str]]:
    stops_only = {k: v for k, v in journey.items() if k != "quiz"}
    verdict = check(stops_only, base)
    if not verdict["ok"]:
        first = verdict["errors"][0]
        raise ValueError(f"the journey does not pass check_journey.py ({len(verdict['errors'])} error(s); first: "
                         f"{first['rule']} {first['stop'] or ''} {first['message']}); fix it before drafting a quiz")
    quiz, dropped = [], []
    # Every stop's headline figure and its unit, for wrong answers drawn from other stops.
    elsewhere = []
    for other in journey.get("stops", []):
        found = [m for m in FIGURE.finditer(str(other.get("measure", ""))) if m.group(1)]
        if len(found) == 1:
            elsewhere.append((other.get("id"), found[0].group(1), unit_of(str(other.get("measure", "")), found[0])))
    for index, stop in enumerate(journey.get("stops", [])):
        measure = str(stop.get("measure", ""))
        matches = list(FIGURE.finditer(measure.translate(SUPERSCRIPT)))
        figures = [m for m in matches if m.group(1)]
        name = stop.get("id")
        if not figures:
            dropped.append(f"{name}: its headline has no figure; write a question in words by hand")
            continue
        if len(matches) != 1 or len(figures) != 1 or measure.translate(SUPERSCRIPT) != measure:
            dropped.append(f"{name}: its headline has more than one figure; write this question by hand")
            continue
        if BOUNDS.search(measure):
            dropped.append(f"{name}: '{measure}' is a bound (at least, under, within...), where a weaker wrong answer is also true; ask for the exact figure by hand")
            continue
        m = figures[0]
        raw = m.group(1)
        if raw == "1":
            dropped.append(f"{name}: a figure of 1 needs its words changed for other figures; write this question by hand")
            continue
        if len(quiz) >= limit:
            dropped.append(f"{name}: past --max {limit}")
            continue
        backed = set()
        for fact in stop.get("facts") or []:
            backed.update(numbers(fact.get("says", "")))
        wrong = []
        unit = unit_of(measure, m)
        mixups = sorted({v for sid, v, u in elsewhere if sid != name and u and u == unit and v.replace(",", "") != raw.replace(",", "")},
                        key=lambda v: abs(float(v.replace(",", "")) - float(raw.replace(",", ""))))
        for v in mixups + variants(raw, percent=bool(m.group(2)) and "%" in (m.group(2) or "") + measure):
            candidate = measure[:m.start(1)] + v + measure[m.end(1):]
            if not all(n in backed for n in numbers(candidate)):
                wrong.append(candidate)
            if len(wrong) == 2:
                break
        if len(wrong) < 2:
            dropped.append(f"{stop.get('id')}: could not make two wrong answers")
            continue
        choices = sorted(wrong, key=lambda c: float(re.search(r"\d[\d,]*(?:\.\d+)?", c).group(0).replace(",", "")))
        position = len(quiz) % 3  # first, second, last in turn
        choices.insert(position, measure)
        question = {"stop": stop.get("id"), "ask": f"{stop.get('name')}: which is right?",
                    "choices": choices, "answer": position}
        trial = copy.deepcopy(journey)
        trial["quiz"] = [question]
        result = check(trial, base)
        problems = [e["message"] for e in result["errors"] if e["rule"] == "J11"]
        if problems:
            dropped.append(f"{stop.get('id')}: {problems[0]}")
            continue
        quiz.append(question)
    return quiz, dropped


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Draft a check-yourself quiz from a journey's own facts.")
    parser.add_argument("journey", type=Path, help="the journey file, journey.json")
    parser.add_argument("--max", type=int, default=10, help="most questions to draft (default 10)")
    parser.add_argument("--write", action="store_true", help="write the quiz into the journey file")
    args = parser.parse_args(argv)
    try:
        journey = json.loads(args.journey.read_text(encoding="utf-8"))
        quiz, dropped = draft(journey, args.journey.parent, args.max)
    except (OSError, json.JSONDecodeError, ValueError) as e:
        print(f"Cannot draft a quiz from {args.journey}: {e}", file=sys.stderr)
        return 2
    for line in dropped:
        print(f"Skipped {line}", file=sys.stderr)
    if args.write:
        journey["quiz"] = quiz
        args.journey.write_text(json.dumps(journey, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote {len(quiz)} question(s) into {args.journey}. Reword the asks, then run check_journey.py.", file=sys.stderr)
    else:
        print(json.dumps(quiz, indent=2, ensure_ascii=False))
    return 0 if quiz else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
