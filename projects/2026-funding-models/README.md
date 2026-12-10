# Funding models: a page per model, with diagrams

Planning: built and live 2026-12-09 (models, areas, guide, redirects) > iMed moved to `/imed`, old domain redirected, 2026-12-10 > Fable review applied 2026-12-10 > closed. Still open, in Beads: Rufus and Theo's review (`openrev-ly4.19`); restyle of the diagrams to the site design (`openrev-ly4.21`). Sources and new text: [provenance](provenance.md). iMed move: [imed-move](imed-move/README.md).

Done when:

- Each funding model has its own page under `/funding/models/`, in one shape: what it is, a diagram of who pays whom for what, where it works, where it fails, real examples.
- Each area (medicines, software, academic papers, data, content) has a page under `/funding/areas/` showing which models apply, with the medicines page carrying the iMed detail.
- `/funding` is the full guide: the 2023 outline filled in, linking every model and area page, no "in progress" markers left.
- The old `notes/` model pages redirect to the new ones.

## Pattern: a page per model

Reuse this shape for any new model or area page.

- **Model page** (`funding/models/<slug>.md`), sections in this order: what it is; who pays whom (the diagram); where it works; where it fails; real examples. Rufus's own text first, bridges only where pieces join.
- **Area page** (`funding/areas/<slug>.md`): the area's problem, which models apply and how, one diagram of how the money flows today or under the proposal, links to the model pages.
- **Diagram**: write a JSON spec in `assets/funding/models/<name>.json` (boxes with a role, arrows typed money, good or rule), copy an existing one for the fields, then run `python3 projects/2026-funding-models/diagrams/build.py` to write the SVG beside it. Solid arrow = money, dashed = the good, dotted = a rule. Colours live only in the script's `PALETTE`.
- **Images**: host them under `assets/`, never hot-link.
- **Review**: a Fable-model critique of new pages before calling them done, aimed at bland bridging text, overclaims and broken links.

## SCQ

### Situation

**The site has first-draft pages for some models (`notes/upfront-public-funded`, `conditional-revenue`, `complementary-goods`, `private-monopoly`, `commons-peer-production`), the concepts text on `/funding`, and a lot of unpublished material: the iMed work, Drive working documents, the web3 public-goods notes and the book offcuts.**

### Complication

**The model pages are uneven notes without diagrams, the areas beyond medicines have nothing, and the guide on `/funding` is still an outline marked in progress.** A reader cannot yet see how a model works at a glance or find the one for their area.

### Question

**How do we turn the existing material into a complete set of model and area pages with one diagram style?**

Criteria:

- Rufus's own language first: stitch existing text, add bridges, do not rewrite into blandness.
- The held-back business-models report (inventory row E1): ideas only, no text, no project-specific numbers.
- One diagram style, agreed on the first two models before the rest are drawn; source files kept beside the images.
- Public repository: no Drive links, contact names or private material.

## Question tree

1. What is the list of models? (Shared with [classifying and choosing](../2026-how-to-choose/README.md), which owns the tree; agree the list with it first.)
2. What is the page shape and the diagram style? Do two models end to end, show them, then do the rest.
3. For each area, which sources exist? Medicines: iMed. Software, papers, data, content: see `../2026-site-upgrade/inventory.csv`.
4. What of the 2023 guide outline is already written somewhere, and what needs new text?

## Files

This project owns `funding/index.md`, `funding/models/`, `funding/areas/`, `assets/funding/models/` and the model pages in `notes/`. Tasks: Beads `openrev-ly4.11` and `openrev-ly4.12`.
