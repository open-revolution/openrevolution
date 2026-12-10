# Funding models and areas: where the text comes from

Record for the pages built in December 2026. The rule was to stitch Rufus's and Theo Cox's existing text and add only bridges. Each page ends with a line naming its sources; this file gives the detail and says what is new.

## Model pages (`funding/models/`)

Each page ends with a line naming what it was stitched from: the five 2023 notes that used to be under `notes/` (private monopoly, conditional revenue, upfront public funding, complementary goods, commons-based peer production; now removed and redirected), `remuneration-rights.md`, the book chapters, `notes/summary-past-work.md`, the iMed review of funding mechanisms and the 2023 terminology notes.

New text on every model page: the bold summary line, the status line, the three bullets under the diagram (who pays, who is paid and for what, who uses it), the building-blocks table, and the "By area" line. The index page's table of seven models is new. Prizes and mandating had little existing text; most of mandating's "where it works" and "where it fails" is new, and the page says so. Several where-it-works and where-it-fails bullets and examples on the other pages are also new (grants, prizes, monopoly rights, complementary goods, commons-based peer production, and the streamshare sentence on remuneration rights).

## Area pages (`funding/areas/`)

| Page | Stitched from | New text |
|---|---|---|
| medicines | iMed white paper (Pollock, Hadshar, Parma, Hart, 2017), iMed presentation and site text, `remuneration-rights.md`, `book/making-an-open-world.md` | Headings, the two diagrams, the sentence on the three minor models. |
| software | `platformnomics.md`, `remuneration-rights.md` (information infrastructure), `book/patents-and-copyright.md`, `notes/open-source-does-not-work.md`, `notes/is-funding-only-by-open-business-models-feasible.md`, `notes/mechanisms-bread.md`, the 2016 paper on open source software and government | Summary line, headings, models table, the sentence on PostgreSQL. |
| academic-papers | Open Scholarly Publishing (rufuspollock.com, 2016), `book/defining-information-and-openness.md`, `book/the-best-medicine.md`, notes from a literature review on open access | Summary line, the diagram, models table, the sentence citing two pricing studies (figures from the literature review notes), the sentence on author-pays open access. |
| data | *The Economics of Public Sector Information* (2008), `book/the-secret-of-life.md`, `notes/why-diginomics.md`, `notes/escience-recommendations-20170801.md`, environmental data report summary (Life Itself Labs, 2022) | Headings, the diagram, the paragraph on trading funds. |
| content | `book/music-to-our-ears.md`, `remuneration-rights.md` (music), posts on open news and fake news (rufuspollock.com, 2017), `news/information-coops.md` | Headings, models table, the labels on the list of today's funding. |

## The guide (`funding/index.md`)

The sections on building blocks, constraints, outcomes and comparing the models are unchanged from the 2023 text. Part 1 is stitched from `notes/why-diginomics.md`. The two paragraphs on raising and allocating revenue use the labels from a 2022 roundtable deck. New in 2026: "What is in this guide", the four emissions-data notes, the outline under "How to choose" and the area list.

## Held back

The business-models report (inventory row E1) was used for ideas only, in the "How to choose" outline of the guide. None of its text or figures is on the site.

## Diagrams

Source and images sit together in `assets/funding/models/` (`name.json` and `name.svg`). Build with `python3 projects/2026-funding-models/diagrams/build.py [name]`. Colours are in `PALETTE` at the top of the script: change them there and rebuild to restyle the whole set.
