#!/usr/bin/env python3
"""Generate MJL Collective's public pages using the published project and service catalog."""
from pathlib import Path
from edition import build

ROOT = Path(__file__).resolve().parent.parent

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
    ("loftus", "loftus-construction", "Loftus Construction", "https://loftus-direction-b-dark.vercel.app", "loftus-live-d-1800.webp", "The Loftus Construction site", "A website concept for a heavy civil contractor, with a focus on the projects and the people who build them.", None),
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
            "url_label": "View concept" if key == "loftus" else "Visit site",
            "still": image, "still_alt": alt, "shots": None,
            "disciplines": ["digital"],
        })


def published():
    return [work for work in WORK if work["status"] == "published"]


def main():
    catalog = {"projects": published(), "covers": WORK_GRID, "services": CAPABILITIES}
    build(ROOT, catalog, ROOT / "tools" / "edition-policy")


if __name__ == "__main__":
    main()
