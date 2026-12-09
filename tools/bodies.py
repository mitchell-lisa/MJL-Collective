"""Marketing page bodies. Edit this file, then run python3 tools/render.py."""
from tools.chrome import actions, facts, frames, hero, link, shot, single, steps

A_ANNIE = "The ABC Styling home page: Annie Culbertson beside the wordmark, on a deep red ground."
A_ANNIE_P = "ABC Styling services on a phone: a short menu of styling sessions."
A_LOFT_D = "Loftus Construction live homepage: Difficult heavy construction, since 1994, over a crew tying rebar at Chapman Road."
A_LOFT_P = "The same Loftus Construction homepage on a phone, with a Menu button and the Chapman Road caption."
A_MIR_D = "Miranda Parker's weekly email on a desktop: What I Wore, October 28 to 31, opening on a black leather jacket and light jeans."
A_MIR_P = "The same Miranda Parker email on a phone."
A_MAR_D = "Marie McCool's homepage: her name beside a photograph of her in a pink jersey, mid stride."
A_MAR_P = "Marie McCool's homepage on a phone."
A_DEN_D = "Denise Mercedes homepage: Denise in an olive dress on a city street at night, beside her name."
A_DEN_P = "Denise Mercedes homepage on a phone, with Shop my looks."
A_ARD_D = "Arden Collective homepage: an oval seal and the line Boutique talent management for social media creators."
A_ARD_P = "Arden Collective contact page on a phone, with the pink seal."
A_ASP_D = "Aspen homepage: ASPEN at the decks, seen from behind under blue light."
A_ASP_P = "Aspen homepage on a phone."
A_LEW_D = "Lewiston projects page: three houses, each with its plans."
A_LEW_P = "Lewiston homepage on a phone: Custom homes in Middle Tennessee."
A_SIM_D = "Simo's Barbering: the price board under the wordmark."
A_SIM_P = "Simo's on a phone: the name on the door."
A_GEO_D = "George Gravenstine Agency team page."
A_BLU_D = "BlueThreadz homepage: Build your brand in style."
A_BLU_P = "BlueThreadz quote form on a phone."
A_DOR_D = "Dorothy's Flower Shop homepage, a full frame of lilacs."
A_DOR_P = "Dorothy's shop on a phone."
A_PORT = "A demonstration of the client portal on yourbusiness.example.com. The requests are samples, not a client conversation."


def paths():
    items = [
        ("businesses", "/businesses", "Businesses", "A stone house with a tall chimney, framed by trees.", 800, 1234),
        ("creators", "/creators", "Creators", "A woman in a black dress walking a city sidewalk, holding a zebra print bag.", 800, 1320),
        ("athletes", "/athletes", "Athletes", "A lacrosse player on a field, stick raised, hair in the wind.", 720, 900),
        ("musicians", "/musicians", "Musicians", "A DJ at the decks, seen from behind, with a crowd and stage lights ahead.", 800, 1200),
    ]
    bits = []
    for slug, href, name, alt, w, h in items:
        loading = "eager" if slug in ("businesses", "creators") else "lazy"
        priority = slug == "businesses"
        bits.append(f'<a class="path" href="{href}">{hero(slug, alt, w, h, loading, priority)}<span class="path-name">{name}</span></a>')
    return '<div class="paths">' + "".join(bits) + "</div>"


def home():
    annie = shot("annie-live-d", A_ANNIE, 1440, 900)
    loft = single("/assets/shots/loftus-prod-d-1440.webp", A_LOFT_D, 1440, 1000)
    mir = shot("miranda-email-d", A_MIR_D, 1440, 828)
    return f'''<main id="main">
    <section class="hero"><div class="wrap">
      <p class="eyebrow">MJL Collective</p>
      <h1>An independent studio for presence, audience, and partnerships.</h1>
      <p class="lede">MJL builds websites, runs email and newsletters, and handles commercial partnerships. I stay on the work with you.</p>
      {actions(("/contact", "Start a conversation", "btn"), ("/work", "See the work", "text"))}
    </div></section>
    {paths()}
    <section class="band" aria-labelledby="disc">
      <div class="wrap">
        <h2 id="disc">Three disciplines</h2>
        <a class="discipline" href="/services/websites"><span class="num">01</span><h3>Digital</h3><p>Websites, identity, shops, and the upkeep after launch.</p><span class="go">Websites</span></a>
        <a class="discipline" href="/services/email"><span class="num">02</span><h3>Growth</h3><p>Email, managed newsletters, and a list the client owns.</p><span class="go">Email</span></a>
        <a class="discipline" href="/services/partnerships"><span class="num">03</span><h3>Partnerships</h3><p>Outreach, introductions, and commission work. A campaign is never promised.</p><span class="go">Partnerships</span></a>
      </div>
    </section>
    <section class="band" aria-labelledby="sel">
      <div class="wrap">
        <h2 id="sel">Selected work</h2>
        <article class="feature">
          <a class="shot" href="/work/abc-styling">{annie}</a>
          <div>
            <p class="eyebrow">Creative flagship</p>
            <h3>ABC Styling</h3>
            <p>Personal style, translated into a digital identity.</p>
            {link("/work/abc-styling", "Read the project")}
          </div>
        </article>
        <div class="pair">
          <article class="card">
            <a class="shot" href="/work/loftus">{loft}</a>
            <h3>Loftus Construction</h3>
            <p>The commercial flagship. Heavy civil work, on the live site.</p>
            {link("/work/loftus", "Read the project")}
          </article>
          <article class="card">
            <a class="shot" href="/work/miranda-parker">{mir}</a>
            <h3>Miranda Parker</h3>
            <p>A weekly email. The outfits become the issue, and the list is hers.</p>
            {link("/work/miranda-parker", "Read the project")}
          </article>
        </div>
        <p style="margin-top:28px">{link("/work", "All work")}</p>
      </div>
    </section>
    <section class="band" aria-labelledby="clients-h">
      <div class="wrap">
        <h2 id="clients-h">Clients</h2>
        <p class="measure">Logos are a list of names. The work is on the project pages.</p>
        <ul class="logo-grid">
          <li><a href="/work/abc-styling"><img src="/assets/logos/abc-styling.svg?v=20261010" width="1011" height="174" alt=""><span class="nm">ABC Styling</span></a></li>
          <li><a href="/work/loftus"><img src="/assets/logos/loftus.webp?v=20261010" width="1219" height="305" alt=""><span class="nm">Loftus Construction</span></a></li>
          <li><a href="/work/miranda-parker"><img src="/assets/logos/miranda-parker.svg?v=20261109" width="5460" height="869" alt=""><span class="nm">Miranda Parker</span></a></li>
          <li><a href="/work/marie-mccool"><img src="/assets/logos/marie-mccool.svg?v=20261116" width="7656" height="792" alt=""><span class="nm">Marie McCool</span></a></li>
          <li><a href="/work/denise-mercedes"><img src="/assets/logos/denise-mercedes.svg?v=20261116" width="1439" height="260" alt=""><span class="nm">Denise Mercedes</span></a></li>
          <li><a href="/work/arden"><img src="/assets/logos/arden-seal-small.svg" width="827" height="985" alt=""><span class="nm">Arden Collective</span></a></li>
          <li><a href="https://www.aspen-music.com" target="_blank" rel="noopener"><img src="/assets/logos/aspen.webp?v=20261116" width="1400" height="228" alt=""><span class="nm">Aspen</span></a></li>
          <li><a href="/partners"><span class="nm">All clients</span></a></li>
        </ul>
      </div>
    </section>
    <section class="band" aria-labelledby="ongoing">
      <div class="wrap split">
        <div>
          <h2 id="ongoing">After the launch</h2>
          <div class="discipline" style="display:block"><h3>The portal</h3><p>A client can send a request, follow it, write in the thread, and attach a file.</p></div>
          <div class="discipline" style="display:block"><h3>Ongoing management</h3><p>MJL keeps a site current. A launch is not the last day of the work.</p></div>
          <div class="discipline" style="display:block"><h3>Direct</h3><p>You work with me. There is no account team between us.</p></div>
          {actions(("/services/ongoing", "Ongoing management", "text"), ("/clients", "Client login", "text"))}
        </div>
        <figure class="shot">
          {shot("portal-thread-d", A_PORT, 1440, 900)}
          <figcaption class="note">Demonstration only. Sample requests on yourbusiness.example.com.</figcaption>
        </figure>
      </div>
    </section>
    <section class="band" aria-labelledby="founder">
      <div class="wrap split">
        <figure class="portrait">
          <picture>
            <source type="image/avif" srcset="/assets/mitchell-560.avif?v=h2 560w, /assets/mitchell-840.avif?v=h2 840w, /assets/mitchell-1122.avif?v=h2 1122w" sizes="(min-width: 860px) 40vw, 100vw">
            <img src="/assets/mitchell-840.webp?v=h2" srcset="/assets/mitchell-560.webp?v=h2 560w, /assets/mitchell-840.webp?v=h2 840w, /assets/mitchell-1122.webp?v=h2 1122w" sizes="(min-width: 860px) 40vw, 100vw" alt="Mitchell Lisa in a black MJL Collective cap and a cream sweater" width="1122" height="1402" loading="lazy" decoding="async">
          </picture>
        </figure>
        <div>
          <p class="eyebrow">Founder</p>
          <h2 id="founder">Mitchell Lisa</h2>
          <p>I founded MJL Collective so a business or a public name could have a digital presence that is actually looked after. The work covers design, technology, email, and commercial partnerships.</p>
          <p>You work with me, from the first conversation through launch and the work after it.</p>
          {link("/about", "About")}
        </div>
      </div>
    </section>
    <section class="close"><div class="wrap">
      <h2>Write to me.</h2>
      <p class="lede">Tell me the name, who it is for, and what you need. I read every note.</p>
      {actions(("/contact", "Start a conversation", "btn"), (f"mailto:mitchell@mjlcollective.com", "mitchell@mjlcollective.com", "text"))}
    </div></section>
  </main>'''


def work():
    rows = [
        ("/work/abc-styling", "Creative flagship", "ABC Styling", "Personal style, translated into a digital identity.", "annie-live-d", A_ANNIE, False),
        ("/work/loftus", "Commercial flagship", "Loftus Construction", "Heavy civil work, on the live site.", None, A_LOFT_D, True),
        ("/work/miranda-parker", "Growth flagship", "Miranda Parker", "A weekly email built from the outfits of the week.", "miranda-email-d", A_MIR_D, False),
        ("/work/marie-mccool", "Athlete flagship", "Marie McCool", "A career, held on a site in her name.", "marie-home-d", A_MAR_D, False),
        ("/work/denise-mercedes", "Creator commerce", "Denise Mercedes", "Looks, a shop, and affiliate links in one place.", "denise-home-d", A_DEN_D, False),
        ("/work/arden", "Client", "Arden Collective", "A boutique management practice, with an editorial site.", "arden-home-d", A_ARD_D, False),
    ]
    bits = []
    for href, role, name, text, base, alt, loft in rows:
        img = single("/assets/shots/loftus-prod-d-1440.webp", alt, 1440, 1000) if loft else shot(base, alt, 1440, 900)
        bits.append(f'''<a class="work-row" href="{href}"><span class="role">{role}</span><span class="shot">{img}</span><span><h3>{name}</h3><p>{text}</p></span><span class="role">Read</span></a>''')
    archive = [
        ("https://lewistondesignbuild.com", "Lewiston Design &amp; Build", "Custom homes in Middle Tennessee.", "lewiston-projects-d", A_LEW_D),
        ("https://georgeinsurance.agency", "George Gravenstine Agency", "Independent insurance in Moorestown, New Jersey.", "george-team-d", A_GEO_D),
        ("https://www.simosbarbering.com", "Simo&rsquo;s Barbering", "A barbershop in Wayne, Pennsylvania.", "simos-top-d", A_SIM_D),
        ("https://www.bluethreadz.com", "BlueThreadz", "Custom embroidery and printing.", "bluethreadz-home-d", A_BLU_D),
        ("https://www.aspen-music.com", "Aspen", "A Miami DJ and producer. Music, releases, and contact.", "aspen-home-d", A_ASP_D),
        ("https://www.dorothysflower.shop", "Dorothy&rsquo;s Flower Shop", "An MJL venture, not a client engagement.", "dorothy-home-d", A_DOR_D),
    ]
    abits = []
    for href, name, text, base, alt in archive:
        img = shot(base, alt, 1440, 900)
        abits.append(f'''<a class="work-row" href="{href}" target="_blank" rel="noopener"><span class="role">Archive</span><span class="shot">{img}</span><span><h3>{name}</h3><p>{text}</p></span><span class="role">Visit</span></a>''')
    return f'''<main id="main">
    <header class="page-hero"><div class="wrap">
      <p class="eyebrow">Work</p>
      <h1>Flagships, then the archive.</h1>
      <p class="lede">Ordered by what the work shows, not by how famous the name is. Concepts and prospect previews are not in this list.</p>
    </div></header>
    <section class="band" style="border-top:0;padding-top:0"><div class="wrap">{''.join(bits)}</div></section>
    <section class="band"><div class="wrap">
      <h2>Archive</h2>
      <p class="measure">Completed sites. Dorothy&rsquo;s Flower Shop is labeled as an MJL venture.</p>
      {''.join(abits)}
    </div></section>
  </main>'''


def who():
    return f'''<main id="main">
    <header class="page-hero"><div class="wrap">
      <p class="eyebrow">Who we work with</p>
      <h1>Four audiences, and the people who manage them.</h1>
      <p class="lede">The disciplines are what MJL does. These pages are who it is for. A project can start with a website, an email, or a partnership. It does not have to start with a site.</p>
    </div></header>
    <section class="band" style="border-top:0;padding-top:0"><div class="wrap">
      <a class="discipline" href="/businesses"><span class="num">01</span><h3>Businesses</h3><p>A credible site, a way to inquire, and someone to keep it current. Industries are not the same.</p><span class="go">Businesses</span></a>
      <a class="discipline" href="/creators"><span class="num">02</span><h3>Creators</h3><p>A digital home, an owned audience, or the next commercial conversation. Three separate paths.</p><span class="go">Creators</span></a>
      <a class="discipline" href="/athletes"><span class="num">03</span><h3>Athletes</h3><p>A site in the athlete&rsquo;s name. Not a social profile, and not representation.</p><span class="go">Athletes</span></a>
      <a class="discipline" href="/musicians"><span class="num">04</span><h3>Musicians</h3><p>A place for the music. This part of the practice is early.</p><span class="go">Musicians</span></a>
      <a class="discipline" href="/agencies"><span class="num">05</span><h3>Agencies and management</h3><p>Work alongside a manager, for one talent or a roster. MJL does not replace the manager.</p><span class="go">Agencies</span></a>
    </div></section>
  </main>'''


def businesses():
    loft = single("/assets/shots/loftus-prod-d-1440.webp", A_LOFT_D, 1440, 1000)
    return f'''<main id="main">
    <header class="page-hero"><div class="wrap">
      <p class="crumbs"><a href="/who">Who we work with</a> / Businesses</p>
      <p class="eyebrow">Businesses</p>
      <h1>A site that looks like the work.</h1>
      <p class="lede">Loftus Construction is the commercial example: bridges and heavy civil, on a live site. Other industries are already in the archive, and they do not look like each other.</p>
      {actions(("/contact?audience=business&interest=website", "Start a conversation", "btn"), ("/contact?audience=business&interest=preview", "Ask for a website preview", "text"))}
    </div></header>
    <section class="band"><div class="wrap feature">
      <a class="shot" href="/work/loftus">{loft}</a>
      <div>
        <h2>Loftus Construction</h2>
        <p>The homepage leads with the job in the field. The link goes to loftusconstruction.com, the production site.</p>
        {link("/work/loftus", "Read the project")}
      </div>
    </div></section>
    <section class="band"><div class="wrap">
      <h2>The industries differ</h2>
      <div class="trio">
        <section><h3>Homes and shops</h3><p>Lewiston Design &amp; Build is custom homes. Simo&rsquo;s Barbering is a shop with a price board and a door.</p></section>
        <section><h3>Insurance</h3><p>George Gravenstine Agency is an independent agency in Moorestown, New Jersey.</p></section>
        <section><h3>Goods</h3><p>BlueThreadz is custom embroidery. Dorothy&rsquo;s Flower Shop is an MJL venture, shown so the commerce work is visible, and labeled as such.</p></section>
      </div>
      {actions(("/work", "See the archive", "text"), ("/services/ongoing", "Ongoing management", "text"), ("/services/email", "Email", "text"))}
    </div></section>
    <section class="band"><div class="wrap measure">
      <h2>What usually matters</h2>
      <p>A clear offer, a way to inquire, and a site that can be changed without starting over. Retention is the portal and the ongoing work, not a stack of new pages.</p>
      <p>Not every engagement starts with a website. Email and partnership outreach are separate.</p>
      {link("/contact?audience=business&interest=general", "Write to me")}
    </div></section>
  </main>'''


def creators():
    return f'''<main id="main">
    <header class="page-hero"><div class="wrap">
      <p class="crumbs"><a href="/who">Who we work with</a> / Creators</p>
      <p class="eyebrow">Creators</p>
      <h1>Three paths. They are not the same job.</h1>
      <p class="lede">A site, a list you own, or commercial outreach. You can start with one. A website preview is only for the site.</p>
    </div></header>
    <section class="band" style="border-top:0;padding-top:0"><div class="wrap trio">
      <section>
        <h2>Your own digital home</h2>
        <p>Annie Culbertson, ABC Styling. Personal style, translated into a digital identity, on her own domain. Denise Mercedes is the commerce example: looks, a shop, LTK and ShopMy.</p>
        {actions(("/work/abc-styling", "ABC Styling", "text"), ("/contact?audience=creator&interest=website", "Start a website", "text"), ("/contact?audience=creator&interest=preview", "Website preview", "text"))}
      </section>
      <section>
        <h2>Your own audience</h2>
        <p>Miranda Parker&rsquo;s weekly email, What I Wore. The outfits become the issue. Products and affiliate links sit with the looks. She approves it before it sends. The list is hers.</p>
        {actions(("/work/miranda-parker", "The newsletter", "text"), ("/contact?audience=creator&interest=newsletters", "Ask about email", "text"))}
      </section>
      <section id="brand-partnerships">
        <h2>Your next commercial opportunity</h2>
        <p>MJL reaches out to brands, makes introductions, and keeps the relationship. The work is commission based. A campaign is never promised. This does not replace a manager you already have.</p>
        {actions(("/services/partnerships", "Brand partnerships", "text"), ("/contact?audience=creator&interest=partnerships", "Ask about partnerships", "text"))}
      </section>
    </div></section>
  </main>'''


def athletes():
    return f'''<main id="main">
    <header class="page-hero"><div class="wrap">
      <p class="crumbs"><a href="/who">Who we work with</a> / Athletes</p>
      <p class="eyebrow">Athletes</p>
      <h1>A site that holds the career.</h1>
      <p class="lede">Marie McCool is the example. The page is in her name. It is not a social profile, and it is not a link in bio. MJL does not represent her, and MJL did not secure her sponsorships.</p>
      {actions(("/work/marie-mccool", "See the project", "btn"), ("/contact?audience=athlete&interest=website", "Start a conversation", "text"))}
    </div></header>
    <section class="band"><div class="wrap">
      {frames(shot("marie-home-d", A_MAR_D, 1440, 1100), shot("marie-home-p", A_MAR_P, 390, 844, "phone"))}
      <div class="trio" style="margin-top:36px">
        <section><h2>The owned page</h2><p>The live site carries the playing career, a shop, and a place for brand inquiries. It is her page. It is not an official team or university site.</p></section>
        <section><h2>Agents and organizations</h2><p>If you manage an athlete, MJL can build the page and keep it current. That is production and upkeep. It is not representation, and it is not an NIL program.</p></section>
        <section><h2>A website, if you want to see one</h2><p>The free preview is a website only.</p>{link("/contact?audience=athlete&interest=preview", "Ask for a preview")}</section>
      </div>
    </div></section>
  </main>'''


def musicians():
    return f'''<main id="main">
    <header class="page-hero"><div class="wrap">
      <p class="crumbs"><a href="/who">Who we work with</a> / Musicians</p>
      <p class="eyebrow">Musicians</p>
      <h1>A site that holds the music.</h1>
      <p class="lede">Aspen is a Miami DJ and producer, and the project I will show you. Musician work at MJL is early. I will not describe it as a catalog of tours.</p>
      {actions(("https://www.aspen-music.com", "See the site", "ext"), ("/contact?audience=musician&interest=website", "Start a conversation", "text"))}
    </div></header>
    <section class="band"><div class="wrap feature">
      {shot("aspen-home-d", A_ASP_D, 1440, 1100)}
      <div>
        <h2>Aspen</h2>
        <p>The site holds the releases, a way to listen, and contact. That is the scope of what is live.</p>
        {link("/contact?audience=musician&interest=preview", "Ask for a website preview")}
      </div>
    </div></section>
  </main>'''


def agencies():
    return f'''<main id="main">
    <header class="page-hero"><div class="wrap">
      <p class="crumbs"><a href="/who">Who we work with</a> / Agencies</p>
      <p class="eyebrow">Agencies and management</p>
      <h1>Alongside the manager. Not instead of one.</h1>
      <p class="lede">MJL can work on a single talent or a roster: the site, the email, the upkeep, and commercial outreach when you want it. MJL does not replace the manager. This page does not invent agency relationships.</p>
      {actions(("/contact?audience=agency&interest=agency", "Talk about a roster", "btn"), ("/services/partnerships", "Partnerships", "text"))}
    </div></header>
    <section class="band"><div class="wrap feature">
      <a class="shot" href="/work/arden">{shot("arden-home-d", A_ARD_D, 1440, 900)}</a>
      <div>
        <h2>Arden Collective</h2>
        <p>Arden is a client. The site is for a boutique management practice. It shows the kind of editorial site MJL builds for that work. It is not a claim that MJL runs Arden&rsquo;s roster.</p>
        {link("/work/arden", "Read the project")}
      </div>
    </div></section>
  </main>'''


def services():
    return f'''<main id="main">
    <header class="page-hero"><div class="wrap">
      <p class="eyebrow">Services</p>
      <h1>Digital, growth, and partnerships.</h1>
      <p class="lede">Three disciplines. Each one has its own page, so you can send a direct link. Prices stay in the proposal, not on the site.</p>
    </div></header>
    <section class="band" style="border-top:0;padding-top:0"><div class="wrap">
      <h2>Digital</h2>
      <a class="discipline" href="/services/websites"><span class="num">01</span><h3>Website development</h3><p>A custom site on the client&rsquo;s domain, built to be changed later.</p><span class="go">Open</span></a>
      <a class="discipline" href="/services/creator-websites"><span class="num">02</span><h3>Creator websites</h3><p>A digital home for a public name, including shops and affiliate links when they belong.</p><span class="go">Open</span></a>
      <a class="discipline" href="/services/brand-identity"><span class="num">03</span><h3>Brand identity</h3><p>The name, the mark, and the type, built with the site rather than beside it.</p><span class="go">Open</span></a>
      <a class="discipline" href="/services/ongoing"><span class="num">04</span><h3>Ongoing management</h3><p>Hosting, maintenance, and a portal for the requests that come after launch.</p><span class="go">Open</span></a>
      <h2 style="margin-top:48px">Growth</h2>
      <a class="discipline" href="/services/email"><span class="num">05</span><h3>Email marketing</h3><p>A list the client owns, and mail that has a reason to be sent.</p><span class="go">Open</span></a>
      <a class="discipline" href="/services/newsletters"><span class="num">06</span><h3>Managed newsletters</h3><p>A weekly letter, including shoppable creator issues. Miranda Parker is the example.</p><span class="go">Open</span></a>
      <a class="discipline" href="/services/affiliate"><span class="num">07</span><h3>Affiliate commerce</h3><p>LTK and ShopMy, organized on the site or inside the email.</p><span class="go">Open</span></a>
      <h2 style="margin-top:48px">Partnerships</h2>
      <a class="discipline" href="/services/partnerships"><span class="num">08</span><h3>Brand partnership management</h3><p>Outreach, introductions, and commission work. No campaign is promised.</p><span class="go">Open</span></a>
    </div></section>
  </main>'''


def service(kicker, h1, lede, audience, does, handles, process, example, primary, secondary=None, preview=False):
    handle_items = "".join(f"<li><span>{i:02d}</span><div><h3>{t}</h3><p>{p}</p></div></li>" for i, (t, p) in enumerate(handles, 1))
    prev = ""
    if preview:
        prev = f'<p>{link(preview, "Ask for a free website preview")}</p>'
    second = ""
    if secondary:
        second = f'<p style="margin-top:12px">{link(secondary[0], secondary[1])}</p>'
    return f'''<main id="main">
    <header class="page-hero"><div class="wrap">
      <p class="crumbs"><a href="/services">Services</a> / {kicker}</p>
      <p class="eyebrow">{kicker}</p>
      <h1>{h1}</h1>
      <p class="lede">{lede}</p>
      {actions((primary[0], primary[1], "btn"))}
    </div></header>
    <section class="band"><div class="wrap layout-side">
      <div>
        <h2>Who it is for</h2>
        <p>{audience}</p>
      </div>
      <div>
        <h2>What it is</h2>
        {does}
      </div>
    </div></section>
    <section class="band"><div class="wrap">
      <h2>What MJL handles</h2>
      <ol class="steps">{handle_items}</ol>
    </div></section>
    <section class="band"><div class="wrap">
      <h2>How it goes</h2>
      {steps(process)}
    </div></section>
    <section class="band"><div class="wrap">
      <h2>In the work</h2>
      {example}
      {second}
      {prev}
    </div></section>
  </main>'''


def websites():
    return service(
        "Digital",
        "Website development",
        "A site with a job: show the work, take an inquiry, and stay editable after it launches.",
        "Businesses first, and anyone who needs a primary site rather than a profile.",
        "<p>MJL designs and builds the site on the client&rsquo;s domain. The pages are few. Each one has a reason to exist. Hosting and the first round of revisions are part of the build.</p>",
        [
            ("Structure", "The pages, the order, and the one action you want a visitor to take."),
            ("Design and build", "Type, photography, and a build that matches the work, not a template with the logo swapped."),
            ("Launch", "The domain, the handover, and a way to request changes afterward."),
        ],
        [
            ("Conversation", "I learn what the business actually does, and who needs to reach it."),
            ("Preview, if you want one", "A free website preview is available on this path only. It is a site, not a sample of every service."),
            ("Build and launch", "MJL builds it, you review it, it goes live, and the portal is how later edits start."),
        ],
        f'''<div class="pair">
          <article class="card"><a class="shot" href="/work/loftus">{single("/assets/shots/loftus-prod-d-1440.webp", A_LOFT_D, 1440, 1000)}</a><h3>Loftus Construction</h3><p>Live at loftusconstruction.com.</p></article>
          <article class="card">{shot("lewiston-projects-d", A_LEW_D, 1440, 900)}<h3>Lewiston Design &amp; Build</h3><p>Custom homes, with the projects on the page.</p></article>
        </div>''',
        ("/contact?audience=business&interest=website", "Start a website"),
        ("/work/loftus", "Read Loftus"),
        "/contact?audience=business&interest=preview",
    )


def creator_sites():
    return service(
        "Digital",
        "Creator websites",
        "A domain you own, for the work, the shop, and a way to be reached. Not a link in bio with extra steps.",
        "Creators who want a home that can hold looks, services, and affiliate links without being rebuilt every month.",
        "<p>The site can include a shop, LTK, and ShopMy when that is part of the work. It can also be a studio site, the way ABC Styling is: services, photographs, and a way to book.</p>",
        [
            ("The home", "A first screen that is the person, not a grid of every platform icon."),
            ("The shop, if there is one", "Looks and links organized so a visitor can find the piece, not hunt for it."),
            ("Edits", "New work goes up through the portal. You do not file a ticket into a void."),
        ],
        [
            ("Send the name", "The handle, the domain if you have one, and what the site needs to do."),
            ("Build", "MJL designs it around the existing photographs and the real offer."),
            ("Keep it", "Ongoing edits are a separate engagement if you want them."),
        ],
        f'''<div class="pair">
          <article class="card"><a class="shot" href="/work/abc-styling">{shot("annie-live-d", A_ANNIE, 1440, 900)}</a><h3>ABC Styling</h3></article>
          <article class="card"><a class="shot" href="/work/denise-mercedes">{shot("denise-home-d", A_DEN_D, 1440, 900)}</a><h3>Denise Mercedes</h3></article>
        </div>''',
        ("/contact?audience=creator&interest=website", "Start a creator site"),
        ("/work/abc-styling", "Read ABC Styling"),
        "/contact?audience=creator&interest=preview",
    )


def identity():
    return service(
        "Digital",
        "Brand identity",
        "The name, the mark, and the type, decided with the site so they are the same piece of work.",
        "A business or a public name that needs to look like one thing across the site, the email, and a deck.",
        "<p>MJL does this as part of a site, not as a binder of unused directions. ABC Styling carries a wordmark. Arden Collective carries a seal. Both are in the work, on the live sites.</p>",
        [
            ("Naming check", "Use the name you already have, unless it is genuinely in the way."),
            ("Mark and type", "A wordmark or a seal, and a small set of type and color choices."),
            ("Application", "The site first. Email and a simple deck if the engagement includes them."),
        ],
        [
            ("Look at the work", "I start from photographs and the actual offer, not from a moodboard of other brands."),
            ("Decide a small system", "Enough rules to keep the next page consistent."),
            ("Ship it on the site", "The identity is finished when it is in use."),
        ],
        f'''<div class="pair">
          <article class="card">{shot("annie-work-d", "ABC Styling lookbook: styled looks, one beside the next.", 1440, 900)}<h3>ABC Styling</h3></article>
          <article class="card">{shot("arden-home-d", A_ARD_D, 1440, 900)}<h3>Arden Collective</h3></article>
        </div>''',
        ("/contact?interest=website", "Start with the site"),
        ("/services/websites", "Website development"),
    )


def email_page():
    return service(
        "Growth",
        "Email marketing",
        "Mail from a list the client owns. Sent when there is something to say.",
        "Businesses and public names who want a channel that is not rented from a social platform.",
        "<p>The published example of ongoing mail is Miranda Parker&rsquo;s weekly letter, on the newsletter page. Business email is the same discipline, written for a company. I will not invent a business email program to fill this page.</p><p>SMS exists as a compliance ready option for clients who already use the portal alerts. It is not the headline of this service. The rules are on the SMS Alerts page.</p>",
        [
            ("The list", "Where addresses come from, and how someone leaves."),
            ("The mail", "What goes out, how often, and who approves it."),
            ("The keep", "MJL can run it, or set it up and hand you a system you can actually use."),
        ],
        [
            ("Say what the mail is for", "A launch, a weekly note, or a list that has gone quiet."),
            ("Set the tool", "The sending platform, the from address, and the template."),
            ("Send on a rhythm", "Or stop, if there is nothing worth sending."),
        ],
        f'<p>{link("/work/miranda-parker", "Miranda Parker, the newsletter example")}</p><p>{link("/sms-alerts", "SMS Alerts policy")}</p>',
        ("/contact?interest=email", "Ask about email"),
        ("/services/newsletters", "Managed newsletters"),
    )


def newsletters():
    return service(
        "Growth",
        "Managed creator newsletters",
        "A letter on a schedule. For creators, that often means the week&rsquo;s outfits, with the products beside them.",
        "Creators who want an audience they own, and businesses who want a letter with a name on it.",
        "<p>Miranda Parker&rsquo;s What I Wore is the example in the library. One real issue is shown, October 28 to 31. Creator posts become the email. Products and affiliate links are grouped with the look they belong to. Miranda approves the issue before it sends. The list is hers, which means it is still there if a platform changes its mind.</p><p>If Substack is the right home, MJL can run it. Annie Culbertson&rsquo;s site links to her own Substack. That letter is hers. This page does not claim MJL writes it.</p>",
        [
            ("Collect", "The looks, links, and notes from the week."),
            ("Organize", "Each product sits with the outfit, not in a dump of affiliate links."),
            ("Approve and send", "The creator sees it first. Then it goes to the list."),
        ],
        [
            ("Pick the rhythm", "Weekly is the shape of the Miranda letter. Another rhythm is fine if the work supports it."),
            ("Build the first issue", "So the format is real before it is a habit."),
            ("Keep the approval", "Nothing sends on a guess."),
        ],
        frames(shot("miranda-email-d", A_MIR_D, 1440, 828), shot("miranda-email-p", A_MIR_P, 390, 844, "phone")),
        ("/contact?audience=creator&interest=newsletters", "Ask about a newsletter"),
        ("/work/miranda-parker", "Read the project"),
    )


def affiliate():
    return service(
        "Growth",
        "Affiliate commerce",
        "LTK and ShopMy, placed where a person can actually use them.",
        "Creators whose recommendations are part of the work, on a site or inside an email.",
        "<p>Denise Mercedes is the site example: a shop and a lookbook, with LTK and ShopMy. Miranda Parker is the email example: links live with the outfit. MJL does not publish earnings, and this page will not guess at them.</p>",
        [
            ("Choose the home", "The site, the email, or both."),
            ("Group the products", "By look, by week, or by the way the creator already talks about them."),
            ("Keep the links current", "Dead links and last season&rsquo;s pieces come out."),
        ],
        [
            ("Audit what exists", "The current LTK, ShopMy, or Amazon setup."),
            ("Give it a structure", "A page or an email block with a job."),
            ("Hand it a rhythm", "Who adds new pieces, and who checks them."),
        ],
        f'''<div class="pair">
          <article class="card"><a class="shot" href="/work/denise-mercedes">{shot("denise-home-d", A_DEN_D, 1440, 900)}</a><h3>Denise Mercedes</h3></article>
          <article class="card"><a class="shot" href="/work/miranda-parker">{shot("miranda-email-d", A_MIR_D, 1440, 828)}</a><h3>Miranda Parker</h3></article>
        </div>''',
        ("/contact?interest=affiliate", "Ask about affiliate setup"),
        ("/work/denise-mercedes", "Denise Mercedes"),
    )


def partnerships():
    return service(
        "Partnerships",
        "Brand partnership management",
        "Outreach, introductions, and the follow through. Commission based. A campaign is not promised.",
        "Creators, athletes, and the managers who already represent them. This does not replace that manager.",
        "<p>MJL finds relevant brands, makes the introduction, and keeps the conversation in one place. Paid work, when it happens, is sourced. It is not guaranteed, and it is not listed here as a result. No completed campaign is published on this page yet. That is intentional.</p>",
        [
            ("Fit", "Which brands make sense for the person, and which do not."),
            ("Outreach", "A direct note, from a real address, not a blast."),
            ("The relationship", "Replies, materials, and the next step, tracked so nothing depends on a forgotten DM."),
        ],
        [
            ("A conversation", "I need the audience, the boundaries, and whether a manager is already involved."),
            ("A short list", "Brands worth a note. Not a hundred."),
            ("Commission", "If a paid partnership is agreed, the terms are in writing. If nothing is agreed, nothing is owed a story."),
        ],
        f'<p class="measure">The offer also sits on the creators page, for people who arrive there first.</p><p>{link("/creators#brand-partnerships", "Creators: commercial opportunity")}</p>',
        ("/contact?interest=partnerships", "Ask about partnerships"),
    )


def ongoing():
    return service(
        "Digital",
        "Ongoing website management",
        "The site after launch: requests, edits, hosting, and a person who answers.",
        "Clients with a site MJL built, and people who already have a site that needs a keeper. You do not have to start with a new build.",
        "<p>You send a change in a sentence. I reply in the same thread. The portal is where the request, the file, and the status live. The picture on this page is a demonstration with sample text. It is not a client&rsquo;s inbox.</p>",
        [
            ("Requests", "A note, a file, or a question, in the portal."),
            ("The change", "Copy, images, a page, a fix. Scoped before it is a surprise."),
            ("Care", "Hosting, updates, and a check that the site still does its job."),
        ],
        [
            ("Access", "You get a login. I get the request."),
            ("The thread", "Status stays visible. You do not have to ask where it went."),
            ("A rhythm", "Some clients write when something changes. Some want a standing check."),
        ],
        f'''<figure class="shot">{shot("portal-edits-d", "The Edits view in a demonstration portal: sample requests marked Live or With Mitchell, and a box to message MJL.", 1440, 900)}
        <figcaption class="note">Demonstration. Not a real client thread.</figcaption></figure>''',
        ("/contact?interest=ongoing", "Ask about ongoing management"),
        ("/clients", "Client login"),
    )


def case(klass, crumb, kicker, h1, lede, live, fact_pairs, body, shots, related):
    rel = "".join(f'<p>{link(h, t)}</p>' for h, t in related)
    return f'''<main id="main">
    <article class="{klass}">
      <header class="page-hero"><div class="wrap">
        <p class="crumbs"><a href="/work">Work</a> / {crumb}</p>
        <p class="eyebrow">{kicker}</p>
        <h1>{h1}</h1>
        <p class="lede">{lede}</p>
        {actions((live[0], live[1], "ext" if str(live[0]).startswith("http") else "btn"))}
      </div></header>
      <div class="wrap stack">
        {shots}
        {facts(fact_pairs)}
        {body}
        <div><h2>Related</h2>{rel}</div>
      </div>
    </article>
  </main>'''


def abc():
    return case(
        "case-annie",
        "ABC Styling",
        "Creative flagship",
        "Personal style, translated into a digital identity.",
        "Annie Culbertson is a personal stylist in New York. The site is her studio: the services, the photographs, and a way to start.",
        ("https://www.anniebculbertson.com/", "anniebculbertson.com"),
        [
            ("Client", "Annie Culbertson, ABC Styling"),
            ("Industry", "Personal styling"),
            ("Disciplines", "Digital"),
            ("Live", '<a href="https://www.anniebculbertson.com/" target="_blank" rel="noopener">anniebculbertson.com</a>'),
        ],
        """<section><h2>Overview</h2><p>The photographs lead. The wordmark and the color sit with them, not on top of a generic layout. A visitor can see the work and find the services without a tour.</p></section>
        <section><h2>Approach</h2><p>Keep the pages few. Let the styling pictures be the design. Put the offer in plain language.</p></section>
        <section><h2>Deliverables</h2><p>The website, the wordmark as it appears on the site, and the service pages. Fees for Annie&rsquo;s own sessions stay on her site. They are not listed here.</p></section>""",
        frames(shot("annie-live-d", A_ANNIE, 1440, 900), shot("annie-services-p", A_ANNIE_P, 390, 844, "phone")),
        [("/services/creator-websites", "Creator websites"), ("/services/brand-identity", "Brand identity"), ("/work/denise-mercedes", "Denise Mercedes")],
    )


def loftus():
    return case(
        "case-loftus",
        "Loftus Construction",
        "Commercial flagship",
        "Heavy civil work, on the live site.",
        "Loftus Construction builds bridges and heavy civil work, and has since 1994. The site MJL shows is the production site.",
        ("https://loftusconstruction.com/", "loftusconstruction.com"),
        [
            ("Client", "Loftus Construction, Inc."),
            ("Industry", "Heavy civil construction"),
            ("Disciplines", "Digital"),
            ("Live", '<a href="https://loftusconstruction.com/" target="_blank" rel="noopener">loftusconstruction.com</a>'),
        ],
        """<section class="layout-side"><div><h2>Overview</h2><p>The homepage leads with a job in the field and a line of dates. Projects, capabilities, and contact are the structure. An earlier concept preview is not linked, and it is not shown.</p></section>
        <div><h2>Approach</h2><p>Treat the work as the record. Name the road, the phase, and the crew. Do not wrap a contractor in a brochure layout.</p><h2 style="margin-top:28px">Deliverables</h2><p>The website, as it is live now. Desktop and phone, captured from loftusconstruction.com.</p></div></section>""",
        frames(
            single("/assets/shots/loftus-prod-d-1440.webp", A_LOFT_D, 1440, 1000),
            single("/assets/shots/loftus-prod-p-390.webp", A_LOFT_P, 390, 844),
        ),
        [("/services/websites", "Website development"), ("/businesses", "For businesses"), ("/work/abc-styling", "ABC Styling")],
    )


def miranda():
    return case(
        "case-miranda",
        "Miranda Parker",
        "Growth flagship",
        "The week, sent as a letter.",
        "What I Wore is a weekly email. The issue in this library is October 28 to 31. It opens on a black leather jacket and light jeans.",
        ("/contact?audience=creator&interest=newsletters", "Ask about a newsletter"),
        [
            ("Client", "Miranda Parker"),
            ("Industry", "Creator"),
            ("Disciplines", "Growth"),
            ("Example", "What I Wore, October 28 to 31"),
        ],
        """<section><h2>Overview</h2><p>Posts and outfits from the week become the email. Products and affiliate links sit with the look they belong to, not in a separate pile. Miranda approves the issue before it sends. The list is an audience she owns.</p></section>
        <section><h2>Approach</h2><p>One issue, one week, a clear order. No open rates and no revenue on this page. A second issue is not in the asset library yet.</p></section>
        <section><h2>Deliverables</h2><p>The managed email: gathering the looks, placing the links, the approval, and the send. This is not presented as a finished newsletter product for every creator. It is this engagement.</p></section>""",
        frames(shot("miranda-email-d", A_MIR_D, 1440, 828), shot("miranda-email-p", A_MIR_P, 390, 844, "phone")),
        [("/services/newsletters", "Managed newsletters"), ("/services/affiliate", "Affiliate commerce"), ("/creators", "For creators")],
    )


def marie():
    return case(
        "case-marie",
        "Marie McCool",
        "Athlete flagship",
        "A career, on a site in her name.",
        "The live site holds the playing record, a shop, and a page for brand inquiries. It says, on the site itself, that it is not an official team or university page.",
        ("https://mariemccool.com/", "mariemccool.com"),
        [
            ("Client", "Marie McCool"),
            ("Industry", "Athlete"),
            ("Disciplines", "Digital"),
            ("Live", '<a href="https://mariemccool.com/" target="_blank" rel="noopener">mariemccool.com</a>'),
        ],
        """<section><h2>Overview</h2><p>A social profile scrolls away. A link in bio is a list. This is a site. It can hold the career, the shop, and a way for a brand to write.</p></section>
        <section><h2>Approach</h2><p>Use her name, her photographs, and a short set of pages. Do not imply representation. MJL did not secure sponsorships, and the project page does not claim any.</p></section>
        <section><h2>Deliverables</h2><p>The website: home, the career, looks, and a partnerships page that is hers to receive inquiries. Not an agent agreement.</p></section>""",
        frames(shot("marie-home-d", A_MAR_D, 1440, 1100), shot("marie-home-p", A_MAR_P, 390, 844, "phone")),
        [("/athletes", "For athletes"), ("/services/creator-websites", "Creator websites"), ("/agencies", "Agencies and management")],
    )


def denise():
    return case(
        "case-denise",
        "Denise Mercedes",
        "Creator commerce",
        "Looks, a shop, and the links.",
        "Denise Mercedes is a creator in New Jersey. The site is a shop and a lookbook, with LTK and ShopMy. Newsletter work is not part of what is live.",
        ("https://www.denisemmercedes.com/", "denisemmercedes.com"),
        [
            ("Client", "Denise Mercedes"),
            ("Industry", "Creator"),
            ("Disciplines", "Digital, affiliate commerce"),
            ("Live", '<a href="https://www.denisemmercedes.com/" target="_blank" rel="noopener">denisemmercedes.com</a>'),
        ],
        """<section><h2>Overview</h2><p>The homepage is a photograph and a way into the looks. Shop, lookbook, about, and a way to work with her. Affiliate destinations are linked, not buried.</p></section>
        <section><h2>Approach</h2><p>Let the pictures carry it. Keep the shop findable on a phone. Do not add a newsletter story that has not shipped.</p></section>
        <section><h2>Deliverables</h2><p>The website and the affiliate presentation. No managed newsletter is claimed for this project.</p></section>""",
        frames(shot("denise-home-d", A_DEN_D, 1440, 900), shot("denise-home-p", A_DEN_P, 390, 844, "phone")),
        [("/services/affiliate", "Affiliate commerce"), ("/services/creator-websites", "Creator websites"), ("/work/abc-styling", "ABC Styling")],
    )


def arden():
    return case(
        "case-arden",
        "Arden Collective",
        "Client",
        "A management practice, set in type.",
        "Arden Collective is a client. The site describes a boutique management practice: content, brand partnerships, and the work behind a creator business.",
        ("https://ardencollective.co/", "ardencollective.co"),
        [
            ("Client", "Arden Collective"),
            ("Industry", "Talent management"),
            ("Disciplines", "Digital"),
            ("Live", '<a href="https://ardencollective.co/" target="_blank" rel="noopener">ardencollective.co</a>'),
        ],
        """<section><h2>Overview</h2><p>The seal, a short statement, and a list of what the practice actually does. It reads as a studio, not as a staffing page.</p></section>
        <section><h2>Approach</h2><p>Editorial type, a small number of sections, and language taken from the work. MJL built the site. MJL does not manage Arden&rsquo;s roster.</p></section>
        <section><h2>Deliverables</h2><p>The website, including the seal as it appears there, and a contact path.</p></section>""",
        frames(shot("arden-home-d", A_ARD_D, 1440, 900), shot("arden-contact-p", A_ARD_P, 390, 844, "phone")),
        [("/agencies", "Agencies and management"), ("/services/brand-identity", "Brand identity"), ("/services/websites", "Website development")],
    )


def about():
    return f'''<main id="main">
    <header class="page-hero"><div class="wrap">
      <p class="eyebrow">About</p>
      <h1>Independent by design.</h1>
      <p class="lede">MJL Collective was founded by Mitchell Lisa to help businesses and individuals build, manage, and grow a digital presence. The work spans design, technology, marketing, and commercial partnerships. Clients work directly with Mitchell, from the first conversation through launch and the work that follows.</p>
    </div></header>
    <section class="band"><div class="wrap split">
      <figure class="portrait">
        <picture>
          <source type="image/avif" srcset="/assets/mitchell-560.avif?v=h2 560w, /assets/mitchell-840.avif?v=h2 840w, /assets/mitchell-1122.avif?v=h2 1122w" sizes="(min-width: 860px) 40vw, 100vw">
          <img src="/assets/mitchell-840.webp?v=h2" srcset="/assets/mitchell-560.webp?v=h2 560w, /assets/mitchell-840.webp?v=h2 840w, /assets/mitchell-1122.webp?v=h2 1122w" sizes="(min-width: 860px) 40vw, 100vw" alt="Mitchell Lisa in a black MJL Collective cap and a cream sweater" width="1122" height="1402" loading="lazy" decoding="async">
        </picture>
      </figure>
      <div class="measure">
        <h2>Why it exists</h2>
        <p>A site, a list, and a commercial relationship are usually split across vendors who do not talk. MJL keeps them in one practice, so the site and the email and the outreach are not three strangers.</p>
        <h2>Direct</h2>
        <p>You work with me. That is an advantage of a founder led studio, not a smaller version of an account team. I am not going to invent colleagues to make the practice sound larger.</p>
        <h2>How it changed</h2>
        <p>The work started with custom websites. It now includes ongoing management, email and newsletters, affiliate commerce, and brand partnerships. A new client does not have to begin with a website.</p>
        {actions(("/contact", "Start a conversation", "btn"), ("/work", "See the work", "text"))}
      </div>
    </div></section>
  </main>'''


def contact():
    interests = [
        ("preview", "Free website preview"),
        ("website", "Website project"),
        ("email", "Email marketing"),
        ("newsletters", "Managed newsletter"),
        ("affiliate", "Affiliate commerce"),
        ("partnerships", "Brand partnerships"),
        ("ongoing", "Ongoing management"),
        ("agency", "Agency or roster"),
        ("general", "General"),
    ]
    boxes = "".join(
        f'<label><input type="checkbox" name="interest" value="{v}"> {label}</label>' for v, label in interests
    )
    options = "".join(
        f'<option value="{v}">{label}</option>' for v, label in [
            ("", "Choose one"),
            ("business", "Business"),
            ("creator", "Creator"),
            ("athlete", "Athlete"),
            ("musician", "Musician"),
            ("agency", "Agency or management"),
            ("other", "Something else"),
        ]
    )
    return f'''<main id="main">
    <header class="page-hero"><div class="wrap">
      <p class="eyebrow">Contact</p>
      <h1>Tell me what you need.</h1>
      <p class="lede">One note is enough. If you want a website preview, say so. That preview is only a website.</p>
    </div></header>
    <section class="meet"><div class="wrap grid">
      <form class="cf" id="cf" method="post" action="/api/contact" novalidate>
        <input class="hp" type="text" name="company" tabindex="-1" autocomplete="off" aria-hidden="true">
        <div class="cf-grid">
          <label><span>Name</span><input name="name" required maxlength="200" autocomplete="name"></label>
          <label><span data-identity-label>Business or public name</span><input name="identity" required maxlength="200" autocomplete="organization"></label>
          <label><span>Email</span><input name="email" type="email" required maxlength="200" autocomplete="email"></label>
          <label><span>Website or social</span><input name="link" type="text" maxlength="300" autocapitalize="off" spellcheck="false" placeholder="site.com or @name"><span class="note" data-link-hint hidden>Required for a website preview.</span></label>
          <label class="full"><span>Who this is for</span><select name="audience" required>{options}</select></label>
          <fieldset class="full checks">
            <legend class="field-label">What you need</legend>
            {boxes}
          </fieldset>
          <label class="full"><span>Message</span><textarea name="message" required rows="5" maxlength="4000" placeholder="A sentence or two is enough."></textarea></label>
        </div>
        <div class="cf-foot">
          <button class="btn" type="submit">Send</button>
          <p class="cf-note" hidden role="alert"><span data-err>Something went wrong.</span> <a href="mailto:mitchell@mjlcollective.com">Email me directly instead.</a></p>
        </div>
        <div class="cf-sent" hidden tabindex="-1">
          <p class="big">Got it.</p>
          <p>Your note is in my inbox. I will write back.</p>
        </div>
      </form>
      <aside>
        <div class="block">
          <h2>Email</h2>
          <p>The form comes to my inbox. I read it.</p>
          <a class="text-link" href="mailto:mitchell@mjlcollective.com">mitchell@mjlcollective.com</a>
        </div>
        <div class="block">
          <h2>Already a client?</h2>
          <p>Send the change through the portal.</p>
          <a class="text-link" href="/clients">Client login</a>
        </div>
      </aside>
    </div></section>
  </main>'''


def clients_page():
    groups = [
        ("Creators", [
            ("/work/miranda-parker", "/assets/logos/miranda-parker.svg?v=20261109", "Miranda Parker", 5460, 869, False),
            ("/work/abc-styling", "/assets/logos/abc-styling.svg?v=20261010", "ABC Styling", 1011, 174, False),
            ("/work/denise-mercedes", "/assets/logos/denise-mercedes.svg?v=20261116", "Denise Mercedes", 1439, 260, False),
        ]),
        ("Athletes", [
            ("/work/marie-mccool", "/assets/logos/marie-mccool.svg?v=20261116", "Marie McCool", 7656, 792, False),
        ]),
        ("Musicians", [
            ("https://www.aspen-music.com", "/assets/logos/aspen.webp?v=20261116", "Aspen", 1400, 228, True),
        ]),
        ("Businesses", [
            ("/work/arden", "/assets/logos/arden-seal-small.svg", "Arden Collective", 827, 985, False),
            ("/work/loftus", "/assets/logos/loftus.webp?v=20261010", "Loftus Construction", 1219, 305, False),
            ("https://lewistondesignbuild.com", "/assets/logos/lewiston.webp?v=20261010", "Lewiston Design &amp; Build", 520, 520, True),
            ("https://www.simosbarbering.com", "/assets/logos/simos.webp?v=20261010", "Simo&rsquo;s Barbering", 1046, 571, True),
            ("https://georgeinsurance.agency", "/assets/logos/george.webp?v=20261010", "George Gravenstine Agency", 799, 409, True),
            ("https://www.bluethreadz.com", "/assets/logos/bluethreadz.webp?v=20261010", "BlueThreadz", 1024, 156, True),
            ("https://www.dorothysflower.shop", "/assets/logos/dorothy.webp", "Dorothy&rsquo;s Flower Shop, an MJL venture", 700, 1337, True),
        ]),
    ]
    html = []
    for title, items in groups:
        lis = []
        for href, src, name, w, h, ext in items:
            extra = ' target="_blank" rel="noopener"' if ext else ""
            lis.append(f'<li><a href="{href}"{extra}><img src="{src}" width="{w}" height="{h}" alt=""><span class="nm">{name}</span></a></li>')
        html.append(f'<h2>{title}</h2><ul class="logo-grid">{"".join(lis)}</ul>')
    return f'''<main id="main">
    <header class="page-hero"><div class="wrap">
      <p class="eyebrow">Clients</p>
      <h1>Clients.</h1>
      <p class="lede">This page used to be called Partners. That word was doing two jobs, and both of them badly. The names here are clients, plus Dorothy&rsquo;s Flower Shop, which is an MJL venture. Commercial partnership work has its own page.</p>
      {link("/services/partnerships", "Brand partnerships")}
    </div></header>
    <section class="band" style="border-top:0"><div class="wrap stack">{''.join(html)}</div></section>
  </main>'''


def missing():
    return '''<main id="main">
    <section class="miss"><div class="wrap">
      <p class="eyebrow">404</p>
      <h1>That page is not here.</h1>
      <p class="lede">The address may have changed. The work, the services, and a way to write are still up.</p>
      <div class="actions"><a class="btn" href="/">Home</a><a class="text-link" href="/work">Work</a><a class="text-link" href="/contact">Contact</a></div>
    </div></section>
  </main>'''


PAGES = [
    ("/", "MJL Collective | Presence, audience, and partnerships", "An independent digital and strategic studio. Websites, email and newsletters, and commercial partnerships. You work with Mitchell Lisa.", home, True),
    ("/work", "Work | MJL Collective", "Flagship projects and the archive. ABC Styling, Loftus Construction, Miranda Parker, Marie McCool, Denise Mercedes, and Arden Collective.", work, False),
    ("/who", "Who we work with | MJL Collective", "Businesses, creators, athletes, musicians, and the agencies and managers who work with them.", who, False),
    ("/businesses", "Businesses | MJL Collective", "Websites and ongoing care for businesses. Loftus Construction leads. Industries are not treated as one category.", businesses, False),
    ("/creators", "Creators | MJL Collective", "Three paths for creators: a digital home, an owned audience, and commercial partnerships on commission.", creators, False),
    ("/athletes", "Athletes | MJL Collective", "A site for an athletic career. Marie McCool is the example. MJL does not offer representation.", athletes, False),
    ("/musicians", "Musicians | MJL Collective", "A site for the music. Aspen is the project. This part of the practice is early.", musicians, False),
    ("/agencies", "Agencies and management | MJL Collective", "MJL works alongside managers on a talent or a roster. It does not replace the manager.", agencies, False),
    ("/services", "Services | MJL Collective", "Digital, growth, and partnerships. Websites, identity, email, newsletters, affiliate commerce, and brand partnerships.", services, False),
    ("/services/websites", "Website development | MJL Collective", "Custom websites for businesses and public names, including a free website preview on this path only.", websites, False),
    ("/services/creator-websites", "Creator websites | MJL Collective", "A site on your own domain for the work, the shop, and a way to be reached.", creator_sites, False),
    ("/services/brand-identity", "Brand identity | MJL Collective", "Name, mark, and type, built with the website rather than as a separate binder.", identity, False),
    ("/services/email", "Email marketing | MJL Collective", "Email from a list the client owns. The published example is a creator newsletter, described honestly.", email_page, False),
    ("/services/newsletters", "Managed newsletters | MJL Collective", "Weekly letters, including shoppable creator email. Miranda Parker's What I Wore is the example.", newsletters, False),
    ("/services/affiliate", "Affiliate commerce | MJL Collective", "LTK and ShopMy on a site or in an email. No earnings are published.", affiliate, False),
    ("/services/partnerships", "Brand partnership management | MJL Collective", "Commission based brand outreach and introductions. A campaign is never promised.", partnerships, False),
    ("/services/ongoing", "Ongoing website management | MJL Collective", "Requests, edits, hosting, and a direct reply after launch, through the client portal.", ongoing, False),
    ("/about", "About | MJL Collective", "MJL Collective was founded by Mitchell Lisa. Clients work directly with him. Lets Link LLC does business as MJL Collective.", about, False),
    ("/contact", "Contact | MJL Collective", "Write to Mitchell Lisa. Website, email, newsletter, affiliate, partnership, or ongoing management.", contact, False),
    ("/partners", "Clients | MJL Collective", "Clients of MJL Collective, and Dorothy's Flower Shop, an MJL venture. Brand partnerships are a separate service.", clients_page, False),
    ("/work/abc-styling", "ABC Styling | MJL Collective", "Personal style, translated into a digital identity. Annie Culbertson's site, by MJL Collective.", abc, False),
    ("/work/loftus", "Loftus Construction | MJL Collective", "The live Loftus Construction site, heavy civil construction since 1994.", loftus, False),
    ("/work/miranda-parker", "Miranda Parker | MJL Collective", "A weekly What I Wore email. How the outfits, the links, and the approval work.", miranda, False),
    ("/work/marie-mccool", "Marie McCool | MJL Collective", "An athlete site in Marie McCool's name. Not representation, and not a claim about sponsorships.", marie, False),
    ("/work/denise-mercedes", "Denise Mercedes | MJL Collective", "Creator commerce and affiliate presentation for Denise Mercedes. Newsletter work is not claimed.", denise, False),
    ("/work/arden", "Arden Collective | MJL Collective", "A client site for a boutique talent management practice.", arden, False),
]
