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
from check_reply import key, parse, watching_themes  # noqa: E402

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
        {"id": "T2", "name": "Friendly staff", "mood": "happy", "count": 2, "next_step": "Tell the team",
         "quotes": [{"comment": "C4", "text": "The barista remembered my name - so kind!"}]},
        {"id": "T3", "name": "Allergen labelling", "mood": "unhappy", "count": 1, "next_step": "Check the labels",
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
        self.assertIn("**Act today only (1):** C5", md)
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
        r = {row["theme"]: row["label"] for row in compare(last, this, least=0)["rows"]}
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


class ThirdRound(unittest.TestCase):
    """Faults found on 16 December 2026: each test failed before its fix."""

    def reply(self, d=None):
        d = copy.deepcopy(d or GOOD)
        d.update({"keep_doing": 'The staff: "so kind!" (C4)', "quiet_signal": "Parking (C6).",
                  "notes": ["One comment per line.", "Shares are rounded."],
                  "other_quotes": [{"comment": "C6", "text": "Parking is impossible."}]})
        return render(d)

    def run_reply(self, reply, *flags):
        with tempfile.TemporaryDirectory() as tmp:
            c, r, out = (os.path.join(tmp, n) for n in ("c.json", "r.md", "out.json"))
            write(c, GOOD); write(r, reply)
            p = subprocess.run([sys.executable, os.path.join(HERE, "check_reply.py"), c, r, "--json", "--save", out, *flags],
                               capture_output=True, text=True)
            saved = None
            if os.path.exists(out):
                with open(out, encoding="utf-8") as f:
                    saved = json.load(f)
            return p.returncode, json.loads(p.stdout) if p.stdout.startswith("{") else p, saved

    def test_round_trip_keeps_every_part(self):
        first = self.reply()
        code, report, saved = self.run_reply(first)
        self.assertEqual(code, 0, report)
        self.assertEqual(saved["urgent"][0]["quote"], "My son had an allergic reaction")
        self.assertEqual(saved["notes"], ["One comment per line.", "Shares are rounded."])
        self.assertEqual(render(saved), first)

    def test_no_headline_fails(self):
        code, report, _ = self.run_reply(self.reply().split("\n", 1)[1])
        self.assertEqual(code, 1)
        self.assertIn("E10", codes(report))

    def test_headline_share_and_total(self):
        for a, b in (("33%).**", "40%).**"), ("(2 of 6", "(2 of 7")):
            code, report, _ = self.run_reply(self.reply().replace(a, b, 1))
            self.assertEqual(code, 1, (a, b))
            self.assertIn("E10", codes(report))

    def test_tied_headline_may_say_each(self):
        reply = self.reply().replace("33%).**", "33% each).**", 1)
        self.assertIn("each", reply)
        self.assertEqual(self.run_reply(reply)[0], 0)

    def test_missing_part_warns(self):
        reply = self.reply()
        cut = reply[:reply.index("## Worth watching")] + reply[reply.index("## Every comment"):]
        code, report, _ = self.run_reply(cut)
        self.assertEqual(code, 0)
        self.assertIn("W7", codes(report, "warnings"))

    def test_bar_and_newline_in_a_quote(self):
        d = copy.deepcopy(GOOD)
        d["comments"][5]["text"] = "Parking is | impossible.\nReally."
        d["other_quotes"] = [{"comment": "C6", "text": "Parking is | impossible.\nReally."}]
        row = next(l for l in render(d).splitlines() if l.startswith("| Other"))
        from check_reply import cells
        self.assertEqual(len(cells(row)), 5)
        self.assertIn("Parking is | impossible. Really.", cells(row)[3])

    def test_saved_theme_may_be_quiet(self):
        d = copy.deepcopy(GOOD); d["themes"][2]["saved"] = True
        d["themes"].append({"id": "T4", "name": "Prices", "saved": True})
        self.assertEqual(codes(check(d), "warnings"), [])
        self.assertEqual(codes(self.run_reply(self.reply(), "--saved")[1], "warnings"), [])

    def test_stdin_and_unreadable_input(self):
        def run(script, *args, stdin=""):
            return subprocess.run([sys.executable, os.path.join(HERE, script), *args], input=stdin,
                                  capture_output=True, text=True)
        self.assertEqual(run("check_digest.py", "-", stdin=json.dumps(GOOD)).returncode, 0)
        for script, args, stdin in (("check_digest.py", ["nope.json"], ""), ("check_digest.py", ["-"], "[1]"),
                                    ("check_digest.py", ["-"], "{bad"), ("check_reply.py", ["nope.txt", "nope.md"], "")):
            p = run(script, *args, stdin=stdin)
            self.assertEqual(p.returncode, 2, (script, args))
            self.assertNotIn("Traceback", p.stderr)
            self.assertIn("CANNOT READ", p.stderr)


class BrokenOnPurpose(unittest.TestCase):
    """The misses and false alarms an agent new to the tool found on 16 December 2026."""

    def digest(self, change):
        d = copy.deepcopy(GOOD)
        change(d)
        return check(d)

    def script(self, name, *args, stdin=""):
        return subprocess.run([sys.executable, os.path.join(HERE, name), *args], input=stdin, capture_output=True, text=True)

    def reply(self, reply, *flags):
        with tempfile.TemporaryDirectory() as tmp:
            c, r = os.path.join(tmp, "c.json"), os.path.join(tmp, "r.md")
            write(c, GOOD); write(r, reply)
            p = self.script("check_reply.py", c, r, *flags)
            return p.returncode, p.stdout + p.stderr

    GOOD_REPLY = render({**copy.deepcopy(GOOD), "keep_doing": 'The staff: "so kind!" (C4)', "quiet_signal": "Parking (C6).",
                         "notes": ["One comment per line."], "other_quotes": [{"comment": "C6", "text": "Parking is impossible."}]})

    def test_digest_errors(self):
        def twice(d): d["urgent"].append(dict(d["urgent"][0]))
        def no_why(d): d["urgent"][0]["why"] = ""
        def as_other(d): d["coding"]["C5"] = {"theme": "OTHER"}; d["themes"].pop()
        def same_name(d): d["themes"][2]["name"] = "friendly  staff"
        def called_other(d): d["themes"][2]["name"] = "Other"
        def keep(d): d["keep_doing"] = '"Best coffee in town" (C1)'
        def other(d): d["other_quotes"] = [{"comment": "C6", "text": "No parking"}]
        def text_percent(d): d["themes"][0]["percent"] = "33%"
        def text_quote(d): d["themes"][0]["quotes"] = ["Coffee was cold"]
        def half_word(d): d["themes"][0]["quotes"][0]["text"] = "aited 25"
        for change, code in ((twice, "E9"), (no_why, "E9"), (as_other, "E9"), (same_name, "E11"), (called_other, "E11"),
                             (keep, "E7"), (other, "E7"), (text_percent, "E1"), (text_quote, "E1"), (half_word, "E7")):
            self.assertIn(code, codes(self.digest(change)), change.__name__)

    def test_digest_warnings(self):
        def negative(d): d["comments"][1]["text"] = "Cant fault them"; d["themes"][1]["quotes"][0] = {"comment": "C2", "text": "fault them"}
        def mood(d): d["themes"][0]["mood"] = "furious"
        self.assertIn("W8", codes(self.digest(negative), "warnings"))
        self.assertIn("W9", codes(self.digest(mood), "warnings"))

    def test_looked_at_answers_w1(self):
        def moan(d): d["comments"][5]["text"] = "Too many password rules"
        def seen(d): moan(d); d["looked_at"] = {"C6": "a moan about the rules"}
        self.assertIn("W1", codes(self.digest(moan), "warnings"))
        self.assertNotIn("W1", codes(self.digest(seen), "warnings"))

    def test_comments_as_collected(self):
        with tempfile.TemporaryDirectory() as tmp:
            c, d = os.path.join(tmp, "c.json"), os.path.join(tmp, "d.json")
            write(d, GOOD); write(c, GOOD)
            self.assertEqual(self.script("check_digest.py", d, "--comments", c).returncode, 0)
            more = copy.deepcopy(GOOD); more["comments"].append({"id": "C7", "text": "The wasp nest by the door."}); write(c, more)
            p = self.script("check_digest.py", d, "--comments", c)
            self.assertEqual(p.returncode, 1); self.assertIn("E13 C7", p.stdout)

    def test_wrong_replies_fail(self):
        g = self.GOOD_REPLY
        self.assertEqual(self.reply(g)[0], 0, self.reply(g)[1])
        for a, b, code in (
                ('"My son had an allergic reaction"', "my boy nearly died", "E9"),           # no quotation marks
                ('"My son had an allergic reaction"', "'my boy nearly died'", "E9"),         # single marks
                ('"Coffee was cold" (C1)', '*never warm* (C1)', "E7"),                       # a quote it cannot read
                ('"Coffee was cold" (C1)', '"never warm" - C1', "E7"),
                ('"Coffee was cold" (C1)', '"He said "no" and Coffee was cold" (C1)', "E7"),  # invented start, real end
                ("2 (33%) | unhappy", "2 comments, 33% | unhappy", "E5"),
                ("1 (17%) | mixed", "2 (33%) | mixed", "E5"),                                # the Other row
                ("tied with Friendly staff", "tied with Allergen labelling", "E10")):
            self.assertIn(a, g)
            status, out = self.reply(g.replace(a, b, 1))
            self.assertEqual(status, 1, (b, out)); self.assertIn("ERROR  " + code, out, b)

    def test_urgent_row_in_the_themes_table(self):
        d = copy.deepcopy(GOOD)
        d["themes"].pop(); d["coding"]["C5"] = {"theme": "URGENT"}
        g = render(d)
        row = '| Act today, fits no theme | `██` 1 (17%) | unhappy | "My son" (C5) | |\n| Other |'
        status, out = self.reply(g.replace("| Other |", row, 1))
        self.assertEqual(status, 1); self.assertIn("shown once", out)

    def test_other_layouts_pass(self):
        g = self.GOOD_REPLY
        import re
        for name, r in {
                "numbered headings": re.sub(r"^## ", "## 2. ", g, flags=re.M),
                "emoji": g.replace("## Act", "## \U0001F6A8 Act"),
                "no bullets": re.sub(r"^- \*\*(.+?):\*\*", r"\1:", g, flags=re.M),
                "numbered lines": re.sub(r"^- ", "1. ", g, flags=re.M),
                "no last bar": re.sub(r" \|$", "", g, flags=re.M),
                "square brackets": re.sub(r"\((C\d)\)", r"[\1]", g),
                "italics": re.sub(r'"([^"]+)" \(C', r'*"\1"* (C', g),
                "number first": g.replace('"so kind!" (C4)', '(C4 "so kind!", C2)'),
                "windows line ends": g.replace("\n", "\r\n")}.items():
            self.assertNotEqual(r, g, name)
            status, out = self.reply(r)
            self.assertEqual(status, 0, (name, out))

    def test_strict_and_save(self):
        self.assertEqual(self.reply(self.GOOD_REPLY, "--strict")[0], 1)  # W6: T3 has one comment
        self.assertEqual(self.reply(self.GOOD_REPLY, "--strict", "--saved")[0], 0)
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "x.json")
            status, text = self.reply(self.GOOD_REPLY.replace("so kind!", "so rude!"), "--save", out)
            self.assertEqual(status, 1); self.assertIn("NOT SAVED", text); self.assertFalse(os.path.exists(out))

    def test_unknown_option(self):
        for name in ("check_digest.py", "check_reply.py", "render_digest.py", "compare_digests.py", "number_comments.py"):
            p = self.script(name, "x", "--stirct")
            self.assertEqual(p.returncode, 2, name); self.assertNotIn("Traceback", p.stderr)

    def test_compare(self):
        a, b = copy.deepcopy(GOOD), copy.deepcopy(GOOD)
        a["themes"][0]["name"], b["themes"][0]["name"] = "Can't get a hot drink", "Can\u2019t get a hot drink."
        self.assertNotIn("new", [r["label"] for r in compare(a, b)["rows"]])
        # Exactly five points is a move: 1 of 15, then 7 of 60.
        def week(n, total):
            return {"themes": [{"id": "T1", "name": "X"}], "comments": [{}] * total,
                    "coding": {f"C{i}": {"theme": "T1" if i < n else "OTHER"} for i in range(total)}}
        self.assertEqual(next(r["label"] for r in compare(week(1, 15), week(7, 60), least=0)["rows"] if r["theme"] == "X"), "rising")
        with tempfile.TemporaryDirectory() as tmp:
            good, bad = os.path.join(tmp, "g.json"), os.path.join(tmp, "b.json")
            broken = copy.deepcopy(GOOD); del broken["coding"]["C6"]
            write(good, GOOD); write(bad, broken)
            self.assertEqual(self.script("compare_digests.py", good, good).returncode, 0)
            self.assertEqual(self.script("compare_digests.py", good, bad).returncode, 1)
            for step in ("0", "five"):
                self.assertEqual(self.script("compare_digests.py", good, good, "--step", step).returncode, 2)

    def test_csv(self):
        raw = "comment_id,body\n77,Great service\n78,Too slow\n"
        self.assertEqual(from_csv(raw)[1], "body")
        p = self.script("number_comments.py", "-", "--column", "body", stdin=raw)
        self.assertEqual([c["text"] for c in json.loads(p.stdout)["comments"]], ["Great service", "Too slow"])
        p = self.script("number_comments.py", "-", "--column", "body", stdin=raw + "79,Great, until it caught fire\n")
        self.assertEqual(p.returncode, 2); self.assertIn("row 3", p.stderr)

    def test_round_three_digests(self):
        def typo(d): d["urgnt"] = d.pop("urgent")
        def own(d): d["x_run"] = 7
        def no_comment(d): d["keep_doing"] = "The staff (C2, C88)"
        def looked(d): d["looked_at"] = {"C99": "read"}
        def in_why(d): d["urgent"][0]["why"] = 'They wrote "he stopped breathing twice"'
        def in_step(d): d["themes"][0]["next_step"] = 'Answer "I will sue" (C1)'
        def blank(d): d["themes"][2]["name"] = " "
        def others(d): d["themes"][2]["name"] = "Others"
        def letter(d): d["themes"][0]["quotes"][0]["text"] = "a"
        self.assertTrue(self.digest(own)["ok"])
        for change, code in ((typo, "E1"), (looked, "E4"), (in_step, "E7"),
                             (blank, "E11"), (others, "E11"), (letter, "E7")):
            self.assertIn(code, codes(self.digest(change)), change.__name__)

        def loose(d): d["keep_doing"] = 'One said "the best cafe in the world"'
        def own_name(d): d["notes"] = ['"Slow or cold drinks" leads; say "keep these themes"']
        def no_move(d): d["urgent"][0]["move"] = ""
        def five(d): d["notes"] = ["n"] * 5
        def cut_if(d): d["comments"][1]["text"] = "Lovely if the staff were friendly"; d["themes"][1]["quotes"][0] = {
            "comment": "C2", "text": "the staff were friendly"}
        for change, code in ((in_why, "W10"), (loose, "W10"), (no_comment, "W15"), (no_move, "W13"), (five, "W5"), (cut_if, "W8")):
            self.assertIn(code, codes(self.digest(change), "warnings"), change.__name__)
        self.assertNotIn("W10", codes(self.digest(own_name), "warnings"))

    def test_round_three_replies(self):
        g = self.GOOD_REPLY
        for a, b, status, code in (
                ("Tally: 2 + 2 + 1 + 1 = 6", "Tally: 3 + 1 + 1 + 1 = 6", 1, "E10"),
                ('"Coffee was cold" (C1)', '"Coffee was cold" (C1); "worst cafe ever"', 1, "E7"),
                ("## Act today", "**7 comments read. None need action today.**\n\n## Act today", 1, "E10")):
            self.assertIn(a, g)
            got, out = self.reply(g.replace(a, b, 1))
            self.assertEqual(got, status, (b, out)); self.assertIn("ERROR  " + code, out)
        self.assertIn("W15", self.reply(g.replace("## Notes\n", "## Notes\n\n- See C88.", 1))[1])
        rows = g.splitlines()
        slow = next(i for i, l in enumerate(rows) if l.startswith("| Slow"))
        rows.insert(slow + 2, rows.pop(slow))
        self.assertIn("W14", self.reply("\n".join(rows).replace("2 (33%) | happy", "1 (17%) | happy"))[1])

    def test_round_three_layouts(self):
        g = self.GOOD_REPLY
        for name, r in {"bold total": g.replace("1 = 6.", "1 = **6**."), "spaced percent": g.replace("%)", " %)"),
                        "of the total": g.replace("2 (33%)", "2 of 6 (33%)"),
                        "each": g.replace("(2 of 6, 33%)", "(2 of 6 each, 33%)"),
                        "two quotes, one number": g.replace('"Coffee was cold" (C1)', '"Coffee was cold"; "my table" (C1)')}.items():
            self.assertNotEqual(r, g, name)
            status, out = self.reply(r)
            self.assertEqual(status, 0, (name, out))

    def test_saved_list_in_a_reply(self):
        line = "\n```\nMy feedback themes (saved today)\nLast time (week 1, 6 comments, 1 urgent in all): %s\n```\n"
        good = "Slow or cold drinks 2; Friendly staff 2; Allergen labelling 1; Act today 0; Other 1"
        self.assertEqual(self.reply(self.GOOD_REPLY + line % good)[0], 0, self.reply(self.GOOD_REPLY + line % good)[1])
        for bad in (line % good.replace("staff 2", "staff 3"), line % good.replace("; Other 1", ""),
                    (line % good).replace("1 urgent", "2 urgent"), (line % good).replace("6 comments", "7 comments")):
            status, out = self.reply(self.GOOD_REPLY + bad)
            self.assertEqual(status, 1, bad); self.assertIn("E14", out)

    def test_recheck(self):
        def field(d): d["urgent"][0]["qoute"] = d["urgent"][0].pop("quote")
        def happy(d): d["coding"]["C5"] = {"theme": "T2"}; d["themes"].pop(); d["themes"][1]["count"] = 3
        self.assertIn("E1", codes(self.digest(field)))
        self.assertIn("W16", codes(self.digest(happy), "warnings"))
        g = self.GOOD_REPLY.replace("## Act today\n", "## Act today\n\nNone found: no comment mentions safety.\n", 1)
        self.assertEqual(self.reply(g)[0], 1)

    def test_a_thin_lead_is_said(self):
        d = copy.deepcopy(GOOD)
        d["comments"].append({"id": "C7", "text": "My tea was cold too."}); d["coding"]["C7"] = {"theme": "T1"}
        d["themes"][0]["count"] = 3; d["themes"][0].pop("percent"); d["headline"].update({"total": 7, "top_count": 3})
        one = render({**copy.deepcopy(d), "themes": d["themes"][:2], "coding": {**d["coding"], "C5": {"theme": "URGENT"}}})
        self.assertIn("(3 of 7, 43%), just ahead of Friendly staff (2).**", one)
        g = render(d)
        self.assertIn("(3 of 7, 43%), just ahead of Friendly staff (2) and Allergen labelling (1).**", g)
        with tempfile.TemporaryDirectory() as tmp:
            c, r = os.path.join(tmp, "c.json"), os.path.join(tmp, "r.md")
            write(c, d)
            for text, status, code in ((g, 0, ""), (one, 0, ""), (one.replace(", just ahead of Friendly staff (2)", ""), 0, "W17"),
                                       (one.replace("staff (2).**", "staff (1).**"), 1, "E10"),
                                       (g.replace("Friendly staff (2) and Allergen labelling (1).**", "2 others.**"), 0, ""),
                                       (g.replace(" and Allergen labelling (1).**", ".**"), 1, "E10")):
                write(r, text)
                p = self.script("check_reply.py", c, r)
                self.assertEqual(p.returncode, status, p.stdout); self.assertIn(code, p.stdout)
        self.assertIn("E10", self.reply(self.GOOD_REPLY.replace("33%).**", "33%), just ahead of Allergen labelling (1).**", 1))[1])

    def test_the_first_theme_with_no_name(self):
        def blank(d): d["themes"][0]["name"] = ""  # stopped with a traceback before 17 December 2026
        self.assertIn("E11", codes(self.digest(blank)))

    def test_nested_fields(self):
        def alos(d): d["coding"]["C1"]["alos"] = ["T2"]
        def totl(d): d["headline"]["totl"] = 9
        def txt(d): d["themes"][0]["quotes"][0]["note"] = "x"
        def definition(d): d["themes"][0]["definition"] = 'Late, like "I waited all day" (C1)'
        for change, code in ((alos, "E1"), (totl, "E1"), (txt, "E1"), (definition, "E7")):
            self.assertIn(code, codes(self.digest(change)), change.__name__)
        def short(d): d["urgent"][0]["why"] = 'They wrote "it exploded"'
        def hidden(d): d["keep_doing"] = 'One said "act today or my son dies"'
        for change in (short, hidden):
            self.assertIn("W10", codes(self.digest(change), "warnings"), change.__name__)

    def test_other_over_one_in_eight(self):
        def week(other, total):
            return {"format": "feedback-themes/1", "comments": [{"id": f"C{i}", "text": f"words {i}"} for i in range(total)],
                    "themes": [{"id": "T1", "name": "X", "quotes": [{"comment": f"C{total - 1}", "text": "words"}]}],
                    "coding": {f"C{i}": {"theme": "OTHER" if i < other else "T1"} for i in range(total)}}
        for other, total, warned in ((2, 14, False), (3, 24, False), (3, 23, True), (4, 17, True)):
            self.assertEqual("W2" in codes(check(week(other, total)), "warnings"), warned, (other, total))

    def test_no_next_step_in_a_reply(self):
        self.assertIn("W13", self.reply(self.GOOD_REPLY.replace("Tell the team", ""))[1])

    def test_saved_list_kept(self):
        block = ("\n```\nMy feedback themes (saved 1 May)\nSource: cards\n1. Slow or cold drinks: waits\n2. Friendly staff: praise\n"
                 "3. Allergen labelling%s: labels\nReplies: signed Rosa\n"
                 "Last time (week 1, 6 comments, 1 urgent in all): Slow or cold drinks 2; Friendly staff 2; Allergen labelling 1; Other 1\n```\n")
        with tempfile.TemporaryDirectory() as tmp:
            last = os.path.join(tmp, "last.md"); write(last, block % " (new)")
            good = self.GOOD_REPLY + block % ""
            self.assertEqual(self.reply(good, "--block", last)[0], 0, self.reply(good, "--block", last)[1])
            for a, b in (("Replies: signed Rosa\n", ""), ("Source: cards", "Source: the cards"), ("2. Friendly staff: praise\n", "")):
                status, out = self.reply(good.replace(a, b), "--block", last)
                self.assertEqual(status, 1, a); self.assertIn("E15", out)
            self.assertIn("E15", self.reply(self.GOOD_REPLY, "--block", last)[1])
            write(last, "nothing here")
            self.assertEqual(self.reply(good, "--block", last)[0], 2)
        self.assertIn("W18", self.reply(self.GOOD_REPLY + block % " (new)")[1])
        self.assertIn("W18", self.reply(self.GOOD_REPLY + (block % "").replace(", 1 urgent in all", ""))[1])

    def test_watching_holds_signs_with_no_theme(self):
        block = ("\n```\nMy feedback themes (saved 1 May)\nSource: cards\n1. Slow or cold drinks: waits\n2. Friendly staff: praise\n"
                 "3. Allergen labelling: labels\nReplies: signed Rosa\nWatching: %s\n"
                 "Last time (week 1, 6 comments, 1 urgent in all): Slow or cold drinks 2; Friendly staff 2; Allergen labelling 1; Other 1\n```\n")
        for line in ("cold drinks, 2 comments then 1", "staff friendly again (C2)"):
            status, out = self.reply(self.GOOD_REPLY + block % line)
            self.assertIn("W21", out, line)
            self.assertEqual(self.reply(self.GOOD_REPLY + block % line, "--strict")[0], 1, line)
        for line in ("a chipped mug (C5, week 1); urgent: allergen labels missing on the cake", "urgent: cold drinks spilt on a child",
                     "nothing yet", "the card machine was slow once"):
            self.assertNotIn("W21", self.reply(self.GOOD_REPLY + block % line)[1], line)
        # The 17 December slip: a counted theme on the line, in other words
        self.assertEqual(watching_themes("1. Pick-up runs late: dogs not ready\nWatching: late pick-ups, 2 in week 1"),
                         [("late pick-ups, 2 in week 1", "Pick-up runs late")])
        self.assertEqual(watching_themes("1. Pick-up runs late: dogs not ready\nWatching: fringe cut too short (C13, week 2)"), [])
        # A reviewer's false alarm on 18 December: "pick-up" counted as two words in common
        self.assertEqual(watching_themes("1. Pick-up runs late: dogs not ready\nWatching: loose dog at pick-up, gate open"), [])

    # A fresh agent's attack on 17 December 2026: each of these passed in silence, or crashed, before.

    def test_lists_where_one_id_belongs(self):
        def two_themes(d): d["coding"]["C1"]["theme"] = ["T1", "T2"]
        def two_comments(d): d["urgent"][0]["comment"] = ["C5", "C1"]
        def quote(d): d["themes"][0]["quotes"][0]["comment"] = ["C1"]
        def top(d): d["headline"]["top_theme"] = ["T1"]
        def also(d): d["coding"]["C1"]["also"] = [{"id": "T2"}]
        for change in (two_themes, two_comments, quote, top, also):
            self.assertIn("E1", codes(self.digest(change)), change.__name__)

    def test_cuts_that_turn_the_meaning(self):
        def text(d, t): d["comments"][0]["text"] = t; d["themes"][0]["quotes"].pop()
        def urgent(d): d["comments"][4]["text"] = "There was no warning on the brownie"; d["themes"][2]["quotes"][0]["text"] = "There was no warning"; d["urgent"][0]["quote"] = "warning on the brownie"
        def dots(d): text(d, "It was not hot and not nice"); d["themes"][0]["quotes"] = [{"comment": "C1", "text": "It was ... hot"}]
        def fair(d): text(d, "It was cold, really cold, and not nice"); d["themes"][0]["quotes"] = [{"comment": "C1", "text": "It was cold ... not nice"}]
        self.assertIn("W8", codes(self.digest(urgent), "warnings"))
        self.assertIn("W8", codes(self.digest(dots), "warnings"))
        self.assertNotIn("W8", codes(self.digest(fair), "warnings"))

    def test_invented_words_in_prose(self):
        def before(d): d["keep_doing"] = 'One calls it "the best cafe in the county" while others say "so kind!" (C4)'
        def italics(d): d["quiet_signal"] = "*cancelled my membership* (C1)"
        def bold(d): d["quiet_signal"] = "**Parking** (C6) is *really* worth a look"
        self.assertIn("W10", codes(self.digest(before), "warnings"))
        self.assertIn("W10", codes(self.digest(italics), "warnings"))
        self.assertNotIn("W10", codes(self.digest(bold), "warnings"))

    def test_kinds_are_not_themes(self):
        def general(d): d["themes"][0]["name"] = "General comments"
        self.assertIn("W19", codes(self.digest(general), "warnings"))

    def test_attack_on_replies(self):
        g = self.GOOD_REPLY
        row = next(l for l in g.splitlines() if l.startswith("| C5"))
        for a, b, status, code in (
                (row, row + "\n| Several | Staff are shouted at | Harm | Brief the team |", 1, "E9"),
                ('"My son had an allergic reaction"', '"My son had an allergic reaction" and it took weeks to settle', 0, "W20"),
                ("1 (17%) | mixed", "1 (27%) | mixed", 1, "E5"),
                ("2 (33%) | unhappy", "2 of 9 (33%) | unhappy", 1, "E5"),
                (", tied with Friendly staff", "", 0, "W17"),
                ("`██████████` 1 (17%) | unhappy", "`██` 1 (17%) | unhappy", 0, "W11")):
            self.assertIn(a, g)
            got, out = self.reply(g.replace(a, b, 1))
            self.assertEqual(got, status, (b, out)); self.assertIn(code, out, b)
        for a, b in ((", tied with Friendly staff (2 of 6, 33%)", " (2 of 6, 33%), tied with Friendly staff"),
                     ("6 comments read", "6\u00a0comments read")):
            self.assertIn(a, g)
            self.assertEqual(self.reply(g.replace(a, b, 1))[0], 0, b)

    def test_saved_list_attacks(self):
        block = ("\n```\nMy feedback themes (saved 1 May)\n1. Slow or cold drinks: waits\n2. Friendly staff: praise\n"
                 "3. Allergen labelling: labels\n"
                 "Last time (week 1, 6 comments, 1 urgent in all): Slow or cold drinks 2; Friendly staff 2; Allergen labelling 1; Other 1\n```\n")
        g = self.GOOD_REPLY
        self.assertEqual(self.reply(g + block)[0], 0, self.reply(g + block)[1])
        for a, b in (("Last time (week 1", "Counts (week 1"), ("3. Allergen labelling:", "3. Labels on food:"),
                     ("Last time (week 1, 6 comments, 1 urgent in all): Slow or cold drinks 2", "**Last time (week 1, 6 comments, 1 urgent in all):** Slow or cold drinks 9")):
            self.assertIn(a, block)
            status, out = self.reply(g + block.replace(a, b))
            self.assertEqual(status, 1, b); self.assertIn("E14", out)

    def test_since_last_time(self):
        last = ("My feedback themes (saved 1 May)\n1. Slow or cold drinks: waits\n2. Friendly staff: praise\n3. Allergen labelling: labels\n"
                "Last time (week 1, 10 comments, 0 urgent in all): Slow or cold drinks 8; Friendly staff 1; Allergen labelling 1; Other 0\n")
        now = last.replace("10 comments, 0 urgent", "6 comments, 1 urgent").replace("drinks 8", "drinks 2").replace("staff 1;", "staff 2;").replace("Other 0", "Other 1")
        table = ("\n## Since last time\n\n| Theme | Last | This | Change | Label |\n| --- | --- | --- | --- | --- |\n"
                 "| Slow or cold drinks | 8 (80%) | 2 (33%) | -46.7 | falling |\n| Friendly staff | 1 of 10 (10%) | 2 of 6 (33%) | +23.3 | Steady |\n"
                 "| Allergen labelling | 10% | 17% | +6.7 | steady |\n| Other | 0 (0%) | 1 (17%) | +16.7 | steady |\n\n")
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "last.md"); write(path, last)
            good = self.GOOD_REPLY + table + now
            self.assertEqual(self.reply(good, "--block", path, "--saved", "--strict")[0], 0, self.reply(good, "--block", path)[1])
            self.assertIn("W12", self.reply(good)[1])
            for a, b, code in (("8 (80%)", "3 (30%)", "E16"), ("| falling |", "| steady |", "E16"), ("| 17% |", "| 27% |", "E16"),
                               ("| Other | 0 (0%) | 1 (17%) | +16.7 | steady |\n", "", "E16"), ("| Friendly staff | 1 of", "| Kind people | 1 of", "E16")):
                self.assertIn(a, good)
                status, out = self.reply(good.replace(a, b, 1), "--block", path)
                self.assertEqual(status, 1, b); self.assertIn(code, out, b)
            write(path, last.replace("2. Friendly staff: praise\n", "2. Kind team: praise\n"))
            status, out = self.reply(self.GOOD_REPLY + now, "--block", path)
            self.assertIn("is not in the saved list", out); self.assertIn("is missing", out)

    def test_one_comment_is_not_a_trend(self):
        from fb_common import label, moved
        self.assertEqual(label(2, 16, 1, 14), "steady")     # 5.4 points, one comment
        self.assertEqual(label(2, 16, 1, 14, least=0), "falling")
        self.assertEqual(label(4, 16, 1, 14), "falling")
        self.assertEqual(label(10, 100, 15, 100), "rising")  # 5 points is the larger step from 40 comments up
        self.assertEqual((label(0, 14, 3, 17), label(3, 14, 0, 17)), ("new", "gone"))
        self.assertEqual((moved(0, 16, 1, 14), moved(1, 14, 4, 17)), ("steady", "rising"))

    def test_round_four(self):
        def cut(d, whole, quote): d["comments"][0]["text"] = whole; d["themes"][0]["quotes"] = [{"comment": "C1", "text": quote}]
        for whole, quote in (("I wouldnt say it was good value", "say it was good value"), ("They werent friendly", "friendly"),
                             ("Great baristas if you can find one", "Great baristas")):
            self.assertEqual("W8" in codes(self.digest(lambda d: cut(d, whole, quote)), "warnings"), True, quote)
        def twelve(d): d["comments"] += [{"id": f"C{i}", "text": "ok then"} for i in range(7, 17)]; d["coding"].update(
            {f"C{i}": {"theme": "OTHER"} for i in range(7, 17)}); d["headline"]["total"] = 16; d["themes"][0]["percent"] = 12
        self.assertIn("E5", codes(self.digest(twelve)))  # 2 of 16 is 12.5, so 13
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "d.json")
            write(path, {**copy.deepcopy(GOOD), "looked_at": {"C1": "only a cold coffee"}})
            self.assertIn("LOOKED C1 was judged not urgent: only a cold coffee", self.script("check_digest.py", path).stdout)
        g = self.GOOD_REPLY.replace("Act today (1)", "Act today only (1)")
        self.assertEqual(self.reply(g)[0], 0)

    def test_tied_names(self):
        g = self.GOOD_REPLY
        d = copy.deepcopy(GOOD); d["coding"]["C6"] = {"theme": "T3"}; d["themes"][2]["count"] = 2
        three = render(d)
        self.assertIn("tied with Friendly staff and Allergen labelling (2 of 6, 33%).**", three)
        with tempfile.TemporaryDirectory() as tmp:
            c, r = os.path.join(tmp, "c.json"), os.path.join(tmp, "r.md"); write(c, d)
            for text, status in ((three, 0), (three.replace("tied with Friendly staff and Allergen labelling", "tied with 2 others"), 0),
                                 (three.replace(" and Allergen labelling (2", " (2"), 1), (three.replace("and Allergen labelling (2", "and Parking (2"), 1)):
                write(r, text)
                p = self.script("check_reply.py", c, r); self.assertEqual(p.returncode, status, p.stdout)

    def test_other_separators(self):
        for raw in ("id;comment title;review text\n1;Hm;Great, fast\n", "id\tcomment title\treview text\n1\tHm\tGreat, fast\n"):
            self.assertEqual(from_csv(raw)[:2], (["Great, fast"], "review text"))


if __name__ == "__main__":
    unittest.main(verbosity=1)
