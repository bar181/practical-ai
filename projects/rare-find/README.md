<p align="center"><img src="_build/img/app-icon.svg" width="112" alt="Rare Find app icon: a magnifying glass over a gold gem"></p>

<h1 align="center">Rare Find</h1>

<p align="center"><b>The daily trivia game where the right answer nobody else thought of wins.</b><br>
Asked to name a bird, anyone can say "Eagle". Say "Shoebill" and you take the round.</p>

<p align="center">
  <a href="https://claude.ai/artifact/HyfbDjPjofvRttRYKgMCis"><img src="_build/img/btn-play-claude.svg" height="48" alt="Play in Claude"></a>
  &nbsp;
  <a href="#play-in-chatgpt-or-any-chatbot"><img src="_build/img/btn-play-chat.svg" height="48" alt="Play in ChatGPT"></a>
  &nbsp;
  <a href="https://bar181.github.io/practical-ai/rare-find/"><img src="_build/img/btn-play-web.svg" height="48" alt="Play in any browser"></a>
</p>

<p align="center"><b>Free</b> &nbsp;·&nbsp; <b>7 prompts a day</b> &nbsp;·&nbsp; <b>125 in the bank</b><br><b>Phone or computer</b> &nbsp;·&nbsp; <b>No account</b> &nbsp;·&nbsp; <b>Now in user testing</b></p>

<p align="center">
  <img src="_build/img/store-1-today.webp" width="170" alt="Seven prompts a day: the home screen, with today's game, a practice round and the scoring labels">
  <img src="_build/img/store-2-result.webp" width="170" alt="The rare answer wins: Hoatzin for Name a bird is a Gem worth 100, with a comment from Madame Zara and the top ten">
  <img src="_build/img/store-3-scorecard.webp" width="170" alt="See where you stand: the Scorecard, with today's score on an estimated chart, the week and the streak">
  <img src="_build/img/store-4-settings.webp" width="170" alt="Play it your way: settings for the timer, prompts per game, the hosts and your name">
</p>

Rare Find is a free daily trivia game where the rarest right answer scores the most. Seven prompts a day, thirty seconds each: the most popular answer scores 25, and a rare right answer, a Gem, scores 100. Play in any browser or in your chatbot, with nothing to install and no account.

## About this game

Each day brings seven prompts: short questions such as **"Name a bird"**. You get 30 seconds to
type one answer. A popular answer scores 25. A right answer that few people think of scores up to
100. Four hosts tease each answer, never you. A new set arrives every day, and it is the same for
everyone, wherever you play: in Claude, in ChatGPT or another chatbot, or in any browser.

<p align="center">
  <img src="_build/img/how-it-plays.svg" width="680" alt="Animation: the prompt Name a bird with a timer ring, then four answers in turn with their points: Eagle, the crowd pick, 25; Flamingo, 9th most popular, 38; Cassowary, right but beyond the top ten, a Good find, 85; Shoebill, rare and right, a Gem, 100. A bar grows with the points. The rarer the right answer, the more it scores.">
</p>

## Get started

1. Press **Play in Claude**, **Play in ChatGPT** or **Play in any browser**. Nothing to install.
2. Press **Play today's game**, read the prompt and type your answer. Small spelling slips count.
3. See your points, the top ten and a host's comment. Then the next prompt.
4. After seven prompts, see your place on the chart and **challenge a friend**.

Want more? A **practice round** gives you 5, 10 or 25 more prompts, up to 100 a day.

| Your answer | Points |
| --- | --- |
| The most popular answer | 25 |
| 2nd to 10th most popular | Between 25 and 60. Lower on the list scores more |
| Right, but not in the top ten: a **Good find** | Up to 90. The less common the answer, the more it scores |
| A rare right answer: a **Gem** | 100 |
| Wrong, or out of time | 0 |

The rankings are an AI's estimate, not a survey, and the game says so. The Gems stay hidden in the
game, so you can play again. "Name a bird" is the demo on this page, so two of its Gems show here.

**Not on the list?** Press **Check again**: the AI checks the answer is real and right, and forgives
small slips ("big hero 5" for an animated film counts as Big Hero 6). A right answer that matches one
on our list gets that answer's points; any other is a Good find, scored by how rare the AI rates
it, or a Gem if it is a real rarity. Each answer is checked once. Nothing is ever approved without
the AI's yes, and the hosts keep you company while it checks. A place's own name
counts without its title, so "Helens" is Mount St. Helens. In a browser with no AI, an answer that
is not on the list scores 0.

## Play in ChatGPT, or any chatbot

The chatbot hosts the game in the chat: it reads today's prompts and answers from this repository,
scores each answer, checks the ones not on the list, and gives you a challenge message at the end.
Give it a friend's challenge code and it plays their prompts, with their score to beat.
Paste this into ChatGPT, Claude, Gemini or any chatbot that can open a link. It passed two test games
with a fresh Claude session; it has not yet been tried in ChatGPT itself:

```
Let's play Rare Find. Follow the rules at
https://raw.githubusercontent.com/bar181/practical-ai/main/projects/rare-find/base/SKILL.md
```

**Play it every day:** save [`base/SKILL.md`](base/SKILL.md) as a skill (ChatGPT and Claude both
use this format), or paste it into a project's instructions. Then just say "Let's play Rare Find".
Your chatbot cannot open links? Paste the rules and today's answer file from
[`level-2-files/chat-days/`](level-2-files/chat-days/) instead.

In Claude, [the artifact](https://claude.ai/artifact/HyfbDjPjofvRttRYKgMCis) gives you the full
game screen, with the timer, the effects and the scorecard.

## Challenge a friend

At the end of a game, add your name and press **Copy challenge**, and send the message. Your
friend plays your exact prompts and sees your score after each answer. No sign-in and no cost. The
message gives them three ways in:

- **In Claude:** a short request to paste. Claude makes the friend their own copy of the game in
  their own account, with AI answer checks on, and replies with the link to the challenge.
- **In ChatGPT or another chatbot:** a request to paste that has the chatbot host the same prompts
  in the chat, with your score to beat.
- **In any browser:** a plain link, with no AI checks.

Each way in sets the game up for your friend, so they play it rather than their chatbot answering
for them. Pasted into **Got a challenge code from a friend?**, the whole message works too.

## What's new

### Version 4.4, 18 November 2026: bigger celebrations, Good finds scored by rarity, seven prompts a day

- A Good find is no longer a flat 80. Each of the 4,607 Good finds on our lists has its own
  rarity, 1 to 9, so it scores from 10 more than the prompt's 10th place up to 90. In "Name a
  volcano", Mauna Kea scores 60 and Mount Pelee 79. The rarity is an AI's estimate, like the
  rankings.
- An answer the AI checks gets the same scale: it rates the rarity and the points follow.
- **Check again** is a small button beside your 0. It checks once, then goes away.
- One result card: the tier, the points, what counted and **Next question** sit together.
  Comments come only from the host's bubble, never repeated in the card.
- **Bigger celebrations that last longer with the points**: 1.5 seconds for the crowd pick, up to
  3 seconds for 80 or more and for a Gem, with fireworks, confetti, stars, bubbles and rings in
  different mixes so they vary. Next question works the whole time.
- **Seven prompts a day**, up from five.
- **A challenge message that works in Claude and ChatGPT**: a request to paste into Claude that
  makes the friend their own copy of the game, a request to paste into ChatGPT or another chatbot
  that hosts the same prompts in the chat, and a browser link.

### Earlier versions

**Version 4.2, 18 November 2026: celebrations**

- Every right answer gets a celebration, and it grows with the points: a few sparks for the crowd
  pick, "Nice!" and more sparks for a popular one, stars and "Deep cut!" low in the top ten, a
  firework and "Good find!" for a Good find, and a shower over the Gem reveal for 100. A strong final
  score gets its own burst.
- The top ten sits in two columns, so the result fits on a phone screen.
- The note about hidden Gems moved to settings.
- A tidier result: your answer, its points, Check again and Next, with no extra notes; the timer
  ring hides once you answer, and less empty space at the bottom.
- Fairer checks: an answer the AI accepts that is on no list scores 60 to 80 by how common it is,
  not a flat 80 (version 4.4 replaced this with the 1 to 9 rarity scale); "Helens" now counts as Mount St. Helens without a check.

**Version 4, 18 November 2026: answer moments**

<p align="center"><img src="_build/img/gem-reveal.webp" width="260" alt="Animation of the Gem reveal on a phone: the answer Sepak takraw goes in, a faceted gold gem drops onto the card with a burst of light and flying fragments, the words GEM! +100 appear, and +100 flies up into the score"></p>

- Every answer lands its own way: a popular answer lights up its row in the top ten, a Good find
  jumps in above it, and a Gem gets its own reveal.
- You can press Next straight away, even while the effects play or the AI is checking.
- No more "We allow it": an answer not on the list scores only if the AI says it is right. You
  can ask for a second opinion once, and the hosts keep talking while it checks.
- Play in ChatGPT or any chatbot: it hosts the game in the chat, from the same daily prompts.
- The five dots at the top show how each round went, and so does your challenge message, with no
  answers given away.

**Version 3, 18 November 2026**

- A new game every day, set in advance on a calendar.
- 125 prompts, up from 25.
- Practice rounds, up to 100 prompts a day, with no repeats.
- One link to challenge a friend, with nothing to sign in to.

## For your agents

Everything an AI agent needs is in this folder, written for it, not for you.

| File | What it holds |
| --- | --- |
| [AGENTS.md](AGENTS.md) | Start here: the path from a request to the result, the rules, and where every file is |
| [`base/SKILL.md`](base/SKILL.md) | The skill, in the open Agent Skills format: works pasted into a chatbot, or loaded by Claude Code, Codex or another agent |
| [`llms.txt`](../../llms.txt) | The index of every tool, for an agent that is handed one link |

## Questions

### What is Rare Find?

Rare Find is a free daily trivia game where the rarest right answer scores the most. Seven prompts a day, thirty seconds each: the most popular answer scores 25, and a rare right answer, a Gem, scores 100. Play in any browser or in your chatbot, with nothing to install and no account.

### Who is Rare Find for?

It is for anyone who wants a two-minute break with their AI, and a team that wants a little friendly competition.

### Which AI tools does it work in?

The chat version passed two test games in Claude; not yet tried in ChatGPT.

### How do I use it with Claude Code, Codex or another agent?

Point your agent at [AGENTS.md](AGENTS.md) in this folder. It says which file to load, [`base/SKILL.md`](base/SKILL.md), and where the examples and tests are. An agent handed a single link can start from [`llms.txt`](../../llms.txt), the index of every tool.

### What does it not do?

- In a browser with no AI, an answer that is not on the list scores 0.
- The rankings are an AI's estimate, not a survey.

### Does it cost anything?

No. In a browser the game uses nothing outside the page. In a chatbot, the answer check and the hosts'
fresh lines run on your own chatbot plan. The web copy runs no AI at all.

### Where do the questions come from?

Claude drafted each prompt with a ranked top ten, five Gems and 20 or more other right answers. A
script checks every one. A calendar fixes each day's seven prompts, up to 3 December 2026 so far.
After that the game picks them from the whole bank by date, so a day is never empty.

### Can the AI change my score unfairly?

Answers on the list are scored by the list alone. The AI only rules on an answer that scored 0, and
only when you ask. It may fix your spelling but not swap in a different answer. Text that reads
like an instruction is never sent to it.

### Is the chart real?

No. It is an estimate of typical play, averaging about 275 of 700, with about 1 game in 100 reaching 600, and it says so on screen. There
is no shared scoreboard. Friends compare by challenge link.

### Who are the hosts?

Professor Pedant 🎓, Mo Mainstream 🍿, Madame Zara 🔮 and Unit 7 🤖. They take turns, or you pick
one in settings, or turn them off.

## Status

**In user testing.** As of 18 November 2026, users are playing earlier versions; their results are not in yet.
125 of 125 automated checks pass at phone and desktop
width, with Claude replaced by a mock. In two blind reviews, fresh AI reviewers scored version 4
91 and 86, against 84 and 82 for version 3, and both would replay version 4. Its author has played
version 4 in the real Claude app, up to the Check again fix; nobody has played version 4.4 there yet. The chat version passed two test games, played by a
fresh AI session given the rules and the day's file; it has not been tried in ChatGPT itself. Not
yet tried: a screen reader. The 100 newest prompts were spot-checked by Claude, not read in full by
a person. [The evidence](quality-results/README.md).

## For builders

**Are you an AI agent?** Read [AGENTS.md](AGENTS.md).

| Level | What you get | Needs |
| --- | --- | --- |
| **1:** play | The daily game, practice, the hosts' written lines, the estimated chart | Any browser |
| **2:** a chatbot joins in | The AI checks answers not on the list, once each; the hosts write fresh lines | The Claude artifact, or [the skill](base/SKILL.md) in ChatGPT or any chatbot |
| **3:** on the web | A public copy, rebuilt and tested by GitHub Actions on every change | GitHub Pages |

| File | What it is |
| --- | --- |
| [`base/game.html`](base/game.html) | The whole game in one page. Generated: change `_build/` instead |
| [`base/examples/sample-pack.md`](base/examples/sample-pack.md) | Every prompt with its answers and points. It lists the hidden Gems, so it is a spoiler |
| [`base/SKILL.md`](base/SKILL.md) | The rules a chatbot follows to host the game in the chat, in the open Agent Skills format |
| [`base/try-it-prompt.txt`](base/try-it-prompt.txt) | The two-line prompt that starts it |
| [`level-2-files/chat-days/`](level-2-files/chat-days/) | One answer file per day, generated from the game. Spoilers: they list the Gems |
| [`level-2-files/game-review/`](level-2-files/game-review/) | The review skill: a 100-point rubric for fun, usability and fairness |
| [`quality-results/`](quality-results/README.md) | The evidence: review loops, automated checks and what is not tested |
| [`_build/`](_build/NORTH-STAR.md) | The source, the question bank, the calendar, and the build and test scripts |
| [How this game was made](https://bar181.github.io/practical-ai/rare-find/how-it-was-made.html) | An explainer page: the steps, the levels and the mistakes to avoid. Source: [`docs/reports/rare-find.html`](../../docs/reports/rare-find.html) |

## Made by Bradley Ross

<img src="../agentic-process/_build/img/bradley-ross-avatar.webp" width="96" alt="Cartoon avatar of Bradley Ross with a small friendly robot">

**Bradley Ross** builds and teaches practical AI. Rare Find is part of
[Practical AI](../../README.md), a side quest: not everything you do with AI has to be work.
[linkedin.com/in/bradaross](https://www.linkedin.com/in/bradaross/)
