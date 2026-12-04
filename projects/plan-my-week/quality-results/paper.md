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
  behaviour, a JSON Schema, a calendar file export and 41 tests. An agent writes the plan; a script checks it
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
while spare sits empty before its due point.

The weak point of any "generate, check, fix" loop is the fix: a model told that the week does not
add up can delete a task, cut an estimate, drop a meeting or stretch the working day, and the
arithmetic then passes. The checker's `--baseline` option closes those routes. Pass the first plan,
once its tasks have been compared with the person's list, and a later plan fails if it drops, adds
or cuts a task, loosens a deadline or a given day, moves a fixed commitment, changes the hours or
lowers the spare. A replan names what came up with `--new` and sets a `from` point, and blocks
before it must stay as they were. Most of these guards exist because a coding-agent session that did
not build the tool broke the checker 12 times in 22 attempts.

The calendar export gives each event an ID built from the week, the task and its block number, and
a `SEQUENCE`, so a replan's file updates the events it moved; with `--previous`, it writes the
blocks a replan removed as cancelled. Everything runs on Python 3 with the standard library, and the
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

Everything was run by AI sessions on 30 November and 2, 3 and 4 December 2026, on invented
inputs. No person has tried any level.

**Structure.** The repository's project checker passes, and the link checker finds no broken links.

**Function, Level 1.** Each run was a fresh Claude session playing a chat app, given only the
message and `INSTANT.md` as the content of the link. Three rounds used inputs the builder wrote.
The rest used two inputs written by a separate session before it saw the instructions, a teacher
and a freelance designer, in a chat that can draw, so each run also drew the week as a calendar. A
separate session checked every reply with the checker. On 4 December the designer message ran four
times and the teacher message once. All five kept every task, invented none, passed under
`--strict`, added up by hand, and said what the verdict rests on, with figures. The fifth acceptance line, a real chat app fetching the
link, is not proven: the link points to the main branch, where the folder appears only after merge.

**Function, Level 2.** Simulated by Claude sessions outside any app on three days, set up with the
standing instructions and the skill. All nine test scripts ran, including a pasted carry-over and
"set me up" in a new chat. No meeting was moved, no arithmetic error was found, and nothing was
claimed as saved. No real Project or assistant has run them.

**Function, Level 3.** 41 tests pass. Coding-agent sessions followed the engineer guide, with a
replan and a calendar update, and wrote broken plans to find holes. Each hole they named was closed
with a test. The newest rule, that a must cannot be left out while usable spare sits empty before
its due point, caught one real fault when re-run on every recorded plan: an earlier agent replan
that sent a must to "ask" with room left. The last fixes are backed by their tests only.

**Quality.** Six reviewer sessions that did not build the tool scored it against the repository's
level rubric:

| Criterion | Target | R1 | R3 | R6 |
| --- | --- | --- | --- | --- |
| Level 1: immediate value | 95 | 70 | 86 | 90 |
| Level 1: zero configuration | 100 | 75 | 83 | 83 |
| Level 2: practical business value | 90 | 78 | 82 | 86 |
| Level 2: personal assistant usability | 90 | 66 | 72 | 76 |
| Level 3: engineering utility | 90 | 80 | 88 | 90 |
| Level 3: integration flexibility | 90 | 76 | 85 | 85 |
| Differentiation between levels | 95 | 84 | 88 | 90 |
| Consistency with the tool's purpose | 95 | 72 | 79 | 89 |
| Overall | | 73 | 83 | 86 |

One criterion, engineering utility, meets its target; the rest are below. The last reviewer judged that all three levels deliver
distinct value, Level 2 only in simulation.

## Limits and later steps

- No person, no real chat app and no assistant platform has run it. That is the next step: the
  Level 1 prompt in two chat apps after merge, and the Level 2 test scripts in a real Project.
- The verdict moves between runs. Four runs of one message on one text kept the same free time
  (29.75 h), plan and spare, but the model's estimates put the work at 29.5 h to 33 h, so the verdict
  ranged from "fits only if nothing goes wrong" to "3 h over". The plan is stable; the headline
  number is not yet one to quote.
- Time just after a child's pick-up counts as work unless the person says otherwise. The reply says
  so, with the figure, but the verdict rests on the hopeful reading.
- Every input was written by AI, and the two test messages are now quoted in the instructions. A
  week written by a session that never saw the text, then real weeks, come next.
- The format holds one working window a day. Times carry no time zone. No calendar app has imported
  the export.
- Three small checker gaps are open: a must due later can take an earlier must's time, a non-must
  can be left out of an empty week, and a person's own hand-off of a must fails `--strict`.
- The checker checks arithmetic, not judgement.

## Try it

https://github.com/bar181/practical-ai/tree/main/projects/plan-my-week

Gist: not yet published.
