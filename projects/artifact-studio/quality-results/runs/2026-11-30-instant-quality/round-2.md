<!-- The independent quality review of the round 2 Level 1 results, 30 November 2026. Written by a separate AI reviewer who rendered the pages; copied here unedited. -->

# Independent design review: three instant redesigns (30 November 2026)

Reviewer: an independent AI design reviewer. I judged how each page looks and feels, not whether its content was preserved. I only mention function where something was visibly broken or got in the way.

## How I looked

- Chromium through Playwright, at phone size (390 by 844) and desktop size (1440 by 900), device scale 1.
- For each page I captured the first screen at 0.25 s and 1.75 s, then scrolled in steps of 85% of the screen with a 1.4 s pause, then took a full-page capture. I did the same again with `reducedMotion: 'reduce'`.
- Controls I tried: the report's October and September tabs (including a click while the numbers were still counting up), the training page's three "Show answer" buttons and its five checkboxes, and the dashboard's crew filter and all five sort headings.
- I measured page overflow, the type sizes actually used and the native size of each image against the size it is shown at.
- Fonts: none of the pages loads Fraunces, so the display serif falls back to whatever the device has. In this container that was Liberation Serif Bold, which looks like Times. On a Mac or iPhone it would be Iowan Old Style, on Windows Palatino, and on Android Noto Serif. Inter happens to be installed here; most readers' devices will show the system sans instead. So the headings will look different on each device, and on some they will look like a default serif.
- Screenshots: `/tmp/claude-0/-home-user-practical-ai/6e453478-b96e-59b1-8150-47869d9e5914/scratchpad/l2/shots/`, `/tmp/claude-0/-home-user-practical-ai/6e453478-b96e-59b1-8150-47869d9e5914/scratchpad/l2/cmp/` (before and after side by side) and `/tmp/claude-0/-home-user-practical-ai/6e453478-b96e-59b1-8150-47869d9e5914/scratchpad/l2/ctl/` (controls).

What all three got right: there is no sideways page scroll at either size, there are no script errors, every control works with motion on and with motion reduced, and with reduced motion each page shows the same finished layout with nothing left hidden. None of the three is a quiet change. Two of them have a problem that makes the page worse at its own job.

## Summary

| Artifact | Impact | Layout | Photo | Type | Motion | Polish | Fit | Overall | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Monthly report | 80 | 68 | 62 | 64 | 72 | 66 | 70 | **69** | modest (just short of strong) |
| Training document | 68 | 76 | 66 | 72 | 74 | 64 | 68 | **70** | strong (only just) |
| Operations dashboard | 72 | 55 | 55 | 52 | 64 | 58 | 50 | **58** | modest |

None of the three reaches striking. The best moments are the report's full-bleed opening on a phone and the training page's editorial desktop layout. The dashboard got a dark theme, but it is now harder to read at a glance than the plain version it replaced.

## 1. Monthly business update (landscaping): 69, modest

**What changed.** The plain green header box and square picture became a full-bleed opening. The picture now fills the screen, with a dark gradient, grain and a slow push-in, and "October Update" is set in a large serif at the bottom. The figures sit on a dark band lit with green, in glass cards with a pill-shaped tab switch. The comparison table and bars sit on warm paper. The van decision gets its own dark band with an amber rule. On a phone you see the change within a second. It is the boldest first screen of the three.

**Defects I saw**

- Phone, first screen: the opening takes 86% of the screen, so none of the four figures is visible until you scroll. Before the change, all four were on the first screen.
- Phone, figures band: the numbers are 25.6 px, slightly smaller than the 26 px they were before, so the promised big numbers do not appear on a phone. On desktop they are 61 px and work well.
- Phone, figures band: "Quotes that became jobs" wraps to two lines, so "46%" sits about 17 px lower than "$3,661" in the same row.
- Opening crop: the focus is set to 50% 50%, but the people are in the lower right of the picture. On desktop the man and child are cut off at the bottom edge and the roof is cut at the top. On a phone the man is cut at the right edge and the children are cropped out.
- Opening image: the source is a 716 px square, shown 1,670 px wide on desktop (more than 2.3 times its size, before the push-in scale). It looks soft and you can see JPEG blocks. On a high-density screen it will look worse. The picture is also a watercolour illustration, not a photograph.
- Desktop: the title starts 40 px to the right of the tabs and cards below it, because the opening adds its own padding inside the same 64rem width.
- Desktop: the "Revenue by month" card is half empty at the bottom next to the taller table card.
- Phone: the "Decision needed: second van" heading leaves "van" alone on the second line.
- Everywhere: the display serif falls back to a Times-like face here, which looks less designed than intended.

**Would the owner be glad to share it as it is?** Yes. It looks like a designed monthly update, nothing is broken, and the partner would notice the change straight away. The cropped family and the figures hidden below the opening on a phone are the parts the owner would notice second.

**The single change that would help most.** On a phone, shorten the opening to about half the screen and move the focus point onto the people (about 65% 75%). The first screen would then show the picture, the title and the October figures together, and the crop would keep the family in.

## 2. Training document (writing a quote): 70, strong (only just)

**What changed.** A plain Arial article became an editorial page. It opens with a very large serif title with "Wins" in blue italic. Under it, the illustration is mounted like a print: a white mat, a second print behind it, a slight tilt, a vignette, and a short entrance where the picture comes into colour. The page alternates paper and darker bands. The five steps are cards with large serif numbers. The October figure gets a stat card with bars. The quiz sits on a dark band as cards with pill buttons, and the checklist rows fill blue when ticked and the counter turns green at 5 of 5. On desktop this is the most professional-looking of the three. On a phone the change is clear but less dramatic, because it is still a title and a picture on a light background.

**Defects I saw**

- Phone, "A good line versus a vague one": the table keeps a 34rem minimum width, so it scrolls sideways (544 px of content in a 358 px window). The "Good" column, which is the point of the section, is cut off mid-word ("Remove weeds a…", "front beds (42 m…") under a fade. Before the change, both columns wrapped and could be read in full. The page's own tip says to write for someone reading on a phone.
- Phone, opening: the kicker wraps so that "15 MINUTES" sits alone on its own line.
- Desktop, opening: the title fills the left half and the right half of the first screen is empty, and the print only starts in the lower third. It feels deliberate, but the first screen is mostly blank paper.
- Image: a 760 px cartoon shown at 978 px on desktop is slightly soft. The grain and vignette add little to a flat cartoon.
- The added stat card labels its bars "In October" and "Up from", which reads awkwardly as a label.
- Common mistakes: each card has a short blue dash above one line of text, which looks like a placeholder more than a design choice.
- Page length on a phone has nearly doubled (2,321 px to 4,371 px) for a 15-minute training. The generous spacing is pleasant, but it is a lot of scrolling.
- The display serif falls back to a Times-like face here. Next to Inter body text, the step headings look slightly mismatched.

**Would the owner be glad to share it as it is?** Yes. It reads like a real training handout, the quiz and checklist feel good to use, and nothing breaks. On a phone, new estimators will have to swipe sideways to read the good examples, and the owner should fix that before sending it round.

**The single change that would help most.** On a phone, show the comparison as stacked pairs, each with a "Vague" line above its "Good" line, with no minimum width, so both examples can be read in full without scrolling sideways.

## 3. Operations dashboard (two crews): 58, modest

**What changed.** The light admin page became a dark command-centre page. A drifting blue colour field sits behind a very large serif title. The crew switch is a sticky glass pill bar. The four KPIs are dark glass cards with a staggered entrance and numbers that count up. The revenue bars now line up and grow in. The jobs table has pill headings with sort arrows and glowing status dots. The shoreline photo sits at the bottom in a rounded window with a vignette, grain and a gentle drift as you scroll. You see the change at once, mostly because the page turned dark.

**Defects I saw**

- Phone, jobs table: the table now scrolls sideways (544 px of content in a 321 px window). Status and Value, the two columns you check at a glance, are off screen. When you swipe to them, Client and Job scroll away. Before the change, all five columns fitted on a phone.
- Phone and desktop, opening: the colour field takes about 44% of the first screen and holds only the title. On a phone, the top 200 px is a murky, nearly empty gradient. The page's one real photograph is left at the bottom instead.
- Hierarchy: the title is 102 px on desktop and 42 px on a phone, while the KPI numbers are 27 px, barely larger than the 24 px they were before. On a dashboard, the figures should be the largest thing on the page. Here, on desktop, the title is nearly four times their size, and the KPI cards are mostly empty space to the right of a small number.
- Glanceability: before the change, the first phone screen showed the KPIs, the full chart and the start of the table. After it, the first screen shows the KPIs and half the chart.
- Desktop, opening: the kicker is capped at 52ch and wraps to leave "EXAMPLE DATA" alone on a second line.
- Sticky crew bar: when you scroll to the table, the bar covers the "Client" and "Job" sort headings and cuts through the "Jobs (click a heading to sort)" title, at both sizes.
- Sort headings all show the same static arrow, so you cannot see which column is sorted or in which direction.
- Count-up: for about 1.3 s the KPIs and day totals show wrong values (for example "On time 44%", "Mon $1,941"). On a dashboard, made-up figures in passing are worse than no animation.
- Photo window: the drift is applied to the image on top of a fixed −10% offset. In a full-page capture, which is how someone might share a screenshot, a dark strip appears under the photo (about 15 px on a phone and 40 px on desktop). During live scrolling the window stays filled.
- The display serif falls back to a Times-like face, which looks out of place on a dark data page.

**Would the owner be glad to share it as it is?** No. It looks more polished than before, but it is less useful. On a phone you cannot see job status or value next to the client, the first screen is half empty, and the numbers the owner checks every day are the smallest type in the opening. A crew lead looking for "what is in progress" would do better with the old version.

**The single change that would help most.** Replace the empty colour-field opening with a slim banner (the shoreline photo, graded, about a quarter of the screen tall) and use the space it frees to set the four KPI figures at display size, so the figures lead the page. Next on the list: stack the jobs table as cards on a phone so status and value stay next to the client.

## Worst defect across the three

The dashboard's jobs table on a phone. Status and Value are pushed off screen behind a sideways scroll, and when you swipe to them the client names scroll away. A dashboard that was fully readable on a phone before the change no longer is.
