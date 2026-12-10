#!/usr/bin/env python3
"""Write the public HTML from tools/bodies.py and tools/chrome.py.

The deployed pages are the HTML files. This script is how they stay in sync.
tools/build.py is retired and will not write anything.

    python3 tools/render.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools.bodies import PAGES, direction, missing  # noqa: E402
from tools.chrome import V, document, write_page  # noqa: E402

LEGAL = ["privacy.html", "terms.html", "cookies.html", "accessibility.html", "sms-alerts.html"]
BANNED = [
    "unlock", "elevate", "empower", "transform", "seamless", "innovative",
    "bespoke", "curate", "results-driven", "trusted partner",
    "where creativity meets innovation", "a few creators", "a lot of creators",
]

def refresh_legal():
    for name in LEGAL:
        path = ROOT / name
        text = path.read_text()
        title = re.search(r"<title>(.*?)</title>", text, re.S).group(1)
        desc = re.search(r'<meta name="description" content="(.*?)">', text, re.S).group(1)
        main = re.search(r"<main id=\"main\">[\s\S]*?</main>", text).group(0)
        route = "/" + name.replace(".html", "")
        # Keep the legal sentences exactly. Only the chrome is new.
        path.write_text(document(route, unescape(title), unescape(desc), main))


def unescape(s):
    return (
        s.replace("&amp;", "&")
        .replace("&quot;", '"')
        .replace("&#39;", "'")
        .replace("&lt;", "<")
        .replace("&gt;", ">")
    )


def sitemap(urls):
    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for url in urls:
        loc = "https://www.mjlcollective.com" + (url if url != "/" else "/")
        lines.append(f"  <url><loc>{loc}</loc><lastmod>2026-12-09</lastmod></url>")
    lines.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(lines) + "\n")
    (ROOT / "robots.txt").write_text(
        "User-agent: *\nAllow: /\n\nSitemap: https://www.mjlcollective.com/sitemap.xml\n"
    )


def lint(paths):
    bad = []
    for path in paths:
        text = path.read_text()
        # Visible copy should not use a dash as punctuation.
        if "\u2014" in text or "\u2013" in text or " - " in text:
            bad.append(f"{path.name}: dash used as punctuation")
        low = text.lower()
        for word in BANNED:
            if word in low:
                bad.append(f"{path.name}: banned phrase '{word}'")
        # The nav label is the one allowed "we". Legal pages are not in this list.
        stripped = re.sub(r"who we work with", "", text, flags=re.I)
        if re.search(r"\bwe\b", stripped, re.I):
            bad.append(f"{path.name}: uses 'we'")
    if bad:
        print("\n".join(bad))
        sys.exit(1)


def main():
    written = []
    urls = []
    for path, title, desc, fn, is_home in PAGES:
        dest = write_page(path, title, desc, fn(), home=is_home)
        written.append(dest)
        urls.append(path if path == "/" else path)
    written.append(write_page(
        "/direction",
        "Direction | MJL Collective",
        "A homepage direction, for comparison. Not linked from the site.",
        direction(),
        noindex=True,
    ))
    missing_path = ROOT / "404.html"
    missing_path.write_text(document(
        "/404",
        "Page not found | MJL Collective",
        "That page is not on mjlcollective.com.",
        missing(),
        noindex=True,
    ))
    written.append(missing_path)
    refresh_legal()
    sitemap(urls)
    lint(written)
    print(f"rendered {len(written)} pages, css {V}")


if __name__ == "__main__":
    main()
