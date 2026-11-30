#!/usr/bin/env python3
"""test_checks.py: tests for check_preservation.py and check_contract.py. Run: python3 test_checks.py"""
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_contract as cc      # noqa: E402
import check_preservation as cp  # noqa: E402

BEFORE = """<!doctype html><html lang="en"><head><meta name="viewport" content="width=device-width">
<style>.a{display:none}</style></head><body>
<h1>October Update</h1><p>Revenue&nbsp;$84,200</p>
<img src="data:image/jpeg;base64,AAAA" alt="One of our gardens">
<a href="https://example.com/x">source</a>
<button id="m-oct" onclick="showMonth('oct', this)">October</button>
<p class="a" id="a1">Two working days.</p>
<script>function showMonth(m, b) { return m; }</script></body></html>"""


def page(body):
    f = tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8")
    f.write(body)
    f.close()
    return f.name


class Preservation(unittest.TestCase):
    def test_redesign_that_keeps_everything(self):
        after = BEFORE.replace("<h1>", '<header class="ak-open"><h1 class="ak-title">').replace("</h1>", "</h1></header>")
        after = after.replace("<p>Revenue&nbsp;$84,200</p>", "<p>Revenue <span data-ak-count>$84,200</span></p>")
        r = cp.compare(page(BEFORE), page(after))
        self.assertTrue(r["kept"], r)
        self.assertEqual(r["controls"]["ids_missing"], [])

    def test_text_split_by_a_new_inline_tag_is_kept(self):
        before = BEFORE.replace("<p>Revenue&nbsp;$84,200</p>", "<td>Remove weeds (42 m&sup2;), haul away waste &ndash; $640</td>")
        after = before.replace("Remove weeds (42 m&sup2;), haul", 'Remove weeds <span class="ak-nowrap">(42 m&sup2;)</span>, haul')
        self.assertTrue(cp.compare(page(before), page(after))["kept"])

    def test_a_number_changed_inside_a_new_inline_tag_is_caught(self):
        before = BEFORE.replace("<p>Revenue&nbsp;$84,200</p>", "<td>Remove weeds (42 m&sup2;), haul away waste &ndash; $640</td>")
        after = before.replace("Remove weeds (42 m&sup2;), haul", 'Remove weeds <span class="ak-nowrap">(24 m&sup2;)</span>, haul')
        self.assertFalse(cp.compare(page(before), page(after))["kept"])

    def test_lost_text_is_caught(self):
        r = cp.compare(page(BEFORE), page(BEFORE.replace("Two working days.", "Two days.")))
        self.assertFalse(r["kept"])
        self.assertIn("Two working days.", r["text"]["missing"])

    def test_retyped_picture_is_caught(self):
        r = cp.compare(page(BEFORE), page(BEFORE.replace("base64,AAAA", "base64,AAAB")))
        self.assertFalse(r["kept"])
        self.assertEqual(r["pictures"]["missing"], ["One of our gardens"])

    def test_changed_alt_is_caught(self):
        r = cp.compare(page(BEFORE), page(BEFORE.replace("One of our gardens", "A garden")))
        self.assertFalse(r["kept"])

    def test_lost_link_is_caught(self):
        r = cp.compare(page(BEFORE), page(BEFORE.replace("https://example.com/x", "#")))
        self.assertEqual(r["links"]["missing"], ["https://example.com/x"])

    def test_rebuilt_control_is_a_warning_not_a_failure(self):
        after = BEFORE.replace('id="m-oct" onclick="showMonth(\'oct\', this)"', 'id="october"').replace("function showMonth", "function pickMonth")
        r = cp.compare(page(BEFORE), page(after))
        self.assertTrue(r["kept"])
        self.assertIn("m-oct", r["controls"]["ids_missing"])
        self.assertIn("showMonth", r["controls"]["functions_missing"])


GOOD = """<!doctype html><html lang="en"><head><meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter">
<style>.ak-js .ak-reveal{opacity:0} .x{transition:opacity .3s} @media (prefers-reduced-motion: reduce){.x{transition:none}}</style>
</head><body><p class="ak-reveal">Hi</p></body></html>"""


class Contract(unittest.TestCase):
    def test_good_page(self):
        r = cc.check_page(page(GOOD))
        self.assertTrue(all(v["ok"] for v in r.values()), r)

    def test_external_script_fails(self):
        r = cc.check_page(page(GOOD.replace("</head>", '<script src="https://cdn.example.com/x.js"></script></head>')))
        self.assertFalse(r["one_file"]["ok"])

    def test_motion_without_reduced_motion_fails(self):
        r = cc.check_page(page(GOOD.replace("@media (prefers-reduced-motion: reduce){.x{transition:none}}", "")))
        self.assertFalse(r["motion_off"]["ok"])

    def test_hidden_until_script_fails(self):
        r = cc.check_page(page(GOOD.replace(".ak-js .ak-reveal{opacity:0}", ".ak-reveal{opacity:0}")))
        self.assertFalse(r["scripts_off"]["ok"])

    def test_keyframe_step_is_not_hidden_content(self):
        r = cc.check_page(page(GOOD.replace("</style>", "@keyframes rise { from { opacity: 0 } to { opacity: 1 } }</style>")))
        self.assertTrue(r["scripts_off"]["ok"], r)

    def test_no_viewport_fails(self):
        r = cc.check_page(page(GOOD.replace('<meta name="viewport" content="width=device-width, initial-scale=1">', "")))
        self.assertFalse(r["phone_first"]["ok"])

    def test_note_headings_in_order(self):
        good = page("**Chose**\nx\n**Assumed**\ny\n**Missing**\nnothing\n**Check before sharing**\nz\n")
        bad = page("Chose: x\nMissing: y\nAssumed: z\n")
        self.assertTrue(cc.check_note(good)["ok"])
        self.assertFalse(cc.check_note(bad)["ok"])


if __name__ == "__main__":
    unittest.main(verbosity=1)
