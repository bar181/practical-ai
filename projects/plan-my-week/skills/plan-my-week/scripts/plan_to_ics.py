#!/usr/bin/env python3
"""plan_to_ics.py PLAN.json [--fixed] [--tz Europe/London] [--stamp 20261207T080000Z] [--sequence N] [--previous EARLIER.ics|.json] > week.ics

Turns a week plan's blocks into a calendar file (iCalendar, RFC 5545) that the person imports into
their own calendar. It writes a file; it sends nothing and connects to nothing. Importing is the
person's choice.

  --fixed   also include the fixed commitments (leave it off if they are already in the calendar)
  --tz ZONE the person's time zone, an IANA name such as Europe/London or America/New_York; each
            time is read as local time there and written in UTC ("Z"), so the events land at the
            right hour in a calendar set to any zone. A block at a local time the clocks skip or
            repeat is refused, not guessed. Needs Python 3.9 or later and the time zone
            database (on Windows: pip install tzdata). Leave it off for floating times
  --stamp   the DTSTAMP to write, for a file that is the same on every run; default: now, in UTC
  --sequence N
            the SEQUENCE to write on every event: 0 for the first plan, one more for each replan, so a
            calendar that keeps the earlier import treats the new times as an update; default 0, or
            1 with --previous EARLIER.json, or one more than the file's with --previous EARLIER.ics
  --previous EARLIER.ics or EARLIER.json
            what this plan replaces: best, the calendar file the person last imported, whose SEQUENCE
            is then raised by one for you; or the earlier plan. Each of its events that this plan no
            longer has is written as cancelled (STATUS:CANCELLED, same ID), so a shorter replan
            leaves no stale blocks. Fixed commitments in it are left alone without --fixed.
            Whether a calendar app applies a cancelled event on import varies by app; check yours

Without --tz, times are written as local "floating" times (no time zone), so 09:00 stays 09:00
wherever the calendar is. The file has no METHOD: it is a plain calendar to import, not a
scheduling message (METHOD:PUBLISH would need an ORGANIZER under RFC 5546, which a plan does not
have). The dates come from "week_of", the Monday of the plan's week. Run check_plan.py first:
this script converts, it does not check.
Python 3.8 or later (3.9 for --tz), standard library only.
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
        # "fixed-" is kept for commitments, so a task whose own id starts that way is marked as a task.
        mark = "task-" if str(b.get("task")).startswith("fixed") else ""
        events.append((b, titles.get(b.get("task"), b.get("task", "Block")), f"{mark}{b.get('task')}-{n}"))
    if with_fixed:
        events += [(f, f.get("title", "Fixed"), f"fixed-{k + 1}") for k, f in enumerate(plan.get("fixed", []))]
    events.sort(key=lambda e: (DAYS.index(e[0]["day"]), e[0]["start"]))
    return events


def zone_of(name):
    """The time zone named, or a ValueError that says what to do."""
    try:
        from zoneinfo import ZoneInfo, ZoneInfoNotFoundError
    except ImportError:
        raise ValueError("--tz needs Python 3.9 or later; leave it off for floating times")
    try:
        return ZoneInfo(name)
    except (ZoneInfoNotFoundError, ValueError):
        raise ValueError(f"--tz '{name}' is not a time zone name such as Europe/London (on Windows: pip install tzdata)")


def stamp_of(day, clock, tz):
    """'20261207T090000' floating, or the same local time in UTC with a Z when a zone is given. A
    local time that the clocks skip, or that happens twice, is refused rather than guessed."""
    local = dt.datetime.combine(day, dt.time.fromisoformat(clock))
    if tz is None:
        return local.strftime("%Y%m%dT%H%M%S")
    first, second = (local.replace(tzinfo=tz, fold=f) for f in (0, 1))
    if first.utcoffset() != second.utcoffset():
        back = first.astimezone(dt.timezone.utc).astimezone(tz).replace(tzinfo=None)
        why = "happens twice" if back == local else "does not exist"
        raise ValueError(f"{local:%Y-%m-%d %H:%M} {why} in {tz.key}: the clocks change then. Move the block, "
                         "or leave --tz off for floating times")
    return first.astimezone(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")


def vevent(plan, monday, item, title, key, stamp, sequence, cancelled=False, tz=None):
    day = monday + dt.timedelta(days=DAYS.index(item["day"]))
    return [
        "BEGIN:VEVENT",
        f"UID:{plan['week_of']}-{key}@plan-my-week",
        f"DTSTAMP:{stamp}",
        f"SEQUENCE:{sequence}",
        f"DTSTART:{stamp_of(day, item['start'], tz)}",
        f"DTEND:{stamp_of(day, item['end'], tz)}",
        f"SUMMARY:{escape(title)}",
        f"CATEGORIES:{'Fixed commitment' if key.startswith('fixed-') else 'Planned work'}",
    ] + (["STATUS:CANCELLED"] if cancelled else []) + ["END:VEVENT"]


def read_ics(text, week_of):
    """(highest SEQUENCE, {key: its event's lines}) from a file this script wrote earlier."""
    lines = text.replace("\r\r\n", "\n").replace("\r\n", "\n").replace("\n ", "").split("\n")
    events, current, top = {}, None, 0
    for line in lines:
        if line == "BEGIN:VEVENT":
            current = []
        elif line == "END:VEVENT" and current is not None:
            fields = dict(l.split(":", 1) for l in current if ":" in l)
            uid = fields.get("UID", "")
            if not uid.endswith("@plan-my-week"):
                raise ValueError(f"--previous holds an event this script did not write (UID '{uid}')")
            if not uid.startswith(f"{week_of}-"):
                raise ValueError("--previous must be a calendar file for the same week")
            top = max(top, int(fields.get("SEQUENCE", 0)))
            events[uid[len(week_of) + 1:-len("@plan-my-week")]] = current
            current = None
        elif current is not None:
            current.append(line)
    if not events:
        raise ValueError("--previous is a calendar file with no events")
    return top, events


def to_ics(plan, with_fixed=False, stamp=None, sequence=None, previous=None, tz=None):
    monday = monday_of(plan)
    zone = zone_of(tz) if tz else None
    earlier = None
    if isinstance(previous, str):  # the text of the last calendar file, not a plan
        top, earlier = read_ics(previous, plan["week_of"])
        if sequence is None:
            sequence = top + 1
        elif sequence <= top:
            raise ValueError(f"--sequence {sequence} is not above the earlier file's {top}: a calendar would ignore the update")
        previous = None
    stamp = stamp or dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    if sequence is None:
        sequence = 1 if previous else 0
    events = events_of(plan, with_fixed)
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Practical AI//plan-my-week 1//EN", "CALSCALE:GREGORIAN"]
    for item, title, key in events:
        lines += vevent(plan, monday, item, title, key, stamp, sequence, tz=zone)
    if previous:
        if previous.get("week_of") != plan["week_of"]:
            raise ValueError("--previous must be a plan for the same week")
        kept = {key for _, _, key in events}
        for item, title, key in events_of(previous, with_fixed):
            if key not in kept:
                lines += vevent(previous, monday, item, title, key, stamp, sequence, cancelled=True, tz=zone)
    if earlier:
        kept = {key for _, _, key in events}
        for key, old in earlier.items():
            if key in kept or (key.startswith("fixed-") and not with_fixed):
                continue
            same = [l for l in old if not l.startswith(("DTSTAMP:", "SEQUENCE:", "STATUS:"))]
            lines += ["BEGIN:VEVENT", same[0], f"DTSTAMP:{stamp}", f"SEQUENCE:{sequence}"] + same[1:] + \
                     ["STATUS:CANCELLED", "END:VEVENT"]
    lines.append("END:VCALENDAR")
    return "\r\n".join(fold(l) for l in lines) + "\r\n"


def main(argv):
    opts, args, i = {}, [], 0
    while i < len(argv):
        a = argv[i]
        if a in ("--stamp", "--sequence", "--previous", "--tz"):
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
            with open(opts["--previous"], encoding="utf-8", newline="") as fh:
                text = fh.read()
            if not text.strip():
                raise ValueError(f"{opts['--previous']} is empty. Write the new file under another name: "
                                 "sending the output to the --previous file empties it first")
            previous = text if text.lstrip("\ufeff").startswith("BEGIN:VCALENDAR") else json.loads(text)
        sequence = int(opts["--sequence"]) if "--sequence" in opts else None
        ics = to_ics(plan, "--fixed" in argv, opts.get("--stamp"), sequence, previous, opts.get("--tz"))
        sys.stdout.buffer.write(ics.encode("utf-8"))  # bytes, so Windows does not turn \r\n into \r\r\n
    except (OSError, ValueError, KeyError) as e:
        print(f"cannot convert {args[0]}: {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
