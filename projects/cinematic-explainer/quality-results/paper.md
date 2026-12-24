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
  drafter, the stage the builder fills, and 67 tests. Python standard library only.

## Value for business people

People explain processes every week: a shop's service steps, a new hire's first 90 days, a lesson.
A chatbot asked in one sentence can already make a striking page. In the baseline test for this
project, a plain chatbot's page about coffee for new café staff carried about 48 sentences with
figures and named no source for any of them, and its quiz could not be reset.

Here each figure sits beside the words it came from: a line of your handbook, or a sentence on a page
the assistant opened. Anything without such words shows as "Not yet checked". Milestone 2 adds what
makes a page remembered: pictures that draw themselves, show their parts in order, fill or count up;
a line staff can say at the counter; and a quiz whose right answers come from the stops' own facts.
The person still checks the open figures, judges the sources, reads the quiz once, and decides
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

The checker returns a report or JSON with an exit code, so it works as a gate. `draft_quiz.py`
drafts questions from the stops' own headlines, the same way every time: wrong answers come first
from other stops' figures in the same unit (the mix-ups a newcomer makes), and only questions that
pass J11 are kept. The stage chooses its scene from the journey's kind and never runs a moment under
reduced motion.

## How it works

1. **Pick one journey:** size, time, the steps of a process, or the layers of a system.
2. **Write the stops as data,** each with a picture as SVG shapes and a `moment`.
3. **Back every figure** with a fact that quotes its source, or mark it `[check]`.
4. **Add tips and a quiz:** `draft_quiz.py journey.json`, then reword.
5. **Check:** `check_journey.py journey.json`.
6. **Build:** `build_explainer.py journey.json -o explainer.html`.
7. **Look:** desktop, phone, keyboard, held arrow key, reduced motion.

The one mistake it is designed to catch: a figure, or a quiz answer, that looks sourced but is not.
Level 1 cannot run Python, so its guide puts a short version of the same rules in the page's own
script, for the stops and for the quiz.

## Evidence

All runs were made by AI sessions on 23 and 24 December 2026, in Claude only, on invented inputs or
public web pages. No person has tried any level.

**Structure.** The repository's project and link checks pass.

**Function.**

- **Level 1:** three fresh sessions, each reading the guide from disk in place of the link: the
  baseline's coffee request with web access, before and after the review fixes, and an invented
  clinic's notes. Their own checks reported 79 of 79, 67 of 67 and 71 of 71 figures backed, each
  with a 6-question quiz. The sessions chose a path scene for a process and a timeline for 90 days.
- **Level 2:** simulated in fresh sessions set up as a Claude Project, each round in one
  conversation. Round 1 ran eight scripts: 7 passed, and T3 failed strictly because a one-stop
  change also had to change its quiz question and a source said in chat had no place. After fixes,
  T3, T6 and T8 passed, and the checker accepted the journey file.
- **Level 3:** a fresh coding agent built an 11-stop layers journey with every moment and a
  10-question quiz, and made 34 attempts to break J10 and J11. It found 22 holes; 16 are closed with
  tests and six remain as documented limits.

**Quality.** A blind reviewer compared a plain chatbot's page with the project's for the same
request, without knowing which was which. In milestone 1 it preferred the project's slightly, for
trust alone, and found the plain page more striking. In this milestone a second blind reviewer,
judging the run made after the fixes, again preferred the project's slightly, and found it the more
striking page. The plain page now wins only on teaching depth. Two independent AI review rounds
scored the rubric. Round 2:

| Criterion | Target | Round 2 |
| --- | --- | --- |
| Level 1: immediate value | 95 | 85 |
| Level 1: zero configuration | 100 | 86 |
| Level 2: practical business value | 90 | 76 |
| Level 2: personal assistant usability | 90 | 74 |
| Level 3: engineering utility | 90 | 86 |
| Level 3: integration flexibility | 90 | 83 |
| Differentiation between levels | 95 | 87 |
| Consistency with the tool's purpose | 95 | 81 |

No criterion reaches its target. Small fixes made after round 2 have not been reviewed again.

## Limits and later steps

- It checks that a figure is in its quote, not that the source is right or current.
- Numbers written as words are not counted. J10 and J11 match class names, figures and words, not
  meaning: a question asked in the negative, a wrong answer in other units, or a weaker bound
  ("at least 7" when the rule is 14) is not caught. A person reads the quiz.
- Quotes from web sources and words said in chat are taken on trust.
- The plain chatbot's page still teaches more per chapter.

Three milestones remain: Cosmic Zoom, the 38-stop zoom from the Planck length to the observable
universe, rebuilt as a checked journey; an agent step that opens each web source and records the
day; and video export, with tests by a person on live platforms.

## Try it

The project folder: [github.com/bar181/practical-ai/tree/main/projects/cinematic-explainer](https://github.com/bar181/practical-ai/tree/main/projects/cinematic-explainer).
Its README holds the one-message prompt.

Gist: not yet published.
