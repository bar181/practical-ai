# Friction notes: enhance an existing artifact (30 November 2026)

Written out of role, after playing a fresh chatbot session that had only `base/AI-INSTRUCTIONS.md`
(read as if fetched from the raw GitHub link) and the artifact `before.html`.

## The biggest problem: the embedded photo

- The photo's data URI is about 100,000 tokens. A chatbot cannot retype it when it "returns the whole new
  file" (step 5 of "Enhance something already made"). Only an in-place artifact update with targeted
  edits keeps the picture. Here I copied the file and edited around the image line. That was a file
  copy, not running the page. In a chat with no edit-in-place, a model would likely cut the image
  short or drop it. The guide could add one line: "Never retype an embedded image. Edit around it, or
  ask the person to attach it again."

## Where rules clash

- **Do not reword versus rules that need words.** Enhance mode says "Same words... Do not reword". The
  build rules and the recipe still ask for things that need new words:
  - a full-sentence chart heading ("Revenue by month" is a topic heading);
  - "Unit and source underneath" each chart;
  - the one-page report's "weak row marked" (meaning never by colour alone, so it needs a word);
  - the analyst's "Avoid: topic headings";
  - step 1's "decision... named in the answer at the top".

  The guide does not say which side wins in enhance mode. I kept the words, skipped these items and
  listed the missing source under Missing.
- **"Source: your notes" does not fit this page.** Its reader is the business partner, so "your" would
  point at the wrong person, and the guide gives no other form of words. I left the source line out.
- **Photo-led page or report?** The kind table says "A page led by pictures or photo effects: No recipe
  and no voice". Enhance step 3 says choose the voice from what the artifact already is. The person
  asked for photography effects on a report. I treated it as a one-page report in the analyst voice.
- **Analyst look versus the request.** The analyst look is "Quiet... One picture at most, at the top".
  The person asked for professional photography effects, animations and depth. I kept the motion
  restrained and tied to scrolling, and put the one photo at the top.
- **Keep the brand colours versus the token limit.** "Keep its brand colours" clashes with "Seven named
  colour tokens at most". The artifact used two greens, a pale green bar track, amber and cream, plus
  greys. It is unclear whether default-looking colours count as brand colours. I kept the main green,
  made the amber decision edge green and dropped the pale track. Both changes are listed in the reply.
- **Look order versus enhance.** Look step 4 puts "colours taken from a picture... when it is the
  page's main picture" ahead of the voice default. The garden photo is the main picture, but enhance
  says to keep the brand colours. A chatbot that only has the base64 cannot see the photo's colours
  anyway.
- **Rebuilding a working part.** The build rules require tabs made from radio buttons. Enhance says
  every working part keeps working, and the person said "preserve all functionality". The guide does
  not say whether rebuilding a working JavaScript switch as radios is allowed. I rebuilt it, because
  it now also works with scripts off, and listed the change under Check before sharing.

## Where the guide was unclear

- **Effects and moving parts.** "One or two effects, at most three moving parts" does not say what
  counts as each. I counted two effects: the photo treatment (film grade plus pan and zoom) and the
  scroll reveal with self-drawing bars. I counted three moving parts: the pan and zoom, the reveals and
  the bar draw. I did not count the tab colour transition.
- **"Slow pan and zoom".** The guide does not say whether it runs on a timer or on scroll. A looping
  timer would also need a pause control (WCAG 2.2.2), which the guide never mentions. I tied it to
  scrolling, which also fits the build rule.
- **"Sets one CSS custom property".** Per-element reveals need a value on each element, so "one"
  could mean one name or one value. I used one name, `--p`, set on each element.
- **Which request row applies.** "Enhance my existing artifact using Artifact Studio: <link>" matches
  no row of the request table exactly. It sits between "Use the artifact-studio skill" (the full note)
  and "anything in between" (the short note). I gave a short note plus the extra lines enhance mode
  asks for.
- **Contrast list.** "List the contrast ratio of each text and background pair" sits in the paragraph
  about building colours from one brand colour. It is unclear whether it applies when you keep an
  existing colour. I listed the ratios anyway.
- **Text over a photo.** A chatbot cannot measure contrast over a picture it cannot see. I used a
  strong dark gradient and said so.
- **First screen.** The guide suggests an opening screen but also says the first screen must show real
  content. It does not say which content. On a small phone the four numbers now sit just below the
  first screen. I put the month switch on the photo's edge to soften this.
- **Radio group label.** The radio group has no label. Adding a hidden "Month" label would add a word,
  and the guide does not say whether hidden accessibility text counts as rewording. I added none.

## What I had to guess

- The photo's crop at phone width ("cropped to the subject"): I cannot see the photo, so I used the
  centre.
- Location data ("saved without location data"): a chatbot cannot re-encode the image. I only checked
  that the data starts with a JFIF header and has no EXIF block there. The guide does not say what to
  do when you cannot strip location data.
- The effects index is only a GitHub link. A chatbot told not to browse cannot open it, so I chose
  from the lists in the single file.

## What I could not honour

- I could not render the page or look at it at phone width. The guide allows for this ("if you can
  render"), but every visual choice is unchecked.
- The photography effects went on the single photo the person provided. There are no other photos,
  and none were invented or fetched.

## Out of role

- The test harness showed me `projects/artifact-studio/CLAUDE.md` and `AGENTS.md` automatically,
  even though I was told to read no other file. Mid-run it also showed that `AGENTS.md` had changed
  (a new "Three ways to use it" section). I did not act on either beyond what the single-file guide
  says.
