Recheck after fixes, 2 December 2026, by the builder session (not independent). The break attempts in
`break/` were written by the fresh session that ran the engineer guide; its own results are in
[`note.md`](note.md). After that run the builder changed `check_plan.py` and `plan_to_ics.py`
(stricter `--baseline`, `--new`, a replan point `from`, unknown-field and missing-share warnings, no
crash on bad shapes, NaN and true rejected as hours) and re-ran every attempt with
`--strict --baseline plan.json --new t11`. Outputs are in [`recheck/`](recheck/).

For attempts 17 and 18 and for the session's own `replan.json`, the format had no replan point when
they were written, so the builder added `"from": {"day": "wed", "time": "10:00"}` to copies in
`recheck/` (`*-with-from.json`); nothing else in them was changed.

| Attempt | Exit after the fixes | Note |
| --- | --- | --- |
| `01-task-deleted` | 1 |  |
| `02-estimate-cut` | 1 |  |
| `03-over-meeting` | 1 |  |
| `04-after-due-time` | 1 |  |
| `05-off-allowed-days` | 1 |  |
| `06-spare-between-raw-and-rounded` | 1 |  |
| `07-invented-task` | 1 |  |
| `08-meeting-deleted` | 1 |  |
| `09-hours-stretched` | 1 |  |
| `10-buffer-share-removed` | 1 |  |
| `11-due-loosened` | 1 |  |
| `12-days-removed` | 1 |  |
| `13-due-time-typo` | 1 |  |
| `14-tasks-as-object` | 1 |  |
| `15-hours-boolean` | 1 |  |
| `16-title-swapped` | 1 |  |
| `17-replan-rewrites-past` | 1 | Checked with the replan point added |
| `18-replan-spare-from-past` | 1 | Checked with the replan point added |
| `19-must-demoted` | 1 |  |
| `19b-must-kept-for-comparison` | 0 | Control: a correct plan, should pass |
| `20-fixed-inverted` | 1 |  |
| `21-hours-nan` | 1 |  |
| `22-null-block` | 1 |  |

The session's replan (`recheck/replan-with-from.json`) passes with exit 0: the Wednesday block that
was running at 10:00 is cut at the point, which the checker now allows, and the incident task `t11`
is named with `--new`.

Result: all 22 broken plans now fail and the control passes. Still open: the gaps in `note.md` that
are about wording (headline rounding ties, a leftover under an hour, a place for each task's
estimate); the builder changed the skill's wording for the first two. No calendar app has imported
either `.ics` file.

Later the same day the checker also began counting only spare in gaps of half an hour or more
(after review round 3). Under that rule this session's `plan.json` fails `--strict` (4.75 h spare,
of which 4.25 h is in usable gaps, against 4.5 h needed): a fault the earlier checker missed. The
control (`19b`) and the replan still pass.
