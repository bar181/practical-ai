"""test_scripts.py: tests for the Feedback themes scripts. Run: python3 test_scripts.py
Standard library only. The comments below are invented.
"""
import copy
import json
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from check_digest import check  # noqa: E402
from compare_digests import compare  # noqa: E402
from fb_common import norm, quote_in, urgent_hits  # noqa: E402
from number_comments import from_csv, from_text, number  # noqa: E402
from render_digest import render  # noqa: E402
from check_reply import key, parse  # noqa: E402

GOOD = {
    "format": "feedback-themes/1",
    "source": "invented café reviews",
    "comments": [
        {"id": "C1", "text": "Coffee was cold by the time it reached my table."},
        {"id": "C2", "text": "Lovely staff, really friendly."},
        {"id": "C3", "text": "Waited 25 minutes for a latte. Cold when it came."},
        {"id": "C4", "text": "The barista remembered my name — so kind!"},
        {"id": "C5", "text": "My son had an allergic reaction to the 'nut-free' brownie."},
        {"id": "C6", "text": "Parking is impossible."},
    ],
    "themes": [
        {"id": "T1", "name": "Slow or cold drinks", "mood": "unhappy", "count": 2, "percent": 33,
         "next_step": "Time the queue at the morning peak",
         "quotes": [{"comment": "C3", "text": "Waited 25 minutes for a latte."},
                    {"comment": "C1", "text": "Coffee was cold"}]},
        {"id": "T2", "name": "Friendly staff", "mood": "happy", "count": 2,
         "quotes": [{"comment": "C4", "text": "The barista remembered my name - so kind!"}]},
        {"id": "T3", "name": "Allergen labelling", "mood": "unhappy", "count": 1,
         "quotes": [{"comment": "C5", "text": "allergic reaction to the 'nut-free' brownie"}]},
    ],
    "coding": {"C1": {"theme": "T1"}, "C2": {"theme": "T2"}, "C3": {"theme": "T1"},
               "C4": {"theme": "T2"}, "C5": {"theme": "T3"}, "C6": {"theme": "OTHER"}},
    "urgent": [{"comment": "C5", "why": "Safety: an allergic reaction", "quote": "My son had an allergic reaction",
                "move": "Pull the brownie and call the customer"}],
    "headline": {"total": 6, "top_theme": "T1", "top_count": 2, "urgent": 1},
}


def write(path, data):
    with open(path, "w", encoding="utf-8") as f:
        f.write(data if isinstance(data, str) else json.dumps(data))


def codes(report, kind="errors"):
    return sorted({m.split()[0] for m in report[kind]})


class Helpers(unittest.TestCase):
    def test_norm_and_quote(self):
        self.assertEqual(norm("a “b”—c  d"), 'a "b"-c d')
        self.assertTrue(quote_in("Waited 25 minutes", "Waited 25  minutes for a latte"))
        self.assertTrue(quote_in("Waited ... latte", "Waited 25 minutes for a latte"))
        self.assertFalse(quote_in("latte ... Waited", "Waited 25 minutes for a latte"))
        self.assertFalse(quote_in("waited 25 minutes", "Waited 25 minutes"))  # case kept
        self.assertFalse(quote_in("", "anything"))

    def test_urgent_words(self):
        self.assertEqual([c for c, _ in urgent_hits("I want a REFUND now")], ["money or leaving"])
        self.assertEqual(urgent_hits("The courtyard was lovely"), [])  # 'court' only at a word start
        self.assertEqual([c for c, _ in urgent_hits("my lawyer will hear of it")], ["legal"])
        self.assertEqual([c for c, _ in urgent_hits("I will take you to court")], ["legal"])


class Checker(unittest.TestCase):
    def test_good_digest_passes(self):
        r = check(copy.deepcopy(GOOD))
        self.assertTrue(r["ok"], r["errors"])
        self.assertEqual(r["tally"]["T1"]["count"], 2)
        self.assertEqual(r["tally"]["OTHER"]["count"], 1)
        self.assertEqual(codes(r, "warnings"), ["W6"])  # T3 has one comment; UrgentGroup shows the fix

    def test_wrong_format(self):
        d = copy.deepcopy(GOOD); d["format"] = "x"
        self.assertIn("E1", codes(check(d)))

    def test_uncoded_comment(self):
        d = copy.deepcopy(GOOD); del d["coding"]["C6"]
        self.assertIn("E3", codes(check(d)))

    def test_coding_unknown_comment(self):
        d = copy.deepcopy(GOOD); d["coding"]["C9"] = {"theme": "T1"}
        self.assertIn("E4", codes(check(d)))

    def test_count_does_not_match(self):
        d = copy.deepcopy(GOOD); d["themes"][0]["count"] = 3
        self.assertIn("E5", codes(check(d)))

    def test_percent_does_not_match(self):
        d = copy.deepcopy(GOOD); d["themes"][0]["percent"] = 50
        self.assertIn("E5", codes(check(d)))

    def test_empty_theme(self):
        d = copy.deepcopy(GOOD)
        d["themes"].append({"id": "T4", "name": "Prices"})
        r = check(d)
        self.assertTrue(r["ok"])  # a saved theme may have no comments this time
        self.assertIn("W4", codes(r, "warnings"))
        d["themes"][-1]["quotes"] = [{"comment": "C6", "text": "Parking"}]
        self.assertIn("E8", codes(check(d)))

    def test_theme_without_quote(self):
        d = copy.deepcopy(GOOD); d["themes"][0]["quotes"] = []
        self.assertIn("E6", codes(check(d)))

    def test_duplicate_key(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = os.path.join(tmp, "d.json")
            body = json.dumps(GOOD).replace('"C2": {"theme": "T2"}', '"C2": {"theme": "T2"}, "C2": {"theme": "T1"}')
            write(p, body)
            from fb_common import load
            self.assertIn("E12", codes(check(load(p))))

    def test_percent_must_round(self):
        d = copy.deepcopy(GOOD); d["themes"][0]["percent"] = 34  # 2 of 6 is 33.3%
        self.assertIn("E5", codes(check(d)))

    def test_one_comment_theme(self):
        self.assertIn("W6", codes(check(copy.deepcopy(GOOD)), "warnings"))  # T3 holds only C5

    def test_long_next_step(self):
        d = copy.deepcopy(GOOD); d["themes"][0]["next_step"] = "one two three four five six seven eight nine"
        self.assertIn("W5", codes(check(d), "warnings"))

    def test_security_words(self):
        self.assertEqual([c for c, _ in urgent_hits("verbose mode prints my API key")], ["security"])

    def test_paraphrased_quote(self):
        d = copy.deepcopy(GOOD); d["themes"][0]["quotes"][0]["text"] = "Waited nearly half an hour for a latte."
        self.assertIn("E7", codes(check(d)))

    def test_quote_from_other_theme(self):
        d = copy.deepcopy(GOOD); d["themes"][1]["quotes"].append({"comment": "C1", "text": "Coffee was cold"})
        self.assertIn("E8", codes(check(d)))

    def test_also_allows_quote(self):
        d = copy.deepcopy(GOOD)
        d["coding"]["C3"] = {"theme": "T1", "also": ["T2"]}
        d["themes"][1]["quotes"].append({"comment": "C3", "text": "Cold when it came."})
        self.assertTrue(check(d)["ok"])

    def test_urgent_quote_invented(self):
        d = copy.deepcopy(GOOD); d["urgent"][0]["quote"] = "My son was rushed to hospital"
        self.assertIn("E9", codes(check(d)))

    def test_headline_wrong(self):
        d = copy.deepcopy(GOOD); d["headline"]["total"] = 7; d["headline"]["top_theme"] = "T3"
        self.assertIn("E10", codes(check(d)))

    def test_urgent_missed_is_warning(self):
        d = copy.deepcopy(GOOD); d["urgent"] = []; del d["headline"]["urgent"]
        r = check(d)
        self.assertTrue(r["ok"])
        self.assertIn("W1", codes(r, "warnings"))

    def test_duplicate_comment_warning(self):
        d = copy.deepcopy(GOOD)
        d["comments"].append({"id": "C7", "text": "Parking is  impossible."}); d["coding"]["C7"] = {"theme": "OTHER"}
        self.assertIn("W3", codes(check(d), "warnings"))

    def test_too_much_other(self):
        d = copy.deepcopy(GOOD)
        for i in range(7, 10):
            d["comments"].append({"id": f"C{i}", "text": f"Unrelated remark {i}"}); d["coding"][f"C{i}"] = "OTHER"
        d["headline"]["total"] = 9
        d["themes"][0].pop("percent")
        self.assertIn("W2", codes(check(d), "warnings"))

    def test_cli_exit_codes(self):
        with tempfile.TemporaryDirectory() as tmp:
            good, bad = os.path.join(tmp, "g.json"), os.path.join(tmp, "b.json")
            write(good, GOOD); d = copy.deepcopy(GOOD); d["themes"][0]["count"] = 9
            write(bad, d)
            run = lambda p, *a: subprocess.run([sys.executable, os.path.join(HERE, "check_digest.py"), p, *a],
                                               capture_output=True, text=True).returncode
            self.assertEqual(run(good), 0)
            self.assertEqual(run(bad), 1)
            d2 = copy.deepcopy(GOOD); d2["urgent"] = []; del d2["headline"]["urgent"]
            write(good, d2)
            self.assertEqual(run(good), 0)
            self.assertEqual(run(good, "--strict"), 1)


class UrgentGroup(unittest.TestCase):
    """An urgent comment that fits no theme is coded URGENT and shown once, in Act today."""
    def digest(self):
        d = copy.deepcopy(GOOD)
        d["themes"] = [t for t in d["themes"] if t["id"] != "T3"]
        d["coding"]["C5"] = {"theme": "URGENT"}
        return d

    def test_passes_and_renders_once(self):
        d = self.digest()
        self.assertTrue(check(d)["ok"], check(d)["errors"])
        self.assertEqual(check(d)["warnings"], [])
        md = render(d)
        self.assertNotIn("| Allergen", md)
        self.assertIn("**Act today (1):** C5", md)
        self.assertIn("Tally: 2 + 2 + 1 + 1 = 6.", md)

    def test_urgent_code_needs_urgent_entry(self):
        d = self.digest(); d["urgent"] = []; del d["headline"]["urgent"]
        self.assertIn("E9", codes(check(d)))

    def test_round_trip(self):
        md = render(self.digest())
        d = parse(md)
        self.assertEqual(d["coding"]["C5"]["theme"], "URGENT")
        self.assertEqual(d["urgent"][0]["move"], "Pull the brownie and call the customer")

    def test_half_up(self):
        from fb_common import pct
        self.assertEqual(pct(2, 16), 13)
        self.assertEqual(pct(1, 8), 13)
        self.assertEqual(pct(1, 3), 33)


class Sample(unittest.TestCase):
    def test_sample_digest_passes(self):
        from fb_common import load
        ref = os.path.join(HERE, "..", "references")
        r = check(load(os.path.join(ref, "sample-digest.json")))
        self.assertTrue(r["ok"], r["errors"])
        with open(os.path.join(ref, "digest.schema.json"), encoding="utf-8") as f:
            json.load(f)  # parses


class Numbering(unittest.TestCase):
    def test_text_blocks(self):
        comments, dropped = number(from_text("\n\nFirst one.\n\nSecond\nstill second.\n\n\n\nThird."))
        self.assertEqual([c["id"] for c in comments], ["C1", "C2", "C3"])
        self.assertEqual(comments[1]["text"], "Second\nstill second.")
        self.assertEqual(dropped, 1)

    def test_lines(self):
        comments, _ = number(from_text("a\n\nb\nc", lines=True))
        self.assertEqual([c["text"] for c in comments], ["a", "b", "c"])

    def test_csv_guesses_column(self):
        texts, col = from_csv("id,rating,Review text\n1,5,Great\n2,1,\n3,2,\"Slow, cold\"\n")
        self.assertEqual(col, "Review text")
        comments, dropped = number(texts)
        self.assertEqual([c["text"] for c in comments], ["Great", "Slow, cold"])
        self.assertEqual(dropped, 1)


class Compare(unittest.TestCase):
    def test_labels(self):
        this = copy.deepcopy(GOOD)
        last = copy.deepcopy(GOOD)
        last["themes"] = [t for t in last["themes"] if t["id"] != "T3"]
        last["themes"].append({"id": "T9", "name": "Prices", "quotes": [{"comment": "C5", "text": "brownie"}]})
        last["coding"]["C5"] = {"theme": "T9"}
        last["coding"]["C2"] = {"theme": "T1"}
        r = {row["theme"]: row["label"] for row in compare(last, this)["rows"]}
        self.assertEqual(r["Allergen labelling"], "new")
        self.assertEqual(r["Prices"], "gone")
        self.assertEqual(r["Friendly staff"], "rising")
        self.assertEqual(r["Slow or cold drinks"], "falling")
        self.assertEqual(r["Other"], "steady")

    def test_exact_shares(self):
        # 1 of 6 (16.7%) to 2 of 10 (20%) is 3.3 points: steady at the default step of 5.
        last, this = copy.deepcopy(GOOD), copy.deepcopy(GOOD)
        for i in range(7, 11):
            this["comments"].append({"id": f"C{i}", "text": f"x{i}"}); this["coding"][f"C{i}"] = "OTHER"
        this["coding"]["C7"] = {"theme": "T3"}
        rows = {row["theme"]: row for row in compare(last, this)["rows"]}
        self.assertEqual(rows["Allergen labelling"]["label"], "steady")
        self.assertAlmostEqual(rows["Allergen labelling"]["change_points"], 3.3, places=1)


class Render(unittest.TestCase):
    def test_render_good(self):
        md = render(copy.deepcopy(GOOD))
        self.assertTrue(md.startswith("**6 comments read. 1 needs action today. The biggest theme: Slow or cold drinks, tied with Friendly staff (2 of 6, 33%).**"))
        self.assertIn("## Act today", md)
        self.assertIn("Tally: 2 + 2 + 1 + 1 = 6.", md)

    def test_render_refuses_errors(self):
        d = copy.deepcopy(GOOD); d["themes"][0]["count"] = 5
        with self.assertRaises(ValueError):
            render(d)


class Reply(unittest.TestCase):
    """A chat reply read back into the format, then checked."""
    def setUp(self):
        self.md = render(copy.deepcopy(GOOD))

    def run_reply(self, md):
        with tempfile.TemporaryDirectory() as tmp:
            c, r = os.path.join(tmp, "c.json"), os.path.join(tmp, "r.md")
            write(c, {"format": "feedback-themes/1", "comments": GOOD["comments"]})
            write(r, md)
            p = subprocess.run([sys.executable, os.path.join(HERE, "check_reply.py"), c, r],
                               capture_output=True, text=True)
            return p.returncode, p.stdout

    def test_name_key(self):
        self.assertEqual(key("**Charged twice (urgent)**"), key("Charged twice"))
        self.assertEqual(key("Other"), "other")

    def test_parse_rendered(self):
        d = parse(self.md)
        self.assertEqual(d["headline"]["total"], 6)
        self.assertEqual(d["coding"]["C6"]["theme"], "OTHER")
        self.assertEqual(len(d["urgent"]), 1)

    def test_rendered_reply_passes(self):
        code, out = self.run_reply(self.md)
        self.assertEqual(code, 0, out)

    def test_bad_quote_anywhere_fails(self):
        code, out = self.run_reply(self.md + '\nKeep doing: "The barista knew everyone" (C4)\n')
        self.assertEqual(code, 1)
        self.assertIn("E7", out)

    def test_comment_listed_twice_fails(self):
        code, out = self.run_reply(self.md.replace("C2, C4", "C2, C4, C1"))
        self.assertEqual(code, 1)
        self.assertIn("E3", out)

    def test_invented_act_today_quote(self):
        md = self.md.replace('"My son had an allergic reaction"', '"My son was rushed to hospital"')
        code, out = self.run_reply(md)
        self.assertEqual(code, 1)
        self.assertIn("E9", out)

    def test_sorted_count_and_tally(self):
        code, out = self.run_reply(self.md.replace("Slow or cold drinks (2):** C1, C3", "Slow or cold drinks (3):** C1, C3"))
        self.assertEqual(code, 1)
        self.assertIn("E5 the sorted line", out)
        code, out = self.run_reply(self.md.replace("= 6.", "= 7."))
        self.assertEqual(code, 1)
        self.assertIn("E10", out)

    def test_tie_in_headline(self):
        d = copy.deepcopy(GOOD)
        md = render(d)
        self.assertIn("Slow or cold drinks, tied with Friendly staff (2 of 6, 33%)", md)
        self.assertEqual(self.run_reply(md)[0], 0)

    def test_unreadable_reply(self):
        code, out = self.run_reply("Customers are broadly happy.")
        self.assertEqual(code, 2)


if __name__ == "__main__":
    unittest.main(verbosity=1)
