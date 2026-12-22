"""Written by the round 14 reviewer to break the "needs" field. The plan is the invented one in the tests."""
import sys, copy
import os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'skills', 'plan-my-week', 'scripts'))
from check_plan import check
from test_scripts import PLAN
def show(name, p, **kw):
    e, w, s = check(p, **kw)
    print(f"--- {name}: {'PASS' if not e else 'FAIL'}")
    for x in e: print("  error:", x)
    for x in w: print("  warn :", x)
# Must due Wed dropped whole; the non-must moved to Thursday, after the must's due day
p = copy.deepcopy(PLAN)
p["blocks"] = [b for b in p["blocks"] if b["task"] not in ("t1", "t2")]
p["blocks"].append({"day": "thu", "start": "13:00", "end": "14:30", "task": "t2"})
p["does_not_fit"].append({"task": "t1", "hours": 3, "move": "next week", "needs": "x"})
show("A must dropped from a near-empty week, needs 'x'", p, strict=True)
q = copy.deepcopy(p); del q["does_not_fit"][-1]["needs"]
show("A' the same without needs", q, strict=True)
# Same, judged against the plan's own earlier version as baseline (no needs there), with --new naming the must
base = copy.deepcopy(PLAN)
show("A'' against a whole-plan baseline, --new t1", p, baseline=base, new=["t1"], strict=True)
