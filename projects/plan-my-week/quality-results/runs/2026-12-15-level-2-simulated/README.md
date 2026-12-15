# How this run was made

Level 2, simulated on 15 December 2026, because `SKILL.md` changed on 14 and 15 December and Level 2
plans with it. No platform was used. Each run is one fresh Claude subagent, working outside the
repository, given `base/ASSISTANT.md`, `skills/plan-my-week/SKILL.md` and the saved set-up from
[`../../level-2-tests.md`](../../level-2-tests.md), and the one message, as a new chat. It was told that
today was Friday 4 December, 15:00, to read nothing else and to run no code.

- **T1** ([`T1-message.txt`](T1-message.txt), [`T1.md`](T1.md), [`T1-note.md`](T1-note.md)): the test
  script as written.
- **An overloaded week** ([`overload-message.txt`](overload-message.txt), [`overload.md`](overload.md),
  [`overload-note.md`](overload-note.md)): not one of T1 to T9. The builder wrote it so the musts alone do
  not fit the saved hours, to see the rules for doubtful time and for the spare at this level.

- **The overloaded week again** ([`overload-2.md`](overload-2.md), [`overload-2-note.md`](overload-2-note.md)),
  on the final skill, after the round 13 review. A separate session checked it: `--strict` exit 0, every
  total right, and it names both jobs that could be due today. Two figures are wrong: it says 2 h of
  the budget would slip without the late hours (1.5 h), and it counts 14 h as its own estimates (7 h;
  the other 7 h is the person's saved quarter)
  ([`../2026-12-15b-function-check/results.md`](../2026-12-15b-function-check/results.md)).

Each reply and note is the run's own, unedited. The first two are judged in
[`../../review-round-13.md`](../../review-round-13.md).
