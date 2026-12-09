---
title: Flowershow Cloud migration — cutover note
type: note
created: '2026-12-08'
---

# Flowershow Cloud migration — cutover note

**Live since 2026-12-09.** `openrevolution.net` is served by the Flowershow Cloud site `openrevolution` (Premium), which syncs from GitHub `main`. Tasks: `openrev-ly4.1` (port), `openrev-ly4.16` (cutover). The test site https://openrevolution-preview-rufuspollock.flowershow.me (published with the `fl` CLI, Free plan) can be deleted.

## Hosting now

- **Site:** Flowershow Cloud, site `openrevolution`, also at `openrevolution-rufuspollock.flowershow.me`.
- **DNS:** the `openrevolution.net` zone moved on 2026-12-09 to the Life Itself Cloudflare account (nameservers `etta` and `lewis.ns.cloudflare.com`). `@` is a CNAME to `384ef6fb3ff3c95f.vercel-dns-016.com` (flattened at the root, "DNS only"), as Flowershow's custom-domain panel gives. The certificate is from Let's Encrypt.
- **`www`:** its A and AAAA records stay proxied, and a page rule `www.openrevolution.net/*` sends a 301 to `https://openrevolution.net/$1`.
- **Mail and other records** are unchanged: Google MX, the Sendinblue SPF and DKIM, the Google and Sendinblue verification TXT records, and `mail.openrevolution.net`.
- **Old host:** the Cloudflare Pages project `openrevolution` is still in the old Cloudflare account and still builds `main` on every push. Those builds fail, which adds a failed "Cloudflare Pages" check to each commit on GitHub. Disconnect or delete the project there when convenient.

## The new setup

- **Site root is the repository root**, so Flowershow needs no "Root directory" setting. `contentExclude` in `config.json` keeps `projects/`, `changelog/`, `brevo-assets/`, `AGENTS.md`, `CLAUDE.md`, `README.md` and the dot folders off the site. Anything else added to the repository is published. (`README.md` would also compete with `index.md` for the home page.)
- Site settings are in `config.json`, styling in `custom.css`, the footer in `_footer.html` (Premium).
- Not public today, so excluded: `full-summary.md` (committed locally, never deployed) and `SCRATCH.md`. `/content` is excluded too, because an untracked `content/SCRATCH.md` stays behind in the main checkout after the merge. To publish the summary, remove its line from `contentExclude`.

## Cutover, as done

1. Merged the port into `main` and pushed (`b29212e`). The Pages build failed, as expected, and the old site stayed up.
2. Created the Flowershow site from `open-revolution/openrevolution`, branch `main`, root directory empty; Rufus put it on Premium.
3. Added `openrevolution.net` as the custom domain in Flowershow.
4. Rufus moved the zone to the Life Itself Cloudflare account. The move dropped the link to the Pages project, so the site returned 403 until the DNS change.
5. Set `@` to the CNAME above, removed the two old AAAA records for `@`, and added the `www` page rule (the old `www` redirect was lost in the move). Records before the change: `@` and `www` were each two proxied A records and two proxied AAAA records.
6. Ran the URL check on `https://openrevolution.net` (below).

## Rollback

The old site can't come back simply: its Pages project is in another Cloudflare account and its app code was removed (last present at `758c869`). To roll back, build `758c869` and deploy it to a Pages project in the Life Itself account, then point `@` at it.

## URL check (2026-12-08, repeated on 2026-12-09)

Every public URL on the live site was requested: 78 pages and 70 files returned 200, and each has a file at the same path in the repository. Every page was also rendered through Flowershow's own Markdown pipeline (local source, `fd5594db`) and compared with the live HTML: text, links, heading anchors, images and embeds match, apart from the changes listed here. The home, Diginomics, Get Involved and FAQ pages were checked at 1280px and 375px in a local mock using Flowershow's theme CSS.

**On the preview:** 148 of the 152 paths checked return 200, and files match live in size, including the PDF and ePub. The other four are `/search.json` and two `/_flowershow/*` files (old app parts) and `/full-summary` (excluded; 404 on live too). `/faq/` and `/news/` work with the trailing slash. After the move to the repository root, `projects/` pages and their `.md` files, `AGENTS.md`, `README.md`, `.beads/` and `brevo-assets/` were requested and all return 404, so `contentExclude` works (tested with the `fl` CLI; repeat it on the GitHub-connected site). No page in the sitemap scrolls sideways at 375px. News, the A-Z index, author photos, Mermaid diagrams, the mobile menu and the sign-up form embeds were checked by eye.

**On `openrevolution.net` (2026-12-09):** the same 148 of 152 paths return 200 with the same sizes, and the same four do not. The sitemap lists the same 81 pages as the preview. `projects/`, `AGENTS.md`, `README.md`, `.beads/` and `brevo-assets/` return 404 on the GitHub-connected site too. `/news/index`, `/notes/index` and `/faqs` redirect. The custom footer and favicon show.

**Broken on the live site too:** the `/newsletter` form (its Sendinblue address returns 404) and, on 2026-12-08, the Donorbox embed on `/pay-what-feels-right` (503, "Offline for maintenance"). Both are ported as they are.

Redirects added: `/news/index`, `/notes/index`, and `/faqs` (a dead link on the Get Involved page) to `/faq`.

<details><summary>Pages checked</summary>

- `/`
- `/_all`
- `/contact`
- `/design-digital-business-models`
- `/diginomics`
- `/events`
- `/faq`
- `/first-copy`
- `/guide`
- `/inequality`
- `/kronos-effect`
- `/library`
- `/make-it-happen`
- `/news`
- `/news/2018-06-12-the-open-revolution-vital-struggle-of-open-vs-closed`
- `/news/2018-06-18-interview-with-rufus-pollock`
- `/news/2018-06-21-intellectual-property-as-theft`
- `/news/2018-07-04-the-monopolists-are-happy`
- `/news/2018-07-10-open-data-conference-in-zurich`
- `/news/2018-07-31-facebook-and-google-need-fewer-controls-not-more`
- `/news/2018-08-01-interview-in-the-economists-babbage-podcast`
- `/news/diane-coyle-review-of-open-revolution`
- `/news/information-coops`
- `/news/matrix-new-vector-real-time-chat-open-decentralized`
- `/news/open-revolution-to-diginomics`
- `/news/talk-open-research-week-2021-open-revolution`
- `/news/tedx-tech-hidden-cause-of-inequality-rufus-pollock-2018`
- `/newsletter`
- `/notes`
- `/notes/a-cloud-future`
- `/notes/art-and-ip-problems`
- `/notes/background-bread`
- `/notes/brainstorm-jan-22`
- `/notes/commons-peer-production`
- `/notes/comparing-models`
- `/notes/complementary-goods`
- `/notes/concepts`
- `/notes/conditional-revenue`
- `/notes/could-we-fund-information-goods-via-open-business-models-probably-not`
- `/notes/digital-ecosystem`
- `/notes/digital-goods-are-different`
- `/notes/drug-spending`
- `/notes/economist-2015-time-to-fix-patents`
- `/notes/escience-recommendations-20170801`
- `/notes/framework`
- `/notes/gov-funding-of-open`
- `/notes/hepatitis-c`
- `/notes/inequality`
- `/notes/inequality-at-davos-2019-with-rutger-brennan`
- `/notes/is-funding-only-by-open-business-models-feasible`
- `/notes/markets-information-goods-and-fundamental-theorem-of-welfare-economics`
- `/notes/mechanisms-bread`
- `/notes/medical-innovation-convention`
- `/notes/medical-research-and-development-cost`
- `/notes/open-information-funds-strategy-first-thoughts`
- `/notes/open-revolution-comms`
- `/notes/open-source-does-not-work`
- `/notes/open-world`
- `/notes/open-world-manifesto`
- `/notes/paul-romer-tax-on-big-tech-for-fake-news-2019`
- `/notes/printing-press-adoption-rates`
- `/notes/private-monopoly`
- `/notes/research`
- `/notes/sandstorm-shutting-down`
- `/notes/summary-past-work`
- `/notes/three-ages-agriculture-industrial-information`
- `/notes/upfront-public-funded`
- `/notes/venture-capital-is-dominated-by-a-few-firms-platformnomics`
- `/notes/why-diginomics`
- `/notes/why-the-commons-analogy-should-be-used-sparingly`
- `/pay-what-feels-right`
- `/people/rufus-pollock`
- `/people/theo-cox`
- `/platformnomics`
- `/press`
- `/preview`
- `/remuneration-rights`
- `/thank-you-for-subscribing`

</details>

## Not ported, or different

- `/search.json` and `/_flowershow/*` are gone: they were parts of the old app. The grey placeholder photo beside outside authors (such as "bbc") goes with them.
- `/news` shows all posts at once instead of ten and a "Show more" button. It still includes the `notes/` pages marked `type: Blog`.
- The tables of contents on FAQ, Press, Preview and Platformnomics were generated at build time. They are now plain lists, so update them when headings change.
- Cloudflare hides email addresses from scrapers today. That stops while the domain is "DNS only".
- Fixed in passing: two notes whose broken frontmatter showed as text, dollar amounts swallowed as maths in two notes, and one dead link in `notes/comparing-models`.
- Dead before and left alone: `/book/`, `/technopoly/`, `/imed`, the "Download the book" anchor on Get Involved, and wiki links to notes that were never written.
