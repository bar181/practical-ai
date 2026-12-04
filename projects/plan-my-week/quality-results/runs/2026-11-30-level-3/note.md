# Level 3 run: Plan my week, 30 November 2026

**Who:** one Claude Code agent session (Claude Opus 5.5), acting as an agentic developer's coding
agent. No person ran or judged this. **When:** Monday 30 November 2026, about 11:45 UTC.
**Where:** Linux, Python 3.13.18, in `projects/plan-my-week`. **Data:** invented. The freelance
designer, Marlow Studio and Birchway Cafe are not real.

No file outside this folder was changed.

## What was run

| Step | Command or action | Result | File |
| --- | --- | --- | --- |
| 1 | Read `guides/3-engineers.md`, `AGENTS.md`, `SKILL.md`, `references/plan-format.md` and both scripts | Followed the guide's pipeline steps 1 to 4 | |
| 2 | `python3 skills/plan-my-week/scripts/test_scripts.py` | 18 tests, OK, exit 0 | [`tests.txt`](tests.txt) |
| 3 | Planned the invented week with the skill; wrote the Markdown plan and the `plan-my-week/1` JSON | 27.5 h of tasks, 30.5 h free, 25.5 h planned, 5 h buffer, 2 h next week | [`plan.md`](plan.md), [`plan-round-1.json`](plan-round-1.json) |
| 4 | `check_plan.py plan.json --json` | Round 1: exit 0, no errors, no warnings. No second round was needed, so the checker caught nothing in the real plan | [`check-round-1.json`](check-round-1.json), [`plan.json`](plan.json) (same bytes as round 1) |
| 5 | Script comparing every timed item in the Markdown week table with the JSON blocks and fixed commitments | 19 items each side, no difference: the Markdown and the JSON agree | |
| 6 | `plan_to_ics.py plan.json --stamp 20261130T120000Z > week.ics` | Exit 0. One VCALENDAR, 12 VEVENTs for 12 blocks, each with UID, DTSTAMP, DTSTART, DTEND, SUMMARY; CRLF line ends; no line over 75 octets; no duplicate UID; dates 20261130 (Monday) to 20261204 (Friday). Checked by eye and with grep; no iCalendar library was installed to parse it | [`week.ics`](week.ics) |
| 7 | Output contract in `AGENTS.md`, item by item | 8 of 8 pass (self-check) | [`contract-check.md`](contract-check.md) |
| 8 | Five hand-made bad plans through the checker | Caught 2 of 5: the lost task and the block over a meeting. Missed a task deleted from `tasks`, a shrunk estimate, and a block after a "Wednesday noon" deadline | [`break-attempts.md`](break-attempts.md), [`break/`](break/) |

## Friction

Most important first.

1. **The guide overclaims.** `guides/3-engineers.md` says a task going missing or an estimate
   shrinking means "none of those can pass" because "the checker counts every task's hours". Both pass if the change
   is made in `tasks` itself (bad plans 3 and 4). The checker can only check the file against
   itself. Either reword the claim, or give the checker the original task list (for example a
   `--tasks` file with ids and estimates) to compare against.
2. **No due time.** "Due Wed noon" cannot be written: `due` is a day. A block on Wednesday afternoon
   passes (bad plan 5). An optional `due_time` (`HH:MM`) would close it. I kept the deadline by hand
   and said so in the notes.
3. **The project `CLAUDE.md` is an unfilled template.** It is titled "Tool name" and says to load
   `skills/tool-name/SKILL.md`, a path that does not exist. Claude Code reads this file first.
4. **The guide's status line points at evidence that is not there yet.** It says "one agent session
   followed this guide on an invented week. See the evidence." `quality-results/README.md` is still
   the template ("Quality results: Tool name", Level 3 "not yet run"), and
   `base/examples/example.md` is the placeholder template. This run may be that session, but the
   line should not say so until the evidence is filed.
5. **Headline wording when the buffer causes the overflow.** Here the tasks (27.5 h) are fewer than
   the free hours (30.5 h), yet 2 h do not fit, because 15% is kept as buffer. The skill's headline
   ("X h of tasks, Y h free. Z h fit; W h do not.") reads as a contradiction. I added one sentence
   under it naming the buffer. The skill could give a wording for this case.
6. **Lunch default is unclear when hours are given.** The skill assumes a 12:00-13:00 lunch as part
   of the defaults "when missing". The person gave working hours but no lunch. I assumed lunch
   (marked "(assumed)"); another agent might not, and would get 4 h more free time. Say whether the
   lunch default applies when working hours are given.
7. **Admin blocks do not exist in the format.** The skill says to put small tasks together in one
   admin block, but a block holds one task id, so an admin block has to be several adjacent blocks.
   The skill's "no focus block under 1 h or over 3 h" and "estimates to the nearest half hour" are
   also not checked by the script. That is fine as judgement, but the guide could say which skill
   rules the checker does not enforce.
8. **Assumed items have no field.** There is no way to mark a fixed commitment as assumed in the
   JSON, so I wrote "(assumed)" into the lunch title. With `--fixed` that text would appear in the
   person's calendar.
9. **Planning on the Monday itself.** Today is the Monday of the planned week. The skill says to
   plan "today's week if it is Monday or Tuesday" but not to start from the current time. I assumed
   the person plans before 9:30 and said so. The checker has no notion of "now".
10. **Small mismatch in names.** `AGENTS.md` item 4 asks for "a draft line for anyone who expects the
    work"; `SKILL.md` asks for a column "Why or the draft message". When no one is named, it is not
    said what to write. I wrote "No message needed" rather than invent a recipient.

## Repository checks (read-only, run at the end)

- `python3 workshop/tools/check_project.py projects/plan-my-week`: 4 problems. The one that hits
  Level 3 directly: **`skills/plan-my-week` is not in `.claude-plugin/marketplace.json`**, so the
  guide's install line `/plugin install plan-my-week@practical-ai` would not find the skill. The
  others: `guides/1-instant.md` does not repeat the README's prompt word for word, and the title
  lines of `guides/1-instant.md` and `guides/2-business.md` do not match what the checker expects.
- `python3 workshop/tools/check_links.py projects/plan-my-week`: 3 broken links, all to the template
  path `skills/tool-name/SKILL.md` (in `CLAUDE.md`, `guides/2-business.md` and
  `base/examples/example.md`). Not tried: the install commands themselves, which need a Claude Code
  plugin session.

Nothing in the guide was wrong in a way that stopped the run: the commands worked as written, the
format doc matched the checker, and the export needed no fixing.
