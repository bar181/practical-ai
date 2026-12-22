# Function check, 22 December 2026

`results.md` was written by a separate Claude session that was not shown the instructions. It typed
each reply into the plan format as the reply gives it, ran `check_plan.py --strict`, and checked items,
sums, deadlines and facts by hand.

| Name in the check | The run |
| --- | --- |
| A | [`../2026-12-22-instant-restaurant/`](../2026-12-22-instant-restaurant/README.md) |
| B | [`../2026-12-22-instant-researcher/`](../2026-12-22-instant-researcher/README.md) |
| D, E ([`results-no-clue.md`](results-no-clue.md), a second session) | [`../2026-12-22-instant-no-clue/`](../2026-12-22-instant-no-clue/README.md) |
| C-T1 to C-T6 | [`../2026-12-22-level-2-simulated/first-text/`](../2026-12-22-level-2-simulated/README.md) |

All five plans exit 0 with `--strict`. The worst fault, C-T6's "no public holiday", is what today's
change to the skill answers.

In the second check both plans exit 0 with `--strict`. To type E, the checker used `needs` for the page that waits on a client's copy; without it, `--strict` exits 1.
