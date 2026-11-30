# Social media rubric trial, 30 November 2026

The [social media post rubric](../../base/template/social-media-post.md) run on one invented post,
in two rounds, by fresh sessions that had only [the skill](../../base/SKILL.md) and the input. One
reviewer ran on the same model that wrote the post and the rubric; the other ran on a different
model. Both were Claude models. Every business, price, date and link is invented; `.example` links
go nowhere.

| File | What it is |
| --- | --- |
| [`round-1-input.md`](round-1-input.md) | The whole message each reviewer got in round 1: the rubric with a pass mark of 75, the voice notes, the confirmed facts, the platform and the first post |
| [`round-1-post.md`](round-1-post.md) | The first post on its own, for checking quotes |
| [`round-1-review-same-model.md`](round-1-review-same-model.md), [`round-1-review-other-model.md`](round-1-review-other-model.md) | The two round 1 reviews, unedited |
| [`round-2-post.md`](round-2-post.md) | The revised post. The builder wrote it from the round 1 changes, using only the confirmed facts |
| [`round-2-review-same-model.md`](round-2-review-same-model.md), [`round-2-review-other-model.md`](round-2-review-other-model.md) | The two round 2 reviews, unedited. Each reviewer got the round 1 input with the revised post in place of the first, plus its own round 1 review, and was asked to compare |
| [`check_quotes.py`](check_quotes.py) | The quote check from the idea file |

## Results

| | Same model as the writer | Different model |
| --- | --- | --- |
| Round 1 | 30/100. Failed "no invented facts" and, on its reading of "plus lots more", "no promise" | 19/100. Failed "no invented facts"; passed "no promise", flagging the same words |
| Round 2 | 92/100. Does not pass: failed "no invented facts" on the word "hands-on" | 89/100. Passes; flagged "hands-on" and read it as describing the format |

Both reviewers named the same invented claims in round 1 ("the best plant shop in town", "the
number one killer of houseplants") and the same unconfirmed word in round 2. Each round, they split
on one gate and both said the gate turned on how a word was read. Round 1 totals were 11 points
apart; round 2 totals were 3 points apart.

## Quote check

```bash
python3 check_quotes.py round-1-post.md round-1-review-other-model.md round-1-input.md
```

Every quote in the four evidence columns was found word for word in the post. Across the whole
reviews, the checker flagged the reviewers' own paraphrases in quotation marks, a shortened gate
name, and three quotes whose first letter was capitalised ("Lots more", "At the shop", "A
hands-on workshop").

## Limits

One invented post. The rubric, both posts and the revision were written by the same AI, and both
reviewers were Claude models. No person has scored these posts, so nothing here measures accuracy.
Two pairs of scores are not a consistency study.
