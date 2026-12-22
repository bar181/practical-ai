#!/usr/bin/env python3
"""Tests for check_plan.py and plan_to_ics.py. Run: python3 test_scripts.py (standard library only).
The plan below is invented."""
import copy
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import json  # noqa: E402

from check_plan import check, min_spare  # noqa: E402
from plan_to_ics import to_ics  # noqa: E402

PLAN = {
    "format": "plan-my-week/1",
    "week_of": "2026-12-07",
    "working_hours": {"default": ["09:00", "17:00"], "fri": ["09:00", "13:00"]},
    "buffer_share": 0.15,
    "fixed": [
        {"day": "mon", "start": "10:00", "end": "11:00", "title": "Team meeting"},
        {"day": "mon", "start": "12:00", "end": "13:00", "title": "Lunch"},
        {"day": "wed", "start": "14:00", "end": "15:30", "title": "Client call, Harbour Lane (invented)"},
    ],
    "tasks": [
        {"id": "t1", "title": "Write the December newsletter", "hours": 3, "estimated": True, "due": "wed", "must": True},
        {"id": "t2", "title": "Supplier invoices", "hours": 1.5, "estimated": True, "due": None},
        {"id": "t3", "title": "Rework the price list", "hours": 6, "estimated": True, "due": "later"},
    ],
    "blocks": [
        {"day": "mon", "start": "09:00", "end": "10:00", "task": "t1"},
        {"day": "tue", "start": "09:00", "end": "11:00", "task": "t1"},
        {"day": "tue", "start": "13:00", "end": "14:30", "task": "t2"},
        {"day": "thu", "start": "09:00", "end": "12:00", "task": "t3"},
    ],
    "does_not_fit": [{"task": "t3", "hours": 3, "move": "next week", "person_chose": True,
                      "note": "The person said: the rest waits for the new supplier prices next week"}],
}


class CheckPlan(unittest.TestCase):
    def errors(self, plan):
        return check(plan)[0]

    def test_valid_plan_passes_and_adds_up(self):
        errors, warnings, summary = check(PLAN)
        self.assertEqual(errors, [])
        week = summary["week"]
        # 4 working days of 8 h and a Friday of 4 h = 36 h; fixed 3.5 h -> 32.5 h free.
        self.assertEqual(week["free"], 32.5)
        self.assertEqual(week["planned"], 7.5)
        self.assertEqual(week["workload"], 10.5)
        self.assertEqual(week["does_not_fit"], 3)
        self.assertEqual(week["buffer"], 25.0)
        mon = summary["days"][0]
        self.assertEqual((mon["day"], mon["free"], mon["planned"]), ("mon", 6.0, 1.0))
        self.assertEqual(warnings, [])

    def test_overlap_with_fixed_commitment(self):
        p = copy.deepcopy(PLAN)
        p["blocks"][0]["end"] = "10:30"
        p["tasks"][0]["hours"] = 3.5
        self.assertTrue(any("overlaps the fixed commitment 'Team meeting'" in e for e in self.errors(p)))

    def test_overlap_between_blocks(self):
        p = copy.deepcopy(PLAN)
        p["blocks"].append({"day": "tue", "start": "10:30", "end": "11:30", "task": "t2"})
        self.assertTrue(any("overlaps blocks[1]" in e for e in self.errors(p)))

    def test_outside_working_hours(self):
        p = copy.deepcopy(PLAN)
        p["blocks"][3] = {"day": "fri", "start": "12:00", "end": "15:00", "task": "t3"}
        self.assertTrue(any("outside working hours on fri (09:00-13:00)" in e for e in self.errors(p)))

    def test_weekend_is_off_unless_given(self):
        p = copy.deepcopy(PLAN)
        p["blocks"][3]["day"] = "sat"
        self.assertTrue(any("sat is not a working day" in e for e in self.errors(p)))

    def test_lost_task_is_caught(self):
        p = copy.deepcopy(PLAN)
        p["does_not_fit"] = []
        self.assertTrue(any("task 't3'" in e and "6 h estimated" in e for e in self.errors(p)))

    def test_block_after_due_day(self):
        p = copy.deepcopy(PLAN)
        p["blocks"][1]["day"] = "thu"
        p["blocks"][1]["start"], p["blocks"][1]["end"] = "13:00", "15:00"
        self.assertTrue(any("after 't1' is due (wed)" in e for e in self.errors(p)))

    def test_unknown_task_and_bad_move(self):
        p = copy.deepcopy(PLAN)
        p["blocks"].append({"day": "wed", "start": "09:00", "end": "10:00", "task": "t9"})
        p["does_not_fit"][0]["move"] = "someday"
        errs = self.errors(p)
        self.assertTrue(any("task 't9' is not in tasks" in e for e in errs))
        self.assertTrue(any("move 'someday'" in e for e in errs))

    def test_bad_time(self):
        p = copy.deepcopy(PLAN)
        p["blocks"][0]["start"] = "9am"
        self.assertTrue(any("not HH:MM" in e for e in self.errors(p)))

    def test_must_task_that_does_not_fit_warns(self):
        p = copy.deepcopy(PLAN)
        p["blocks"] = [b for b in p["blocks"] if b["task"] != "t1"]
        p["does_not_fit"].append({"task": "t1", "hours": 3, "move": "ask"})
        errors, warnings, _ = check(p)
        self.assertEqual(errors, [])
        self.assertTrue(any("Write the December newsletter" in w for w in warnings))

    def test_musts_go_in_first(self):
        # A must due Wednesday goes to "does not fit" while a non-must takes Tuesday: an error with --strict.
        p = copy.deepcopy(PLAN)
        p["blocks"] = [b for b in p["blocks"] if b["task"] != "t1"]
        p["does_not_fit"].append({"task": "t1", "hours": 3, "move": "next week"})
        self.assertEqual(self.errors(p), [])
        strict = check(p, strict=True)[0]
        self.assertTrue(any("musts go in first" in e and "Supplier invoices" in e for e in strict), strict)
        # The non-must after the must's due day took no time the must could use.
        p["blocks"] = [dict(b, day="thu", start="13:00", end="14:30") if b["task"] == "t2" else b for b in p["blocks"]]
        self.assertFalse(any("musts go in first" in e for e in check(p, strict=True)[0]))
        # A task the person gave a day of its own ("payroll Tuesday") is not a swap the plan could make.
        p["blocks"] = [dict(b, day="tue", start="13:00", end="14:30") if b["task"] == "t2" else b for b in p["blocks"]]
        p["tasks"][1]["on"] = "tue"
        self.assertFalse(any("musts go in first" in e for e in check(p, strict=True)[0]))

    def test_musts_first_counts_only_time_the_must_could_use(self):
        p = copy.deepcopy(PLAN)
        p["blocks"] = [b for b in p["blocks"] if b["task"] != "t1"]
        p["does_not_fit"].append({"task": "t1", "hours": 3, "move": "next week"})
        # Due Tuesday 12:00: the invoices on Tuesday 13:00 to 14:30 come after it, so they took nothing.
        p["tasks"][0].update(due="tue", due_time="12:00")
        self.assertFalse(any("musts go in first" in e for e in check(p, strict=True)[0]))
        # Due Tuesday 17:00: the same block is time the must could have had.
        p["tasks"][0]["due_time"] = "17:00"
        self.assertTrue(any("musts go in first" in e for e in check(p, strict=True)[0]))
        # A replan from Tuesday 15:00: the invoices are done and cannot move, so they are not blamed.
        p["from"] = {"day": "tue", "time": "15:00"}
        self.assertFalse(any("musts go in first" in e for e in check(p, strict=True)[0]))

    def test_a_must_cannot_slip_from_an_empty_week(self):
        # Review round 5, break K3: a must goes to "does not fit" while the week before its due day
        # sits empty, and no non-must took its place. The spare is a floor, not a ceiling.
        p = copy.deepcopy(PLAN)
        p["blocks"] = [b for b in p["blocks"] if b["task"] != "t1"]
        p["does_not_fit"].append({"task": "t1", "hours": 3, "move": "next week"})
        p["blocks"] = [b for b in p["blocks"] if b["task"] != "t2"]
        p["does_not_fit"].append({"task": "t2", "hours": 1.5, "move": "next week"})
        self.assertFalse(any("plan the must into it" in e for e in self.errors(p)))
        self.assertTrue(any("plan the must into it" in w for w in check(p)[1]))
        self.assertTrue(any("plan the must into it" in e for e in check(p, strict=True)[0]))
        # Due Monday 9:20: only 20 minutes come before it, too short to use, so nothing was left empty.
        p["tasks"][0].update(due="mon", due_time="09:20")
        self.assertFalse(any("plan the must into it" in e for e in check(p, strict=True)[0]))
        # Due Monday 9:30: a half-hour gap before it is room the must could have had.
        p["tasks"][0]["due_time"] = "09:30"
        self.assertTrue(any("plan the must into it" in e for e in check(p, strict=True)[0]))
        # A must that can only happen on Thursday, due Wednesday, has no room before it at all.
        p["tasks"][0].update(due="wed", due_time=None, days=["thu"])
        self.assertFalse(any("plan the must into it" in e for e in check(p, strict=True)[0]))

    def test_musts_go_in_by_due_day(self):
        # Review round 6, break R6: a must due Friday takes Monday and Tuesday while a must due
        # Wednesday slips. Done by due day, the Wednesday must would fit.
        p = copy.deepcopy(PLAN)
        p["tasks"] = [
            {"id": "a", "title": "Tender (invented)", "hours": 14, "estimated": True, "due": "wed", "must": True},
            {"id": "b", "title": "Year-end accounts (invented)", "hours": 6, "estimated": True, "due": "fri", "must": True},
        ]
        p["fixed"] = []
        p["working_hours"] = {"default": ["09:00", "17:00"]}
        p["blocks"] = [
            {"day": "mon", "start": "09:00", "end": "15:00", "task": "b"},
            {"day": "tue", "start": "09:00", "end": "17:00", "task": "a"},
            {"day": "wed", "start": "09:00", "end": "13:00", "task": "a"},
        ]
        p["does_not_fit"] = [{"task": "a", "hours": 2, "move": "ask"}]
        msg = "musts go in by due day"
        self.assertTrue(any(msg in w for w in check(p)[1]))
        self.assertTrue(any(msg in e for e in check(p, strict=True)[0]))
        # The later must is given Monday ("on"): its block is where the person put it, not a choice.
        p["tasks"][1]["on"] = "mon"
        self.assertFalse(any(msg in e for e in check(p, strict=True)[0]))
        # Or the earlier must can only happen on Tuesday and Wednesday: Monday was never its time.
        del p["tasks"][1]["on"]
        p["tasks"][0]["days"] = ["tue", "wed"]
        self.assertFalse(any(msg in e for e in check(p, strict=True)[0]))

    def test_work_cannot_slip_from_an_empty_week_and_the_person_may_choose_a_move(self):
        # Review round 6, break R8: a task that is not a must slips while the week sits empty.
        p = copy.deepcopy(PLAN)
        del p["does_not_fit"][0]["person_chose"]
        self.assertTrue(any("plan it in" in w for w in check(p)[1]))
        self.assertTrue(any("plan it in" in e for e in check(p, strict=True)[0]))
        # But half an hour of room beyond the minimum is no place for 2 h of work that is not a must.
        p = copy.deepcopy(PLAN)
        p["working_hours"] = {"default": ["09:00", "10:00"]}
        p["fixed"], p["tasks"] = [], [{"id": "g", "title": "Gym", "hours": 5, "estimated": True, "due": None}]
        p["blocks"] = [{"day": d, "start": "09:00", "end": "09:30", "task": "g"} for d in ("mon", "tue")]
        p["does_not_fit"] = [{"task": "g", "hours": 4, "move": "next week"}]
        # 5 h free, 1 h planned, 4 h spare, 1 h minimum: 3 h of room, so it counts.
        self.assertTrue(any("plan it in" in e for e in check(p, strict=True)[0]))
        p["blocks"] += [{"day": d, "start": "09:00", "end": "09:30", "task": "g"} for d in ("wed", "thu", "fri")]
        p["blocks"] += [{"day": "mon", "start": "09:30", "end": "10:00", "task": "g"},
                        {"day": "tue", "start": "09:30", "end": "10:00", "task": "g"}]
        p["does_not_fit"][0]["hours"] = 1.5
        # 3.5 h planned, 1.5 h spare, 1 h minimum: half an hour of room, under the hour 1.5 h of gym needs.
        self.assertFalse(any("plan it in" in e for e in check(p, strict=True)[0]))
        # Break R9: the person hands a must to someone else. Their decision passes.
        p = copy.deepcopy(PLAN)
        p["blocks"] = [b for b in p["blocks"] if b["task"] != "t1"]
        p["does_not_fit"].append({"task": "t1", "hours": 3, "move": "hand off", "person_chose": True,
                                  "note": "The person said Sam writes it this month"})
        self.assertEqual(check(p, strict=True)[0], [])
        p["does_not_fit"][-1]["person_chose"] = "yes"
        self.assertTrue(any("person_chose must be true or false" in e for e in check(p)[0]))

    def test_work_that_needs_what_the_spare_cannot_give(self):
        # 21 December function check, c1: an oil change slipped while 11.5 h of desk time sat
        # spare. That spare is time at work, not at a garage. "needs" says so, and stays visible.
        p = copy.deepcopy(PLAN)
        del p["does_not_fit"][0]["person_chose"]
        self.assertTrue(any("plan it in" in e for e in check(p, strict=True)[0]))
        self.assertFalse(any('"needs"' in e for e in check(p, strict=True)[0]))  # the error does not suggest the way out
        p["does_not_fit"][0]["needs"] = "the new supplier prices, due next week"
        errors, warnings, _ = check(p, strict=True)
        self.assertEqual(errors, [])
        self.assertTrue(any("needs the new supplier prices" in w and "check that the spare" in w for w in warnings))
        # In the room-left-empty rule only: a must's warning says it is still counted.
        # One word is no reason (round 14: "x", "time" and "focus" passed).
        for word in ("x", "time", "focus", "  "):
            p["does_not_fit"][0]["needs"] = word
            self.assertTrue(any("two words or more" in e for e in check(p)[0]))
        # Round 14: a must is never excused. Drop the newsletter from a near-empty week: still an error.
        p = copy.deepcopy(PLAN)
        p["blocks"] = [b for b in p["blocks"] if b["task"] != "t1"]
        p["does_not_fit"].append({"task": "t1", "hours": 3, "move": "next week", "needs": "a clear day"})
        self.assertTrue(any("plan the must into it" in e for e in check(p, strict=True)[0]))
        self.assertTrue(any("It is a must, so the spare rules still count it" in w for w in check(p)[1]))
        # A fix may not add "needs" against a whole-plan baseline, or grow its hours; --new lets it add one.
        base = copy.deepcopy(PLAN)
        base["tasks"][1]["hours"] = 4
        base["blocks"] = [b for b in base["blocks"] if b["task"] != "t2"]
        base["does_not_fit"].append({"task": "t2", "hours": 4, "move": "next week"})
        p = copy.deepcopy(base)
        p["does_not_fit"][-1]["needs"] = "a garage slot"
        self.assertTrue(any("needs is not in the baseline" in e for e in check(p, baseline=base)[0]))
        self.assertFalse(any("needs is not in the baseline" in e for e in check(p, baseline=base, new=["t2"])[0]))
        base2 = copy.deepcopy(base)
        base2["does_not_fit"][-1] = {"task": "t2", "hours": 1, "move": "next week", "needs": "a garage slot"}
        base2["blocks"].append({"day": "fri", "start": "09:00", "end": "12:00", "task": "t2"})
        self.assertFalse(any("may not grow it" in e for e in check(base2, baseline=base2)[0]))
        self.assertTrue(any("may not grow it" in e for e in check(p, baseline=base2)[0]))
        # A task list as the baseline has no moves to compare, so a first plan may say what work needs.
        self.assertFalse(any("needs is not in the baseline" in e
                             for e in check(p, baseline={"tasks": copy.deepcopy(base["tasks"])})[0]))

    def test_the_empty_room_message_adds_up(self):
        # Review round 6: the message printed the excess as if it were the total. Now it gives the
        # week's usable spare, the excess over the minimum, and the part before the due point.
        p = copy.deepcopy(PLAN)
        p["blocks"] = [b for b in p["blocks"] if b["task"] != "t1"]
        p["does_not_fit"].append({"task": "t1", "hours": 3, "move": "next week"})
        msg = [e for e in check(p, strict=True)[0] if "plan the must into it" in e][0]
        self.assertIn("the week keeps 28 h of usable spare, 23 h more than the 5 h minimum", msg)

    def test_a_share_just_under_the_skills_needs_a_reason(self):
        # Review round 6, break R7a: 0.145 slipped under the old tolerance.
        p = copy.deepcopy(PLAN)
        p["buffer_share"] = 0.145
        self.assertTrue(any("below the skill's 0.15" in e for e in check(p, strict=True)[0]))

    def test_round_7_breaks(self):
        # B7d: a must with no due day, in a week with weekend hours, slips while Sunday sits empty.
        p = copy.deepcopy(PLAN)
        p["working_hours"] = {"default": None, "sun": ["09:00", "17:00"]}
        p["fixed"], p["events"] = [], []
        p["tasks"] = [{"id": "m", "title": "Accounts (invented)", "hours": 4, "estimated": True, "due": None, "must": True}]
        p["blocks"], p["does_not_fit"] = [], [{"task": "m", "hours": 4, "move": "next week"}]
        self.assertTrue(any("plan the must into it" in e for e in check(p, strict=True)[0]))
        # B2: a must due later, allowed on every weekday, is not excused by its days list.
        p = copy.deepcopy(PLAN)
        p["working_hours"] = {"default": ["09:00", "17:00"]}
        p["fixed"] = []
        p["tasks"] = [
            {"id": "a", "title": "Tender (invented)", "hours": 14, "estimated": True, "due": "wed", "must": True},
            {"id": "b", "title": "Accounts (invented)", "hours": 6, "estimated": True, "due": "fri", "must": True,
             "days": ["mon", "tue", "wed", "thu", "fri"]},
        ]
        p["blocks"] = [{"day": "mon", "start": "09:00", "end": "15:00", "task": "b"},
                       {"day": "tue", "start": "09:00", "end": "17:00", "task": "a"},
                       {"day": "wed", "start": "09:00", "end": "13:00", "task": "a"}]
        p["does_not_fit"] = [{"task": "a", "hours": 2, "move": "ask"}]
        self.assertTrue(any("musts go in by due day" in e for e in check(p, strict=True)[0]))
        # B3: the same for work that is not a must.
        p["tasks"][1] = {"id": "b", "title": "Filing (invented)", "hours": 6, "estimated": True, "due": None,
                         "days": ["mon", "tue", "wed", "thu", "fri"]}
        self.assertTrue(any("musts go in first" in e for e in check(p, strict=True)[0]))
        # But a task only possible on Monday had nowhere later to go.
        p["tasks"][1]["days"] = ["mon"]
        self.assertFalse(any("musts go in first" in e for e in check(p, strict=True)[0]))
        # B12: a replan may not add person_chose to drop part of a must.
        base = copy.deepcopy(PLAN)
        p = copy.deepcopy(PLAN)
        p["blocks"] = [b for b in p["blocks"] if not (b["task"] == "t1" and b["day"] == "tue")]
        p["does_not_fit"].append({"task": "t1", "hours": 2, "move": "hand off", "person_chose": True})
        self.assertTrue(any("only the person chooses a move" in e for e in check(p, baseline=base)[0]))
        self.assertFalse(any("only the person chooses a move" in e for e in check(p, baseline=base, new=["t1"])[0]))

    def test_a_small_share_needs_a_reason(self):
        # Review round 5, break K5: a share of 0.01 kept the spare check quiet.
        p = copy.deepcopy(PLAN)
        p["buffer_share"] = 0.01
        self.assertTrue(any("below the skill's 0.15" in w for w in check(p)[1]))
        self.assertTrue(any("below the skill's 0.15" in e for e in check(p, strict=True)[0]))
        p["buffer_reason"] = "The set-up says keep 10%"
        self.assertFalse(any("below the skill's" in e for e in check(p, strict=True)[0]))
        p["buffer_share"] = 0.15
        del p["buffer_reason"]
        self.assertEqual(check(p, strict=True)[0], [])

    def test_buffer_below_share_warns(self):
        p = copy.deepcopy(PLAN)
        p["buffer_share"] = 0.9
        self.assertTrue(any("buffer is" in w for w in check(p)[1]))

    def test_buffer_blocks_are_rejected(self):
        p = copy.deepcopy(PLAN)
        p["blocks"].append({"day": "wed", "start": "09:00", "end": "10:00", "kind": "buffer"})
        self.assertTrue(any("leave buffer time empty" in e for e in self.errors(p)))

    def test_baseline_catches_a_dropped_task_and_a_cut_estimate(self):
        p = copy.deepcopy(PLAN)
        p["tasks"] = [x for x in p["tasks"] if x["id"] != "t2"]
        p["blocks"] = [b for b in p["blocks"] if b["task"] != "t2"]
        self.assertEqual(self.errors(p), [])  # alone, the plan adds up
        errs = check(p, baseline=PLAN)[0]
        self.assertTrue(any("'t2'" in e and "dropped" in e for e in errs))
        q = copy.deepcopy(PLAN)
        q["tasks"][2]["hours"] = 3
        q["does_not_fit"] = []
        self.assertEqual(self.errors(q), [])
        self.assertTrue(any("'t3'" in e and "estimate was cut" in e for e in check(q, baseline=PLAN)[0]))

    def test_due_time_on_the_due_day(self):
        p = copy.deepcopy(PLAN)
        p["tasks"][0]["due"], p["tasks"][0]["due_time"] = "tue", "10:30"
        self.assertTrue(any("ends after 't1' is due (tue 10:30)" in e for e in self.errors(p)))
        p["tasks"][0]["due_time"] = "11:00"
        self.assertEqual(self.errors(p), [])

    def test_task_given_a_day_stays_on_it(self):
        p = copy.deepcopy(PLAN)
        p["tasks"][1]["on"] = "wed"
        self.assertTrue(any("but 't2' was given wed" in e for e in self.errors(p)))
        p["tasks"][1]["on"] = "tue"
        self.assertEqual(self.errors(p), [])

    def test_days_someone_is_available(self):
        p = copy.deepcopy(PLAN)
        p["tasks"][2]["days"] = ["tue", "thu"]
        self.assertEqual(self.errors(p), [])
        p["tasks"][2]["days"] = ["tue"]
        self.assertTrue(any("can only happen on tue" in e for e in self.errors(p)))

    def test_strict_spare_and_monday_and_added_task(self):
        p = copy.deepcopy(PLAN)
        p["buffer_share"] = 0.9
        self.assertEqual(self.errors(p), [])
        self.assertTrue(any("buffer is" in e for e in check(p, strict=True)[0]))
        p["week_of"] = "2026-12-08"
        self.assertTrue(any("not a Monday" in e for e in self.errors(p)))
        q = copy.deepcopy(PLAN)
        q["tasks"].append({"id": "t4", "title": "Invented", "hours": 1})
        q["does_not_fit"].append({"task": "t4", "hours": 1, "move": "drop"})
        self.assertTrue(any("'t4'" in e and "was added" in e for e in check(q, baseline=PLAN)[0]))

    def test_spare_rounds_up_to_the_half_hour_as_the_skill_does(self):
        self.assertEqual(min_spare(26 * 60, 0.15), 240)  # 3.9 h -> 4 h
        self.assertEqual(min_spare(32.5 * 60, 0.15), 300)  # 4.875 h -> 5 h
        self.assertEqual(min_spare(20 * 60, 0.15), 180)  # exactly 3 h stays 3 h
        p = copy.deepcopy(PLAN)  # 32.5 h free; 76% asks 24.7 h, which rounds up to 25 h
        p["buffer_share"] = 0.76
        p["blocks"][2]["end"] = "14:40"
        p["tasks"][1]["hours"] = 100 / 60  # 24.83 h left: above the raw share, below the rounded one
        self.assertEqual(self.errors(p), [])
        self.assertTrue(any("25 h" in e for e in check(p, strict=True)[0]))
        self.assertEqual(check(p)[2]["week"]["min_buffer"], 25)

    def test_bad_shapes_are_errors_not_crashes(self):
        for key, value in (("tasks", {"t1": {}}), ("blocks", [None]), ("fixed", "Mon 10-11")):
            p = copy.deepcopy(PLAN)
            p[key] = value
            self.assertTrue(any(key in e for e in self.errors(p)), key)
        for bad in (float("nan"), float("inf"), True):
            p = copy.deepcopy(PLAN)
            p["tasks"][1]["hours"] = bad
            self.assertTrue(any("hours must be a number" in e for e in self.errors(p)), bad)

    def test_unknown_fields_and_missing_share_warn(self):
        p = copy.deepcopy(PLAN)
        p["tasks"][0]["due_tme"] = "12:00"
        del p["buffer_share"]
        warnings = check(p)[1]
        self.assertTrue(any("due_tme" in w for w in warnings))
        self.assertTrue(any("no buffer_share" in w for w in warnings))

    def test_unknown_fields_fail_under_strict_as_the_schema_does(self):
        p = copy.deepcopy(PLAN)
        p["tasks"][0]["due_tme"] = "12:00"
        self.assertTrue(any("due_tme" in e for e in check(p, strict=True)[0]))
        p = copy.deepcopy(PLAN)
        p["owner"] = "invented"
        self.assertTrue(any("owner" in e for e in check(p, strict=True)[0]))
        self.assertEqual(check(PLAN, strict=True)[0], [])
        p = copy.deepcopy(PLAN)
        p["working_hours"]["weds"] = ["09:00", "15:00"]  # a typo would leave Wednesday on the default
        self.assertTrue(any("weds" in e for e in check(p, strict=True)[0]))
        self.assertTrue(any("weds" in w for w in check(p)[1]))
        p = copy.deepcopy(PLAN)
        p["from"] = {"day": "wed", "time": "10:00", "tz": "x"}
        self.assertTrue(any("from: unknown key" in e for e in check(p, strict=True)[0]))

    def test_baseline_guards_rules_fixed_hours_and_share(self):
        changes = [
            lambda p: p["tasks"][0].update(due="later"),
            lambda p: p["tasks"][0].update(must=False),
            lambda p: p["tasks"][1].update(title="Something else"),
            lambda p: p["fixed"].pop(0),
            lambda p: p["working_hours"].update(fri=["09:00", "17:00"]),
            lambda p: p.update(buffer_share=0.05),
        ]
        for change in changes:
            p = copy.deepcopy(PLAN)
            change(p)
            self.assertTrue(check(p, baseline=PLAN)[0], p)

    def test_replan_adds_a_named_task_and_counts_from_its_point(self):
        p = copy.deepcopy(PLAN)
        p["from"] = {"day": "wed", "time": "09:00"}
        p["tasks"].append({"id": "t4", "title": "Urgent fix (invented)", "hours": 2})
        p["blocks"].append({"day": "wed", "start": "09:00", "end": "11:00", "task": "t4"})
        self.assertTrue(any("was added" in e for e in check(p, baseline=PLAN)[0]))
        errors, _, summary = check(p, baseline=PLAN, new=["t4"])
        self.assertEqual(errors, [])
        self.assertEqual(summary["week"]["free"], 6.5 + 8 + 4)  # Wednesday on, not the whole week
        self.assertEqual(summary["week"]["planned"], 2 + 3)

    def test_replan_cannot_invent_a_meeting(self):
        p = copy.deepcopy(PLAN)
        p["fixed"].append({"day": "thu", "start": "15:00", "end": "16:00", "title": "Surprise call (invented)"})
        self.assertTrue(any("must not invent a meeting" in e for e in check(p, baseline=PLAN)[0]))
        self.assertEqual(check(p, baseline=PLAN, new=["Surprise call (invented)"])[0], [])
        self.assertTrue(any('no "from"' in w for w in check(p, baseline=PLAN, new=["Surprise call (invented)"])[1]))
        p["fixed"].append({"day": "fri", "start": "09:00", "end": "10:00", "title": "Surprise call (invented)"})
        self.assertTrue(any("must not invent a meeting" in e for e in check(p, baseline=PLAN, new=["Surprise call (invented)"])[0]))

    def test_baseline_keeps_the_week_and_its_events_and_strict_needs_spare(self):
        base = copy.deepcopy(PLAN)
        base["events"] = [{"day": "thu", "title": "Demo (invented)"}]
        p = copy.deepcopy(base)
        p["events"] = []
        self.assertTrue(any("Demo (invented)" in e for e in check(p, baseline=base)[0]))
        p = copy.deepcopy(base)
        p["week_of"] = "2026-12-14"
        self.assertTrue(any("same week" in e for e in check(p, baseline=base)[0]))
        p = copy.deepcopy(PLAN)
        p["buffer_share"] = 0
        self.assertEqual(self.errors(p), [])
        self.assertTrue(any("keeps no spare" in e for e in check(p, strict=True)[0]))

    def test_replan_cannot_rewrite_the_past(self):
        p = copy.deepcopy(PLAN)
        p["from"] = {"day": "wed", "time": "09:00"}
        p["blocks"][1]["start"] = "09:30"  # Tuesday's block, already done, quietly shortened
        p["does_not_fit"].append({"task": "t1", "hours": 0.5, "move": "next week"})
        self.assertTrue(any("the past cannot be replanned" in e for e in check(p, baseline=PLAN)[0]))
        self.assertTrue(any("is gone" in e for e in check(p, baseline=PLAN)[0]))
        q = copy.deepcopy(PLAN)
        q["from"] = "wednesday"
        self.assertTrue(any("from must be" in e for e in self.errors(q)))

    def test_slivers_of_spare_do_not_count(self):
        times = (("09:00", "10:00"), ("10:15", "11:15"), ("11:30", "12:30"), ("12:45", "13:45"), ("14:00", "15:00"), ("15:15", "16:15"))
        p = {
            "format": "plan-my-week/1", "week_of": "2026-12-07", "buffer_share": 0.25,
            "working_hours": {"default": None, "mon": ["09:00", "17:00"]},
            "tasks": [{"id": "t1", "title": "Invented work", "hours": 6}],
            "blocks": [{"day": "mon", "start": a, "end": b, "task": "t1"} for a, b in times],
        }  # 8 h free, 2 h asked; 2 h left, but 1.25 h of it is quarter-hour slivers
        errors, warnings, summary = check(p)
        self.assertEqual(errors, [])
        self.assertEqual(summary["week"]["usable_buffer"], 0.75)
        self.assertTrue(any("gaps of half an hour" in w for w in warnings))
        self.assertTrue(any("gaps of half an hour" in e for e in check(p, strict=True)[0]))
        p["fixed"] = [{"day": "mon", "start": "19:00", "end": "20:00", "title": "Gym (invented)"}]
        self.assertEqual(check(p)[2]["week"]["usable_buffer"], 0.75)  # outside the day: no extra gap

    def test_must_slips_while_spare_sits_before_it_and_later_work_after(self):
        # Round 10: the week keeps only its minimum spare, but part of it sits before the must's due
        # point while work that could give is planned after it. Swapping keeps the same spare.
        plan = {
            "format": "plan-my-week/1", "week_of": "2026-12-07", "buffer_share": 0.15,
            "working_hours": {"default": ["09:00", "11:00"]},
            "fixed": [],
            "tasks": [
                {"id": "m", "title": "Mark the mocks (invented)", "hours": 6, "estimated": False, "due": "wed", "must": True},
                {"id": "r", "title": "Read the new syllabus (invented)", "hours": 3.5, "estimated": True, "due": None},
            ],
            "blocks": [
                {"day": "mon", "start": "09:00", "end": "11:00", "task": "m"},
                {"day": "tue", "start": "09:00", "end": "11:00", "task": "m"},
                {"day": "wed", "start": "10:00", "end": "11:00", "task": "m"},
                {"day": "thu", "start": "09:00", "end": "11:00", "task": "r"},
                {"day": "fri", "start": "09:00", "end": "10:30", "task": "r"},
            ],
            "does_not_fit": [{"task": "m", "hours": 1, "move": "next week"}],
        }
        errors = check(plan, strict=True)[0]
        self.assertTrue(any("usable spare comes before it is due" in e for e in errors), errors)
        self.assertEqual(check(plan)[0], [])  # a warning only without --strict
        fixed = copy.deepcopy(plan)
        fixed["blocks"][2]["start"] = "09:00"  # the must takes Wednesday's spare hour
        fixed["blocks"][3]["start"] = "10:00"  # the later work gives an hour on Thursday
        fixed["does_not_fit"] = [{"task": "r", "hours": 1, "move": "next week"}]
        self.assertEqual(check(fixed, strict=True)[0], [])

    def test_forced_slip_is_not_spare_in_the_wrong_place(self):
        # Round 11's break plan: the later work sits in 20-minute slots between meetings, so giving it
        # up frees no usable spare. The week keeps exactly its minimum, so the slip is forced.
        plan = {
            "format": "plan-my-week/1", "week_of": "2026-12-07", "buffer_share": 0.15,
            "working_hours": {"default": ["09:00", "11:00"]},
            "fixed": [{"day": "thu", "start": s, "end": e, "title": "Stand-up (invented)"}
                      for s, e in (("09:20", "09:30"), ("09:50", "10:00"), ("10:20", "10:30"), ("10:50", "11:00"))]
                     + [{"day": "fri", "start": "09:30", "end": "11:00", "title": "Training (invented)"}],
            "tasks": [
                {"id": "m", "title": "Mark the mocks (invented)", "hours": 6, "estimated": False, "due": "wed", "must": True},
                {"id": "r", "title": "Filing (invented)", "hours": 1 + 1 / 3, "estimated": True, "due": None},
            ],
            "blocks": [
                {"day": "mon", "start": "09:00", "end": "11:00", "task": "m"},
                {"day": "tue", "start": "09:00", "end": "11:00", "task": "m"},
                {"day": "wed", "start": "09:00", "end": "10:00", "task": "m"},
            ] + [{"day": "thu", "start": s, "end": e, "task": "r"}
                 for s, e in (("09:00", "09:20"), ("09:30", "09:50"), ("10:00", "10:20"), ("10:30", "10:50"))],
            "does_not_fit": [{"task": "m", "hours": 1, "move": "next week"}],
        }
        errors, _, summary = check(plan, strict=True)
        self.assertEqual(summary["week"]["usable_buffer"], summary["week"]["min_buffer"])
        self.assertFalse(any("usable spare comes before it is due" in e for e in errors), errors)

    def test_small_needless_slip_is_a_warning_only(self):
        # 4 h free on Monday only; 15% is 0.6 h, so 1 h spare. The must plans 2 h 40 and keeps 1 h 20.
        def week(end):
            h = (int(end[:2]) * 60 + int(end[3:]) - 540) / 60
            return {"format": "plan-my-week/1", "week_of": "2026-12-07", "buffer_share": 0.15,
                    "working_hours": {"default": None, "mon": ["09:00", "13:00"]}, "fixed": [],
                    "tasks": [{"id": "a", "title": "Report", "hours": 4, "estimated": True, "due": "mon"}],
                    "blocks": [{"day": "mon", "start": "09:00", "end": end, "task": "a"}],
                    "does_not_fit": [{"task": "a", "hours": round(4 - h, 4), "move": "ask", "note": "x"}]}
        errors, warnings, _ = check(week("11:40"), strict=True)
        self.assertEqual(errors, [])
        self.assertTrue(any("20 minutes" in w and "slip only what has to" in w for w in warnings), warnings)
        errors, warnings, _ = check(week("12:00"), strict=True)  # nothing more fits
        self.assertEqual(errors, [])
        self.assertFalse(any("slip only" in w for w in warnings), warnings)

    def test_small_slip_leaves_ten_minutes_and_uses_its_own_sliver(self):  # round 13
        def week(start, end, due_time=None):
            h = (int(end[:2]) * 60 + int(end[3:]) - int(start[:2]) * 60 - int(start[3:])) / 60
            task = {"id": "a", "title": "Report", "hours": 4, "estimated": True, "due": "mon"}
            if due_time:
                task["due_time"] = due_time
            return {"format": "plan-my-week/1", "week_of": "2026-12-07", "buffer_share": 0.15,
                    "working_hours": {"default": None, "mon": ["09:00", "13:00"]}, "fixed": [], "tasks": [task],
                    "blocks": [{"day": "mon", "start": start, "end": end, "task": "a"}],
                    "does_not_fit": [{"task": "a", "hours": round(4 - h, 4), "move": "ask", "note": "x"}]}
        said = lambda p: [w for w in check(p, strict=True)[1] if "slip only" in w]
        self.assertEqual(said(week("09:00", "11:40", "12:00")), [])  # only 10 minutes are left before 11:50
        self.assertTrue(said(week("09:25", "12:00")))  # the block could start at 9:00 and cost no usable spare
        self.assertEqual(said(week("09:00", "12:00")), [])

    def test_strict_needs_a_share(self):
        p = copy.deepcopy(PLAN)
        del p["buffer_share"]
        self.assertEqual(self.errors(p), [])
        self.assertTrue(any("no buffer_share" in e for e in check(p, strict=True)[0]))

    def test_overlapping_fixed_commitments_count_once(self):
        p = copy.deepcopy(PLAN)
        p["fixed"].append({"day": "mon", "start": "10:30", "end": "11:30", "title": "Overlapping call"})
        self.assertEqual(check(p)[2]["days"][0]["fixed"], 2.5)


class ToIcs(unittest.TestCase):
    def test_blocks_become_events_on_the_right_dates(self):
        ics = to_ics(PLAN, stamp="20261206T120000Z")
        self.assertTrue(ics.startswith("BEGIN:VCALENDAR\r\n"))
        self.assertTrue(ics.endswith("END:VCALENDAR\r\n"))
        self.assertEqual(ics.count("BEGIN:VEVENT"), 4)
        self.assertIn("DTSTART:20261207T090000", ics)  # Monday
        self.assertIn("DTSTART:20261210T090000", ics)  # Thursday
        self.assertIn("SUMMARY:Write the December newsletter", ics)
        self.assertNotIn("Team meeting", ics)

    def test_fixed_included_on_request_and_escaped(self):
        ics = to_ics(PLAN, with_fixed=True, stamp="20261206T120000Z")
        self.assertEqual(ics.count("BEGIN:VEVENT"), 7)
        self.assertIn("SUMMARY:Client call\\, Harbour Lane (invented)", ics)

    def test_same_input_same_file(self):
        self.assertEqual(to_ics(PLAN, stamp="20261206T120000Z"), to_ics(PLAN, stamp="20261206T120000Z"))

    def test_event_ids_survive_a_moved_block(self):
        p = copy.deepcopy(PLAN)
        p["blocks"][2]["day"], p["blocks"][2]["start"], p["blocks"][2]["end"] = "wed", "09:00", "10:30"
        uids = lambda x: [l for l in to_ics(x, stamp="20261206T120000Z").split("\r\n") if l.startswith("UID:")]
        self.assertEqual(uids(PLAN), uids(p))
        self.assertIn("UID:2026-12-07-t1-2@plan-my-week", to_ics(PLAN, stamp="20261206T120000Z"))

    def test_long_lines_fold(self):
        p = copy.deepcopy(PLAN)
        p["tasks"][1]["title"] = "A very long task title " * 6
        for line in to_ics(p, stamp="20261206T120000Z").split("\r\n"):
            self.assertLessEqual(len(line.encode("utf-8")), 75)

    def test_file_is_a_plain_calendar_not_a_scheduling_message(self):
        ics = to_ics(PLAN, stamp="20261206T120000Z")
        self.assertNotIn("METHOD:", ics)  # METHOD:PUBLISH would need an ORGANIZER (RFC 5546)

    def test_time_zone_writes_utc(self):
        try:
            import zoneinfo
            zoneinfo.ZoneInfo("America/New_York")
        except Exception:
            self.skipTest("no zoneinfo or no time zone database here")
        ny = to_ics(PLAN, stamp="20261206T120000Z", tz="America/New_York")
        self.assertIn("DTSTART:20261207T140000Z", ny)  # Monday 09:00 in New York, winter, is 14:00 UTC
        self.assertNotIn("DTSTART:20261207T090000\r\n", ny)
        london = to_ics(PLAN, stamp="20261206T120000Z", tz="Europe/London")
        self.assertIn("DTSTART:20261207T090000Z", london)  # December: London is on UTC
        self.assertIn("DTSTART:20261207T090000\r\n", to_ics(PLAN, stamp="20261206T120000Z"))  # floating without --tz
        with self.assertRaises(ValueError):
            to_ics(PLAN, tz="Not/AZone")

    def test_time_zone_across_a_clock_change(self):
        try:
            import zoneinfo
            zoneinfo.ZoneInfo("Europe/London")
        except Exception:
            self.skipTest("no zoneinfo or no time zone database here")
        p = copy.deepcopy(PLAN)
        p["week_of"] = "2027-03-22"  # London's clocks go forward on Sunday 28 March 2027, at 01:00
        p["working_hours"]["sun"] = ["00:00", "23:00"]
        p["blocks"] = [{"day": "fri", "start": "09:00", "end": "10:00", "task": "t2"},
                       {"day": "sun", "start": "03:00", "end": "03:30", "task": "t2"}]
        ics = to_ics(p, stamp="20261206T120000Z", tz="Europe/London")
        self.assertIn("DTSTART:20270326T090000Z", ics)  # Friday: still on UTC
        self.assertIn("DTSTART:20270328T020000Z", ics)  # Sunday 03:00 summer time is 02:00 UTC
        p["blocks"][1].update(start="01:00", end="01:30")  # skipped: 01:00 to 02:00 never happens
        with self.assertRaisesRegex(ValueError, "does not exist"):
            to_ics(p, stamp="20261206T120000Z", tz="Europe/London")
        p["week_of"] = "2027-10-25"  # clocks go back on Sunday 31 October 2027, 01:00 to 02:00 twice
        with self.assertRaisesRegex(ValueError, "happens twice"):
            to_ics(p, stamp="20261206T120000Z", tz="Europe/London")

    def test_week_of_must_be_monday(self):
        p = copy.deepcopy(PLAN)
        p["week_of"] = "2026-12-08"
        with self.assertRaises(ValueError):
            to_ics(p)

    def test_replan_cancels_removed_blocks_and_raises_sequence(self):
        p = copy.deepcopy(PLAN)
        del p["blocks"][3]  # the price list block is gone in the replan
        p["does_not_fit"][0]["hours"] = 6
        ics = to_ics(p, stamp="20261206T120000Z", previous=PLAN)
        self.assertEqual(ics.count("BEGIN:VEVENT"), 4)
        self.assertEqual(ics.count("STATUS:CANCELLED"), 1)
        self.assertIn("UID:2026-12-07-t3-1@plan-my-week", ics)
        self.assertNotIn("SEQUENCE:0", ics)
        self.assertIn("SEQUENCE:1", ics)
        self.assertIn("SEQUENCE:0", to_ics(PLAN, stamp="20261206T120000Z"))
        self.assertIn("SEQUENCE:3", to_ics(p, stamp="20261206T120000Z", sequence=3, previous=PLAN))
        other = copy.deepcopy(PLAN)
        other["week_of"] = "2026-12-14"
        with self.assertRaises(ValueError):
            to_ics(p, previous=other)


    def test_previous_calendar_file_raises_its_own_sequence(self):
        first = to_ics(PLAN, stamp="20261206T120000Z")
        p = copy.deepcopy(PLAN)
        del p["blocks"][3]  # the price list block is gone in the replan
        p["does_not_fit"][0]["hours"] = 6
        second = to_ics(p, stamp="20261207T120000Z", previous=first)
        self.assertEqual(second.count("SEQUENCE:1"), 4)
        self.assertEqual(second.count("STATUS:CANCELLED"), 1)
        third = to_ics(PLAN, stamp="20261208T120000Z", previous=second)  # it comes back
        self.assertEqual(third.count("SEQUENCE:2"), 4)
        self.assertNotIn("STATUS:CANCELLED", third)
        fourth = to_ics(p, stamp="20261209T120000Z", previous=second)  # still gone: one cancelled event, not two lines
        self.assertEqual(fourth.count("STATUS:CANCELLED"), 1)
        with self.assertRaisesRegex(ValueError, "not above"):
            to_ics(p, sequence=1, previous=second)
        with self.assertRaisesRegex(ValueError, "did not write"):
            to_ics(p, previous=first.replace("@plan-my-week", "@elsewhere"))
        with self.assertRaisesRegex(ValueError, "same week"):
            to_ics(dict(PLAN, week_of="2026-12-14"), previous=first)

    def test_previous_calendar_file_leaves_fixed_commitments_alone(self):
        first = to_ics(PLAN, with_fixed=True, stamp="20261206T120000Z")
        self.assertNotIn("STATUS:CANCELLED", to_ics(PLAN, stamp="20261207T120000Z", previous=first))

    def test_task_id_that_starts_with_fixed_is_still_a_task(self):  # round 13
        p = copy.deepcopy(PLAN)
        for t in p["tasks"] + p["blocks"] + p["does_not_fit"]:
            for k in ("id", "task"):
                if t.get(k) == "t3":
                    t[k] = "fixed-tap"
        first = to_ics(p, stamp="20261206T120000Z")
        self.assertNotIn("Fixed commitment", first)
        p["blocks"] = [b for b in p["blocks"] if b.get("task") != "fixed-tap"]
        self.assertEqual(to_ics(p, stamp="20261207T120000Z", previous=first).count("STATUS:CANCELLED"), 1)

    def test_previous_file_with_doubled_returns_is_read(self):  # round 13: text output on Windows
        first = to_ics(PLAN, stamp="20261206T120000Z").replace("\r\n", "\r\r\n")
        self.assertIn("SEQUENCE:1", to_ics(PLAN, stamp="20261207T120000Z", previous=first))


class Schema(unittest.TestCase):
    SCHEMA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "references", "plan-my-week-1.schema.json")

    def test_schema_loads_and_names_every_top_level_field(self):
        with open(self.SCHEMA, encoding="utf-8") as fh:
            schema = json.load(fh)
        self.assertEqual(schema["properties"]["format"]["const"], "plan-my-week/1")
        self.assertTrue(set(PLAN) <= set(schema["properties"]))
        self.assertEqual(set(schema["$defs"]["day"]["enum"]), {"mon", "tue", "wed", "thu", "fri", "sat", "sun"})

    def test_sample_plan_validates_when_jsonschema_is_installed(self):
        try:
            import jsonschema
        except ImportError:
            self.skipTest("jsonschema is not installed; the scripts themselves need no packages")
        with open(self.SCHEMA, encoding="utf-8") as fh:
            schema = json.load(fh)
        jsonschema.validate(PLAN, schema)
        bad = copy.deepcopy(PLAN)
        bad["does_not_fit"][0]["move"] = "later"
        with self.assertRaises(jsonschema.ValidationError):
            jsonschema.validate(bad, schema)


if __name__ == "__main__":
    unittest.main(verbosity=1)
