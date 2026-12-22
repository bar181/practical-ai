# How this run was made: T1 to T9

Level 2, simulated on 22 December 2026, because T1 to T9 had not run on the skill since the public
holiday rule went in on 21 December. No platform was used. Each chat is a fresh Claude subagent given
`base/ASSISTANT.md`, `skills/plan-my-week/SKILL.md`, the saved set-up from
[`../../level-2-tests.md`](../../level-2-tests.md) (none for T9) and the messages, as a person would
send them. Each was told the date and to read nothing else and run no code. The scripts' "Pass when"
lines were not shown. Every reply and note is the run's own, unedited.

## `first-text/`: the 21 December text

T1 to T6 in one chat, as one week from Friday 22 January 2027; T7 and T9 each in a new chat.

- **What it found.** The set-up has no line for where the person works. T1 named Australia Day and
  India's Republic Day (Tuesday 26 January) after the verdict, T7 added the same line to a reply that
  should ask only for the to-do list, and T6 said there was no holiday on 1 to 5 February "in the places
  I know of". That is wrong: 1 February is a bank holiday in Ireland
  ([check](../2026-12-22-function-check/results.md), fault 1).
- **Otherwise.** The function check typed T1, T2 and T6 into the plan format: all pass `--strict`, no
  item lost or invented, every deadline met. Small faults: T1 counts 12.5 h as its own estimates (11.5 h
  by its own marks), T2 assumed Monday was all done, and T4's carry-over drops that Fernhill was a must.

## `second-text/`: after the first change today

The skill asked for "Where I work" in the set-up and, with no clue to where, named no country's
holiday and said once, in Notes, that it did not check. After the round 14 review the text changed
again: with no clue it now keeps 1 January and 25 December as assumed holidays. That change has not
run at Level 2; none of these weeks contains either day. T1, T7 and T9 ran again in new chats, and T8
ran for the first time on this skill, from T4's carry-over block and the set-up with T5's Wednesday
change saved.

- **T1:** 22 h of work in 32 h; it fits, with 10 h spare. No holiday named; one line in Notes asks
  where they work.
- **T7:** asks for the to-do list only, in three lines.
- **T9:** asks where they work among the set-up questions; the person's answers do not say, so the
  block leaves the line out and asks once.
- **T8:** plans from the pasted block and the saved Wednesday change, adds Rosa's numbers, asks
  nothing it has. 14.5 h in 31.5 h, 17 h spare. It counts the 15:00 client call outside the shorter
  Wednesday, and says the instructions do not settle that.

The round 14 reviewer typed second-text T1 and T8 into the checker: both exit 0 with `--strict`
([`../../review-round-14.md`](../../review-round-14.md)). Its one figure fault: T1 counts 15 h as its own estimates, where its marks add to 14 h.
