# mjlcollective.com

Static site for MJL Collective. The design puts the client work first: real
screenshots of the client sites, desktop and phone, laid out like a magazine
spread, on MJL's own palette (poured dark, plaster, cement, mortar, ink) with
the lockup set large in the footer. No accent color: the client sites bring the
color.

## Editing

The HTML files are what Vercel deploys. `tools/render.py` writes them. Edit
copy in `tools/bodies.py`, and the shared head, navigation, and footer in
`tools/chrome.py`. Then run

    python3 tools/render.py

and commit the regenerated HTML. Do not hand-edit the marketing pages. The
next render replaces them.

`tools/build.py` is retired. It is behind these pages, and it once wrote the
wrong legal name. Running it exits without writing files.

Privacy, terms, cookies, accessibility, and SMS alerts keep their legal
bodies in those HTML files. Render refreshes only the chrome around them.
Edit that legal copy on purpose. It is there for the Twilio SMS registration.

`tools/` is in `.vercelignore` and is not deployed.

Bump `V` in `tools/chrome.py` when `assets/site.css` or `assets/site.js`
changes, so phones do not keep a cached stylesheet.

## Type and color

Headlines are Instrument Serif, regular, and only that. Do not pair a headline
with an italic or a second face. Instrument Sans is for navigation, labels, and
buttons. Source Serif 4 is for anything you read. All three are self-hosted in
`assets/fonts/`.

Palette, on every page: poured `#2b2825`, ink `#1c1a17`, plaster `#f4f0e9`,
cement `#ebe6dc`, mortar `#d5cec2`, secondary ink `#565047`. No accent color.
Client work brings the color. There is no public pricing.

## Screenshots of client work

`assets/shots/` holds the client screenshots. Loftus uses
`loftus-prod-d-1440.webp` and `loftus-prod-p-390.webp`, captured from the
live site at loftusconstruction.com. Do not put the old concept preview back
on the site. When a client site changes, retake that shot. The favicon is the
original file. Do not redraw it.

## Deploying

Git deployments are enabled in `vercel.json`. The Vercel project
`mjl-collective` is linked to this repository and its production branch is
`main`: pushes to `main` deploy to mjlcollective.com, and pushes to any other
branch create preview deployments.

## Pages

- `/` home, `/work`, `/who`, `/businesses`, `/creators`, `/athletes`, `/musicians`, `/agencies`
- `/services` and `/services/websites`, `/creator-websites`, `/brand-identity`, `/email`, `/newsletters`, `/affiliate`, `/partnerships`, `/ongoing`
- Case studies: `/work/abc-styling`, `/work/loftus`, `/work/miranda-parker`, `/work/marie-mccool`, `/work/denise-mercedes`, `/work/arden`
- `/about`, `/contact`, `/partners` (the client list; the visible name is Clients)
- `/privacy`, `/terms`, `/cookies`, `/accessibility`, `/sms-alerts`, `404.html`
- `/clients` is rewritten to the client portal (`vercel.json`). Do not remove that rewrite or change portal auth.

## Voice

"I" when the sentence is Mitchell doing the work: the reply, the conversation, the responsibility. "MJL" when the sentence is what the studio does. The nav label "Who we work with" is the exception. No public prices, no invented results.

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

`api/contact.js` validates the inquiry, drops honeypot hits, rate limits by
IP, and sends two emails through Resend: a notification to Mitchell (reply-to
set to the visitor, subject tagged with the interests) and a confirmation to
the visitor. There is no separate CRM. It needs `RESEND_API_KEY` in the
Vercel project. Without it the function returns a 500 and the form shows the
email fallback. Deep links such as `/contact?audience=creator&interest=newsletters`
preselect the form. A free website preview is one interest, not its own product.
