"""Shared site chrome and portfolio layouts for render_site.py."""
from html import escape
from pathlib import Path

PARTIALS = Path(__file__).with_name("partials")
MEDIA = "/assets/studio"
CATEGORIES = ("Businesses", "Creators", "Athletes", "Musicians")
FEATURED = ("annie", "aspen", "perfeqtion", "marie", "arden", "dorothy")
# Per-project art direction. Links and default photography come from WORK_GRID.
COVERS = {
    "annie": ("Creators", "Web design, Development", "annie-poster.jpg", "abc-styling.svg"),
    "aspen": ("Musicians", "Web design, Development", "aspen.webp", "aspen.webp"),
    "perfeqtion": ("Businesses", "Brand identity, Packaging", "terrain.webp", ""),
    "marie": ("Athletes", "Web design, Development", "marie.webp", "marie-mccool.svg"),
    "arden": ("Businesses", "Web design, Development", "", "arden-seal-small.svg"),
    "dorothy": ("Businesses", "Art direction, Web design", "", "dorothy.webp"),
    "denise": ("Creators", "Website, Email marketing", "denise.jpg", "denise-mercedes.svg"),
    "miranda": ("Creators", "Email strategy, Campaigns", "", ""),
    "ashley": ("Creators", "Brand partnerships", "", ""),
    "jenn": ("Businesses", "Brand identity, Packaging", "", ""),
    "loftus": ("Businesses", "Website concept", "", ""),
    "lewiston": ("Businesses", "Web design, Development", "", ""),
    "simos": ("Businesses", "Web design, Booking", "", ""),
    "george": ("Businesses", "Web design, Development", "", ""),
    "blue": ("Businesses", "Web design, Product catalog", "", ""),
}
ICON = {
    "plus": "M12 3v18M3 12h18",
    "close": "M5 5l14 14M5 19 19 5",
    "list": "M2 5h20M2 12h20M2 19h20",
    "copy": "M8 8h13v13H8zM4 16H2V2h14v2",
    "expand": "M3 9V3h6m6 0h6v6m0 6v6h-6m-6 0H3v-6",
}


def icon(key, size=22):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{ICON[key]}"/></svg>'


def partial(name, **pairs):
    data = (PARTIALS / (name + ".html")).read_text()
    for key, value in pairs.items():
        data = data.replace("{{" + key + "}}", str(value))
    return data


ORBIT = f'<img src="{MEDIA}/orbit.svg" class="orbit" alt="" width="42" height="42">'
WORD = f'<img src="{MEDIA}/wordmark.svg" class="small-word" alt="MJL Collective" width="13463" height="1538">'


def email_link(email):
    return f"""<span class="email"><a href="mailto:{email}">{email}</a>
        <button type="button" class="copy" aria-label="Copy email address">{icon('copy', 17)}<span role="status" class="copy-feedback"></span></button></span>"""


def header(here, email, is_home):
    brand = ('<img src="/assets/monogram.svg" alt="" width="438" height="328" class="monogram">'
             '<span>Digital &amp; Brand Studio</span>') if is_home else WORD
    items = (("Work", "work", "work"), ("Services", "capabilities", "services"), ("Studio", "about", "studio"))
    links = []
    for label, page, fragment in items:
        active = ' aria-current="page"' if here == page else ""
        target = "#" + fragment if is_home else "/" + page
        links.append(f'<a class="line-link" href="{target}"{active}>{label}</a>')
    return partial("header", brand=brand, links="".join(links), menu=icon("list", 26),
                   word=WORD, close=icon("close"), orbit=ORBIT, email_link=email_link(email), email=email)


def footer(email, version, legal_current):
    legal = []
    for label in ("Privacy", "Terms", "Cookies", "Accessibility", "SMS Alerts"):
        href = "/" + label.lower().replace(" ", "-")
        active = ' aria-current="page"' if legal_current == href else ""
        legal.append(f'<a href="{href}" class="line-link"{active}>{label}</a>')
    return partial("footer", plus=icon("plus"), links="".join(legal), email_link=email_link(email),
                   word=WORD, orbit=ORBIT, v=version)


def presentation(row):
    key, title, url, external, shot, alt, caption, sticker = row
    cat, credit, art, mark = COVERS.get(key, ("Businesses", caption, "", ""))
    photo = MEDIA + "/" + art if art else "/assets/shots/" + shot if shot else ""
    image = f'<img loading="lazy" class="cover-photo" src="{photo}" alt="">' if photo else ""
    if mark:
        image += f'<img loading="lazy" class="art" src="/assets/logos/{mark}" alt="">'
    if not image:
        image = f'<span>{escape(title)}</span>'
    cover = f'<div class="cover cover-{key}">{image}</div>'
    destination = f'href="{escape(url)}"'
    if external:
        destination += ' target="_blank" rel="noopener"'
    name = "ABC Styling" if key == "annie" else title
    return cat, escape(name), escape(credit), photo, cover, destination


def home(rows, capabilities, logos, portal):
    entries = {r[0]: r for r in rows}
    features = []
    for key in FEATURED:
        if key not in entries:
            continue
        _, name, credit, _, cover, destination = presentation(entries[key])
        features.append(f"""<a class="feature" {destination}>
          {cover}
          <div class="feature-caption"><h3>{name}</h3><span>{credit}</span></div>
        </a>""")
    services = []
    for cap in capabilities:
        services.append(f"""<details name="offerings">
          <summary>{escape(cap["title"])}{icon("plus")}</summary>
          <div class="service-detail"><p>{escape(cap["items"])}</p>
            <a class="under" href="/capabilities/{cap["id"]}">Explore this service</a>
          </div>
        </details>""")
    audiences = "".join(f'<a class="under" href="/{c.lower()}">{c}</a>' for c in CATEGORIES)
    return partial("home", features="".join(features), count=len(rows), services="".join(services),
                   logos=logos, portal=portal, audiences=audiences, list=icon("list", 17),
                   expand=icon("expand", 19), close=icon("close", 24))


def archive(rows):
    links = []
    for row in rows:
        cat, name, credit, photo, cover, dest = presentation(row)
        thumb = f'<img loading="lazy" alt="" src="{photo}">' if photo else ""
        anchor = f' id="{row[7]}"' if row[7] else ""
        links.append(f"""<a {dest}{anchor} data-category="{cat}" data-project="{row[0]}">
          <span class="index-thumb">{thumb}</span>
          <span class="index-name">{name}<small>{credit}</small></span>
          {icon("plus", 23)}<template>{cover}</template>
        </a>""")
    buttons = ['<button type="button" aria-pressed="true" data-filter="All">All</button>']
    for cat in CATEGORIES:
        buttons.append(f'<button type="button" aria-pressed="false" data-filter="{cat}">{cat}</button>')
    return f"""
    <section class="archive studio-pad" aria-labelledby="all-work">
      <h1 id="all-work">All work</h1>
      <div class="filters" hidden role="group" aria-label="Filter work by client">
        {''.join(buttons)}<span aria-live="polite">{len(rows)} projects</span>
      </div>
      <div class="catalog">
        <div>{''.join(links)}</div>
        <a class="current-preview" tabindex="-1">{presentation(rows[0])[4]}</a>
      </div>
    </section>"""


def links(version):
    return f"""  <link rel="stylesheet" href="{MEDIA}/studio.css?v={version}">
  <script defer src="{MEDIA}/studio.js?v={version}"></script>
"""
