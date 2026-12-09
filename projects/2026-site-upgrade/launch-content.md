---
title: Launch content — what is Rufus's text and what was added
type: note
created: '2026-12-09'
---

# Launch content — what is Rufus's text and what was added

The launch pages in the brief are built on branch `claude/content-plan-72ff86`, on top of the Flowershow port. The rule followed: keep the existing words; move, split and stitch them; add a bridge sentence only where a page would not make sense without one. This note lists, page by page, where the text came from and every sentence that was added or changed, so the additions can be reviewed in one sitting.

## Book (`/book` and 13 chapter pages)

- **Chapters:** split by script from the book's Markdown (`data-revolution/v2/open-revolution.md`). No word of the text was changed. Each chapter carries its own footnotes (17 in all) and a previous/contents/next line.
- **`/book`:** the old home page's "Get the Book", "What People are Saying" and "About the Author" sections, moved as they were. Changed: "Audry Tang" corrected to "Audrey Tang"; the donation sentence and "Make a Donation" links removed (the Donorbox page is retired); "Read a free sample" now reads "Read it online" and goes to the prologue.
- **Added:** the contents list, and one sentence above it: "The whole text is here to read, chapter by chapter." (The sentence before it is from the old page.)
- **Acknowledgements:** added as `/book/acknowledgements`, unchanged, linked from the contents and the coda.
- Not included: the opening quotations and "Why this matters to everyone" (separate files in the book source that were not in the published build).

## Diginomics (`/diginomics` and 7 lessons)

- **Lessons:** the email lessons, ported by script. Removed: the "Dear future diginomist," greeting, the feedback-form paragraph in lesson 7. Images now load from `/assets/diginomics/`.
- **Changed wording, five places:** "in tomorrow's lesson" became "in the next lesson" (lesson 1); "Tune in tomorrow to find out!" became "Read on to find out!" (lesson 3); the table cell "Join our course Designing Digital Economies for the answer to this" became "See our guide to paying for the first copy for the answer to this" (lesson 6); "that we address in our next course" became "that we address in our guide to paying for the first copy" (lesson 7); "join us in the next course ... In this course you can find out" became "join us in what comes next ... There you can find out", and the "Sign up here" button became a link to `/funding` (lesson 7). The book link now goes to `/book`.
- **Left as they were:** references to "yesterday" inside lessons, the emoji, and the tone.
- **`/diginomics`:** the old course page's headline claims and the welcome email (day 0), stitched. Changed: "Over the course of the next seven days" became "Over the course of seven lessons"; "that is what we will cover in today's lesson" became "that is what we cover in this lesson"; lesson blurbs for 5 and 6 are trimmed at the end. Removed: "Over 10,000 downloads" (no source found) and "30 pages". Added: "Seven short lessons" at the start of the second paragraph, "Get the same course as one lesson a day in your inbox.", and the four "Going deeper" one-liners.
- The email sign-up form is the existing one, unchanged. Whether it still sends is not checked (Brevo task).

## Vision (`/vision`)

- **Body:** the old `/preview` page, unchanged apart from removing its table of contents.
- **Opening:** "The Open Revolution in a Nutshell" from the old home page, with "In this urgent and provocative book, Rufus Pollock shows that we must make a choice" recast as "We must make a choice", and the next clause as its own sentence.
- **Added:** one italic bridge: "This essay began as the overview of the book The Open Revolution. It takes three cases in turn (attention, medicines, robots) and then sets out the alternative." And the "Where next" links at the end.
- The body still says "This book offers a diagnosis and a cure." Left alone.

## Funding (`/funding`)

- **Opening and first two sections:** the old `/design-digital-business-models` page, with "sustaintable" corrected and the "sign up for early access" sentence replaced by "this guide is for you".
- **Second paragraph of "Digital goods are needed...":** stitched from lesson 7's closing paragraph. Added: "Costless copying means that once the first copy exists, every other copy is nearly free."
- **Added bridge in "Start with Diginomics 101":** "If you have not done so yet, take the seven short lessons of Diginomics 101 first. The last lesson, on the core tension between access and innovation, leads straight into this guide."
- **Building blocks, constraints, outcomes:** the "Concept Definitions" note (Rufus and Theo), whole and unchanged, headings moved down one level.
- **Comparing the models:** sentences from the "comparing models" note, with links to it and to the summary of past work.
- **The full guide (in progress):** the 2023 outline from GitHub issue 70, tidied into a numbered list. Added: the italic line saying it is unfinished. "Why emissions data? not important, we just want a concrete example" is lightly recast.
- **By area and Further reading:** new link lists; the only prose added is one-line labels.
- **Not done, on purpose:** the overview diagram. The main Excalidraw link opens a live shared working canvas ("Diginomics landing page"), a sprawl of planning notes rather than a diagram for readers, and opening it means joining the scene as an editor. A clean diagram should be redrawn when the full guide is written.
- Nothing is taken from the held-back business-models report.

## About (`/about`)

- Stitched from the January 2023 post "From Open Revolution to Diginomics", the old "Make it Happen" page, the old "Get in Touch" page and the author bio.
- **Added or recast:** the first sentence; "It began in 2018 as the site of the book"; "This site is where it now lives."; "What you will find here" as a numbered list (the wording of items 2 and 3 is from the 2023 post); the first sentence about Theo ("co-author of Diginomics 101 and of the work on funding the commons").
- **Dropped from "Make it Happen":** the Facebook group, Digital Suppers and "Check out our Latest News section".

## Home (`/`)

The one page with new copy, kept close to existing phrases.

- **Hero:** the existing title, strapline and "Forget everything you know..." paragraph. New line: "An open world: a world in which information is openly and freely available to us all, and those who create it are paid." (the first half is the old nutshell heading).
- **Three blocks:** sentences from the old nutshell, with new three-word headings. New joins: "The result:" and "whilst paying creators more and more equitably" (a phrase from the preview essay).
- **Three ways in:** new card copy, about 30 words each, drawing on lesson titles and the old "free and open version" sentence.
- **Testimonials:** three of the nine, unchanged. **Video:** the TEDx talk. **From the Library:** three links.
- **Foot:** a one-sentence bio cut from the existing one.

## Library (`/library`)

New index page: lists of existing pages under Essays, Talks, Cases, Notes and Reading list. Its only prose is the first sentence, one sentence adapted from the old notes index ("our more informal wiki and notebook"), and the old Zotero text.

## Navigation, redirects, retired pages

- Navigation: Vision, Diginomics, Funding, Book, Library, About. The footer adds FAQ, Press, Newsletter and Source.
- Removed pages, each with a redirect: `/preview`, `/design-digital-business-models`, `/guide`, `/first-copy`, `/inequality`, `/make-it-happen`, `/contact`, `/events`, `/pay-what-feels-right`. New redirect: `/open-revolution` to `/book`.
- Check on 2026-12-09: all 79 URLs in the migration note's list resolve to a file or a redirect, except `/search.json` (a part of the old app). All 236 internal links on the new and existing pages resolve.

## Not done here

- No visual design: the pages use the port's existing styles.
- Rendered check, 2026-12-09: the branch is published to the preview at https://openrevolution-preview-rufuspollock.flowershow.me. Home, `/book`, a chapter with footnotes, the course page, two lessons, `/funding`, `/vision`, `/about` and `/library` load; all ten redirects answer 308 to the right page; footnotes link both ways; lesson images load; home and lesson 6 do not scroll sideways at 375px. `/projects` and `/full-summary` return 404.
- The preview is on the Free plan, so it shows Flowershow's default footer ("All rights reserved") in place of the custom one. Premium fixes that.
- `/newsletter` still has the dead Sendinblue form; the book download step with optional email is not built. Both wait on Brevo.
- The FAQ is unchanged and not reviewed against the new framing.
