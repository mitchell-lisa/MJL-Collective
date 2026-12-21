#!/usr/bin/env python3
"""Generate the public MJL Collective pages.

Edit WORK, WORK_GRID, or CAPABILITIES, then run from the repo root:

    python3 tools/render_site.py

A published client with a slug gets /work/<slug>. An upcoming client is listed
under Upcoming and does not get a page. Leave images empty until the work is
approved for public release. tools/ is not deployed.
"""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://mjlcollective.com"
V = "20261221a"
LOCK = "/assets/lockup-ink.svg?v=m11"
EMAIL = "mitchell@mjlcollective.com"

# status: "published" builds a case study. "upcoming" is named only, with no page and no images.
WORK = [
    {
        "slug": "annie-culbertson",
        "name": "Annie Culbertson",
        "summary": "Digital experience and website development.",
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
        "summary": "Ongoing strategy and execution of her weekly shoppable email newsletter.",
        "client": "Miranda Parker.",
        "opportunity": "A weekly shoppable email, carried as an ongoing engagement.",
        "involvement": "We handle the strategy and the execution of the newsletter, week by week.",
        "holds": "One issue is titled What I wore, Oct 28 to 31. The first look is a black leather jacket and light jeans. The same email is built for the desktop and the phone.",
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
        "title": "Digital experiences",
        "intro": "Websites, online stores and client portals.",
        "description": "We design and build websites, online stores and custom platforms. After launch, we can manage the site and keep improving it.",
        "scope": ["Website design and development", "Online stores and checkout", "Client portals and custom platforms", "Ongoing site management"],
        "also": ["websites", "commerce"],
        "seen": ["annie-culbertson", "denise-mercedes"],
    },
    {
        "id": "email",
        "title": "Email and audience",
        "intro": "Newsletters, campaigns and automated email.",
        "description": "We plan, write, design and send the emails your audience receives, from the first welcome to the weekly newsletter.",
        "scope": ["Newsletter strategy and management", "Shoppable emails and campaigns", "Welcome sequences and automation", "Subscriber growth"],
        "also": [],
        "seen": ["denise-mercedes", "miranda-parker"],
    },
    {
        "id": "brand",
        "title": "Brand and creative",
        "intro": "Visual identity, art direction and packaging.",
        "description": "We shape how your brand looks and sounds, then put it to work across your site, packaging and campaigns.",
        "scope": ["Brand strategy and positioning", "Visual identity and art direction", "Product packaging", "Creative direction and brand guidelines"],
        "also": ["brand-identity"],
        "seen": ["jenn-simmons", "perfeqtion-imaging"],
    },
    {
        "id": "partnerships",
        "title": "Partnerships and commerce",
        "intro": "Brand deals, sponsorships and product collaborations.",
        "description": "We find brands that fit your audience, pitch ideas and manage the relationship from the first conversation through the campaign.",
        "scope": ["Brand outreach and partnerships", "Sponsorships and campaign management", "Affiliate commerce", "Product collaborations"],
        "also": ["affiliate"],
        "seen": ["sweet-southern-prep"],
    },
    {
        "id": "intelligence",
        "title": "Intelligence and automation",
        "intro": "Custom software, AI tools and connected workflows.",
        "description": "We connect the tools you use and build software for the work your team repeats every day.",
        "scope": ["Custom AI tools and workflows", "Process automation", "Software integrations", "Internal tools and operating systems"],
        "also": [],
        "seen": [],
    },
    {
        "id": "analytics",
        "title": "Analytics and performance",
        "intro": "Site traffic, audience growth and campaign reporting.",
        "description": "We track where people come from, what they do on your site and which campaigns turn visits into inquiries or sales.",
        "scope": ["Website analytics", "Audience insights", "Campaign reporting", "Conversion and revenue optimization"],
        "also": [],
        "seen": [],
    },
]

# Key, project slug, name, external site (for projects without a full study),
# preview image, alternative text, short description, optional index fragment.
WORK_GRID = [
    ("annie", "annie-culbertson", "Annie Culbertson", None, "annie-work-d-1800.webp", "The ABC Styling lookbook", "Digital experience and website development.", None),
    ("denise", "denise-mercedes", "Denise Mercedes", None, "denise-home-d-1800.webp", "The Denise Mercedes home page", "Digital experience, website development, and weekly email.", None),
    ("miranda", "miranda-parker", "Miranda Parker", None, "miranda-email-d-1800.webp?v=20261103", "Miranda Parker’s weekly email", "A weekly shoppable email.", "weekly"),
    ("ashley", "sweet-southern-prep", "Sweet Southern Prep", None, "ashley-home-d-1800.webp", "The Sweet Southern Prep home page", "", None),
    ("jenn", "jenn-simmons", "Dr. Jenn Simmons", None, "jenn-portrait-tile-d-1800.webp", "Dr. Jenn Simmons", "Brand redevelopment and product packaging.", None),
    ("perfeqtion", "perfeqtion-imaging", "PerfeQTion Imaging", None, "perfeqtion-newest-hero-d-1800.webp", "The newest PerfeQTion Imaging homepage", "Brand redevelopment and product packaging.", None),
    ("loftus", "loftus-construction", "Loftus Construction", "https://www.loftusconstruction.com", "loftus-live-d-1800.webp", "The Loftus Construction site", "The live site for a heavy civil contractor, built around the projects and the people who build them.", None),
    ("marie", "marie-mccool", "Marie McCool", "https://mariemccool.com", "marie-home-d-1800.webp", "The Marie McCool home page", "A website for Marie’s lacrosse career, coaching and brand partnerships.", None),
    ("aspen", "aspen", "Aspen", "https://www.aspen-music.com", "aspen-home-d-1800.webp?v=20261116", "The Aspen home page", "Music, shows and booking information for Miami DJ and producer Aspen.", None),
    ("arden", "arden-collective", "Arden Collective", "https://ardencollective.co", "arden-home-d-1800.webp", "The Arden Collective home page", "A website for a talent agency representing digital creators.", None),
    ("lewiston", "lewiston-design-build", "Lewiston Design & Build", "https://lewistondesignbuild.com", "lewiston-projects-d-1800.webp", "The Lewiston projects page", "A portfolio of custom homes for Lewiston Design & Build.", None),
    ("simos", "simos-barbering", "Simo’s Barbering", "https://www.simosbarbering.com", "simos-top-d-1800.webp", "The Simo’s site", "A service menu and appointment booking for Simo’s Barbering.", None),
    ("george", "george-gravenstine-agency", "George Gravenstine Agency", "https://georgeinsurance.agency", "george-home-d-1800.webp", "The George Gravenstine home page", "A website for an agency offering auto, home and business insurance.", None),
    ("blue", "bluethreadz", "BlueThreadz", "https://www.bluethreadz.com", "bluethreadz-home-d-1800.webp", "The BlueThreadz home page", "An online catalog for custom embroidery, printing and apparel.", None),
    ("dorothy", "dorothys-flower-shop", "Dorothy’s Flower Shop", "https://www.dorothysflower.shop", "dorothy-home-d-1800.webp", "The Dorothy’s Flower Shop home page", "A website built around photography for Dorothy’s Flower Shop.", None),
]


# Every project has a permanent MJL page, including those with just one still.
for key, slug, name, url, image, alt, line, _ in WORK_GRID:
    if url:
        WORK.append({
            "name": name, "slug": slug, "status": "published",
            "summary": line, "url": url,
            "url_label": "Visit site",
            "still": image, "still_alt": alt, "shots": None,
            "disciplines": ["digital"],
        })


LOGOS = [
    ("/work/annie-culbertson", "/assets/logos/abc-styling.svg?v=20261010", 1011, 174, "wide", "ABC Styling", False),
    ("/work/denise-mercedes", "/assets/logos/denise-mercedes.svg?v=20261116", 1439, 260, "wide", "Denise Mercedes", False),
    ("/work/miranda-parker", "/assets/logos/miranda-parker.svg?v=20261109", 5460, 869, "wide", "Miranda Parker", False),
    ("/work/marie-mccool", "/assets/logos/marie-mccool.svg?v=20261116", 7656, 792, "wide", "Marie McCool", False),
    ("/work/aspen", "/assets/logos/aspen.webp?v=20261116", 1400, 228, "wide", "Aspen", False),
    ("/work/arden-collective", "/assets/logos/arden-seal-small.svg", 827, 985, "stack", "Arden Collective", False),
    ("/work/loftus-construction", "/assets/logos/loftus.webp?v=20261010", 1219, 305, "wide", "Loftus Construction", False),
    ("/work/lewiston-design-build", "/assets/logos/lewiston.webp?v=20261010", 520, 520, "stack", "Lewiston Design & Build", False),
    ("/work/simos-barbering", "/assets/logos/simos.webp?v=20261010", 1046, 571, "wide", "Simo\u2019s Barbering", False),
    ("/work/george-gravenstine-agency", "/assets/logos/george.webp?v=20261010", 799, 409, "wide", "George Gravenstine Insurance Agency", False),
    ("/work/bluethreadz", "/assets/logos/bluethreadz.webp?v=20261010", 1024, 156, "wide", "BlueThreadz", False),
    ("/work/dorothys-flower-shop", "/assets/logos/dorothy.webp", 700, 1337, "stack", "Dorothy\u2019s Flower Shop", False),
]

# Sweet Southern Prep, Dr. Jenn Simmons, and PerfeQTion Imaging use their real logos.
NAMES = [
    ("/work/sweet-southern-prep", "/assets/logos/sweet-southern-prep.png", 632, 111, "wide", "Sweet Southern Prep", False),
    ("/work/jenn-simmons", "/assets/logos/dr-jenn-simmons.png", 1220, 520, "wide", "Dr. Jenn Simmons", False),
    ("/work/perfeqtion-imaging", "/assets/logos/perfeqtion-imaging.png", 1084, 273, "wide", "PerfeQTion Imaging", False),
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

HOME_TITLE = "MJL Collective | We build the storefront. We keep it running."
HOME_DESC = (
    "MJL Collective builds custom storefronts and stays on to run them. "
    "A portal for edits in a sentence, automatic Instagram, ShopMy, LTK, and Substack sync, "
    "a weekly shoppable email, and a monthly site report."
)
HOME_LEAD = (
    "We build a custom storefront, then we stay on and run it. "
    "You get a portal where a change is one sentence. We do the edit. You do not have to touch the site."
)
HOME_MORE = (
    "Creators get Instagram, ShopMy, LTK, and Substack syncing on their own, plus a weekly shoppable email and list growth. "
    "Businesses get the site kept current and a monthly report on how it is doing. The work continues after launch."
)
HOW = (
    "We work as an extension of the business. We find what needs to be built, we build it, and we keep managing and improving it when the relationship calls for that. "
    "Some work is a single project. Some is ongoing management. Some is a longer partnership. "
    "The aim is a lighter operation, so the client can stay with the work they do best."
)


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


def head(title, desc, path, jsonld=None, css_v=None):
    url = SITE + path
    ver = css_v or V
    ld = f"\n  <script type=\"application/ld+json\">{jsonld}</script>" if jsonld else ""
    index_assets = ""
    if path in ("/", "/work", "/capabilities") or path.startswith(("/capabilities/", "/work/")):
        index_assets = f'\n  <link rel="stylesheet" href="/assets/indices.css?v={V}">'
    if path == "/work":
        index_assets += f'\n  <script defer src="/assets/indices.js?v={V}"></script>'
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
  <link rel="stylesheet" href="/assets/site.css?v={ver}">{index_assets}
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

    cap_on = here == "capabilities"
    cap_cls = "has-sub current-section" if cap_on else "has-sub"
    cap_a = ' aria-current="page"' if cap_on and not sub else ""
    items = ['<li><a href="/capabilities">All capabilities</a></li>']
    for c in CAPABILITIES:
        mark = ' aria-current="page"' if sub == c["id"] else ""
        items.append(f'<li><a href="/capabilities/{c["id"]}"{mark}>{c["title"]}</a></li>')
    cap_items = "".join(items)
    return f"""<body>
  <a class="skip" href="#main">Skip to the content</a>
  <header class="bar" id="top">
    <div class="wrap">
      <a class="home" href="/" aria-label="MJL Collective, home"><img src="{LOCK}" alt="MJL Collective" width="634" height="164"></a>
      <nav class="nav" aria-label="Main">
        <ul>
          <li><a href="/work"{cur("work")}>Work</a></li>
          <li class="{cap_cls}">
            <a href="/capabilities"{cap_a}>Capabilities</a>
            <button class="sub-toggle" type="button" aria-expanded="false" aria-controls="nav-cap-sub" aria-label="Capability sections"></button>
            <ul class="sub" id="nav-cap-sub">
              {cap_items}
            </ul>
          </li>
          <li><a href="/about"{cur("about")}>About</a></li>
          <li><a href="/contact"{cur("contact")}>Contact</a></li>
          <li class="sep"><a href="/clients">Client login</a></li>
        </ul>
      </nav>
      <div class="tools">
        <a class="login" href="/clients">Client login</a>
        <button class="menu-btn" type="button" aria-expanded="false" aria-controls="drawer">Menu</button>
      </div>
    </div>
  </header>
  <nav class="drawer" id="drawer" aria-label="Menu">
    <ul>
      <li><a href="/work"{cur("work")}>Work</a></li>
      <li class="has-sub">
        <div class="drawer-row">
          <a href="/capabilities"{cap_a}>Capabilities</a>
          <button class="sub-toggle" type="button" aria-expanded="false" aria-controls="drawer-cap-sub" aria-label="Capability sections"></button>
        </div>
        <ul class="sub" id="drawer-cap-sub" hidden>
          {cap_items}
        </ul>
      </li>
      <li><a href="/about"{cur("about")}>About</a></li>
      <li><a href="/contact"{cur("contact")}>Contact</a></li>
      <li><a href="/clients">Client login</a></li>
    </ul>
    <p class="mail">Or email us at <a href="mailto:{EMAIL}">{EMAIL}</a></p>
  </nav>
"""


def foot(here, slim=False, legal_current=None):
    def a(href, label, key):
        cur = ' aria-current="page"' if here == key else ""
        return f'<li><a href="{href}"{cur}>{label}</a></li>'

    links = [
        a("/work", "Work", "work"),
        a("/capabilities", "Capabilities", "capabilities"),
        a("/about", "About", "about"),
        a("/contact", "Contact", "contact"),
        '<li><a href="/clients">Client login</a></li>',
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
        <h2>Tell us what the business needs.</h2>
        <div>
          <a class="btn" href="/contact">Work With Us</a>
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
        parts.append(f'<a class="inline" href="/capabilities/{c["id"]}">{c["title"]}</a>')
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


def service_list():
    rows = []
    for c in CAPABILITIES:
        aliases = "".join(f'<span id="{a}" class="jump"></span>' for a in c["also"])
        name = esc(c["title"].replace(" and ", " & "))
        rows.append(f"""
        <li id="{c["id"]}">{aliases}
          <a href="/capabilities/{c["id"]}">
            <span class="service-name">{name}</span>
            <span class="service-summary">{esc(c["intro"])}</span>
          </a>
        </li>""")
    return f'<ul class="service-list">{"".join(rows)}</ul>'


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
        if len(item) > 2:
            return li(item, hidden)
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
    <section class="clients" aria-labelledby="clients-h">
      <div class="wrap">
        <div class="clients-head">
          <h2 id="clients-h">People we work with.</h2>
          <a class="link" href="/work">See the work</a>
        </div>
        <div class="trusted-row">
          <div class="trusted-view">
            <div class="trusted-track">
              <ul>{first}</ul>
              <ul aria-hidden="true">{second}</ul>
            </div>
          </div>
        </div>
      </div>
    </section>"""


def portal_block():
    return f"""
    <section class="portal-feature" aria-labelledby="portal-h">
      <div class="wrap portal-in">
        <div class="room-words">
          <h2 id="portal-h">Your own client portal.</h2>
          <p>Send a change in a sentence. We reply in the same thread.</p>
          <a class="link" href="/clients">Client login</a>
        </div>
        {plates("portal", "/clients")}
      </div>
    </section>"""


def how_block(anchor="how"):
    return f"""
    <section class="band" id="{anchor}">
      <div class="wrap two">
        <h2>How we work</h2>
        <div>
          <p>We take on individual projects and ongoing work. We agree on the scope and cost before we begin.</p>
          <a class="link" href="/contact">Start a project</a>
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
          </div>
          <div class="cf-sent" hidden>
            <p class="big">Got it.</p>
            <p>We will send your preview within a day.</p>
          </div>
        </form>
      </div>
    </section>"""


def inquiry_form(source, account_label, line, placeholder):
    """Studio inquiry. Posts to the existing contact API. No error copy until a send fails."""
    return f"""
    <section class="band inquiry" id="inquiry" aria-labelledby="inquiry-h">
      <div class="wrap">
        <h2 id="inquiry-h">Work with us</h2>
        <p class="line">{esc(line)}</p>
        <form class="cf inquiry-form" data-from="{attr(source)}" novalidate>
          <input type="text" name="company" tabindex="-1" autocomplete="off" aria-hidden="true" class="hp">
          <div class="cf-grid">
            <label><span>Name</span><input name="name" required maxlength="200" autocomplete="name"></label>
            <label><span>Email</span><input name="email" type="email" required maxlength="200" autocomplete="email"></label>
            <label class="full"><span>{esc(account_label)}</span><input name="business" maxlength="200" autocomplete="organization"></label>
            <label class="full"><span>What do you need help with?</span><textarea name="message" required rows="5" maxlength="3800" placeholder="{attr(placeholder)}"></textarea></label>
          </div>
          <div class="cf-foot">
            <button class="btn" type="submit">Send message</button>
          </div>
          <div class="cf-sent" hidden>
            <p class="big">Got it.</p>
            <p>Your message is in the studio inbox. We will write back soon.</p>
          </div>
        </form>
      </div>
    </section>"""


HOME_V = "20261221a"


def home_nav():
    return f"""<body class="home">
  <a class="skip" href="#main">Skip to the content</a>
  <header class="bar" id="top">
    <div class="wrap">
      <a class="home" href="/" aria-label="MJL Collective, home"><img src="{LOCK}" alt="MJL Collective" width="634" height="164"></a>
      <nav class="nav" aria-label="Main">
        <ul>
          <li><a href="/work">Work</a></li>
          <li><a href="/capabilities">Capabilities</a></li>
          <li><a href="/clients">Client Portal</a></li>
          <li><a href="/contact">Contact</a></li>
        </ul>
      </nav>
      <div class="tools">
        <button class="menu-btn" type="button" aria-expanded="false" aria-controls="drawer">Menu</button>
      </div>
    </div>
  </header>
  <nav class="drawer" id="drawer" aria-label="Menu">
    <ul>
      <li><a href="/work">Work</a></li>
      <li><a href="/capabilities">Capabilities</a></li>
      <li><a href="/clients">Client Portal</a></li>
      <li><a href="/contact">Contact</a></li>
    </ul>
  </nav>
"""


def home_foot():
    return f"""
  <footer class="studio-foot">
    <div class="wrap">
      <a class="studio-sign" href="/" aria-label="MJL Collective, home"><img src="{LOCK}" alt="MJL Collective" width="634" height="164" loading="lazy"></a>
      <div class="studio-legal">
        <a href="/privacy">Privacy</a>
        <a href="/terms">Terms</a>
        <a href="/cookies">Cookies</a>
        <a href="/accessibility">Accessibility</a>
        <a href="/sms-alerts">SMS Alerts</a>
      </div>
    </div>
  </footer>

  <script src="/assets/site.js?v={V}"></script>
  <script defer src="/_vercel/insights/script.js"></script>
</body>
</html>
"""


def render_home():
    desc = (
        "MJL Collective builds websites, digital platforms, and ongoing care "
        "for founders, creators, and businesses."
    )
    title = "MJL Collective | Websites, platforms, and ongoing care"
    jsonld = (
        '{"@context":"https://schema.org","@type":"ProfessionalService",'
        '"name":"MJL Collective LLC","legalName":"MJL Collective LLC","alternateName":"MJL Collective",'
        f'"url":"{SITE}","email":"{EMAIL}","image":"{SITE}/assets/og.png",'
        f'"description":"{desc}",'
        '"founder":{"@type":"Person","name":"Mitchell Lisa","image":"'
        + SITE
        + '/assets/mitchell-square-512.webp"},'
        '"knowsAbout":["websites and rebuilds","creator and brand platforms","portals and automation","ongoing hosting and care"]}'
    )
    body = """
  <main id="main">
    <section class="studio-hero" aria-labelledby="hello">
      <div class="wrap">
        <h1 id="hello">MJL Collective builds websites, digital platforms, and ongoing care for founders, creators, and businesses.</h1>
        <div class="studio-hero-row">
          <a class="studio-cta" href="/contact">Start a project</a>
          <div class="studio-float">
            <a class="frame frame-annie" href="/work/annie-culbertson">
              <img src="/assets/shots/annie-live-d-1800.webp" alt="ABC Styling home page, with Annie in a black coat beside the wordmark" width="1800" height="1125" fetchpriority="high" decoding="async" loading="eager">
            </a>
            <a class="frame frame-annie-phone" href="/work/annie-culbertson">
              <img src="/assets/shots/annie-home-p-720.webp" alt="ABC Styling on a phone, Annie in a black cape" width="720" height="1558" decoding="async" loading="eager">
            </a>
            <a class="frame frame-denise" href="/work/denise-mercedes">
              <img src="/assets/shots/denise-home-p-720.webp" alt="Denise Mercedes home page on a phone, Denise in an olive dress at night" width="720" height="1558" decoding="async" loading="eager">
            </a>
          </div>
        </div>
      </div>
    </section>

    <section class="studio-work" aria-labelledby="work-h">
      <div class="wrap">
        <div class="studio-work-head">
          <h2 id="work-h" class="studio-kicker">Selected work</h2>
          <a class="studio-quiet" href="/work">All work</a>
        </div>
        <article class="piece piece-a">
          <a class="frame" href="/work/annie-culbertson">
            <img src="/assets/shots/annie-work-d-1800.webp" alt="The ABC Styling lookbook" width="1800" height="1125" decoding="async" loading="lazy">
          </a>
          <dl class="meta">
            <div><dt>Client</dt><dd><a href="/work/annie-culbertson">Annie Culbertson</a></dd></div>
            <div><dt>Type</dt><dd>Website</dd></div>
            <div><dt>Year</dt><dd>2026</dd></div>
          </dl>
        </article>
        <article class="piece piece-b">
          <a class="frame" href="/work/denise-mercedes">
            <img src="/assets/shots/denise-home-d-1800.webp" alt="Denise Mercedes home page, Denise in an olive dress on a city street at night" width="1800" height="1125" decoding="async" loading="lazy">
          </a>
          <dl class="meta">
            <div><dt>Client</dt><dd><a href="/work/denise-mercedes">Denise Mercedes</a></dd></div>
            <div><dt>Type</dt><dd>Website and email</dd></div>
            <div><dt>Year</dt><dd>2026</dd></div>
          </dl>
        </article>
        <article class="piece piece-c">
          <a class="frame" href="/work/sweet-southern-prep">
            <img src="/assets/shots/ashley-home-d-1800.webp" alt="Sweet Southern Prep home page" width="1440" height="900" decoding="async" loading="lazy">
          </a>
          <dl class="meta">
            <div><dt>Client</dt><dd><a href="/work/sweet-southern-prep">Sweet Southern Prep</a></dd></div>
            <div><dt>Type</dt><dd>Website</dd></div>
            <div><dt>Year</dt><dd>2026</dd></div>
          </dl>
        </article>
      </div>
    </section>

    <section class="studio-caps" aria-labelledby="cap-h">
      <div class="wrap">
        <h2 id="cap-h" class="studio-kicker">Capabilities</h2>
        <div class="cap-index">
          <a class="cap-row" href="/capabilities/digital">
            <span class="num">01</span>
            <strong>Websites &amp; Rebuilds</strong>
            <p>A new site, or a rebuild of the one a business already runs.</p>
          </a>
          <a class="cap-row" href="/capabilities/brand">
            <span class="num">02</span>
            <strong>Creator &amp; Brand Platforms</strong>
            <p>Sites and brand systems for founders and creators whose name is the practice.</p>
          </a>
          <a class="cap-row" href="/capabilities/intelligence">
            <span class="num">03</span>
            <strong>Portals &amp; Automation</strong>
            <p>A private client portal, and the workflows that carry a request through to a finished change.</p>
          </a>
          <a class="cap-row" href="/contact">
            <span class="num">04</span>
            <strong>Ongoing Hosting &amp; Care</strong>
            <p>Hosting, edits, and the steady care that keeps a site current after it launches.</p>
          </a>
        </div>
      </div>
    </section>

    <section class="studio-contact" aria-labelledby="invite">
      <div class="wrap">
        <h2 id="invite"><a href="/contact">Tell us what you want built.</a></h2>
      </div>
    </section>
  </main>
"""
    return head(title, desc, "/", jsonld, css_v=HOME_V) + home_nav() + body + home_foot()


def client_card(row, eager=False):
    key, slug, name, _, image, alt, line, anchor = row
    idattr = f' id="{anchor}"' if anchor else ""
    loading = "eager" if eager else "lazy"
    if image:
        fit = " contain-shot" if key == "perfeqtion" else ""
        media = f'<img class="{fit.strip()}" src="/assets/shots/{image}" alt="{attr(alt)}" width="1440" height="900" loading="{loading}" decoding="async">' if fit else f'<img src="/assets/shots/{image}" alt="{attr(alt)}" width="1440" height="900" loading="{loading}" decoding="async">'
    else:
        media = f'<span class="type-tile">{esc(name)}</span>'
    caption = f" {esc(line)}" if line else ""
    return f'<a class="client" href="/work/{slug}"{idattr}>{media}<span><strong>{esc(name)}</strong>{caption}</span></a>'


def grid_for(keys, label):
    by = {row[0]: row for row in WORK_GRID}
    cards = "".join(client_card(by[key], i < 2) for i, key in enumerate(keys))
    return f'<section class="client-grid wrap" aria-label="{label}">{cards}</section>'


def work_index():
    labels = {
        "annie": "Website & lookbook",
        "denise": "Website & email",
        "miranda": "Email",
        "ashley": "Partnerships",
        "jenn": "Identity & packaging",
        "perfeqtion": "Identity & packaging",
        "loftus": "Live site",
        "simos": "Website & booking",
        "blue": "Website & catalog",
    }
    # On the index, show the full home page and the uncropped portrait.
    shots = {"annie": "annie-live-d-1800.webp", "jenn": "jenn-portrait-d-1800.webp"}
    rows = []
    for key, slug, name, _, image, _, _, anchor in WORK_GRID:
        idattr = f' id="{anchor}"' if anchor else ""
        loading = "lazy" if rows else "eager"
        rows.append(f"""
          <li><a href="/work/{slug}"{idattr}>
            <img src="/assets/shots/{attr(shots.get(key, image))}" alt="" loading="{loading}" decoding="async">
            <span>{esc(name)}</span><small>{esc(labels.get(key, "Website"))}</small>
          </a></li>""")
    return f"""
    <section class="wrap index-layout work-index" aria-labelledby="work-h">
      <h1 class="index-title" id="work-h">Work</h1>
      <div class="work-preview" aria-hidden="true"></div>
      <ul class="work-list">{''.join(rows)}
      </ul>
    </section>"""


def render_work():
    title = "Work | MJL Collective"
    desc = "Work by MJL Collective: Annie Culbertson, Denise Mercedes, Miranda Parker, Ashley of Sweet Southern Prep, Dr. Jenn Simmons, PerfeQTion Imaging, Loftus Construction, Marie McCool, Aspen, Arden Collective, Lewiston Design and Build, Simo\u2019s Barbering, George Gravenstine Agency, BlueThreadz, and Dorothy\u2019s Flower Shop."
    body = f"""
  <main id="main">
    {work_index()}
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
      <a class="btn" href="#inquiry">Work with us</a>
    </div>
    {grid_for(["arden", "loftus", "lewiston", "simos", "blue", "dorothy"], "Business work")}
    <div class="wrap more-work"><a class="link" href="/work">See all the work</a></div>
    <section class="band">
      <div class="wrap">
        <h2>What stays with us</h2>
        <ol class="pitch-steps">
          <li><strong>The storefront</strong><p>Custom, on its own domain, for the work the business already does.</p></li>
          <li><strong>The portal</strong><p>Request an edit in a sentence. We reply in the same thread.</p></li>
          <li><strong>The upkeep</strong><p>We keep the site current and send a monthly report. You never have to touch it.</p></li>
        </ol>
      </div>
    </section>
    {portal_block()}
    {inquiry_form(
        "Businesses",
        "Business",
        "Tell us what the business needs. We will say what it takes, and what it costs, before anyone starts.",
        "The storefront, the email, the upkeep, or all of it.",
    )}
"""
    return pitch_page(
        "/businesses",
        "Businesses | MJL Collective",
        "For businesses. A custom storefront, then the upkeep: edits in a sentence, a monthly site report, and you never have to touch it.",
        "For businesses",
        "A storefront you do not have to run.",
        "We build it for the business, then we keep it. Edits in a sentence, a monthly report, and the site stays current without you.",
        rest,
    )


def render_creators():
    rest = f"""
    <div class="wrap pitch-actions">
      <a class="btn" href="#inquiry">Work with us</a>
    </div>
    {grid_for(["annie", "miranda", "denise"], "Creator work")}
    <section class="band">
      <div class="wrap">
        <h2>How it works</h2>
        <ol class="pitch-steps">
          <li><strong>The storefront</strong><p>Custom, on your domain.</p></li>
          <li><strong>It stays in sync</strong><p>Instagram, ShopMy, LTK, and Substack update on their own.</p></li>
          <li><strong>We keep running it</strong><p>Weekly shoppable email, list growth, and a monthly report. Other edits go through your portal.</p></li>
        </ol>
      </div>
    </section>
    <section class="band" id="brand-partnerships">
      <div class="wrap two">
        <h2>Brand partnership management</h2>
        <div>
          <p>We pitch brands for you, build and keep the relationships, and secure paid campaigns. We work on commission.</p>
          <p>In the work: <a class="inline" href="/work/sweet-southern-prep">Ashley, Sweet Southern Prep</a>.</p>
          <a class="link" href="/contact?service=partnerships">Ask about brand partnerships</a>
        </div>
      </div>
    </section>
    <section class="band">
      <div class="wrap">
        <h2>Questions</h2>
        <div class="qa">
          <article>
            <h3>How is this different from Linktree or Coreli?</h3>
            <p>A custom storefront on your domain. The shop and the weekly email keep running. You do not update it yourself.</p>
          </article>
          <article>
            <h3>Do I have to update it?</h3>
            <p>No. The accounts sync, and anything else is one sentence in your portal.</p>
          </article>
          <article>
            <h3>Can I keep my current site or domain?</h3>
            <p>Yes. We move it over, then we keep it.</p>
          </article>
        </div>
      </div>
    </section>
    {inquiry_form(
        "Creators",
        "Instagram or site",
        "Tell us about the account and what you want running. We will say what it takes, and what it costs, before anyone starts.",
        "The storefront, the weekly email, the sync, or all of it.",
    )}
"""
    return pitch_page(
        "/creators",
        "Creators | MJL Collective",
        "For creators. A custom storefront that stays current: Instagram, ShopMy, LTK, and Substack sync on their own, with a weekly shoppable email and list growth.",
        "For creators",
        "A storefront that stays current.",
        "Instagram, ShopMy, LTK, and Substack sync on their own. We run the weekly shoppable email and grow the list. Any other change is one sentence in your portal.",
        rest,
    )


def render_athletes():
    rest = f"""
    <div class="wrap pitch-actions">
      <a class="btn" href="/contact">Start your site</a>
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
      <a class="btn" href="/contact">Start your site</a>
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
    if w.get("still"):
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
        fact("The client", w.get("client"))
        + fact("The opportunity", w.get("opportunity") or "")
        + fact("Our involvement", w.get("involvement") or "")
        + fact("Disciplines", discipline_links(w["disciplines"]))
        + fact("What it holds", w.get("holds") or "")
    )
    body = f"""
  <main id="main" class="project-page">
    <section class="page-hero case-hero">
      <div class="wrap">
        <a class="index-back" href="/work">All work</a>
        <h1>{esc(w["name"])}</h1>
        <p class="case-summary">{esc(w["summary"])}</p>
      </div>
    </section>
    <div class="wrap {layout}">
      {art_col}
      <div>
        <dl class="facts">{facts}
        </dl>
        <div class="project-actions">
          {external}
          <a class="link" href="/contact?service={w["disciplines"][0]}">Start a project</a>
        </div>
        {trail_html}
      </div>
    </div>
    {extra_block}
  </main>
"""
    return page(title, desc, f"/work/{w['slug']}", "work", body, sub=w["slug"])


def render_capabilities():
    body = f"""
  <main id="main">
    <section class="wrap services-page" aria-labelledby="cap-h">
      <h1 class="index-title" id="cap-h">Capabilities</h1>
      {service_list()}
    </section>
    {how_block("ongoing")}
  </main>
"""
    return page("Capabilities | MJL Collective",
                "Websites, email campaigns, brand identity, partnerships, automation and analytics.",
                "/capabilities", "capabilities", body)


def render_capability(c):
    name = esc(c["title"].replace(" and ", " & "))
    scope = "".join(f"<li>{esc(item)}</li>" for item in c["scope"])
    related = []
    for slug in c["seen"]:
        w = by_slug(slug)
        if w["status"] == "published":
            related.append(f'<a href="/work/{slug}">{esc(w["name"])}</a>')
    if not related:
        related.append('<a href="/work">All work</a>')
    body = f"""
  <main id="main">
    <article class="wrap service-page">
      <a href="/capabilities" class="index-back">All capabilities</a>
      <h1>{name}</h1>
      <p>{esc(c["description"])}</p>
      <ul class="service-scope">{scope}</ul>
      <div class="service-links">
        <a class="btn" href="/contact?service={c["id"]}">Start a project</a>
        <div>{' '.join(related)}</div>
      </div>
    </article>
  </main>
"""
    return page(f"{c['title']} | MJL Collective", c["description"],
                f"/capabilities/{c['id']}", "capabilities", body, sub=c["id"], slim=True)


def render_about():
    title = "About Mitchell Lisa | MJL Collective"
    desc = "Mitchell Lisa runs the studio."
    body = f"""
  <main id="main">
    <section class="page-hero">
      <div class="wrap">
        <h1>Mitchell Lisa</h1>
        <p class="identity">Mitchell Lisa runs the studio.</p>
      </div>
    </section>
    <section class="founder-body">
      <div class="wrap founder">
        <div class="portrait"><picture><source type="image/avif" srcset="/assets/mitchell-560.avif?v=h2 560w, /assets/mitchell-840.avif?v=h2 840w, /assets/mitchell-1122.avif?v=h2 1122w" sizes="(min-width: 901px) 38vw, min(460px, 100vw)"><img src="/assets/mitchell-840.webp?v=h2" srcset="/assets/mitchell-560.webp?v=h2 560w, /assets/mitchell-840.webp?v=h2 840w, /assets/mitchell-1122.webp?v=h2 1122w" sizes="(min-width: 901px) 38vw, min(460px, 100vw)" alt="Mitchell Lisa in a black MJL Collective cap and a cream sweater" width="1122" height="1402" loading="lazy" decoding="async"></picture></div>
        <div class="text">
          <p>The studio builds, manages, and optimizes the infrastructure behind a client&rsquo;s business. That is the site, the brand, the marketing, the partnerships, and the systems the work runs on.</p>
          <p>{HOW}</p>
          <p>Current clients send a change through the client portal and get a reply in the same thread.</p>
          <div class="actions">
            <a class="btn" href="/work">Explore Our Work</a>
            <a class="link" href="/contact">Work With Us</a>
          </div>
        </div>
      </div>
    </section>
  </main>
"""
    return page(title, desc, "/about", "about", body)


def render_contact():
    services = "".join(
        f'<option value="{c["id"]}">{esc(c["title"])}</option>' for c in CAPABILITIES
    )
    title = "Contact | MJL Collective"
    desc = "Tell MJL Collective what the business needs. We will say what it needs, and what it costs, before anyone signs anything."
    body = f"""
  <main id="main">
    <section class="page-hero">
      <div class="wrap">
        <h1>Work with us</h1>
        <p class="identity" id="cost">Tell us what the business needs. We will say what it needs, and what it costs, before anyone signs anything.</p>
      </div>
    </section>
    <section class="meet on-light">
      <div class="wrap grid">
        <form class="cf" id="cf" novalidate>
          <input type="text" name="company" tabindex="-1" autocomplete="off" aria-hidden="true" class="hp">
          <div class="cf-grid">
            <label><span>Name</span><input name="name" required maxlength="200" autocomplete="name"></label>
            <label><span>Business</span><input name="business" maxlength="200" autocomplete="organization"></label>
            <label><span>Email</span><input name="email" type="email" required maxlength="200" autocomplete="email"></label>
            <label><span>Phone <em>(optional)</em></span><input name="phone" type="tel" maxlength="60" autocomplete="tel"></label>
            <label class="full"><span>Service <em>(optional)</em></span>
              <select name="service"><option value="">Not sure yet</option>{services}</select>
            </label>
            <label class="full"><span>What do you need help with?</span><textarea name="message" required rows="6" maxlength="3960" placeholder="A site, a brand, a newsletter, partnerships, or the systems behind the business."></textarea></label>
          </div>
          <div class="cf-foot">
            <button class="btn" type="submit">Send message</button>
          </div>
          <div class="cf-sent" hidden>
            <p class="big">Got it.</p>
            <p>Your message is in the studio inbox. We will write back soon.</p>
          </div>
        </form>
        <aside>
          <div class="block">
            <h2>Email</h2>
            <p>Your message goes to the studio inbox. We write back.</p>
            <a class="link" href="mailto:{EMAIL}">{EMAIL}</a>
          </div>
          <div class="block">
            <h2>Already a client?</h2>
            <p>Send changes through the client portal.</p>
            <a class="link" href="/clients">Client login</a>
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
    urls = ["/", "/work", "/capabilities", "/businesses", "/creators", "/athletes", "/musicians", "/about", "/contact", "/privacy", "/terms", "/cookies", "/accessibility", "/sms-alerts"]
    urls += [f"/capabilities/{c['id']}" for c in CAPABILITIES]
    urls += [f"/work/{w['slug']}" for w in published()]
    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        if u in ("/", "/work", "/businesses", "/creators", "/contact", "/work/loftus-construction"):
            modified = "2026-12-21"
        elif u.startswith(("/work", "/capabilities")) or u in ("/athletes", "/musicians"):
            modified = "2026-12-18"
        else:
            modified = "2026-12-17"
        lines.append(f"  <url><loc>{SITE}{u}</loc><lastmod>{modified}</lastmod></url>")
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


def check_dashes(path, html):
    bad = []
    for bit in visible_bits(html):
        for m in DASH.finditer(bit):
            start = max(0, m.start() - 24)
            end = min(len(bit), m.end() + 24)
            bad.append(bit[start:end].replace("\n", " "))
            if len(bad) > 8:
                break
    if bad:
        raise SystemExit(f"Dash punctuation in {path}:\n" + "\n".join(bad))


def check_banned(path, html):
    low = " ".join(visible_bits(html)).lower()
    for phrase in ("lets link", "south jersey", " new york", "nyc", "the village"):
        if phrase in low:
            raise SystemExit(f"Banned phrase {phrase!r} in {path}")


def check_forefront(path, html):
    if "Something went wrong" in html:
        raise SystemExit(f"Error fallback is in the initial HTML for {path}")
    if path in ("index.html", "businesses.html", "creators.html"):
        low = html.lower()
        for phrase in ("free preview", "see a site first", "website concept", "request my preview"):
            if phrase in low:
                raise SystemExit(f"{phrase!r} still in {path}")


def main():
    items = published()
    outputs = {
        "index.html": render_home(),
        "work.html": render_work(),
        "capabilities.html": render_capabilities(),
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
    for c in CAPABILITIES:
        outputs[f"capabilities/{c['id']}.html"] = render_capability(c)
    redirects = {
        "services.html": ("/capabilities", "Capabilities | MJL Collective"),
        "partners.html": ("/work", "Work | MJL Collective"),
    }
    for name, (target, title) in redirects.items():
        outputs[name] = redirect_page(target, title)
    for rel, html in outputs.items():
        check_dashes(rel, html)
        check_banned(rel, html)
        check_forefront(rel, html)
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


if __name__ == "__main__":
    main()
