---
title: Flowershow Cloud migration — cutover note
type: note
created: '2026-12-08'
---

# Flowershow Cloud migration — cutover note

The port is on branch `claude/flowershow-cloud-9a0f46`. A preview is at https://openrevolution-preview-rufuspollock.flowershow.me (published from the repository root with the `fl` CLI, Free plan). The live site is untouched. Task: `openrev-ly4.1`.

## Hosting today

- Cloudflare Pages, project `openrevolution`: `openrevolution.pages.dev` serves byte-for-byte the same home page as `openrevolution.net`. It is a static export of the old Next.js app and matches the current `origin/main`.
- DNS is also on Cloudflare (`jeff` and `jessica.ns.cloudflare.com`). `www` gets a 301 to the bare domain.
- How Pages deploys (Git integration or direct upload) is not confirmed: it needs a look in the Cloudflare dashboard. If it builds from `main`, the build will fail once this branch is merged because the app is gone; Pages keeps serving the last good deployment, so the live site should stay as it is until DNS changes.

## The new setup

- **Site root is the repository root**, so Flowershow needs no "Root directory" setting. `contentExclude` in `config.json` keeps `projects/`, `changelog/`, `brevo-assets/`, `AGENTS.md`, `CLAUDE.md`, `README.md` and the dot folders off the site. Anything else added to the repository is published. (`README.md` would also compete with `index.md` for the home page.)
- Site settings are in `config.json`, styling in `custom.css`, the footer in `_footer.html` (Premium).
- Not public today, so excluded: `full-summary.md` (committed locally, never deployed) and `SCRATCH.md`. `/content` is excluded too, because an untracked `content/SCRATCH.md` stays behind in the main checkout after the merge. To publish the summary, remove its line from `contentExclude`.

## Cutover

1. In the Cloudflare dashboard, open Workers & Pages → `openrevolution` and note the last good deployment and whether it builds from Git. Pause automatic deployments if it does.
2. Merge the branch into `main` and push.
3. In Flowershow, create a site from `open-revolution/openrevolution`, branch `main`, with the root directory left empty, and put it on Premium. Check it on its `flowershow.me` address.
4. In the site's Settings → Access → Custom Domain, add `openrevolution.net`. Add the TXT record if Flowershow asks for one.
5. In Cloudflare, remove `openrevolution.net` from the Pages project's custom domains, then set the `@` record to the A record Flowershow shows. Write down the old record first. Use "DNS only" until the certificate is issued. Leave the MX and TXT records alone, and keep the `www` redirect (its own record stays proxied).
6. Run the URL check below against `https://openrevolution.net`.

## Rollback

Delete the new `@` record and add `openrevolution.net` back under the Pages project's custom domains, which restores the old record. Keep the Pages project for at least a month. The old app code is in Git history, last present at `758c869`.

## URL check (2026-12-08)

Every public URL on the live site was requested: 78 pages and 70 files returned 200, and each has a file at the same path in the repository. Every page was also rendered through Flowershow's own Markdown pipeline (local source, `fd5594db`) and compared with the live HTML: text, links, heading anchors, images and embeds match, apart from the changes listed here. The home, Diginomics, Get Involved and FAQ pages were checked at 1280px and 375px in a local mock using Flowershow's theme CSS.

**On the preview:** 148 of the 152 paths checked return 200, and files match live in size, including the PDF and ePub. The other four are `/search.json` and two `/_flowershow/*` files (old app parts) and `/full-summary` (excluded; 404 on live too). `/faq/` and `/news/` work with the trailing slash. After the move to the repository root, `projects/` pages and their `.md` files, `AGENTS.md`, `README.md`, `.beads/` and `brevo-assets/` were requested and all return 404, so `contentExclude` works (tested with the `fl` CLI; repeat it on the GitHub-connected site). No page in the sitemap scrolls sideways at 375px. News, the A-Z index, author photos, Mermaid diagrams, the mobile menu and the sign-up form embeds were checked by eye.

**Still to check once the site is on Premium:** the custom footer and the favicon, which the Free plan ignores.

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
