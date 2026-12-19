# MJL Collective

The public site uses static HTML. Run `python3 tools/render_site.py` from the repository root after editing the catalog, templates or policy content. Commit the generated pages and sitemap with those changes.

- Edit the project catalog and services in `tools/render_site.py`. The order in WORK_GRID determines the order in Work.
- Edit the page templates, audience text and case descriptions in `tools/edition.py`. Each published project needs a NOTES entry using its WORK_GRID key. Keep the photo filenames and project addresses in sync with the catalog.
- The five current policy bodies live in `tools/edition-policy/`. The renderer preserves their contents and supplies the shared navigation.
- Styles and behavior are in `assets/edition.css` and `assets/edition.js`. Bump VERSION in the template when these change.
- The gallery, audience links and inquiry forms are part of the real pages. The private design review uses draft mode. The Vercel build posts to the existing `/api/contact` endpoint, including preview requests.
- Preserve `/clients` and its subpaths in the Vercel rewrite. Existing clean links, including `/services` and `/partners`, use the Vercel routing rules.

## Brand

`brand/` holds the logo: SVG for the lockup and the monogram, in ink and in
white, plus PNG exports on white and on ink. `brand/README.md` states the
palette, the typeface, the minimum sizes and the clear space. Every site asset
in `assets/` (the header mark, the favicon, the touch icon, the social card and
the email mark) is generated from the same geometry, so regenerate them
together rather than editing one by hand.

`logo-directions.html` is the comparison page the mark was chosen from. It is
listed in `.vercelignore` and is not deployed.

## Contact form

`api/contact.js` is a Vercel serverless function ported from the previous
Next.js site. It validates the submission, drops honeypot hits, and sends
two emails through Resend: a notification to Mitchell (reply-to set to the
visitor) and a branded confirmation to the visitor. It needs the
`RESEND_API_KEY` environment variable in the Vercel project; without it the
function returns a 500 and the form shows the "email me directly" fallback.
