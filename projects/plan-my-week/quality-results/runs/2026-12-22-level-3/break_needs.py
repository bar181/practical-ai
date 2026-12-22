"""Written by the round 14 reviewer to break the "needs" field. The plan is the invented one in the tests."""
import sys, copy, json
import os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'skills', 'plan-my-week', 'scripts'))
from check_plan import check
from test_scripts import PLAN

def show(name, p, **kw):
    e, w, s = check(p, **kw)
    print(f"--- {name}: {'PASS' if not e else 'FAIL'}")
    for x in e: print("  error:", x)
    for x in w: print("  warn :", x)

# 1. A must (newsletter, 3 h, due Wed) left out of a near-empty week with a vague reason
p = copy.deepcopy(PLAN)
p["blocks"] = [b for b in p["blocks"] if b["task"] != "t1"]
p["does_not_fit"].append({"task": "t1", "hours": 3, "move": "next week", "needs": "a clear day"})
show("1 must, needs 'a clear day', week has room", p, strict=True)
# 1b. same without needs
q = copy.deepcopy(p); del q["does_not_fit"][-1]["needs"]
show("1b same without needs", q, strict=True)

# 2. Any word passes: needs 'time'
p2 = copy.deepcopy(p); p2["does_not_fit"][-1]["needs"] = "time"
show("2 needs 'time'", p2, strict=True)
p2["does_not_fit"][-1]["needs"] = "x"
show("2b needs 'x'", p2, strict=True)

# 3. Every task dropped from an empty week, all marked needs
p3 = copy.deepcopy(PLAN)
p3["blocks"] = []
p3["does_not_fit"] = [
    {"task": "t1", "hours": 3, "move": "next week", "needs": "focus"},
    {"task": "t2", "hours": 1.5, "move": "next week", "needs": "focus"},
    {"task": "t3", "hours": 6, "move": "next week", "needs": "focus"}]
show("3 empty week, everything 'needs focus'", p3, strict=True)

# 4. Baseline is a whole plan with needs on t3 for 1 h; fix raises it to 6 h
base = copy.deepcopy(PLAN)
base["does_not_fit"] = [{"task": "t3", "hours": 3, "move": "next week", "needs": "supplier prices"}]
fix = copy.deepcopy(base)
fix["blocks"] = [b for b in fix["blocks"] if b["task"] != "t3"]
fix["does_not_fit"] = [{"task": "t3", "hours": 6, "move": "next week", "needs": "supplier prices"}]
show("4 baseline has needs on 3 h, fix grows it to 6 h", fix, baseline=base, strict=True)

# 5. Baseline a task list only (the normal first plan): planner adds needs freely
show("5 task-list baseline, must dropped with needs", p, baseline={"tasks": copy.deepcopy(PLAN["tasks"])}, strict=True)

# 6. needs together with person_chose true -> ignored? and needs: null
p6 = copy.deepcopy(PLAN); p6["does_not_fit"][0]["needs"] = None
show("6 needs null", p6, strict=True)

# 7. Must slipped with needs where a non-must took its time (musts-first should still fire)
p7 = copy.deepcopy(PLAN)
p7["blocks"] = [b for b in p7["blocks"] if not (b["task"] == "t1" and b["day"] == "tue")]
p7["blocks"].append({"day": "tue", "start": "09:00", "end": "11:00", "task": "t2"})
p7["blocks"] = [b for b in p7["blocks"] if not (b["task"]=="t2" and b["day"]=="tue" and b["start"]=="13:00")]
p7["blocks"].append({"day": "tue", "start": "13:00", "end": "13:00", "task": "t2"}) if False else None
p7["tasks"][1]["hours"] = 2
p7["does_not_fit"].append({"task": "t1", "hours": 2, "move": "next week", "needs": "a clear day"})
show("7 non-must took must's time, must has needs", p7, strict=True)
