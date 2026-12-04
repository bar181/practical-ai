#!/usr/bin/env python3
"""plan_to_ics.py PLAN.json [--fixed] [--stamp 20261207T080000Z] [--sequence N] [--previous EARLIER.json] > week.ics

Turns a week plan's blocks into a calendar file (iCalendar, RFC 5545) that the person imports into
their own calendar. It writes a file; it sends nothing and connects to nothing. Importing is the
person's choice.

  --fixed   also include the fixed commitments (leave it off if they are already in the calendar)
  --stamp   the DTSTAMP to write, for a file that is the same on every run; default: now, in UTC
  --sequence N
            the SEQUENCE to write on every event: 0 for the first plan, one more for each replan, so a
            calendar that keeps the earlier import treats the new times as an update; default 0, or
            1 with --previous
  --previous EARLIER.json
            the plan this one replaces; each of its events that this plan no longer has is written
            as cancelled (STATUS:CANCELLED, same ID), so a shorter replan leaves no stale blocks.
            Whether a calendar app applies a cancelled event on import varies by app; check yours

Times are written as local "floating" times (no time zone), so 09:00 stays 09:00 wherever the
calendar is. The dates come from "week_of", the Monday of the plan's week. Run check_plan.py first:
this script converts, it does not check.
Python 3.8 or later, standard library only.
"""
import datetime as dt
import json
import sys

DAYS = ("mon", "tue", "wed", "thu", "fri", "sat", "sun")


def escape(text):
    return str(text).replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\n", "\\n")


def fold(line):
    """Lines longer than 75 octets continue on the next line after a space (RFC 5545, 3.1)."""
    raw, out = line.encode("utf-8"), []
    while len(raw) > 75:
        cut = 75 if not out else 74
        while cut and (raw[cut] & 0xC0) == 0x80:  # never split a UTF-8 character
            cut -= 1
        out.append(raw[:cut].decode("utf-8"))
        raw = raw[cut:]
    out.append(raw.decode("utf-8"))
    return "\r\n ".join(out)


def monday_of(plan):
    monday = dt.date.fromisoformat(plan["week_of"])
    if monday.weekday() != 0:
        raise ValueError(f"week_of {plan['week_of']} is not a Monday")
    return monday


def events_of(plan, with_fixed=False):
    """[(item, title, key)] sorted by day and start. Event IDs stay the same when a block moves (the
    task and its block number, or the fixed item's number), so importing a replan's file updates the
    events rather than adding copies."""
    titles = {t["id"]: t.get("title", t["id"]) for t in plan.get("tasks", [])}
    seen, events = {}, []
    for b in plan.get("blocks", []):
        n = seen[b.get("task")] = seen.get(b.get("task"), 0) + 1
        events.append((b, titles.get(b.get("task"), b.get("task", "Block")), f"{b.get('task')}-{n}"))
    if with_fixed:
        events += [(f, f.get("title", "Fixed"), f"fixed-{k + 1}") for k, f in enumerate(plan.get("fixed", []))]
    events.sort(key=lambda e: (DAYS.index(e[0]["day"]), e[0]["start"]))
    return events


def vevent(plan, monday, item, title, key, stamp, sequence, cancelled=False):
    d = (monday + dt.timedelta(days=DAYS.index(item["day"]))).strftime("%Y%m%d")
    start, end = item["start"].replace(":", ""), item["end"].replace(":", "")
    return [
        "BEGIN:VEVENT",
        f"UID:{plan['week_of']}-{key}@plan-my-week",
        f"DTSTAMP:{stamp}",
        f"SEQUENCE:{sequence}",
        f"DTSTART:{d}T{start}00",
        f"DTEND:{d}T{end}00",
        f"SUMMARY:{escape(title)}",
        f"CATEGORIES:{'Fixed commitment' if key.startswith('fixed-') else 'Planned work'}",
    ] + (["STATUS:CANCELLED"] if cancelled else []) + ["END:VEVENT"]


def to_ics(plan, with_fixed=False, stamp=None, sequence=None, previous=None):
    monday = monday_of(plan)
    stamp = stamp or dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    if sequence is None:
        sequence = 1 if previous else 0
    events = events_of(plan, with_fixed)
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Practical AI//plan-my-week 1//EN", "CALSCALE:GREGORIAN"]
    for item, title, key in events:
        lines += vevent(plan, monday, item, title, key, stamp, sequence)
    if previous:
        if previous.get("week_of") != plan["week_of"]:
            raise ValueError("--previous must be a plan for the same week")
        kept = {key for _, _, key in events}
        for item, title, key in events_of(previous, with_fixed):
            if key not in kept:
                lines += vevent(previous, monday, item, title, key, stamp, sequence, cancelled=True)
    lines.append("END:VCALENDAR")
    return "\r\n".join(fold(l) for l in lines) + "\r\n"


def main(argv):
    opts, args, i = {}, [], 0
    while i < len(argv):
        a = argv[i]
        if a in ("--stamp", "--sequence", "--previous"):
            if i + 1 >= len(argv):
                print(f"{a} needs a value", file=sys.stderr)
                return 2
            opts[a], i = argv[i + 1], i + 2
            continue
        if not a.startswith("--"):
            args.append(a)
        i += 1
    if len(args) != 1:
        print(__doc__.strip().splitlines()[0], file=sys.stderr)
        return 2
    try:
        with open(args[0], encoding="utf-8") as fh:
            plan = json.load(fh)
        previous = None
        if "--previous" in opts:
            with open(opts["--previous"], encoding="utf-8") as fh:
                previous = json.load(fh)
        sequence = int(opts["--sequence"]) if "--sequence" in opts else None
        sys.stdout.write(to_ics(plan, "--fixed" in argv, opts.get("--stamp"), sequence, previous))
    except (OSError, ValueError, KeyError) as e:
        print(f"cannot convert {args[0]}: {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
