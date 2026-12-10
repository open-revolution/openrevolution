---
title: Design — brief, feel, directions and diagram style
type: note
created: '2026-12-09'
status: direction A (Paperback) chosen and built
---

# Design — brief, feel, directions and diagram style

Tasks: `openrev-ly4.3` (design), `openrev-ly4.10` (apply). Site brief: [brief.md](brief.md), section "What the design session needs".

## Brief

- **Goal:** make a site of long-form ideas feel clear, confident and current, and make three levels obvious at a glance: finished pieces, course lessons and working notes.
- **For:** curious general readers first; then policy people, funders and researchers; then people building or funding open things.
- **Kinds of page and what each needs:**
  - Home: the argument in a minute and four ways on (vision, course, funding guide, book).
  - Long read (book chapter, lesson, vision, essay): a text column of 60–70 characters at 18–20px, a clear title block, previous/next, footnotes that are pleasant to reach, good on a phone.
  - Section index (book contents, course, funding guide, library): a list that shows order, type and year, and reads as a contents page, not a card grid.
  - Working note: the same reading page with a visible "working note" marker.
  - Navigation and footer, one sign-up form (plain HTML form post), one diagram style.
- **Fixed:** Flowershow Cloud (Markdown, raw HTML, Tailwind, `custom.css`; no scripts in Markdown). The words on the pages are Rufus's and do not change. `funding/**` and `notes/**` are styled through CSS only.
- **Done when:** the chosen direction is live on every page type, checked at desktop width and at 375px, and Rufus has seen it.

## Feel

**An open book.** Every choice is judged against this phrase.

- **Set like a book.** Ink on paper, a real text face, a proper measure. The reading page is the product.
- **Open.** Nothing sits behind a form; contents and where-you-are are always in view; the structure of the argument shows.
- **Hopeful.** One warm colour, taken from the cover's yellow: seeds leaving the dandelion.

Not: a start-up landing page; a think-tank news portal; "tech" imagery (circuits, gradients, glowing nodes); a protest poster.

Status: agreed by Rufus, 2026-12-09.

## Diagram style (shared; for the funding-model diagrams)

Stated early so the sessions drawing diagrams can start. It holds whichever direction is picked, because diagrams take their colours from CSS variables that the theme sets; the fallbacks below are what they look like until then.

- **Format:** inline SVG in the page (not `<img>`), so it inherits the page's font and variables. `viewBox` set, `width="100%"`, no fixed pixel width; wrap in `<figure class="or-diagram">`. Design at 720 units wide; nothing smaller than 14 units of text, so it stays legible at 375px.
- **Line:** `stroke: var(--or-ink, #1c1b19)`, `stroke-width: 1.5`, round caps and joins, no shadows, no gradients, no 3D. Boxes have square corners or a 3-unit radius, never pills. Arrows are a plain line with a small open head (two strokes), not a filled triangle.
- **Fill:** shapes are unfilled (paper shows through) by default. At most one emphasis fill per diagram: `fill: var(--or-accent, #f8d858)` (the cover yellow) for the thing the diagram is about. A second, sparing colour for "closed / the problem / cost": `var(--or-accent-2, #b3311f)` as a stroke or text colour, not a fill. Muted lines and secondary labels: `var(--or-muted, #77736a)`. Dashed line (`stroke-dasharray: 4 4`) means optional or indirect.
- **Type:** `font-family: inherit`. Labels in sentence case, 15–16 units; one bold weight for the name of a thing, regular for the rest. No all-caps labels.
- **Layout:** money and rights flow left to right; who pays on the left, creators on the right, the public or users below. The same entity keeps the same position across the set of funding-model diagrams so the set reads as a series.
- **Words:** each diagram has one sentence under it (`<figcaption>`) only where the picture needs it.

Minimal example:

```html
<figure class="or-diagram">
<svg viewBox="0 0 720 200" width="100%" role="img" aria-label="The state pays creators; the work is open to everyone" fill="none" stroke="var(--or-ink, #1c1b19)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" style="font-family: inherit">
  <rect x="20" y="60" width="180" height="80" rx="3"/>
  <rect x="270" y="60" width="180" height="80" rx="3" fill="var(--or-accent, #f8d858)"/>
  <rect x="520" y="60" width="180" height="80" rx="3"/>
  <path d="M200 100H268M260 94l8 6-8 6M450 100h68M510 94l8 6-8 6"/>
  <g fill="var(--or-ink, #1c1b19)" stroke="none" font-size="16" text-anchor="middle">
    <text x="110" y="105">Funders</text><text x="360" y="105" font-weight="700">Fund</text><text x="610" y="105">Creators</text>
  </g>
</svg>
</figure>
```

## References looked at

On the board: Works in Progress (home and an article), Asterisk (article), Long Now (the "long now" diagram), our own cover. Anti-references: Vercel (start-up landing page), Brookings (think-tank portal). Held as structure, not pictures: Our World in Data, Practical Typography, Stripe Press, Ink & Switch "Local-first software", Tufte CSS, Life Itself (family resemblance). Dropped: Pelican Books (site would not load), Public Domain Review (page gone).

## Directions

Three readings of "an open book", shown side by side on the design brief page (a private Claude artifact titled "Open Revolution design brief"; Rufus has the link). A fresh art-director critique was applied before showing.

| | Says | Type | Colour | Risk |
|---|---|---|---|---|
| **A. Paperback** (recommended) | The book has become a place; a Pelican paperback for the information age | Baskervville titles, Source Serif 4 text, Jost labels | Yellow `#f8d858` as a field on the home page only, paper `#fffdf7`, ink `#1a1814`, red `#b3311f` once a page (the chapter numeral) | Leans on the 2018 cover |
| **B. Notebook** | A researcher's open notebook; knowledge base first | Newsreader throughout, IBM Plex Mono for facts | White, ink `#14161a`, blue `#2440c8` | Cool, familiar academic look |
| **C. Field guide** | The argument, drawn; line drawings lead | Bricolage Grotesque titles, Literata text | White, ink `#1b1a17`, yellow discs | Needs about ten good drawings |

Shared by all three: the level markers (full disc = finished piece, half = lesson, open ring = working note); the diagram style above; a single dandelion seed as the mark.

## Decisions

Rufus, 2026-12-09: direction **A, Paperback** ("yes A"); the feel and the seed mark approved; pushing straight to `main` is fine.

- Yellow is a field on the home page and the one emphasis fill in diagrams. It is never a text colour and is not a band on chapter pages.
- Red (`--or-accent-2`) appears at most once a page: the chapter numeral, or the subtitle on the book's landing page.
- Level markers: full disc for a finished piece, half disc for a lesson, open ring for a working note. They show on chapters and lessons (beside the label above the title) and on the Library lists.
- The mark is a single dandelion seed (`img/seed.svg`, `img/favicon.svg`).
- One sign-up form: `form.or-signup`, a plain form post. It is in the footer of every page.

## Build notes

- Everything is in `custom.css`, with variables at the top (`--or-ink`, `--or-paper`, `--or-accent`, `--or-accent-2`, `--or-muted`, `--or-rule`, and the three font stacks). Fonts load from Google Fonts by `@import` on the first line.
- Rules for running text are written against `#mdxpage`, because the theme's own prose rules out-rank a plain `.rendered-mdx` selector.
- Chapter and lesson pages are recognised by the line at their foot (`hr` then a paragraph linking to `/book` or `/diginomics`). The chapter numeral is keyed on that line's last link, so renaming a chapter file means updating one rule.
- Home (`index.md`) and the book's landing page (`book/index.md`) are `layout: plain` pages built from `or-` classes (`or-hero`, `or-band`, `or-wrap`, `or-cols`, `or-rows`, `or-quote`, `or-toc`, `or-get`). The words were carried over unchanged.
- Local check without publishing: a Playwright script loads the live site with the local `custom.css`, footer and page body swapped in.

## Changes after the first build (2026-12-09 and 10)

All agreed with Rufus in session, then shipped to `main`.

- **Mark and favicon**: the dandelion head cut from the 2018 cover (`img/dandelion-mark.png`, `img/seed-icon.png`), in place of the drawn seed. The home hero uses the cover's whole dandelion (`img/dandelion-tall.png`) with a short stalk that fades out.
- **Home** is vision-led: "We dream of an open world" with the definition as standfirst; the choice (open or closed, bold lead-ins); "What we believe" (four headings from the vision essay with their sentences); a yellow commitment band from the manifesto with the sign-up form; three cases (attention, closed medicines, AI and robots); three ways in; video, library, author. All body text is Rufus's, lifted from `vision.md` and `notes/open-world-manifesto.md`.
- **Book page** is yellow: h1 "Rewriting the rules of the information age", the cover drawn as a book, one line of praise, then the back-cover argument, contents in two columns, get the book, testimonials, author.
- **Yellow** now appears in three places: home hero, home commitment band, book hero. It is still never a text colour.
- **Chapters**: numeral hangs in the left margin on wide screens; the rule under the label fills in proportion to the chapter number (`--or-ch`); the first line is in small capitals; the byline is hidden because the label names the author; previous, contents and next sit in a three-part line at the end. Footnotes become margin notes at 1240px and wider through CSS anchor positioning (`anchor-name` on each reference, keyed on footnote ids 1 to 80); elsewhere, and in browsers without anchor positioning, they stay at the foot. Two notes whose references are within a few lines of each other can overlap in the margin; none do today.
- **Posts and the news list**: a post carries date and author as one line above the title; the list is a dated index with the date to the left of the title.
- **Book cover**: the poster cover (option C: Anton capitals on a yellow block, dandelion growing up into it) replaced the 2018 cover on the book page, press page, PDF and ePub on 2026-12-10. Options A and B are archived in `cover/`. Rufus decided the poster typeface stays on the cover only, not on the site (mock-ups in `poster-type/`).
- **Funding diagrams** are rebuilt in the site palette (ink, paper, yellow for the open good, red for money): `PALETTE` in `projects/2026-funding-models/diagrams/build.py`.
- **Working notes** carry an open ring and the words "Working note" above the title, keyed in CSS on the page address (`/notes/`).
- Baskervville is loaded at 400 to 700 so bold in display type is a real bold.

## Finished on 2026-12-10 and 11

- **Navigation**: "Funding models" opens a menu of its six parts (`nav.links` in `config.json`; menu styled at the end of `custom.css`).
- **Cover C** has a back and a spine as a drawing (`cover/wrap-c.jpg`): the question and "Forget everything…" on the yellow block, then four endorsements, Cory Doctorow's first. Rufus: several quotes on a back cover give credibility.
- **About** has a section "Where this work comes from", in Rufus's words.
- **Home page**: no highlight on "open world", no eyebrow, endorsements stay where they are.

## Working pages (Claude artifacts, private to Rufus)

- Home and book page drafts: https://claude.ai/artifact/9PkmLdQhb9HFCmHkBeVVr1
- Cover directions, and C with back and spine: https://claude.ai/artifact/4qbTaBW3wTwW4oU3ei8gmd (source kept here as `cover/cover.html`)

## Still open

- **Print-ready cover file** (bleed, exact spine width, barcode): only needed if print copies are made, and needs the printer's specification.
