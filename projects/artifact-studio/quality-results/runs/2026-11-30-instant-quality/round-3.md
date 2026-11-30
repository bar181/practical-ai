<!-- The independent quality review of the round 3 Level 1 results, 30 November 2026. Written by a separate AI reviewer who rendered the pages; copied here unedited. -->

# Artifact Studio instant runs: independent design review

Reviewed on 30 November 2026. I judged only the top-level `after.html` in each run folder against its `before.html`. I ignored the round-1 and round-2 folders and the review files. I scored subjective quality only. Others checked content preservation and function. I note them only where I saw something visibly wrong.

## How I looked

- Rendered with Playwright (Chromium) at 390 by 844 and 1440 by 900. I took a first-screen capture at 150 ms and at 1.65 s, stepped through the page at 90% of the viewport, and took a full-page capture.
- Repeated with `reducedMotion: 'reduce'`. All three pages show their final state at once, with no content left hidden and no count-up. That works well.
- Tried every control: the report's month toggle, the training page's three "Show answer" buttons and five checkboxes, and the dashboard's crew filters and column sort. All of them work. The report toggle has a sliding thumb and a visible focus ring. The training checklist cards highlight and the "3 of 5 done" count updates. The dashboard sort pill highlights.
- Measured how each photo sits in its frame while scrolling. The dark band under the dashboard photo in full-page captures comes from the parallax effect during capture. In real scrolling the image covers its frame, so it is not a defect.
- Sampled text contrast against the rendered pixels. The only real miss is the dashboard's "Done" pill at 4.48:1.
- No page scrolls sideways at either size.

## Scores

| | Report | Training | Dashboard |
| --- | --- | --- | --- |
| Impact (phone, one second) | 85 | 78 | 55 |
| Layout and hierarchy | 72 | 70 | 66 |
| Photography treatment | 68 | 62 | 50 |
| Typography | 76 | 72 | 72 |
| Motion | 75 | 68 | 60 |
| Polish | 68 | 64 | 64 |
| Fit for the job | 74 | 74 | 66 |
| **Overall** | **74, strong** | **70, strong** | **62, modest** |

None of the three is striking. The report clearly changed. The training page clearly changed but has desktop faults. The dashboard is a tidy re-skin of the same look.

## Monthly business update (report): 74, strong

**What changed.** The small green header bar and square picture became a full-bleed garden picture with a dark scrim and a large serif "October Update". A dark green band holds glass KPI tiles that count up, and a pill toggle has a sliding thumb. The comparison and revenue cards sit on a light band. The van decision gets its own dark band with an amber edge. On a phone you see the change in the first second. The page now tells a story: headline numbers, then the detail, then the ask.

**Defects**
1. Desktop hero: the 716px source picture is stretched to about 1,480px wide (cover plus a 1.13 scale). It looks soft and blocky, and the crop cuts off the roof and chimney. It is the first thing seen at desktop.
2. Phone, "October vs September": the table header row is drawn as three outlined pills (METRIC / OCTOBER / SEPTEMBER). They look like filter buttons but do nothing.
3. The hero eyebrow is forced onto two lines at both sizes and breaks mid-phrase ("... TWO / CREWS ..."), even at 1440px.
4. Desktop: there are three different left edges (hero card 144px, title 248px, content 208px). The hero card is wider than the column under it.
5. KPI tiles pin the label to the top and the number to the bottom, with about 60px of dead space between them. On phone they are twice as tall as they need to be.
6. Desktop: the "Revenue by month" card is half the height of the card beside it, leaving an empty block.
7. Every October value is green, including average per job, which fell ($3,763 to $3,661). The colour signals good news where there is none.
8. Phone: there is only 12px between the comparison card and the revenue card, tighter than every other gap.
9. No web font is loaded, so the serif display face changes from device to device. This is a risk, not a visible fault here.

**Would the owner be glad to share it?** Yes. On a phone, which is how a business partner will open it, it reads as a designed update. A careful owner would notice the soft hero on a laptop.

**Single best change.** Stop stretching the picture across the full desktop width. Use a split hero with the picture at no more than its natural 716px beside the title, so it stays sharp and keeps the roof.

## Training document (training): 70, strong

**What changed.** The title is now a large editorial serif with "Wins" in blue. The picture sits in a tilted white frame with a card behind it. "Why quotes matter" moves to a dark band with two stat tiles. The five steps get big blue serif numerals. "Good versus vague" becomes paired cards. Common mistakes become cards marked with a cross. The quiz and checklist become rounded cards, and checked items highlight. On a phone it is clearly transformed and still comfortable to read: 17px body text, short lines and generous spacing.

**Defects**
1. Desktop, "The five steps": the numerals 1, 2 and 5 are taller than their rows and cross the divider rules. The list sits in a narrow left column with the right half of the band empty. This is the core content of the page.
2. Desktop, "Check yourself": the three quiz cards are different heights.
3. Phone, "A good line versus a vague one": the header row is drawn as VAGUE / GOOD pills that look like a toggle but do nothing. This is the same pattern as in the report.
4. Phone eyebrow: line two starts with a stray separator ("· ABOUT 15 MINUTES").
5. Desktop, "Why quotes matter": the tip card floats about 90px below the paragraph and lines up with nothing.
6. Desktop checklist: five items in a three-column grid leave an empty slot. One column reads better for a checklist.
7. Step lead-ins are bold serif inside sans sentences: two typefaces in one line, at slightly different sizes.
8. The second stat tile reads "UP FROM / 38%", a fragment out of context.
9. The picture is a small cartoon. The tilted frame with an offset card behind it is a stock "photo on a desk" effect. The hero's left edge (144px) does not match the content column (208px).

**Would the owner be glad to share it?** Not as it is. On a phone, yes. On desktop, the five-steps list looks broken and the quiz cards are ragged. The owner would want both fixed before sending it to new estimators.

**Single best change.** Rebuild the desktop five-steps list. Give each row a minimum height that holds its numeral, centre the numeral on the row, and use the full content width.

## Operations dashboard (dashboard): 62, modest

**What changed.** The dark header now holds the crew filter as white pills and four glass KPI tiles that count up. The bar chart moved onto full-width tracks with a value column. Status became tinted pills. Section titles are serif. The featured photo sits in a dark card at the bottom. At desktop it is a clean, competent dashboard.

**Defects**
1. Phone first screen: the top 90px of the Jobs panel is in view but held at opacity 0 by the scroll reveal. The bottom of the first screen is a blank grey strip until you scroll.
2. Phone, Jobs: the table becomes stacked cards of about 110px per job, so nine jobs take about 1,000px (before: about 480px). The JOB and VALUE columns shift sideways from row to row (Client 04, 07, 09) because each row sizes its own grid. A dashboard should not get less glanceable.
3. Phone sort controls: the five pills wrap, leaving VALUE alone on a second line. The active sort shows no direction.
4. The only photograph shrinks from full width to a half-width tile in the last card. At desktop the caption sits at the bottom right with an empty dark block above it.
5. The header barely changed: it is the same dark slate band the before already had. The KPI tiles are now twice as tall, with dead space between label and number.
6. The "Done" pill text is 4.48:1 on its tint, just under the 4.5:1 AA line.

**Would the owner be glad to share it?** No. It is tidier, but at a glance it is the same dark-header dashboard. On a phone the job list became a long scroll. The one picture of the crews' work is pushed to the bottom and made smaller. This is the "visually quiet" result the owner warned about.

**Single best change.** Move the shoreline photo into the header as a full-bleed graded background, with a dark scrim behind the title, crew filter and KPI tiles. The change then shows in the first second and the owner's work leads the page.

## Patterns across all three

- Every page uses the same kit: dark hero band, glass tiles with the label at the top and the number at the bottom, serif headings over Inter, a slow push on the picture, a drifting glow, count-up numbers and reveal on scroll. It looks consistent, but it is starting to look like one template applied three times.
- On phone, every table becomes stacked cards with a row of header pills that look tappable. That suits the training comparison. It costs the dashboard. In the report and the training page the pills are a confusing control that does nothing.
- On desktop, every hero sits on a different left edge from the content below it.
- Reduced motion is handled well on all three.
