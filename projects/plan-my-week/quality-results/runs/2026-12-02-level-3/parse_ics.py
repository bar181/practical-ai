#!/usr/bin/env python3
"""parse_ics.py FIRST.ics UPDATE.ics: written for this test run, not part of the tool.
Checks each file is line-folded iCalendar (CRLF, lines of at most 75 octets, continuation lines
start with a space, BEGIN/END nested, VEVENTs carry UID, DTSTAMP, DTSTART, DTEND after DTSTART,
UIDs unique within a file), then compares the update with the first file: every first-file UID is
in the update (updated or cancelled), SEQUENCE rose, nothing duplicated. Then parses both with the
icalendar package if it is installed."""
import sys
from datetime import datetime


def parse(path):
    raw = open(path, "rb").read()
    problems = []
    if b"\n" in raw.replace(b"\r\n", b""):
        problems.append("a bare LF line ending")
    if not raw.endswith(b"\r\n"):
        problems.append("file does not end with CRLF")
    physical = raw.split(b"\r\n")[:-1]
    for n, line in enumerate(physical, 1):
        if len(line) > 75:
            problems.append(f"line {n} is {len(line)} octets")
    folded = sum(1 for l in physical if l.startswith(b" "))
    logical = []
    for line in physical:
        if line.startswith((b" ", b"\t")):
            if not logical:
                problems.append("file starts with a continuation line")
                continue
            logical[-1] += line[1:]
        else:
            logical.append(line)
    stack, events, cal = [], [], {}
    for l in logical:
        text = l.decode("utf-8")
        name, _, value = text.partition(":")
        if name == "BEGIN":
            stack.append(value)
            if value == "VEVENT":
                events.append({})
        elif name == "END":
            if not stack or stack.pop() != value:
                problems.append(f"END:{value} does not match")
        elif stack and stack[-1] == "VEVENT":
            events[-1][name] = value
        elif stack == ["VCALENDAR"]:
            cal[name] = value
    if stack:
        problems.append(f"unclosed {stack}")
    for k in ("VERSION", "PRODID"):
        if k not in cal:
            problems.append(f"VCALENDAR has no {k}")
    uids = [e.get("UID") for e in events]
    if len(uids) != len(set(uids)):
        problems.append("duplicate UIDs")
    for e in events:
        for k in ("UID", "DTSTAMP", "DTSTART", "DTEND"):
            if k not in e:
                problems.append(f"event {e.get('UID')} has no {k}")
        s = datetime.strptime(e["DTSTART"], "%Y%m%dT%H%M%S")
        f = datetime.strptime(e["DTEND"], "%Y%m%dT%H%M%S")
        if f <= s:
            problems.append(f"event {e['UID']} ends before it starts")
    return events, problems, folded


def main(first_path, update_path):
    ok = True
    first, p1, f1 = parse(first_path)
    update, p2, f2 = parse(update_path)
    for path, ev, probs, folded in ((first_path, first, p1, f1), (update_path, update, p2, f2)):
        print(f"{path}: {len(ev)} events, {folded} folded continuation lines, "
              f"{'valid' if not probs else 'PROBLEMS: ' + '; '.join(probs)}")
        ok &= not probs
    a = {e["UID"]: e for e in first}
    b = {e["UID"]: e for e in update}
    missing = sorted(set(a) - set(b))
    print(f"first-file UIDs missing from the update (would stay stale): {missing or 'none'}")
    ok &= not missing
    cancelled = sorted(u for u, e in b.items() if e.get("STATUS") == "CANCELLED")
    moved = sorted(u for u in set(a) & set(b) if b[u].get("STATUS") != "CANCELLED"
                   and (a[u]["DTSTART"], a[u]["DTEND"]) != (b[u]["DTSTART"], b[u]["DTEND"]))
    same = sorted(u for u in set(a) & set(b) if b[u].get("STATUS") != "CANCELLED" and u not in moved)
    new = sorted(set(b) - set(a))
    print(f"cancelled (same UID as the first file): {cancelled}")
    print(f"moved (same UID, new times): {[(u, a[u]['DTSTART'] + '-' + a[u]['DTEND'][9:], b[u]['DTSTART'] + '-' + b[u]['DTEND'][9:]) for u in moved]}")
    print(f"unchanged: {len(same)}; new: {new}")
    rose = all(int(b[u]["SEQUENCE"]) > int(a[u]["SEQUENCE"]) for u in set(a) & set(b))
    print(f"SEQUENCE rose on every carried-over UID: {rose}")
    ok &= rose and all(u in a for u in cancelled)
    # a calendar time slot held by two live events would mean a duplicate, not an update
    live = [e for e in update if e.get("STATUS") != "CANCELLED"]
    slots = [(e["DTSTART"], e["DTEND"]) for e in live]
    print(f"live events sharing a slot in the update: {len(slots) - len(set(slots))}")
    try:
        import icalendar
        for path in (first_path, update_path):
            cal = icalendar.Calendar.from_ical(open(path, "rb").read())
            evs = cal.walk("VEVENT")
            print(f"icalendar {icalendar.__version__} parses {path}: {len(evs)} VEVENTs, "
                  f"{sum(1 for e in evs if str(e.get('STATUS', '')) == 'CANCELLED')} cancelled, "
                  f"floating times: {all(e.decoded('DTSTART').tzinfo is None for e in evs)}")
    except ImportError:
        print("icalendar not installed; own parser only")
    print("ALL CHECKS PASS" if ok else "SOME CHECKS FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:3]))
