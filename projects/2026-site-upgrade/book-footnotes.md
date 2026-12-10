---
title: Book footnotes — inventory and plan
description: What footnotes and source notes exist for The Open Revolution, where they are, and how they will be kept and built into the web, PDF and ePub editions.
created: '2026-12-10'
---

# Book footnotes — inventory and plan

Task: Beads `openrev-ly4.24`. Status: inventory done; waiting for Rufus's OK on the plan below before changing anything in the book.

## What exists

| Source | Notes | State |
|---|---|---|
| Published book: `v2/open-revolution.md` in the book repo (`open-revolution/book`) | 17 | In the PDF and ePub today |
| Web chapters: `book/` in this repo | 17 | The same 17, split by chapter (the "33" counted each note twice: marker and text) |
| Google Doc "Open Revolution - Rufus Pollock [v1-beta-6]" (the manuscript the book was converted from) | 17 | The same 17; nothing extra there |
| `v2/footnotes.md` | 7 | Never in the book: WhatsApp price and revenue, the Spotify "crack addiction" quote, three notes on music industry revenue shares, Taylor Swift and the Beatles on Spotify, Spotify's price tiers |
| Long draft of 2016–18 ("Open This Book": `open-world-genome.md`, `open-world-drugs.md`, `open-world-music.md`, `open-world-internet.md`, `open-world-details.md`, `dystopia.md`, `open-vs-closed.md` and others at the top of the book repo) | 237 note markers in all | 53 sit on passages that survive in the published book: 45 with real content, 8 are "TODO" stubs. Listed in [book-footnotes-draft-notes.csv](book-footnotes-draft-notes.csv). The rest belong to chapters that were cut (Android, maps, clinical trials and so on) |
| `BIBLIO.md` | 0 | A reading list (Benkler, Lessig, Boyle, Hayek and others), no notes tied to passages |
| `notes/western-union.md`, `notes/access-to-medicines/` | 0 | Research extracts (Tim Wu's *The Master Switch* on Western Union; access to medicines). Useful as sources in the research step |
| `v2/corrections-michiel.md` | 0 | Typos only; all but one ("the the") already applied |

Where the 53 draft notes fall: The Secret of Life 23 (the published chapter has none today; the draft cites Sulston and Ferry's *The Common Thread* by page, Heidi Williams 2013, the Nature papers); The Best Medicine 10; Music to our Ears 9; Face to Face with Power 6 (the Facebook voter and emotion studies, Hush-a-Phone, Malamud on the ITU Blue Book); Patents and Copyright 2; one each in Defining Information, Help us Make it Happen and the Coda.

So "what Rufus already has" comes to about 52 notes to transfer (45 + 7), on top of the 17 in place.

## Drift

None. The text of `book/` here and `v2/open-revolution.md` is word-for-word the same (32,909 words); the web chapters only add navigation links.

## Proposed: one source of truth

1. **The book repo's `v2/open-revolution.md` stays the single source.** All footnotes live there, as pandoc footnotes with named labels (`[^williams-genome]`, not `[^12]`), each note's text placed directly under its paragraph so it travels with the passage.
2. **Citations are written out in the note, in one style** (author, title, publisher or journal, year, page, link), full on first mention in a chapter and short after. No BibTeX file and no citeproc: with around 100 notes it adds a build step and nothing the reader sees. (Backup option: a `references.bib` with pandoc `--citeproc`, worth it only if we want a generated bibliography page.)
3. **The web chapters become generated files.** A small script in the book repo (`make web`) splits the source at chapter headings and writes `book/*.md` here with front matter, navigation and that chapter's footnotes. `book/` is then never edited by hand.
4. **PDF: side notes** (the Tufte template already does these well). **ePub: notes at the end of each chapter**, linked both ways.
5. Research notes added now are marked where the source is from after 2018 ("Update:"), and the log of claims and sources is kept in this folder.

## Build

This machine has pandoc but no LaTeX or Ghostscript, so the PDF cannot be rebuilt yet. Proposed: install `tectonic` with Homebrew (no admin password, one command to remove) and adjust the Makefile if needed.
