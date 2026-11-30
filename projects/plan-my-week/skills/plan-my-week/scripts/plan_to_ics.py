#!/usr/bin/env python3
"""plan_to_ics.py PLAN.json [--fixed] [--stamp 20261207T080000Z] > week.ics

Turns a week plan's blocks into a calendar file (iCalendar, RFC 5545) that the person imports into
their own calendar. It writes a file; it sends nothing and connects to nothing. Importing is the
person's choice.

  --fixed   also include the fixed commitments (leave it off if they are already in the calendar)
  --stamp   the DTSTAMP to write, for a file that is the same on every run; default: now, in UTC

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


def to_ics(plan, with_fixed=False, stamp=None):
    monday = dt.date.fromisoformat(plan["week_of"])
    if monday.weekday() != 0:
        raise ValueError(f"week_of {plan['week_of']} is not a Monday")
    stamp = stamp or dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    titles = {t["id"]: t.get("title", t["id"]) for t in plan.get("tasks", [])}
    # Event IDs stay the same when a block moves (the task and its block number, or the fixed item's
    # number), so importing a replan's file updates the events rather than adding copies.
    seen, events = {}, []
    for b in plan.get("blocks", []):
        n = seen[b.get("task")] = seen.get(b.get("task"), 0) + 1
        events.append((b, titles.get(b.get("task"), b.get("task", "Block")), f"{b.get('task')}-{n}"))
    if with_fixed:
        events += [(f, f.get("title", "Fixed"), f"fixed-{k + 1}") for k, f in enumerate(plan.get("fixed", []))]
    events.sort(key=lambda e: (DAYS.index(e[0]["day"]), e[0]["start"]))
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Practical AI//plan-my-week 1//EN", "CALSCALE:GREGORIAN"]
    for item, title, key in events:
        date = monday + dt.timedelta(days=DAYS.index(item["day"]))
        d = date.strftime("%Y%m%d")
        start, end = item["start"].replace(":", ""), item["end"].replace(":", "")
        uid = f"{plan['week_of']}-{key}@plan-my-week"
        lines += [
            "BEGIN:VEVENT",
            f"UID:{uid}",
            f"DTSTAMP:{stamp}",
            f"DTSTART:{d}T{start}00",
            f"DTEND:{d}T{end}00",
            f"SUMMARY:{escape(title)}",
            f"CATEGORIES:{'Fixed commitment' if key.startswith('fixed-') else 'Planned work'}",
            "END:VEVENT",
        ]
    lines.append("END:VCALENDAR")
    return "\r\n".join(fold(l) for l in lines) + "\r\n"


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    stamp = None
    if "--stamp" in argv:
        i = argv.index("--stamp")
        stamp = argv[i + 1] if i + 1 < len(argv) else None
        args = [a for a in args if a != stamp]
    if len(args) != 1:
        print(__doc__.strip().splitlines()[0], file=sys.stderr)
        return 2
    try:
        with open(args[0], encoding="utf-8") as fh:
            plan = json.load(fh)
        sys.stdout.write(to_ics(plan, "--fixed" in argv, stamp))
    except (OSError, ValueError, KeyError) as e:
        print(f"cannot convert {args[0]}: {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
