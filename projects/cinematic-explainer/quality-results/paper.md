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
  drafter, a source opener for agents with web access, a film recorder, the stage the builder fills,
  and 125 tests. Python standard library only, apart from the recorder (Playwright and ffmpeg).

## Value for business people

People explain processes every week: a shop's service steps, a new hire's first 90 days, a lesson.
A chatbot asked in one sentence can make a striking page. In the baseline test, a plain chatbot's
page about coffee for new café staff carried about 48 sentences with figures and named no source.

Here each figure sits beside the words it came from: a line of your handbook, or a sentence on a page
an assistant opened. Anything without such words shows as "Not yet checked", and where a source says
something else, the page shows its words. The person still judges the sources, reads the quiz once,
and decides whether to share. The time saved has not been measured.

## Value for agentic engineers

The project turns "do not invent figures" into a contract a program checks. The model writes data,
not prose. Each stop carries `facts`, and each fact has `says`, a `source` and a `quote`. Arithmetic
goes in `calc` and is redone. Rule J4 refuses a figure on screen that no fact on its stop gives;
J5 a quote that does not hold its figures; J6 a sum that does not come out; J11 a quiz answer marked
right that its stop does not back, or a wrong answer the stop supports.

Milestone 3 carries the contract through arithmetic: a sum that uses a figure still marked
`[check]` is redone, and its result stays open too, so 4.24 light-years in metres is "Not yet
checked" until 4.24 itself is quoted. The builder marks exactly the checker's open facts.

![An unchecked figure stays unchecked through arithmetic: 4.24 light-years, not yet checked, times a quoted light-year, gives 4.011 times ten to the sixteenth metres, which the checker redoes and marks not yet checked too](../_build/img/open-figures.svg)

Milestone 4 splits source checking between an agent and a program. An agent opens each page that
`open_sources.py worklist` lists and returns a dated record of the sentences it copied. `apply`
writes it back only if rules O1 to O8 hold: each quote cites its page, is one of its sentences and
holds every figure. One broken rule, and nothing is written. A page that gives another figure is
never "fixed": the fact stays open, with the source's own words.

![A dated record of opened pages: 37 sources searched and opened by agents, 58 open facts sorted into quoted, partly quoted, the page gives another figure, and not on the page, and the tally moving from 0 to 30 of 87 figures traced](../_build/img/sources-opened.svg)

Milestone 5 makes a film without losing the marks. Asked for a video, a capable agent re-draws the
page as its own film; the facts panel goes, and every "Not yet checked" with it. `record_video.py`
films the real page with its own player instead, burns the captions in from a WebVTT file, and logs
each stop as it arrives. Rules V1 to V8 check that log: every stop once, in order, none rushed; the
marks and the draft stamp exactly where the checker has them; every cited source in the credits; and
SHA-256 hashes of the journey, the page, the video and the captions, so a stale film or a swapped file
fails.

![The real page, filmed, and a program that checks the film: the page plays with its draft stamp and its not yet checked pill, a log goes through rules V1 to V8, and the film, captions, chapters, poster and record come out](../_build/img/film-record.svg)

The checker's JSON verdict and exit code make it a gate; `draft_quiz.py` keeps only questions that
pass J11.

## How it works

1. **Write the stops as data:** one journey, each stop with a picture as SVG shapes, and every
   figure backed by a fact that quotes its source, or marked `[check]`.
2. **Close open facts** with `open_sources.py`, where an agent can open web pages.
3. **Check, build and look:** `check_journey.py`, then `build_explainer.py`, then the page on a
   phone, with the keyboard and with reduced motion.
4. **Film it, if wanted:** `record_video.py`, which exits 1 unless V1 to V8 pass.

The one mistake it is designed to catch: a figure, or a quiz answer, that looks sourced but is not.
Level 1 cannot run Python, so its guide puts a short version of the rules in the page's own script.

## Evidence

All runs were made by AI sessions from 23 to 30 December 2026, in Claude only, on invented
inputs or public web pages. No person has tried any level.

**Structure.** The repository's project and link checks pass.

**Function.**

- **Level 1:** three fresh sessions, two inputs (a coffee request with web access, twice, and an
  invented clinic's notes). Their own checks found every figure backed: 79, 67 and 71, each with a
  6-question quiz.
- **Level 2:** simulated in a fresh session set up as a Claude Project: 7 of 8 scripts passed, then
  all three rerun after fixes.
- **Level 3:** engineer agents attacked each set of rules: 16 of 22 holes in the quiz and moment
  rules closed, 13 in the open-figure rules, 6 of 9 in `apply`. Six web-reading agents opened 35 of
  Cosmic Zoom's 37 source pages; 30 of its 87 figures are now traced and 55 facts stay open. NASA's
  Sun page, for one, says "about 865,000 miles (1.4 million kilometers)", where the stop shows 1.39
  million km.
- **The film:** both examples recorded and passed V1 to V8. Cosmic Zoom's draft film carries its
  stamp on all 38 stops and the pill on 32, with 40 sources on 2 credit pages. The rules' first runs
  found a checker gap: "2 nanometres" counted as backed by "2 meters" on the same stop. An engineer
  agent's first round got 11 of 18 attacks past the rules, one a credits card that clipped 34 of 61
  sources; after the fixes, a second round got through only by rewriting the record's hashes.

**Quality.** Two blind AI reviewers, each comparing a plain chatbot's page with the project's for the
same request, preferred the project's slightly; the second also found it more striking. For the film,
two blind reviewers clearly preferred a capable agent's re-drawn film, for its look: 1080p, quotes
on screen, a stronger caption box. On that example every fact was quoted, so the marks the recorder
keeps did not show. Rubric scores ran 73 to 88 against targets of 90 to 100.

No criterion reaches its target. Milestone 5's reviewer scored engineering utility 88 of 90 and
called the film "the only film whose coverage, timing, marks, credits and file hashes a program can
re-check".

## Limits and later steps

- It checks that a figure is in its quote, not that the source is right or current.
- Numbers written as words are not counted. J10 and J11 match class names, figures and words, not
  meaning: a question asked in the negative, a wrong answer in other units, or a weaker bound
  ("at least 7" when the rule is 14) is not caught. A person reads the quiz.
- The plain chatbot's page still teaches more per chapter.
- Without saved pages, a quote is checked against what the agent reports copying, not the page.
  Words said in chat are taken on trust. A part of a sentence can drop its meaning.
- An open figure deliberately rewritten as a sum of unit numbers can pass as backed. The rule stops
  mistakes, not a determined forger.
- 55 of Cosmic Zoom's facts are still open, and each needs a person's decision.
- The film rules read the recorder's own report, not the pixels: they stop honest mistakes and stale
  files, not a record rewritten with fresh hashes. The film is less polished than an agent's re-draw.
- The live platform tests need a person. Next: quotes on screen in the film, unit-aware figures.

## Try it

The project folder: [github.com/bar181/practical-ai/tree/main/projects/cinematic-explainer](https://github.com/bar181/practical-ai/tree/main/projects/cinematic-explainer).
Its README holds the one-message prompt.

Gist: not yet published.
