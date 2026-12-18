# mjlcollective.com

The home page pairs the original MJL monogram with six website projects.
Visitors can use the arrows, their keyboard or a swipe to change the screen.
Each project links to its case study or the client’s website.

## Editing

Run `python3 tools/render_site.py` from the repository root and commit the
regenerated HTML. The renderer uses the following files.

- `tools/render_site.py` holds the case studies, project links in `WORK_GRID`,
  capabilities, client logos, audience pages and contact page.
- `tools/studio.py` sets the six homepage features and project categories.
  A project without a custom cover falls back to its entry in `WORK_GRID`.
- `tools/partials/` holds the navigation, homepage and footer.
- `assets/studio/` holds the studio stills, CSS and
  interactions. Shared styles and existing page behavior are in
  `assets/site.css` and `assets/site.js`. Bump `V` in the renderer on changes
  to cached styles and scripts.
- `assets/shots/` contains client imagery and responsive device previews.

The renderer rewraps the legal pages without editing their policy text.
The `tools/` directory is excluded from Vercel deployments.

## Images and type

The two AI-generated desk settings in `assets/studio/` are backdrops for real
website captures from `assets/shots/`. The capture is an HTML image on top of
the laptop display. Set its position for both image ratios in `studio.css` if
the backdrop changes. The current screen order lives in `tools/studio.py`.

The stills for ABC Styling, Denise Mercedes and Aspen come from the clients’
public sites. The Marie McCool photograph and all logo files come from MJL’s
existing site. The page uses the existing Instrument fonts.

## Deploying

Git deployments are enabled in `vercel.json`. The Vercel project
`mjl-collective` is linked to this repository and its production branch is
`main`: pushes to `main` deploy to mjlcollective.com, and pushes to any other
branch create preview deployments.

## Pages

- `/` home, `/work`, `/capabilities`, `/about`, `/contact`, case studies under `/work/<slug>`, `/privacy`, `/terms`, and `404.html`.
- `/services` redirects to `/capabilities`. `/partners` redirects to `/work`. `/businesses`, `/creators`, `/athletes`, and `/musicians` are audience pitches.
- `/clients` is rewritten to the client portal app (`vercel.json`). Don't remove that rewrite.
- The Work index includes six case studies and nine links to client or concept sites. The homepage begins with ABC Styling.
- The site preview form supports businesses, creators, athletes, musicians and a general work category.

## Brand

The original logo files remain in `brand/`. The homepage uses
`assets/monogram.svg`. The existing email mark, social card and favicons are unchanged.

`logo-directions.html` is the comparison page the mark was chosen from. It is
listed in `.vercelignore` and is not deployed.

## Contact form

`api/contact.js` is a Vercel serverless function ported from the previous
Next.js site. It validates the submission, drops honeypot hits, and sends
two emails through Resend: a notification to Mitchell (reply-to set to the
visitor) and a branded confirmation to the visitor. It needs the
`RESEND_API_KEY` environment variable in the Vercel project; without it the
function returns a 500 and the form shows the "email me directly" fallback.
