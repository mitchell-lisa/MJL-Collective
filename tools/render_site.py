#!/usr/bin/env python3
"""Generate the public MJL Collective pages.

Edit WORK, CAPABILITIES, or ALSO, then run from the repo root:

    python3 tools/render_site.py

A published client with a slug gets /work/<slug>. An upcoming client is listed
under Upcoming and does not get a page. Leave images empty until the work is
approved for public release. tools/ is not deployed.
"""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://mjlcollective.com"
V = "20261217j"
LOCK = "/assets/lockup-ink.svg?v=m11"
EMAIL = "mitchell@mjlcollective.com"

# status: "published" builds a case study. "upcoming" is named only, with no page and no images.
WORK = [
    {
        "slug": "annie-culbertson",
        "name": "Annie Culbertson",
        "summary": "Digital experience and website development.",
        "blurb": "A website for ABC Styling, with a lookbook and a menu of styling services.",
        "client": "Annie Culbertson is the stylist behind ABC Styling. The site is anniebculbertson.com.",
        "opportunity": "A site for the looks and the services.",
        "involvement": "We designed and built the digital experience.",
        "holds": "The site holds a lookbook of styled looks and a menu of styling services. The home page places Annie in a black coat beside the ABC Styling wordmark, with services set on oxblood. On a phone, the site opens on Annie in a black cape and the offer of 8 to 10 new looks from your own closet.",
        "url": "https://www.anniebculbertson.com",
        "url_label": "See the site",
        "shots": "annie",
        "extra": "annie-lookbook",
        "extra_note": "The lookbook, and the home page on a phone.",
        "status": "published",
        "disciplines": ["digital"],
    },
    {
        "slug": "denise-mercedes",
        "name": "Denise Mercedes",
        "summary": "Digital experience, website development, and weekly email infrastructure.",
        "blurb": "A website with shoppable looks, and the weekly email that runs beside it.",
        "client": "Denise Mercedes. The site is denisemmercedes.com.",
        "opportunity": "A site, a way to shop the looks, and a weekly email.",
        "involvement": "We built the site and the weekly email infrastructure that runs with it.",
        "holds": "The home page shows Denise in an olive dress on a city street at night, beside her name, with Shop my looks. The weekly email is part of the same infrastructure.",
        "url": "https://www.denisemmercedes.com",
        "url_label": "See the site",
        "shots": "denise",
        "extra": None,
        "extra_note": "",
        "status": "published",
        "disciplines": ["digital", "email"],
    },
    {
        "slug": "miranda-parker",
        "name": "Miranda Parker",
        "summary": "Ongoing strategy and production of her weekly shoppable email newsletter.",
        "blurb": "A weekly shoppable newsletter, planned and produced as an ongoing engagement.",
        "client": "Miranda Parker.",
        "opportunity": "A weekly shoppable email, carried as an ongoing engagement.",
        "involvement": "We handle the strategy and the production of the newsletter, week by week.",
        "holds": "What I Wore, issue 07, opens with a letter about jeans and continues through shoppable looks, including flares styled three ways and a retro outfit. The same email is built for the desktop and the phone.",
        "campaign": {
            "desktop": "/assets/shots/miranda-wore-d.webp",
            "phone": "/assets/shots/miranda-wore-p.webp",
            "desktop_alt": "Miranda Parker weekly email, What I Wore issue 07, on a desktop. It opens with a letter about jeans and photos of flare jeans.",
            "phone_alt": "The same Miranda Parker email, What I Wore issue 07, on a phone.",
            "caption": "What I Wore, issue 07. A shoppable letter built for desktop and phone.",
            "dw": 700,
            "dh": 2065,
            "pw": 390,
            "ph": 1577,
        },
        "url": "https://www.instagram.com/mirandaparker/",
        "url_label": "Instagram",
        "shots": "miranda",
        "extra": None,
        "extra_note": "",
        "status": "published",
        "anchor": "weekly",
        "disciplines": ["email"],
    },
    {
        "slug": "sweet-southern-prep",
        "name": "Ashley, Sweet Southern Prep",
        "summary": "Brand partnership sourcing, management, and strategic commercial opportunities.",
        "blurb": "Brand partnership sourcing, management, and commercial opportunities for Sweet Southern Prep.",
        "client": "Ashley, of Sweet Southern Prep.",
        "opportunity": "",
        "involvement": "",
        "holds": "Her site, sweetsouthernprep.com, is the public home of the brand.",
        "url": "https://sweetsouthernprep.com/",
        "url_label": "See the site",
        "still": "ashley-home-d-1800.webp",
        "still_alt": "The Sweet Southern Prep home page",
        "shots": None,
        "extra": None,
        "extra_note": "",
        "status": "published",
        "disciplines": ["partnerships"],
    },
    {
        "slug": "jenn-simmons",
        "name": "Dr. Jenn Simmons",
        "summary": "Brand redevelopment and product packaging.",
        "blurb": "Brand redevelopment and product packaging for Dr. Jenn Simmons.",
        "client": "Dr. Jenn Simmons.",
        "opportunity": "",
        "involvement": "",
        "holds": "",
        "still_fit": "portrait",
        "url": "https://www.perfeqtionimaging.com/",
        "url_label": "See PerfeQTion Imaging",
        "still": "jenn-portrait-d-1800.webp",
        "still_alt": "Dr. Jenn Simmons",
        "shots": None,
        "extra": None,
        "extra_note": "",
        "status": "published",
        "disciplines": ["brand"],
    },
    {
        "slug": "perfeqtion-imaging",
        "name": "PerfeQTion Imaging",
        "summary": "Brand redevelopment and product packaging.",
        "blurb": "Brand redevelopment for PerfeQTion Imaging, including the homepage and the Terrain Test box.",
        "client": "PerfeQTion Imaging.",
        "opportunity": "",
        "involvement": "",
        "holds": "The homepage and the Terrain Test box. The homepage carries the PerfeQTion name and the portrait of Dr. Jenn Simmons.",
        "url": "https://www.perfeqtionimaging.com/",
        "url_label": "See the site",
        "still": "perfeqtion-newest-hero-d-1800.webp",
        "still_fit": "hero",
        "still_alt": "The newest PerfeQTion Imaging homepage",
        "still2": "terrain-test-new-version.png",
        "still2_alt": "The Terrain Test box",
        "shots": None,
        "extra": None,
        "extra_note": "",
        "status": "published",
        "disciplines": ["brand"],
    },
]

CAPABILITIES = [
    {
        "id": "digital",
        "num": "01",
        "title": "Digital experiences",
        "nav": "Digital experiences",
        "also": ["websites", "commerce"],
        "visual": "annie-work-d-1800.webp",
        "visual_alt": "The ABC Styling lookbook",
        "gloss": "For the site, the store, and the platform a business runs on.",
        "items": "We design and develop websites, build online stores, and make custom digital platforms. We also manage and optimize the site once it is up.",
        "seen": ["annie-culbertson", "denise-mercedes"],
    },
    {
        "id": "email",
        "num": "02",
        "title": "Email and audience",
        "nav": "Email and audience",
        "also": [],
        "visual": "miranda-wore-d.webp",
        "visual_alt": "Miranda Parker weekly email, What I Wore issue 07",
        "gloss": "For the newsletter, the campaigns, and the audience around them.",
        "items": "We handle newsletter strategy and management, email campaigns, and shoppable newsletters, along with audience development and marketing automation.",
        "seen": ["miranda-parker", "denise-mercedes"],
    },
    {
        "id": "brand",
        "num": "03",
        "title": "Brand and creative",
        "nav": "Brand and creative",
        "also": ["brand-identity"],
        "visual": "perfeqtion-newest-hero-d-1800.webp",
        "visual_alt": "The newest PerfeQTion Imaging homepage",
        "visual_fit": "contain",
        "visuals": [
            ("perfeqtion-newest-hero-d-1800.webp", "The newest PerfeQTion Imaging homepage", "hero"),
            ("terrain-test-new-version.png", "The Terrain Test box", "contain"),
        ],
        "gloss": "For the identity, the art direction, the packaging, and the guidelines.",
        "items": "Come for brand strategy, visual identity, and art direction, and for product packaging, brand guidelines, and creative development.",
        "seen": ["jenn-simmons", "perfeqtion-imaging"],
    },
    {
        "id": "partnerships",
        "num": "04",
        "title": "Partnerships and commerce",
        "nav": "Partnerships",
        "also": ["affiliate"],
        "visual": "ashley-home-d-1800.webp",
        "visual_alt": "The Sweet Southern Prep home page",
        "gloss": "For partnerships, sponsorships, and commercial opportunities.",
        "items": "We source brand partnerships and manage them. The same practice covers sponsorship opportunities, creator monetization, affiliate commerce, and strategic collaborations.",
        "seen": ["sweet-southern-prep"],
    },
    {
        "id": "intelligence",
        "num": "05",
        "title": "Intelligence and automation",
        "nav": "Intelligence",
        "also": [],
        "visual": "portal-thread-d-1800.webp?v=20261015w",
        "visual_alt": "An edit thread in the client portal",
        "gloss": "For the systems, the workflows, and the software behind the operation.",
        "items": "We build custom AI workflows, automate business processes, and set up internal operating systems. That includes custom software, integrations, and the operational infrastructure.",
        "seen": [],
    },
    {
        "id": "analytics",
        "num": "06",
        "title": "Analytics and performance",
        "nav": "Analytics",
        "also": [],
        "visual": None,
        "visual_card": True,
        "visual_alt": "A sample client card with made up traffic figures",
        "gloss": "For reporting on the site, the audience, and the campaigns.",
        "items": "The reporting covers website analytics, audience insights, and campaign performance, plus custom reporting and revenue and conversion optimization.",
        "seen": [],
    },
]

# Published clients already on the live site, outside the selected studies.
ALSO = [
    ("Marie McCool", "https://mariemccool.com", "Looks, the game, and partnerships."),
    ("Aspen", "https://www.aspen-music.com", "Miami based DJ and producer."),
    ("Arden Collective", "https://ardencollective.co", "Boutique talent management for social media creators."),
    ("Loftus Construction", "https://loftus-direction-b-dark.vercel.app", "A preview of the site."),
    ("Lewiston Design & Build", "https://lewistondesignbuild.com", "Custom homes, with the projects on the page."),
    ("Simo\u2019s Barbering", "https://www.simosbarbering.com", "The menu, and a way to book a chair."),
    ("George Gravenstine Agency", "https://georgeinsurance.agency", "Auto, home, and business insurance."),
    ("BlueThreadz", "https://www.bluethreadz.com", "Embroidery, screen print, and custom apparel."),
    ("Dorothy\u2019s Flower Shop", "https://www.dorothysflower.shop", ""),
]

LOGOS = [
    ("/work/annie-culbertson", "/assets/logos/abc-styling.svg?v=20261010", 1011, 174, "wide", "ABC Styling", False),
    ("/work/denise-mercedes", "/assets/logos/denise-mercedes.svg?v=20261116", 1439, 260, "wide", "Denise Mercedes", False),
    ("/work/miranda-parker", "/assets/logos/miranda-parker.svg?v=20261109", 5460, 869, "wide", "Miranda Parker", False),
    ("https://mariemccool.com", "/assets/logos/marie-mccool.svg?v=20261116", 7656, 792, "wide", "Marie McCool", True),
    ("https://www.aspen-music.com", "/assets/logos/aspen.webp?v=20261116", 1400, 228, "wide", "Aspen", True),
    ("https://ardencollective.co", "/assets/logos/arden-seal-small.svg", 827, 985, "stack", "Arden Collective", True),
    ("https://loftus-direction-b-dark.vercel.app", "/assets/logos/loftus.webp?v=20261010", 1219, 305, "wide", "Loftus Construction", True),
    ("https://lewistondesignbuild.com", "/assets/logos/lewiston.webp?v=20261010", 520, 520, "stack", "Lewiston Design & Build", True),
    ("https://www.simosbarbering.com", "/assets/logos/simos.webp?v=20261010", 1046, 571, "wide", "Simo\u2019s Barbering", True),
    ("https://georgeinsurance.agency", "/assets/logos/george.webp?v=20261010", 799, 409, "wide", "George Gravenstine Insurance Agency", True),
    ("https://www.bluethreadz.com", "/assets/logos/bluethreadz.webp?v=20261010", 1024, 156, "wide", "BlueThreadz", True),
    ("https://www.dorothysflower.shop", "/assets/logos/dorothy.webp", 700, 1337, "stack", "Dorothy\u2019s Flower Shop", True),
]

# No logo file exists for these three. Named marks only: the real name, no drawn logo.
NAMES = [
    ("/work/sweet-southern-prep", "Ashley"),
    ("/work/jenn-simmons", "Dr. Jenn Simmons"),
    ("/work/perfeqtion-imaging", "PerfeQTion Imaging"),
]

# stem, alt, width, height, query
SHOTS = {
    "annie": {
        "d": ("annie-live-d", "The ABC Styling home page: Annie in a black coat beside the ABC Styling wordmark and her services on oxblood", 1440, 900, ""),
        "p": ("annie-services-p", "The ABC Styling services page on a phone: Services, then her menu of styling sessions", 390, 844, ""),
    },
    "annie-lookbook": {
        "d": ("annie-work-d", "The ABC Styling lookbook: Annie\u2019s styled looks, one beside the next", 1440, 900, ""),
        "p": ("annie-home-p", "The ABC Styling home page on a phone: the wordmark, Annie in a black cape, and 8 to 10 new looks from your own closet", 390, 844, ""),
    },
    "denise": {
        "d": ("denise-home-d", "The Denise Mercedes home page: Denise in an olive dress on a city street at night, beside her name", 1440, 900, ""),
        "p": ("denise-home-p", "The Denise Mercedes home page on a phone: Denise in an olive dress, her name, and Shop my looks", 390, 844, ""),
    },
    "miranda": {
        "d": ("miranda-email-d", "Miranda Parker\u2019s weekly email open in a desktop mail window: What I wore, Oct 28 to 31, and the first look in a black leather jacket and light jeans", 1440, 828, "?v=20261103"),
        "p": ("miranda-email-p", "The same weekly email on a phone: What I wore, Oct 28 to 31, and the first look", 390, 844, ""),
    },
    "portal": {
        "d": ("portal-thread-d", "An edit thread in the client portal: a request to change Saturday hours, and the reply that it is done", 1440, 900, "?v=20261015w"),
        "p": ("portal-alerts-p", "Alert settings in the client portal on a phone: email and text when MJL replies", 390, 844, "?v=20261015w"),
    },
}

SERVICE_COPY = {
    "digital": {
        "home": "Websites, online stores, and custom platforms, designed around how the business actually works. Care can continue after launch.",
        "overview": "Hire the studio to design and build a website, an online store, or a custom platform. The same service covers a redesign of a site you already have, and management once it is live.",
        "points": [
            "Website design and development",
            "Online stores",
            "Custom digital platforms",
            "Website redesigns",
            "Website management",
            "Optimization and improvements",
        ],
        "headline": "A website the business can actually use.",
        "intro": "We design and build the site, the store, or the platform you run on. That might be a first website, a rebuild of one that no longer fits, or a shop your customers can use without a workaround.",
        "offers": [
            ("Website design and development", "The pages, the structure, and the build, from the first layout through a site that is live on your domain."),
            ("Online stores", "A shop that sits with the brand, so products, looks, or services can be bought without sending people somewhere else."),
            ("Custom digital platforms", "When a standard template is not enough, we build the specific platform the business needs to operate."),
            ("Website redesigns", "A clearer structure and a current build for a site you already have, including a move onto your own domain when that is the job."),
            ("Website management", "Updates and the ordinary care of a live site, handled by the studio instead of left waiting."),
            ("Optimization and improvements", "Changes to speed, clarity, and the paths people take, once the site has been in use and the next improvement is clear."),
        ],
        "steps": [
            ("Start with the business", "What the site has to do, who it is for, and what you already have."),
            ("Design and build", "The pages, the store or platform, and the way it should feel in use."),
            ("Launch", "The site goes live on your domain, and we walk through how it works."),
            ("Stay if you want", "Management and improvements continue when you want the studio to remain involved."),
        ],
        "ongoing": "After launch, we can stay on to make updates, fix what is getting in the way, and improve the pages that matter. That care is its own engagement. It is there when you want it, and it is not required in order to start.",
        "cta": "Discuss Your Website or Platform",
        "meta": "Website design and development, online stores, custom platforms, redesigns, and website management from MJL Collective.",
    },
    "email": {
        "home": "Newsletters and campaigns for the people already paying attention, including shoppable emails built for desktop and phone.",
        "overview": "A single campaign, or the weekly issue the brand keeps. We plan the point of view, produce the email, and build it so it reads on a desktop and on a phone.",
        "points": [
            "Newsletter strategy and management",
            "Email campaigns",
            "Shoppable newsletters",
            "Audience development",
            "Marketing automation",
        ],
        "headline": "Email your audience can read and shop.",
        "intro": "We plan and produce the newsletter, and the campaigns around it. A send might introduce a look, carry a letter, or give the reader a direct way to shop what they just saw.",
        "offers": [
            ("Newsletter strategy and management", "The cadence, the point of view, and the production of the issue, week after week or for a set run."),
            ("Email campaigns", "A defined series or a single send with a job to do, written and designed for the list you already have."),
            ("Shoppable newsletters", "Emails in which the reader can move from a look or a product to the place they buy it."),
            ("Audience development", "A clearer path onto the list, and care for the people who are already there."),
            ("Marketing automation", "The messages that should go out on their own, such as a welcome or a follow up, set up and then left to run."),
        ],
        "steps": [
            ("Look at the audience", "Who reads, what you share or sell, and how often you should show up."),
            ("Plan the issues", "A cadence, a point of view, and what each send is there to do."),
            ("Produce and send", "Design, writing, and links, built for the desktop and the phone."),
            ("Keep the rhythm", "More issues and campaigns when you want the studio to stay with the list."),
        ],
        "ongoing": "A newsletter is often an ongoing relationship. We can keep planning and producing issues, run campaigns around them, and look after the list. You can also hire the studio for a defined set of sends and stop there.",
        "cta": "Discuss Your Project",
        "meta": "Newsletter strategy, email campaigns, shoppable newsletters, and audience development from MJL Collective.",
    },
    "brand": {
        "home": "Identity, art direction, packaging, and guidelines, so the brand looks like itself wherever it shows up.",
        "overview": "The strategy, the visual system, the art direction, and the packaging. We also write the guidelines other people can follow when the studio is not in the room.",
        "points": [
            "Brand strategy",
            "Visual identity",
            "Art direction",
            "Product packaging",
            "Brand guidelines",
            "Creative development",
        ],
        "headline": "An identity the rest of the work can stand on.",
        "intro": "We shape how a brand looks and holds together. The work might be a full identity, a packaging system, or the direction for photography and pages that already exist.",
        "offers": [
            ("Brand strategy", "A clear account of what the brand is, who it is for, and how it should show up."),
            ("Visual identity", "The mark, the type, the color, and the rules that keep those choices consistent."),
            ("Art direction", "The look of photography, layout, and campaigns, so each piece belongs to the same brand."),
            ("Product packaging", "Boxes, labels, and the physical things a customer holds, designed with the identity."),
            ("Brand guidelines", "A document other people can use, so the brand stays intact when new work is made."),
            ("Creative development", "New pieces that extend the identity: a campaign, a page, or a product story."),
        ],
        "steps": [
            ("Learn the brand", "What exists, what feels off, and what the next chapter has to carry."),
            ("Set the direction", "Strategy first, then the visual system that expresses it."),
            ("Make the work", "Identity, packaging, and the first applications you can actually use."),
            ("Hand it on", "Guidelines, so the brand can travel without being reinvented each time."),
        ],
        "ongoing": "Identity work can end when the guidelines are done. If you want the studio to stay, we apply the system to new packaging, campaigns, and pages as the brand grows. Continued involvement is its own agreement.",
        "cta": "Discuss Your Project",
        "meta": "Brand strategy, visual identity, art direction, product packaging, and brand guidelines from MJL Collective.",
    },
    "partnerships": {
        "home": "Brand partnerships, sponsorships, and commercial opportunities, sourced and then managed.",
        "overview": "We find partnerships and sponsorships, manage the ones that are already live, and help a creator or a brand turn attention into commercial work.",
        "points": [
            "Partnership sourcing",
            "Partnership management",
            "Sponsorships",
            "Creator monetization",
            "Affiliate commerce",
            "Strategic collaborations",
        ],
        "headline": "Partnerships sourced, managed, and kept.",
        "intro": "We source brand partnerships, manage the relationships, and look for sponsorships and other commercial work that fit. The scope can be one search or the ongoing care of a roster of partners.",
        "offers": [
            ("Partnership sourcing", "Brands and opportunities that fit the person or the company, and a real conversation started."),
            ("Partnership management", "A live relationship kept in order: the terms, the work owed, and the follow through."),
            ("Sponsorships", "Paid placements and longer sponsor relationships, sought and managed with an agreed scope."),
            ("Creator monetization", "Practical ways for a creator to earn from the audience they already have."),
            ("Affiliate commerce", "A path from a recommendation to a purchase, so the audience can buy the thing."),
            ("Strategic collaborations", "Longer work with a brand, beyond a single post or a single placement."),
        ],
        "steps": [
            ("Name the fit", "What kinds of partners belong, and what the creator or the business will and will not do."),
            ("Open the right doors", "Outreach to brands and opportunities that match that fit."),
            ("Run the relationship", "Terms, timing, and the work itself, managed in one place."),
            ("Decide what continues", "A defined search can end. Ongoing management continues only when you want it."),
        ],
        "ongoing": "Partnership management is often continuous: new outreach, live relationships, and the next opportunity. It can also be a defined search. Either way, the scope is agreed before the work starts.",
        "cta": "Discuss Your Project",
        "meta": "Brand partnership sourcing and management, sponsorships, and commercial opportunities from MJL Collective.",
    },
    "intelligence": {
        "home": "Workflows, software, and connections that take repeated work off the team.",
        "overview": "Custom workflows, automated processes, internal systems, software, and the integrations that connect tools you already use.",
        "points": [
            "Custom workflows",
            "Process automation",
            "Internal operating systems",
            "Custom software",
            "Integrations",
        ],
        "headline": "Systems that keep the operation moving.",
        "intro": "We design the workflows and software behind the business. The aim is practical: fewer dropped requests, fewer repeated tasks, and tools that match how you already work.",
        "offers": [
            ("Custom workflows", "The steps a team repeats, set down so a request has a place to go and a way to get finished."),
            ("Process automation", "Repeated tasks that can run without someone remembering them. Some of that work uses intelligent tools when they fit the job."),
            ("Internal operating systems", "A shared way of working: where requests live, who sees them, and how a job moves from ask to done."),
            ("Custom software", "A tool built for this business when a product off the shelf does not fit."),
            ("Integrations", "Connections between the site, the inbox, the shop, and the other tools the business already uses."),
        ],
        "steps": [
            ("Find the friction", "The tasks that stall, the handoffs that get lost, and the tools that do not talk to each other."),
            ("Design the system", "A workflow, a piece of software, or an integration, scoped to that friction."),
            ("Build it into the work", "The system goes into daily use, with a walkthrough for the people who will touch it."),
            ("Adjust or hand it over", "We can stay to change it as the business changes, or leave you with something you can run."),
        ],
        "ongoing": "Once a workflow or tool is in place, we can stay to adjust it as the business changes, or hand it over when the build is done. Ongoing support is optional, and it is scoped on its own.",
        "cta": "Discuss Your Project",
        "meta": "Custom workflows, process automation, internal systems, software, and integrations from MJL Collective.",
    },
    "analytics": {
        "home": "Reporting on the site, the audience, and the campaigns, written so you can see what to do next.",
        "overview": "Website analytics, audience insights, and campaign reporting. We set up the picture and, when you want, keep reading it with you. Figures shown here are a sample, not a client report.",
        "points": [
            "Website analytics",
            "Audience insights",
            "Campaign performance",
            "Custom reporting",
            "Revenue and conversion review",
        ],
        "headline": "Reporting you can read and use.",
        "intro": "We set up reporting for the website, the audience, and the campaigns, and we turn the numbers into a plain account of what is happening. The card on this page is a sample. The name, the site, and the figures are made up.",
        "offers": [
            ("Website analytics", "A clear read of who visits, what they view, and which pages are doing the work."),
            ("Audience insights", "What the list and the larger audience are doing, beyond a single visit."),
            ("Campaign performance", "How a newsletter or a campaign performed, in language you can act on."),
            ("Custom reporting", "A report shaped to the questions this business actually asks, not a generic dashboard dump."),
            ("Revenue and conversion review", "Where people drop off, and which paths are closer to a purchase or an inquiry."),
        ],
        "steps": [
            ("Decide what matters", "The few numbers that would change a decision, not every chart available."),
            ("Set up the reporting", "The site, the audience, and the campaigns, in one readable view."),
            ("Read it together", "What the numbers are saying, and what is worth changing."),
            ("Keep a rhythm, or stop", "A one time setup, or a regular read. You choose."),
        ],
        "ongoing": "Reporting can be a setup you then read yourself, or a rhythm we keep with you. Regular reads are a separate engagement. Nothing on this page is a promise about results, and the sample card is not a client\u2019s data.",
        "cta": "Discuss Your Project",
        "meta": "Website analytics, audience insights, campaign reporting, and custom reports from MJL Collective. Sample figures only.",
    },
}

for _cap in CAPABILITIES:
    _cap.update(SERVICE_COPY[_cap["id"]])

HERO_LINE = "The digital infrastructure behind your brand."
HERO_SUPPORT = (
    "MJL Collective builds and manages websites, brand identities, marketing campaigns, "
    "partnerships, and digital systems for creators, founders, and ambitious businesses."
)
POSITION = "MJL Collective is a digital and brand studio for creators, founders, and ambitious businesses."
HOW_SUPPORT = (
    "We build and manage the systems behind your brand, from digital experiences and creative identity "
    "to partnerships, marketing, and intelligent operations. Whether you need a new website, a stronger brand, "
    "a marketing campaign, or ongoing digital support, we bring the right services together and stay involved as your business evolves."
)
IDENTITY = POSITION
LEDE = HERO_SUPPORT


def published():
    return [w for w in WORK if w["status"] == "published"]


def by_slug(slug):
    for w in WORK:
        if w["slug"] == slug:
            return w
    raise KeyError(slug)


def cap_by_id(cid):
    for c in CAPABILITIES:
        if c["id"] == cid:
            return c
    raise KeyError(cid)


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def attr(s):
    return esc(s).replace('"', "&quot;")


def srcset(stem, widths, ext, q):
    return ", ".join(f"/assets/shots/{stem}-{w}.{ext}{q} {w}w" for w in widths)


def plate(kind, spec, href, eager=False):
    stem, alt, w, h, q = spec
    ext_img = "webp"
    loading = "eager" if eager else "lazy"
    if kind == "d":
        widths = (1200, 1800, 2880)
        sizes = "(min-width: 901px) min(60vw, 1000px), 100vw"
        klass = "plate d focus"
    else:
        widths = (360, 720, 1080)
        sizes = "(min-width: 901px) 240px, calc(0.6 * (100vw - 2 * clamp(20px, 5vw, 72px)))"
        klass = "plate p focus"
    webp = srcset(stem, widths, "webp", q)
    avif = srcset(stem, widths, "avif", q)
    fallback = f"/assets/shots/{stem}-{widths[1]}.webp{q}"
    external = href.startswith("http")
    extra = ' target="_blank" rel="noopener"' if external else ""
    tab = ' tabindex="-1"' if kind == "p" else ""
    fetch = ' fetchpriority="high"' if eager and kind == "d" else ""
    return (
        f'<a class="{klass}" href="{attr(href)}"{extra}{tab}>'
        f'<picture><source type="image/avif" srcset="{avif}" sizes="{sizes}">'
        f'<img src="{fallback}" srcset="{webp}" sizes="{sizes}" alt="{attr(alt)}" '
        f'width="{w}" height="{h}" loading="{loading}" decoding="async"{fetch}></picture></a>'
    )


def plates(key, href, eager=False):
    spec = SHOTS[key]
    return (
        '<div class="room-art has-p">'
        + plate("d", spec["d"], href, eager)
        + plate("p", spec["p"], href, eager)
        + "</div>"
    )


def head(title, desc, path, jsonld=None):
    url = SITE + path
    ld = f"\n  <script type=\"application/ld+json\">{jsonld}</script>" if jsonld else ""
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{attr(title)}</title>
  <meta name="description" content="{attr(desc)}">
  <link rel="canonical" href="{url}">
  <meta name="theme-color" content="#ffffff">
  <meta property="og:title" content="{attr(title)}">
  <meta property="og:description" content="{attr(desc)}">
  <meta property="og:url" content="{url}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="MJL Collective">
  <meta property="og:image" content="{SITE}/assets/og.png?v=m11">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="The MJL Collective mark">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" type="image/svg+xml" href="/assets/favicon.svg?v=m13">
  <link rel="icon" type="image/png" sizes="48x48" href="/assets/favicon-48.png?v=m13">
  <link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png?v=m13">
  <link rel="icon" type="image/png" sizes="16x16" href="/assets/favicon-16.png?v=m13">
  <link rel="apple-touch-icon" sizes="180x180" href="/assets/apple-touch-icon.png?v=m13">
  <link rel="manifest" href="/site.webmanifest">{ld}
  <link rel="preload" href="/assets/fonts/InstrumentSerif-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="/assets/fonts/InstrumentSans-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="/assets/fonts/SourceSerif4-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="/assets/site.css?v={V}">
</head>
"""


def current_attr(here, name, page=False):
    if here != name:
        return ""
    if page:
        return ' aria-current="page"'
    return ""


def nav(here, sub=None):
    def cur(key):
        return ' aria-current="page"' if here == key else ""

    cap_on = here == "services"
    cap_cls = "has-sub current-section" if cap_on else "has-sub"
    cap_a = ' aria-current="page"' if cap_on and not sub else ""
    items = ['<li><a href="/services">All services</a></li>']
    for c in CAPABILITIES:
        mark = ' aria-current="page"' if sub == c["id"] else ""
        items.append(f'<li><a href="/services/{c["id"]}"{mark}>{c["title"]}</a></li>')
    cap_items = "".join(items)
    drawer_open = " open" if cap_on else ""
    hidden = "" if cap_on else " hidden"
    expanded = "true" if cap_on else "false"
    return f"""<body>
  <a class="skip" href="#main">Skip to the content</a>
  <header class="bar" id="top">
    <div class="wrap">
      <a class="home" href="/" aria-label="MJL Collective, home"><img src="{LOCK}" alt="MJL Collective" width="634" height="164"></a>
      <nav class="nav" aria-label="Main">
        <ul>
          <li><a href="/work"{cur("work")}>Work</a></li>
          <li class="{cap_cls}">
            <a href="/services" aria-haspopup="true" aria-expanded="false"{cap_a}>Services</a>
            <button class="sub-toggle" type="button" aria-expanded="false" aria-controls="nav-svc-sub" aria-label="Service sections"></button>
            <ul class="sub" id="nav-svc-sub">
              {cap_items}
            </ul>
          </li>
          <li><a href="/about"{cur("about")}>About</a></li>
          <li><a href="/contact"{cur("contact")}>Contact</a></li>
          <li class="sep"><a href="/clients">Client Portal</a></li>
        </ul>
      </nav>
      <div class="tools">
        <a class="login" href="/clients">Client Portal</a>
        <button class="menu-btn" type="button" aria-expanded="false" aria-controls="drawer">Menu</button>
      </div>
    </div>
  </header>
  <nav class="drawer" id="drawer" aria-label="Menu">
    <ul>
      <li><a href="/work"{cur("work")}>Work</a></li>
      <li class="has-sub{drawer_open}">
        <div class="drawer-row">
          <a href="/services"{cap_a}>Services</a>
          <button class="sub-toggle" type="button" aria-expanded="{expanded}" aria-controls="drawer-svc-sub" aria-label="Service sections"></button>
        </div>
        <ul class="sub" id="drawer-svc-sub"{hidden}>
          {cap_items}
        </ul>
      </li>
      <li><a href="/about"{cur("about")}>About</a></li>
      <li><a href="/contact"{cur("contact")}>Contact</a></li>
      <li><a href="/clients">Client Portal</a></li>
    </ul>
    <p class="mail">Or email us at <a href="mailto:{EMAIL}">{EMAIL}</a></p>
  </nav>
"""


def foot(here, slim=False, legal_current=None):
    def a(href, label, key):
        cur = ' aria-current="page"' if here == key else ""
        return f'<li><a href="{href}"{cur}>{label}</a></li>'

    links = [
        a("/services", "Services", "services"),
        a("/work", "Work", "work"),
        a("/about", "About", "about"),
        a("/contact", "Contact", "contact"),
        '<li><a href="/clients">Client Portal</a></li>',
    ]
    legal_bits = [
        ("MJL Collective LLC", None),
        ("Privacy", "/privacy"),
        ("Terms", "/terms"),
        ("Cookies", "/cookies"),
        ("Accessibility", "/accessibility"),
        ("SMS Alerts", "/sms-alerts"),
    ]
    legal = []
    for label, href in legal_bits:
        if href is None:
            legal.append(f"<span>{label}</span>")
        else:
            cur = ' aria-current="page"' if legal_current == href else ""
            legal.append(f'<span><a href="{href}"{cur}>{label}</a></span>')
    ask = ""
    if not slim:
        ask = f"""
      <div class="ask">
        <h2>Start a project.</h2>
        <div>
          <p>Tell us what you need. We will write back.</p>
          <a class="btn" href="/contact">Start a Project</a>
          <a class="mail" href="mailto:{EMAIL}">{EMAIL}</a>
        </div>
      </div>"""
    klass = "foot slim" if slim else "foot"
    return f"""
  <footer class="{klass}">
    <div class="wrap">{ask}
      <a class="sign" href="/" aria-label="MJL Collective, home"><img src="{LOCK}" alt="MJL Collective" width="634" height="164" loading="lazy"></a>
      <div class="rows">
        <ul>
          {''.join(links)}
        </ul>
        <div class="legal">
          {''.join(legal)}
        </div>
      </div>
    </div>
  </footer>

  <script src="/assets/site.js?v={V}"></script>
  <script defer src="/_vercel/insights/script.js"></script>
</body>
</html>
"""


def page(title, desc, path, here, body, sub=None, slim=False, legal_current=None, jsonld=None):
    return head(title, desc, path, jsonld) + nav(here, sub) + body + foot(here, slim, legal_current)


def discipline_links(ids):
    parts = []
    for cid in ids:
        c = cap_by_id(cid)
        parts.append(f'<a class="inline" href="/services/{c["id"]}">{c["title"]}</a>')
    if len(parts) == 1:
        return parts[0]
    if len(parts) == 2:
        return f"{parts[0]} and {parts[1]}"
    return ", ".join(parts[:-1]) + ", and " + parts[-1]


def study_article(w, index, eager=False):
    num = f"{index:02d}"
    anchor = w.get("anchor")
    idattr = f' id="{anchor}"' if anchor else ""
    flip = " flip" if index % 2 == 0 else ""
    links = [f'<a class="link" href="/work/{w["slug"]}">Read the case</a>']
    if w["url"]:
        links.append(
            f'<a class="link" href="{attr(w["url"])}" target="_blank" rel="noopener">{w["url_label"]}</a>'
        )
    art = ""
    quiet = " quiet"
    if w["shots"]:
        quiet = ""
        art = plates(w["shots"], f'/work/{w["slug"]}', eager=eager)
    return f"""
    <article class="study{flip}{quiet}"{idattr}>
      <div class="wrap study-in">
        <div class="study-copy">
          <p class="num">{num}</p>
          <h2>{w["name"]}</h2>
          <p>{w["summary"]}</p>
          <div class="study-links">{''.join(links)}</div>
        </div>
        {art}
      </div>
    </article>"""


def studies_block(eager_first=False):
    items = published()
    out = ['<section class="studies" aria-label="Selected work">']
    for i, w in enumerate(items, start=1):
        out.append(study_article(w, i, eager=(eager_first and i == 1)))
    out.append("</section>")
    return "\n".join(out)


def upcoming_block():
    w = next(x for x in WORK if x["status"] == "upcoming")
    return f"""
    <section class="upcoming" id="upcoming">
      <div class="wrap">
        <p class="label">Upcoming</p>
        <h2>{w["name"]}</h2>
        <p>{w["note"]}</p>
      </div>
    </section>"""


def sample_card(extra=""):
    """The analytics visual. Sample figures only. No client name, no payments."""
    klass = "sample-card" + (f" {extra}" if extra else "")
    return f"""<div class="{klass}">
      <div class="sample-head">
        <span class="sample-mark" aria-hidden="true"><svg viewBox="0 0 36 36" width="36" height="36" focusable="false"><rect width="36" height="36" rx="6" fill="#1c1a17"/><circle cx="18" cy="16" r="5.5" fill="none" stroke="#fff" stroke-width="1.6"/><path d="M12.5 26.5c1.6-3.4 3.6-5 5.5-5s3.9 1.6 5.5 5" fill="none" stroke="#fff" stroke-width="1.6" stroke-linecap="round"/></svg></span>
        <div>
          <p class="sample-name">Sample client</p>
          <p class="sample-site">sample.example</p>
        </div>
        <span class="sample-pill">Sample</span>
      </div>
      <p class="sample-kicker">Website traffic</p>
      <p class="sample-note">Sample figures. Not a client report.</p>
      <table>
        <thead>
          <tr><th scope="col">Month</th><th scope="col">Visitors</th><th scope="col">Page views</th></tr>
        </thead>
        <tbody>
          <tr><th scope="row">Oct 2026<span>partial month</span></th><td>100</td><td>160</td></tr>
          <tr><th scope="row">Nov 2026</th><td>240</td><td>380</td></tr>
          <tr><th scope="row">Dec 2026<span>month to date</span></th><td>80</td><td>120</td></tr>
        </tbody>
      </table>
      <div class="sample-actions">
        <span class="sample-btn">Download report</span>
        <span class="sample-task">Tasks</span>
      </div>
    </div>"""


def toc():
    rows = []
    for c in CAPABILITIES:
        if c.get("visual_card"):
            media = sample_card("toc-still")
        else:
            fit = " contain-shot" if c.get("visual_fit") == "contain" else ""
            media = f'<img class="toc-still{fit}" src="/assets/shots/{c["visual"]}" alt="{attr(c["visual_alt"])}" width="1440" height="900">'
        rows.append(
            f"""<li><a href="/capabilities/{c["id"]}"><span class="num">{c["num"]}</span><span><strong>{c["title"]}</strong><p>{c["gloss"]}</p></span>{media}</a></li>"""
        )
    return '<ol class="toc">' + "".join(rows) + "</ol>"


def logo_row():
    def li(item, hidden):
        href, src, w, h, kind, alt, external = item
        extra = ' target="_blank" rel="noopener"' if external else ""
        tab = ' tabindex="-1"' if hidden else ""
        alt_attr = "" if hidden else f' alt="{attr(alt)}"'
        if not hidden:
            alt_attr = f' alt="{attr(alt)}"'
        else:
            alt_attr = ' alt=""'
        klass = "mark-stack" if kind == "stack" else "mark-wide"
        return (
            f'<li><a href="{href}"{extra}{tab}>'
            f'<img class="{klass}" src="{src}" width="{w}" height="{h}"{alt_attr} loading="lazy"></a></li>'
        )

    def name_li(item, hidden):
        href, label = item
        tab = ' tabindex="-1"' if hidden else ""
        return f'<li><a class="mark-name" href="{href}"{tab}>{esc(label)}</a></li>'

    # Featured case studies first, then the clients that already have logo files.
    marks = [li(item, False) for item in LOGOS[:3]]
    marks += [name_li(item, False) for item in NAMES]
    marks += [li(item, False) for item in LOGOS[3:]]
    hidden_marks = [li(item, True) for item in LOGOS[:3]]
    hidden_marks += [name_li(item, True) for item in NAMES]
    hidden_marks += [li(item, True) for item in LOGOS[3:]]
    first = "".join(marks)
    second = "".join(hidden_marks)
    return f"""
        <div class="trusted-row" aria-label="Client names">
          <div class="trusted-view">
            <div class="trusted-track">
              <ul>{first}</ul>
              <ul aria-hidden="true">{second}</ul>
            </div>
          </div>
        </div>"""


def portal_block():
    return f"""
    <section class="portal-feature" aria-labelledby="portal-h">
      <div class="wrap portal-in">
        <div class="room-words">
          <p class="eyebrow">Client Portal</p>
          <h2 id="portal-h">Your Brand. Your Projects. One Place.</h2>
          <p>Current clients use the portal to write the studio directly, request a website or content update, and see the requests already open. Replies stay in that thread, and you can choose an email or a text when the studio responds.</p>
          <p class="portal-note">The portal is for current clients. It keeps the work in one place. New work starts with a conversation.</p>
          <div class="actions">
            <a class="btn" href="/contact">Start a Project</a>
            <a class="btn ghost" href="/clients">Client Portal</a>
          </div>
        </div>
        {plates("portal", "/clients")}
      </div>
    </section>"""


def how_block(anchor="how"):
    return f"""
    <section class="band how" id="{anchor}">
      <div class="wrap how-grid">
        <div class="how-lead">
          <p class="eyebrow">How We Work</p>
          <p class="how-statement">{POSITION}</p>
        </div>
        <div class="how-support">
          <p>{HOW_SUPPORT}</p>
        </div>
      </div>
    </section>"""


def preview_form(division=None, handle_label="Instagram or site"):
    if division:
        who = f'<input type="hidden" name="division" value="{division}">'
    else:
        who = """<label class="full"><span>Who it is for</span>
              <select name="division">
                <option value="work">Not sure yet</option>
                <option value="businesses">A business</option>
                <option value="creators">A creator</option>
                <option value="athletes">An athlete</option>
                <option value="musicians">A musician</option>
              </select>
            </label>"""
    return f"""
    <section class="band preview" aria-labelledby="preview-h">
      <div class="wrap">
        <h2 id="preview-h">See a site first</h2>
        <p class="line">Send a handle and we will build a free preview within a day.</p>
        <form class="cf preview-form" novalidate>
          <input type="hidden" name="kind" value="preview">
          <input type="text" name="company" tabindex="-1" autocomplete="off" aria-hidden="true" class="hp">
          <div class="cf-grid">
            <label><span>Name</span><input name="name" required maxlength="200" autocomplete="name"></label>
            <label><span>Email</span><input name="email" type="email" required maxlength="200" autocomplete="email"></label>
            {who}
            <label class="full"><span>{handle_label}</span><input name="handle" required maxlength="200" autocapitalize="off" spellcheck="false" placeholder="@name"></label>
          </div>
          <div class="cf-foot">
            <button class="btn" type="submit">Request my preview</button>
            <p class="cf-note" hidden>Something went wrong. <a href="mailto:{EMAIL}?subject=Preview%20request">Email the studio instead</a>.</p>
          </div>
          <div class="cf-sent" hidden>
            <p class="big">Got it.</p>
            <p>We will send your preview within a day.</p>
          </div>
        </form>
      </div>
    </section>"""


def also_block():
    items = []
    for name, href, note in ALSO:
        items.append(
            f'<li><a href="{href}" target="_blank" rel="noopener"><strong>{esc(name)}</strong><span>{esc(note)}</span></a></li>'
        )
    return f"""
    <section class="band" aria-labelledby="also-h">
      <div class="wrap">
        <h2 id="also-h">Other clients</h2>
        <p class="lede">Published sites and brands, beyond the selected work.</p>
        <ul class="also-list">{''.join(items)}</ul>
      </div>
    </section>"""


def hero_panel(kind, src, srcset, width, height, label, eager=False):
    fetch = ' fetchpriority="high"' if eager else ""
    loading = "eager" if eager else "lazy"
    return f"""<a class="hero-col {kind}" href="/{kind}">
          <img src="{src}" srcset="{srcset}" sizes="(max-width: 700px) 50vw, 25vw" alt="" width="{width}" height="{height}"{fetch} decoding="async" loading="{loading}">
          <span class="hero-col-name"><span class="hero-col-t">{label}</span></span>
        </a>"""


def service_media(c, klass):
    if c.get("visual_card"):
        return sample_card(klass)
    fit = " contain-shot" if c.get("visual_fit") == "contain" else ""
    if "miranda-wore" in c["visual"]:
        w, h = 700, 2065
    else:
        w, h = 1440, 900
    return (
        f'<img class="{klass}{fit}" src="/assets/shots/{c["visual"]}" alt="{attr(c["visual_alt"])}" '
        f'width="{w}" height="{h}" loading="lazy" decoding="async">'
    )


def home_practice():
    rows = []
    for c in CAPABILITIES:
        rows.append(
            f"""<li>
          <a class="practice-row" href="/services/{c["id"]}">
            <span class="num">{c["num"]}</span>
            <span class="practice-copy">
              <strong>{c["title"]}</strong>
              <p>{c["home"]}</p>
              <span class="more">Learn More</span>
            </span>
            <span class="practice-visual">{service_media(c, "toc-still")}</span>
          </a>
        </li>"""
        )
    return f"""
    <section class="practice" aria-labelledby="cap-h">
      <div class="wrap">
        <div class="practice-head">
          <p class="eyebrow">Services</p>
          <h2 id="cap-h">What We Can Do for You</h2>
          <p class="lede">Six services, used on their own or together. Hire MJL Collective for a single project, or bring several of them into an ongoing relationship as the business grows.</p>
        </div>
        <ol class="practice-list">{''.join(rows)}</ol>
        <a class="link after" href="/services">Explore Our Services</a>
      </div>
    </section>"""


def who_block():
    cats = [
        ("Businesses", "/businesses", "Websites, brand systems, and the care a company needs after launch."),
        ("Creators", "/creators", "Sites, newsletters, and partnerships built around the work you already make."),
        ("Athletes", "/athletes", "A site for the career, the story, and the partners around it."),
        ("Musicians", "/musicians", "A site for the music, the dates, and the story."),
    ]
    cat_html = "".join(
        f'<li><a href="{href}"><strong>{name}</strong><span>{text}</span></a></li>'
        for name, href, text in cats
    )
    people = [
        ("lead", "/work/annie-culbertson", "/assets/shots/annie-work-d-1800.webp", "The ABC Styling lookbook", "Annie Culbertson", "Creator", 1440, 900),
        ("", "/work/denise-mercedes", "/assets/shots/denise-home-d-1800.webp", "The Denise Mercedes home page", "Denise Mercedes", "Creator", 1440, 900),
        ("", "/work/miranda-parker", "/assets/shots/miranda-wore-d.webp", "Miranda Parker weekly email, What I Wore issue 07", "Miranda Parker", "Creator", 700, 2065),
        ("", "/work/sweet-southern-prep", "/assets/shots/ashley-home-d-1800.webp", "The Sweet Southern Prep home page", "Ashley", "Creator", 1440, 900),
    ]
    cards = []
    for kind, href, src, alt, name, role, w, h in people:
        klass = f"who-card {kind}".strip()
        cards.append(
            f'<a class="{klass}" href="{href}"><img src="{src}" alt="{attr(alt)}" width="{w}" height="{h}" loading="lazy" decoding="async"><span><strong>{esc(name)}</strong><em>{role}</em></span></a>'
        )
    return f"""
    <section class="band who" id="who" aria-labelledby="who-h">
      <div class="wrap">
        <p class="eyebrow">Clients</p>
        <h2 id="who-h">Who We Work With</h2>
        <p class="lede">Businesses, creators, athletes, and musicians. Some hire the studio for one project. Others stay for ongoing management as the work grows.</p>
        <ul class="who-cats">{cat_html}</ul>
        <div class="who-people">{''.join(cards)}</div>
        <p class="eyebrow roster-label">The roster</p>
        {logo_row()}
      </div>
    </section>"""


def render_home():
    desc = HERO_SUPPORT
    title = "MJL Collective | Digital & Brand Studio"
    jsonld = (
        '{"@context":"https://schema.org","@type":"ProfessionalService",'
        '"name":"MJL Collective LLC","legalName":"MJL Collective LLC","alternateName":"MJL Collective",'
        f'"url":"{SITE}","email":"{EMAIL}","image":"{SITE}/assets/og.png",'
        f'"description":"{desc}",'
        '"founder":{"@type":"Person","name":"Mitchell Lisa","image":"'
        + SITE
        + '/assets/mitchell-square-512.webp"},'
        '"knowsAbout":["digital experiences","email and audience","brand and creative","partnerships and commerce","intelligence and automation","analytics and performance"]}'
    )
    panels = [
        hero_panel(
            "businesses",
            "/assets/hero/home-businesses-1600.webp?v=20261210t",
            "/assets/hero/home-businesses-800.webp?v=20261210t 800w, /assets/hero/home-businesses-1600.webp?v=20261210t 1600w",
            800, 1378, "Businesses", True,
        ),
        hero_panel(
            "creators",
            "/assets/hero/home-creators-1600.webp?v=20261203j",
            "/assets/hero/home-creators-800.webp?v=20261203j 800w, /assets/hero/home-creators-1600.webp?v=20261203j 1600w",
            800, 1320, "Creators", True,
        ),
        hero_panel(
            "athletes",
            "/assets/hero/home-athletes-1600.webp?v=20261203h",
            "/assets/hero/home-athletes-800.webp?v=20261203h 720w, /assets/hero/home-athletes-1600.webp?v=20261203h 1200w",
            720, 900, "Athletes", True,
        ),
        hero_panel(
            "musicians",
            "/assets/hero/home-musicians-1600.webp?v=20261210t",
            "/assets/hero/home-musicians-800.webp?v=20261210t 800w, /assets/hero/home-musicians-1600.webp?v=20261210t 1365w",
            800, 1200, "Musicians", True,
        ),
    ]
    featured = ["annie", "miranda", "denise", "ashley"]
    body = f"""
  <main id="main">
    <section class="hero" aria-labelledby="hello">
      <div class="hero-copy">
        <p class="eyebrow">Digital and brand studio</p>
        <h1 id="hello">{HERO_LINE}</h1>
        <p class="hero-support">{HERO_SUPPORT}</p>
        <div class="actions">
          <a class="btn" href="/contact">Start a Project</a>
          <a class="btn ghost" href="/work">Explore Our Work</a>
        </div>
      </div>
      <div class="hero-photos">
        {''.join(panels)}
      </div>
    </section>
    <section class="band how" id="how">
      <div class="wrap how-grid">
        <div class="how-lead">
          <p class="eyebrow">How We Work</p>
          <p class="how-statement">{POSITION}</p>
        </div>
        <div class="how-support">
          <p>{HOW_SUPPORT}</p>
          <div class="actions">
            <a class="btn" href="/services">Explore Our Services</a>
            <a class="btn ghost" href="/about">Get to Know the Studio</a>
          </div>
        </div>
      </div>
    </section>
    {who_block()}
    {home_practice()}
    <section class="band selected" aria-labelledby="selected-h">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow">Portfolio</p>
          <h2 id="selected-h">Selected Work</h2>
          <p class="lede">A few of the relationships, with the work beside the name.</p>
          <a class="link" href="/work">Explore Our Work</a>
        </div>
        {grid_for(featured, "Selected work", pad=False)}
      </div>
    </section>
    {portal_block()}
  </main>
"""
    return page(title, desc, "/", "", body, jsonld=jsonld)


# Featured set first, then every other client on the live work page.
# image None means a type tile. No invented photography.
# key, name, href, external, image, alt, line, anchor, discipline, kind
WORK_GRID = [
    ("annie", "Annie Culbertson", "/work/annie-culbertson", False, "annie-work-d-1800.webp", "The ABC Styling lookbook", "A website for ABC Styling, with a lookbook and a menu of styling services.", None, "Digital experiences", "feature"),
    ("denise", "Denise Mercedes", "/work/denise-mercedes", False, "denise-home-d-1800.webp", "The Denise Mercedes home page", "A website with shoppable looks, and the weekly email that runs beside it.", None, "Digital experiences and email", "landscape"),
    ("miranda", "Miranda Parker", "/work/miranda-parker", False, "miranda-wore-d.webp", "Miranda Parker weekly email, What I Wore issue 07", "A weekly shoppable newsletter, planned and produced as an ongoing engagement.", "weekly", "Email and audience", "email feature"),
    ("ashley", "Ashley", "/work/sweet-southern-prep", False, "ashley-home-d-1800.webp", "The Sweet Southern Prep home page", "Brand partnership sourcing, management, and commercial opportunities for Sweet Southern Prep.", None, "Partnerships and commerce", "landscape"),
    ("jenn", "Dr. Jenn Simmons", "/work/jenn-simmons", False, "jenn-portrait-d-1800.webp", "Dr. Jenn Simmons", "Brand redevelopment and product packaging.", None, "Brand and creative", "portrait"),
    ("perfeqtion", "PerfeQTion Imaging", "/work/perfeqtion-imaging", False, "perfeqtion-newest-hero-d-1800.webp", "The newest PerfeQTion Imaging homepage", "Brand redevelopment, including the homepage and the Terrain Test box.", None, "Brand and creative", "contain"),
    ("loftus", "Loftus Construction", "https://loftus-direction-b-dark.vercel.app", True, "loftus-live-d-1800.webp", "The Loftus Construction site", "A site for heavy civil work.", None, "", "landscape"),
    ("marie", "Marie McCool", "https://mariemccool.com", True, "marie-home-d-1800.webp", "The Marie McCool home page", "A site for looks, the game, and partnerships.", None, "", "landscape"),
    ("aspen", "Aspen", "https://www.aspen-music.com", True, "aspen-home-d-1800.webp?v=20261116", "The Aspen home page", "A site for a Miami based DJ and producer.", None, "", "landscape"),
    ("arden", "Arden Collective", "https://ardencollective.co", True, "arden-home-d-1800.webp", "The Arden Collective home page", "A site for boutique talent management.", None, "", "landscape"),
    ("lewiston", "Lewiston Design & Build", "https://lewistondesignbuild.com", True, "lewiston-projects-d-1800.webp", "The Lewiston projects page", "A site for custom homes, with the projects on the page.", None, "", "landscape"),
    ("simos", "Simo\u2019s Barbering", "https://www.simosbarbering.com", True, "simos-top-d-1800.webp", "The Simo\u2019s site", "A site with the menu and a way to book a chair.", None, "", "landscape"),
    ("george", "George Gravenstine Agency", "https://georgeinsurance.agency", True, "george-home-d-1800.webp", "The George Gravenstine home page", "A site for auto, home, and business insurance.", None, "", "landscape"),
    ("blue", "BlueThreadz", "https://www.bluethreadz.com", True, "bluethreadz-home-d-1800.webp", "The BlueThreadz home page", "A site for embroidery, screen print, and custom apparel.", None, "", "landscape"),
    ("dorothy", "Dorothy\u2019s Flower Shop", "https://www.dorothysflower.shop", True, "dorothy-home-d-1800.webp", "The Dorothy\u2019s Flower Shop home page", "A site for the flower shop.", None, "", "landscape"),
]


def client_card(row, eager=False):
    key, name, href, external, image, alt, line, anchor, discipline, kind = row
    extra = ' target="_blank" rel="noopener"' if external else ""
    idattr = f' id="{anchor}"' if anchor else ""
    loading = "eager" if eager else "lazy"
    if "email" in kind.split():
        media = (
            f'<span class="email-pair">'
            f'<img class="email-d" src="/assets/shots/miranda-wore-d.webp" alt="{attr(alt)}" width="700" height="2065" loading="{loading}" decoding="async">'
            f'<img class="email-p" src="/assets/shots/miranda-wore-p.webp" alt="" width="390" height="1577" loading="{loading}" decoding="async">'
            f'</span>'
        )
    elif image:
        fit = " contain-shot" if kind == "contain" else ""
        wh = ' width="1100" height="1375"' if kind == "portrait" else ' width="1440" height="900"'
        media = f'<img class="{fit.strip()}" src="/assets/shots/{image}" alt="{attr(alt)}"{wh} loading="{loading}" decoding="async">'
    else:
        media = f'<span class="type-tile">{esc(name)}</span>'
    disc = f"<em>{esc(discipline)}</em>" if discipline else ""
    caption = f'<span class="client-line">{esc(line)}</span>' if line else ""
    return (
        f'<a class="client {kind}" href="{href}"{extra}{idattr}>{media}'
        f'<span class="client-meta"><strong>{esc(name)}</strong>{disc}{caption}</span></a>'
    )


def grid_for(keys, label, pad=True):
    by = {row[0]: row for row in WORK_GRID}
    cards = "".join(client_card(by[key], i < 2) for i, key in enumerate(keys))
    klass = "folio wrap" if pad else "folio"
    return f'<div class="{klass}" aria-label="{label}">{cards}</div>'


def work_grid():
    cards = "".join(client_card(row, i < 2) for i, row in enumerate(WORK_GRID))
    return '<div class="folio wrap" aria-label="Client work">' + cards + "</div>"


def render_work():
    title = "Work | MJL Collective"
    desc = "Work by MJL Collective: Annie Culbertson, Denise Mercedes, Miranda Parker, Ashley of Sweet Southern Prep, Dr. Jenn Simmons, PerfeQTion Imaging, Loftus Construction, Marie McCool, Aspen, Arden Collective, Lewiston Design and Build, Simo\u2019s Barbering, George Gravenstine Agency, BlueThreadz, and Dorothy\u2019s Flower Shop."
    body = f"""
  <main id="main">
    <section class="page-hero">
      <div class="wrap">
        <h1>Selected work</h1>
        <p class="identity">Websites, brands, newsletters, and partnerships. Each project names the client and what the studio did.</p>
      </div>
    </section>
    {work_grid()}
    {preview_form()}
  </main>
"""
    return page(title, desc, "/work", "work", body)


def pitch_page(path, title, desc, kicker, headline, lede, body_rest, here="", sub=None):
    body = f"""
  <main id="main">
    <section class="page-hero">
      <div class="wrap">
        <p class="kicker">{kicker}</p>
        <h1>{headline}</h1>
        <p class="identity">{lede}</p>
      </div>
    </section>
    {body_rest}
  </main>
"""
    return page(title, desc, path, here, body, sub=sub)


def render_businesses():
    rest = f"""
    <div class="wrap pitch-actions">
      <div class="actions">
        <a class="btn" href="/contact">Start a Project</a>
        <a class="link" href="/contact#cost">Before anyone signs</a>
      </div>
    </div>
    {grid_for(["arden", "loftus", "lewiston", "simos", "blue", "dorothy"], "Business work")}
    <div class="wrap more-work"><a class="link" href="/work">See all the work</a></div>
    {portal_block()}
    {preview_form("businesses", "Website or Instagram")}
"""
    return pitch_page(
        "/businesses",
        "Businesses | MJL Collective",
        "For businesses. A site and brand that look like the work. Brand, site, and upkeep, from the first build through after launch.",
        "For businesses",
        "A site and brand that look like the work.",
        "Brand, site, and upkeep, from the first build through after launch.",
        rest,
    )


def render_creators():
    rest = f"""
    <div class="wrap pitch-actions">
      <a class="btn" href="/contact">Start a Project</a>
    </div>
    {grid_for(["annie", "miranda", "denise"], "Creator work")}
    <section class="band">
      <div class="wrap">
        <h2>How it works</h2>
        <ol class="pitch-steps">
          <li><strong>Send your handle</strong><p>We take it from there.</p></li>
          <li><strong>We build your site</strong><p>Custom, on your own domain.</p></li>
          <li><strong>It stays current</strong><p>Request an edit anytime in the client portal.</p></li>
        </ol>
      </div>
    </section>
    <section class="band" id="brand-partnerships">
      <div class="wrap two">
        <h2>Brand partnership management</h2>
        <div>
          <p>We pitch brands for you, build and keep the relationships, and secure paid campaigns. We work on commission.</p>
          <p>In the work: <a class="inline" href="/work/sweet-southern-prep">Ashley, Sweet Southern Prep</a>.</p>
          <a class="link" href="/contact">Ask about brand partnerships</a>
        </div>
      </div>
    </section>
    <section class="band">
      <div class="wrap">
        <h2>Questions</h2>
        <div class="qa">
          <article>
            <h3>How is this different from Linktree or Coreli?</h3>
            <p>A custom site built for you, on your own domain, changed whenever you ask, with a client portal for edits.</p>
          </article>
          <article>
            <h3>Do I have to update it?</h3>
            <p>No. It syncs.</p>
          </article>
          <article>
            <h3>Can I keep my current site or domain?</h3>
            <p>Yes. We move it over.</p>
          </article>
        </div>
      </div>
    </section>
    {preview_form("creators", "Instagram")}
"""
    return pitch_page(
        "/creators",
        "Creators | MJL Collective",
        "For creators. Built from your Instagram. It stays current on its own. Instagram, LTK, ShopMy, and Substack sync automatically.",
        "For creators",
        "Built from your Instagram.",
        "It stays current on its own. Instagram, LTK, ShopMy, and Substack sync automatically.",
        rest,
    )


def render_athletes():
    rest = f"""
    <div class="wrap pitch-actions">
      <a class="btn" href="/contact">Start a Project</a>
    </div>
    {grid_for(["marie"], "Athlete work")}
    <div class="wrap more-work"><a class="link" href="/work">See all the work</a></div>
    {portal_block()}
    {preview_form("athletes", "Instagram")}
"""
    return pitch_page(
        "/athletes",
        "Athletes | MJL Collective",
        "For athletes. A site that looks like the career. Highlights, the story, and the partners. We keep it current.",
        "For athletes",
        "A site that looks like the career.",
        "Highlights, the story, and the partners. We keep it current.",
        rest,
    )


def render_musicians():
    rest = f"""
    <div class="wrap pitch-actions">
      <a class="btn" href="/contact">Start a Project</a>
    </div>
    {grid_for(["aspen"], "Musician work")}
    <div class="wrap more-work"><a class="link" href="/work">See all the work</a></div>
    {portal_block()}
    {preview_form("musicians", "Instagram")}
"""
    return pitch_page(
        "/musicians",
        "Musicians | MJL Collective",
        "For musicians. A site that holds the music. The music, the calendar, and the story. We keep it current.",
        "For musicians",
        "A site that holds the music.",
        "The music, the calendar, and the story. We keep it current.",
        rest,
    )


def render_case(w, index, items):
    title = f"{w['name']} | MJL Collective"
    desc = f"{w['name']}. {w['summary']}"
    art = ""
    campaign_block = ""
    if w.get("campaign"):
        camp = w["campaign"]
        campaign_block = f"""
    <div class="wrap email-case">
      <div class="email-spread">
        <figure>
          <img src="{camp["desktop"]}" alt="{attr(camp["desktop_alt"])}" width="{camp["dw"]}" height="{camp["dh"]}" loading="eager" decoding="async">
        </figure>
        <figure>
          <img src="{camp["phone"]}" alt="{attr(camp["phone_alt"])}" width="{camp["pw"]}" height="{camp["ph"]}" loading="eager" decoding="async">
        </figure>
      </div>
      <p class="case-note">{camp["caption"]}</p>
    </div>"""
    elif w.get("still"):
        fit = w.get("still_fit")
        if fit == "hero":
            art = f'<img class="offer-hero" src="/assets/shots/{w["still"]}" alt="{attr(w.get("still_alt") or w["name"])}" width="1440" height="760">'
        elif fit == "portrait":
            art = f'<img class="offer-portrait" src="/assets/shots/{w["still"]}" alt="{attr(w.get("still_alt") or w["name"])}" width="1100" height="1375">'
        else:
            art = f'<img class="offer-still" src="/assets/shots/{w["still"]}" alt="{attr(w.get("still_alt") or w["name"])}" width="1440" height="900">'
        if w.get("still2"):
            art += f'<img class="offer-still offer-contain" src="/assets/shots/{w["still2"]}" alt="{attr(w.get("still2_alt") or w["name"])}" width="1800" height="1271">'
    elif w["shots"]:
        href = w["url"] or f"/work/{w['slug']}"
        art = plates(w["shots"], href, eager=True)
    extra = ""
    if w.get("extra"):
        href = w["url"] or f"/work/{w['slug']}"
        extra = f"""
        <div class="spread">
          {plates(w["extra"], href)}
          <p class="case-note">{w["extra_note"]}</p>
        </div>"""
    external = ""
    if w["url"]:
        external = f'<p><a class="link" href="{attr(w["url"])}" target="_blank" rel="noopener">{w["url_label"]}</a></p>'
    nxt = items[index + 1] if index < len(items) - 1 else None
    prev = items[index - 1] if index else None
    trail = []
    if prev:
        trail.append(f'<a class="inline" href="/work/{prev["slug"]}">{prev["name"]}</a>')
    if nxt:
        trail.append(f'<a class="inline" href="/work/{nxt["slug"]}">{nxt["name"]}</a>')
    trail_html = ""
    if trail:
        label = "Also in the work"
        trail_html = f'<div class="case-next"><p class="kicker">{label}</p><p>{"<br>".join(trail)}</p></div>'
    art_col = f"<div>{art}</div>" if art else ""
    layout = "case-layout" if art else "case-layout solo"
    extra_block = f'<div class="wrap">{extra}</div>' if extra else ""

    def fact(label, text):
        if not text:
            return ""
        return f"""
          <div>
            <dt>{label}</dt>
            <dd>{text}</dd>
          </div>"""

    facts = (
        fact("The client", w["client"])
        + fact("The opportunity", w.get("opportunity") or "")
        + fact("Our involvement", w.get("involvement") or "")
        + fact("Services", discipline_links(w["disciplines"]))
        + fact("What it holds", w.get("holds") or "")
    )
    body = f"""
  <main id="main">
    <section class="page-hero case-hero">
      <div class="wrap">
        <p class="kicker">{w["summary"]}</p>
        <h1>{w["name"]}</h1>
      </div>
    </section>
    {campaign_block}
    <div class="wrap {layout}">
      {art_col}
      <div>
        <dl class="facts">{facts}
        </dl>
        {external}
        {trail_html}
      </div>
    </div>
    {extra_block}
  </main>
"""
    return page(title, desc, f"/work/{w['slug']}", "work", body, sub=w["slug"])


def explore_label(c):
    title = c["title"]
    lowered = title[0].lower() + title[1:]
    return f"Explore {lowered}"


def render_capabilities():
    title = "Services | MJL Collective"
    desc = (
        "What you can hire MJL Collective to do: websites and platforms, email and audience, "
        "brand and creative, partnerships and commerce, systems and automation, and analytics. "
        "One project, or an ongoing relationship."
    )
    rows = []
    for c in CAPABILITIES:
        jumps = "".join(f'<span id="{a}" class="jump"></span>' for a in c["also"])
        points = "".join(f"<li>{esc(point)}</li>" for point in c["points"])
        rows.append(
            f"""
      <section class="svc-row" id="{c["id"]}">
        <div class="svc-copy">
          {jumps}
          <p class="num">{c["num"]}</p>
          <h2>{c["title"]}</h2>
          <p>{c["overview"]}</p>
          <ul class="points">{points}</ul>
          <a class="link" href="/services/{c["id"]}">{explore_label(c)}</a>
        </div>
        <div class="svc-visual">
          {service_media(c, "offer-still")}
        </div>
      </section>"""
        )
    body = f"""
  <main id="main">
    <section class="page-hero">
      <div class="wrap">
        <p class="eyebrow">Services</p>
        <h1>What We Offer</h1>
        <p class="identity">Six ways to hire the studio. Use one of them for a defined project, or bring several together and keep MJL Collective involved as the business changes.</p>
      </div>
    </section>
    <div class="wrap svc-index">
      {''.join(rows)}
    </div>
  </main>
"""
    return page(title, desc, "/services", "services", body)


def service_work(c):
    keys = []
    for slug in c["seen"]:
        w = by_slug(slug)
        if w["status"] != "published":
            continue
        for row in WORK_GRID:
            if row[2].rstrip("/").endswith("/" + slug) or row[2].endswith(slug):
                keys.append(row[0])
                break
    if not keys:
        return ""
    return f"""
    <section class="band svc-work" aria-labelledby="work-{c["id"]}">
      <div class="wrap">
        <h2 id="work-{c["id"]}">Selected work</h2>
        <p class="lede">Projects in this service, with the client and what was made.</p>
        {grid_for(keys, c["title"] + " work", pad=False)}
      </div>
    </section>"""


def service_figures(c):
    parts = [service_media(c, "offer-still")]
    if not c.get("visual"):
        return "".join(parts)
    primary = c["visual"].split("?")[0]
    for item in c.get("visuals") or []:
        src, alt = item[0], item[1]
        if src.split("?")[0] == primary:
            continue
        fit = item[2] if len(item) > 2 else ""
        extra = " offer-contain" if fit == "contain" or "terrain" in src else ""
        parts.append(
            f'<img class="offer-still{extra}" src="/assets/shots/{src}" alt="{attr(alt)}" '
            f'width="1800" height="1271" loading="lazy" decoding="async">'
        )
    return "".join(parts)


def render_capability(c):
    offers = "".join(
        f"<li><h3>{esc(name)}</h3><p>{esc(text)}</p></li>"
        for name, text in c["offers"]
    )
    steps = "".join(
        f"<li><strong>{esc(name)}</strong><p>{esc(text)}</p></li>"
        for name, text in c["steps"]
    )
    bottom = "Start a Project"
    body = f"""
  <main id="main">
    <section class="svc-intro">
      <div class="wrap">
        <p class="eyebrow">{c["num"]}</p>
        <p class="kicker">{c["title"]}</p>
        <h1>{c["headline"]}</h1>
        <p class="identity">{c["intro"]}</p>
        <div class="actions">
          <a class="btn" href="/contact">{c["cta"]}</a>
        </div>
      </div>
    </section>
    <section class="band svc-offer" aria-labelledby="offer-{c["id"]}">
      <div class="wrap svc-offer-grid">
        <div>
          <h2 id="offer-{c["id"]}">What we offer</h2>
          <ul class="offer-list">{offers}</ul>
        </div>
        <div class="svc-aside">
          {service_figures(c)}
        </div>
      </div>
    </section>
    {service_work(c)}
    <section class="band svc-steps" aria-labelledby="steps-{c["id"]}">
      <div class="wrap">
        <h2 id="steps-{c["id"]}">How we work</h2>
        <ol class="pitch-steps">{steps}</ol>
      </div>
    </section>
    <section class="band svc-ongoing" aria-labelledby="stay-{c["id"]}">
      <div class="wrap narrow">
        <h2 id="stay-{c["id"]}">Ongoing support</h2>
        <p>{c["ongoing"]}</p>
      </div>
    </section>
    <section class="band svc-close">
      <div class="wrap">
        <h2>Tell us about the project.</h2>
        <div class="actions">
          <a class="btn" href="/contact">{bottom}</a>
          <a class="link" href="/services">All services</a>
        </div>
      </div>
    </section>
  </main>
"""
    return page(
        f"{c['title']} | MJL Collective",
        c["meta"],
        f"/services/{c['id']}",
        "services",
        body,
        sub=c["id"],
    )


def render_about():
    title = "Mitchell Lisa | MJL Collective"
    desc = "Mitchell Lisa is the founder of MJL Collective, a digital and brand studio. He works directly with founders, creators, athletes, and businesses, on a defined project or an ongoing relationship."
    body = f"""
  <main id="main">
    <section class="page-hero founder-hero">
      <div class="wrap">
        <p class="eyebrow">The studio</p>
        <h1>Mitchell Lisa</h1>
        <p class="role">Founder, MJL Collective</p>
        <p class="identity">He works directly with founders, creators, athletes, and businesses, on a single project or across an ongoing relationship.</p>
        <div class="actions">
          <a class="btn" href="/contact">Work With Mitchell</a>
        </div>
      </div>
    </section>
    <section class="founder-body">
      <div class="wrap founder">
        <div class="portrait"><picture><source type="image/avif" srcset="/assets/mitchell-560.avif?v=h2 560w, /assets/mitchell-840.avif?v=h2 840w, /assets/mitchell-1122.avif?v=h2 1122w" sizes="(min-width: 901px) 38vw, min(460px, 100vw)"><img src="/assets/mitchell-840.webp?v=h2" srcset="/assets/mitchell-560.webp?v=h2 560w, /assets/mitchell-840.webp?v=h2 840w, /assets/mitchell-1122.webp?v=h2 1122w" sizes="(min-width: 901px) 38vw, min(460px, 100vw)" alt="Mitchell Lisa in a black MJL Collective cap and a cream sweater" width="1122" height="1402" loading="lazy" decoding="async"></picture></div>
        <div class="text">
          <p class="how-statement">Built around the relationship.</p>
          <p>The work starts with what the business actually needs. A website, a brand, a campaign, a partnership, or the systems that keep things moving. Some relationships are a defined project. Others continue, with the studio managing and improving the work as the business changes.</p>
          <p>He stays close to the work. You are not handed to a rotating team. Current clients can write the studio in the client portal, ask for a website or content update, and see the requests already open.</p>
          <div class="actions">
            <a class="btn" href="/contact">Work With Mitchell</a>
            <a class="btn ghost" href="/work">Explore Our Work</a>
          </div>
        </div>
      </div>
    </section>
  </main>
"""
    return page(title, desc, "/about", "about", body)


def render_contact():
    title = "Contact | MJL Collective"
    desc = "Tell MJL Collective what you need. Share the business, the service, and the project, and the studio will write back."
    unsure = "Not sure yet, I\u2019d like to discuss my options."
    options = ['<option value="" disabled selected>Select a service</option>']
    for c in CAPABILITIES:
        options.append(f'<option value="{attr(c["title"])}">{esc(c["title"])}</option>')
    options.append(f'<option value="{attr(unsure)}">{esc(unsure)}</option>')
    body = f"""
  <main id="main">
    <section class="page-hero">
      <div class="wrap">
        <h1>Let&rsquo;s Talk About What You Need.</h1>
        <p class="identity" id="cost">Tell us about the business, the brand, or the project. We will write back with a clear next step.</p>
      </div>
    </section>
    <section class="meet on-light">
      <div class="wrap grid">
        <form class="cf" id="cf" novalidate>
          <input type="text" name="company" tabindex="-1" autocomplete="off" aria-hidden="true" class="hp">
          <div class="cf-grid">
            <label><span>Name</span><input name="name" required maxlength="200" autocomplete="name"></label>
            <label><span>Email</span><input name="email" type="email" required maxlength="200" autocomplete="email"></label>
            <label><span>Business or brand name <em>(optional)</em></span><input name="business" maxlength="200" autocomplete="organization"></label>
            <label><span>Website or social profile <em>(optional)</em></span><input name="website" maxlength="300" inputmode="url" autocapitalize="off" spellcheck="false" placeholder="yoursite.com or @name"></label>
            <label class="full"><span>What do you need?</span>
              <select name="service" required>
                {''.join(options)}
              </select>
            </label>
            <label class="full"><span>Project details</span><textarea name="message" required rows="6" maxlength="4000" placeholder="What you want to build, change, or hand off."></textarea></label>
          </div>
          <div class="cf-foot">
            <button class="btn" type="submit">Send Inquiry</button>
            <p class="cf-note" role="alert" hidden>Something went wrong. <a href="mailto:{EMAIL}?subject=MJL%20Collective%20inquiry">Email the studio instead</a>.</p>
          </div>
          <div class="cf-sent" hidden>
            <p class="big">Got it.</p>
            <p>Your inquiry is in the studio inbox. We will write back soon.</p>
          </div>
        </form>
        <aside>
          <div class="block">
            <h2>Email</h2>
            <p>Prefer to write directly? The note goes to the same inbox.</p>
            <a class="link" href="mailto:{EMAIL}">{EMAIL}</a>
          </div>
          <div class="block">
            <h2>Already a client?</h2>
            <p>Request an update, and follow it, in the client portal.</p>
            <a class="btn ghost" href="/clients">Client Portal</a>
          </div>
        </aside>
      </div>
    </section>
  </main>
"""
    return page(title, desc, "/contact", "contact", body, slim=True)


def render_404():
    title = "Page not found | MJL Collective"
    desc = "This page is not on the MJL Collective site."
    body = """
  <main id="main">
    <section class="page-hero">
      <div class="wrap">
        <h1>This page is not here.</h1>
        <p class="identity">The page you asked for is not on this site.</p>
        <div class="actions">
          <a class="btn" href="/">Back home</a>
          <a class="link" href="/work">Explore Our Work</a>
        </div>
      </div>
    </section>
  </main>
"""
    return page(title, desc, "/404", "", body, slim=True)


def render_sitemap():
    urls = ["/", "/work", "/services", "/businesses", "/creators", "/athletes", "/musicians", "/about", "/contact", "/privacy", "/terms", "/cookies", "/accessibility", "/sms-alerts"]
    urls += [f"/services/{c['id']}" for c in CAPABILITIES]
    urls += [f"/work/{w['slug']}" for w in published()]
    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        lines.append(f"  <url><loc>{SITE}{u if u != '/' else '/'}</loc><lastmod>2026-12-17</lastmod></url>")
    lines.append("</urlset>")
    return "\n".join(lines) + "\n"


def redirect_page(target, title):
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="robots" content="noindex">
  <link rel="canonical" href="{SITE}{target}">
  <meta http-equiv="refresh" content="0; url={target}">
  <title>{attr(title)}</title>
</head>
<body>
  <p><a href="{target}">{title.split(' | ')[0]}</a></p>
  <script defer src="/_vercel/insights/script.js"></script>
</body>
</html>
"""


def patch_legal(name, path):
    file = ROOT / name
    text = file.read_text()
    text = text.replace("MJL Collective LLC (formerly Lets Link LLC)", "MJL Collective LLC")
    text = re.sub(r"/assets/site\.css\?v=[^\"]+", f"/assets/site.css?v={V}", text)
    text = re.sub(r"/assets/site\.js\?v=[^\"]+", f"/assets/site.js?v={V}", text)
    text = re.sub(
        r"<header class=\"bar\"[\s\S]*?</nav>\s*",
        nav("", None).split("<body>\n  ", 1)[1],
        text,
        count=1,
    )
    # nav() includes the skip link and body open. The file already has body and skip.
    # The replacement above may have duplicated skip if the regex started at header.
    # We replaced from header, and nav()[1] starts at skip. Fix by using header-only.
    file.write_text(text)


def chrome_only():
    """Header and footer markup, without the body and skip link."""
    full = nav("")
    start = full.index("<header")
    return full[start:]


def footer_only(legal_current):
    full = foot("", slim=False, legal_current=legal_current)
    start = full.index("<footer")
    end = full.index("</footer>") + len("</footer>")
    return full[start:end]


def patch_legal_files():
    mapping = {
        "privacy.html": "/privacy",
        "terms.html": "/terms",
        "cookies.html": "/cookies",
        "accessibility.html": "/accessibility",
        "sms-alerts.html": "/sms-alerts",
    }
    header = chrome_only()
    for name, path in mapping.items():
        file = ROOT / name
        text = file.read_text()
        text = text.replace("MJL Collective LLC (formerly Lets Link LLC)", "MJL Collective LLC")
        text = re.sub(r"/assets/site\.css\?v=[^\"]+", f"/assets/site.css?v={V}", text)
        text = re.sub(r"/assets/site\.js\?v=[^\"]+", f"/assets/site.js?v={V}", text)
        text = re.sub(r"<header class=\"bar\"[\s\S]*?<main id=\"main\">", header + "\n  <main id=\"main\">", text, count=1)
        footer = footer_only(path)
        text = re.sub(r"<footer class=\"foot[\s\S]*?</footer>", footer, text, count=1)
        if "/_vercel/insights/script.js" not in text:
            text = text.replace("</body>", '  <script defer src="/_vercel/insights/script.js"></script>\n</body>', 1)
        file.write_text(text)
        src = ROOT / "tools" / "content" / name.replace(".html", ".head.html")
        if src.exists():
            head_txt = src.read_text().replace("MJL Collective LLC (formerly Lets Link LLC)", "MJL Collective LLC")
            src.write_text(head_txt)


DASH = re.compile(r"[\u2010\u2011\u2012\u2013\u2014\u2212-]")


def visible_bits(html):
    html = re.sub(r"<script[\s\S]*?</script>", " ", html, flags=re.I)
    html = re.sub(r"<style[\s\S]*?</style>", " ", html, flags=re.I)
    attrs = re.findall(r"(?:alt|placeholder|aria-label)=\"([^\"]*)\"", html)
    attrs += re.findall(r"<title>([^<]*)</title>", html)
    attrs += re.findall(r'<meta name="description" content="([^"]*)"', html)
    attrs += re.findall(r'<meta property="og:(?:title|description|image:alt)" content="([^"]*)"', html)
    attrs += re.findall(r'<meta name="twitter:card" content="([^"]*)"', html)
    text = re.sub(r"<[^>]+>", " ", html)
    bits = attrs + [text]
    decoded = []
    for bit in bits:
        bit = (
            bit.replace("&rsquo;", "\u2019")
            .replace("&ldquo;", "\u201c")
            .replace("&rdquo;", "\u201d")
            .replace("&amp;", "&")
            .replace("&quot;", '"')
            .replace("&#39;", "'")
        )
        decoded.append(bit)
    return decoded


ARROW = re.compile(r"[\u2190-\u21ff\u2794\u279c\u279e\u27a1\u25b6\u25ba\u25b8]")


def check_dashes(path, html):
    bad = []
    for bit in visible_bits(html):
        for m in DASH.finditer(bit):
            start = max(0, m.start() - 24)
            end = min(len(bit), m.end() + 24)
            bad.append(bit[start:end].replace("\n", " "))
            if len(bad) > 8:
                break
        for m in ARROW.finditer(bit):
            start = max(0, m.start() - 24)
            end = min(len(bit), m.end() + 24)
            bad.append(bit[start:end].replace("\n", " "))
    if bad:
        raise SystemExit(f"Dash punctuation in {path}:\n" + "\n".join(bad))


def check_banned(path, html):
    low = " ".join(visible_bits(html)).lower()
    for phrase in ("lets link", "south jersey", " new york", "nyc", "the village"):
        if phrase in low:
            raise SystemExit(f"Banned phrase {phrase!r} in {path}")


def main():
    items = published()
    outputs = {
        "index.html": render_home(),
        "work.html": render_work(),
        "services.html": render_capabilities(),
        "about.html": render_about(),
        "contact.html": render_contact(),
        "404.html": render_404(),
    }
    (ROOT / "work").mkdir(exist_ok=True)
    for i, w in enumerate(items):
        outputs[f"work/{w['slug']}.html"] = render_case(w, i, items)
    outputs["businesses.html"] = render_businesses()
    outputs["creators.html"] = render_creators()
    outputs["athletes.html"] = render_athletes()
    outputs["musicians.html"] = render_musicians()
    (ROOT / "services").mkdir(exist_ok=True)
    for c in CAPABILITIES:
        outputs[f"services/{c['id']}.html"] = render_capability(c)
    redirects = {
        "partners.html": ("/work", "Work | MJL Collective"),
    }
    for name, (target, title) in redirects.items():
        outputs[name] = redirect_page(target, title)
    for rel, html in outputs.items():
        check_dashes(rel, html)
        check_banned(rel, html)
        dest = ROOT / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(html)
        print("wrote", rel)
    (ROOT / "sitemap.xml").write_text(render_sitemap())
    print("wrote sitemap.xml")
    patch_legal_files()
    for name in ("privacy.html", "terms.html", "cookies.html", "accessibility.html", "sms-alerts.html"):
        text = (ROOT / name).read_text()
        if "Lets Link" in text:
            raise SystemExit(f"Lets Link still in {name}")
        check_banned(name, text)
        print("patched", name)
    for rel in ["capabilities.html"] + [f"capabilities/{c['id']}.html" for c in CAPABILITIES]:
        old = ROOT / rel
        if old.exists():
            old.unlink()
            print("removed", rel)
    cap_dir = ROOT / "capabilities"
    if cap_dir.is_dir() and not any(cap_dir.iterdir()):
        cap_dir.rmdir()
        print("removed capabilities/")


if __name__ == "__main__":
    main()
