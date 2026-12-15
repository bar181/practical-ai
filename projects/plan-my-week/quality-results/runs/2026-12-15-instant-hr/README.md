# How this run was made

Level 1, run twice on 15 December 2026 on the HR week: run 1 on the day's first text, run 2 on the
final one (the change is described with the nurse runs). The message is the
same as the [14 December run](../2026-12-14-instant-hr/README.md), and the run was made as the
[nurse runs](../2026-12-15-instant-nurse/README.md) were. The person, the firms and every name are
invented.

**Run 1:** "23 h of work in 30 h of free time. It fits, with 7 h spare." `--strict` exit 0, no warnings.
On 14 December the fallback for the legal deadline was 20 minutes short. This reply says: "The latest
he can send is Tues 16:20. That leaves 40 min on Tues plus Weds 8:30-11:50 (3 h 20), which is exactly
your 4 h." That adds up. It does not say why it stops at 11:50 for a 12:00 deadline (10 minutes to
send), so the separate check reads 16:30 as the latest:
[`../2026-12-15-function-check/results.md`](../2026-12-15-function-check/results.md).

**Run 2:** "22.5 h of work in 30 h of free time. It fits, with 7.5 h spare." `--strict` exit 0. It starts
the pack's witness statements on Monday, before the late notes arrive, so less of the pack depends on
them, and "This rests on" is 39 words. Faults the second check found: the earlier of its two latest
times should be Tuesday 16:20, not 16:00 (20 minutes too cautious); it does not say that Wednesday
9:20 keeps 10 minutes to send, though the text now asks for that; and the phone view draws short
blocks taller than scale
([`../2026-12-15b-function-check/results.md`](../2026-12-15b-function-check/results.md)). No reviewer has
judged run 2's quality.
