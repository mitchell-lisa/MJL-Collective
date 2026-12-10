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
A_PORT = "The client portal: a request in the thread, and a reply from MJL."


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


OPENING = '''    <section class="hero-cols" aria-labelledby="hello">
      <div class="wrap hero-cols-intro">
        <h1 id="hello">A digital studio for businesses and public figures.</h1>
      </div>
      <div class="hero-cols-grid">
        <a class="hero-col businesses" href="/businesses">
          <img src="/assets/hero/home-businesses-1600.webp?v=20261203h" srcset="/assets/hero/home-businesses-800.webp?v=20261203h 800w, /assets/hero/home-businesses-1600.webp?v=20261203h 1400w" sizes="(max-width: 700px) 50vw, 25vw" alt="" width="800" height="1234" fetchpriority="high" decoding="async">
          <span class="hero-col-name"><span class="hero-col-t">Businesses</span></span>
        </a>
        <a class="hero-col creators" href="/creators">
          <img src="/assets/hero/home-creators-1600.webp?v=20261203j" srcset="/assets/hero/home-creators-800.webp?v=20261203j 800w, /assets/hero/home-creators-1600.webp?v=20261203j 1600w" sizes="(max-width: 700px) 50vw, 25vw" alt="" width="800" height="1320" fetchpriority="high" decoding="async">
          <span class="hero-col-name"><span class="hero-col-t">Creators</span></span>
        </a>
        <a class="hero-col athletes" href="/athletes">
          <img src="/assets/hero/home-athletes-1600.webp?v=20261203h" srcset="/assets/hero/home-athletes-800.webp?v=20261203h 720w, /assets/hero/home-athletes-1600.webp?v=20261203h 1200w" sizes="(max-width: 700px) 50vw, 25vw" alt="" width="720" height="900" decoding="async">
          <span class="hero-col-name"><span class="hero-col-t">Athletes</span></span>
        </a>
        <a class="hero-col musicians" href="/musicians">
          <img src="/assets/hero/home-musicians-1600.webp?v=20261203h" srcset="/assets/hero/home-musicians-800.webp?v=20261203h 800w, /assets/hero/home-musicians-1600.webp?v=20261203h 1365w" sizes="(max-width: 700px) 50vw, 25vw" alt="" width="800" height="1200" decoding="async">
          <span class="hero-col-name"><span class="hero-col-t">Musicians</span></span>
        </a>
      </div>
    </section>
    <section class="paths" aria-label="Who it is for">
      <div class="wrap">
        <div class="path-grid">
          <a class="path" href="/businesses">
            <span class="k">For businesses</span>
            <h3>A site and brand that look like the work.</h3>
            <p>I design it, build it, and keep it running.</p>
            <span class="go">The business site</span>
          </a>
          <a class="path" href="/creators">
            <span class="k">For creators</span>
            <h3>One home for everything you post.</h3>
            <p>Looks, finds and a weekly email.</p>
            <span class="go">The creator site</span>
          </a>
          <a class="path" href="/athletes">
            <span class="k">For athletes</span>
            <h3>A site that looks like the career.</h3>
            <p>Highlights, partners and brand inquiries.</p>
            <span class="go">The athlete site</span>
          </a>
          <a class="path" href="/musicians">
            <span class="k">For musicians</span>
            <h3>A site that holds the music.</h3>
            <p>Music, shows and press.</p>
            <span class="go">The musician site</span>
          </a>
        </div>
      </div>
    </section>
    <section class="clients" aria-labelledby="clients-h">
      <div class="wrap">
        <div class="clients-head">
          <h2 id="clients-h">People I work with.</h2>
          <a class="link" href="/partners">See everyone</a>
        </div>
        <div class="trusted-row">
          <div class="trusted-view">
            <div class="trusted-track">
              <ul>
              <li><a href="/creators#weekly"><img class="mark-wide" src="/assets/logos/miranda-parker.svg?v=20261109" width="5460" height="869" alt="Miranda Parker" loading="lazy"></a></li>
              <li><a href="https://www.anniebculbertson.com" target="_blank" rel="noopener"><img class="mark-wide" src="/assets/logos/abc-styling.svg?v=20261010" width="1011" height="174" alt="ABC Styling" loading="lazy"></a></li>
              <li><a href="https://www.denisemmercedes.com" target="_blank" rel="noopener"><img class="mark-wide" src="/assets/logos/denise-mercedes.svg?v=20261116" width="1439" height="260" alt="Denise Mercedes" loading="lazy"></a></li>
              <li><a href="https://mariemccool.com" target="_blank" rel="noopener"><img class="mark-wide" src="/assets/logos/marie-mccool.svg?v=20261116" width="7656" height="792" alt="Marie McCool" loading="lazy"></a></li>
              <li><a href="https://www.aspen-music.com" target="_blank" rel="noopener"><img class="mark-wide" src="/assets/logos/aspen.webp?v=20261116" width="1400" height="228" alt="Aspen" loading="lazy"></a></li>
              <li><a href="https://ardencollective.co" target="_blank" rel="noopener"><img class="mark-stack" src="/assets/logos/arden-seal-small.svg" width="827" height="985" alt="Arden Collective" loading="lazy"></a></li>
              <li><a href="https://loftusconstruction.com" target="_blank" rel="noopener"><img class="mark-wide" src="/assets/logos/loftus.webp?v=20261010" width="1219" height="305" alt="Loftus Construction" loading="lazy"></a></li>
              <li><a href="https://lewistondesignbuild.com" target="_blank" rel="noopener"><img class="mark-stack" src="/assets/logos/lewiston.webp?v=20261010" width="520" height="520" alt="Lewiston Design &amp; Build" loading="lazy"></a></li>
              <li><a href="https://www.simosbarbering.com" target="_blank" rel="noopener"><img class="mark-wide" src="/assets/logos/simos.webp?v=20261010" width="1046" height="571" alt="Simo&rsquo;s Barbering" loading="lazy"></a></li>
              <li><a href="https://georgeinsurance.agency" target="_blank" rel="noopener"><img class="mark-wide" src="/assets/logos/george.webp?v=20261010" width="799" height="409" alt="George Gravenstine Insurance Agency" loading="lazy"></a></li>
              <li><a href="https://www.bluethreadz.com" target="_blank" rel="noopener"><img class="mark-wide" src="/assets/logos/bluethreadz.webp?v=20261010" width="1024" height="156" alt="BlueThreadz" loading="lazy"></a></li>
              <li><a href="https://www.dorothysflower.shop" target="_blank" rel="noopener"><img class="mark-stack" src="/assets/logos/dorothy.webp" width="700" height="1337" alt="Dorothy&rsquo;s Flower Shop" loading="lazy"></a></li>
              </ul>
              <ul aria-hidden="true">
              <li><a href="/creators#weekly" tabindex="-1"><img class="mark-wide" src="/assets/logos/miranda-parker.svg?v=20261109" width="5460" height="869" alt="" loading="lazy"></a></li>
              <li><a href="https://www.anniebculbertson.com" target="_blank" rel="noopener" tabindex="-1"><img class="mark-wide" src="/assets/logos/abc-styling.svg?v=20261010" width="1011" height="174" alt="" loading="lazy"></a></li>
              <li><a href="https://www.denisemmercedes.com" target="_blank" rel="noopener" tabindex="-1"><img class="mark-wide" src="/assets/logos/denise-mercedes.svg?v=20261116" width="1439" height="260" alt="" loading="lazy"></a></li>
              <li><a href="https://mariemccool.com" target="_blank" rel="noopener" tabindex="-1"><img class="mark-wide" src="/assets/logos/marie-mccool.svg?v=20261116" width="7656" height="792" alt="" loading="lazy"></a></li>
              <li><a href="https://www.aspen-music.com" target="_blank" rel="noopener" tabindex="-1"><img class="mark-wide" src="/assets/logos/aspen.webp?v=20261116" width="1400" height="228" alt="" loading="lazy"></a></li>
              <li><a href="https://ardencollective.co" target="_blank" rel="noopener" tabindex="-1"><img class="mark-stack" src="/assets/logos/arden-seal-small.svg" width="827" height="985" alt="" loading="lazy"></a></li>
              <li><a href="https://loftusconstruction.com" target="_blank" rel="noopener" tabindex="-1"><img class="mark-wide" src="/assets/logos/loftus.webp?v=20261010" width="1219" height="305" alt="" loading="lazy"></a></li>
              <li><a href="https://lewistondesignbuild.com" target="_blank" rel="noopener" tabindex="-1"><img class="mark-stack" src="/assets/logos/lewiston.webp?v=20261010" width="520" height="520" alt="" loading="lazy"></a></li>
              <li><a href="https://www.simosbarbering.com" target="_blank" rel="noopener" tabindex="-1"><img class="mark-wide" src="/assets/logos/simos.webp?v=20261010" width="1046" height="571" alt="" loading="lazy"></a></li>
              <li><a href="https://georgeinsurance.agency" target="_blank" rel="noopener" tabindex="-1"><img class="mark-wide" src="/assets/logos/george.webp?v=20261010" width="799" height="409" alt="" loading="lazy"></a></li>
              <li><a href="https://www.bluethreadz.com" target="_blank" rel="noopener" tabindex="-1"><img class="mark-wide" src="/assets/logos/bluethreadz.webp?v=20261010" width="1024" height="156" alt="" loading="lazy"></a></li>
              <li><a href="https://www.dorothysflower.shop" target="_blank" rel="noopener" tabindex="-1"><img class="mark-stack" src="/assets/logos/dorothy.webp" width="700" height="1337" alt="" loading="lazy"></a></li>
              </ul>
            </div>
          </div>
        </div>
      </div>
    </section>
'''

def home():
    annie = shot("annie-live-d", A_ANNIE, 1440, 900)
    loft = single("/assets/shots/loftus-prod-d-1440.webp", A_LOFT_D, 1440, 1000)
    mir = single("/assets/shots/miranda-email-card.webp", "Miranda Parker's What I wore letter, October 28 to 31, on a phone.", 1600, 1000)
    return f'''<main id="main">
    {OPENING}
    <section class="band" aria-label="Digital, Growth, and Partnerships">
      <div class="wrap">
        <a class="discipline bare" href="/services/websites"><h3>Digital</h3></a>
        <a class="discipline bare" href="/services/email"><h3>Growth</h3></a>
        <a class="discipline bare" href="/services/partnerships"><h3>Partnerships</h3></a>
      </div>
    </section>
    <section class="band" aria-labelledby="sel">
      <div class="wrap">
        <h2 id="sel">Selected work</h2>
        <div class="picks">
          <article class="pick">
            <a class="pick-shot" href="/work/abc-styling">{annie}</a>
            <h3>ABC Styling</h3>
            <p>Personal style, translated into a digital identity.</p>
            {link("/work/abc-styling", "Read the project")}
          </article>
          <article class="pick">
            <a class="pick-shot" href="/work/loftus">{loft}</a>
            <h3>Loftus Construction</h3>
            <p>Heavy civil work, on the live site.</p>
            {link("/work/loftus", "Read the project")}
          </article>
          <article class="pick">
            <a class="pick-shot" href="/work/miranda-parker">{mir}</a>
            <h3>Miranda Parker</h3>
            <p>A weekly email.</p>
            {link("/work/miranda-parker", "Read the project")}
          </article>
        </div>
        <p style="margin-top:28px">{link("/work", "All work")}</p>
      </div>
    </section>
    <section class="band" aria-labelledby="ongoing">
      <div class="wrap split">
        <div>
          <h2 id="ongoing">After the launch</h2>
          <h3>The portal</h3>
          <p>Send a request, attach a file, and see where it stands.</p>
          <h3>The thread</h3>
          <p>You write to me there. I reply in the same place.</p>
          <h3>The upkeep</h3>
          <p>Hosting, edits, and the site after launch.</p>
          {actions(("/services/ongoing", "Ongoing management", "text"), ("/clients", "Client login", "text"))}
        </div>
        <figure class="shot">
          {shot("portal-edits-d", "The client portal edits view: requests, status, and a message to MJL.", 1440, 900)}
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
          <h2 id="founder">Mitchell Lisa</h2>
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


def direction():
    loft = single("/assets/shots/loftus-prod-d-1440.webp", A_LOFT_D, 1440, 1000)
    marie = shot("marie-home-d", A_MAR_D, 1440, 1100)
    denise = shot("denise-home-d", A_DEN_D, 1440, 900)
    annie = shot("annie-live-d", A_ANNIE, 1440, 900)
    aspen = shot("aspen-home-d", A_ASP_D, 1440, 1100)
    letter = single("/assets/shots/miranda-email-card.webp", "Miranda Parker's What I wore letter, October 28 to 31, on a phone.", 1600, 1000)
    return f'''<main id="main" class="world">
    {OPENING}
    <section class="piece">
      <a class="bleed" href="/work/loftus">{loft}</a>
      <div class="wrap cap"><p>Loftus Construction</p><p>The live site.</p></div>
    </section>
    <section class="piece split">
      <a href="/work/marie-mccool">{marie}<span class="cap"><p>Marie McCool</p><p>The career, on the site.</p></span></a>
      <a href="/work/denise-mercedes">{denise}<span class="cap"><p>Denise Mercedes</p><p>Looks and a shop.</p></span></a>
    </section>
    <section class="piece">
      <a class="bleed" href="/work/miranda-parker">{letter}</a>
      <div class="wrap cap"><p>Miranda Parker</p><p>A weekly letter.</p></div>
    </section>
    <section class="piece">
      <a class="bleed" href="/work/abc-styling">{annie}</a>
      <div class="wrap cap"><p>ABC Styling</p><p>Personal style, on the site.</p></div>
    </section>
    <section class="piece">
      <a class="bleed" href="https://www.aspen-music.com" target="_blank" rel="noopener">{aspen}</a>
      <div class="wrap cap"><p>Aspen</p><p>The music, on the site.</p></div>
    </section>
    <section class="stories" aria-label="Stories">
      <div class="wrap">
        <article class="story">
          <a href="/work/loftus">{loft}</a>
          <div>
            <h2>Loftus Construction</h2>
            <p>The homepage leads with the job in the field. What you see is the site that is live.</p>
            {link("/work/loftus", "Read the project")}
          </div>
        </article>
        <article class="story">
          <a href="/work/miranda-parker">{letter}</a>
          <div>
            <h2>Miranda Parker</h2>
            <p>What I wore, October 28 to 31. The letter holds the look and a way to shop it.</p>
            {link("/work/miranda-parker", "Read the project")}
          </div>
        </article>
        <article class="story">
          <a href="/work/abc-styling">{annie}</a>
          <div>
            <h2>ABC Styling</h2>
            <p>The photographs lead. The wordmark sits with them, and the services are easy to find.</p>
            {link("/work/abc-styling", "Read the project")}
          </div>
        </article>
      </div>
    </section>
    <section class="journal" aria-labelledby="journal">
      <div class="wrap">
        <h2 id="journal">Journal</h2>
        <div class="slots">
          <article>
            <div class="slot"><span>Studio photograph</span></div>
            <h3>The Daybook</h3>
            <p>Notes from the studio, when there is something to say.</p>
          </article>
          <article>
            <div class="slot"><span>Studio photograph</span></div>
          </article>
        </div>
      </div>
    </section>
    <section class="close"><div class="wrap">
      <h2>Write to me.</h2>
      {link("/contact", "Start a conversation")}
    </div></section>
  </main>'''


def work():
    # Same names as the live site, flagships first. Dorothy's is an MJL venture.
    rows = [
        ("/work/abc-styling", "ABC Styling", "Personal style, translated into a digital identity.", "annie-live-d", A_ANNIE, False, False),
        ("/work/loftus", "Loftus Construction", "The live construction site.", None, A_LOFT_D, True, False),
        ("/work/miranda-parker", "Miranda Parker", "A weekly letter.", "letter", "Miranda Parker's What I wore letter, October 28 to 31, on a phone.", False, False),
        ("/work/marie-mccool", "Marie McCool", "Her name, her photos, a way to write.", "marie-home-d", A_MAR_D, False, False),
        ("/work/denise-mercedes", "Denise Mercedes", "Looks, a shop, and affiliate links.", "denise-home-d", A_DEN_D, False, False),
        ("/work/arden", "Arden Collective", "A site for a management practice.", "arden-home-d", A_ARD_D, False, False),
        ("https://lewistondesignbuild.com", "Lewiston Design &amp; Build", "Custom homes in Tennessee.", "lewiston-projects-d", A_LEW_D, False, True),
        ("https://georgeinsurance.agency", "George Gravenstine Agency", "An insurance agency in New Jersey.", "george-team-d", A_GEO_D, False, True),
        ("https://www.simosbarbering.com", "Simo&rsquo;s Barbering", "A barbershop in Pennsylvania.", "simos-top-d", A_SIM_D, False, True),
        ("https://www.bluethreadz.com", "BlueThreadz", "Custom embroidery and printing.", "bluethreadz-home-d", A_BLU_D, False, True),
        ("https://www.aspen-music.com", "Aspen", "Music, releases, and a way to write.", "aspen-home-d", A_ASP_D, False, True),
        ("https://www.dorothysflower.shop", "Dorothy&rsquo;s Flower Shop", "An MJL venture.", "dorothy-home-d", A_DOR_D, False, True),
    ]
    bits = []
    for href, name, text, base, alt, loft, ext in rows:
        if loft:
            img = single("/assets/shots/loftus-prod-d-1440.webp", alt, 1440, 1000)
        elif base == "letter":
            img = single("/assets/shots/miranda-email-card.webp", alt, 1600, 1000)
        else:
            img = shot(base, alt, 1440, 900)
        extra = ' target="_blank" rel="noopener"' if ext else ""
        klass = "work-card"
        bits.append(f'''<a class="{klass}" href="{href}"{extra}><span class="shot">{img}</span><span class="work-copy"><h3>{name}</h3><p>{text}</p></span></a>''')
    return f'''<main id="main">
    <header class="page-hero"><div class="wrap">
      <h1>Work</h1>
      <p class="lede">Sites I have designed and launched.</p>
    </div></header>
    <section class="band" style="border-top:0;padding-top:8px"><div class="wrap work-grid">{''.join(bits)}</div></section>
  </main>'''


def who():
    loft = single("/assets/shots/loftus-prod-d-1440.webp", A_LOFT_D, 1440, 1000)
    return f'''<main id="main">
    <header class="page-hero"><div class="wrap">
      <h1>Who we work with</h1>
      <p class="lede">Businesses, creators, athletes, musicians, and the people who manage them.</p>
    </div></header>
    <section class="band" style="border-top:0;padding-top:8px"><div class="wrap work-grid">
      <a class="work-card" href="/businesses"><span class="shot">{loft}</span><span class="work-copy"><h3>Businesses</h3><p>A site that looks like the work.</p></span></a>
      <a class="work-card" href="/creators"><span class="shot">{shot("annie-live-d", A_ANNIE, 1440, 900)}</span><span class="work-copy"><h3>Creators</h3><p>A site, a weekly email, or brand outreach.</p></span></a>
      <a class="work-card" href="/athletes"><span class="shot">{shot("marie-home-d", A_MAR_D, 1440, 1100)}</span><span class="work-copy"><h3>Athletes</h3><p>A site that holds the career.</p></span></a>
      <a class="work-card" href="/musicians"><span class="shot">{shot("aspen-home-d", A_ASP_D, 1440, 1100)}</span><span class="work-copy"><h3>Musicians</h3><p>A site that holds the music.</p></span></a>
      <a class="work-card" href="/agencies"><span class="shot">{shot("arden-home-d", A_ARD_D, 1440, 900)}</span><span class="work-copy"><h3>Agencies</h3><p>MJL works with the manager.</p></span></a>
    </div></section>
  </main>'''


def businesses():
    loft = single("/assets/shots/loftus-prod-d-1440.webp", A_LOFT_D, 1440, 1000)
    return f'''<main id="main">
    <header class="page-hero"><div class="wrap">
      <p class="crumbs"><a href="/who">Who we work with</a> / Businesses</p>
      <h1>A site that looks like the work.</h1>
      <p class="lede">Loftus Construction leads. The other industries are on the work page.</p>
      {actions(("/contact?audience=business&interest=website", "Start a conversation", "btn"), ("/contact?audience=business&interest=preview", "Ask for a website preview", "text"))}
    </div></header>
    <section class="band"><div class="wrap feature">
      <a class="hero-frame" href="/work/loftus">{loft}</a>
      <div>
        <h2>Loftus Construction</h2>
        <p>The homepage leads with the job in the field. The link goes to loftusconstruction.com, the production site.</p>
        {link("/work/loftus", "Read the project")}
      </div>
    </div></section>
  </main>'''


def creators():
    return f'''<main id="main">
    <header class="page-hero"><div class="wrap">
      <p class="crumbs"><a href="/who">Who we work with</a> / Creators</p>
      <h1>For creators.</h1>
      <p class="lede">A site, a weekly email, or brand outreach.</p>
    </div></header>
    <section class="band" style="border-top:0;padding-top:0"><div class="wrap trio">
      <section>
        <a class="pick-shot" href="/work/abc-styling">{shot("annie-live-d", A_ANNIE, 1440, 900)}</a>
        <h2>Your own digital home</h2>
        <p>Annie Culbertson, ABC Styling.</p>
        {link("/work/abc-styling", "ABC Styling")}
      </section>
      <section>
        <a class="pick-shot" href="/work/miranda-parker">{single("/assets/shots/miranda-email-card.webp", "Miranda Parker's What I wore letter, October 28 to 31, on a phone.", 1600, 1000)}</a>
        <h2>Your own audience</h2>
        <p>A weekly letter.</p>
        {link("/work/miranda-parker", "The newsletter")}
      </section>
      <section id="brand-partnerships">
        <h2>Your next commercial opportunity</h2>
        <p>MJL reaches out to brands and keeps the thread. If you already have a manager, MJL works with them.</p>
        {link("/services/partnerships", "Brand partnerships")}
      </section>
    </div></section>
  </main>'''


def athletes():
    return f'''<main id="main">
    <header class="page-hero"><div class="wrap">
      <p class="crumbs"><a href="/who">Who we work with</a> / Athletes</p>
      <h1>A site that holds the career.</h1>
      <p class="lede">Marie McCool. The site holds the career, the shop, and a place for brands to write.</p>
      {actions(("/work/marie-mccool", "See the project", "btn"), ("/contact?audience=athlete&interest=website", "Start a conversation", "text"))}
    </div></header>
    <section class="band" style="border-top:0;padding-top:8px"><div class="wrap">
      <figure class="hero-frame">{shot("marie-home-d", A_MAR_D, 1440, 1100)}</figure>
    </div></section>
  </main>'''


def musicians():
    return f'''<main id="main">
    <header class="page-hero"><div class="wrap">
      <p class="crumbs"><a href="/who">Who we work with</a> / Musicians</p>
      <h1>A site that holds the music.</h1>
      <p class="lede">Aspen, a Miami DJ. The site holds the music and a way to get in touch.</p>
      {actions(("https://www.aspen-music.com", "See the site", "ext"), ("/contact?audience=musician&interest=website", "Start a conversation", "text"))}
    </div></header>
    <section class="band" style="border-top:0;padding-top:8px"><div class="wrap feature">
      <figure class="hero-frame">{shot("aspen-home-d", A_ASP_D, 1440, 1100)}</figure>
      <div>
        <h2>Aspen</h2>
        <p>Releases, listening, and contact.</p>
        {link("/contact?audience=musician&interest=preview", "Ask for a website preview")}
      </div>
    </div></section>
  </main>'''


def agencies():
    return f'''<main id="main">
    <header class="page-hero"><div class="wrap">
      <p class="crumbs"><a href="/who">Who we work with</a> / Agencies</p>
      <h1>Alongside the manager.</h1>
      <p class="lede">MJL works with the manager on one person or a whole roster.</p>
      {actions(("/contact?audience=agency&interest=agency", "Talk about a roster", "btn"), ("/services/partnerships", "Partnerships", "text"))}
    </div></header>
    <section class="band tight"><div class="wrap feature">
      <a class="hero-frame" href="/work/arden">{shot("arden-home-d", A_ARD_D, 1440, 900)}</a>
      <div>
        <h2>Arden Collective</h2>
        <p>A client site for a management practice.</p>
        {link("/work/arden", "Read the project")}
      </div>
    </div></section>
  </main>'''


def services():
    loft = single("/assets/shots/loftus-prod-d-1440.webp", A_LOFT_D, 1440, 1000)
    look = single("/assets/shots/miranda-email-card.webp", "Miranda Parker's What I wore letter, October 28 to 31, on a phone.", 1600, 1000)
    return f'''<main id="main">
    <header class="page-hero"><div class="wrap">
      <h1>Services</h1>
      <p class="lede">Sites, email, and brand outreach.</p>
    </div></header>
    <section class="offer"><div class="wrap offer-row">
      <a class="offer-shot frame" href="/work/loftus">{loft}</a>
      <div>
        <h2>Digital</h2>
        <p>A site that shows the work and takes an inquiry.</p>
        <p>I design it, build it, and keep it editable after launch.</p>
        <ul>
          <li>Website</li>
          <li>Brand identity</li>
          <li>Ongoing management</li>
        </ul>
        {link("/services/websites", "Website development")}
      </div>
    </div></section>
    <section class="offer"><div class="wrap offer-row">
      <a class="offer-shot frame" href="/work/miranda-parker">{look}</a>
      <div>
        <h2>Growth</h2>
        <p>Mail from a list the client owns.</p>
        <p>The example is Miranda Parker&rsquo;s weekly letter.</p>
        <ul>
          <li>Email</li>
          <li>Newsletter</li>
          <li>Affiliate links</li>
        </ul>
        {link("/services/newsletters", "Managed newsletters")}
      </div>
    </div></section>
    <section class="offer"><div class="wrap offer-row">
      <a class="offer-shot frame" href="/work/abc-styling">{shot("annie-live-d", A_ANNIE, 1440, 900)}</a>
      <div>
        <h2>Partnerships</h2>
        <p>MJL reaches out to brands and keeps the thread.</p>
        <p>The site is where a brand can see the person and write.</p>
        <ul>
          <li>Outreach</li>
          <li>Introductions</li>
          <li>A shared thread</li>
        </ul>
        {link("/services/partnerships", "Brand partnerships")}
      </div>
    </div></section>
    <section class="band" id="packages" aria-labelledby="pkg">
      <div class="wrap">
        <h2 id="pkg">Packages</h2>
        <div class="packages">
          <article>
            <h3>Basic</h3>
            <p class="price">Price on request</p>
            <ul>
              <li>Website</li>
              <li>Launch</li>
            </ul>
            <a class="btn" href="/contact?interest=website">Inquire</a>
          </article>
          <article>
            <h3>Mid</h3>
            <p class="price">Price on request</p>
            <ul>
              <li>Website</li>
              <li>Ongoing management</li>
              <li>Email</li>
            </ul>
            <a class="btn" href="/contact?interest=email">Inquire</a>
          </article>
          <article>
            <h3>Full</h3>
            <p class="price">Price on request</p>
            <ul>
              <li>Website</li>
              <li>Ongoing management</li>
              <li>Email or newsletter</li>
              <li>Affiliate setup</li>
              <li>Brand partnership outreach</li>
            </ul>
            <a class="btn" href="/contact?interest=general">Inquire</a>
          </article>
        </div>
        <p class="pkg-more">{link("/contact?interest=general", "Custom inquiry")}</p>
      </div>
    </section>
  </main>'''


def service(kicker, h1, lede, audience, does, handles, process, example, primary, secondary=None, preview=False):
    del audience, does, process, handles
    prev = ""
    if preview:
        prev = f'<p>{link(preview, "Ask for a free website preview")}</p>'
    second = ""
    if secondary:
        second = f'<p style="margin-top:28px">{link(secondary[0], secondary[1])}</p>'
    return f'''<main id="main">
    <header class="page-hero"><div class="wrap">
      <p class="crumbs"><a href="/services">Services</a> / {kicker}</p>
      <h1>{h1}</h1>
      <p class="lede">{lede}</p>
      {actions((primary[0], primary[1], "btn"))}
    </div></header>
    <section class="band svc"><div class="wrap svc-col">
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
          <article class="card"><a class="shot" href="/work/abc-styling">{shot("annie-live-d", A_ANNIE, 1440, 900)}</a><h3>ABC Styling</h3></article>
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
        f'''<article class="card"><a class="shot" href="/work/miranda-parker">{single("/assets/shots/miranda-email-card.webp", "Miranda Parker's What I wore letter, October 28 to 31, on a phone.", 1600, 1000)}</a><h3>Miranda Parker</h3></article>''',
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
        f'<figure class="hero-frame">{single("/assets/shots/miranda-email-card.webp", "Miranda Parker's What I wore letter, October 28 to 31, on a phone.", 1600, 1000)}</figure>',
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
          <article class="card"><a class="shot" href="/work/miranda-parker">{single("/assets/shots/miranda-email-card.webp", "Miranda Parker's What I wore letter, October 28 to 31, on a phone.", 1600, 1000)}</a><h3>Miranda Parker</h3></article>
        </div>''',
        ("/contact?interest=affiliate", "Ask about affiliate setup"),
        ("/work/denise-mercedes", "Denise Mercedes"),
    )


def partnerships():
    return service(
        "Partnerships",
        "Brand partnership management",
        "MJL reaches out to brands and keeps the thread.",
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
        f'''<article class="card"><a class="shot" href="/work/abc-styling">{shot("annie-live-d", A_ANNIE, 1440, 900)}</a><h3>ABC Styling</h3></article>''',
        ("/contact?interest=partnerships", "Ask about partnerships"),
    )


def ongoing():
    return f'''<main id="main">
    <header class="page-hero"><div class="wrap">
      <p class="crumbs"><a href="/services">Services</a> / Digital</p>
      <h1>Ongoing website management</h1>
      <p class="lede">The site after launch. You send the change. I do it.</p>
      {actions(("/contact?interest=ongoing", "Ask about ongoing management", "btn"), ("/clients", "Client login", "text"))}
    </div></header>
    <section class="band"><div class="wrap split">
      <div>
        <h2>What you can do</h2>
        <h3>Send a request</h3>
        <p>A sentence is enough. Attach a file when the change needs one.</p>
        <h3>See the status</h3>
        <p>Received, in progress, or live.</p>
        <h3>Write in the thread</h3>
        <p>The reply stays with the request.</p>
        <h3>Hosting and edits</h3>
        <p>MJL keeps the site current, including a site that already exists.</p>
      </div>
      <figure class="shot">{shot("portal-edits-d", "The client portal: a list of requests, their status, and a message to MJL.", 1440, 900)}</figure>
    </div></section>
  </main>'''


def case(klass, crumb, kicker, h1, lede, live, fact_pairs, body, shots, related):
    rel = "".join(f'<p>{link(h, t)}</p>' for h, t in related)
    return f'''<main id="main">
    <article class="{klass}">
      <header class="page-hero"><div class="wrap">
        <p class="crumbs"><a href="/work">Work</a> / {crumb}</p>
        <h1>{h1}</h1>
        <p class="lede">{lede}</p>
        <p class="facts-line">{". ".join(v for k, v in fact_pairs if k != "Live")}.</p>
        {actions((live[0], live[1], "ext" if str(live[0]).startswith("http") else "btn"))}
      </div></header>
      <div class="wrap stack">
        {shots}
        <div>{rel}</div>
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
        f'<figure class="hero-frame">{shot("annie-live-d", A_ANNIE, 1440, 900)}</figure>',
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
        f'<figure class="hero-frame">{single("/assets/shots/loftus-prod-d-1440.webp", A_LOFT_D, 1440, 1000)}</figure>',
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
        f'<figure class="hero-frame">{single("/assets/shots/miranda-email-card.webp", "Miranda Parker's What I wore letter, October 28 to 31, on a phone.", 1600, 1000)}</figure>',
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
        f'<figure class="hero-frame">{shot("marie-home-d", A_MAR_D, 1440, 1100)}</figure>',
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
        f'<figure class="hero-frame">{shot("denise-home-d", A_DEN_D, 1440, 900)}</figure>',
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
        f'<figure class="hero-frame">{shot("arden-home-d", A_ARD_D, 1440, 900)}</figure>',
        [("/agencies", "Agencies and management"), ("/services/brand-identity", "Brand identity"), ("/services/websites", "Website development")],
    )


def about():
    return f'''<main id="main">
    <header class="page-hero"><div class="wrap">
      <h1>Independent by design.</h1>
      <p class="lede">You work with me, from the first conversation through the work after launch.</p>
    </div></header>
    <section class="band tight"><div class="wrap split">
      <figure class="portrait">
        <picture>
          <source type="image/avif" srcset="/assets/mitchell-560.avif?v=h2 560w, /assets/mitchell-840.avif?v=h2 840w, /assets/mitchell-1122.avif?v=h2 1122w" sizes="(min-width: 860px) 40vw, 100vw">
          <img src="/assets/mitchell-840.webp?v=h2" srcset="/assets/mitchell-560.webp?v=h2 560w, /assets/mitchell-840.webp?v=h2 840w, /assets/mitchell-1122.webp?v=h2 1122w" sizes="(min-width: 860px) 40vw, 100vw" alt="Mitchell Lisa in a black MJL Collective cap and a cream sweater" width="1122" height="1402" loading="lazy" decoding="async">
        </picture>
      </figure>
      <div class="measure">
        <p>MJL Collective was founded by Mitchell Lisa to help businesses and individuals build, manage, and grow a digital presence. The work spans design, technology, marketing, and commercial partnerships. Clients work directly with Mitchell, from the first conversation through launch and the work that follows.</p>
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
      <h1>Clients.</h1>
      <p class="lede">Dorothy&rsquo;s Flower Shop is an MJL venture. Partnership work is a service.</p>
      {link("/services/partnerships", "Brand partnerships")}
    </div></header>
    <section class="band" style="border-top:0"><div class="wrap stack">{''.join(html)}</div></section>
  </main>'''


def missing():
    return '''<main id="main">
    <section class="miss"><div class="wrap">
      <h1>That page is not here.</h1>
      <p class="lede">The address may have changed. The work, the services, and a way to write are still up.</p>
      <div class="actions"><a class="btn" href="/">Home</a><a class="text-link" href="/work">Work</a><a class="text-link" href="/contact">Contact</a></div>
    </div></section>
  </main>'''


PAGES = [
    ("/", "MJL Collective | Websites and brands, built to last", "I design websites and shape brands for businesses, then keep it all running after launch.", home, True),
    ("/work", "Work | MJL Collective", "Flagship projects and the archive. ABC Styling, Loftus Construction, Miranda Parker, Marie McCool, Denise Mercedes, and Arden Collective.", work, False),
    ("/who", "Who we work with | MJL Collective", "Businesses, creators, athletes, musicians, and the agencies and managers who work with them.", who, False),
    ("/businesses", "Businesses | MJL Collective", "Websites and ongoing care for businesses. Loftus Construction leads. Industries are not treated as one category.", businesses, False),
    ("/creators", "Creators | MJL Collective", "Three paths for creators: a digital home, an owned audience, and commercial partnerships on commission.", creators, False),
    ("/athletes", "Athletes | MJL Collective", "A site for an athletic career. Marie McCool is the example.", athletes, False),
    ("/musicians", "Musicians | MJL Collective", "A site for the music. Aspen is the project.", musicians, False),
    ("/agencies", "Agencies and management | MJL Collective", "MJL works with the manager on one person or a whole roster.", agencies, False),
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
    ("/work/marie-mccool", "Marie McCool | MJL Collective", "An athlete site in Marie McCool's name.", marie, False),
    ("/work/denise-mercedes", "Denise Mercedes | MJL Collective", "Creator commerce and affiliate presentation for Denise Mercedes. Newsletter work is not claimed.", denise, False),
    ("/work/arden", "Arden Collective | MJL Collective", "A client site for a boutique talent management practice.", arden, False),
]
