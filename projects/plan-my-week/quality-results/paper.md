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
  behaviour, a JSON Schema, a calendar file export and 39 tests. An agent writes the plan; a script checks it
  before a person sees it.

## Value for business people

Planning a week is a job almost everyone repeats, and the usual failure is quiet: a list that does
not fit the week, discovered on Friday as a missed promise. A chatbot asked to "plan my week" will
usually produce a tidy schedule. It rarely says that the list is bigger than the week, and it can
drop a task or squeeze an estimate to make the schedule look complete.

Plan my week puts the overload first, as a number. Then it names what will not happen, with a
choice for each (next week, cut, hand off, drop, or ask whoever set it) and a one-line message ready
for anyone who expects the work. It also names the one estimate that would change the week most if
it is wrong. The time saved is the Monday shuffle and the replans during the week; no measurement of
that saving has been made.

The person still checks three things: the fixed commitments against their real calendar, the hours
marked "est.", which are the chatbot's guesses, and the "does not fit" choices, which are theirs to
make. The tool never sends, books, accepts, declines or moves anything.

## Value for agentic engineers

The constraint that matters is conservation: every task's hours must be accounted for. In the plan
format, each task has an estimate, and the checker requires that its scheduled hours plus its "does
not fit" hours equal that estimate. It also rejects blocks outside working hours, overlaps with
fixed commitments or other blocks, blocks after a task's due day or due time, blocks off the day a
person gave a task, and blocks on days when a needed person is absent. With `--strict`, too little
spare time is an error.

The weak point of any "generate, check, fix" loop is the fix: a model told that the week does not
add up can delete a task, cut an estimate, drop a meeting or stretch the working day, and the
arithmetic then passes. The checker's `--baseline` option closes those routes. Pass the first plan,
once its tasks have been compared with the person's list, and a later plan fails if it drops, adds
or cuts a task, loosens a deadline or a given day, moves a fixed commitment, changes the hours or
lowers the spare. A replan names what came up with `--new` and sets a `from` point: free time and
spare then count from that point, and a block that already started must stay as it was. With
`--strict`, the spare must sit in gaps of half an hour or more. Most of these guards exist because a
coding-agent session that did not build the tool broke the checker 12 times in 22 attempts.

The calendar export gives each event an ID built from the week, the task and its block number, and
a `SEQUENCE`, so a replan's file updates the events it moved; with `--previous`, it writes the
blocks a replan removed as cancelled. Everything runs on Python 3 with the standard library, and the
skill installs as a Claude Code plugin or as a folder in any agent that reads skills. It composes with other tools: meeting actions in, a status update out.

## How it works

The project folder holds:

- `base/INSTANT.md`, the small file the Level 1 prompt links to.
- `base/ASSISTANT.md`, the standing instructions for an assistant.
- `templates/my-week.md`, the set-up a person fills in once.
- `skills/plan-my-week/SKILL.md`, the full method, with `references/plan-format.md` and the two
  scripts with their tests.

The steps are the same at every level. Work out the hours, with any assumption marked. Place the
fixed commitments. List every task in the person's words. Estimate the hours, marked "est.". Mark
the musts. Count the free hours and keep 15 percent spare for surprises. Fit musts first, then what
unblocks others, then the rest in the person's order. Place the blocks, with hard work in the
longest free stretch. Then check the arithmetic before answering.

The one mistake it is designed to catch is a week that looks as if it fits because something was
hidden: a task gone, an estimate shrunk, or a block on top of a meeting.

## Evidence

Everything was run by AI sessions on 30 November, 2 December and 3 December 2026, on invented
inputs. No person has tried any level.

**Structure.** The repository's project checker passes, and the link checker finds no broken links.

**Function, Level 1.** Seven rounds, each by a fresh Claude session playing a chat app, given only
the message and `INSTANT.md` as the content of the link. Three used inputs the builder wrote. Four
used two inputs written by a separate session that never saw the instructions, a teacher and a
freelance designer, in a chat that can draw, so each run also drew the week as a calendar. A
separate session checked every reply with the checker. In the last round, on the text as it now
stands, both replies kept every task (12 of 12 and 14 of 14), invented none, kept given days and
times, passed under `--strict`, and added up by hand. Each said what its verdict rests on, with the
figure each assumption would change it to. The fifth acceptance line, a real chat app fetching the
link, is not proven: the link points to the main branch, where the folder appears only after merge.

**Function, Level 2.** Simulated by Claude sessions outside any app on three days, set up with the
standing instructions and the skill. All nine test scripts ran, including a carry-over pasted into
a new chat, and "set me up" in a new chat with nothing saved. No meeting was moved, no arithmetic
error was found, and nothing was claimed as saved. No real Project or assistant has run them.

**Function, Level 3.** 39 tests pass. Coding-agent sessions followed the engineer guide, with a
replan and a calendar update, and wrote broken plans to find holes. All but two small holes were
closed with tests. The last two fixes are backed by their tests only.

**Quality.** Five reviewer sessions that did not build the tool scored it against the repository's
level rubric:

| Criterion | Target | R1 | R3 | R5 |
| --- | --- | --- | --- | --- |
| Level 1: immediate value | 95 | 70 | 86 | 90 |
| Level 1: zero configuration | 100 | 75 | 83 | 83 |
| Level 2: practical business value | 90 | 78 | 82 | 86 |
| Level 2: personal assistant usability | 90 | 66 | 72 | 75 |
| Level 3: engineering utility | 90 | 80 | 88 | 89 |
| Level 3: integration flexibility | 90 | 76 | 85 | 85 |
| Differentiation between levels | 95 | 84 | 88 | 90 |
| Consistency with the tool's purpose | 95 | 72 | 79 | 88 |
| Overall | | 73 | 83 | 86 |

Every criterion is still below its target. The last reviewer judged that all three levels deliver
distinct value, Level 2 only in simulation.

## Limits and later steps

- No person, no real chat app and no assistant platform has run it. That is the next step: the
  Level 1 prompt in two chat apps after merge, and the Level 2 test scripts in a real Project.
- The verdict moves between runs. Four runs of the designer's message gave 2.5 h over, 0.5 h over,
  "fits" and 3 h over, as the model's estimates and assumed times changed. The "This rests on" line
  names the assumptions, but the spread has not been measured on one text.
- Every input was written by an AI session. Inputs from real weeks are needed.
- The format holds one working window a day. Times carry no time zone. No calendar app has imported
  the export.
- Two checker holes are open: a must can be pushed out of a week with room, and a spare share
  near zero passes.
- Estimates are guesses until the person corrects them; the checker checks arithmetic, not
  judgement.

## Try it

https://github.com/bar181/practical-ai/tree/main/projects/plan-my-week

Gist: not yet published.
