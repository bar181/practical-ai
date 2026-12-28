#!/usr/bin/env python3
"""Tests for check_journey.py and build_explainer.py. Run: python3 test_journey.py"""
import copy
import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from check_journey import calc_steps, calculate, check, numbers, report, sci_values  # noqa: E402
from build_explainer import build  # noqa: E402
from draft_quiz import draft  # noqa: E402

EXAMPLE = HERE.parents[2] / "base" / "examples" / "harbour-lane-bikes" / "journey.json"
BASE = EXAMPLE.parent
GOOD = json.loads(EXAMPLE.read_text(encoding="utf-8"))
ZOOM = HERE.parents[2] / "base" / "examples" / "cosmic-zoom" / "journey.json"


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

    def test_page_carries_the_quiz_scene_and_moments(self):
        page = build(GOOD, BASE)[0]
        for part in ('id="quiz"', 'id="map"', "m-draw", "Check yourself", '"quiz":['):
            self.assertIn(part, page)

    def test_data_cannot_close_the_script(self):
        j = copy.deepcopy(GOOD)
        j["title"] = "Bikes </script><b>"
        page = build(j, BASE)[0]
        self.assertEqual(page.count("</script>"), 1)
        self.assertIn("Bikes &lt;/script&gt;&lt;b&gt;", page)


class Moments(unittest.TestCase):
    """J10: a moment is one the stage knows, and the picture has what it moves."""

    def stop(self, moment, picture=None, measure=None):
        j = copy.deepcopy(GOOD)
        j["stops"][1]["moment"] = moment
        if picture is not None:
            j["stops"][1]["picture"] = picture
        if measure is not None:
            j["stops"][1]["measure"] = measure
        return check(j, BASE)

    def test_example_moments_pass(self):
        self.assertTrue(all(s.get("moment") for s in GOOD["stops"]))
        self.assertNotIn("J10", rules(check(GOOD, BASE)))

    def test_draw_needs_a_real_stroke(self):
        for picture in ("<rect fill='currentColor' stroke='none' x='1' y='1' width='9' height='9'/>",
                        "<desc>no stroke here</desc><rect fill='currentColor' x='1' y='1' width='9' height='9'/>",
                        "<g stroke='currentColor'><rect stroke-dasharray='4 4' x='1' y='1' width='9' height='9'/></g>"):
            self.assertIn("J10", rules(self.stop("draw", picture)), picture)

    def test_classes_are_whole_names_outside_comments(self):
        self.assertIn("J10", rules(self.stop("reveal", "<g class='part-r1'/><g class='part-r2'/>")))
        self.assertIn("J10", rules(self.stop("reveal", "<!-- class='r1' class='r2' --><g fill='none' stroke='currentColor'/>")))
        self.assertIn("J10", rules(self.stop("fill", "<rect class='a f-bar' x='1' y='1' width='9' height='9'/>")))
        self.assertNotIn("J10", rules(self.stop("fill", "<rect class=f x='1' y='1' width='9' height='9'/>")))

    def test_count_needs_digits(self):
        self.assertIn("J10", rules(self.stop("count", measure="½ of the stand")))

    def test_unknown_moment_fails(self):
        self.assertIn("J10", rules(self.stop("explode")))
        self.assertIn("J10", rules(self.stop(["draw", 3])))

    def test_reveal_needs_r1_and_r2(self):
        self.assertIn("J10", rules(self.stop("reveal", "<circle class='r1' cx='5' cy='5' r='4'/>")))
        self.assertNotIn("J10", rules(self.stop("reveal", "<circle class='r1' cx='5' cy='5' r='4'/><circle class='a r2' cx='9' cy='5' r='4'/>")))

    def test_fill_needs_a_part_f(self):
        self.assertIn("J10", rules(self.stop("fill", "<rect class='a' x='1' y='1' width='9' height='9'/>")))
        self.assertNotIn("J10", rules(self.stop("fill", "<rect class='a f' x='1' y='1' width='9' height='9'/>")))

    def test_count_needs_a_figure(self):
        self.assertIn("J10", rules(self.stop("count", measure="Side by side")))

    def test_draw_needs_strokes(self):
        self.assertIn("J10", rules(self.stop("draw", "<rect class='a' x='1' y='1' width='9' height='9'/>")))

    def test_scene_must_be_known(self):
        j = copy.deepcopy(GOOD)
        j["axis"]["scene"] = "carousel"
        self.assertIn("J1", rules(check(j, BASE)))
        j["axis"]["scene"] = "stack"
        self.assertTrue(check(j, BASE)["ok"])


class Tips(unittest.TestCase):
    def test_tip_figures_must_be_backed(self):
        j = copy.deepcopy(GOOD)
        j["stops"][1]["tip"] = "Say: it only takes 5 minutes."
        self.assertIn("J4", rules(check(j, BASE)))

    def test_tip_figures_count_on_screen(self):
        bare = copy.deepcopy(GOOD)
        for s in bare["stops"]:
            s.pop("tip", None)
        self.assertGreater(check(GOOD, BASE)["figures"], check(bare, BASE)["figures"])

    def test_tip_label_holds_no_figures(self):
        j = copy.deepcopy(GOOD)
        j["tip_label"] = "Say it in 5 words"
        self.assertIn("J4", rules(check(j, BASE)))


class Quiz(unittest.TestCase):
    """J11: the quiz teaches only what the stops back."""

    def q(self, **change):
        j = copy.deepcopy(GOOD)
        j["quiz"] = [dict({"stop": "check-in", "ask": "How long does check-in take?",
                           "choices": ["5 minutes", "10 minutes", "20 minutes"], "answer": 1}, **change)]
        return check(j, BASE)

    def test_example_quiz_passes_and_is_counted(self):
        r = check(GOOD, BASE)
        self.assertTrue(r["ok"], r["errors"])
        self.assertEqual(r["quiz"], len(GOOD["quiz"]))

    def test_right_answer_not_backed_fails(self):
        self.assertIn("J11", rules(self.q(choices=["5 minutes", "15 minutes", "20 minutes"])))

    def test_wrong_answer_the_stop_supports_fails(self):
        r = self.q(stop="the-repair", ask="How long is a standard service on the stand?",
                   choices=["45 minutes", "12 bookings", "90 minutes"], answer=0)
        self.assertIn("J11", rules(r))

    def test_words_answer_traced_to_a_quote(self):
        ok = self.q(stop="the-tag", ask="Where does the tag number go?",
                    choices=["Only on the ticket", "On the ticket, the photos and the invoice"], answer=1)
        self.assertTrue(ok["ok"], ok["errors"])
        bad = self.q(stop="the-tag", ask="Where does the tag number go?",
                     choices=["On the bell", "On the ticket, the photos and the invoice"], answer=0)
        self.assertIn("J11", rules(bad))

    def test_unknown_stop_bad_answer_and_shapes_fail(self):
        self.assertIn("J11", rules(self.q(stop="nowhere")))
        self.assertIn("J11", rules(self.q(answer=3)))
        self.assertIn("J11", rules(self.q(answer=True)))
        self.assertIn("J11", rules(self.q(choices=["10 minutes"], answer=0)))
        self.assertIn("J11", rules(self.q(choices=["10 minutes", "10  minutes"], answer=0)))

    def test_right_figure_with_the_wrong_unit_fails(self):
        self.assertIn("J11", rules(self.q(choices=["5 minutes", "10 hours", "20 minutes"])))
        ok = self.q(choices=["5 minutes", "10 minutes", "10 hours"])  # 10 hours is not what the stop says
        self.assertTrue(ok["ok"], ok["errors"])

    def test_words_match_whole_words_without_quote_marks(self):
        for choice in ("a", "Tick"):  # "tick" is inside "ticket"
            self.assertIn("J11", rules(self.q(stop="the-tag", ask="Where?", choices=[choice, "On the bell"], answer=0)))

    def test_same_question_twice_and_too_many_fail(self):
        j = copy.deepcopy(GOOD)
        j["quiz"] = GOOD["quiz"] + [GOOD["quiz"][0]]
        self.assertIn("J11", rules(check(j, BASE)))
        j["quiz"] = [dict(q, ask=q["ask"] + " " + "?" * k) for k in range(2) for q in GOOD["quiz"]][:11]
        self.assertIn("J11", rules(check(j, BASE)))

    def test_bound_choices_warn(self):
        r = self.q(stop="test-ride", ask="How long is the test ride?", choices=["At least 5 minutes", "At least 50 minutes"], answer=0)
        self.assertIn("J11", rules(r, "warnings"))

    def test_question_figures_must_be_backed(self):
        self.assertIn("J11", rules(self.q(ask="After the 3 minute walk round, how long is check-in?")))

    def test_answer_backed_only_by_open_fact_fails(self):
        j = copy.deepcopy(GOOD)
        j["stops"][1]["facts"].append({"says": "most wait 3 minutes [check]", "source": "[check]"})
        j["quiz"] = [{"stop": "check-in", "ask": "How long do most wait?", "choices": ["3 minutes", "9 minutes"], "answer": 0}]
        self.assertIn("J11", rules(check(j, BASE)))


class SaidSources(unittest.TestCase):
    def test_a_source_said_in_chat_is_allowed_and_flagged(self):
        j = copy.deepcopy(GOOD)
        j["sources"]["S"] = {"title": "The owner, in chat", "said": "the owner said on 24 December 2026"}
        j["stops"][1]["facts"][0] = {"says": "check-in takes 15 minutes", "source": "S", "quote": "Check-in takes 15 minutes."}
        j["stops"][1]["measure"] = "15 minutes"
        j["stops"][1]["narration"] = "Fifteen minutes, side by side with the customer."
        j["quiz"] = [q for q in j["quiz"] if q["stop"] != "check-in"]
        r = check(j, BASE)
        self.assertTrue(r["ok"], r["errors"])
        self.assertIn("J5", rules(r, "warnings"))
        j["sources"]["S"] = {"title": "Nobody"}
        self.assertIn("J5", rules(check(j, BASE)))


class DraftQuiz(unittest.TestCase):
    def test_draft_passes_the_checker_and_is_stable(self):
        bare = copy.deepcopy(GOOD)
        bare.pop("quiz")
        quiz, _ = draft(bare, BASE)
        self.assertGreaterEqual(len(quiz), 5)
        bare["quiz"] = quiz
        r = check(bare, BASE)
        self.assertTrue(r["ok"], r["errors"])
        self.assertEqual(quiz, draft(copy.deepcopy(GOOD), BASE)[0])

    def test_never_offers_a_true_wrong_answer(self):
        j = copy.deepcopy(GOOD)
        j["stops"][0]["measure"] = "12 bookings a day"
        quiz, _ = draft(j, BASE)
        booking = next(q for q in quiz if q["stop"] == "booking")
        self.assertNotIn("24 bookings a day", booking["choices"])  # 24 is on that stop (24 hours)

    def test_skips_bounds_ones_and_names_them(self):
        j = copy.deepcopy(GOOD)
        j["stops"][1]["measure"] = "1 walk round"
        j["stops"][1]["narration"] = "Side by side with the customer."
        j["stops"][1]["facts"].append({"says": "1 walk round", "source": "H", "quote": "Walk round the bike with the customer", "calc": "10 / 10"})
        quiz, skipped = draft(j, BASE)
        stops = {q["stop"] for q in quiz}
        self.assertNotIn("test-ride", stops)  # "At least 5 minutes": "at least 2" is also true
        self.assertTrue(any(x.startswith("test-ride") for x in skipped))
        self.assertNotIn("check-in", stops)

    def test_no_share_above_100_percent(self):
        from draft_quiz import variants
        self.assertTrue(all(float(v) <= 100 for v in variants("80", percent=True)))
        self.assertNotIn("1", variants("2"))

    def test_answer_position_turns(self):
        quiz, _ = draft(GOOD, BASE)
        self.assertEqual([q["answer"] for q in quiz][:3], [0, 1, 2])

    def test_wrong_answers_come_from_other_stops_first(self):
        quiz, _ = draft(GOOD, BASE)
        check_in = next(q for q in quiz if q["stop"] == "check-in")
        self.assertIn("45 minutes", check_in["choices"])  # the repair's figure: a real mix-up

    def test_refuses_a_failing_journey(self):
        j = copy.deepcopy(GOOD)
        j["stops"][1]["narration"] += " Most wait 3 minutes."
        with self.assertRaises(ValueError):
            draft(j, BASE)


class OpenFigures(unittest.TestCase):
    """Milestone 3: scientific notation, and figures worked out from figures not yet checked."""
    AU = {"title": "AU", "url": "https://example.org/au", "opened": "2026-12-28"}

    def journey(self, facts, value=2.992e11):
        return {"title": "T", "question": "Q?", "axis": {"kind": "size", "scale": "log"}, "yardstick": {"name": "You", "value": 1.7},
                "sources": {"A": self.AU, "S": {"title": "S", "url": "https://example.org/s"}},
                "stops": [{"id": f"s{i}", "name": f"Stop", "narration": "N.", "value": v,
                           "facts": [{"says": f"{v:g} m", "source": "A", "quote": f"{v:g} m"}]} for i, v in ((1, 1.0), (2, 10.0))]
                         + [{"id": "orbit", "name": "Orbit", "narration": "N.", "measure": "2 AU across", "value": value, "facts": facts}]}

    AUQ = "exactly 149,597,870,700 m"

    def test_scientific_notation_is_read_whole(self):
        self.assertEqual(round(sci_values("1.6 × 10⁻³⁵ m")[0][0] / 1.6e-35, 6), 1.0)
        self.assertEqual(sci_values("about 2.992 x 10^11 m")[0][1], {"2.992", "10", "11"})
        self.assertEqual(sci_values("12,742 km"), [])

    def test_a_calc_from_an_open_figure_is_open_not_an_error(self):
        facts = [{"says": "2 AU across [check]", "source": "S", "quote": "[check]"},
                 {"says": "2 AU is about 2.992 × 10¹¹ m", "source": "A", "quote": self.AUQ, "calc": "2 * 149597870700"}]
        r = check(self.journey(facts))
        self.assertTrue(r["ok"], r["errors"])
        self.assertEqual(r["open_checks"], 2)  # the open figure, and the figure worked out from it
        self.assertIn("worked out from 2", " ".join(w["message"] for w in r["warnings"]))

    def test_a_calc_with_wrong_arithmetic_still_fails_when_open(self):
        facts = [{"says": "2 AU across [check]", "source": "S", "quote": "[check]"},
                 {"says": "2 AU is about 3.5 × 10¹¹ m", "source": "A", "quote": self.AUQ, "calc": "2 * 149597870700"}]
        self.assertIn("J6", rules(check(self.journey(facts, 3.5e11))))

    def test_a_unit_number_stated_by_an_open_fact_is_open(self):
        facts = [{"says": "60 AU across [check]", "source": "S", "quote": "[check]"},
                 {"says": "60 AU is about 8.976 × 10¹² m", "source": "A", "quote": self.AUQ, "calc": "60 * 149597870700"}]
        j = self.journey(facts, 8.976e12)
        j["stops"][2]["measure"] = "60 AU across"
        r = check(j)
        self.assertTrue(r["ok"], r["errors"])
        self.assertEqual(r["open_checks"], 2)  # 60 is a unit, but here it is the open count of AU

    def test_a_calc_from_a_figure_nobody_states_still_fails(self):
        facts = [{"says": "2 AU is about 2.992 × 10¹¹ m", "source": "A", "quote": self.AUQ, "calc": "2 * 149597870700"}]
        self.assertIn("J6", rules(check(self.journey(facts))))

    def test_value_stated_only_by_an_open_fact_is_listed_not_an_error(self):
        facts = [{"says": "2 AU, about 2.992 × 10¹¹ m, across [check]", "source": "S", "quote": "[check]"}]
        r = check(self.journey(facts))
        self.assertTrue(r["ok"], r["errors"])
        self.assertNotIn("J3", rules(r))

    def test_report_never_says_traced_while_checks_are_open(self):
        facts = [{"says": "2 AU, about 2.992 × 10¹¹ m, across [check]", "source": "S", "quote": "[check]"}]
        text = report(check(self.journey(facts)), "j.json")
        self.assertIn("PASS WITH OPEN CHECKS", text)
        self.assertNotIn("every figure is traced", text)


class CosmicZoom(unittest.TestCase):
    """The checked journey of Cosmic Zoom: 38 stops, every figure open until its source is quoted."""

    def setUp(self):
        self.j = json.loads(ZOOM.read_text(encoding="utf-8"))
        self.r = check(self.j, ZOOM.parent)

    def test_passes_with_every_unquoted_figure_open(self):
        self.assertTrue(self.r["ok"], self.r["errors"])
        self.assertEqual(self.r["stops"], 38)
        self.assertGreater(self.r["open_checks"], 0)
        self.assertEqual(self.r["sourced"], 0)  # no figure on screen is quoted yet: none may claim to be

    def test_values_run_from_planck_to_the_observable_universe(self):
        values = [s["value"] for s in self.j["stops"]]
        self.assertEqual(values, sorted(values))
        self.assertAlmostEqual(values[0], 1.6e-35)
        self.assertEqual(next(s["value"] for s in self.j["stops"] if s["id"] == "human"), self.j["yardstick"]["value"])

    def test_build_refuses_without_draft_and_says_draft_with_it(self):
        page, _ = build(self.j, ZOOM.parent)
        self.assertIsNone(page)
        page, _ = build(self.j, ZOOM.parent, draft=True)
        self.assertIn("DRAFT", page)
        # the page marks the figures worked out from open ones as open too: it never claims more than the checker
        self.assertEqual(page.count('"open":true'), self.r["open_checks"])
        self.assertIn("prefers-reduced-motion", page)
        self.assertNotIn("<script src", page)


class OpenFigureHoles(unittest.TestCase):
    """Holes an engineer agent found in milestone 3's first round, 28 December 2026, each closed."""
    LY = "1 light-year = 9460730472580800 metres (exactly)"

    def journey(self, facts, value=4.011e16, measure="4.24 light-years"):
        return {"title": "T", "question": "Q?", "axis": {"kind": "size", "scale": "log"}, "yardstick": {"name": "You", "value": 1.7},
                "sources": {"L": {"title": "LY", "url": "https://example.org/ly", "opened": "2026-12-28"},
                            "S": {"title": "S", "url": "https://example.org/s"}},
                "stops": [{"id": f"s{i}", "name": "Stop", "narration": "N.", "value": v,
                           "facts": [{"says": f"{v:g} m", "source": "L", "quote": f"{v:g} m"}]} for i, v in ((1, 1.0), (2, 10.0))]
                         + [{"id": "star", "name": "Star", "narration": "N.", "measure": measure, "value": value, "facts": facts}]}

    def open_fact(self, quote="[check]"):
        return {"says": "4.24 light-years away [check]", "source": "S", "quote": quote}

    def calc(self, expr="4.24 * 9460730472580800", says="4.24 light-years is about 4.011 × 10¹⁶ m"):
        return {"says": says, "source": "L", "quote": self.LY, "calc": expr}

    def assertOpen(self, facts, **kw):
        r = check(self.journey(facts, **kw))
        self.assertTrue(r["ok"], r["errors"])
        self.assertEqual(r["sourced"], 0, "an open figure came out backed")
        return r

    def test_an_open_facts_own_quote_backs_nothing(self):
        self.assertOpen([self.open_fact("Proxima Centauri is 4.24 light-years away."), self.calc()])

    def test_an_unrelated_quote_with_the_same_number_does_not_back_an_open_input(self):
        facts = [self.open_fact(), {"says": "a ticket costs 4.24 dollars", "source": "L", "quote": "The ticket costs 4.24 dollars."}, self.calc()]
        r = check(self.journey(facts))
        self.assertIn([2, 2], r["open_facts"])  # the calc is open

    def test_an_open_figure_spelled_from_units_is_open(self):
        r = check(self.journey([self.open_fact(), self.calc("(12*24+100+24+12)/100 * 9460730472580800")]))
        self.assertIn([2, 1], r["open_facts"])
        self.assertIn(4.24, calc_steps("(12*24+100+24+12)/100 * 2"))

    def test_a_correct_sum_is_not_opened_by_an_unrelated_open_figure(self):
        self.assertNotIn(540, calc_steps("12 * 45 / 60"))  # 12 * 45 holds a quoted 45: not a spelled figure

    def test_an_open_calc_is_still_redone(self):
        r = check(self.journey([self.open_fact(), {**self.calc(says="about 9 × 10²⁰ m"), "says": "about 9 × 10²⁰ m [check]"}]))
        self.assertIn("J6", rules(r))

    def test_notation_needs_a_caret_or_superscript(self):
        self.assertEqual(sci_values("3 x 105 m"), [])
        self.assertEqual(sci_values("2 × 10 6"), [])
        self.assertAlmostEqual(sci_values("2 × 10^6")[0][0], 2e6)

    def test_parts_of_notation_do_not_state_a_value(self):
        r = check(self.journey([{"says": "4.011 × 10¹⁶ m [check]", "source": "S", "quote": "[check]"}], value=4.011, measure="4.011 m"))
        self.assertIn("J3", rules(r))

    def test_a_superscript_exponent_is_its_own_figure(self):
        self.assertEqual(numbers("4 × 10¹⁶ m"), ["4", "10", "16"])
        self.assertNotIn("1016", numbers("10¹⁶"))

    def test_a_fact_that_is_not_an_object_is_an_error_and_indexes_hold(self):
        j = self.journey([None, self.open_fact(), self.calc()])
        r = check(j)
        self.assertIn("J5", rules(r))
        r = check(self.journey(["text", self.open_fact(), self.calc()]))
        self.assertFalse(r["ok"])
        page, _ = build(j, BASE, draft=True)
        self.assertIsNone(page)

    def test_the_ratio_from_an_open_value_is_marked_on_the_page(self):
        j = self.journey([self.open_fact(), self.calc()])
        r = check(j)
        self.assertEqual(r["open_value_stops"], [2])
        page, _ = build(j, BASE, draft=True)
        self.assertIn('"value_open":true', page)


if __name__ == "__main__":
    unittest.main(verbosity=1)
