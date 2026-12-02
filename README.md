# mjlcollective.com

Static site for MJL Collective. The design puts the client work first: real
screenshots, shown whole, on MJL's own palette (poured dark, plaster, cement,
mortar, ink). The glass-block photograph appears once, on the home page. The
lockup appears once in the footer. No accent color: the client sites bring the
color. Each photograph is used once.

## Editing

The live HTML is edited by hand. Do not run `tools/build.py`. It is an older
generator and would overwrite these pages. Privacy and Terms bodies are also
stored in `tools/content/` for reference. Edit those legal pages only on
purpose (they are part of the Twilio SMS registration). `tools/` is listed in
`.vercelignore` and is not deployed.

The stylesheet and script are cache-busted with a query on the link in each
page (`?v=`). Bump that query when `assets/site.css` or `assets/site.js` changes.

## Type and color

- Instrument Serif for headlines. Not italic, and not a script.
- Instrument Sans for nav, buttons, and captions.
- Source Serif 4 for anything you read.
- All three are self-hosted in `assets/fonts/`.
- Palette: poured `#231f1c`, ink `#1c1a17`, plaster `#f4f0e9`, cement `#ebe4d8`,
  mortar `#d4cdc1`, ink 2 `#5e584f`.

## Screenshots of client work

`assets/shots/` holds one webp per screenshot (desktop 1600x1000, phone
600x1298), each used exactly once across the site. When a client site changes,
retake that shot rather than reusing another one.

## Deploying

Git deployments are enabled in `vercel.json`. The Vercel project
`mjl-collective` is linked to this repository and its production branch is
`main`: pushes to `main` deploy to mjlcollective.com, and pushes to any other
branch create preview deployments.

## Pages

- `/` home, `/work`, `/businesses`, `/creators`, `/athletes`, `/musicians`, `/partners`, `/services`, `/about`, `/contact`, `/privacy`, `/terms`, `/cookies`, `/accessibility`, `/sms-alerts`, and `404.html`.
- `/clients` is rewritten to the client portal app (`vercel.json`). Don't remove that rewrite.
- The homepage marquee and `/partners` list the same people. Those logos do not also sit on `/creators` or `/businesses`. The weekly email lives on `/creators`.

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
