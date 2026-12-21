# Plan my week: a week that fits, and an honest list of what does not

> A weekly planner that works in any chatbot: it sets your hours of work against your free hours, blocks out the week, and names what will not get done, with a checker that keeps the arithmetic honest.

![The three ways to use Plan my week](../_build/img/gist-visual.svg)

## North Star

Every Monday, a person sees in one reply how many hours of work they have against how many hours
are free, and every task they listed ends up either in a time block or on a named "does not fit"
list, with no task lost and no estimate quietly shrunk.

## Three ways to use it

- **Level 1, instant experience:** paste your to-do list and your fixed commitments into any chat,
  with one link, and get a verdict ("you are 3 hours over", "it only fits if nothing goes wrong",
  "it fits"), the tasks that do not fit with a move and a draft message for each, and your week as
  a table. No setup.
- **Level 2, assistant capability:** set up a Claude or ChatGPT Project, a Gemini Gem, Grok or a
  personal assistant once, with standing instructions and a short saved set-up (hours, weekly
  meetings, spare time, how your estimates usually run). Then say "plan my week", "something came
  up", "what should I do now?" or "Friday review".
- **Level 3, engineering toolkit:** a JSON plan format, a checker for the time arithmetic with exact
  behaviour, a JSON Schema, a calendar file export and 58 tests. An agent writes the plan; a script checks it
  before a person sees it.

## Value for business people

Planning a week is a job almost everyone repeats, and the usual failure is quiet: a list that does
not fit the week, discovered on Friday as a missed promise. A chatbot asked to "plan my week" will
usually produce a tidy schedule. It rarely says that the list is bigger than the week, and it can
drop a task or squeeze an estimate to make the schedule look complete.

Plan my week puts the overload first, as a number. Then it names what will not happen, with a
choice for each (next week, cut, hand off, drop, or ask whoever set it) and a one-line message ready
for anyone who expects the work. It also names the one estimate that would change the week most if
it is wrong. The time saved is the Monday shuffle and the replans; it has not been measured.

The person still checks three things: the fixed commitments against their real calendar, the hours
marked "est.", which are the chatbot's guesses, and the "does not fit" choices, which are theirs to
make. The tool never sends, books, accepts, declines or moves anything.

## Value for agentic engineers

The constraint that matters is conservation: every task's hours must be accounted for. In the plan
format, each task has an estimate, and the checker requires that its scheduled hours plus its "does
not fit" hours equal that estimate. It also rejects blocks outside working hours, overlaps with
fixed commitments or other blocks, blocks after a task's due day or time, and blocks off a task's
given or allowed days. With `--strict`, too little spare is an error, and so is a must left out
while spare sits before its due point that later work could have given up.

The weak point of any "generate, check, fix" loop is the fix: a model told that the week does not
add up can delete a task, cut an estimate, drop a meeting or stretch the working day, and the
arithmetic then passes. The checker's `--baseline` option closes those routes. Pass the first plan,
once its tasks have been compared with the person's list, and a later plan fails if it drops, adds
or cuts a task, loosens a deadline or a given day, moves a fixed commitment, changes the hours or
lowers the spare. A replan names what came up with `--new` and sets a `from` point, and blocks
before it must stay as they were. Most of these guards exist because a coding-agent session broke the
checker 12 times in 22 attempts.

The calendar export gives each event an ID built from the week, the task and its block number, and
a `SEQUENCE`, so a replan's file updates the events it moved; with `--previous`, it reads the file
the person last imported, raises the `SEQUENCE` and cancels the blocks a replan removed. With `--tz`, times are read in the person's time zone and
written in UTC, and a time the clocks skip or repeat is refused rather than guessed. It runs on Python 3 with the standard library, and the
skill installs as a Claude Code plugin or as a folder in any agent that reads skills.

## How it works

The project folder holds:

- `base/INSTANT.md`, the small file the Level 1 prompt links to.
- `base/ASSISTANT.md`, the standing instructions for an assistant.
- `templates/my-week.md`, the set-up a person fills in once.
- `skills/plan-my-week/SKILL.md`, the full method, with `references/plan-format.md` and the two
  scripts with their tests.

The steps are the same at every level: work out the hours, marking assumptions; place the fixed
commitments; list every task in the person's words and estimate it, marked "est."; mark the musts;
keep 15 percent of the free hours spare; fit musts first, then the rest; place the blocks; check the
arithmetic before answering.

The one mistake it is designed to catch is a week that looks as if it fits because something was
hidden: a task gone, an estimate shrunk, or a block on top of a meeting.

## Evidence

Everything was run by AI sessions between 30 November and 21 December 2026, on invented inputs. No
person has tried any level.

**Structure.** The repository's project and link checkers pass.

**Function, Level 1.** Each run was a fresh Claude session playing a chat app, given only the
message and `INSTANT.md` as the content of the link. After the first day, every input was written
by a separate session that never saw the instructions. A separate session checked each reply with
the checker. Every run from 7 December kept every task and invented none. On 15 December seven runs of
three weeks passed `--strict` with every must on time, and verdicts for the same message differed by
at most half an hour.

On 21 December an unseen week held Christmas Day. Two runs counted it as nearly seven free hours, and
one finished a tax return on it: the text had no rule for public holidays. With a rule added, two runs
left the day out and finished every must before it. A person who works Thanksgiving kept the shift,
and an ordinary week was given no holiday. Three of those four passed `--strict`. The fourth left out a
garage visit that its spare time at work could not hold, which the format cannot say. No chat app has
opened the link.

**Function, Level 2.** Simulated by Claude sessions outside any app on ten days, set up with the
standing instructions, the skill and a saved set-up. Between 7 and 10 December reviewers judged all
nine test scripts a pass. One Christmas week ran on 21 December, judged by the builder only. No real
Project or assistant has run them.

**Function, Level 3.** 58 tests pass. Coding-agent and reviewer sessions followed the engineer guide
and wrote broken plans to find holes; each hole they named was closed with a test. On 15 December
a reviewer found four faults in two new pieces; they were fixed that day, not reviewed again.

**Quality.** Thirteen reviewer sessions that did not build the tool scored it against the repository's
level rubric:

| Criterion | Target | R1 | R4 | R12 | R13 |
| --- | --- | --- | --- | --- | --- |
| Level 1: immediate value | 95 | 70 | 89 | 94 | 95 |
| Level 1: zero configuration | 100 | 75 | 83 | 84 | 85 |
| Level 2: practical business value | 90 | 78 | 85 | 90 | 90 |
| Level 2: personal assistant usability | 90 | 66 | 73 | 84 | 84 |
| Level 3: engineering utility | 90 | 80 | 89 | 93 | 93 |
| Level 3: integration flexibility | 90 | 76 | 85 | 89 | 89 |
| Differentiation between levels | 95 | 84 | 90 | 91 | 91 |
| Consistency with the tool's purpose | 95 | 72 | 86 | 94 | 94 |
| Overall | | 73 | 85 | 90 | 90 |

Three criteria meet their targets: immediate value, engineering utility and practical business value.
Round 13 held 90, judged that all three levels deliver distinct value, Level 2 only in simulation, and
said more AI rounds are not worth doing before a person tries it. Later changes, the holiday rule
included, have not been scored.

## Limits and later steps

- No person, no real chat app and no assistant platform has run it. Next: the
  Level 1 prompt in two chat apps, and the Level 2 scripts in a real Project.
- The verdict rests on the model's estimates. Near the line between two verdicts, one
  message gave both "fits only if nothing goes wrong" and "3 h over". Every reply says how many
  hours are its estimates; the person corrects them.
- What the plan contains still moves between runs, even when the verdict holds, and some smaller
  figures are off. When late hours are counted, the verdict can sound mild: "0.5 h over" in one
  simulated week hid 8 h over in the person's own hours.
- Every input was written by AI. Real weeks come next.
- The format holds one working window a day, the plan itself carries no time zone, and no calendar
  app has imported the export.
- The checker checks arithmetic and order, not judgement. It cannot tell whether the person or the
  planner chose a move, and it does not know the calendar: a holiday the plan missed passes.

## Try it

https://github.com/bar181/practical-ai/tree/main/projects/plan-my-week

Gist: not yet published.
