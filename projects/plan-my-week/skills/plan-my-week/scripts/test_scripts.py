#!/usr/bin/env python3
"""Tests for check_plan.py and plan_to_ics.py. Run: python3 test_scripts.py (standard library only).
The plan below is invented."""
import copy
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check_plan import check  # noqa: E402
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
    "does_not_fit": [{"task": "t3", "hours": 3, "move": "next week", "note": "Start the rest on Monday"}],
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

    def test_week_of_must_be_monday(self):
        p = copy.deepcopy(PLAN)
        p["week_of"] = "2026-12-08"
        with self.assertRaises(ValueError):
            to_ics(p)


if __name__ == "__main__":
    unittest.main(verbosity=1)
