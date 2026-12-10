# Moving iMed into openrevolution.net

imedproject.org (a Hugo site, 2017-18) now lives at `/imed`, every old address kept, and the old domain 301s to it. Done 2026-12-10. The general method is the `moving-a-site-to-flowershow` skill in rufuspollock/skills; this folder is the worked example.

- `mirror.py`: fetch every sitemap path from the live site, to check against afterwards.
- `imed2md.py`: convert the Hugo source to Markdown pages at the same paths under `/imed`: links rewritten, headings demoted, list pages (FAQ, proposals, blog) generated, a breadcrumb on each page.
- Home page: `imed/index.md` with `layout: plain`, raw HTML and a `<style>` block whose selectors start `#mdxpage` so they beat the site CSS.
- Redirect: Cloudflare redirect rule on the imedproject.org zone, all requests, `concat("https://openrevolution.net/imed", http.request.uri.path)`, query string kept, 301.
- Check: all 201 old addresses (198 sitemap paths, 2 PDFs, the CSV) end at 200 through the old domain.
