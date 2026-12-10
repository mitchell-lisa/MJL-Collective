"""Chrome for mjlcollective.com. Page bodies live in tools/bodies.py.
Run python3 tools/render.py. Do not run tools/build.py."""
import html as html_lib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://www.mjlcollective.com"
V = "20261210i"
EMAIL = "mitchell@mjlcollective.com"

MENUS = [
    ("Work", "/work", "nav-work", [
        ("All work", "/work"),
        ("ABC Styling", "/work/abc-styling"),
        ("Loftus Construction", "/work/loftus"),
        ("Miranda Parker", "/work/miranda-parker"),
        ("Marie McCool", "/work/marie-mccool"),
        ("Denise Mercedes", "/work/denise-mercedes"),
        ("Arden Collective", "/work/arden"),
    ]),
    ("Services", "/services", "nav-services", [
        ("All services", "/services"),
        ("Website development", "/services/websites"),
        ("Creator websites", "/services/creator-websites"),
        ("Brand identity", "/services/brand-identity"),
        ("Email marketing", "/services/email"),
        ("Managed newsletters", "/services/newsletters"),
        ("Affiliate commerce", "/services/affiliate"),
        ("Brand partnerships", "/services/partnerships"),
        ("Ongoing management", "/services/ongoing"),
    ]),
    ("Who we work with", "/who", "nav-who", [
        ("Overview", "/who"),
        ("Businesses", "/businesses"),
        ("Creators", "/creators"),
        ("Athletes", "/athletes"),
        ("Musicians", "/musicians"),
        ("Agencies and management", "/agencies"),
    ]),
]
SIMPLE = [("/about", "About"), ("/contact", "Contact")]
FOOT = [
    ("/work", "Work"),
    ("/services", "Services"),
    ("/who", "Who we work with"),
    ("/about", "About"),
    ("/contact", "Contact"),
    ("/partners", "Clients"),
    ("/clients", "Client login"),
]


def esc(s):
    return html_lib.escape(s, quote=True)


def here(current, href, children):
    if current == href:
        return True
    if any(current == c[1] for c in children):
        return True
    if href not in ("/", "/work", "/services") and current.startswith(href + "/"):
        return True
    if href == "/work" and current.startswith("/work/"):
        return True
    if href == "/services" and current.startswith("/services/"):
        return True
    return False


def nav(current, drawer=False):
    lis = []
    for label, href, cid, children in MENUS:
        cid_use = ("drawer-" + cid) if drawer else cid
        active = here(current, href, children)
        parent_cur = ' aria-current="page"' if current == href else ""
        subs = []
        seq = list(children)
        if href == "/work" and seq and seq[0][1] == "/work":
            clabel, chref = seq.pop(0)
            cur = ' aria-current="page"' if current == chref else ""
            subs.append(f'<li class="sub-main"><a href="{chref}"{cur}>{clabel}</a></li>')
            subs.append('<li class="sub-kicker"><span>Featured</span></li>')
        for clabel, chref in seq:
            cur = ' aria-current="page"' if current == chref else ""
            subs.append(f'<li><a href="{chref}"{cur}>{clabel}</a></li>')
        sub_html = "".join(subs)
        open_attr = "true" if drawer and active else "false"
        hidden = "" if (drawer and active) else (' hidden' if drawer else "")
        if drawer:
            lis.append(f'''<li class="has-sub{' open' if active else ''}">
          <div class="drawer-row">
            <a href="{href}"{parent_cur}>{label}</a>
            <button class="sub-toggle" type="button" aria-expanded="{open_attr}" aria-controls="{cid_use}" aria-label="{label} menu"></button>
          </div>
          <ul class="sub" id="{cid_use}"{hidden}>{sub_html}</ul>
        </li>''')
        else:
            lis.append(f'''<li class="has-sub{' here' if active else ''}">
            <a href="{href}"{parent_cur} aria-haspopup="true">{label}</a>
            <button class="sub-toggle" type="button" aria-expanded="false" aria-controls="{cid_use}" aria-label="{label} menu"></button>
            <ul class="sub" id="{cid_use}">{sub_html}</ul>
          </li>''')
    for href, label in SIMPLE:
        cur = ' aria-current="page"' if current == href else ""
        lis.append(f'<li><a href="{href}"{cur}>{label}</a></li>')
    if drawer:
        lis.append('<li><a href="/clients">Client login</a></li>')
    return "\n          ".join(lis)


def shot(base, alt, w, h, kind="desk", loading="lazy"):
    widths = [360, 720, 1080] if kind == "phone" else [1200, 1800, 2880]
    sizes = "(min-width: 800px) 200px, 70vw" if kind == "phone" else "(min-width: 900px) min(62vw, 760px), 100vw"
    webp, avif = [], []
    for n in widths:
        stem = f"assets/shots/{base}-{n}"
        if (ROOT / f"{stem}.webp").exists():
            webp.append(f"/{stem}.webp?v={V} {n}w")
        if (ROOT / f"{stem}.avif").exists():
            avif.append(f"/{stem}.avif?v={V} {n}w")
    if not webp:
        raise SystemExit(f"missing shot {base}")
    src = webp[min(1, len(webp) - 1)].split(" ")[0]
    av = f'<source type="image/avif" srcset="{", ".join(avif)}" sizes="{sizes}">' if avif else ""
    return (
        f'<picture>{av}<img src="{src}" srcset="{", ".join(webp)}" sizes="{sizes}" '
        f'alt="{esc(alt)}" width="{w}" height="{h}" loading="{loading}" decoding="async"></picture>'
    )


def single(src, alt, w, h, loading="lazy"):
    klass = ' class="letter"' if "miranda-look" in src else ""
    return (
        f'<img src="{src}?v={V}" alt="{esc(alt)}" width="{w}" height="{h}"{klass} '
        f'loading="{loading}" decoding="async">'
    )


def hero(slug, alt, w, h, loading="lazy", priority=False):
    sizes = "(max-width: 899px) 50vw, 25vw"
    pri = ' fetchpriority="high"' if priority else ""
    return (
        f'<img src="/assets/hero/home-{slug}-480.webp?v={V}" '
        f'srcset="/assets/hero/home-{slug}-480.webp?v={V} 480w, /assets/hero/home-{slug}-800.webp?v={V} 800w, /assets/hero/home-{slug}-1600.webp?v={V} 1600w" '
        f'sizes="{sizes}" alt="{esc(alt)}" width="{w}" height="{h}" loading="{loading}" decoding="async"{pri}>'
    )


def frames(desk, phone):
    return f'<div class="frames"><figure class="shot desk">{desk}</figure><figure class="shot phone">{phone}</figure></div>'


def facts(pairs):
    bits = []
    for k, v in pairs:
        bits.append(f"<div><dt>{k}</dt><dd>{v}</dd></div>")
    return '<dl class="facts">' + "".join(bits) + "</dl>"


def steps(items):
    lis = []
    for i, (title, text) in enumerate(items, 1):
        lis.append(f"<li><span>{i:02d}</span><div><h3>{title}</h3><p>{text}</p></div></li>")
    return '<ol class="steps">' + "".join(lis) + "</ol>"


def link(href, label, external=False):
    extra = ' target="_blank" rel="noopener"' if external else ""
    return f'<a class="text-link" href="{href}"{extra}>{label}</a>'


def actions(*pairs):
    bits = []
    for i, (href, label, kind) in enumerate(pairs):
        ext = kind == "ext"
        extra = ' target="_blank" rel="noopener"' if ext else ""
        cls = "btn" if i == 0 and kind != "text" else "text-link"
        if kind == "btn":
            cls = "btn"
        bits.append(f'<a class="{cls}" href="{href}"{extra}>{label}</a>')
    return '<div class="actions">' + "".join(bits) + "</div>"


def document(path, title, desc, main, crumbs=None, home=False, noindex=False):
    url = SITE + (path if path != "/" else "/")
    if path != "/" and path.endswith("/"):
        url = SITE + path[:-1]
    robots = '<meta name="robots" content="noindex">' if noindex else ""
    graph = []
    if home:
        graph.append({
            "@context": "https://schema.org",
            "@type": "ProfessionalService",
            "name": "MJL Collective",
            "legalName": "Lets Link LLC",
            "alternateName": "MJL Collective",
            "url": SITE + "/",
            "email": EMAIL,
            "image": SITE + "/assets/og.png",
            "description": desc,
            "founder": {
                "@type": "Person",
                "name": "Mitchell Lisa",
                "image": SITE + "/assets/mitchell-square-512.webp",
            },
            "knowsAbout": [
                "website development",
                "brand identity",
                "email marketing",
                "newsletters",
                "affiliate commerce",
                "brand partnerships",
                "website management",
            ],
        })
    if crumbs:
        graph.append({
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": name, "item": SITE + href}
                for i, (name, href) in enumerate(crumbs)
            ],
        })
    ld = ""
    if graph:
        ld = '<script type="application/ld+json">' + json.dumps(graph if len(graph) > 1 else graph[0], ensure_ascii=True) + "</script>\n  "
    preload_image = ""
    if home:
        preload_image = (
            f'<link rel="preload" as="image" href="/assets/hero/home-businesses-1600.webp?v=20261203h" '
            f'imagesrcset="/assets/hero/home-businesses-800.webp?v=20261203h 800w, /assets/hero/home-businesses-1600.webp?v=20261203h 1400w" '
            f'imagesizes="(max-width: 700px) 50vw, 25vw" fetchpriority="high">\n  '
        )
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(desc)}">
  <link rel="canonical" href="{url}">
  {robots}
  <meta name="theme-color" content="#ffffff">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(desc)}">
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
  <link rel="manifest" href="/site.webmanifest">
  {ld}{preload_image if home else ""}<link rel="preload" href="/assets/fonts/InstrumentSerif-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="/assets/fonts/InstrumentSans-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="/assets/fonts/SourceSerif4-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="/assets/site.css?v={V}">
</head>
<body>
  <a class="skip" href="#main">Skip to the content</a>
  <header class="bar" id="top">
    <div class="wrap">
      <a class="home" href="/" aria-label="MJL Collective, home"><img src="/assets/lockup-ink.svg?v=m11" alt="MJL Collective" width="634" height="164"></a>
      <nav class="nav" aria-label="Main">
        <ul>
          {nav(path)}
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
      {nav(path, drawer=True)}
    </ul>
    <p class="mail">Or email me at <a href="mailto:{EMAIL}">{EMAIL}</a></p>
  </nav>
  {main}
  <footer class="foot">
    <div class="wrap">
      <a class="sign" href="/" aria-label="MJL Collective, home"><img src="/assets/lockup-ink.svg?v=m11" alt="MJL Collective" width="634" height="164" loading="lazy"></a>
      <div class="rows">
        <ul>
          {footer_links(path)}
        </ul>
        <div class="legal">
          <span>Lets Link LLC, doing business as MJL Collective</span>
          <span><a href="/privacy">Privacy</a></span>
          <span><a href="/terms">Terms</a></span>
          <span><a href="/cookies">Cookies</a></span>
          <span><a href="/accessibility">Accessibility</a></span>
          <span><a href="/sms-alerts">SMS Alerts</a></span>
        </div>
      </div>
    </div>
  </footer>
  <script src="/assets/site.js?v={V}"></script>
</body>
</html>
'''


def footer_links(current):
    bits = []
    for href, label in FOOT:
        cur = ' aria-current="page"' if current == href else ""
        bits.append(f'<li><a href="{href}"{cur}>{label}</a></li>')
    return "\n          ".join(bits)


def write_page(path, title, desc, main, crumbs=None, home=False, noindex=False):
    rel = "index.html" if path == "/" else path.strip("/") + ".html"
    dest = ROOT / rel
    dest.parent.mkdir(parents=True, exist_ok=True)
    text = document(path, title, desc, main, crumbs=crumbs, home=home, noindex=noindex)
    dest.write_text(text)
    return dest
