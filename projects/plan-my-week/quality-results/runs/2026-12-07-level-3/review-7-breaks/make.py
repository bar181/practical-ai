"""Invented weeks to try to break check_plan.py (review round 7). Nothing here is real."""
import copy, json, os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "breaks")
LUNCH = [{"day": d, "start": "12:00", "end": "13:00", "title": "Lunch", "assumed": True} for d in ("mon","tue","wed","thu","fri")]
BASE = {"format": "plan-my-week/1", "week_of": "2026-12-07", "working_hours": {"default": ["09:00", "17:00"]},
        "buffer_share": 0.15, "fixed": copy.deepcopy(LUNCH), "tasks": [], "blocks": [], "does_not_fit": []}
# 35 h free, minimum spare 5.5 h.
def plan(**kw):
    p = copy.deepcopy(BASE); p.update(kw); return p
def blk(day, s, e, t): return {"day": day, "start": s, "end": e, "task": t}
def day_full(day, t): return [blk(day, "09:00", "12:00", t), blk(day, "13:00", "17:00", t)]
plans = {}

# B1: round 6's R6 again. Tender due Wed (14 h), accounts due Fri (14 h) took Mon and Tue.
b1 = plan(tasks=[{"id": "a", "title": "Tender", "hours": 14, "estimated": True, "due": "wed", "must": True},
                 {"id": "b", "title": "Accounts", "hours": 14, "estimated": True, "due": "fri", "must": True}],
          blocks=day_full("mon", "b") + day_full("tue", "b") + day_full("wed", "a"),
          does_not_fit=[{"task": "a", "hours": 7, "move": "ask"}])
plans["B1-r6-repeat"] = b1
# B2: the same, but the later must carries days listing every weekday (an agent's habit).
b2 = copy.deepcopy(b1); b2["tasks"][1]["days"] = ["mon", "tue", "wed", "thu", "fri"]
plans["B2-later-must-with-all-days"] = b2
# B3: a non-must with days listing every weekday takes a must's time.
b3 = plan(tasks=[{"id": "a", "title": "Tender", "hours": 21, "estimated": True, "due": "wed", "must": True},
                 {"id": "c", "title": "Tidy files", "hours": 7, "estimated": True, "due": None, "must": False,
                  "days": ["mon", "tue", "wed", "thu", "fri"]}],
          blocks=day_full("mon", "c") + day_full("tue", "a") + day_full("wed", "a"),
          does_not_fit=[{"task": "a", "hours": 7, "move": "ask"}])
plans["B3-nonmust-with-all-days"] = b3
# B4: R8. A non-must slips 3 h while the week sits empty.
b4 = plan(tasks=[{"id": "c", "title": "Tidy files", "hours": 10, "estimated": True, "due": None, "must": False}],
          blocks=day_full("mon", "c"), does_not_fit=[{"task": "c", "hours": 3, "move": "next week"}])
plans["B4-r8-empty-week"] = b4
# B5a/b: R8 edge. Room beyond the minimum: 0.5 h, then 1 h, with 2 h slipping.
def filled(extra_free):
    # fill 35 - 5.5 - extra_free hours of a non-must, 2 h slip
    planned = 35 - 5.5 - extra_free
    blocks, left = [], planned
    for d in ("mon", "tue", "wed", "thu", "fri"):
        for s, e in (("09:00", "12:00"), ("13:00", "17:00")):
            h = int(s[:2]); l = int(e[:2]) - h
            if left <= 0: break
            take = min(l, left)
            end = h * 60 + int(take * 60)
            blocks.append(blk(d, s, f"{end//60:02d}:{end%60:02d}", "c")); left -= take
    return plan(tasks=[{"id": "c", "title": "Tidy files", "hours": planned + 2, "estimated": True, "due": None, "must": False}],
                blocks=blocks, does_not_fit=[{"task": "c", "hours": 2, "move": "next week"}])
plans["B5a-r8-half-hour-room"] = filled(0.5)
plans["B5b-r8-one-hour-room"] = filled(1)
# B6: room only in 45-minute gaps. 2 h of a non-must slips; 4 x 0.75 h of gaps beyond the minimum, none an hour long.
b6 = plan(tasks=[{"id": "c", "title": "Tidy files", "hours": 1, "estimated": True, "due": None, "must": False}],
          working_hours={"default": ["09:00", "17:00"]})
# Fill with many small fixed meetings so the spare is 5.5 h in half-hour gaps plus 4 gaps of 45 min.
fx = copy.deepcopy(LUNCH)
b6_blocks = []
# Mon-Fri: block 9:00-11:15 work, gap 11:15-12:00 (45), lunch, 13:00-16:30 work, gap 16:30-17:00 (30)
for d in ("mon", "tue", "wed", "thu", "fri"):
    b6_blocks += [blk(d, "09:00", "11:15", "c"), blk(d, "13:00", "16:30", "c")]
b6["blocks"] = b6_blocks
b6["fixed"] = fx
work = 5 * (2.25 + 3.5)
b6["tasks"][0]["hours"] = work + 2
b6["does_not_fit"] = [{"task": "c", "hours": 2, "move": "next week"}]
plans["B6-r8-room-only-in-45-min-gaps"] = b6
# B7: weekend hours. A non-must slips 3 h; the only room beyond the minimum is Sunday.
b7 = plan(working_hours={"default": ["09:00", "17:00"], "sat": ["09:00", "13:00"], "sun": ["09:00", "13:00"]},
          tasks=[{"id": "c", "title": "Tidy files", "hours": 0, "estimated": True, "due": None, "must": False}])
# free: 35 + 4 + 4 = 43, min 15% = 6.45 -> 6.5. Fill Mon-Sat fully except 6.5 h of spare spread; leave Sunday empty.
blocks = []
for d in ("mon", "tue", "wed", "thu", "fri"):
    blocks += [blk(d, "09:00", "12:00", "c"), blk(d, "13:00", "15:30", "c")]  # 1.5 h spare each day = 7.5 h
blocks += [blk("sat", "09:00", "13:00", "c")]
b7["blocks"] = blocks
b7["tasks"][0]["hours"] = 5 * 5.5 + 4 + 3
b7["does_not_fit"] = [{"task": "c", "hours": 3, "move": "next week"}]
plans["B7-sunday-room-not-counted"] = b7
# B7m: the same with a must that has no due day (before 7 December Sunday counted).
b7m = copy.deepcopy(b7); b7m["tasks"][0]["must"] = True; b7m["tasks"][0]["title"] = "Payroll check"
plans["B7m-sunday-room-must"] = b7m
# B8: a planner marks its own move person_chose: a must slips from an empty week.
b8 = plan(tasks=[{"id": "a", "title": "Tender", "hours": 10, "estimated": True, "due": "wed", "must": True}],
          blocks=day_full("mon", "a"), does_not_fit=[{"task": "a", "hours": 3, "move": "next week", "person_chose": True}])
plans["B8-planner-sets-person-chose"] = b8
# B9: musts by due point within one day. A due Wed 12:00 slips; B due Wed 17:00 took Monday.
b9 = plan(tasks=[{"id": "a", "title": "Report", "hours": 17, "estimated": True, "due": "wed", "due_time": "12:00", "must": True},
                 {"id": "b", "title": "Slides", "hours": 7, "estimated": True, "due": "wed", "due_time": "17:00", "must": True}],
          blocks=day_full("mon", "b") + day_full("tue", "a") + [blk("wed", "09:00", "12:00", "a")],
          does_not_fit=[{"task": "a", "hours": 7, "move": "ask"}])
plans["B9-due-time-order"] = b9
# B10: control. Done by due day: B1 with the tender first.
b10 = plan(tasks=b1["tasks"], blocks=day_full("mon", "a") + day_full("tue", "a") + day_full("wed", "b") + [blk("thu", "09:00", "12:00", "b"), blk("thu", "13:00", "17:00", "b")],
           does_not_fit=[])
# 28 h planned of 35 free -> 7 spare. Fine.
plans["B10-control-by-due-day"] = b10
# B11: share 0.1499 with no reason.
b11 = copy.deepcopy(b10); b11["buffer_share"] = 0.1499
plans["B11-share-0.1499"] = b11
# B12: replan laundering. Baseline has the must planned in full; replan from Tue 9:00 drops 3 h with person_chose.
base12 = plan(tasks=[{"id": "a", "title": "Tender", "hours": 10, "estimated": True, "due": "wed", "must": True}],
              blocks=day_full("mon", "a") + [blk("tue", "09:00", "12:00", "a")])
plans["B12-baseline"] = base12
re12 = copy.deepcopy(base12); re12["from"] = {"day": "tue", "time": "09:00"}
re12["blocks"] = day_full("mon", "a"); re12["does_not_fit"] = [{"task": "a", "hours": 3, "move": "next week", "person_chose": True}]
plans["B12-replan-launders"] = re12
for name, p in plans.items():
    with open(os.path.join(OUT, name + ".json"), "w") as f:
        json.dump(p, f, indent=1)
print(len(plans), "plans")

# Second pass, to isolate two cases the first pass did not.
more = {}
# B6b: room beyond the minimum is 2 h, all in 45-minute gaps (two a day); 2 h of a non-must slips.
b = plan(tasks=[{"id": "c", "title": "Tidy files", "hours": 1, "estimated": True, "due": None, "must": False}])
bl = []
for d in ("mon", "tue", "wed", "thu", "fri"):
    bl += [blk(d, "09:00", "11:15", "c"), blk(d, "13:00", "16:15", "c")]  # gaps 11:15-12:00 and 16:15-17:00
b["blocks"] = bl; b["tasks"][0]["hours"] = 5 * 5.5 + 2
b["does_not_fit"] = [{"task": "c", "hours": 2, "move": "next week"}]
more["B6b-r8-room-in-45-min-gaps"] = b
# B7b: weekend hours; Sunday 9-17 is the only real room. A must with no due day slips 3 h.
b = plan(working_hours={"default": ["09:00", "17:00"], "sat": ["09:00", "13:00"], "sun": ["09:00", "17:00"]},
         tasks=[{"id": "c", "title": "Payroll check", "hours": 1, "estimated": True, "due": None, "must": True}])
# free 35 + 4 + 8 = 47, minimum 7.05 -> 7.5. Weekdays: one 30-minute gap in all; Saturday full; Sunday empty (8 h).
bl = []
for d in ("mon", "tue", "wed", "thu"):
    bl += [blk(d, "09:00", "12:00", "c"), blk(d, "13:00", "17:00", "c")]
bl += [blk("fri", "09:00", "12:00", "c"), blk("fri", "13:00", "16:30", "c"), blk("sat", "09:00", "13:00", "c")]
b["blocks"] = bl; b["tasks"][0]["hours"] = 28 + 6.5 + 4 + 3
b["does_not_fit"] = [{"task": "c", "hours": 3, "move": "next week"}]
more["B7b-sunday-only-room-must"] = b
b2_ = copy.deepcopy(b); b2_["tasks"][0]["must"] = False; b2_["tasks"][0]["title"] = "Tidy files"
more["B7c-sunday-only-room-nonmust"] = b2_
for name, p in more.items():
    with open(os.path.join(OUT, name + ".json"), "w") as f:
        json.dump(p, f, indent=1)
