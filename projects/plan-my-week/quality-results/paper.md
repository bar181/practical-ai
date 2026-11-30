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
  behaviour, a calendar file export and 24 tests. An agent writes the plan; a script checks it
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
add up can delete a task or cut an estimate, and the arithmetic then passes. The checker's
`--baseline` option closes that route. Pass the first plan, once its tasks have been compared with
the person's list, and any later plan that drops a task, adds one or lowers an estimate fails. This
gap was found by a coding-agent session that tried to break the checker, not by the builder.

The calendar export gives each event an ID built from the week, the task and its block number, so a
replan's file updates the events it moved instead of adding copies. Everything runs on Python 3 with
the standard library, and the skill is in the open Agent Skills layout, so it installs as a Claude
Code plugin or as a folder in any agent that reads skills. It composes with the repository's other
tools: meeting actions in, a weekly status update out on Friday.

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

All of this was run on 30 November 2026 by AI sessions, on inputs the builder invented. No person
has tried any level.

**Structure.** The repository's project checker passes, and the link checker finds no broken links.

**Function, Level 1.** Three rounds on two inputs, a bakery owner and a software developer. Each run
was a fresh Claude session playing a chat app, given only the message and `INSTANT.md` as the
content of the link. In the last round, a separate reviewer session transcribed both replies into
the plan format and ran the checker. Both passed with no errors, also under `--strict`. Every task
was present once, none was invented, and fixed commitments and given days stayed where the person
put them. Four of the five acceptance lines passed for each reply. The fifth, a real chat app
fetching the link, is not proven: the link points to the main branch, where the folder appears only
after merge.

**Function, Level 2.** Simulated twice by a Claude session outside any app, set up with the standing
instructions, the skill and a saved set-up, running seven test scripts. A separate session judged
the second round: 6 passed, 1 partly (an estimate correction over-applied, since fixed in the skill),
none failed. No real Project or assistant has run them.

**Function, Level 3.** The tests pass. A coding-agent session followed the engineer guide and
produced a plan the checker passed. It then built five broken plans and the checker caught two. The
three it missed (a task deleted from the list, an estimate cut in the list, a block after a noon
deadline) led to `--baseline` and `due_time`; all three are now caught.

**Quality.** Two reviewer sessions that did not build the tool scored it against the repository's
level rubric. The first gave 73 out of 100. The second, after changes, gave 78:

| Criterion | Target | Round 1 | Round 2 |
| --- | --- | --- | --- |
| Level 1: immediate value | 95 | 70 | 81 |
| Level 1: zero configuration | 100 | 75 | 80 |
| Level 2: practical business value | 90 | 78 | 77 |
| Level 2: personal assistant usability | 90 | 66 | 66 |
| Level 3: engineering utility | 90 | 80 | 86 |
| Level 3: integration flexibility | 90 | 76 | 79 |
| Differentiation between levels | 95 | 84 | 85 |
| Consistency with the tool's purpose | 95 | 72 | 75 |

Every criterion is below its target. The reviewers judged Level 3 to deliver distinct value, Level 1
to deliver it on two inputs but not yet strikingly, and Level 2 only partly, because it has only
been simulated.

## Limits and later steps

- No person, no real chat app and no assistant platform has run it. That is the next step: the
  Level 1 prompt in two chat apps after merge, and the Level 2 test scripts in a real Project.
- Every input was invented by the builder. Inputs from real weeks are needed.
- No run has drawn the optional calendar picture in a chat that can draw.
- The format holds one working window a day, and has no "from now" point for a replan.
- The calendar export has no update sequence and does not cancel removed blocks.
- The estimates are the chatbot's guesses until the person corrects them; the checker checks
  arithmetic, not judgement.

## Try it

https://github.com/bar181/practical-ai/tree/main/projects/plan-my-week

Gist: not yet published.
