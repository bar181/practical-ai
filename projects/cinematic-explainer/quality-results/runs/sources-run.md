# Run record: Cosmic Zoom's sources opened by agents, 29 December 2026

Milestone 4. An unattended AI session (the daily builder) with no person present. The session's
shell could not reach the web. Its web-reading tool could open a page only once a web search had
returned that page's address, so every page was searched first, then opened once.

## What ran

1. `open_sources.py worklist journey.json`: 58 open facts on 37 pages (milestone 3's journey).
2. 37 web searches, one per source, to bring each address into the session. Five sources came back
   at a new address (for example the Department of Energy article now under `/henp/`, Neptune's
   facts under `/neptune-facts/`) and four gained only a `www` or a closing slash; the agents
   opened the addresses the search returned.
3. Six web-reading agents, one group of about six pages each, in parallel. Each was told to copy
   every figure-bearing sentence character for character, to say "not on page" or copy the
   different figure the page gives, and not to retry a failed page. Their reports were turned into
   [`sources-opened.json`](../../base/examples/cosmic-zoom/sources-opened.json): only sentences an
   agent copied, with each judgement in a `note`.
4. `open_sources.py apply`, first as a dry run. It refused the first attempt (rule O8): the checker
   read "10 million" in a quote and `10000000` in a calculation as different figures. The checker
   now matches a calculation's input to a quoted figure by exact value, with a test that `10000001`
   still fails. The second attempt applied.
5. Two reviewer agents, after the build (below), found holes; after the fixes the record was given
   the page's own words for each fact that differs (`words`), and applied again: it also refused
   once, under the stricter O7, because the word after a year in prose ("1977, crossed") is not a
   unit. O7 now accepts a figure restated at the end of its sentence.
6. Two fresh web-reading agents re-opened 10 of the quoted pages and were asked only whether each
   quote appears word for word.
7. The quiz drafter, then a person's job done by AI: five questions reworded, five written by hand
   from newly quoted facts. J11 refused one hand-written wrong answer ("About 13.8 billion
   light-years", a figure the stop's facts give as years); it was replaced.

## The apply report, unedited

After the review fixes below, on milestone 3's journey from git:

```
37 page(s) in the record: 35 opened, 2 failed.
Facts: 12 quoted, 7 partly quoted, 20 differ from the page, 16 not found.
Quotes matched against the saved page: 0; matched only against the sentences in the record: 25.
Figures on screen traced to a quote: 0 of 87 before, 30 of 87 after. Open facts: 69 before, 55 after.
  CHANGE S1: moved from https://fnal.gov/pub/today/archive/archive_2013/today13-11-01_NutshellReadMore.html to https://www.fnal.gov/pub/today/archive/archive_2013/today13-11-01.html, the page that was opened
  CHANGE S1: title 'Planck length, minimal length? (Fermilab)' is now the page's own, 'Planck length, minimal length? (Fermilab Today, 1 November 2013)'
  CHANGE S7: title 'Chromosomal DNA and Its Packaging, Molecular Biology of the Cell (NCBI Bookshelf)' is now the page's own, 'Chromosomal DNA and Its Packaging in the Chromatin Fiber - Molecular Biology of the Cell'
  CHANGE S10: moved from https://bionumbers.hms.harvard.edu/bionumber.aspx?id=102065 to https://bionumbers.hms.harvard.edu/bionumber.aspx?id=102065&ver=7, the page that was opened
  CHANGE S10: title 'Length of cell, E. coli (Harvard BioNumbers)' is now the page's own, 'Length of cell - Bacteria Escherichia coli - BNID 102065'
  CHANGE S14: title 'The abundance, biomass, and distribution of ants on Earth (PNAS)' is now the page's own, 'The abundance, biomass, and distribution of ants on Earth - PMC'
  CHANGE S18: title 'Why does the Eiffel Tower change size? (official Eiffel Tower site)' is now the page's own, 'Why does the Eiffel Tower change size? - The Eiffel Tower'
  CHANGE S19: title "River is pushing up Mount Everest's peak (UCL)" is now the page's own, "A river is pushing up Mount Everest's peak | Faculty of Mathematical & Physical Sciences"
  CHANGE S22: title 'Venus, Earth, Sun fact sheet (NASA NSSDCA)' is now the page's own, 'Venus-Earth-Sun Fact Sheet'
  CHANGE S23: title 'Jupiter Facts (NASA)' is now the page's own, 'Jupiter Facts - NASA Science'
  CHANGE S25: title 'Sun: Facts (NASA)' is now the page's own, 'Sun: Facts - NASA Science'
  CHANGE S27: moved from https://science.nasa.gov/neptune/facts to https://science.nasa.gov/neptune/neptune-facts/, the page that was opened
  CHANGE S27: title 'Neptune: Facts (NASA)' is now the page's own, 'Neptune: Facts - NASA Science'
  CHANGE S28: title "NASA's Voyager 1 Makes History, Reaching One Light-Day From Earth (JPL)" is now the page's own, "NASA's Voyager 1 Makes History Reaching One Light-Day from Earth | NASA JPL"
  CHANGE S31: title 'Celebrating 100 Years of Commercial Radio (FCC)' is now the page's own, 'Celebrating 100 Years of Commercial Radio | FCC'
  CHANGE S33: title 'Guide to the Milky Way, our home galaxy (Royal Museums Greenwich)' is now the page's own, 'A guide to the Milky Way: our home galaxy | Royal Museums Greenwich'
  CHANGE S34: title 'A guide to our galactic neighborhood (Astronomy)' is now the page's own, 'A guide to our galactic neighborhood - Astronomy'
  CHANGE S35: title 'Virgo Supercluster (Wikipedia)' is now the page's own, 'Virgo Supercluster - Wikipedia'
  CHANGE S36: title 'The Laniakea supercluster of galaxies (Nature)' is now the page's own, 'The Laniakea supercluster of galaxies (Nature 513, 71-73, 2014)'
  CHANGE S38: title 'Observable universe (Wikipedia)' is now the page's own, 'Observable universe - Wikipedia'
  DIFFERS S2 quark #0: The page gives the limit in centimetres, 0.43⋅10^-16 cm. That is 4.3 × 10⁻¹⁹ m, but the page does not write it in metres, and its maths markup was garbled in the copy.
  NOT-FOUND S3 quark #1: The page gives no size for the proton.
  NOT-FOUND S3 proton #0: The page names the charge radius as the measure of size but gives no number.
  NOT-FOUND S3 proton #1: The page has no scaling example.
  DIFFERS S4 atomic-nucleus-carbon #0: The page gives a root-mean-square charge radius of 2.471 fm, not a width. Twice that is about 4.9 fm, not 5.5 fm.
  FAILED S5: the site refused the reading agent (client error); not retried
  DIFFERS S6 water-molecule #0: The page gives a molecular diameter of about 2.75 Å (0.275 nm), not 0.28 nanometres.
  NOT-FOUND S6 water-molecule #1: The page gives about 33 million million million million molecules in one litre, not a count for a drop.
  NOT-FOUND S7 dna-double-helix #0: No width of the double helix in the part read word for word.
  DIFFERS S8 hemoglobin-protein #0: The page gives 55 angstrom, which is 5.5 nm, but it does not write nanometres.
  NOT-FOUND S8 hemoglobin-protein #1: The page gives no count of hemoglobin molecules in a red blood cell.
  DIFFERS S9 flu-virus #0: The page gives a range, 80 to 120 nm, not about 100 nanometres.
  NOT-FOUND S9 flu-virus #1: The page has no comparison with a hair.
  NOT-FOUND S10 e-coli-bacterium #1: The page gives only the length: no hair comparison and no division time.
  NOT-FOUND S11 red-blood-cell #0: No cell width in the part read word for word.
  DIFFERS S11 red-blood-cell #1: The page writes 2.5·10^13 red blood cells (25 trillion) in a form the checker cannot read as 25 trillion; no 120 days in the part read.
  DIFFERS S12 human-hair-width #0: The page gives 0.04 mm for a fine hair, not about 70 micrometres.
  DIFFERS S13 grain-of-sand #0: The page gives sand as a range, 2 mm down to 0.063 mm; 0.5 mm appears only as a class boundary in a table.
  NOT-FOUND S14 ant #0: No length of an ant in the part read word for word.
  DIFFERS S15 apple #0: The page gives apple diameters in inches only, from about 2.68 to 3.05 inches (about 6.8 to 7.7 cm).
  DIFFERS S16 human #0: The page gives heights in centimetres (171 cm for men born in 1996, around 170cm over two millennia), not 1.7 metres.
  NOT-FOUND S16 human #1: The powers of ten are worked out from the journey's own values, not stated by this page: they belong in a calc.
  DIFFERS S17 blue-whale #0: The page gives up to about 29 metres for the largest subspecies, and 33 metres for one caught by whalers; not around 30 metres.
  DIFFERS S18 eiffel-tower #1: The page says the world's tallest tower for 42 years, not about 40; it has no figure for people standing on each other's heads.
  NOT-FOUND S20 a-large-city #0: The page gives an area, 1,572 km2, not a width.
  NOT-FOUND S20 a-large-city #1: The page gives no drive time.
  DIFFERS S21 the-moon #0: The page gives the Moon's equatorial diameter as 3,476 km, not 3,474 km.
  NOT-FOUND S22 earth #1: The drive time is worked out from Earth's size, not stated by the page: it belongs in a calc.
  DIFFERS S24 the-moons-orbit #0: The page gives the Moon's distance as 0.384 million km, not an orbit 768,800 km across.
  NOT-FOUND S24 the-moons-orbit #1: The page gives no light travel time.
  DIFFERS S26 earths-orbit #0: The page gives the Sun to Earth distance, about 150 million kilometers; across the orbit is twice that, a step the page does not state.
  DIFFERS S26 earths-orbit #3: The page writes about eight minutes and 20 seconds: eight is a word, so the checker cannot match the 8 on screen.
  DIFFERS S27 orbit-of-neptune #0: The page gives the average distance, 4.5 billion kilometers and 30 astronomical units; across the orbit is twice that, a step the page does not state.
  NOT-FOUND S28 heliosphere #0: The page gives no size for the heliosphere.
  DIFFERS S29 oort-cloud #0: The page gives distances in astronomical units, 5,000 to 100,000; it does not say roughly 3 light-years across.
  DIFFERS S30 nearest-star #0: The page gives 4.25 light years, not 4.24.
  DIFFERS S30 nearest-star #3: The page gives over 73,000 years, not about 75,000.
  FAILED S32: the site returned a server error to the reading agent; not retried
APPLIED.
```

The same command on milestone 3's journey from git, written to a new file, gives exactly the
committed journey apart from its quiz: the record replays.

## The re-check of 10 quotes

| Page | Quote | Verdict |
| --- | --- | --- |
| Fermilab Today, 1 November 2013 | "This length is the Planck length, and it is 1.6 x 10-35 meters." | Word for word |
| Molecular Biology of the Cell (NCBI) | "Each human cell contains approximately 2 meters of DNA if stretched end-to-end;" | Word for word |
| Ants on Earth (PMC) | "we conservatively estimate 20 × 1015 (20 quadrillion) ants on Earth" | Word for word |
| Eiffel Tower, official site | "today measures 330 meters including the antennas that were successively added at the summit," | Word for word |
| UCL news | "At 8,849 metres high, Mount Everest" | Word for word |
| Neptune: Facts (NASA) | "From this distance, it takes sunlight 4 hours to travel from the Sun to Neptune." | Word for word |
| Voyager 1, one light-day (JPL) | "On Nov. 18, 2026, Voyager 1 reached one light-day from Earth." | Word for word |
| Royal Museums Greenwich | "in an orbit that takes us approximately 230 million years to complete." | Word for word |
| Astronomy magazine | "This gravitationally bound collection spans about 10 million light-years and contains more than 54 members." | Word for word |
| Venus-Earth-Sun Fact Sheet (NSSDCA) | "Diameter (km) \| 12,104 \| 12,742 \| 1,392,000" | Word for word, a contiguous part of the table row |

Two of the re-checking agent's tool summaries said a quote was absent; the agent read the page's
verbatim text, found it, and said so. That is the reason the instructions say to rely on the
verbatim text, never a summary.

## Limits

- AI opened every page and copied every quote. No person has.
- No page was saved, so no script matched a quote against a page: `apply` checked each quote
  against the sentences the agent reported. The re-check used the same reading tool and, for most
  pages, the same stored copy, so it shows faithful copying, not independent retrieval.
- Several pages were served from a stored copy from a few days to five weeks old (noted per page in the record).
  Eight pages were read word for word only in their first 40,000 characters or so; a figure further
  down could have been missed and is recorded as `not-found` "in the part read".
- Long sentences were cut to the part that holds the figure, as the instructions allowed.
- Big Think refused the reading agent and the Smithsonian returned a server error: three facts.
- `differs` is a judgement by the agent and the builder, recorded in a note. The tool only keeps
  those facts open; it does not decide which figure is right.

## Review: two agents that had not seen the work

**An engineer agent tried to break `apply`.** It found 9 holes and 5 smaller faults. Fixed or narrowed, with tests: a quoted replacement could cite a different source and skip the quote check (high); a quote
could stop inside a figure, "stands 12" out of "stands 125 m" (high); one record could give a source
two pages; a moved page re-credited quotes already taken from the old address; `fetch` read local
files, wrote outside its folder, and saved no note of where a page came from; a calculated result
ignored its scale word ("20 million" from 10 * 2); "10%" matched a plain 10 in a calculation; a figure
could change its unit (30 km to 30 m); days before 1990 were accepted; a malformed record exited 1,
not 2; `--dry-run` printed "APPLIED". Left as documented limits: a part of a sentence can drop its
meaning ("not 125 m" quoted as "125 m"); hidden text on a page counts; O8 counts traced figures, so
one can be traded for another; an exponent written as `1e12` in a calculation reads as 1 and 12.
What held: every refusal and every crash left the journey byte for byte unchanged; the real record
replays.

**A rubric reviewer** found the same cross-source hole, evidence pages that had not caught up, and
that the page hid the main finding: a fact whose page was opened and disagreed still said only "No
quote yet". The facts panel now shows the page's own words and the day it was opened, and the
tally counts the facts the source states differently. [A capture](cosmic-zoom-sources.webp).

**A second reviewer** confirmed the fixes, with two exceptions it showed: a saved page's hash is
written by `fetch` itself, so whoever can write the folder can forge both files; and a worked-out
result marked with a percent sign is not checked against its scale. Both are now listed limits. It
found one new bug: findings were written by their old index after an earlier fact on the stop had
been split, so 2 of 40 landed on a quoted fact. Fixed, with a test, and the record applied again.
It also found labels that said more than the agent saw ("Not on the page" for a page read only in
part); they now read "Not found on the page", with the part read in the note.
