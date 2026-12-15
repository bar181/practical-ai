# Re-check of every recorded plan with the 11 December checker

Run by the builder on 11 December 2026: `check_plan.py --strict` on every plan JSON in `runs/`, with the checker as it was on 10 December and as it is now. Five results changed, all from exit 0 to exit 1, all by the new "spare in the wrong place" rule. The plans are unchanged.

| Plan | 10 December checker | 11 December checker |
| --- | --- | --- |
| [`2026-12-03-function-check/teacher-plan.json`](../2026-12-03-function-check/teacher-plan.json) | exit 0 | exit 1 |
| [`2026-12-08-function-check/teacher-plan.json`](../2026-12-08-function-check/teacher-plan.json) | exit 0 | exit 1 |
| [`2026-12-10-function-check/teacher-2-plan.json`](../2026-12-10-function-check/teacher-2-plan.json) | exit 0 | exit 1 |
| [`2026-12-10-function-check/teacher-3-plan.json`](../2026-12-10-function-check/teacher-3-plan.json) | exit 0 | exit 1 |
| [`2026-12-10b-function-check/teacher-3-plan.json`](../2026-12-10b-function-check/teacher-3-plan.json) | exit 0 | exit 1 |

Every other recorded plan gives the same exit code as before. The alternative plans the 10 December function checks built still pass. The rule now counts only spare the later work would free in gaps of half an hour or more, so round 11's forced-slip plan passes (a test).

## 2026-12-03-function-check/teacher-plan.json

```text
error: 'Mark yr 10 geography mock papers' is a must and 1 h of it does not fit, while 1 h of usable spare comes before it is due and 'Plan next weeks yr 11 revision lessons', 'Post office, parcel collection', 'Progress reports for 9C' (due later, or not a must) is planned after: plan the must into that spare and let the later work give, so the week keeps the same spare
1 error(s)
```

## 2026-12-08-function-check/teacher-plan.json

```text
error: 'Mark Y10 geography mock papers' is a must and 3 h of it does not fit, while 1.5 h of usable spare comes before it is due and 'Email Mr Hale re trip permission slips', "Mum's birthday card", 'Post office, parcel collection', 'Progress reports for 9C', 'Reply to the 20 odd emails' (due later, or not a must) is planned after: plan the must into that spare and let the later work give, so the week keeps the same spare
1 error(s)
```

## 2026-12-10-function-check/teacher-2-plan.json

```text
error: 'Mark yr 10 geography mock papers' is a must and 1.5 h of it does not fit, while 1.5 h of usable spare comes before it is due and "Mum's birthday card", 'Plan next weeks yr 11 revision lessons', 'Post office parcel collection', 'Progress reports for 9C', 'Reply to the 20 odd emails from last week' (due later, or not a must) is planned after: plan the must into that spare and let the later work give, so the week keeps the same spare
1 error(s)
```

## 2026-12-10-function-check/teacher-3-plan.json

```text
error: 'Mark yr 10 geography mock papers' is a must and 1.75 h of it does not fit, while 1.75 h of usable spare comes before it is due and "Mum's birthday card", 'Post office parcel collection', 'Progress reports for 9C', 'Reply to the 20 odd emails from last week' (due later, or not a must) is planned after: plan the must into that spare and let the later work give, so the week keeps the same spare
1 error(s)
```

## 2026-12-10b-function-check/teacher-3-plan.json

```text
error: 'Mark yr 10 geography mock papers' is a must and 1 h of it does not fit, while 0.75 h of usable spare comes before it is due and 'Plan next weeks yr 11 revision lessons', 'Post office parcel collection', 'Progress reports for 9C' (due later, or not a must) is planned after: plan the must into that spare and let the later work give, so the week keeps the same spare
1 error(s)
```

