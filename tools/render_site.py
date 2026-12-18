#!/usr/bin/env python3
"""Generate the public MJL Collective pages.

Edit WORK, WORK_GRID or CAPABILITIES, then run from the repo root:

    python3 tools/render_site.py

A published client with a slug gets /work/<slug>. Reserve images for
work approved for public release. tools/ is not deployed.
"""

from pathlib import Path
import re

import studio

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://mjlcollective.com"
V = "20261217studio2"
EMAIL = "mitchell@mjlcollective.com"

# A published entry builds a case study.
WORK = [
    {
        "slug": "annie-culbertson",
        "name": "ABC Styling",
        "summary": "A lookbook and booking site for stylist Annie Culbertson.",
        "url": "https://www.anniebculbertson.com",
        "shots": "annie",
        "extra": "annie-lookbook",
        "status": "published",
    },
    {
        "slug": "denise-mercedes",
        "name": "Denise Mercedes",
        "summary": "A website, shoppable outfits and a weekly email.",
        "url": "https://www.denisemmercedes.com",
        "shots": "denise",
        "extra": None,
        "status": "published",
    },
    {
        "slug": "miranda-parker",
        "name": "Miranda Parker",
        "summary": "We design and send Miranda’s weekly shopping newsletter.",
        "url": "https://www.instagram.com/mirandaparker/",
        "shots": "miranda",
        "extra": None,
        "status": "published",
    },
    {
        "slug": "sweet-southern-prep",
        "name": "Sweet Southern Prep",
        "summary": "We find and manage paid brand partnerships for Ashley.",
        "url": "https://sweetsouthernprep.com/",
        "still": "ashley-home-d-1800.webp",
        "still_alt": "The Sweet Southern Prep home page",
        "shots": None,
        "extra": None,
        "status": "published",
    },
    {
        "slug": "jenn-simmons",
        "name": "Dr. Jenn Simmons",
        "summary": "A new visual identity and product packaging for Dr. Simmons.",
        "url": "https://www.perfeqtionimaging.com/",
        "still": "jenn-portrait-d-1800.webp",
        "still_alt": "Dr. Jenn Simmons",
        "shots": None,
        "extra": None,
        "status": "published",
    },
    {
        "slug": "perfeqtion-imaging",
        "name": "PerfeQTion Imaging",
        "summary": "A new identity and packaging for the Terrain Test.",
        "url": "https://www.perfeqtionimaging.com/",
        "still": "perfeqtion-newest-hero-d-1800.webp",
        "still_alt": "The newest PerfeQTion Imaging homepage",
        "still2": "terrain-test-new-version.png",
        "still2_alt": "The Terrain Test box",
        "shots": None,
        "extra": None,
        "status": "published",
    },
]


CAPABILITIES = [
    {
        "id": "digital",
        "title": "Web Design",
        "items": "We design, build and maintain websites and online stores.",
        "also": ["websites", "commerce"],
        "seen": ["annie-culbertson", "denise-mercedes"],
    },
    {
        "id": "email",
        "title": "Email Marketing",
        "items": "We plan, write and send newsletters, launches and automated emails.",
        "also": [],
        "seen": ["denise-mercedes", "miranda-parker"],
    },
    {
        "id": "brand",
        "title": "Brand Identity",
        "items": "We design logos, packaging and brand guidelines.",
        "also": ["brand-identity"],
        "seen": ["jenn-simmons", "perfeqtion-imaging"],
    },
    {
        "id": "partnerships",
        "title": "Partnerships",
        "items": "We pitch brands, negotiate deals and manage campaigns.",
        "also": ["affiliate"],
        "seen": ["sweet-southern-prep"],
    },
    {
        "id": "intelligence",
        "title": "Automation",
        "items": "We connect your tools and automate routine tasks.",
        "also": [],
        "seen": [],
    },
    {
        "id": "analytics",
        "title": "Analytics",
        "items": "We track visits, sales and signups so you can see what works.",
        "also": [],
        "seen": [],
    },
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

LEDE = "MJL Collective designs websites, builds brands and manages campaigns."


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
        klass = "plate d"
    else:
        widths = (360, 720, 1080)
        sizes = "(min-width: 901px) 240px, calc(0.6 * (100vw - 2 * clamp(20px, 5vw, 72px)))"
        klass = "plate p"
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
  <link rel="preload" href="/assets/fonts/InstrumentSans-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="/assets/site.css?v={V}">
{studio.links(V)}</head>
"""


def nav(here, sub=None, is_home=False):
    return studio.header(here)


def foot(here, slim=False, legal_current=None):
    return studio.footer(EMAIL, V, legal_current)


def page(title, desc, path, here, body, sub=None, slim=False, legal_current=None, jsonld=None):
    return head(title, desc, path, jsonld) + nav(here, sub, path == "/") + body + foot(here, slim, legal_current)


def studio_clients():
    marks = []
    for href,src,w,h,kind,alt,external in LOGOS[:3] + NAMES + LOGOS[3:]:
        target = ' target="_blank" rel="noopener"' if external else ''
        marks.append(f'<li><a href="{href}"{target}><img src="{src}" alt="{attr(alt)}" width="{w}" height="{h}" loading="lazy"></a></li>')
    return '<ul aria-label="Clients" class="brand-index">' + "".join(marks) + '</ul>'


def preview_form(division=None, handle_label="Website or Instagram"):
    if division:
        who = f'<input type="hidden" name="division" value="{division}">'
    else:
        who = """<label class="full"><span>For</span>
              <select name="division">
                <option value="work">Not sure yet</option>
                <option value="businesses">A business</option>
                <option value="creators">A creator</option>
                <option value="athletes">An athlete</option>
                <option value="musicians">A musician</option>
              </select>
            </label>"""
    return f"""
    <section class="preview studio-preview" aria-labelledby="preview-h">
      <div class="wrap">
        <h2 id="preview-h">Free website preview</h2>
        <p class="line">Send your link. We’ll email a preview within a day.</p>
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
            <button class="btn" type="submit">Request preview</button>
            <p class="cf-note" hidden>Something went wrong. <a href="mailto:{EMAIL}?subject=Preview%20request">Email the studio instead</a>.</p>
          </div>
          <div class="cf-sent" role="status" hidden>
            <p class="big">Got it.</p>
            <p>Check your inbox tomorrow.</p>
          </div>
        </form>
      </div>
    </section>"""


def render_home():
    desc = LEDE
    title = "MJL Collective | Digital Studio"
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
    body = studio.home(WORK_GRID)
    return page(title, desc, "/", "", body, jsonld=jsonld)


# Featured set first, then every other client on the live work page.
# image None means a type tile. No invented photography.
WORK_GRID = [
    ("annie", "Annie Culbertson", "/work/annie-culbertson", False, "annie-work-d-1800.webp", "The ABC Styling lookbook", "Digital experience and website development.", None),
    ("denise", "Denise Mercedes", "/work/denise-mercedes", False, "denise-home-d-1800.webp", "The Denise Mercedes home page", "Digital experience, website development, and weekly email.", None),
    ("miranda", "Miranda Parker", "/work/miranda-parker", False, "miranda-email-d-1800.webp?v=20261103", "Miranda Parker\u2019s weekly email", "A weekly shoppable email.", "weekly"),
    ("ashley", "Sweet Southern Prep", "/work/sweet-southern-prep", False, "ashley-home-d-1800.webp", "The Sweet Southern Prep home page", "", None),
    ("jenn", "Dr. Jenn Simmons", "/work/jenn-simmons", False, "jenn-portrait-tile-d-1800.webp", "Dr. Jenn Simmons", "Brand redevelopment and product packaging.", None),
    ("perfeqtion", "PerfeQTion Imaging", "/work/perfeqtion-imaging", False, "perfeqtion-newest-hero-d-1800.webp", "The newest PerfeQTion Imaging homepage", "Brand redevelopment and product packaging.", None),
    ("loftus", "Loftus Construction", "https://loftus-direction-b-dark.vercel.app", True, "loftus-live-d-1800.webp", "The Loftus Construction site", "Heavy civil work, on the site.", None),
    ("marie", "Marie McCool", "https://mariemccool.com", True, "marie-home-d-1800.webp", "The Marie McCool home page", "Looks, the game, and partnerships.", None),
    ("aspen", "Aspen", "https://www.aspen-music.com", True, "aspen-home-d-1800.webp?v=20261116", "The Aspen home page", "Miami based DJ and producer.", None),
    ("arden", "Arden Collective", "https://ardencollective.co", True, "arden-home-d-1800.webp", "The Arden Collective home page", "Boutique talent management for social media creators.", None),
    ("lewiston", "Lewiston Design & Build", "https://lewistondesignbuild.com", True, "lewiston-projects-d-1800.webp", "The Lewiston projects page", "Custom homes, with the projects on the page.", None),
    ("simos", "Simo\u2019s Barbering", "https://www.simosbarbering.com", True, "simos-top-d-1800.webp", "The Simo\u2019s site", "The menu, and a way to book a chair.", None),
    ("george", "George Gravenstine Agency", "https://georgeinsurance.agency", True, "george-home-d-1800.webp", "The George Gravenstine home page", "Auto, home, and business insurance.", None),
    ("blue", "BlueThreadz", "https://www.bluethreadz.com", True, "bluethreadz-home-d-1800.webp", "The BlueThreadz home page", "Embroidery, screen print, and custom apparel.", None),
    ("dorothy", "Dorothy\u2019s Flower Shop", "https://www.dorothysflower.shop", True, "dorothy-home-d-1800.webp", "The Dorothy\u2019s Flower Shop home page", "", None),
]


def render_work():
    title = "Work | MJL Collective"
    desc = "Web design, branding, email and partnerships by MJL Collective."
    body = f"""
  <main id="main">
{studio.archive(WORK_GRID)}{preview_form()}
  </main>
"""
    return page(title, desc, "/work", "work", body)


AUDIENCES = {
    "businesses": ("Websites, online stores and ongoing support.", ["arden","loftus","lewiston","simos","blue","dorothy"]),
    "creators": ("Shoppable sites, newsletters and paid partnerships.", ["annie","miranda","denise","ashley"]),
    "athletes": ("A home for your highlights, story and sponsors.", ["marie"]),
    "musicians": ("Your music, tour dates and booking details in one place.", ["aspen"]),
}


def render_audience(group):
    summary, keys = AUDIENCES[group]
    entries = {row[0]:row for row in WORK_GRID}
    extra = ""
    if group == "creators":
        extra = """
      <div id="brand-partnerships" class="paired-note">
        <p>Keep your domain. Sync Instagram, LTK, ShopMy and Substack.</p>
        <p>We also pitch and manage <a href="/capabilities/partnerships" class="quiet-link">brand partnerships</a> on commission.</p>
      </div>"""
    body = f"""
  <main id="main">
    <section class="editor-pad audience">
      <div class="opening"><h1>{group.title()}</h1><p>{summary}</p></div>
      <div class="portfolio-grid">{studio.grid([entries[k] for k in keys],True)}</div>{extra}
    </section>{preview_form(group)}
  </main>
"""
    return page(f"{group.title()} | MJL Collective", summary, "/" + group, "capabilities", body)


def render_case(w, index, items):
    slug, name = w["slug"], w["name"]
    if w["shots"]:
        art = plates(w["shots"], w["url"], eager=True)
    else:
        art = f'<img class="case-still" src="/assets/shots/{w["still"]}" alt="{attr(w["still_alt"])}" fetchpriority="high">'
    extra = ""
    if w.get("extra"):
        extra = f'<div class="case-art">{plates(w["extra"], w["url"])}</div>'
    elif w.get("still2"):
        extra = f'<div class="case-art"><img class="case-still" loading="lazy" src="/assets/shots/{w["still2"]}" alt="{attr(w["still2_alt"])}"></div>'
    link = "Instagram" if "instagram.com" in w["url"] else "Visit Website"
    nxt = items[(index+1) % len(items)]
    body = f"""
  <main id="main" class="study-page editor-pad">
    <section class="opening">
      <h1>{name}</h1>
      <p>{w["summary"]}</p>
      <a class="quiet-link" href="{w["url"]}" target="_blank" rel="noopener">{link}</a>
    </section>
    <div class="case-art">{art}</div>
    {extra}
    <nav class="study-tail" aria-label="Other projects">
      <a href="/work">All Work</a><a href="/work/{nxt['slug']}">{nxt["name"]} {studio.ARROW}</a>
    </nav>
  </main>
"""
    return page(f"{name} | MJL Collective",w["summary"],"/work/"+slug,"work",body)


def render_capabilities():
    rows = []
    for c in CAPABILITIES:
        jumps = "".join(f'<span id="{a}"></span>' for a in c["also"])
        rows.append(f"""<a id="{c["id"]}" href="/capabilities/{c["id"]}">
          <h2>{jumps}{c["title"]}</h2><p>{c["items"]}</p>{studio.ARROW}
        </a>""")
    groups = "".join(f'<a class="quiet-link" href="/{k}">{k.title()}</a>' for k in AUDIENCES)
    body = f"""
  <main id="main" class="service-page editor-pad">
    <h1>Services</h1>
    <div class="offerings">{''.join(rows)}</div>
    <nav class="groups" id="ongoing" aria-label="Who we work with">{groups}</nav>
  </main>
"""
    return page("Services | MJL Collective", LEDE, "/capabilities", "capabilities", body)


def render_capability(c):
    rows = [row for row in WORK_GRID if row[2].split("/")[-1] in c["seen"]]
    art = ""
    if rows:
        art = f'<div class="portfolio-grid">{studio.grid(rows, True)}</div>'
    elif c["id"] == "intelligence":
        art = f'<div class="case-art">{plates("portal","/clients",True)}</div>'
    body = f"""
  <main id="main" class="single-service editor-pad">
    <section class="opening">
      <h1>{c["title"]}</h1>
      <p>{c["items"]}</p>
      <a href="/contact" class="quiet-link">Start a Project</a>
    </section>
    {art}
    <a class="quiet-link" href="/capabilities">All Services</a>
  </main>
"""
    return page(c["title"]+" | MJL Collective",c["items"],"/capabilities/"+c["id"],"capabilities",body)


def render_about():
    desc = "MJL Collective is an independent digital studio led by Mitchell Lisa."
    body = f"""
  <main id="main" class="about-studio editor-pad">
    <section class="portrait-spread">
      <img src="/assets/mitchell-840.webp" srcset="/assets/mitchell-560.webp 560w, /assets/mitchell-840.webp 840w, /assets/mitchell-1122.webp 1122w" sizes="(max-width:700px) 90vw,40vw" alt="Mitchell Lisa" width="840" height="1050">
      <div>
        <h1>Studio</h1>
        <p>{desc}</p>
        <p>We build websites, design identities and manage campaigns. You work directly with Mitchell, from the first call through launch.</p>
        <a class="quiet-link" href="/contact">Contact</a>
      </div>
    </section>
    {studio_clients()}
  </main>
"""
    return page("Studio | MJL Collective",desc,"/about","about",body)


def render_contact():
    body = f"""
  <main id="main" class="contact-page editor-pad">
    <section class="correspondence">
      <div>
        <h1>Contact</h1>
        <a class="quiet-link" href="mailto:{EMAIL}">{EMAIL}</a>
        <p id="cost">Tell us about your project. We’ll reply with scope and pricing.</p>
      </div>
      <form class="cf" id="cf" novalidate>
        <input type="text" name="company" tabindex="-1" autocomplete="off" aria-hidden="true" class="hp">
        <div class="cf-grid">
          <label><span>Name</span><input name="name" required maxlength="200" autocomplete="name"></label>
          <label><span>Email</span><input name="email" type="email" required maxlength="200" autocomplete="email"></label>
          <label><span>Business <em>(optional)</em></span><input name="business" maxlength="200" autocomplete="organization"></label>
          <label><span>Phone <em>(optional)</em></span><input name="phone" type="tel" maxlength="60" autocomplete="tel"></label>
          <label class="full"><span>Message</span><textarea name="message" required rows="4" maxlength="4000"></textarea></label>
        </div>
        <div class="cf-foot">
          <button class="btn" type="submit">Send</button>
          <p role="alert" class="cf-note" hidden>Couldn’t send. <a href="mailto:{EMAIL}">Email us</a>.</p>
        </div>
        <div class="cf-sent" role="status" hidden><p>Thank you. We’ll be in touch.</p></div>
      </form>
    </section>
  </main>
"""
    return page("Contact | MJL Collective","Contact Mitchell Lisa about a project.","/contact","contact",body)


def render_404():
    body = """
  <main id="main" class="opening">
    <h1>Page not found</h1><a class="quiet-link" href="/">Return Home</a>
  </main>
"""
    return page("Page not found | MJL Collective","Page not found.","/404","",body)


def render_sitemap():
    urls = ["/", "/work", "/capabilities", "/businesses", "/creators", "/athletes", "/musicians", "/about", "/contact", "/privacy", "/terms", "/cookies", "/accessibility", "/sms-alerts"]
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
        text = re.sub(r'<header class="(?:bar|topbar studio-pad)"[\s\S]*?<main id="main">', lambda _: header.rstrip() + "\n  <main id=\"main\">", text, count=1)
        footer = footer_only(path)
        text = re.sub(r'<footer class="(?:foot|studio-end)[\s\S]*?</footer>', footer, text, count=1)
        if "/_vercel/insights/script.js" not in text:
            text = text.replace("</body>", '  <script defer src="/_vercel/insights/script.js"></script>\n</body>', 1)
        text = re.sub(r' *<link rel="stylesheet" href="/assets/studio/studio.css[^"]+">\s*', '', text)
        text = re.sub(r' *<script defer src="/assets/studio/studio.js[^"]+"></script>\s*', '', text)
        text = text.replace('</head>', studio.links(V) + '</head>', 1)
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
    for group in AUDIENCES:
        outputs[group + ".html"] = render_audience(group)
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
