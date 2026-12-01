# AI Films: A film studio in your assistant

> Training explainers, product walkthroughs and story pitches, asked for in plain words.

- **For:** business users and their assistants: ChatGPT, Claude, Gemini, Grok, GrokBot, Muse.
- **You need:** an assistant that keeps instructions, and the facts or notes each film should use.
- **Tested in:** not yet run on any platform. The test scripts are written and waiting for a person.

## Set it up once

1. Paste [`ASSISTANT.md`](../base/ASSISTANT.md) into a Claude or ChatGPT Project, a Gemini Gem, Grok, or a personal assistant's standing instructions, and add the skill, [`SKILL.md`](../skills/ai-films/SKILL.md), as a file or knowledge if it takes files.
2. The first time you ask for a film, it asks for your brand (two or three colours, a typeface, the name to show), your usual audience, the voice and the usual length. Answer once.

After that, this is enough:

```
Make a two-minute explainer on our returns process for new staff.
```

## What you can say

| You say | It does |
| --- | --- |
| "Make a two-minute explainer on our returns process for new staff" | An explainer that walks the process step by step from your facts, with a fact list |
| "Tell this as a story for the team meeting" | A story film on the eight-scene short form of the beats, with invented characters |
| "Turn this pitch into a short film" | A story that teaches: the customer is the hero and the product is the insight |
| "Make scene 4 shorter" | Changes only that scene, keeps the rest, and lists the change |
| "Use our brand" | Applies your saved colours, typeface, name and voice |
| "What do I need to check?" | Lists every figure and claim with its source, or marked to check |

## Where it is tested

| Platform | Written for | Tested |
| --- | --- | --- |
| Claude | Yes, as a Project | not tested |
| ChatGPT | Yes, as a Project or custom GPT | not tested |
| Gemini | Yes, as a Gem | not tested |
| Grok | Yes | not tested |
| GrokBot | Yes | not tested |
| Muse | Yes | not tested |

The test scripts are in [`level-2-tests.md`](../quality-results/level-2-tests.md). Run them and record what you see.

## Pick your job

| You want | Go to |
| --- | --- |
| New staff to understand a process | [A training explainer](#a-training-explainer) |
| A team to remember a lesson | [A story for a meeting](#a-story-for-a-meeting) |
| Customers to see why your product matters | [A pitch told as a story](#a-pitch-told-as-a-story) |
| A change to a film you already have | [Update one scene](#update-one-scene) |

## A training explainer

Paste your notes under the request. The film walks the process in order, one step per scene, with a
comparison the viewer knows at each step. Your facts are used as given.

```
Make a two-minute explainer on our returns process for new staff.
Here are our notes:
[paste the steps, the time limits and who does what]
```

## A story for a meeting

A short story makes a lesson stick. The characters are invented, and the film says it is fiction.

```
Tell this as a story for the team meeting: a new manager who
tries to fix every problem alone, and learns to trust the team.
```

## A pitch told as a story

The customer is the hero, their problem is the catalyst, and your product is the insight that
changes things. Every claim about the product goes in the fact list.

```
Turn this pitch into a short film for customers:
[paste the pitch, with the facts you can stand behind]
```

## Update one scene

```
Make scene 4 shorter, and add a scene after it about the warranty.
```

It returns the whole film with only those changes, and lists them.

---

**AI Films guides:** [Level 1, instant](1-instant.md) · Level 2, business · [Level 3, engineers](3-engineers.md) ·
[The story guide](story.md) · [Back to the README](../README.md)
