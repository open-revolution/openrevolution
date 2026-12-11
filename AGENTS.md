# Open Revolution

Source for https://openrevolution.net.

## Site

The site is published by Flowershow Cloud from the repository root. Settings are in `config.json`, styles in `custom.css`, the footer in `_footer.html`. Every new file is published unless `contentExclude` in `config.json` covers it, so add non-site files and folders there. Blog posts (in `blog/`; old `/news/...` addresses redirect) need `type: Blog`, `layout: post` and a `date`. Moving from the old host: `projects/2026-site-upgrade/flowershow-migration.md`.

## Projects

Project records, plans and working notes live in `projects/`, one folder per project. `contentExclude` keeps it off the site; leave that entry in place. This repository is public on GitHub, so put nothing private in it.

## Tasks

Tasks live only in Beads (`bd ready`, `bd show <id>`), never in Markdown lists. Run `bd dolt pull` after `git pull`. `git push` also pushes Beads through the pre-push hook; `bd dolt push` is the manual fallback.

## Pushing

Pushing to `main` publishes the live site: Flowershow Cloud syncs from GitHub `main` within a minute or two.

## Changelog

At session end, only log new features or significant reader-facing changes
(behaviour, fixes to materially broken functionality, or public content).
Skip polish, tidying, and small fixes as standalone entries; include them only
as supporting detail in a larger feature or release announcement that qualifies
on its own. Planning/research/design must itself be a significant public
deliverable. When unsure, skip.

Use `changelog/YYYY-MM-DD-slug.md` with `date`/`title`/`promote` frontmatter:
a plain-text title, one or two reader-facing sentences, a live link where
available, and consider a screenshot for visual work. Substantial announcements
can use paragraphs or bullets. Omit internal implementation detail. For the
first entry or when the format is unclear, fetch and follow
https://raw.githubusercontent.com/life-itself/changelog/main/CONVENTION.md
