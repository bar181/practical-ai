# Cinematic Explainer: Explainers your assistant keeps

> Onboarding, training and product walkthroughs, made once and updated one stop at a time.

- **For:** business users, trainers and teachers, and their assistants.
- **You need:** an assistant that keeps instructions and can show a web page: a Claude Project, a ChatGPT Project, a Gemini Gem. Your own material, or sources you trust.
- **Tested in:** simulated in fresh AI sessions on 24 December 2026: all eight test scripts, then T3, T6 and T8 again after fixes, each round in one conversation rather than new chats, so memory across chats (T4) is not yet shown. Not yet run on any live platform, or by a person.

## Set it up once

1. Paste [`ASSISTANT.md`](../base/ASSISTANT.md) into a Claude or ChatGPT Project, a Gemini Gem, Grok, or a personal assistant's standing instructions.
2. If it takes files, add [`INSTANT.md`](../base/INSTANT.md) (the stage and the page's check), the skill, [`SKILL.md`](../skills/cinematic-explainer/SKILL.md), and [`journey-format.md`](../skills/cinematic-explainer/journey-format.md). If it takes none, SKILL.md holds the journey shape on its own.
3. Tell it once: your organisation's name, your accent colour, who usually watches, and the sources you trust (your handbook, a policy, named websites).

After that, this is enough:

```
Make an explainer of our returns process for new staff, from the handbook in this project.
```

## What you can say

| You say | It does |
| --- | --- |
| "Make an explainer of our onboarding steps" | Chooses one journey, writes the stops with a quoted fact behind every number, and builds the page |
| "Check the facts on it" | Lists every figure with its quote and source, every open item, and every calculation redone; changes nothing |
| "Check the sources" | Where your assistant can open web pages: opens each source of a "Not yet checked" figure, copies the sentence that gives it, and lists where the page gives another figure, with its words and the day; changes nothing. Not yet run in a Level 2 test |
| "Change step 4 to 15 minutes" | Changes that stop, its fact and any quiz question about it, reruns the check, and says what changed |
| "Add a quiz" | Adds Check yourself questions from the stops' own facts, with the quote shown after each answer |
| "Make step 3 come alive" | Gives the stop a moment (lines that draw, parts in order, a level that fills, a figure that counts) and redraws its picture; no fact changes |
| "Add what to say at each step" | Adds a line staff can use where they act, labelled once ("Say it at the counter") |
| "Make it match our brand" | Applies your saved colour and name, and nothing else |
| "Give me the journey file" | Returns the stops as one JSON file, for an engineer's checker and builder |
| "What would make this better?" | Names the three weakest stops (unchecked figures, long narration, a picture that does not read) and offers to fix them |

## Where it is tested

| Platform | Written for | Tested |
| --- | --- | --- |
| Claude | Yes | simulated: AI sessions ran all eight scripts outside a live Project |
| ChatGPT | Yes | not tested |
| Gemini | Yes | not tested |
| Grok | Yes | not tested; if it cannot show a page, it returns an HTML file |
| GrokBot | Yes | not tested; if it cannot show a page, it returns an HTML file |
| Muse | Yes | not tested; if it cannot show a page, it returns an HTML file |

The test scripts a person runs on each: [`level-2-tests.md`](../quality-results/level-2-tests.md).

## Pick your job

| You want | Go to |
| --- | --- |
| New staff to learn a process | [A process for new staff](#a-process-for-new-staff) |
| A lesson on a big idea, with real figures | [A lesson with real figures](#a-lesson-with-real-figures) |
| Staff to remember it | [A quiz from the facts](#a-quiz-from-the-facts) |
| To keep an explainer current | [Change one stop](#change-one-stop) |
| A video to share or post | [A video to share](#a-video-to-share) |

## A process for new staff

Put the handbook or the steps in the project's files, then:

```
Make an explainer of how a customer's order moves through our shop, for new staff, from the handbook. Twelve stops.
```

Every figure is quoted from your handbook. The worked example is
[a bike's day at an invented shop](../base/examples/harbour-lane-bikes/explainer.html), built from
[its handbook](../base/examples/harbour-lane-bikes/handbook.md).

## A lesson with real figures

```
Make an explainer of how a coffee bean becomes a cup, for new café staff. Open a source for each figure and quote it.
```

Figures the assistant could not open a source for are shown as "Not yet checked". Check them before
the lesson.

## A quiz from the facts

```
Add a quiz so new staff remember it. Five questions, one on the price and one on the test ride.
```

Each right answer comes from its stop's facts, and the quote shows after each answer. Take it once
yourself: a wrong answer should be clearly wrong, not a weaker version of the right one.

## Change one stop

```
Change the check-in stop to 15 minutes; the handbook now says "Check-in takes 15 minutes."
```

Only that stop and any quiz question about it change, and the check runs again. Until the
handbook in the project is updated, the new wording is quoted as what you said, with the day.

## A video to share

```
Make a video of it, with captions, for the staff group chat.
```

An assistant that can run code with a browser films the page itself, with captions in the picture,
chapters and a credits card naming every source, and checks the film against eight rules. Most chat
assistants cannot; they tell you how to screen-record the page instead, and a screen recording is not
checked. [The worked example's film](../base/examples/harbour-lane-bikes/film/harbour-lane-bikes.mp4),
2 minutes 14 seconds, made by the engineer pipeline on 30 December 2026. Watch it before you share it:
no person has yet.

---

**Cinematic Explainer guides:** [Level 1, instant](1-instant.md) · Level 2, business · [Level 3, engineers](3-engineers.md) ·
[Back to the README](../README.md)
