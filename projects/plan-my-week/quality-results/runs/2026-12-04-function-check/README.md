# How these checks were made

On 4 December 2026 a separate Claude session that did not write the plans, and did not open
`INSTANT.md` or `SKILL.md`, transcribed each Level 1 reply into `plan-my-week/1` JSON without fixing
it, ran `check_plan.py --strict` on it, redid every sum by hand, counted the tasks against the
person's list, and looked at both captures of each calendar. Its words are unedited.

- `results.md`: the three designer runs and the teacher run. All four exit 0 under `--strict`,
  12 of 12 and 14 of 14 tasks kept, none invented.
- `round-2/results.md`: the designer's round 2 run, and the spread across all four designer runs.

The reports were written in a working folder outside the repository and name its paths, such as
`out/designer-1/plan.json`. Here the plans and checker output are `designer-run-1-plan.json`,
`designer-run-1-check-strict.txt` and so on, `teacher-plan.json`, and `round-2/designer-plan.json`;
the runs `designer-1` to `designer-3` are `run-1` to `run-3` in `../2026-12-04-instant-designer/`, and
`designer-4` is its `round-2/`.

Note added on 7 December 2026 by the builder: `results.md` names the files `out/<run>/plan.json`
and `out/<run>/check-strict.txt`. They were saved in this folder as `designer-run-1-plan.json`,
`designer-run-1-check-strict.txt` and so on. Nothing else was changed.
