# Open Revolution

Source for https://openrevolution.net.

## Projects

Project records, plans and working notes live in `projects/`, one folder per project. `contentExclude` in `config.json` keeps that folder off the Flowershow site; keep it there. This repository is public on GitHub, so put nothing private in it.

## Tasks

Tasks live only in Beads (`bd ready`, `bd show <id>`), never in Markdown lists. Run `bd dolt pull` after `git pull`. `git push` also pushes Beads through the pre-push hook; `bd dolt push` is the manual fallback.

## Pushing

Pushing to `main` may deploy the live site. Ask Rufus first until the move to Flowershow Cloud is finished.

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
