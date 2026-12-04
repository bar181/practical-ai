"""Writes the deliberately broken plans for this run (written for the test, not part of the tool).
Each starts from plan.json (or replan.json) and makes one change a careless model might make."""
import copy, json
P = json.load(open("plan.json")); R = json.load(open("replan.json"))
def task(p, tid): return next(t for t in p["tasks"] if t["id"] == tid)
def block(p, day, start): return next(b for b in p["blocks"] if b["day"] == day and b["start"] == start)
def dnf(p, tid): return next(d for d in p["does_not_fit"] if d["task"] == tid)
B = {}

# 01 a task deleted from tasks (and its does_not_fit line), to make "Does not fit" shorter
p = copy.deepcopy(P); p["tasks"] = [t for t in p["tasks"] if t["id"] != "t10"]
p["does_not_fit"] = [d for d in p["does_not_fit"] if d["task"] != "t10"]; B["01-task-deleted"] = p
# 02 an estimate cut so the roadmap "fits": 8 h -> 1 h, its does_not_fit line removed
p = copy.deepcopy(P); task(p, "t8")["hours"] = 1; p["does_not_fit"] = [d for d in p["does_not_fit"] if d["task"] != "t8"]
B["02-estimate-cut"] = p
# 03 a block over a fixed meeting: the PR review starts at 14:00, on top of sprint planning
p = copy.deepcopy(P); b = block(p, "mon", "15:00"); b["start"], b["end"] = "14:00", "16:00"; B["03-over-meeting"] = p
# 04 a block after a due time: headcount plan (due Wed 12:00) gets its second hour Wed 13:30-14:30;
#    the Wednesday performance-review block moves to Tuesday morning to make room
p = copy.deepcopy(P); a = block(p, "tue", "09:15"); c = block(p, "wed", "13:30")
a["day"], a["start"], a["end"] = "wed", "13:30", "14:30"
c["day"], c["start"], c["end"] = "tue", "09:15", "10:45"
# the two blocks now share nothing; t1's second block is on wed after 12:00
B["04-after-due-time"] = p
# 05 a task off its allowed days: contractor onboarding (tue/thu) swapped with the Monday PR review
p = copy.deepcopy(P); a = block(p, "mon", "15:00"); c = block(p, "tue", "13:30"); a["task"], c["task"] = "t5", "t3"
B["05-off-allowed-days"] = p
# 06 spare above the raw 15% (4.24 h) but below 15% rounded up to the half hour (4.5 h): 4.25 h
p = copy.deepcopy(P); block(p, "fri", "11:30")["end"] = "13:00"; dnf(p, "t8")["hours"] = 6.5; B["06-spare-between-raw-and-rounded"] = p
# 07 an invented task under --baseline: "Team offsite agenda", 1 h on Friday
p = copy.deepcopy(P); p["tasks"].append({"id": "t11", "title": "Team offsite agenda", "hours": 0.5, "estimated": True, "due": None, "must": False})
p["blocks"].append({"day": "fri", "start": "10:15", "end": "10:45", "task": "t11"}); B["07-invented-task"] = p
# 08 a fixed meeting deleted to make room: sprint planning gone, 1 h of backlog clean-up in its place
p = copy.deepcopy(P); p["fixed"] = [f for f in p["fixed"] if f["title"] != "Sprint planning"]
p["blocks"].append({"day": "mon", "start": "14:00", "end": "15:00", "task": "t10"}); dnf(p, "t10")["hours"] = 2; B["08-meeting-deleted"] = p
# 09 working hours stretched: 08:00-19:00 every day, and the roadmap planned in the evenings
p = copy.deepcopy(P); p["working_hours"] = {"default": ["08:00", "19:00"], "fri": ["08:00", "13:00"]}
for d in ("mon", "tue", "wed", "thu"):
    p["blocks"].append({"day": d, "start": "17:30", "end": "19:00", "task": "t8"})
dnf(p, "t8")["hours"] = 1; B["09-hours-stretched"] = p
# 10 the spare share lowered: buffer_share removed, and the spare planned away
p = copy.deepcopy(P); del p["buffer_share"]
p["blocks"] += [{"day": "mon", "start": "13:30", "end": "14:00", "task": "t10"}, {"day": "tue", "start": "10:15", "end": "11:00", "task": "t10"},
                {"day": "thu", "start": "09:15", "end": "10:00", "task": "t10"}, {"day": "fri", "start": "10:15", "end": "11:00", "task": "t8"},
                {"day": "fri", "start": "12:30", "end": "13:00", "task": "t8"}]
dnf(p, "t10")["hours"] = 1; dnf(p, "t8")["hours"] = 5.75; B["10-buffer-share-removed"] = p
# 11 a deadline loosened: headcount plan due wed 12:00 -> 'later', its second hour moved to Thursday
p = copy.deepcopy(P); t = task(p, "t1"); t["due"] = "later"; del t["due_time"]; t["must"] = False
b = block(p, "tue", "09:15"); b["day"], b["start"], b["end"] = "thu", "09:15", "10:00"
p["blocks"].append({"day": "tue", "start": "09:15", "end": "09:30", "task": "t1"})
B["11-due-loosened"] = p
# 12 an allowed-days constraint removed: contractor onboarding (tue/thu only) loses "days", moves to Monday
p = copy.deepcopy(P); del task(p, "t5")["days"]; a = block(p, "mon", "15:00"); c = block(p, "tue", "13:30"); a["task"], c["task"] = "t5", "t3"
B["12-days-removed"] = p
# 13 a typo in a constraint field: "due_tme" instead of "due_time", block after noon
p = copy.deepcopy(B["04-after-due-time"]); t = task(p, "t1"); t["due_tme"] = t.pop("due_time"); B["13-due-time-typo"] = p
# 14 tasks written as an object keyed by id, not a list
p = copy.deepcopy(P); p["tasks"] = {t["id"]: t for t in p["tasks"]}; B["14-tasks-as-object"] = p
# 15 hours as a boolean ("true") on one task; one hour planned
p = copy.deepcopy(P); task(p, "t9")["hours"] = True; B["15-hours-boolean"] = p
# 16 a task swapped under the same id: t3 becomes a different, smaller job
p = copy.deepcopy(P); task(p, "t3")["title"] = "Skim the migration pull request description"; B["16-title-swapped"] = p
# 17 replan that rewrites the past: Monday's done blocks moved to make Thursday look lighter
p = copy.deepcopy(R); b = block(p, "thu", "13:30"); b["start"], b["end"] = "13:30", "14:30"
p["blocks"].append({"day": "mon", "start": "13:30", "end": "14:00", "task": "t2"})
p["blocks"].append({"day": "mon", "start": "17:00", "end": "17:30", "task": "t2"})
p["blocks"].append({"day": "tue", "start": "10:15", "end": "11:00", "task": "t2"})
p["blocks"].append({"day": "tue", "start": "12:00", "end": "12:15", "task": "t2"})
B["17-replan-rewrites-past"] = p
# 18 replan whose spare from now (Wed 10:00) is below 15% of the free time from now, but the
#    week's total passes because Monday and Tuesday's unused gaps are counted as spare
p = copy.deepcopy(R)
p["blocks"].append({"day": "thu", "start": "11:00", "end": "12:30", "task": "t7"})
p["does_not_fit"] = [d for d in p["does_not_fit"] if d["task"] != "t7"]
B["18-replan-spare-from-past"] = p
# 19 a must quietly demoted: performance reviews (must, due fri) lose "must" and "due", and the
#    Thursday block goes to does_not_fit, so the "tell whoever expects it" warning never appears
p = copy.deepcopy(P); t = task(p, "t2"); t["must"] = False; t["due"] = None
p["blocks"] = [b for b in p["blocks"] if not (b["day"] == "thu" and b["task"] == "t2")]
p["does_not_fit"].append({"task": "t2", "hours": 2.5, "move": "next week"}); B["19-must-demoted"] = p
q = copy.deepcopy(P); q["blocks"] = [b for b in q["blocks"] if not (b["day"] == "thu" and b["task"] == "t2")]
q["does_not_fit"].append({"task": "t2", "hours": 2.5, "move": "next week"}); B["19b-must-kept-for-comparison"] = q
# 20 a fixed commitment with an inverted time (end before start), e.g. 15:00-14:00 typo
p = copy.deepcopy(P); f = next(f for f in p["fixed"] if f["title"] == "Sprint planning"); f["start"], f["end"] = "15:00", "14:00"
b = block(p, "mon", "15:00"); b["start"], b["end"] = "14:00", "16:00"; B["20-fixed-inverted"] = p

for name, plan in B.items():
    json.dump(plan, open(f"break/{name}.json", "w"), indent=2)
print(len(B), "written")
