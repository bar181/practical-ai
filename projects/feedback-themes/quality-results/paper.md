# Feedback themes: what people are saying, counted, with anything urgent first

> Paste a pile of reviews, survey answers or tickets into any chatbot and get every comment sorted
> into counted themes, in the customers' own words, with the one comment that cannot wait at the top.

![The three ways to use Feedback themes: Level 1, instant experience, paste comments and get themes counted, urgent first; Level 2, assistant capability, the same themes each week with what rose and replies drafted; Level 3, engineering toolkit, every quote and count proved by a checker](../_build/img/gist-visual.svg)

## North Star

Every comment a person pastes is counted once under one theme, every quote is word for word from the
comment it names, and no comment that needs action today is left out of the first screen.

## Three ways to use it

- **Level 1, instant experience:** one message in any chat, with the comments pasted under it, and no
  setup. The reply opens with a bold headline (how many comments, how many need action today, the
  biggest theme), then an Act today table, then each theme with a bar, its count, its share and two
  short quotes with comment numbers, and a tally that adds up to the total.
- **Level 2, assistant capability:** standing instructions for a Claude or ChatGPT Project, a Gemini
  Gem, Grok, or a personal assistant such as GrokBot or Muse. The person keeps a theme list, so this
  week's counts can be set beside last week's. Plain requests cover the weekly digest, a comparison,
  "anything urgent?", one topic, and replies drafted but never sent.
- **Level 3, engineering toolkit:** a skill in the Agent Skills layout, a versioned JSON format with a
  schema and a sample, and six Python scripts using only the standard library. They number comments,
  check a digest, check a chat reply, render the digest, compare two periods, and test themselves.

## Value for business people

Reading feedback is a job many people repeat every week: an owner with reviews, a teacher after a
course, a support lead with tickets, a product team with issues. Reading forty comments and sorting
them by hand takes an afternoon. A plain request to a chatbot ("summarise these reviews") is fast,
but its counts are not shown, its quotes may be tidied into words nobody wrote, and a single serious
comment can sink into a paragraph about parking.

Feedback themes fixes the shape of the answer. The comments are numbered, so every claim points to
one. Counts are of comments, not mentions, and the tally is printed so the reader can check it. The
Act today list comes first: a person or an animal hurt, an allergy, legal action, money taken
wrongly, private data exposed, harassment, someone at risk, or a customer saying they are leaving.
One such comment outranks forty about anything else.

What the person still checks: every comment in Act today, read in full before acting; any quote
before it is used in public; and whether the themes make sense for their business. The tool never
sends, posts or replies to anyone.

## Value for agentic engineers

The interesting failure in this job is not bad theming. It is a fluent digest that is quietly wrong:
a count rounded to look tidy, two comments merged, a quote improved, the last comment in a long paste
dropped. These are hard to see by reading, and easy to check by program once the output has a fixed
shape.

So the tool treats the model's reply as a claim to verify. The digest has a format,
`feedback-themes/1`, with comments, themes, coding, quotes, urgent entries and a headline.
`check_digest.py` exits 1 when a quote is not word for word in the comment it names, when a comment
is coded twice or not at all, when a count, share or headline does not match the coding, or when a
key is repeated inside the JSON. Warnings ask a person to look: a comment with words that often need
action today but missing from the urgent list, too much "Other", a duplicate comment, a theme with
one comment. `--strict` turns warnings into failures for a pipeline. `check_reply.py` reads a chat
reply in Markdown back into the format, so any Level 1 or Level 2 reply can be proved after the fact.

It composes with the other tools in the repository: a digest can feed a weekly status update, be
scored by the rubric reviewer, or have a recurring theme logged in the learnings database.

## How it works

The files: `base/INSTANT.md` (Level 1, one job), `base/ASSISTANT.md` (Level 2, short enough for an
instructions box), `skills/feedback-themes/SKILL.md` (the full procedure), `templates/my-themes.md`
(the saved theme list), and the references and scripts beside the skill.

The steps: number the comments in the order given; read them all before naming a theme; name 4 to
10 themes in the customers' words; code each comment to one main theme or "Other"; lift out what
needs action today; quote word for word; check that the last comment's number is the total and that
the tally adds up; then deliver in a fixed order.

The one mistake it is designed to catch is the rare urgent comment buried under the frequent ones.
Its second job is to make the count and the quotes checkable, so the digest can be trusted.

## Evidence

All of this was done by AI sessions on 1 December 2026, on invented inputs. No person has tried any
level yet.

**Structure.** `check_project.py` and `check_skills.py` pass, and the repository's link checker
finds no broken links.

**Function, Level 1.** Fresh sessions, each given only the README's message and the text of
`INSTANT.md`, wrote 14 replies on three inputs: 26 plant shop reviews, 24 class survey answers and
80 app reviews. `check_reply.py` passed 13 of 14. The first 80-review reply read 79 comments and left
out the last; the checker caught it, the instructions gained one check, and the rerun read all 80.
Every run found every buried urgent comment, including a cat at the emergency vet, harassment in a
class, another person's account shown after an update, and a charge after cancelling.

**Function, Level 2.** Simulated four times outside any platform, the last two with the standing
instructions alone. Every weekly digest passed `check_reply.py`, and in the final round the
week-on-week labels matched `compare_digests.py` on every theme.

**Function, Level 3.** A coding agent new to the project followed the engineer guide on 20 invented
issues. Its digest passed the checker on the first run and met the output contract. It then broke
the checker 12 ways and 7 got through. After the fixes, 9 fail as errors, 2 as warnings under
`--strict`, and 1 remains a documented limit: a quote cut with "..." so that it means something
else. The scripts have 45 unit tests.

**Quality.** Two reviewer sessions that did not build it scored the level rubric. The overall score
rose from 79 to 84. By criterion in the second review: immediate value 86 (target 95), zero
configuration 86 (100), business value 82 (90), assistant usability 68 (90), engineering utility 87
(90), integration flexibility 83 (90), differentiation 90 (95), consistency 88 (95).

**Limits of this evidence.** AI sessions, not people. Invented inputs, not real feedback. No chat app
fetched the Level 1 link, which only works after merge. No assistant platform ran Level 2. The
second reviewer's fixes were checked by final runs, not by a third review.

## Limits and later steps

It does not reply to anyone, decide what to change, or know customers beyond what is pasted. The
urgent list is a prompt for a person to look, not a safety or legal judgement. Theming is the
model's reading: the checker proves the words and the arithmetic, not that a comment sits under the
best theme.

Next: send the exact prompt in Claude, ChatGPT and Gemini once the link is live; run the Level 2
test scripts in a real Project and a Gem, including a new chat a week later that must find the saved
themes on its own; try more than 80 comments; and have a person use it on real feedback.

## Try it

https://github.com/bar181/practical-ai/tree/main/projects/feedback-themes

Gist: not yet published.
