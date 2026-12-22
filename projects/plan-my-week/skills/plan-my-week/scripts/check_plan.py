#!/usr/bin/env python3
"""check_plan.py PLAN.json [--json] [--strict] [--baseline EARLIER.json [--new ID,ID]]: check a week plan's time arithmetic, and say what fits.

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
  - musts go in first: a must (marked "must", or due a day this week) that does not fit, while a
    task that is not a must, with no due day and no day of its own, has a block that ends by the
    must's due day and time (and, in a replan, starts after the point), is a warning (an error
    with --strict),
  - musts by due point: a must that does not fit, while a must due later (free to go after the
    first must's due day) has a block that ends by the first must's due day and time, on a day the first must could use,
    is a warning (an error with --strict),
  - no room left empty: a task that does not fit, while the usable spare before its due day and
    time (on its allowed days, in gaps of half an hour or more) is more than the plan's minimum
    spare by half an hour or more for a must (for other work, by an hour, or by all of what slipped
    if that is less), is a warning (an error with --strict): the spare is a floor, not a place to
    park work. A must that slips a quarter hour or more further than it has to, under that half
    hour, is a warning only,
  - spare in the wrong place: a must that does not fit, while usable spare (gaps of half an hour or
    more) sits before its due point and work due later, or not a must, is planned after that point,
    is a warning (an error with --strict): swap them and the week keeps the same spare,
  - a move the person chose ("person_chose": true on a does_not_fit entry: "Sam does payroll this
    week") is theirs: the three rules above do not count it, and with --baseline a fix or replan
    may not add one the baseline did not have (unless the task is named with --new),
  - work that is not a must and needs what the plan's spare cannot give ("needs": "a garage slot"
    on a does_not_fit entry: a place, a clear day, someone who is away; two words at least) is not
    counted by the room-left-empty rule. A must gets no such pass: its spare rules still count it.
    "needs" is always a warning, never passed silently, and with --baseline a whole plan a fix
    cannot add one, or more hours of one, than the baseline had (unless the task is named with --new),
  - every "does not fit" entry says what happens to it (next week, cut, hand off, drop or ask),
  - with --baseline EARLIER.json (the first plan, or the task list as the person confirmed it): no
    task from the baseline is missing, no estimate is lower than it was there, no task's title, due
    day, due time, given day, allowed days or must was changed, no task was added (except the ids
    named with --new, for a replan that adds what came up), and, when the baseline is a whole plan,
    no fixed commitment, working hours or buffer_share was removed, moved or loosened,
  - with "from" (a replan's point, {"day": "wed", "time": "10:00"}): free, planned and spare are
    counted from that point on, and with --baseline no block before it differs from the baseline,

and it reports, day by day and for the week, the free hours, the planned hours, the hours left as
buffer and the hours that do not fit. Warnings (not errors): a task marked "must" or due this week
that does not fit, a field or a key in "working_hours" or "from" the format does not know (a typo
such as "due_tme" or "weds"; an error with --strict, as the schema rejects it), a plan with no
"buffer_share" (the spare is then not checked; an error with --strict), a "buffer_share" above 0 but
below the skill's 0.15 (even by a little) with no "buffer_reason" saying the person chose it (an error with
--strict), spare that is there only
as slivers under half an hour (an error with --strict), and a buffer smaller than the plan's own "buffer_share" of the free time, rounded
up to the half hour as the skill rounds it (an error with --strict).

What it cannot know: a task that was never written into "tasks" in the first place. Compare the
task list with the person's own list once, then pass that version as --baseline on every later
round, so a fix cannot drop a task or shrink an estimate to make the week fit.

Exit code 0 when there are no errors, 1 when there are, 2 when the file cannot be read.
Python 3.8 or later, standard library only. Nothing is sent anywhere.
"""
import json
import math
import re
import sys

DAYS = ("mon", "tue", "wed", "thu", "fri", "sat", "sun")
MOVES = ("next week", "cut", "hand off", "drop", "ask")
FORMAT = "plan-my-week/1"
TIME = re.compile(r"^([01]\d|2[0-3]):([0-5]\d)$")
EPS = 0.01
SKILL_SHARE = 0.15  # the spare the skill keeps unless the person chose another share
KNOWN = {
    "plan": {"format", "week_of", "working_hours", "buffer_share", "buffer_reason", "fixed", "tasks", "blocks", "events", "does_not_fit", "from"},
    "tasks": {"id", "title", "hours", "estimated", "due", "due_time", "on", "days", "must"},
    "fixed": {"day", "start", "end", "title", "assumed"},
    "blocks": {"day", "start", "end", "task", "kind"},
    "events": {"day", "title"},
    "does_not_fit": {"task", "hours", "move", "note", "person_chose", "needs"},
}
RULES = ("title", "due", "due_time", "on", "days", "must")


def number(x):
    """A real number: not a bool, not NaN, not infinite."""
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)


def items(plan, key, errors, warnings, strict=False):
    """plan[key] as a list of objects. Anything else is an error, never a crash. A field the format
    does not know is a warning, or an error with --strict, as the schema rejects it."""
    value = plan.get(key)
    if value is None:
        return []
    if not isinstance(value, list):
        errors.append(f"{key} must be a list (got {type(value).__name__})")
        return []
    out = []
    for i, item in enumerate(value):
        if not isinstance(item, dict):
            errors.append(f"{key}[{i}] must be an object (got {json.dumps(item)})")
            continue
        unknown = sorted(set(item) - KNOWN[key])
        if unknown:
            (errors if strict else warnings).append(f"{key}[{i}]: unknown field(s) {', '.join(unknown)}, ignored. A typo? The format is in references/plan-format.md")
        out.append((i, item))
    return out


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


def check(plan, baseline=None, strict=False, new=None):
    """Returns (errors, warnings, summary). Pure: reads the plan, changes nothing.
    baseline: an earlier plan, or {"tasks": [...]}, whose tasks must all still be here at no fewer
    hours and with the same rules. new: task ids a replan may add (what came up)."""
    errors, warnings = [], []
    if not isinstance(plan, dict):
        return ["the plan is not a JSON object"], [], {}
    unknown = sorted(set(plan) - KNOWN["plan"])
    if unknown:
        (errors if strict else warnings).append(f"unknown top-level field(s) {', '.join(unknown)}, ignored")
    if plan.get("format") != FORMAT:
        errors.append(f"format is '{plan.get('format')}', expected '{FORMAT}'")
    work = working_hours(plan, errors)
    for key, allowed in (("working_hours", set(DAYS) | {"default"}), ("from", {"day", "time"})):
        inner = plan.get(key)
        odd = sorted(set(inner) - allowed) if isinstance(inner, dict) else []
        if odd:  # "weds" would silently leave Wednesday on the default hours
            (errors if strict else warnings).append(
                f"{key}: unknown key(s) {', '.join(odd)}, ignored. Use {', '.join(sorted(allowed))}")
    week_of = plan.get("week_of")
    try:
        import datetime
        if datetime.date.fromisoformat(str(week_of)).weekday() != 0:
            errors.append(f"week_of {week_of} is not a Monday")
    except ValueError:
        errors.append(f"week_of '{week_of}' is not a date (YYYY-MM-DD)")
    point = None
    if plan.get("from") is not None:
        f = plan["from"]
        if isinstance(f, dict) and f.get("day") in DAYS and isinstance(f.get("time"), str) and TIME.match(f["time"]):
            point = (DAYS.index(f["day"]), minutes(f["time"], "from", errors))
        else:
            errors.append('from must be {"day": "mon".."sun", "time": "HH:MM"}: the point a replan starts from')
    for i, ev in items(plan, "events", errors, warnings, strict):
        if ev.get("day") not in DAYS or not ev.get("title"):
            errors.append(f"events[{i}]: an event with no time needs a day ({', '.join(DAYS)}) and a title")

    tasks = {}
    for i, t in items(plan, "tasks", errors, warnings, strict):
        where = f"tasks[{i}]"
        tid = t.get("id")
        if not isinstance(tid, str) or not tid or tid in tasks:
            errors.append(f"{where}: needs an id that no other task has (got '{tid}')")
            continue
        h = t.get("hours")
        if not number(h) or h <= 0:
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
    for i, f in items(plan, "fixed", errors, warnings, strict):
        s = span(f, f"fixed[{i}] '{f.get('title', '')}'", errors)
        if s:
            fixed.append((s, f.get("title", "")))

    blocks, scheduled = [], {tid: 0 for tid in tasks}
    for i, b in items(plan, "blocks", errors, warnings, strict):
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
        if not isinstance(tid, str) or tid not in tasks:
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
        for (od, os_, oe), owhere, _ in blocks:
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
        blocks.append(((day, start, end), where, tid))
        scheduled[tid] += end - start

    moved = {tid: 0.0 for tid in tasks}
    slipped = {tid: 0.0 for tid in tasks}  # moved by the planner, not by the person's own choice
    elsewhere = {tid: 0.0 for tid in tasks}  # of that, what needs something the spare cannot give
    for i, d in items(plan, "does_not_fit", errors, warnings, strict):
        tid = d.get("task")
        where = f"does_not_fit[{i}] ({tid})"
        if not isinstance(tid, str) or tid not in tasks:
            errors.append(f"{where}: task '{tid}' is not in tasks")
            continue
        h = d.get("hours")
        if not number(h) or h <= 0:
            errors.append(f"{where}: hours must be a number above 0")
            continue
        if d.get("move") not in MOVES:
            errors.append(f"{where}: move '{d.get('move')}' is not one of: {', '.join(MOVES)}")
        moved[tid] += h
        chose = d.get("person_chose")
        if chose is not None and not isinstance(chose, bool):
            errors.append(f"{where}: person_chose must be true or false (got {chose!r})")
        elif chose is not True:
            slipped[tid] += h
        needs = d.get("needs")
        if needs is not None and (not isinstance(needs, str) or len(needs.split()) < 2):
            errors.append(f"{where}: needs must say what the work needs, in two words or more: "
                          f"\"a garage slot\", \"a clear day\" (got {needs!r})")
        elif needs is not None and chose is not True:
            if is_must(tasks[tid]):  # a must is never excused: the spare rules still count it
                warnings.append(f"'{tasks[tid].get('title', tid)}': {h:g} h does not fit because it needs {needs.strip()}. "
                                "It is a must, so the spare rules still count it")
            else:
                elsewhere[tid] += h
                warnings.append(f"'{tasks[tid].get('title', tid)}': {h:g} h does not fit because it needs {needs.strip()}. "
                                "The empty-room rule does not count it: check that the spare really cannot give it")
        t = tasks[tid]
        if t.get("must") or t.get("due") in DAYS:
            why = "is marked must" if t.get("must") else f"is due {t.get('due')}"
            warnings.append(f"'{t.get('title', tid)}' {why} and {h:g} h of it does not fit: tell whoever expects it before {t.get('due') or 'the week ends'}")

    for tid, t in tasks.items():
        got = hours(scheduled[tid]) + moved[tid]
        if abs(got - t["hours"]) > EPS:
            errors.append(f"task '{tid}' ({t.get('title', '')}): {t['hours']:g} h estimated, but {hours(scheduled[tid]):g} h scheduled and {moved[tid]:g} h listed as not fitting")

    # Musts first (the skill's fit order): a must that does not fit while a task that is not a must,
    # has no due day this week and no day of its own takes time on or before the must's due day.
    # Then musts by due point (break R6): a must due later may not take an earlier must's time.
    def could_go_later(o, last):
        """Could task o have been placed after day `last`? Not if it was given a day, or if every
        day it can happen on is on or before `last` (a list of all five weekdays is no excuse)."""
        if o.get("on") in DAYS:
            return False
        if isinstance(o.get("days"), list) and o["days"]:
            return any(d in DAYS and DAYS.index(d) > last for d in o["days"])
        return True
    for tid, t in tasks.items():
        if not is_must(t) or slipped[tid] <= EPS:
            continue
        last, by = due_point(t)
        # Only time the must could still have used: a block that ends by the must's due day and time,
        # and, in a replan, starts at or after the point (blocks before it are done and cannot move).
        could = lambda day, start, end: (DAYS.index(day), end) <= (last, by) and \
            not (point and point[1] is not None and (DAYS.index(day), start) < point)
        took = sorted({tasks[o].get("title", o) for (day, start, end), _, o in blocks
                       if o != tid and not is_must(tasks[o]) and could_go_later(tasks[o], last) and could(day, start, end)})
        if took:
            (errors if strict else warnings).append(
                f"'{t.get('title', tid)}' is a must and {slipped[tid]:g} h of it does not fit, while "
                f"{', '.join(repr(x) for x in took)} (not a must, and free to go later) is planned in time it could have had: musts go in first")
        ok_days = allowed_days(t)
        later = sorted({tasks[o].get("title", o) for (day, start, end), _, o in blocks
                        if o != tid and is_must(tasks[o]) and could_go_later(tasks[o], last)
                        and due_point(tasks[o]) > (last, by) and day in ok_days and could(day, start, end)})
        if later:
            (errors if strict else warnings).append(
                f"'{t.get('title', tid)}' is a must and {slipped[tid]:g} h of it does not fit, while "
                f"{', '.join(repr(x) for x in later)} (a must due later) is planned in time it could have had: musts go in by due day")

    if baseline is not None:
        compare_baseline(plan, baseline, tasks, blocks, point, new or (), errors)
        if new and not point:
            warnings.append('--new names added work but the plan has no "from": a replan without a point can rewrite blocks already done')

    days, total, windows = [], {"working": 0, "fixed": 0, "free": 0, "planned": 0, "usable": 0}, {}
    for day in DAYS:
        hrs = work[day]
        if hrs is None:
            continue
        if point and point[1] is not None:  # a replan counts only the time from its point on
            if DAYS.index(day) < point[0]:
                continue
            if DAYS.index(day) == point[0]:
                if point[1] >= hrs[1]:
                    continue
                hrs = (max(hrs[0], point[1]), hrs[1])
        w = hrs[1] - hrs[0]
        busy = sorted((fs, fe) for (fd, fs, fe), _ in fixed if fd == day)
        f = covered(busy, hrs)
        p = sum(overlap((s, e), hrs) for (d, s, e), _, _ in blocks if d == day)
        taken = sorted(busy + [(s, e) for (d, s, e), _, _ in blocks if d == day])
        u = usable_gaps(taken, hrs)
        windows[day] = (hrs, taken)
        free = w - f
        days.append({"day": day, "working": hours(w), "fixed": hours(f), "free": hours(free), "planned": hours(p), "buffer": hours(free - p)})
        days[-1]["usable_buffer"] = hours(u)
        for k, v in (("working", w), ("fixed", f), ("free", free), ("planned", p), ("usable", u)):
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
            "usable_buffer": hours(total["usable"]),
            "does_not_fit": not_fit,
        },
    }
    if point:
        summary["week"]["from"] = plan["from"]
    share = plan.get("buffer_share")
    if share is None:
        (errors if strict else warnings).append("no buffer_share: the spare is not checked. The skill keeps 0.15")
    elif not number(share) or not 0 <= share <= 1:
        errors.append(f"buffer_share must be a number from 0 to 1 (got {share!r})")
    elif share == 0:
        (errors if strict else warnings).append("buffer_share is 0: the plan keeps no spare for surprises. The skill keeps 0.15")
    if number(share) and 0 < share < SKILL_SHARE - 1e-9 and not (isinstance(plan.get("buffer_reason"), str) and plan["buffer_reason"].strip()):
        (errors if strict else warnings).append(
            f"buffer_share is {share:g}, below the skill's {SKILL_SHARE:g}, with no buffer_reason: "
            "a smaller share is the person's choice; record it (\"buffer_reason\": \"set-up says 10%\")")
    if number(share) and 0 < share <= 1 and total["free"] > 0:
        need = min_spare(total["free"], share)
        left = total["free"] - total["planned"]
        summary["week"]["min_buffer"] = hours(need)
        if left < need:
            msg = (f"buffer is {hours(left):g} h; the plan asks for {share:.0%} of {hours(total['free']):g} h free, "
                   f"rounded up to the half hour: {hours(need):g} h. Move another block to 'does not fit'")
            (errors if strict else warnings).append(msg)
        elif total["usable"] < need:
            msg = (f"buffer is {hours(left):g} h, but only {hours(total['usable']):g} h of it is in gaps of half an hour "
                   f"or more; the plan needs {hours(need):g} h. Join the slivers into longer gaps, or move another block")
            (errors if strict else warnings).append(msg)
        # Room left empty (breaks K3 and R8): work slips while usable spare before its due point is
        # more than the plan's minimum by half an hour or more. The spare floor is not a ceiling.
        room_week = total["usable"] - need
        spare_slip = {tid: slipped[tid] - elsewhere[tid] for tid in tasks}  # what the spare could have taken
        for tid, t in tasks.items():
            if spare_slip[tid] <= EPS or room_week < 30:
                continue
            last, by = due_point(t)
            if last >= len(DAYS):  # no due day this week: all of Sunday counts
                last, by = len(DAYS) - 1, 24 * 60
            ok_days = allowed_days(t)
            before = 0
            for day, (hrs, taken) in windows.items():
                i = DAYS.index(day)
                if i > last or day not in ok_days:
                    continue
                for gs, ge in gap_list(taken, hrs):
                    ge = min(ge, by) if i == last else ge
                    if ge - gs >= 30:
                        before += ge - gs
            room = min(room_week, before)
            # A must counts from half an hour. Work that is not a must counts only when the room holds a
            # real block: an hour, or all of what slipped if that is less. Half an hour of a gym session is no plan.
            least = 30 if is_must(t) else max(30, min(60, round(spare_slip[tid] * 60)))
            if room >= least:
                kind = "is a must" if is_must(t) else "is not a must"
                fix = "plan the must into it" if is_must(t) else \
                    'plan it in, or mark the move "person_chose": true if the person chose it'
                (errors if strict else warnings).append(
                    f"'{t.get('title', tid)}' {kind} and {slipped[tid]:g} h of it does not fit, while the week keeps "
                    f"{hours(total['usable']):g} h of usable spare, {hours(room_week):g} h more than the {hours(need):g} h minimum, "
                    f"and {hours(before):g} h of it comes before it is due: {fix}")
        # A small needless slip (round 12): less than the half hour the rule above needs, but a block
        # of at least a quarter hour could still go into one gap before the due point, with the gap's
        # rest still usable (or the gap used whole) and the week's minimum kept. Always a warning: a
        # person may prefer the round figure.
        for tid, t in tasks.items():
            if not is_must(t) or spare_slip[tid] <= EPS or not 0 <= room_week < 30:
                continue
            last, by = due_point(t)
            if last >= len(DAYS):
                last, by = len(DAYS) - 1, 24 * 60
            elif by < 24 * 60:
                by -= 10  # the skill ends a block 10 minutes before a due time, to leave time to send it
            own = {(d, x) for (d, s, e), _, o in blocks if o == tid for x in (s, e)}
            best = 0
            for day, (hrs, taken) in windows.items():
                i = DAYS.index(day)
                if i > last or day not in allowed_days(t):
                    continue
                for gs, ge in gap_list(taken, hrs, 15):
                    if i == last and gs >= by:
                        continue
                    size = ge - gs
                    if size < 30:  # a sliver is no usable spare, so the must's own block may grow into it
                        if (day, gs) in own or ((day, ge) in own and (i < last or ge <= by)):
                            best = max(best, min(size, (min(ge, by) if i == last else ge) - gs, round(spare_slip[tid] * 60)))
                        continue
                    reach = (min(ge, by) if i == last else ge) - gs  # minutes of the gap before the due time
                    best = max(best, min(room_week, size - 30, reach, round(spare_slip[tid] * 60)))
            if best >= 15:
                warnings.append(
                    f"'{t.get('title', tid)}' is a must and {slipped[tid]:g} h of it does not fit, while {best:g} minutes "
                    f"more of it fit before it is due with the {hours(need):g} h minimum spare still kept: slip only what has to")
        # Spare in the wrong place (round 10): a must slips while usable spare sits before its due
        # point and later work, due after it or not a must, is planned after that point. Swapping
        # them keeps the week's spare the same and keeps the earlier must. The rule above cannot see
        # this when the spare is spread across days and no more than the week's minimum.
        for tid, t in tasks.items():
            if not is_must(t) or spare_slip[tid] <= EPS:
                continue
            last, by = due_point(t)
            if last >= len(DAYS):
                continue  # no due day this week: nothing is later than it
            ok_days = allowed_days(t)
            before = 0
            for day, (hrs, taken) in windows.items():
                i = DAYS.index(day)
                if i > last or day not in ok_days:
                    continue
                for gs, ge in gap_list(taken, hrs):
                    ge = min(ge, by) if i == last else ge
                    if ge - gs >= 30:
                        before += ge - gs
            # What giving up that later work would free, counted only as usable spare (gaps of half an
            # hour or more): 20-minute slots between meetings free nothing anyone can use.
            freed, names = {}, set()
            for (day, start, end), _, o in blocks:
                if o == tid or tasks[o].get("on") in DAYS:
                    continue
                if (DAYS.index(day), start) < (last, by):
                    continue  # before the due point: the rules above judge it
                if day not in windows:
                    continue  # before a replan's point
                if is_must(tasks[o]) and due_point(tasks[o]) <= (last, by):
                    continue
                freed.setdefault(day, []).append((start, end))
                names.add(tasks[o].get("title", o))
            after = 0
            for day, spans in freed.items():
                hrs, taken = windows[day]
                rest = list(taken)
                for sp in spans:
                    rest.remove(sp)
                after += usable_gaps(rest, hrs) - usable_gaps(taken, hrs)
            swap = min(before, after, round(spare_slip[tid] * 60))
            if swap >= 30:
                (errors if strict else warnings).append(
                    f"'{t.get('title', tid)}' is a must and {slipped[tid]:g} h of it does not fit, while {hours(before):g} h of "
                    f"usable spare comes before it is due and {', '.join(repr(x) for x in sorted(names))} (due later, or not a must) "
                    f"is planned after: plan the must into that spare and let the later work give, so the week keeps the same spare")
    return errors, warnings, summary


def compare_baseline(plan, baseline, tasks, blocks, point, new, errors):
    """What a fix or a replan must not change. The baseline is an earlier plan, or {"tasks": [...]}."""
    if not isinstance(baseline, dict) or not isinstance(baseline.get("tasks"), list):
        errors.append("the baseline has no tasks list: pass the first plan, or {\"tasks\": [...]}")
        return
    base = {b.get("id"): b for b in baseline["tasks"] if isinstance(b, dict)}
    for tid, t in tasks.items():
        if tid not in base and tid not in new:
            errors.append(f"task '{tid}' ({t.get('title', '')}) is not in the baseline: a task was added. "
                          "If the person added it, name it with --new (a replan) or make a new baseline")
    for bid, b in base.items():
        bh = b.get("hours")
        if bid not in tasks:
            errors.append(f"task '{bid}' ({b.get('title', '')}) is in the baseline but not in this plan: a task was dropped")
            continue
        if number(bh) and tasks[bid]["hours"] + EPS < bh:
            errors.append(f"task '{bid}' ({b.get('title', '')}): {tasks[bid]['hours']:g} h here, {bh:g} h in the baseline: an estimate was cut")
        for rule in RULES:
            if b.get(rule) != tasks[bid].get(rule):
                errors.append(f"task '{bid}': {rule} is {json.dumps(tasks[bid].get(rule))} here, "
                              f"{json.dumps(b.get(rule))} in the baseline: only the person changes a task's {rule}")
    # A move the person chose is theirs: a fix or a replan may not add one (break B12).
    was_chosen = {d.get("task") for d in baseline.get("does_not_fit") or []
                  if isinstance(d, dict) and d.get("person_chose") is True}
    for i, d in enumerate(plan.get("does_not_fit") or []):
        if isinstance(d, dict) and d.get("person_chose") is True and d.get("task") not in was_chosen and d.get("task") not in new:
            errors.append(f"does_not_fit[{i}] ({d.get('task')}): person_chose is not in the baseline: only the person chooses a move. "
                          "If they did, record it in a new baseline, or name the task with --new")
    # Work said to need what the spare cannot give: a fix may not add that to dodge the spare rules.
    if "format" in baseline:
        def needs_hours(entries):
            out = {}
            for d in entries or []:
                if isinstance(d, dict) and d.get("needs") is not None and number(d.get("hours")):
                    out[d.get("task")] = out.get(d.get("task"), 0) + d["hours"]
            return out
        had, has = needs_hours(baseline.get("does_not_fit")), needs_hours(plan.get("does_not_fit"))
        for tid, h in sorted(has.items(), key=lambda x: str(x[0])):
            if tid in new:
                continue
            if tid not in had:
                errors.append(f"task '{tid}': needs is not in the baseline: a fix may not excuse a slip it was asked "
                              "to plan. If the need is real, tell the person, or name the task with --new")
            elif h > had[tid] + EPS:
                errors.append(f"task '{tid}': {h:g} h said to need what the spare cannot give, {had[tid]:g} h in the "
                              "baseline: a fix may not grow it")
    if "format" not in baseline:
        return  # a task list only: nothing more to compare
    key = lambda f: (f.get("day"), f.get("start"), f.get("end"), f.get("title"))
    have = {key(f) for f in plan.get("fixed") or [] if isinstance(f, dict)}
    was = {key(f) for f in baseline.get("fixed") or [] if isinstance(f, dict)}
    named = list(new)  # each title named with --new admits one new commitment, not any number
    for f in plan.get("fixed") or []:
        if isinstance(f, dict) and key(f) not in was and f.get("title") in named:
            named.remove(f.get("title"))
        elif isinstance(f, dict) and key(f) not in was:
            errors.append(f"the fixed commitment '{f.get('title', '')}' ({f.get('day')} {f.get('start')}-{f.get('end')}) "
                          "is not in the baseline: a fix must not invent a meeting. If the person reported it, name its title with --new")
    for f in baseline.get("fixed") or []:
        if isinstance(f, dict) and key(f) not in have:
            errors.append(f"the fixed commitment '{f.get('title', '')}' ({f.get('day')} {f.get('start')}-{f.get('end')}) "
                          "is in the baseline but not here: fixed commitments never move")
    if plan.get("week_of") != baseline.get("week_of"):
        errors.append(f"week_of is {plan.get('week_of')} here, {baseline.get('week_of')} in the baseline: a replan is for the same week")
    ev = lambda p: sorted((e.get("day"), e.get("title")) for e in p.get("events") or [] if isinstance(e, dict))
    for day, title in sorted(set(ev(baseline)) - set(ev(plan))):
        errors.append(f"the event '{title}' ({day}) is in the baseline but not here: a fix must not drop a deadline the person gave")
    if plan.get("working_hours") != baseline.get("working_hours"):
        errors.append("working_hours differ from the baseline: only the person changes their hours")
    bs, ps = baseline.get("buffer_share"), plan.get("buffer_share")
    if number(bs) and (not number(ps) or ps + 1e-9 < bs):
        errors.append(f"buffer_share is {ps!r} here, {bs:g} in the baseline: the spare was cut")
    if point and point[1] is not None:
        # Blocks that started before the replan point are the past: each stays as it was, or, if it
        # was still running at the point, ends at the point (done up to now). Nothing else.
        before = lambda d, s: (DAYS.index(d), s) < point
        cut = lambda d, e: d == DAYS[point[0]] and e > point[1]
        old = {}
        for b in baseline.get("blocks") or []:
            if isinstance(b, dict) and b.get("day") in DAYS and all(isinstance(b.get(k), str) and TIME.match(b[k]) for k in ("start", "end")):
                st, en = (int(b[k][:2]) * 60 + int(b[k][3:]) for k in ("start", "end"))
                if before(b["day"], st):
                    old[(b["day"], st, b.get("task"))] = en
        seen = set()
        for (d, s, e), where, tid in blocks:
            if not before(d, s):
                continue
            en = old.get((d, s, tid))
            if en is not None and (e == en or (cut(d, en) and e == point[1])):
                seen.add((d, s, tid))
                continue
            errors.append(f"{where}: starts before the replan point ({plan['from'].get('day')} {plan['from'].get('time')}) "
                          "and is not the baseline's block, or that block cut at the point: the past cannot be replanned")
        for d, s, tid in sorted(set(old) - seen, key=lambda x: (DAYS.index(x[0]), x[1])):
            errors.append(f"the block {d} {hhmm(s)}-{hhmm(old[(d, s, tid)])} ({tid}) started before the replan point and is gone: "
                          "a block that started counts as done (up to the point); keep it")


def is_must(t):
    """A must: marked so, or due a day this week."""
    return bool(t.get("must")) or t.get("due") in DAYS


def due_point(t):
    """(day index, minute) by which a task must be done; a task with no due day this week is due
    after Sunday, so any must with a due day comes before it."""
    if t.get("due") in DAYS:
        by = 24 * 60
        if isinstance(t.get("due_time"), str) and TIME.match(t["due_time"]):
            by = int(t["due_time"][:2]) * 60 + int(t["due_time"][3:])
        return DAYS.index(t["due"]), by
    return len(DAYS), 0


def allowed_days(t):
    """The days a task can happen on: its given day, its allowed days, or any day."""
    if t.get("on") in DAYS:
        return [t["on"]]
    if isinstance(t.get("days"), list) and t["days"]:
        return t["days"]
    return list(DAYS)


def gap_list(taken, hrs, least=30):
    """The gaps of at least `least` minutes left in the working window, as (start, end) minutes."""
    gaps, cursor = [], hrs[0]
    for s, e in taken:
        s, e = max(s, hrs[0]), min(e, hrs[1])
        if e <= s:
            continue  # outside the working window: the gym at 19:00 is no gap in the day
        if s > cursor and s - cursor >= least:
            gaps.append((cursor, s))
        cursor = max(cursor, e)
    if hrs[1] - cursor >= least:
        gaps.append((cursor, hrs[1]))
    return gaps


def usable_gaps(taken, hrs, least=30):
    """Minutes of the working window left free in gaps of at least `least` minutes. A quarter hour
    between two blocks is not time anyone can use for a surprise."""
    return sum(e - s for s, e in gap_list(taken, hrs, least))


def min_spare(free_minutes, share):
    """The least spare the plan must keep, in minutes: the share of free time rounded up to the half
    hour, as the skill keeps it (step 6). 15% of 26 h is 3.9 h, so 4 h."""
    raw = free_minutes * share
    return -(-int(round(raw * 100)) // 3000) * 30  # ceiling to 30 minutes, without float drift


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
    new = []
    if "--new" in argv:
        i = argv.index("--new")
        new = [x for x in (argv[i + 1] if i + 1 < len(argv) else "").split(",") if x]
        argv = argv[:i] + argv[i + 2:]
    args = [a for a in argv if not a.startswith("--")]
    if len(args) != 1:
        print(__doc__.strip().splitlines()[0], file=sys.stderr)
        return 2
    try:
        with open(args[0], encoding="utf-8") as fh:
            plan = json.load(fh)
    except (OSError, ValueError, RecursionError) as e:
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
    errors, warnings, summary = check(plan, baseline, strict="--strict" in argv, new=new)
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
