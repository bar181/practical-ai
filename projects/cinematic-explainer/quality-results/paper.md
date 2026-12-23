# Cinematic Explainer: playable explainers with a source behind every figure

> Turns notes, a process or a topic into one web page people play like a film and step through like a slideshow, where every figure on screen is traced to quoted words and checked by a fixed rule.

![How Cinematic Explainer works: your material, stops as data, a fixed rule that checks every figure, and one playable page](../_build/img/gist-visual.svg)

## North Star

Every figure a viewer sees in an explainer can be traced, in one click, to the exact words it came
from, and no figure without such words reaches the page unmarked.

## Three ways to use it

- **Level 1, instant experience:** one message, with your notes or a topic, in Claude, ChatGPT or
  Gemini. The chatbot follows one small guide file and returns a playable page: a title screen, a
  picture drawn in code for every stop, a camera move between stops, controls, keys, a link for each
  stop and a facts panel. The page counts its own figures at load and prints how many are backed by
  a quoted fact.
- **Level 2, assistant capability:** standing instructions for an assistant that keeps them, such
  as a Claude or ChatGPT Project or a Gemini Gem. Set up once with the organisation's name, colour,
  usual audience and trusted sources, it answers plain requests: make an explainer of our
  onboarding steps, check the facts on it, change step 4, give me the journey file.
- **Level 3, engineering toolkit:** a journey file format with a JSON Schema, a checker that gives
  the same verdict every time, a builder that refuses a failing journey and writes one
  self-contained page, the stage it fills, and 34 tests. Python standard library only.

## Value for business people

People explain processes and big ideas every week: a shop's service steps to new staff, an opening
shift to new baristas, a lesson to a class. A chatbot asked in one sentence can already make a
striking page. What it does not do is show where its numbers came from. In the baseline test for
this project, a plain chatbot's page about coffee for new café staff carried about 48 sentences with
figures and named no source for any of them.

Here, each figure sits beside the words it was taken from: a line of your handbook, or a sentence
on a page the assistant opened. Anything without such words is shown as "Not yet checked". The
person still checks those, judges whether the sources are good, and decides whether to share. The
time saved has not been measured; the first version takes one message.

## Value for agentic engineers

The project turns a property people usually ask a model to respect ("do not invent figures") into
a contract a program checks. The model writes data, not prose: each stop carries `facts`, and each
fact has `says`, a `source` and a `quote`. Arithmetic goes in `calc` and is redone by the checker.
The checker's rules:

| Rule | It refuses |
| --- | --- |
| J4 | A figure on screen (with its scale: 10 is not 10 million or 10%) that no fact on its stop gives |
| J5 | A fact whose quote does not hold its figures, or a quote not found word for word in a local source file |
| J6 | A calculation whose result does not match, or whose inputs are not quoted |
| J7 | Nothing: it lists every `[check]` item, so open figures are never silent |
| J9 | A picture with script, style, links or embeds; a source link that is not http or https |

It returns a report or JSON with an exit code, so it works as a gate: a drafting agent writes the
journey, the checker hands back errors naming the stop, the rule and the figure, and only a passing
journey is built. It composes with tools that open web sources, with a reviewer that scores the
page, and with a browser check of the built page.

## How it works

1. **Pick one journey:** size, time, the steps of a process, or the layers of a system.
2. **Write the stops as data,** ten to forty of them, each with a picture as SVG shapes.
3. **Back every figure** with a fact that quotes its source, or mark it `[check]`.
4. **Check:** `check_journey.py journey.json`.
5. **Build:** `build_explainer.py journey.json -o explainer.html`. The page has no outside requests.
6. **Look:** desktop, phone, keyboard, reduced motion.

The one mistake it is designed to catch: a figure that looks sourced but is not. In testing, the
checker caught a "3 days" where the handbook says "Three days", a calculation that used a number no
quote held, and, after a one-stop change, a quote of "15 minutes" while the handbook file still said
10.

Level 1 cannot run Python, so its guide has the page carry a short version of the same rule in its
own script: a fact's figure must be in its quote or be its worked result, and a figure on screen
must come from such a fact.

## Evidence

All runs were made by AI sessions on 23 December 2026, on invented inputs, in Claude only. No
person has tried any level.

**Structure.** The repository's project check passes.

**Function.**

- **Level 1:** two fresh sessions, two inputs, with the guide's text pasted. Both pages had no
  errors, no outside requests, worked at phone width and with reduced motion. Their own checks
  reported 55 of 55 and 82 of 82 figures backed. In the second run the session opened 12 web pages;
  a reviewer later opened 8 of its sources and found all 8 quotes exact. A run that had to open the
  guide's link itself could not, because the test environment refused the fetch.
- **Level 2:** simulated in one fresh session set up as a Claude Project, all six test scripts, in
  one conversation. The brand came from saved context, an unsourced $60 was shown as not yet
  checked, and a change touched one stop. Not run on any live platform.
- **Level 3:** a fresh coding agent loaded the skill, built a ten-stop explainer from its own
  invented source (32 of 32 figures traced), met the output contract item by item, and tried to
  break the gate. It and two reviewers found 14 ways around it; all are now refused with a test,
  except two documented limits.

**Quality.** A blind reviewer compared the plain chatbot's page with the project's page for the
same request, without knowing which was which. It preferred the project's, slightly: it could
check every number before training staff. It found the plain page more striking and better at
teaching. Two independent AI reviewers scored the rubric; the second round averaged 79.5, against targets of
90 to 100:

| Criterion | Target | Round 2 |
| --- | --- | --- |
| Level 1: immediate value | 95 | 82 |
| Level 1: zero configuration | 100 | 85 |
| Level 2: practical business value | 90 | 74 |
| Level 2: personal assistant usability | 90 | 68 |
| Level 3: engineering utility | 90 | 80 |
| Level 3: integration flexibility | 90 | 82 |
| Differentiation between levels | 95 | 85 |
| Consistency with the tool's purpose | 95 | 80 |

Six holes in the gate were closed after that review and have not been reviewed again.

## Limits and later steps

- It checks that a figure is in its quote, not that the source is right or reliable.
- Numbers written as words are not counted. A unit number such as 1000, used as a real count inside
  a calculation, is not caught. Quotes from web sources are taken on trust: the checker reads only
  local files.
- The pictures are line drawings. The blind reviewer found the plain chatbot's page more memorable.

Four milestones remain: a picture kit and an optional quiz, so the page teaches as well as it
checks; Cosmic Zoom, the 38-stop zoom from the Planck length to the observable universe, rebuilt as
a checked journey; an agent step that opens each web source and records the day; and video export
with tests by a person on live platforms.

## Try it

The project folder: [github.com/bar181/practical-ai/tree/main/projects/cinematic-explainer](https://github.com/bar181/practical-ai/tree/main/projects/cinematic-explainer).
Its README holds the one-message prompt.

Gist: not yet published.
