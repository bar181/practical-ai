#!/usr/bin/env python3
"""Tests for check_journey.py and build_explainer.py. Run: python3 test_journey.py"""
import copy
import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from check_journey import calculate, check, numbers  # noqa: E402
from build_explainer import build  # noqa: E402

EXAMPLE = HERE.parents[2] / "base" / "examples" / "harbour-lane-bikes" / "journey.json"
BASE = EXAMPLE.parent
GOOD = json.loads(EXAMPLE.read_text(encoding="utf-8"))


def rules(result, kind="errors"):
    return {item["rule"] for item in result[kind]}


class Numbers(unittest.TestCase):
    def test_commas_decimals_superscripts_ranges(self):
        self.assertEqual(numbers("1,000 people"), ["1000"])
        self.assertEqual(numbers("2.50 m"), ["2.5"])
        self.assertEqual(numbers("1.6 × 10⁻³⁵ m"), ["1.6", "10", "35"])
        self.assertEqual(numbers("12–18 months"), ["12", "18"])
        self.assertEqual(numbers("ten minutes"), [])

    def test_calculate_is_arithmetic_only(self):
        self.assertEqual(calculate("12 * 45 / 60"), 9.0)
        self.assertEqual(calculate("(85 + 40) - 5"), 120.0)
        for bad in ("__import__('os')", "len('abc')", "x + 1"):
            with self.assertRaises(ValueError):
                calculate(bad)


class Checker(unittest.TestCase):
    def run_check(self, journey):
        return check(journey, BASE)

    def test_worked_example_passes(self):
        r = self.run_check(GOOD)
        self.assertTrue(r["ok"], r["errors"])
        self.assertEqual(r["figures"], r["sourced"])
        self.assertEqual(r["open_checks"], 0)

    def test_unsourced_number_in_narration_fails(self):
        j = copy.deepcopy(GOOD)
        j["stops"][1]["narration"] += " Most customers wait 3 minutes."
        r = self.run_check(j)
        self.assertIn("J4", rules(r))

    def test_figure_written_as_digit_when_source_has_a_word_fails(self):
        j = copy.deepcopy(GOOD)
        j["stops"][11]["measure"] = "3 days later"
        self.assertIn("J4", rules(self.run_check(j)))

    def test_quote_not_in_local_source_fails(self):
        j = copy.deepcopy(GOOD)
        j["stops"][1]["facts"][0]["quote"] = "Check-in takes 15 minutes."
        j["stops"][1]["facts"][0]["says"] = "check-in takes 15 minutes"
        j["stops"][1]["measure"] = "15 minutes"
        self.assertIn("J5", rules(self.run_check(j)))

    def test_fact_number_missing_from_its_quote_fails(self):
        j = copy.deepcopy(GOOD)
        j["stops"][1]["facts"][1]["says"] = "photographed from 2 sides"
        self.assertIn("J5", rules(self.run_check(j)))

    def test_unknown_source_fails(self):
        j = copy.deepcopy(GOOD)
        j["stops"][0]["facts"][0]["source"] = "Z"
        self.assertIn("J5", rules(self.run_check(j)))

    def test_wrong_arithmetic_fails(self):
        j = copy.deepcopy(GOOD)
        j["stops"][5]["facts"][2]["says"] = "$135"
        j["stops"][5]["comparison"] = "A standard service plus that margin is $135."
        r = self.run_check(j)
        self.assertIn("J6", rules(r))

    def test_calculation_with_unquoted_input_fails(self):
        j = copy.deepcopy(GOOD)
        j["stops"][5]["facts"][2]["calc"] = "85 + 40 + 0 * 33"
        self.assertIn("J6", rules(self.run_check(j)))

    def test_duplicate_and_bad_ids_fail(self):
        j = copy.deepcopy(GOOD)
        j["stops"][1]["id"] = "booking"
        j["stops"][2]["id"] = "The Tag"
        self.assertIn("J2", rules(self.run_check(j)))

    def test_log_axis_must_run_one_way(self):
        j = copy.deepcopy(GOOD)
        j["axis"] = {"kind": "size", "scale": "log"}
        for k, s in enumerate(j["stops"]):
            s["value"] = 10.0 ** k
        self.assertTrue(self.run_check(j)["ok"])
        j["stops"][4]["value"] = 1.0
        self.assertIn("J3", rules(self.run_check(j)))

    def test_check_mark_is_open_not_silent(self):
        j = copy.deepcopy(GOOD)
        j["stops"][0]["facts"].append({"says": "about 400 customers a month [check]", "source": "[check]", "quote": ""})
        r = self.run_check(j)
        self.assertTrue(r["ok"])
        self.assertEqual(r["open_checks"], 1)
        self.assertIn("J7", rules(r, "warnings"))

    def test_unsafe_picture_fails(self):
        for bad in ("<script>alert(1)</script>", "<circle onload='x()'/>", "<a href='https://x'>", "<foreignObject/>"):
            j = copy.deepcopy(GOOD)
            j["stops"][0]["picture"] = bad
            self.assertIn("J9", rules(self.run_check(j)), bad)

    def test_picture_css_and_links_fail(self):
        for bad in ("<style>@import url(https://x/y.css)</style>", "<rect style='fill:url(https://x/p.png)'/>", "<a><circle/></a>"):
            j = copy.deepcopy(GOOD)
            j["stops"][0]["picture"] = bad
            self.assertIn("J9", rules(self.run_check(j)), bad)

    def test_digits_drawn_in_a_picture_count(self):
        j = copy.deepcopy(GOOD)
        j["stops"][0]["picture"] += "<text x='10' y='20'>99%</text>"
        self.assertIn("J4", rules(self.run_check(j)))

    def test_extra_number_in_calculated_fact_fails(self):
        j = copy.deepcopy(GOOD)
        j["stops"][5]["facts"][2]["says"] = "$125, or about 3 hours of work"
        self.assertIn("J6", rules(self.run_check(j)))

    def test_figure_backed_only_by_open_fact_is_not_sourced(self):
        j = copy.deepcopy(GOOD)
        j["stops"][0]["facts"].append({"says": "about 400 customers a month", "source": "[check]"})
        j["stops"][0]["plain"] += " About 400 customers a month."
        r = self.run_check(j)
        self.assertTrue(r["ok"])
        self.assertEqual(r["figures"] - r["sourced"], 1)
        self.assertEqual(r["open_checks"], 1)

    def test_numbers_outside_stops_fail(self):
        for field in ("title", "question", "closing"):
            j = copy.deepcopy(GOOD)
            j[field] = "In 5 easy steps"
            self.assertIn("J4", rules(self.run_check(j)), field)

    def test_accent_must_be_a_hex_colour(self):
        j = copy.deepcopy(GOOD)
        j["theme"]["accent"] = "url(https://x/y.png)"
        self.assertIn("J9", rules(self.run_check(j)))

    def test_yardstick_values_need_a_fact(self):
        j = copy.deepcopy(GOOD)
        j["axis"] = {"kind": "size", "scale": "log"}
        j["yardstick"] = {"name": "You", "value": 1.7}
        for k, s in enumerate(j["stops"]):
            s["value"] = 10.0 ** k
        self.assertIn("J3", rules(self.run_check(j)))
        for k, s in enumerate(j["stops"]):
            s["facts"].append({"says": f"{10 ** k:g}", "source": "H", "quote": "x", "calc": f"10 ** {k}"})
        self.assertNotIn("J3", rules(self.run_check(j)))

    def test_scale_must_match(self):
        self.assertEqual(numbers("10 million bikes, 45% of them"), ["10 million", "45%"])
        for text in ("10 million bikes", "10% of bikes"):
            j = copy.deepcopy(GOOD)
            j["stops"][1]["plain"] = text  # the quote says 10 minutes
            self.assertIn("J4", rules(self.run_check(j)), text)

    def test_fractions_and_circled_digits_count(self):
        j = copy.deepcopy(GOOD)
        j["stops"][1]["plain"] = "About ¾ of customers wait; see ⑦."
        self.assertIn("J4", rules(self.run_check(j)))

    def test_calculation_of_units_only_fails(self):
        j = copy.deepcopy(GOOD)
        j["stops"][0]["facts"].append({"says": "7000 riders", "source": "H", "quote": "x", "calc": "7 * 1000"})
        j["stops"][0]["plain"] = "Trusted by 7000 riders."
        self.assertIn("J6", rules(self.run_check(j)))

    def test_footer_and_yardstick_name_hold_no_figures(self):
        j = copy.deepcopy(GOOD)
        j["invented"] = "Trusted by 4000 riders."
        self.assertIn("J4", rules(self.run_check(j)))
        j = copy.deepcopy(GOOD)
        j["yardstick"] = {"name": "A 2 metre door", "value": 2}
        self.assertIn("J4", rules(self.run_check(j)))

    def test_picture_title_text_counts(self):
        j = copy.deepcopy(GOOD)
        j["stops"][0]["picture"] += "<title>Rated 98 out of 100</title>"
        self.assertIn("J4", rules(self.run_check(j)))

    def test_source_url_must_be_http(self):
        j = copy.deepcopy(GOOD)
        j["sources"]["W"] = {"title": "x", "url": "javascript:alert(1)", "opened": "2026-12-23"}
        self.assertIn("J9", rules(self.run_check(j)))

    def test_long_narration_warns(self):
        j = copy.deepcopy(GOOD)
        j["stops"][0]["narration"] = " ".join(["word"] * 45)
        self.assertIn("J8", rules(self.run_check(j), "warnings"))

    def test_wrong_shapes_are_reported_not_crashed(self):
        for bad in ([], {"title": "t", "question": "q", "axis": "steps", "stops": "none"},
                    {"title": "t", "question": "q", "axis": {"kind": "steps"}, "stops": [{"id": "a", "facts": "x"}]}):
            r = self.run_check(bad)
            self.assertFalse(r["ok"])

    def test_same_verdict_every_time(self):
        self.assertEqual(json.dumps(self.run_check(GOOD)), json.dumps(self.run_check(copy.deepcopy(GOOD))))


class Builder(unittest.TestCase):
    def test_builds_one_self_contained_page(self):
        page, result = build(GOOD, BASE)
        self.assertTrue(result["ok"])
        self.assertIsNotNone(page)
        for stop in GOOD["stops"]:
            self.assertIn(f'"id":"{stop["id"]}"', page)
        for must in ("prefers-reduced-motion", 'aria-live="polite"', "hashchange", "ArrowRight"):
            self.assertIn(must, page)
        self.assertNotIn("/*JOURNEY_DATA*/", page)
        self.assertNotIn("<script src", page)
        self.assertNotIn("<link rel=\"stylesheet\"", page)

    def test_refuses_failing_journey(self):
        j = copy.deepcopy(GOOD)
        j["stops"][1]["narration"] += " It takes 99 seconds."
        page, result = build(j, BASE)
        self.assertIsNone(page)
        self.assertFalse(result["ok"])

    def test_open_checks_need_draft(self):
        j = copy.deepcopy(GOOD)
        j["stops"][0]["facts"].append({"says": "400 a month [check]", "source": "[check]"})
        self.assertIsNone(build(j, BASE)[0])
        page = build(j, BASE, draft=True)[0]
        self.assertIn("DRAFT", page)

    def test_data_cannot_close_the_script(self):
        j = copy.deepcopy(GOOD)
        j["title"] = "Bikes </script><b>"
        page = build(j, BASE)[0]
        self.assertEqual(page.count("</script>"), 1)
        self.assertIn("Bikes &lt;/script&gt;&lt;b&gt;", page)


if __name__ == "__main__":
    unittest.main(verbosity=1)
