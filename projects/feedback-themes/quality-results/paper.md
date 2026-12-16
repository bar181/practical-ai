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
  Gem, Grok, or a personal assistant such as GrokBot or Muse. The person keeps one short theme list
  that also carries last week's counts, so a new chat can compare the two weeks. Plain requests cover the weekly digest, a comparison,
  "anything urgent?", one topic, and replies drafted but never sent.
- **Level 3, engineering toolkit:** a skill in the Agent Skills layout, a versioned JSON format with a
  schema and a sample, and Python scripts using only the standard library. They number comments, check a
  digest, check a chat reply, render the digest, compare two periods, and test themselves.

## Value for business people

Reading feedback is a job many people repeat every week: an owner with reviews, a teacher after a
course, a support lead with tickets, a product team with issues. Reading forty comments and sorting
them by hand takes an afternoon. A plain request to a chatbot ("summarise these reviews") is fast,
but its counts are not shown, its quotes may be tidied into words nobody wrote, and a single serious
comment can sink into a paragraph about parking.

Feedback themes fixes the shape of the answer. The comments are numbered, so every claim points to
one. Counts are of comments, not mentions, and the tally is printed so the reader can check it. The
Act today list comes first: a person or an animal hurt, an allergy, legal action, money taken
wrongly, private data exposed, harassment, someone at risk, or a customer about to leave.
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
`feedback-themes/1`. `check_digest.py` exits 1 when a numbered quote is not word for word in its comment,
when a comment is coded twice, not at all, dropped or reworded since it was collected, or when a count or
headline does not match the coding. Warnings ask a person to look, and `--strict` stops on them until
someone records that they did. `check_reply.py` reads a chat reply in Markdown back into the format, so a
Level 1 or Level 2 reply can be checked after the fact.

Breaking it taught more than using it. In the first version a quote the checker could not read was
skipped in silence, so an invented one passed if it was in single marks. The rule now: what cannot be read
where a quote belongs is an error, never a pass.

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

All of this was done by AI sessions on 1 and 16 December 2026, on invented inputs. No person has tried
any level yet.

**Level 1.** Fresh sessions, each given only the README's message and the text of `INSTANT.md`, wrote 26
replies on five inputs. `check_reply.py` passed 25; the other left out the last of 80 comments, and the
rerun read them all. Two inputs, 34 library and 45 help desk comments, were written by a session that had
not seen the tool. Each hid three dangers in cheerful words, such as a thank-you for a new laptop that now
bulges and runs hot. All ten runs on them found all three. On the shipped text a reviewer found no comment
under a theme that did not fit it, in 169 placings.

**The sorting moves.** Three runs on the same 45 comments gave the same urgent list and three different
biggest themes (9, 7 and 8 comments). Each reply now says that themes one or two apart are level.

**Level 2.** Simulated outside any platform: three weeks in a row, each a new session with only the standing
instructions and the theme list the week before had handed over. On the shipped text every digest
passed, and both comparisons matched `compare_digests.py` on every count, label and urgent total. An
earlier text failed once, with an extra row for an urgent comment.

**Level 3.** The scripts have 70 unit tests. Two sessions then attacked them. Of one agent's 52 wrong
digests and replies, 37 passed in silence before the fixes and 9 after. Of a reviewer's 50, 38 passed
before and 11 after. The reviewer then tried 21 new ones, and 17 passed; the worst of those are fixed since,
with no fresh attack. A checker improves by being attacked, and this one is not finished.

**Quality.** Three reviewer sessions that did not build it scored the level rubric: 79, 84 and 84 overall.
The third looked again after its findings were fixed and gave 86: immediate value 89 (target 95), zero
configuration 86 (100), business value 86 (90), assistant usability 73 (90), engineering utility 87 (90),
integration flexibility 86 (90), differentiation 91 (95), consistency 89 (95). No target is met.

**Limits of this evidence.** AI sessions, not people. Invented inputs, not real feedback. No chat app
fetched the Level 1 link, which only works after merge. No assistant platform ran Level 2, and the builder
saved the list each week in a person's place.

## Limits and later steps

It does not reply to anyone, decide what to change, or know customers beyond what is pasted. The urgent
list is a prompt for a person to look, not a safety or legal judgement, and no script can tell that a
quiet danger was left out of it. Theming is the model's reading: the checker proves the arithmetic and the
numbered quotes, not that a comment sits under the best theme.

Next: send the exact prompt in Claude, ChatGPT and Gemini once the link is live; run the Level 2 test
scripts in a real Project, with a person saving the list each week; have a new session attack the
checker; and have a person use it on real feedback.

## Try it

https://github.com/bar181/practical-ai/tree/main/projects/feedback-themes

Gist: not yet published.
