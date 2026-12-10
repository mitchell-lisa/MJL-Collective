# Site audit, 10 December 2026

Preview branch only. Reviewed at 1440px and 390px. The fixes below were applied on the preview branch and checked again at 1440px and 390px.

## Status

- `/creators`. Done. Headline, subline, one photo on the site column, the letter on the email column, one link each, and the partnerships line.
- Service pages. Done. The bare label lists are gone. Each page has one image and the project name, except partnerships, which stays text only because there is no real campaign capture.
- `/work`. Done. Wide top crops and one short line under each name.
- `/partners`. Done. Each logo has its own box. Empty tan cells are gone.
- Athletes, musicians, agencies. Done. The opening line says what the page is, and the photo sits closer to the buttons.
- Homepage Digital, Growth, Partnerships. Done. Short list, same three links.
- Homepage selected work. Done. Miranda is the letter, with the inbox chrome cropped out. ABC and Loftus stay the top of the live sites.
- Homepage client row. Done. The row stays paused until it is fully on screen. Logos, order, and the line "People I work with." are unchanged.
- `/who`. Done. One line under the headline.
- `/about`. Done. Photo and paragraph in one row, buttons under the paragraph.
- `/services` packages. Done. Packages sit above the list, with "See packages" under the headline. Still "Price on request."
- Links. Done. Secondary links are a normal underline. On a phone they stack.
- Case studies. Done. Facts are one line under the headline. ABC and Arden phones are the top of the same site. Miranda is the letter once, full width, because there is no separate phone capture of that letter without the mail app.
- Homepage photos and cards. Not changed. The original top half stays as it is.
- `/contact`. Done. The aside sits under the form. Fields are the same.
- `404.html`. Done. Copy unchanged. The designed page is the file Vercel serves for a missing URL.
- Footer. Done. The legal name is on its own line. Privacy, Terms, Cookies, Accessibility, and SMS Alerts are on the next.

The portal, legal page copy, Stripe, and Mercury were not touched.

## Top 10

1. `/creators` is a headline, one vague line, and three text columns. No pictures. The last column sounds like a warning.
2. Service pages (`/services/websites` and the rest) are single words with no sentences, then screenshots that do not line up with those words.
3. `/work` thumbnails are short strips. ABC is a sliver, Miranda is a mail window, Marie is a corner of the name.
4. `/partners` leaves empty tan boxes in the logo grid wherever a row is not full.
5. Athletes, musicians, and agencies open by saying what MJL does not do.
6. `/who` is only five names. It repeats the menu and then stops.
7. `/about` drops the photo and the two buttons into a wide empty band.
8. Text links use a short rule under the words. Next to the black button, and next to each other, the rules look uneven.
9. On the homepage, Digital, Growth, and Partnerships are three names inside tall empty rows.
10. Miranda’s pictures, on the homepage and on `/work`, show the email app around the letter.

## High

### `/creators`

Problem. "Three paths." does not say who the page is for. "A site, a list you own, or commercial outreach." is vague. There are no pictures, so the page is mostly white. The three link rows use underlines of different lengths. "Commission based. A campaign is not promised. This does not replace a manager." reads as a no.

Fix. Headline: "For creators." Subline: "A site, a weekly email, or brand outreach." Put one photo in each column: ABC Styling, Miranda’s letter, and a plain line for partnerships. One link under each column, same style, same place. Replace the last paragraph with: "MJL reaches out to brands and keeps the thread. If you already have a manager, MJL works with them."

### `/services/websites`, `/services/creator-websites`, `/services/brand-identity`, `/services/email`, `/services/newsletters`, `/services/affiliate`, `/services/partnerships`

Problem. After the intro, the page lists bare labels such as "Structure", "Design and build", and "Launch", with a hairline and no sentence. The project images sit in a loose row that does not belong to those labels. On a phone the same gap remains. The pages feel unfinished.

Fix. Drop the bare labels, or give each one a single plain sentence. Put one image under the intro, full width of the text column, with the project name under it. Same stack on every service page.

### `/work`

Problem. Each row is a 140px tall crop. ABC shows the middle of the homepage. Loftus is a thin band of the hero. Miranda shows the mail app, not the letter. Marie shows only "M4RIE". Desktop and phone both do this. Some lines are a sentence and some are only a domain, so the type does not match.

Fix. Use one image ratio for every row, about 4:3 or a wide 16:9, cropped to the top of that project. Captions in one pattern: name, then one short line, not a raw URL. Suggested lines: "The live construction site." "A weekly letter." "Her name, her photos, a way to write."

### `/partners`

Problem. The logo grid is four columns with a tan gap. Rows that are not full show empty tan blocks (creators, athletes, and again in the business rows). It looks like missing logos.

Fix. Drop the tan grid background. Give each logo its own box. Let the last row end when the logos end, with no empty cell.

### `/athletes`, `/musicians`, `/agencies`

Problem. The first line under the headline is a limit. "MJL does not represent her." "This part of the practice is early." "MJL does not replace the manager." A new visitor hears the boundary before the offer. Large empty space sits between the buttons and the photo on desktop.

Fix. Say what the page is, then the limit in one calm clause if it is still needed.

Athletes: "Marie McCool. The site holds the career, the shop, and a place for brands to write."

Musicians: "Aspen, a Miami DJ. The site holds the music and a way to get in touch."

Agencies: "MJL works with the manager on one person or a whole roster."

Pull the photo up under the buttons so the gap goes away.

## Medium

### Homepage, Digital / Growth / Partnerships

Problem. The three names are right, but each row is a tall empty band. On desktop there is a long blank line under each word.

Fix. Keep the three names and the links. Cut the row padding so they read as a short list, not three separate sections.

### Homepage, Selected work

Problem. The three cards now share a shape, which is right. Miranda’s card still shows the mail app chrome and a sliver of the letter. ABC and Loftus show the top of each homepage, which is what we want.

Fix. Crop Miranda to the letter itself, from the title "What I wore" down, with the app frame left out. Keep ABC and Loftus framed on the top of the live homepage.

### Homepage, client logo row

Problem. While scrolling, the moving logos pass under the sticky bar and look cut in half. At rest they are fine.

Fix. Add top padding on that row so the logos clear the bar, or pause the row until it is fully on screen.

### `/who`

Problem. The page is the menu again: five names, hairlines, and a footer. Nothing else.

Fix. Either send "Who we work with" straight to the first audience page, or add one line under the headline: "Businesses, creators, athletes, musicians, and the people who manage them."

### `/about`

Problem. The paragraph is fine. Then a wide empty band, a small photo on the left, and two buttons floating on the right with nothing beside them.

Fix. Put the photo and the paragraph in one row. Put the buttons under the paragraph. On a phone, photo, paragraph, then buttons, with no extra gap.

### `/services` and packages

Problem. The service list is the same tall empty rows as the homepage. Packages (Basic, Mid, Full, Price on request) sit at the bottom, so they are easy to miss. "Price on request" is clear and should stay. No dollar amounts are invented.

Fix. Tighten the list. Move Packages above the long list, or add a text link under the Services headline: "See packages."

### Links across the site

Problem. The black button is consistent. The second action is a text link with a rule under it. On `/creators` those rules sit in a row and stop at different widths. On other pages the rule and the button do not share a baseline.

Fix. Keep one black button per page for the main action. Make every other link the same: words with one underline, no extra rule, same size, stacked under the sentence on small screens.

### Case studies

Problem. ABC, Loftus, Marie, Denise, and Arden open well: headline, one paragraph, live link, then the picture. The phone picture on ABC is a small second crop of a different part of the site, stuck at the right edge. Facts (client, industry) sit under the picture with no heading, so they read as leftovers.

Fix. Show desktop and phone as the same page, top of the site, phone on the right at a set width. Put the facts in one line under the headline: "Client. Industry. What we did."

## Low

### Homepage, four photos and four cards

Problem. The photos already say Businesses, Creators, Athletes, Musicians. The cards below say it again. This is the live opening, so it should stay unless Mitchell wants it tighter.

Fix. Only if he asks: keep the photos, shorten the cards to the four lines he already likes, and do not add a third set.

### `/contact`

Problem. The form is clear. The aside ("Email", "Already a client?") sits high, so on desktop there is empty space under it. On a phone it stacks cleanly. Nothing is broken.

Fix. Leave the fields. Move the aside up to align with the headline, or drop it under the form on desktop too.

### `404.html`

Problem. The designed page says "That page is not here." and offers Home, Work, and Contact. That is enough. This audit’s local server shows its own error page instead. That is the server, not the site.

Fix. None on the copy. Confirm the preview’s missing URL uses `404.html`.

### Footer

Problem. "Lets Link LLC, doing business as MJL Collective" and the legal links share one row and feel cramped at 1440px.

Fix. Put the legal name on its own line. Keep Privacy, Terms, Cookies, Accessibility, and SMS Alerts on the next line.

## Checked and fine

No horizontal overflow at 1440 or 390 on the pages above. Internal links in the nav, work list, and service list resolve. Loftus points at loftusconstruction.com, not the old concept preview. No page states a client’s earnings. The portal routes were not opened and were not changed. Packages do not invent prices.
