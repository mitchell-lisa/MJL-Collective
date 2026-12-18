"""Presentation of the original MJL portfolio across the studio pages."""
from html import escape
from pathlib import Path

PARTIALS = Path(__file__).with_name("partials")
BRAND = ('<img src="/assets/monogram.svg" alt="MJL" width="438" height="328">'
         '<span>Collective</span>')
ARROW = ('<svg aria-hidden="true" viewBox="0 0 30 20" width="30" height="20" '
         'stroke="currentColor" fill="none" stroke-width="1.25">'
         '<path d="M1 10H28M20 2l8 8-8 8"/></svg>')

# The interactive laptop uses the existing web captures in WORK_GRID.
SCREENS = ("annie", "arden", "denise", "aspen", "marie", "perfeqtion")
CATEGORIES = ("Businesses", "Creators", "Athletes", "Musicians")
COVERS = {
    "annie": ("Creators", "Website", "/assets/studio/annie.webp"),
    "marie": ("Athletes", "Website", "/assets/hero/home-athletes-1600.webp"),
    "denise": ("Creators", "Website & Email", "/assets/studio/denise-portico.jpg"),
    "aspen": ("Musicians", "Website", "/assets/studio/aspen-portrait.webp"),
    "perfeqtion": ("Businesses", "Identity & Packaging", "/assets/studio/terrain.webp"),
    "arden": ("Businesses", "Website", ""),
    "miranda": ("Creators", "Email", ""),
    "ashley": ("Creators", "Partnerships", ""),
    "jenn": ("Businesses", "Identity & Packaging", ""),
    "dorothy": ("Businesses", "Website", ""),
    "loftus": ("Businesses", "Website concept", ""),
    "lewiston": ("Businesses", "Website", ""),
    "simos": ("Businesses", "Website & Booking", ""),
    "george": ("Businesses", "Website", ""),
    "blue": ("Businesses", "Website & Catalog", ""),
}


def partial(name, **pairs):
    data = (PARTIALS / (name + ".html")).read_text()
    for key, value in pairs.items():
        data = data.replace("{{" + key + "}}", str(value))
    return data


def header(here):
    def item(page, label):
        active = ' aria-current="page"' if here == page else ""
        return f'<a href="/{page}"{active}>{label}</a>'
    return partial("header", brand=BRAND,
                   left=item("work","Work") + item("capabilities","Services"),
                   right=item("about","Studio") + item("contact","Contact"))


def footer(email, version, legal_current):
    legal = []
    for label in ("Privacy", "Terms", "Cookies", "Accessibility", "SMS Alerts"):
        href = "/" + label.lower().replace(" ", "-")
        active = ' aria-current="page"' if legal_current == href else ""
        legal.append(f'<a href="{href}"{active}>{label}</a>')
    return partial("footer", links="".join(legal), email=email, v=version)


def destination(row):
    return f'href="{escape(row[2])}"' + (' target="_blank" rel="noopener"' if row[3] else '')


def title(row):
    return "ABC Styling" if row[0] == "annie" else escape(row[1])


def cover(row, eager=False):
    key = row[0]
    category, service, shot = COVERS.get(key, ("Businesses", "Website", ""))
    screen = "/assets/shots/" + row[4]
    loading = "eager" if eager else "lazy"
    anchor = f' id="{row[7]}"' if row[7] else ""
    if shot:
        art = f'<img class="photograph" loading="{loading}" src="{shot}" alt="">'
    elif key in ("jenn","loftus","dorothy"):
        art = f'<img class="photograph" loading="{loading}" src="{screen}" alt="">'
    elif key == "arden":
        art = '<img class="seal" loading="lazy" src="/assets/logos/arden-seal-small.svg" alt="">'
    else:
        art = f'<img class="site-sample" loading="{loading}" src="{screen}" alt="">'
    if key == "dorothy":
        art += '<img class="shop-mark" loading="lazy" src="/assets/logos/dorothy.webp" alt="">'
    return f"""
        <a class="edition" {destination(row)}{anchor} data-category="{category}" data-project="{key}">
          <div class="sheet sheet-{key}">{art}</div>
          <span class="caption"><span>{title(row)}</span><span>{escape(service)}</span></span>
        </a>"""


def grid(rows, eager=False):
    return "".join(cover(row, eager and i < 3) for i,row in enumerate(rows))


def home(rows):
    entries = {row[0]:row for row in rows}
    slides = []
    for key in SCREENS:
        row = entries[key]
        source = "annie-live-d-1800.webp" if key == "annie" else row[4]
        priority = 'src' if not slides else 'data-src'
        state = '' if slides else ' fetchpriority="high"'
        width, height = {"perfeqtion": (1440, 760), "aspen": (1800, 1375),
                         "marie": (1800, 1375)}.get(key, (1800, 1125))
        fit = ' class="contain"' if width/height > 1.7 else ''
        slides.append(f"""
          <a {destination(row)} data-name="{title(row)}" aria-label="View {title(row)}"{' hidden' if slides else ''}>
            <img{fit} {priority}="/assets/shots/{source}" alt="{title(row)}" width="{width}" height="{height}"{state}>
          </a>""")
    return partial("home", slides="".join(slides), first=entries[SCREENS[0]][2], arrow=ARROW,
                   covers=grid([entries[key] for key in ("annie","marie","denise")]))


def archive(rows):
    choices = "".join(f'<option>{item}</option>' for item in CATEGORIES)
    order = {key:n for n,key in enumerate(COVERS)}
    return f"""
    <section class="archive editor-pad">
      <div class="archive-heading">
        <h1>Work</h1>
        <div class="options" hidden>
          <select aria-label="Filter work"><option value="All">All work</option>{choices}</select>
          <button type="button" data-layout>List view</button>
        </div>
      </div>
      <div class="portfolio-grid">{grid(sorted(rows, key=lambda r:order.get(r[0], 100)),True)}</div>
      <p class="reader" aria-live="polite" data-count></p>
    </section>"""


def links(version):
    return f"""  <link rel="stylesheet" href="/assets/studio/studio.css?v={version}">
  <script defer src="/assets/studio/studio.js?v={version}"></script>
"""
