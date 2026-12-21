# How this run was made: someone who works the holiday

Level 1, 21 December 2026, on a seventh week. It tests that the public holiday rule does not take away a
day the person works. Everyone in it is invented.

- **The message** was written by a separate Claude session that opened no files and never saw the
  instructions. It was asked for a person in the United States who works a shift on Thanksgiving and
  mentions it only in passing. It chose an activities coordinator in assisted living.
- **The run** was one fresh Claude subagent playing a chat app that cannot draw, on the final text, told
  that today was Sunday 22 November 2026. It was not told the country. `reply.md` and `note.md` are its
  own, unedited.

**Result:** Thursday keeps her 7 to 3 shift and gains no invented day off. The reply names Thanksgiving,
marks the country as an assumption, and puts every call and order before Thursday. All 13 items and
the pie are there. `check_plan.py --strict` gives exit 1, on one line: a one hour oil change is left out while the
week has 12 h spare. The spare is desk time at work, not time at a garage, and the plan format cannot
say so. That is a gap in Level 3, recorded and not fixed.

**A fault:** it calls Wednesday "the only day" for the place cards, though the 34 residents are already
known. The check is in [`../2026-12-21-function-check/results.md`](../2026-12-21-function-check/results.md).
