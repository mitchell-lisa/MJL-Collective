# Review

For Mitchell. The short version is at the top. The rest is the audit.

## Read this first

Preview and pull request links are in the pull request description. This file is the record in the repo.

Top changes:

1. The site now says what MJL does: digital, growth, and partnerships. Each service has its own URL.
2. Work is a real index. ABC Styling leads. Loftus links to loftusconstruction.com, with new desktop and phone captures. The old concept preview is gone.
3. Creators has three equal paths: a site, an audience, and commercial outreach. A campaign is not promised.
4. One inquiry form. A link can preselect the audience and the interest. It still goes through Resend to the same inbox.
5. The navigation dropdowns can be used with a mouse, the keyboard, and a finger.

Open decisions are at the bottom.

## Positioning

MJL Collective is an independent digital and strategic studio. The practice is digital presence, audience development, and commercial partnerships. Mitchell Lisa stays on the work. The studio does not pretend to be larger than it is.

Voice rule: "I" when Mitchell is in the sentence (the reply, the conversation, the responsibility). "MJL" when the sentence is what the studio does. The nav label "Who we work with" is the one exception, because that is the name of the menu.

Legal name, kept from the existing legal pages: Lets Link LLC, doing business as MJL Collective.

## What was wrong

The live site (checked 9 December 2026) still reads as a website studio with four audience tiles. Email, newsletters, and partnerships are easy to miss. The Work menu items could not be clicked reliably, because the submenu sat in a gap the pointer had to cross. The homepage repeated the four audiences as tiles directly under the same four photographs. Loftus was linked to a Vercel concept preview, and the picture was not the live site. `/work` was the same kind of page as the landing page. `/partners` used the word partners for clients. `tools/build.py` is behind the HTML and once wrote the legal name as "MJL Collective LLC". The deployed source is the HTML. Canonicals pointed at mjlcollective.com, which redirects to www. There is no analytics script. The cookie policy says the public site does not use analytics.

## Information architecture

Disciplines, what MJL does:

- Digital: websites, creator websites, brand identity, ongoing management
- Growth: email, managed newsletters, affiliate commerce
- Partnerships: brand partnership management

Audiences, who it is for:

- Businesses, Creators, Athletes, Musicians, Agencies and management

Nav: Work, Services, Who we work with, About, Contact. Client login stays in the bar, quieter than the rest.

`/partners` stays at that URL so old links work. The page is titled Clients. Dorothy's Flower Shop is marked as an MJL venture. Brand partnership work is `/services/partnerships`, not a list of clients.

Case studies: `/work/abc-styling`, `/work/loftus`, `/work/miranda-parker`, `/work/marie-mccool`, `/work/denise-mercedes`, `/work/arden`.

The portal routes, rewrites, and auth were not touched. `/clients` still rewrites to the portal app.

## Design

Palette restored to the brand: poured `#2B2825`, ink `#1C1A17`, plaster `#F4F0E9`, cement `#EBE6DC`, mortar `#D5CEC2`, secondary ink `#565047`. Headlines are Instrument Serif regular only. UI is Instrument Sans. Body is Source Serif 4. Buttons are square. Dividers are hairlines. Screenshots are flat, not in device frames. The wordmark, monogram, and favicon files are the existing ones.

## Performance

Lighthouse lab, same tool on the production site and on this build. INP is not in a lab run. Total blocking time is the lab stand-in. It was 0 ms in every run.

| | Performance | Accessibility | LCP | FCP | TBT | CLS |
| --- | --- | --- | --- | --- | --- | --- |
| Production, mobile | 84 | 98 | 4.5 s | 0.9 s | 0 ms | 0 |
| This build, mobile | 86 | 100 | 4.3 s | 0.9 s | 0 ms | 0 |
| Production, desktop | 99 | 98 | 0.9 s | 0.3 s | 0 ms | 0 |
| This build, desktop | 100 | 99 | 0.8 s | 0.2 s | 0 ms | 0 |

Mobile LCP is the first audience photograph. Lighthouse throttles that paint, so the number barely moved. The image is no longer lazy-loaded, a smaller file is offered, and it is preloaded. Desktop accessibility was measured before a later alt-text fix. The later mobile run scored 100. This is not a claim of full WCAG certification.

## Accessibility, what was checked

Skip link, one h1 per page, labels on the form, focus outlines, menu buttons with names, submenu links reachable by arrow keys and by touch, no horizontal overflow at 360, 390, 430, 768, 1024, 1280, 1440, and 1920. Reduced motion removes the menu fade. Contrast of ink and secondary ink on plaster, and plaster on poured, is in the AA range for the sizes used. Not tested on a physical iPhone. Chrome was the browser.

## Analytics

Nothing is installed, and the cookie policy says the public site does not use any. I did not add a tracker. Inquiry subjects now include the interests, so the inbox can be sorted without a new tool.

## Unresolved

- Only one Miranda Parker issue is in the asset library: What I Wore, October 28 to 31. The case study uses that issue. A second issue is not invented.
- Loftus desktop and phone were captured fresh from loftusconstruction.com on 9 December 2026. Other client screenshots are the existing library.
- mariemccool.com and denisemmercedes.com still include a line that calls the site a concept. They are presented as flagships because that is how this brief names them. Their sites were not edited.
- Musician work is one site, Aspen. The page says the practice is early.
- The partnerships page does not list a completed campaign. None was verified.

## Decisions for Mitchell

1. Clients stays at `/partners`, with the title Clients. Say if you want a different URL.
2. No prices on the site. I am not proposing a number. If you want a private range for conversations, set it yourself. I would keep it off the website.
3. Confirm that Marie and Denise should stay on the public work list while their sites still say "concept."
4. Confirm the voice rule above.
5. If you later want traffic numbers, the cookie policy has to change first.
