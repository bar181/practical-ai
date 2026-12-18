# Feedback themes: Weekly feedback assistant

> The same themes every week, so you see what is rising, and replies drafted for you to send.

- **For:** business users and their assistants: ChatGPT, Claude, Gemini, Grok, GrokBot, Muse.
- **You need:** an assistant that keeps instructions (a Project, a Gem or a personal assistant), and
  each week's comments: reviews, survey answers, tickets or form replies.
- **Tested in:** simulated by AI sessions only. No platform has run the test scripts yet; see
  [Where it is tested](#where-it-is-tested).

## Set it up once

1. Paste [`ASSISTANT.md`](../base/ASSISTANT.md) into a Claude or ChatGPT Project, a Gemini Gem, Grok,
   or a personal assistant's standing instructions, and add the skill,
   [`SKILL.md`](../skills/feedback-themes/SKILL.md), as a file or knowledge if it takes files.
2. Save your theme list. Fill in [`templates/my-themes.md`](../templates/my-themes.md), or run your
   first digest and say "keep these themes": the assistant writes the block for you. Add it to the
   Project's files or instructions. If your assistant cannot keep files, paste it with each week's
   comments.
3. After each digest the assistant gives you the list again, with this week's counts on its last line.
   Put it over the old one. That one block is all next week's chat needs to compare the two weeks: no
   old digest to find, no old chat to reopen.

Where each part goes. These are the places each product offers for standing instructions and
files; none has been tested with this tool yet.

| Platform | `ASSISTANT.md` goes in | The skill and your theme list go in |
| --- | --- | --- |
| Claude | A Project's instructions | The Project's knowledge |
| ChatGPT | A Project's instructions | The Project's files |
| Gemini | A Gem's instructions | The Gem's knowledge, if your plan offers it; otherwise paste the theme list each week |
| Grok | Its custom instructions | Paste the theme list with each week's comments |
| GrokBot, Muse | Its standing instructions | Ask it to remember the theme list; if it cannot, paste it each week |

Without the skill attached, `ASSISTANT.md` still holds the digest's shape; the skill adds the
comparison, topic and reply rules in full.

After that, this is enough:

```
Here are this week's reviews:
[paste them]
```

## What you can say

| You say | It does |
| --- | --- |
| "Here are this week's reviews" | The digest, against your saved themes |
| "How does this compare with last week?" | Each theme's share then and now, labelled new, rising, falling, gone or steady |
| "Anything urgent?" | Only the Act today list, or "None found" with what it looked for |
| "What are people saying about delivery?" | That topic's count and every quote about it, with comment numbers |
| "Draft replies to the unhappy ones" | One short draft per comment, marked "Draft: not sent" |
| "Keep these themes" | Your theme list as a block to save, with any change made |

## Where it is tested

| Platform | Written for | Tested |
| --- | --- | --- |
| Claude | Yes | not tested |
| ChatGPT | Yes | not tested |
| Gemini | Yes | not tested |
| Grok | Yes | not tested |
| GrokBot | Yes | not tested |
| Muse | Yes | not tested |

An AI session followed the same instructions outside any platform (simulated); the
[evidence page](../quality-results/README.md) has what it showed. To test a platform, run the
[test scripts](../quality-results/level-2-tests.md) there and record what you saw.

## Pick your job

| You want | Go to |
| --- | --- |
| This week's feedback, sorted | [The weekly digest](#the-weekly-digest) |
| To know what changed | [Compare with last week](#compare-with-last-week) |
| To answer the unhappy ones | [Draft replies](#draft-replies) |
| One question about one topic | [Ask about a topic](#ask-about-a-topic) |
| To change your themes | [Keep or change your themes](#keep-or-change-your-themes) |

## The weekly digest

```
Here are this week's reviews from Google and the comment cards:
[paste them]
```

The headline, Act today, every theme against your saved list with a bar, count and quotes, and the
tally, then your theme list brought up to date. A new theme appears only when two or more comments fit
none of yours, marked "new". A worked
example, made from the same instructions: [26 invented plant shop reviews](../base/examples/plant-shop-reviews.md).

## Compare with last week

```
How does this compare with last week?
```

Ask it in any chat that has your theme list: last week's counts are on the list's last line. It
knows last week's counts, not last week's comments. It sets each theme's share beside last week's,
because the number of comments changes: a theme is rising or falling when its share moves by 5 points and by two comments' worth or more, so one
comment never makes it rise or fall. "New" and "gone" need only a theme that had no comments in one of the two weeks. The list's "Watching" line keeps the small signs that fit none of your themes, such as one haircut shorter than asked, for three weeks, so a second one is linked to the first. Level 3's
`compare_digests.py` does the same arithmetic exactly, for a team that keeps the JSON.

## Draft replies

```
Draft replies to C4, C7 and C12. Sign off as "Maya at the shop".
```

One short reply per comment: it owns the problem, offers one concrete next step and promises nothing
you have not approved (no refund, no compensation). Each is marked "Draft: not sent". You send them.
For replies in your own voice, use [Write in my voice](../../write-in-my-voice/) on the drafts.

## Ask about a topic

```
What are people saying about the packaging?
```

That topic only: how many comments mention it, as main theme or second theme, and every quote about
it with its comment number.

## Keep or change your themes

```
Keep these themes, but merge "late" and "no tracking" into one.
```

The whole theme list again, changed, as a block to save. Keep the names steady: renaming a theme
every week makes the comparison meaningless.

---

**Feedback themes guides:** [Level 1, instant](1-instant.md) · Level 2, business · [Level 3, engineers](3-engineers.md) ·
[Back to the README](../README.md)
