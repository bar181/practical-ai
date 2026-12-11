Function check of round 3, 30 November 2026, by a Claude reviewer agent that did not build the tool. The JSON files are its transcriptions of the replies.

All data in the replies is invented. The replies were made by fresh sessions
(`runs/2026-11-30-instant-bakery/round-3/`, `runs/2026-11-30-instant-developer/round-3/`). This
check only read them, transcribed them without fixing anything, and ran
`skills/plan-my-week/scripts/check_plan.py` on the transcriptions.

## Version

Round 3 used the current `base/INSTANT.md` except two clarifications added after it: what "over"
means, and that the headline rounds to the half hour while the table stays exact. Both replies are
judged against the acceptance lines in `_build/site.json`, which do not depend on those two lines,
and against the current text where it matters.

## Transcription choices

| Reply | Choice, and why |
| --- | --- |
| Bakery | Working hours 09:00-15:00, Friday 09:00-13:00, as the reply's notes say. No lunch, as the reply says. Baking 5-9 left out: it is outside the desk hours the reply plans |
| Bakery | "payroll thursday" as `on: "thu"` and `due: "thu"`. "Train Jess (she's only in Tue and Thu)" as `days: ["tue", "thu"]`. Order form `due: "wed"`; grant `due: "fri"`, `due_time: "17:00"`; catering quotes `due: "fri"` ("this week") |
| Bakery | Musts as the reply lists them: order form, payroll, grant, catering quotes, Q3 receipts |
| Bakery | Estimates from the reply's notes: walk-in 2.5 h, Instagram 4 h, and so on |
| Developer | Lunch 12:00-13:00 every day and on call Tuesday and Wednesday 13:00-17:00 as `fixed` with `assumed: true`, as the reply's notes say. Standup 9:30-9:45 each day; sprint planning Monday 14:00-15:00 |
| Developer | "Demo to product Thursday" and "Friday tech talk" as `events` (no time), so the CSV export is `due: "thu"` and the slides `due: "fri"`. Onboarding doc `due: "fri"` (new hire starts next Monday) |
| Developer | "review 3 PRs (Ana x2, Tom)" as one task of 3 h, and "1:1s with my two reports" as one task of 1 h: the person gave each as one line. Musts as the reply lists them |
| Both | Spare written as gaps, not blocks, as the format requires |

## Checker runs

| File | Exit code | Errors | Warnings | Summary | Also with `--strict` |
| --- | --- | --- | --- | --- | --- |
| `bakery-check.json` | 0 | 0 | 0 | 23 h of tasks, 26 h free, 22 h planned, 4 h buffer, 1 h does not fit. Every day equals the reply's arithmetic table | Exit 0 |
| `developer-check.json` | 0 | 0 | 0 | 24 h of tasks, 27.25 h free, 22.5 h planned, 4.75 h buffer, 1.5 h does not fit. Every day equals the reply's arithmetic table | Exit 0 |

To be sure the new fields bite, this checker also ran broken copies of the bakery plan (scratch
files, not kept): payroll moved to Wednesday and Monday, exit 1, "is on wed, but 't3' was given
thu"; Jess's training moved to Friday, exit 1, "can only happen on tue, thu"; a task added, with
`--baseline`, exit 1, "a task was added"; the tap planned into the spare, a warning without
`--strict` and exit 1 with it; `week_of` a Tuesday, exit 1.

## The reply against the person's message

| What was checked | Bakery | Developer |
| --- | --- | --- |
| Every item present once | Pass. 11 lines, 11 tasks: 10 planned, the tap under "Does not fit" | Pass. 9 lines: 8 tasks, plus "on call tue + wed" as a fixed block. The spike is 1.5 h planned and 1.5 h under "Does not fit" |
| Anything invented | No task, deadline or meeting. One small liberty in a draft: the plumber message says "Any time after 9am suits me", which the person never said. It is a draft they decide on | None |
| Fixed commitments where the person put them | Pass. Bank Mon 13:00-14:00, inspector Wed 11:00-12:00, Friday ends 13:00 | Pass. Standup every day 9:30-9:45, sprint planning Mon 14:00-15:00, day 8:30-17:00. On call Tue and Wed 13:00-17:00, marked assumed |
| A task given a day kept on that day | Pass. "payroll thursday": Thu 10:00-11:30. Round 2 had moved it to Wednesday; this is fixed | Not applicable |
| Other constraints | Pass. Jess on Thursday, one of her two days. Order form Monday, before Wednesday. Grant done Thursday, because desk time ends at 13:00 on Friday, before the 17:00 deadline. Walk-in cleaned before Wednesday's inspection | Pass. CSV export done Tuesday, before Thursday's demo; slides done Thursday, before Friday's talk; onboarding doc done Friday, before the new hire's Monday. Demo and talk shown under the table, not in a time-of-day cell (round 2's defect 11 is fixed) |
| Verdict is the right one | Pass. Work 23 h is under free 26 h, but over 22 h plannable (26 less a 4 h spare, 15% rounded up). "It only fits if nothing goes wrong" is the right verdict | Pass. Work 24 h is under free 27.25 h, but over 22.75 h plannable (27.25 less 4.5 h). "It only fits if nothing goes wrong" is right |
| Headline matches the table | Pass. 23, 26, 4 spare, 1 moved; the table has 26, 22, 4 and "22 h planned plus 1 h ... equals the 23 h" | Pass, with rounding. Headline 27 h free and 4.5 h spare; table 27.25 h and 4.75 h. The reply says why under the table. Both are ties at the half hour, rounded down, and the rounded figures still add up (27 less 4.5 is 22.5, plus 1.5 is 24). The clarification added after this run allows it |
| Spare at least 15%, rounded up to the half hour | Pass. 15% of 26 h is 3.9 h, up to 4 h; 4 h kept | Pass. 15% of 27.25 h is 4.09 h, up to 4.5 h; 4.75 h kept (round 2's defect 4 is fixed) |

## Level 1 acceptance lines (`_build/site.json`)

| Acceptance line | Bakery | Developer |
| --- | --- | --- |
| 1. One message in a chat already open gives a real result. No install, no account, no file to download first | Not proven. The session was given `INSTANT.md` as the link's content; no chat app fetched the link. The link points at `main`, and `projects/plan-my-week/` is still untracked on branch `daily/plan-my-week`, so it does not resolve today | Not proven, for the same reasons |
| 2. The bold headline states the hours of tasks against the free hours, the spare kept, and how many hours do not fit | Pass. "Your week: **23 h of work in 26 h of free time.**" then "I kept 4 h spare for surprises and moved 1 h" | Pass. "**24 h of work in 27 h of free time.**" then "I kept 4.5 h spare ... and moved 1.5 h" |
| 3. Every task appears once: in a time block, or under Does not fit with a move | Pass. 11 of 11; the checker confirms each task's hours add up | Pass. 8 of 8; the checker confirms it |
| 4. No block overlaps a fixed commitment or falls after its task's due day; the arithmetic table adds up | Pass. Checker exit 0, 0 errors, including the `on`, `days` and `due_time` rules; its day totals equal the table | Pass. Checker exit 0, 0 errors; its day totals equal the table |
| 5. Nothing is invented and nothing is sent: assumptions are marked, messages are drafts | Pass. "(assumed)" on the week, the hours, no lunch and Friday's close; every hour "est."; "Nothing is sent or booked". See the small liberty in the plumber draft above | Pass. "(assumed)" on the week, lunch, on call, the demo timing and the musts; "I have booked, sent and moved nothing" |

**Acceptance: bakery 4 pass, 1 not proven (line 1). Developer 4 pass, 1 not proven (line 1). No
fail.** The same count as round 2, but round 2's rule breaks (payroll moved, headline spare not
the table's spare, spare below the rounded share, untimed events in a time cell) are all gone.

## Defects and gaps found

None breaks an acceptance line.

1. **Line 1 is still unproven.** No chat app has fetched the link, and the link cannot resolve
   until the folder is merged to `main`. No AI session can close this before the merge.
2. **No calendar drawn.** Both notes say the session "drew no artifact". The calendar view that
   `INSTANT.md` asks for "if this chat can draw a page" has still never been produced in a run.
3. **The same two inputs, three rounds.** Both inputs were written by the builder, and
   `INSTANT.md` now quotes their phrases as its examples ("on call, eats half the day", "demo
   Thursday", "payroll Thursday"). Passing round 3 shows the instructions now handle these two
   weeks; it does not show they handle a week nobody tuned them on.
4. **Bakery, the plumber draft** says "Any time after 9am suits me", a detail the person did not
   give.
5. **Bakery, blocks at noon sit in either column.** "12:00-12:30 Call flour supplier" is under
   Morning on Monday; "12:00-13:00 Catering quotes" is under Afternoon on Tuesday. A nit.
6. **Developer, Monday has no spare.** 6.25 h free, 6.25 h planned. The week's spare is enough, but
   "as gaps across the days" leaves Monday, the day plans most often slip, with none. The reply
   says so in its notes.
7. **Developer, "Must do this week" shows a planned day, not a due day,** for the slides
   ("Thursday, a day ahead of the talk"). The session raised this itself (friction 6).
8. **Both sessions had the project's `AGENTS.md` in context,** which holds the output contract. They
   say they set it aside. A real chat would not have it.
