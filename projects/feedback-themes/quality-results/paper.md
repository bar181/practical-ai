# Feedback themes: what people are saying, counted, with anything urgent first

> Paste a pile of reviews, survey answers or tickets into any chatbot and get every comment sorted
> into counted themes, in the customers' own words, with the one comment that cannot wait at the top.

![The three ways to use Feedback themes: Level 1, instant experience, paste comments and get themes counted, urgent first; Level 2, assistant capability, the same themes each week with what rose and replies drafted; Level 3, engineering toolkit, counts and quotes checked by a script](../_build/img/gist-visual.svg)

## North Star

Every comment a person pastes is counted once under one theme, every quote is word for word from the
comment it names, and no comment that needs action today is left out of the first screen.

## Three ways to use it

- **Level 1, instant experience:** one message in any chat, with the comments pasted under it, and no
  setup. The reply opens with a bold headline (how many comments, how many need action today, the
  biggest theme, and how thin its lead is), then an Act today table, then each theme with a bar, its count, its
  share and a short quote with its comment number, and a tally that adds up to the total.
- **Level 2, assistant capability:** standing instructions for a Claude or ChatGPT Project, a Gemini
  Gem, Grok, or a personal assistant such as GrokBot or Muse. The person keeps one short theme list
  that also carries last week's counts and urgent comments, so a new chat can compare the two weeks and ask what was put right. Plain requests cover the weekly digest, a comparison,
  "anything urgent?", one topic, and replies drafted but never sent.
- **Level 3, engineering toolkit:** a skill in the Agent Skills layout, a versioned JSON format with a
  schema and a sample, and Python scripts using only the standard library. They number comments, check a
  digest or a chat reply, render the digest and compare two periods.

## Value for business people

Reading feedback is a job many people repeat every week: an owner with reviews, a teacher after a
course, a support lead with tickets, a product team with issues. Reading forty comments and sorting
them by hand is slow work. A plain request to a chatbot ("summarise these reviews") is fast,
but its counts are not shown, its quotes may be tidied into words nobody wrote, and a single serious
comment can sink into a paragraph about parking.

Feedback themes fixes the shape of the answer. The comments are numbered, so every claim points to
one. Counts are of comments, not mentions, and the tally is printed so the reader can check it. The
Act today list comes first: a person or an animal hurt, an allergy, legal action, money taken
wrongly, private data exposed, harassment, someone at risk, or a customer about to leave.
One such comment outranks forty about anything else.

What it does not do is shorten a short pile. With 40 comments or fewer the reply is longer than the comments, so
the gain there is what it finds: the count, the order, and the one line nobody should miss.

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
Level 1 or Level 2 reply can be checked after the fact. Given last week's saved list, it also checks this week's list
and the comparison table.

Breaking it taught more than using it. At first a quote the checker could not read was skipped in silence. In the
themes table that is now an error; elsewhere quotes in other marks still pass.

It composes with the other tools in the repository: a digest can feed a weekly status update, be
scored by the rubric reviewer, or have a recurring theme logged in the learnings database.

## How it works

The files: `base/INSTANT.md` (Level 1, one job), `base/ASSISTANT.md` (Level 2, short enough for an
instructions box), `skills/feedback-themes/SKILL.md` (the full procedure), `templates/my-themes.md`
(the saved theme list), and the references and scripts beside the skill.

The steps: number the comments in the order given; read them all before naming a theme; name 4 to
8 themes in the customers' words; code each comment to one main theme or "Other"; lift out what
needs action today; quote word for word; check that the last comment's number is the total and that
the tally adds up; then deliver in a fixed order.

The one mistake it is designed to catch is the rare urgent comment buried under the frequent ones.
Its second job is to make the count and the quotes checkable.

## Evidence

All of this was done by AI sessions between 1 and 17 December 2026, on invented inputs. No person has tried
any level yet.

**Level 1.** Fresh sessions, each given only the README's message and the text of `INSTANT.md`, wrote 33
replies on six inputs. `check_reply.py` passed 32; the other left out the last of 80 comments, and the
rerun read them all. Three inputs (library, help desk and tenant comments) were written by sessions that had not
seen the tool. Each hid three dangers in cheerful words, such as a boiler flame turned "a pretty orange colour"
in a flat where the dog gets sleepy by teatime. Every run on them found all three.

**The sorting moves.** Five runs on the same 38 comments gave the same three dangers, and two different answers for the
biggest theme. The headline now says when another theme is level or close behind. On the shipped text a reviewer found one
misfit in 100 placings, and that one comment decided a headline.

**Level 2.** Simulated outside any platform: three weeks in a row, each a new session with only the standing
instructions, the skill and the theme list the week before had handed over. Both comparisons matched
`compare_digests.py` on every count, label and urgent total, and week 3 asked whether week 2's urgent comments were put
right. It did not link a second bad trim to the first.

**Level 3.** The scripts have 86 unit tests. Two engineer agents and two reviewers attacked the checker on 16 and 17 December,
and each got most of its wrong inputs through in silence: 37 of 52, 38 of 50, 26 of 40, then 36 of 37 aimed at gaps the
attacker had read in the code. Twelve plain slips, such as a miscount or a tidied quote,
all failed. Most of what the first three found is fixed. Most of the last 36 are not.

**Quality.** Four reviewer sessions that did not build it scored the level rubric: 79, 84, 84 and 73 overall. The fourth
was stricter, and gave 74 after its findings were fixed: immediate value 75 (target 95), zero configuration 82 (100),
business value 69 (90), assistant usability 55 (90), engineering utility 74 (90), integration flexibility 66 (90),
differentiation 84 (95), consistency 88 (95). No target is met. It judged that more AI-only rounds are not worth doing.

**Limits of this evidence.** AI sessions, not people. Invented inputs, not real feedback. No chat app
fetched the Level 1 link, which only works after merge. No assistant platform ran Level 2, and the builder
saved the list each week in a person's place.

## Limits and later steps

It does not reply to anyone, decide what to change, or know customers beyond what is pasted. The urgent
list is a prompt for a person to look, not a safety or legal judgement, and no script can tell that a
quiet danger was left out of it. Theming is the model's reading: the checker proves the arithmetic and the
numbered quotes, not that a comment sits under the best theme.

Next: send the exact prompt in Claude, ChatGPT and Gemini once the link is live; run the Level 2 test
scripts in a real Project, with a person saving the list each week; and have a person use it on real
feedback and say whether they kept the reply.

## Try it

https://github.com/bar181/practical-ai/tree/main/projects/feedback-themes

Gist: not yet published.
