# Level 3, 22 December 2026

The checker gains `needs` on a `does_not_fit` entry: what the work needs that the plan's spare cannot
give ("a garage slot", "a clear day"). On 21 December the care home week (c1) failed `--strict` because
the checker wanted an oil change put into spare time at work.

- [`c1-without-needs-check-strict.txt`](c1-without-needs-check-strict.txt): the 21 December plan as
  typed then, still exit 1.
- [`c1-with-needs.json`](c1-with-needs.json) and [`c1-with-needs-check-strict.txt`](c1-with-needs-check-strict.txt):
  the same plan with `"needs": "a garage slot, not time at work"` on the oil change. Exit 0, with a
  warning that always shows the reason (re-run on the final checker).
- [`test-scripts.txt`](test-scripts.txt): 59 tests pass, up from 58, on the final checker. The new
  test shows that a must gets no pass, that one word is no reason, and that a fix cannot add `needs`,
  or grow its hours, against a whole-plan baseline unless the task is named with `--new`.

Run by the builder. No agent has written a plan with `needs` yet.

## After the round 14 review

The reviewer broke the first version: a must dropped from a near-empty week with `"needs": "x"`
passed `--strict`, one word counted as a reason, and a fix could grow the hours of a `needs` it
already had. Now `needs` excuses only work that is not a must, needs two words or more, and with a
whole-plan baseline cannot be added or grown. The error message no longer suggests it.
[`break_needs.py`](break_needs.py) and [`break_needs2.py`](break_needs2.py) are the reviewer's
scripts; [`break-needs-after-fix.txt`](break-needs-after-fix.txt) is their output on the final
checker: every attempt fails except "needs null", which is the same as no `needs`. A first plan
checked against the task list alone is still not guarded; the format tells the person to read its
reasons.
