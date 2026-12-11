# How this run was made

Level 2, simulated on 11 December 2026. No platform was used. Two fresh Claude subagents, each
working outside the repository, so neither had the project's own `AGENTS.md` in context. Neither saw
the pass criteria or ran code.

- **T4 and T5, one chat.** Set up with `base/ASSISTANT.md`, `skills/plan-my-week/SKILL.md` and the
  saved set-up from [`../../level-2-tests.md`](../../level-2-tests.md), with the 8 December
  [`T1.md`](../2026-12-08-level-2-simulated/T1.md) and the 10 December
  [`T2.md`](../2026-12-10-level-2-simulated/T2.md) and [`T3.md`](../2026-12-10-level-2-simulated/T3.md)
  as earlier turns. Today's text gives "Next week starts with" a fixed layout and says to give it
  again after a "Remember". Note: [`T4-T5-note.md`](T4-T5-note.md).
- **T8, a new chat in a separate session** that never saw T4 or T5. Its saved set-up is the "My week
  set-up" block T5 returned, as if the person had pasted it where the instructions live
  ([`T8-setup.txt`](T8-setup.txt)); so the Wednesday change is in the set-up. The person's first
  message is the "Next week starts with" block T5 gave again, then the T8 line. Note:
  [`T8-note.md`](T8-note.md).

Each file and note is the run's own, unedited. The judgement against each "Pass when" line is in
[`../../review-round-11.md`](../../review-round-11.md).
