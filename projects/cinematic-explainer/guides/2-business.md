# Cinematic Explainer: Explainers your assistant keeps

> Onboarding, training and product walkthroughs, made once and updated one stop at a time.

- **For:** business users, trainers and teachers, and their assistants.
- **You need:** an assistant that keeps instructions and can show a web page: a Claude Project, a ChatGPT Project, a Gemini Gem. Your own material, or sources you trust.
- **Tested in:** simulated in a fresh AI session on 23 December 2026: all six test scripts, in one conversation rather than six new chats, so memory across chats (T4) is not yet shown. Not yet run on any live platform, or by a person.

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
| "Change step 4 to 15 minutes" | Changes that stop and its fact only, reruns the check, and says what changed |
| "Make it match our brand" | Applies your saved colour and name, and nothing else |
| "Give me the journey file" | Returns the stops as one JSON file, for an engineer's checker and builder |
| "What would make this better?" | Names the three weakest stops (unchecked figures, long narration, a picture that does not read) and offers to fix them |

## Where it is tested

| Platform | Written for | Tested |
| --- | --- | --- |
| Claude | Yes | simulated: an AI session ran all six scripts outside a live Project |
| ChatGPT | Yes | not tested |
| Gemini | Yes | not tested |
| Grok | Yes | not tested |
| GrokBot | Yes | not tested |
| Muse | Yes | not tested |

The test scripts a person runs on each: [`level-2-tests.md`](../quality-results/level-2-tests.md).

## Pick your job

| You want | Go to |
| --- | --- |
| New staff to learn a process | [A process for new staff](#a-process-for-new-staff) |
| A lesson on a big idea, with real figures | [A lesson with real figures](#a-lesson-with-real-figures) |
| To keep an explainer current | [Change one stop](#change-one-stop) |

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

## Change one stop

```
Change the check-in stop to 15 minutes; the handbook now says "Check-in takes 15 minutes."
```

Only that stop changes, and the check runs again.

---

**Cinematic Explainer guides:** [Level 1, instant](1-instant.md) · Level 2, business · [Level 3, engineers](3-engineers.md) ·
[Back to the README](../README.md)
