---
title: Book footnotes — inventory and plan
description: What footnotes and source notes exist for The Open Revolution, where they are, and how they will be kept and built into the web, PDF and ePub editions.
created: '2026-12-10'
---

# Book footnotes — inventory and plan

Task: Beads `openrev-ly4.24`. Status (10 Dec 2026): 105 footnotes in the book source and in all three editions built from it. All 110 high-priority claims researched. Waiting on Rufus: review of [points where sources differ from the text](book-text-review.md), and OK to publish.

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

## Decisions (Rufus, 10 Dec 2026)

- Footnotes are kept in `v2/open-revolution.md`; the web chapters are generated from it (`make web`, `v2/make-web.py`).
- The text of the book is not corrected. Rounded figures are fine as they are. Any suggested change to the text goes on a list for Rufus to review; discrepancies found in research are recorded in the claims log and, where useful, explained in a footnote.
- Footnotes are not only for sources: commentary is welcome, and so are substantial excerpts from the source.
- PDF: built with the Life Itself report pipeline (`life-itself/pdf-report-publishing`, Typst, Essay style), not LaTeX. `v2/build-pdf.sh`.
- A library of the source texts (a private repo, fed from Zotero) is wanted as its own piece of work.

## Bibliography

Rufus's Zotero has a collection "open revolution" (58 items: Sulston and Ferry, Williams, Green, Waterston, Handke, Hollis, Angell, Naughton, Zittrain and others) plus sub-collections (monopoly, pharma, fries-and-ketchup, inequality) and the iMed collections on access to medicines. The bibliographic details are on this machine; the attached files are not (Zotero's storage folder here does not hold them), so quotes from books such as *The Common Thread* could only be checked where the text is online.

## Build

- ePub: `make epub` (pandoc). Notes sit at the end of each chapter, linked both ways. Passes epubcheck.
- PDF: `make pdf` (Typst). A4, notes at the foot of the page.
- Web: `make web SITE=<site repo>`.
- The ePub template `v2/epub/pandoc-epub-template.html` is not committed in the book repo (it is one of Rufus's untracked files), so the ePub build only works on this machine until it is.

## Claims log and results

[book-claims-log.csv](book-claims-log.csv): 334 checkable claims in book order, plus a row for each of the 39 existing footnotes that were checked against their source.

- Footnotes in the book: 17 originally, 43 transferred from the drafts and `footnotes.md`, 45 added from research (one more source was appended to an existing note): 105.
- High-priority claims (110): 53 sourced, 50 where the source differs from the book in some way, 7 with no source found. Another 26 medium-priority quotes and studies were researched too.
- Existing notes checked: 39; 32 were corrected or filled out (dead links replaced, page ranges, exact quotations, DOIs).
- Not researched: 109 medium and 61 low-priority claims; 28 claims rest on a draft note that was not rechecked.
- Every source is from before the book came out (June 2018); nothing had to be marked as an update.
- "Checked" in the log: `yes` means the fact was read in the source; `partial` means the citation was confirmed but the passage could not be opened (the Guardian, New York Times, Bloomberg and nature.com refuse automated reading).
- Points where a source differs from the text are listed for review in [book-text-review.md](book-text-review.md). The text has not been changed. For those claims no footnote was added, except where an existing note was corrected to quote its source accurately.

## First list of possible errors (superseded by book-text-review.md)

Spotted while listing claims, from memory only. Each is a row in the claims log and will be checked against sources in the research step.

- C130: "gaining €35 a month in value" does not follow from the book's own figures (€600m over 15 million adults is about €40 a year).
- C072: "Henry Tuttle" of Hush-a-Phone; the court record in the draft note says Harry C. Tuttle.
- C099: "British Telecom's Ceefax"; Ceefax was the BBC's, BT's service was Prestel.
- C153, C165: "millions of genes" in human DNA; the worm's "579 cells".
- C167: "Sulston, Waterson and Crick agreed" (probably Watson).
- C195: Stratton "at the University of Surrey" (probably the Institute of Cancer Research, Sutton, Surrey).
- C020: Diamond Sutra dated 10 May 868 (usually 11 May).
- C257, C261: copyright term extension "in 2009" (the EU directive was adopted in 2011).
- C302: "Trump's America did not sign" the TPP (the US signed in 2016 and withdrew in 2017).
- C286: AZT patent "granted March 1987" and "takeover by GlaxoSmithKline".
- C314: Free Software Foundation "founded 1986" (usually 1985).
- C035: Android listed as share-alike.
- Spellings: Waterson (Waterston), Horowitz (Horwitz), Brobrow (Bobrow), Molville (Moville), Elsivier (Elsevier).

## Independent fact-check (10 Dec 2026)

A separate agent rechecked 20 footnotes from scratch against the sources: 16 correct, 4 with minor errors (a publisher's name, a paraphrase of an IFPI figure, a settlement detail, "statement" for "affidavit"), none wrong; every quotation was word for word. The four are fixed. It also found footnotes whose source is narrower than the sentence it sits on (`c280` NIH funding, `c254` the broadcasting treaty and Jamie Love's part in it, `c319` open access in biomedicine, `c144` YouTube's payments, `c087` ARPA's budget): these are for Rufus to review alongside [book-text-review.md](book-text-review.md).

## Published (10 Dec 2026)

Rufus said to publish. The footnoted chapters, and the PDF and ePub with notes at `/media/open-revolution.pdf` and `.epub`, are live from `main`. Three things changed in `make-web.py` and `custom.css` on the way: dollar signs are escaped in the web pages (the site sets text between two dollar signs as maths); notes are numbered 1 to n per chapter in the web pages, because the margin-note styles are keyed on numeric footnote ids (the book source keeps its named labels); and each margin note now sits below the one before it when they would otherwise overlap. Still open: Rufus's review of `book-text-review.md`, and pushing the `footnotes` branch of the book repo.

## Rufus's decisions on the review list, chapters 1 to 4 (10 Dec 2026)

Applied to the book source and all three editions: C020 date corrected to 11 May 868; C031 text kept at 7,500, with a new note giving Goodman and Myers's figures (7,796 declared patents, 887 families); C042 Musil's line replaced by Jefferson's taper sentence, with a note; C055 "25%" changed to "nearly a quarter"; C059 the 2012 Facebook experiment now says the results were not published until 2017, with a note. Left as written at his word: the prologue (C006, C007), C028, C035, C057, C058, C064. Open: C050 (whether the sentence means basic research or all medical R&D). The book now has 108 notes.

## Rufus's decisions on the review list, chapters 5 to 10 (10 Dec 2026)

Applied: Henry Tuttle to Harry; Tuttle took AT&T to the FCC, not the reverse (C075); British Telecom's Prestel for Ceefax (C099); Dutch gain is €35 a year, not a month (C132, first sentence only); Taylor Swift withdrew 2014 to 2017 (C115); a quarter on "marketing and A&R" (C138); 959 cells (C165); Watson for Crick (C167); tens of thousands of genes (C153); term extended in 2011 (C261); Hazel Tau's R1,000 (C270); AZT patent granted February 1988 (C284); TPP signed, then America withdrew under Trump (C302). Left as written at his word: "inventor" and "acoustics professors" (C072, C085), Spotify's launch (C109), Myriad "struck down" (C207), the Morgan quotation (C217), WIPO 1996 (C253), the Chaudhuri figures (C278, C279), "fewer than ten thousand" (C300). He does not want a changelog entry for footnote work or corrections, so the entry was removed. Open: C050, and the second Dutch sentence ("more than €30 of extra benefit" at a €3 monthly fee).

## New cover in the PDF and ePub (10 Dec 2026)

The downloadable PDF and ePub now open with the new front cover (`img/open-revolution-cover-poster.jpg`). In the PDF the cover has a page of its own shape (2:3) so it is not cropped to A4. To rebuild either file: in a checkout of the book repository (`open-revolution/book` on GitHub, folder `v2`), run `make epub` and `make pdf`, then copy `build/open-revolution.pdf` and `.epub` into `media/` here; `make web SITE=<this repo>` regenerates the chapters. The PDF build needs Typst, Pandoc and a checkout of `life-itself/pdf-report-publishing`.

## Notes from Rufus's Zotero library (11 Dec 2026)

Rufus's Zotero collection "open revolution" (70 items with sub-collections) was read for bibliographic details; the attached files are not on this machine. About 21 items were already cited. Of the rest, those that plainly back a passage went into the book: seven new notes (platforms excluding rivals, with Autor et al. and two Wired reports; market power, Robbins 2018; Bell Labs' suppressed answering machine, Clark 1993 via Wu; Licklider 1960; proprietary networks, Zittrain ch. 2 and Naughton; the 2001 Napster ruling and Menn; US government patent use, Brennan et al.) and four extended (me-too drugs, Light and Lexchin; public funding of drugs, Goozner and Mazzucato; delinkage, Haider, Hollis and Love). Every citation and quotation was checked against the source by one subagent and rechecked by another; fixes applied. Not used: Cohen on Faraday's "newborn baby" (article not readable), Poon on Sung colophons (not readable, and about later books), and items with no matching passage (Ordnance Survey, Longitude, Gates and Ellison biographies, the inequality and automation papers, Agar, Fischer, Saenger, Blackwell, Armstrong, St Clair, Goldacre, Cochrane, Starr, and post-2018 items). The book now has 115 notes; body text unchanged.

## Genome chapter (11 Dec 2026)

Rufus asked for fewer bare "See *The Common Thread*, p. N" pointers and more sources for the genome chapter. Pointers were cut where the note already makes its point (Perkin-Elmer, chromosome 22, Celera's promises, origins of the project, the sequencing proposal) and one duplicate note was dropped; pointers stay where a note quotes Sulston. Thirteen notes were added from freely readable primary sources, each read by a research subagent: the Bermuda Principles (1996) and NHGRI's 24-hour rule (1997); the 2001 and 2004 consortium papers on genome size and gene count; Watson and Crick 1953; Sanger's φX174 paper and the 1980 Nobel; Gilbert's memo of 9 February 1986 in the Santa Fe workshop proceedings and the 1988 NRC report; the worm genome paper and the 2002 Nobel press release (959 cells); the 1991 EST paper and Cook-Deegan and Heaney on the NIH patent applications; the Wellcome Trust's archive on its history; the Trust's press release of 13 May 1998; NHGRI's release of 15 March 1999 ($81.6m); the Clinton–Blair statement of 14 March 2000; the White House remarks of 26 June 2000; and *AMP v. Myriad* (2013). The Sampat and Williams note was removed at Rufus's word because it postdates the book. Not supported by any source found, and left as written: the $40m from the Department of Energy; Clinton "flanked" by Venter and Collins (the transcript does not say). Books to get for this chapter, if wanted: Cook-Deegan, *The Gene Wars* (1994); Davies, *Cracking the Genome* (2001); Shreeve, *The Genome War* (2004); Venter, *A Life Decoded* (2007); Davies and White, *Breakthrough* (1995); Parthasarathy, *Building Genetic Medicine* (2007); McElheny, *Drawing the Map of Life* (2010). The book now has 127 notes; its text is unchanged by this work.
