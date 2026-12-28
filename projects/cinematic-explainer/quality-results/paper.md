# Cinematic Explainer: playable explainers with a source behind every figure

> Turns notes, a process or a topic into one web page people play like a film, with moving pictures and a quiz, where every figure and every quiz answer is traced to quoted words and checked by a fixed rule.

![How Cinematic Explainer works: your material becomes stops as data, a fixed rule checks every figure and quiz answer, and one playable page comes back with moving pictures, a scene that shows where you are, and a quiz that quotes its source](../_build/img/gist-visual.svg)

## North Star

Every figure a viewer sees, and every answer the quiz marks right, can be traced in one click to the
exact words it came from, and no figure without such words reaches the page unmarked.

## Three ways to use it

- **Level 1, instant experience:** one message, with your notes or a topic, in Claude, ChatGPT or
  Gemini. The chatbot follows one guide file and returns a playable page: a moving picture for every
  stop, a path, timeline or stack that shows where you are, a link for each stop, a facts panel, and
  a "Check yourself" quiz that shows the quote behind each answer. The page counts its own figures
  at load.
- **Level 2, assistant capability:** standing instructions for an assistant that keeps them, such as
  a Claude or ChatGPT Project or a Gemini Gem. Once set up, it answers plain requests: make an
  explainer of our onboarding steps, add a quiz, make step 3 come alive, change step 4 to 15
  minutes, give me the journey file.
- **Level 3, engineering toolkit:** a journey file format with a JSON Schema, a checker with rules
  J1 to J11 that gives the same verdict every time, a builder that refuses a failing journey, a quiz
  drafter, the stage the builder fills, and 87 tests. Python standard library only.

## Value for business people

People explain processes every week: a shop's service steps, a new hire's first 90 days, a lesson.
A chatbot asked in one sentence can already make a striking page. In the baseline test for this
project, a plain chatbot's page about coffee for new café staff carried about 48 sentences with
figures and named no source for any of them, and its quiz could not be reset.

Here each figure sits beside the words it came from: a line of your handbook, or a sentence on a page
the assistant opened. Anything without such words shows as "Not yet checked". Pictures that draw themselves, a line
staff can say at the counter and a quiz traced to the facts make it remembered. The person still checks the open figures, judges the sources, reads the quiz once, and decides
whether to share. The time saved has not been measured.

## Value for agentic engineers

The project turns "do not invent figures" into a contract a program checks. The model writes data,
not prose. Each stop carries `facts`, and each fact has `says`, a `source` and a `quote`. Arithmetic
goes in `calc` and is redone. Milestone 2 extends the contract to the parts that make a page
memorable:

| Rule | It refuses |
| --- | --- |
| J4 | A figure on screen, in any field including a tip, that no fact on its stop gives |
| J5 | A quote that does not hold its figures, or is not found word for word in a local source file |
| J6 | A calculation whose result does not match, or whose inputs are not quoted |
| J10 | A moment with nothing to move: `draw` with no stroked shape, `reveal` without parts `r1` and `r2`, `fill` without a part `f`, `count` with no digits |
| J11 | A quiz answer marked right that its stop does not back (figure and unit, or whole words in a quote); a wrong answer the stop supports; a question asked twice; more than 10 |

Milestone 3 carries the contract through arithmetic. A calculation may use a figure that is still
marked `[check]`; the checker redoes the sum and keeps the result open. Converting 4.24 light-years
to metres with a quoted light-year gives a figure that stays "Not yet checked" until 4.24 itself is
quoted. A unit number such as 60 counts as the open figure when an open fact states it. Scientific
notation is read whole. The verdict names each open fact, and the builder marks exactly those on the
page, so the page's tally always agrees with the checker.

![An unchecked figure stays unchecked through arithmetic: 4.24 light-years, not yet checked, times a quoted light-year, gives 4.011 times ten to the sixteenth metres, which the checker redoes and marks not yet checked too](../_build/img/open-figures.svg)

The checker returns a report or JSON with an exit code, so it works as a gate. `draft_quiz.py`
drafts questions from the stops' own headlines, keeping only those that pass J11.

## How it works

1. **Pick one journey:** size, time, the steps of a process, or the layers of a system.
2. **Write the stops as data,** each with a picture as SVG shapes and a `moment`.
3. **Back every figure** with a fact that quotes its source, or mark it `[check]`.
4. **Add tips and a quiz:** `draft_quiz.py journey.json`, then reword.
5. **Check:** `check_journey.py journey.json`.
6. **Build:** `build_explainer.py journey.json -o explainer.html`.
7. **Look:** desktop, phone, keyboard, held arrow key, reduced motion.

The one mistake it is designed to catch: a figure, or a quiz answer, that looks sourced but is not,
including one worked out from a figure nobody has checked.
Level 1 cannot run Python, so its guide puts a short version of the same rules in the page's own
script, for the stops and for the quiz.

## Evidence

All runs were made by AI sessions on 23, 24 and 28 December 2026, in Claude only, on invented
inputs or public web pages. No person has tried any level.

**Structure.** The repository's project and link checks pass.

**Function.**

- **Level 1:** three fresh sessions, two inputs (a coffee request with web access, twice, and an
  invented clinic's notes). Their own checks found every figure backed: 79, 67 and 71, each with a
  6-question quiz.
- **Level 2:** simulated in fresh sessions set up as a Claude Project. Round 1: 7 of 8 scripts
  passed. After fixes, the three rerun passed and the checker accepted the journey file.
- **Level 3:** a fresh coding agent built an 11-stop layers journey with every moment and a
  10-question quiz, and made 34 attempts to break J10 and J11. It found 22 holes; 16 are closed with
  tests and six remain as documented limits. For milestone 3, Cosmic Zoom's 38 stops became a journey
  file on a log axis with the reader as the yardstick. The run could not open the source pages, so
  all 87 figures on screen are marked "Not yet checked"; two constants are quoted. A second agent
  attacked the new rules in two rounds: 13 holes closed with tests, and two deliberate respellings
  remain as documented limits.

**Quality.** A blind reviewer compared a plain chatbot's page with the project's for the same
request, without knowing which was which. Two such reviewers, in turn, preferred the project's slightly; the second
also found it the more striking page. The plain page now wins only on teaching depth. Two independent AI review rounds
scored the rubric. Round 2 scored 74 to 87 against targets of 90 to 100.

No criterion reaches its target. Small fixes made after round 2 have not been reviewed again. A
third reviewer, judging milestone 3, scored engineering utility 87 of 90 and found the Cosmic Zoom
journey honest about what is unchecked, but less memorable than the original, which has a continuous
zoom, a voice and music that the stage lacks.

## Limits and later steps

- It checks that a figure is in its quote, not that the source is right or current.
- Numbers written as words are not counted. J10 and J11 match class names, figures and words, not
  meaning: a question asked in the negative, a wrong answer in other units, or a weaker bound
  ("at least 7" when the rule is 14) is not caught. A person reads the quiz.
- Quotes from web sources and words said in chat are taken on trust.
- The plain chatbot's page still teaches more per chapter.
- An open figure deliberately rewritten as a sum of unit numbers can pass as backed. The rule stops
  mistakes, not a determined forger.
- Cosmic Zoom's figures are named but not yet quoted.

Two milestones remain: an agent step that opens each web source, copies the sentence and records the
day, starting with Cosmic Zoom's 69 open facts; and video export, with tests by a person on live
platforms.

## Try it

The project folder: [github.com/bar181/practical-ai/tree/main/projects/cinematic-explainer](https://github.com/bar181/practical-ai/tree/main/projects/cinematic-explainer).
Its README holds the one-message prompt.

Gist: not yet published.
