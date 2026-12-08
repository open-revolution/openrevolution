---
title: Site brief — content, layout and what the design needs
type: note
created: '2026-12-08'
status: agreed
---

# Site brief — content, layout and what the design needs

Planning: brief (signed off 2026-12-08 by Rufus) > next actions filed in Beads under `openrev-ly4` > done 2026-12-08

Done when (for the new site at launch):

- Three people who have not seen the site can each say, after two minutes on the home page, what an open information society is and why it matters. The vision, the course, the funding guide and the book are each one click from the home page.
- The whole book and every Diginomics lesson can be read on the site without signing up for anything.
- Every URL that returns 200 on the live site today either still works or redirects to its new home.
- No page shows a broken form, a dead embed or an event from 2018 presented as current, and the "Over 10,000 downloads" claim is gone or sourced.
- The Funding section shows at least the 2023 guide outline and overview diagram, which have never been on the site.

Target (proposed): live by the end of January 2027. If it slips, cut in the order given under "Launch scope and cut line", not the date.

## Why we are doing this

### Situation

**openrevolution.net is a 2018 book site with a 2023 project (Diginomics) bolted on.**

- The home page sells the book. The navigation has eight items, among them Events (newest: July 2018) and Preview.
- Diginomics took over the home page in May 2023 and was reverted in December 2023. Its course, Diginomics 101, is finished but exists only as a sequence of emails (a welcome and seven daily lessons).
- The site is being moved to Flowershow Cloud unchanged (`flowershow-migration.md`), so content and design can now change cheaply.

### Complication

**The site shows a small part of the work, and the best recent part is not on it at all.**

- Rufus has far more material than is published: roughly 60,000 words of book offcuts, the 2022–23 work with Theo Cox on how to fund information commons (written up only in part), the second course that was planned from it, and roughly 80,000 words on funding medicines (iMed).
- Much of what is published is stale or broken: the newsletter form, the donation embed, three pages that are only sign-up forms, and a stub for the second course.
- An earlier attempt to consolidate (2023) left many pieces open, so the risk is a plan that never finishes.

### Question

**What should openrevolution.net contain, and how should it be arranged, so that it becomes the home for all of this work without becoming a project that never ships?**

Criteria:

- Name stays Open Revolution. Diginomics is a part of it, not a rival name.
- The book is no longer the landing page; it moves to `/book`.
- Paid courses are not a priority now. Collecting emails is welcome where it is light: always optional, never a wall in front of reading.
- Runs on Flowershow Cloud: Markdown, raw HTML, Tailwind and `custom.css`. No custom app.
- The repository is public: nothing private goes in it, and meeting transcripts are sources, never pages.

## The answer in short

**Open Revolution becomes Rufus's knowledge base on the open information society, arranged in five parts. It launches with a small finished core; everything else arrives in batches.**

| Part | The visitor's question | What it holds |
|---|---|---|
| Vision (home and `/vision`) | Why does this matter? | What an open information society is and why we don't have one |
| Diginomics | How does the digital economy work? | The seven-lesson course, plus Platformnomics and the Kronos effect |
| Funding the commons | How do we pay for open information? | Models for funding software, data, content and medicines, among them remuneration rights (paying creators by how much their work is used, in place of monopoly rights) |
| Book | Where is the full argument? | The whole text to read online, downloads, reviews |
| Library | What else is there? | Essays, talks, cases and working notes |

Each part has one job. Home gives the argument in a minute and sends people on. Vision gives it in ten. The FAQ answers objections. The book gives it in full, with the stories. Nothing else restates it.

**Audience, in order:**

1. Curious general readers: people uneasy about big tech, inequality or the state of the internet, who have not met this argument before. The home page is written for them.
2. Policy people, funders and researchers who want the economics and the policy options.
3. People building or funding open software, data or content, who need a way to pay for it. The funding guide is written for them.

**The main thing a visitor should do** is read: first the vision (five minutes), then one step deeper, into lesson 1 of the course or the book. Subscribing is offered once per page and is never needed to read anything.

**What lives where.** Finished pieces on openness live here; rufuspollock.com keeps drafts and early-stage notes and links here. There is no separate `rufuspollock.com/open`. Leaders (leaders.openrevolution.net) stays where it is and gets a link from About.

## Sitemap and navigation

Navigation, six items: **Vision · Diginomics · Funding · Book · Library · About**. Footer: newsletter sign-up, contact, press, licence, link to the source on GitHub.

| URL | Page | At launch? |
|---|---|---|
| `/` | Home | Yes |
| `/vision` | The vision in one essay | Yes |
| `/faq` | Objections and answers (linked from Vision) | Yes, updated |
| `/diginomics` | Course landing page | Yes |
| `/diginomics/1-…` to `/diginomics/7-…` | The seven lessons | Yes |
| `/platformnomics`, `/kronos-effect` | "Going deeper" from the course | Yes, unchanged URLs |
| `/funding` | Guide overview: the problem, the building blocks, the outline of the full guide | Yes, first version |
| `/funding/…` | One page per model, the comparison, a "how to choose" page, cases | Later (batch 1) |
| `/remuneration-rights` | Long read, linked from Funding | Yes, unchanged URL |
| `/book` | Book landing page: read, download, buy, reviews | Yes |
| `/book/…` | One page per chapter (13, prologue to coda) | Yes |
| `/press` | Press kit, linked from Book and About | Yes, unchanged URL |
| `/library` | The one index readers are sent to: essays, talks, cases, notes and the reading list | Yes |
| `/news/…` | Essays and updates (URLs unchanged; `/news` stays as a plain list, reached from the Library) | Yes |
| `/notes/…` | Working notes, marked as notes (URLs unchanged; `/notes` stays as a plain list, reached from the Library) | Yes |
| `/about` | What this is, who is behind it, get involved, contact | Yes |
| `/people/…` | Rufus Pollock, Theo Cox | Yes, unchanged |
| `/newsletter` | One working sign-up form | Yes |

## Page outlines

### Home

Six sections. The order is a proposal; the design session may change it.

1. **Hero.** One line on the vision and one supporting sentence; a main button to read the vision and a quieter one to the book. Working line: "An open information society: everyone free to use, build on and share the world's knowledge, and creators paid." The current tagline, "Rewriting the rules of the information age", can stay as the strapline.
2. **The argument in a minute.** Information is now the main form of wealth; copying it costs nothing; we treat it as private property anyway, which gives us monopolies of attention, high drug prices and software lock-in. The alternative is open by default, with creators paid in other ways. Three or four short blocks and a link to the vision.
3. **Three ways in.** Cards: Understand it (Diginomics, seven short lessons) · Fund it (the funding guide) · Read the book (free online).
4. **What people say, and the talk.** Three or four of the nine testimonials (the rest go on `/book`) beside the TEDx talk.
5. **Featured from the Library.** Three chosen pieces. Not "latest": the newest piece is from 2023.
6. **Who is behind this, and sign-up.** Two lines on Rufus, a link to About, one email field.

### Vision (`/vision`)

A single essay, made by editing the existing `/preview` page (a 2,800-word summary of the argument) rather than by writing afresh, with a new opening drawn from the "Open World" note: what openness means (free to use, build on and share), what an open world looks like, why closed is the default today, how creators get paid, and what to do next. Ends with the three ways in. `/faq` is linked as "Objections". `/preview` redirects here.

### Diginomics (`/diginomics`)

1. What Diginomics is, in two sentences, and who the course is for.
2. The seven lessons as a numbered list with one line each; lesson 1 is the main button.
3. "Prefer email? Get one lesson a day for a week" (the existing Brevo sequence), as the secondary option.
4. Going deeper: Platformnomics, the Kronos effect, the funding guide.
5. Authors: Rufus Pollock and Theo Cox.

Each lesson is its own page with previous/next links. The "Over 10,000 downloads" claim is removed unless a source turns up. The welcome email (day 0) becomes the landing-page introduction.

The lessons need an edit from email to web, not a rewrite: remove the "Dear future diginomist" openings, the references to tomorrow's inbox, and the feedback form and "next course" button at the end of lesson 7; copy the images into this repository. Lesson URLs:

| Lesson | URL |
|---|---|
| 1. We're in a new digital economy | `/diginomics/1-new-digital-economy` |
| 2. It's more than digital, it's information | `/diginomics/2-information` |
| 3. Costless copying: the difference between atoms and bits | `/diginomics/3-costless-copying` |
| 4. The magical apple tree | `/diginomics/4-magical-apple-tree` |
| 5. Exclusive rights: one way to pay for the first copy | `/diginomics/5-exclusive-rights` |
| 6. Costless copying revisited | `/diginomics/6-costless-copying-revisited` |
| 7. The core tension: access versus innovation | `/diginomics/7-access-vs-innovation` |

### Funding the commons (`/funding`)

First version at launch: one page, assembled rather than written.

1. Who this is for: people building or paying for open software, data, content or research.
2. Why it is hard: the first copy is expensive and the rest are free. (From the existing overview on `/design-digital-business-models`.)
3. The building blocks: where revenue comes from, legal structure, how suppliers are paid. (From the "concepts" note.)
4. The guide we are writing: the 2023 outline and overview diagram, published as they are and marked "in progress". This is the first of the unpublished 2022–23 material to go up.
5. Further reading: remuneration rights, and the notes on mechanisms, comparing models and past work.

After launch this grows into the full guide (the second course planned in 2023): the models side by side, a page per model, a "how to choose" guide and worked cases, starting with an emissions database and medicines. That is batch 1 and can start before launch; it does not hold launch up.

### Book (`/book`)

1. Cover, one paragraph, and three buttons: read online, download (PDF, ePub), buy (paperback, Kindle). The download button opens a short step: "Leave your email to hear about new work (optional)", with a plain "No thanks, just download" link beside it. Downloads are counted either way, so the site has a real figure to quote.
2. Contents: the 13 chapters, each a link.
3. What people say: all nine testimonials, plus the Diane Coyle review and the Economist interview.
4. About the author; press kit link.

The online book is a first-class edition, not a preview: chapter pages are set as carefully as a printed book, straight from the Markdown, with previous/next links. The book's 33 footnotes carry across.

### Library (`/library`)

An index in five groups: **Essays** (the stronger news posts and finished long reads), **Talks and interviews** (TEDx, Open Research Week 2021, the Babbage podcast, the 2021 Diginomics talk), **Cases** (music, the genome, medicines, as they are added), **Notes** (the `/notes` collection, labelled as working notes) and **Reading list** (the Zotero group). Each item shows its type and year.

### About (`/about`)

What Open Revolution is and its short history (book 2018, Diginomics 2023, this site); Rufus and Theo; how to get involved (the useful parts of "Make it Happen"); contact; link to Leaders.

## Content by page: keep, update, retire, new

Every URL that is live today is listed here or in the unchanged groups below the table.

| Today | Decision | New home |
|---|---|---|
| `/` (book home page) | Replace | New home; book material moves to `/book` |
| `/preview` | Merge | Redirect to `/vision`; its text is the base of the Vision essay |
| `/full-summary` (never published) | Retire | Not published; it duplicates the preview and remuneration rights |
| `/diginomics` | Update | Course landing page |
| `/platformnomics` | Keep | Same URL, linked from Diginomics |
| `/kronos-effect` | Keep | Same URL, linked from Diginomics |
| `/remuneration-rights` | Keep | Same URL, linked from Funding |
| `/design-digital-business-models` | Merge | Redirect to `/funding`; its overview text feeds that page |
| `/guide` (form only) | Retire | Redirect to `/funding` |
| `/first-copy` (form only) | Retire | Redirect to `/funding` |
| `/inequality` (form only) | Retire | Redirect to the TEDx talk post (the talk is on inequality) |
| `/faq` | Update | Same URL; reviewed against the new framing |
| `/make-it-happen` | Merge | Redirect to `/about`; strategy text reused there |
| `/contact` | Merge | Redirect to `/about` |
| `/events` | Retire | Redirect to `/library`; past talks listed there |
| `/library` | Update | Becomes the Library index; Zotero list is one section |
| `/press` | Keep | Same URL |
| `/newsletter` | Update | Same URL; one working Brevo form replaces the dead one |
| `/pay-what-feels-right` | Retire | Redirect to `/book`; a donate link returns only if the Donorbox campaign is revived |
| `/thank-you-for-subscribing` | Keep | Same URL |
| `/_all` | Keep | Same URL (A–Z index), unlinked from the navigation |
| `/news` and 13 posts | Keep | Same URLs; listed in the Library by type |
| `/notes` and 41 notes | Keep | Same URLs; labelled as working notes; the strongest feed Vision and Funding |
| `/people/rufus-pollock`, `/people/theo-cox` | Keep | Same URLs |
| `/media/open-revolution.pdf`, `.epub` and other files | Keep | Same URLs |
| `/open-revolution` (not live, but lesson 7 and old diginomics.io links point to it) | New redirect | `/book` |

The three redirects the migration added (`/news/index`, `/notes/index`, `/faqs`) stay.

### Launch scope and cut line

**New writing:** home page copy and About. **Editing existing text:** the Vision essay (from `/preview`), seven lesson pages (email to web), the FAQ. **Assembly:** 13 book chapter pages split from the existing Markdown, Funding first version, the Library index, redirects and navigation.

If launch is slipping, cut in this order and ship: the Library's grouping (launch with plain lists); home sections 4 and 5; the Vision opening (launch with `/preview` lightly edited); the FAQ review. The book online, the lessons, the Funding first version and the redirects are not cut.

**In batches, alongside and after launch** (each is AI-drafted from the sources and edited by Rufus). Batch 0 comes first and does not wait for launch:

| Batch | What | Sources |
|---|---|---|
| 0 | An inventory of everything there is, each item marked publish, source, hold or leave. First version: [inventory.csv](inventory.csv), 47 rows. It carries titles and locations but no Drive links, because this repository is public | Drive folders, Excalidraw, Coggle, GitHub issues, local repositories |
| 1 | The full funding guide: model pages, decision guide, emissions-data case | 2023 course outline and diagrams, the notes, the 2022–23 reports on business models and incentives for environmental data. Rufus's decision (2026-12-08): the business-models report's text is held back; the guide draws its core ideas (the model types, building blocks, how to compare and choose) and is written afresh, session transcripts (as sources only) |
| 2 | Funding by area: medicines first, then software, academic papers and research, data, and music and other content. Each area gets the same treatment in detail: how it is funded today, what goes wrong, the open alternative and how it would be paid for | iMed project material (roughly 80,000 words) for medicines, with `imedproject.org` then redirected here; the book's chapters and offcuts, the notes and the 2022–23 project work for the others |
| 3 | Book offcuts as essays and cases | Cutting-room floor, attic and bits-and-pieces files (about 60,000 words, some overlapping the book) |
| 4 | Talks and slides | 2021 talks, incentive-model slides |

Small fixes carried along: "Audry Tang" is corrected to "Audrey Tang"; the published-material list on rufuspollock.com points here once the Library exists.

## What the design session needs

**Job of the design:** make a site of long-form ideas feel clear, confident and current, and make three levels obvious at a glance: finished pieces, course lessons and working notes.

**Tone:** serious and hopeful; plain words; an argument, not a product pitch. Closer to a well-made book or a good magazine essay than to a start-up landing page. No stock "tech" imagery.

**Reference sites** (starting points; Rufus to add or strike):

- [Works in Progress](https://worksinprogress.co): long reads that look worth reading.
- [The Long Now Foundation](https://longnow.org): a big idea stated calmly on the home page.
- [Our World in Data](https://ourworldindata.org): a knowledge base with clear ways in.
- [Stripe Press](https://press.stripe.com): books presented with care.
- [Life Itself](https://lifeitself.org): the sister site, for family resemblance.

**Current look:** yellow accent, system type, an emoji favicon, no logo. Nothing has to be kept; the designer proposes whether the yellow and the book cover carry over.

**Copy to design with:** the hero line and home sections above are real working copy, not placeholders.

**Page types to design:** home; section landing page (Diginomics, Funding, Library); reading page (essay, lesson, chapter) with previous/next and a contents list; book landing page; note page with a visible "working note" marker; card and list styles for the Library.

**Constraints:**

- The `/funding` area pages (medicines, software, papers, data, content) share one template, so the set reads as a series.
- Flowershow Cloud: Markdown pages, raw HTML with Tailwind, `custom.css`, `layout: plain` for full-width pages, a custom footer. Scripts do not run inside Markdown pages.
- Reading comes first: line length, type size and contrast are judged on a phone as well as a desktop.
- Existing assets: the book cover, author photos, the TEDx video, the course diagrams. The Excalidraw sketches are a possible house style for diagrams.
- One sign-up form style, used everywhere. Forms are a Brevo iframe or a plain HTML form post, since scripts do not run.
- Previous/next and contents on reading pages: use Flowershow's sidebar and table of contents if they look right; otherwise plain links written into about 20 pages. The designer picks.

## Still open

- **Section name.** "Funding the Commons" is also the name of an existing conference series, and one of Rufus's own notes argues the commons analogy should be used sparingly. Working title stays "Funding the commons" at `/funding`; alternatives are "Paying for open" and "Funding open information".
- **Sign-up numbers.** The current number of course sign-ups needs a look in Brevo, as does whether the email sequence still sends.
- **Launch date.** End of January 2027 is a proposal.
- **Donations.** The Donorbox campaign is offline. Assumed retired unless Rufus wants it back.
- **Reference sites and tone** are proposals for Rufus's taste to confirm at the start of the design session.

## Ideas offered (parked)

- A paid course or cohort.
- Asking for an email before the course lessons or the funding guide (for now only the book download asks, and optionally).
- An EPUB of the course and of the funding guide.
- Merging Leaders into this site.
- Search across the book and Library, and tags by topic (medicines, music, data, software).
- Translations of the book.
