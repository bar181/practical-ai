#!/usr/bin/env python3
"""check_plan.py PLAN.json [--json] [--strict] [--baseline EARLIER.json]: check a week plan's time arithmetic, and say what fits.

A week plan is the JSON format in references/plan-format.md ("format": "plan-my-week/1"). This script
does the part a language model gets wrong: the hours. It checks that

  - every block sits inside that day's working hours,
  - no block overlaps another block or a fixed commitment,
  - every block names a task that exists,
  - every task is accounted for: its scheduled hours plus its "does not fit" hours equal its estimate,
  - no block for a task falls after the task's due day,
  - no block for a task with a "due_time" ends after that time on its due day,
  - every block for a task with "on" (a task the person gave a day, "payroll Thursday") is on that day,
    and every block for a task with "days" (when someone else is there: "Jess is in Tue and Thu") is on one of them,
  - "week_of" is a Monday,
  - every "does not fit" entry says what happens to it (next week, cut, hand off, drop or ask),
  - with --baseline EARLIER.json (the first plan, or the task list as the person confirmed it): no
    task from the baseline is missing, no estimate is lower than it was there, and no task was added,

and it reports, day by day and for the week, the free hours, the planned hours, the hours left as
buffer and the hours that do not fit. Warnings (not errors): a task marked "must" or due this week
that does not fit, and a buffer smaller than the plan's own "buffer_share" (an error with --strict).

What it cannot know: a task that was never written into "tasks" in the first place. Compare the
task list with the person's own list once, then pass that version as --baseline on every later
round, so a fix cannot drop a task or shrink an estimate to make the week fit.

Exit code 0 when there are no errors, 1 when there are, 2 when the file cannot be read.
Python 3.8 or later, standard library only. Nothing is sent anywhere.
"""
import json
import re
import sys

DAYS = ("mon", "tue", "wed", "thu", "fri", "sat", "sun")
MOVES = ("next week", "cut", "hand off", "drop", "ask")
FORMAT = "plan-my-week/1"
TIME = re.compile(r"^([01]\d|2[0-3]):([0-5]\d)$")
EPS = 0.01


def minutes(value, where, errors):
    """'09:30' -> 570. Records an error and returns None for anything else."""
    if not isinstance(value, str) or not TIME.match(value):
        errors.append(f"{where}: time '{value}' is not HH:MM (24-hour)")
        return None
    h, m = value.split(":")
    return int(h) * 60 + int(m)


def span(item, where, errors):
    """A block or a fixed commitment -> (day, start, end) in minutes, or None if it is malformed."""
    day = item.get("day")
    if day not in DAYS:
        errors.append(f"{where}: day '{day}' is not one of {', '.join(DAYS)}")
        return None
    start = minutes(item.get("start"), where, errors)
    end = minutes(item.get("end"), where, errors)
    if start is None or end is None:
        return None
    if end <= start:
        errors.append(f"{where}: ends at {item.get('end')}, not after it starts at {item.get('start')}")
        return None
    return day, start, end


def working_hours(plan, errors):
    """{day: (start, end) or None}. 'default' applies to Monday to Friday; the weekend is off unless given."""
    given = plan.get("working_hours")
    if not isinstance(given, dict):
        errors.append("working_hours is missing: give 'default' as [\"09:00\", \"17:00\"] and any day that differs")
        given = {}
    out = {}
    for day in DAYS:
        value = given.get(day, given.get("default") if day not in ("sat", "sun") else None)
        if value is None:
            out[day] = None
            continue
        if not (isinstance(value, list) and len(value) == 2):
            errors.append(f"working_hours.{day}: give [start, end], or null for a day off")
            out[day] = None
            continue
        start = minutes(value[0], f"working_hours.{day}", errors)
        end = minutes(value[1], f"working_hours.{day}", errors)
        out[day] = (start, end) if start is not None and end is not None and end > start else None
        if start is not None and end is not None and end <= start:
            errors.append(f"working_hours.{day}: ends before it starts")
    return out


def overlap(a, b):
    return max(0, min(a[1], b[1]) - max(a[0], b[0]))


def hours(mins):
    return round(mins / 60, 2)


def check(plan, baseline=None, strict=False):
    """Returns (errors, warnings, summary). Pure: reads the plan, changes nothing.
    baseline: an earlier plan, or {"tasks": [...]}, whose tasks must all still be here at no fewer hours."""
    errors, warnings = [], []
    if not isinstance(plan, dict):
        return ["the plan is not a JSON object"], [], {}
    if plan.get("format") != FORMAT:
        errors.append(f"format is '{plan.get('format')}', expected '{FORMAT}'")
    work = working_hours(plan, errors)
    week_of = plan.get("week_of")
    try:
        import datetime
        if datetime.date.fromisoformat(str(week_of)).weekday() != 0:
            errors.append(f"week_of {week_of} is not a Monday")
    except ValueError:
        errors.append(f"week_of '{week_of}' is not a date (YYYY-MM-DD)")
    for i, ev in enumerate(plan.get("events") or []):
        if ev.get("day") not in DAYS or not ev.get("title"):
            errors.append(f"events[{i}]: an event with no time needs a day ({', '.join(DAYS)}) and a title")

    tasks = {}
    for i, t in enumerate(plan.get("tasks") or []):
        where = f"tasks[{i}]"
        tid = t.get("id")
        if not tid or tid in tasks:
            errors.append(f"{where}: needs an id that no other task has (got '{tid}')")
            continue
        h = t.get("hours")
        if not isinstance(h, (int, float)) or h <= 0:
            errors.append(f"{where} ({tid}): hours must be a number above 0 (got '{h}')")
            continue
        due = t.get("due")
        if due is not None and due not in DAYS and due != "later":
            errors.append(f"{where} ({tid}): due '{due}' is not a day of this week ({', '.join(DAYS)}), 'later' or null")
        if t.get("days") is not None and (not isinstance(t["days"], list) or not t["days"] or any(d not in DAYS for d in t["days"])):
            errors.append(f"{where} ({tid}): days must be a list of days of this week")
        if t.get("on") is not None and t.get("on") not in DAYS:
            errors.append(f"{where} ({tid}): on '{t.get('on')}' is not a day of this week")
        if t.get("due_time") is not None:
            if due not in DAYS:
                errors.append(f"{where} ({tid}): due_time needs a due day")
            else:
                minutes(t.get("due_time"), f"{where} ({tid}) due_time", errors)
        tasks[tid] = t
    if not tasks:
        errors.append("tasks is empty: a plan needs at least one task")

    fixed = []
    for i, f in enumerate(plan.get("fixed") or []):
        s = span(f, f"fixed[{i}] '{f.get('title', '')}'", errors)
        if s:
            fixed.append((s, f.get("title", "")))

    blocks, scheduled = [], {tid: 0 for tid in tasks}
    for i, b in enumerate(plan.get("blocks") or []):
        label = b.get("task") or b.get("kind", "?")
        where = f"blocks[{i}] {b.get('day')} {b.get('start')}-{b.get('end')} ({label})"
        s = span(b, where, errors)
        if not s:
            continue
        day, start, end = s
        if b.get("kind") == "buffer":
            errors.append(f"{where}: leave buffer time empty; do not add it as a block")
            continue
        tid = b.get("task")
        if tid not in tasks:
            errors.append(f"{where}: task '{tid}' is not in tasks")
            continue
        hrs = work[day]
        if hrs is None:
            errors.append(f"{where}: {day} is not a working day in working_hours")
        elif start < hrs[0] or end > hrs[1]:
            errors.append(f"{where}: outside working hours on {day} ({hhmm(hrs[0])}-{hhmm(hrs[1])})")
        for (fd, fs, fe), title in fixed:
            if fd == day and overlap((start, end), (fs, fe)):
                errors.append(f"{where}: overlaps the fixed commitment '{title}' ({hhmm(fs)}-{hhmm(fe)})")
        for (od, os_, oe), owhere in blocks:
            if od == day and overlap((start, end), (os_, oe)):
                errors.append(f"{where}: overlaps {owhere}")
        due = tasks[tid].get("due")
        if due in DAYS and DAYS.index(day) > DAYS.index(due):
            errors.append(f"{where}: is on {day}, after '{tid}' is due ({due})")
        elif due == day and isinstance(tasks[tid].get("due_time"), str) and TIME.match(tasks[tid]["due_time"]):
            by = minutes(tasks[tid]["due_time"], where, errors)
            if end > by:
                errors.append(f"{where}: ends after '{tid}' is due ({due} {tasks[tid]['due_time']})")
        allowed = tasks[tid].get("days")
        if isinstance(allowed, list) and allowed and day not in allowed:
            errors.append(f"{where}: is on {day}, but '{tid}' can only happen on {', '.join(allowed)}")
        if tasks[tid].get("on") in DAYS and day != tasks[tid]["on"]:
            errors.append(f"{where}: is on {day}, but '{tid}' was given {tasks[tid]['on']}")
        blocks.append(((day, start, end), where))
        scheduled[tid] += end - start

    moved = {tid: 0.0 for tid in tasks}
    for i, d in enumerate(plan.get("does_not_fit") or []):
        tid = d.get("task")
        where = f"does_not_fit[{i}] ({tid})"
        if tid not in tasks:
            errors.append(f"{where}: task '{tid}' is not in tasks")
            continue
        h = d.get("hours")
        if not isinstance(h, (int, float)) or h <= 0:
            errors.append(f"{where}: hours must be a number above 0")
            continue
        if d.get("move") not in MOVES:
            errors.append(f"{where}: move '{d.get('move')}' is not one of: {', '.join(MOVES)}")
        moved[tid] += h
        t = tasks[tid]
        if t.get("must") or t.get("due") in DAYS:
            why = "is marked must" if t.get("must") else f"is due {t.get('due')}"
            warnings.append(f"'{t.get('title', tid)}' {why} and {h:g} h of it does not fit: tell whoever expects it before {t.get('due') or 'the week ends'}")

    for tid, t in tasks.items():
        got = hours(scheduled[tid]) + moved[tid]
        if abs(got - t["hours"]) > EPS:
            errors.append(f"task '{tid}' ({t.get('title', '')}): {t['hours']:g} h estimated, but {hours(scheduled[tid]):g} h scheduled and {moved[tid]:g} h listed as not fitting")

    if baseline is not None:
        base_ids = {b.get("id") for b in (baseline.get("tasks") if isinstance(baseline, dict) else None) or []}
        for tid, t in tasks.items():
            if tid not in base_ids:
                errors.append(f"task '{tid}' ({t.get('title', '')}) is not in the baseline: a task was added. If the person added it, make a new baseline")
        for b in (baseline.get("tasks") if isinstance(baseline, dict) else None) or []:
            bid, bh = b.get("id"), b.get("hours")
            if bid not in tasks:
                errors.append(f"task '{bid}' ({b.get('title', '')}) is in the baseline but not in this plan: a task was dropped")
            elif isinstance(bh, (int, float)) and tasks[bid]["hours"] + EPS < bh:
                errors.append(f"task '{bid}' ({b.get('title', '')}): {tasks[bid]['hours']:g} h here, {bh:g} h in the baseline: an estimate was cut")

    days, total = [], {"working": 0, "fixed": 0, "free": 0, "planned": 0}
    for day in DAYS:
        hrs = work[day]
        if hrs is None:
            continue
        w = hrs[1] - hrs[0]
        busy = sorted((fs, fe) for (fd, fs, fe), _ in fixed if fd == day)
        f = covered(busy, hrs)
        p = sum(e - s for (d, s, e), _ in blocks if d == day)
        free = w - f
        days.append({"day": day, "working": hours(w), "fixed": hours(f), "free": hours(free), "planned": hours(p), "buffer": hours(free - p)})
        for k, v in (("working", w), ("fixed", f), ("free", free), ("planned", p)):
            total[k] += v
    workload = round(sum(t["hours"] for t in tasks.values()), 2)
    not_fit = round(sum(moved.values()), 2)
    summary = {
        "days": days,
        "week": {
            "workload": workload,
            "free": hours(total["free"]),
            "planned": hours(total["planned"]),
            "buffer": hours(total["free"] - total["planned"]),
            "does_not_fit": not_fit,
        },
    }
    share = plan.get("buffer_share")
    if isinstance(share, (int, float)) and total["free"] > 0:
        left = (total["free"] - total["planned"]) / total["free"]
        if left + EPS < share:
            msg = f"buffer is {left:.0%} of free time; the plan asks for at least {share:.0%}. Move another block to 'does not fit'"
            (errors if strict else warnings).append(msg)
    return errors, warnings, summary


def covered(busy, hrs):
    """Minutes of the working window that fixed commitments cover, counting overlaps once."""
    total, cursor = 0, hrs[0]
    for s, e in busy:
        s, e = max(s, cursor, hrs[0]), min(e, hrs[1])
        if e > s:
            total += e - s
            cursor = e
    return total


def hhmm(m):
    return f"{m // 60:02d}:{m % 60:02d}"


def sentence(week):
    return (f"{week['workload']:g} h of tasks, {week['free']:g} h free. "
            f"{week['planned']:g} h planned, {week['buffer']:g} h left as buffer, {week['does_not_fit']:g} h do not fit.")


def main(argv):
    baseline_path = None
    if "--baseline" in argv:
        i = argv.index("--baseline")
        baseline_path = argv[i + 1] if i + 1 < len(argv) else ""
        argv = argv[:i] + argv[i + 2:]
    args = [a for a in argv if not a.startswith("--")]
    if len(args) != 1:
        print(__doc__.strip().splitlines()[0], file=sys.stderr)
        return 2
    try:
        with open(args[0], encoding="utf-8") as fh:
            plan = json.load(fh)
    except (OSError, ValueError) as e:
        print(f"cannot read {args[0]}: {e}", file=sys.stderr)
        return 2
    baseline = None
    if baseline_path is not None:
        try:
            with open(baseline_path, encoding="utf-8") as fh:
                baseline = json.load(fh)
        except (OSError, ValueError) as e:
            print(f"cannot read the baseline {baseline_path}: {e}", file=sys.stderr)
            return 2
    errors, warnings, summary = check(plan, baseline, strict="--strict" in argv)
    if "--json" in argv:
        print(json.dumps({"ok": not errors, "errors": errors, "warnings": warnings, "summary": summary}, indent=2))
    else:
        if summary:
            print(sentence(summary["week"]))
            print("day  free  planned  buffer")
            for d in summary["days"]:
                print(f"{d['day']}  {d['free']:>4g}  {d['planned']:>7g}  {d['buffer']:>6g}")
        for w in warnings:
            print("warning: " + w)
        for e in errors:
            print("error: " + e)
        print("ok" if not errors else f"{len(errors)} error(s)")
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
