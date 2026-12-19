"""Render the public MJL site. The private study uses directory URLs and email drafts."""
from pathlib import Path
from html import escape as esc
import re
import json

EMAIL='mitchell@mjlcollective.com'
ORIGIN='https://www.mjlcollective.com'
VERSION='20261219edition1'
PEOPLE={
 'creators': ('Creators','A creator in a black dress walking along a city street','Your work, on your own domain.','Bring Instagram, LTK, ShopMy and Substack together on a site that stays current as you publish. We can also manage your newsletter and pitch brands on your behalf.',['digital','email','partnerships']),
 'athletes': ('Athletes','A lacrosse player holding her stick on the field','On the field and beyond.','Put your career, highlights and coaching in one place. Give sponsors a way to see your work and get in touch.',['digital','brand','partnerships']),
 'musicians': ('Musicians','A DJ at the decks beneath stage lights','From first listen to booking.','Give listeners a place to hear new releases and find your next show. Make it easy for venues and booking teams to reach you.',['digital','email','brand']),
 'businesses': ('Businesses','A speaker at a lectern','A clear path from interest to inquiry.','Show people what you do, help them book or buy, and connect the tools your team uses behind the scenes.',['digital','brand','email','intelligence','analytics','partnerships'])
}
# Each project keeps its published client, URL, disciplines and status.
NOTES={
 'annie':('creators','Website & lookbook','Annie Culbertson is the stylist behind ABC Styling. We built a site where visitors can browse her looks and choose a styling service.'),
 'denise':('creators','Website & email','We brought Denise’s outfits, shopping links and weekly emails together. A reader can go straight from a look to the pieces in it.'),
 'miranda':('creators','Weekly newsletter','Each week, we plan and produce Miranda’s shoppable newsletter. Readers can see what she wore and shop each look from their inbox.'),
 'ashley':('creators','Brand partnerships','We source and manage brand partnerships for Ashley of Sweet Southern Prep, from the first conversation through the campaign.'),
 'jenn':('businesses','Brand identity & packaging','Our work for Dr. Jenn Simmons covered her brand identity and product packaging.'),
 'perfeqtion':('businesses','Brand identity & packaging','We refreshed the PerfeQTion Imaging identity and designed the packaging for the Terrain Test.'),
 'loftus':('businesses','Website concept','A website concept for a heavy civil contractor. The design puts individual projects and the people who build them first.'),
 'marie':('athletes','Website','Marie’s site brings her lacrosse career, coaching and brand partnerships together. Visitors can explore her work on and off the field.'),
 'aspen':('musicians','Website','A home for Miami DJ and producer Aspen. Listeners can find the music and upcoming shows, and promoters can get in touch about bookings.'),
 'arden':('businesses','Website','A website for a boutique talent agency representing digital creators. It introduces the agency and gives prospective partners a direct way to reach the team.'),
 'lewiston':('businesses','Project portfolio','An online portfolio for Lewiston Design & Build. Visitors can browse the firm’s custom homes one project at a time.'),
 'simos':('businesses','Website & booking','A service menu and appointment booking in one place. Clients can choose a service and reserve a time with Simo’s.'),
 'george':('businesses','Website','A website for the George Gravenstine Agency, with a direct path to inquire about auto, home and business insurance.'),
 'blue':('businesses','Online catalog','A catalog for custom apparel. Customers can browse what BlueThreadz makes and explore embroidery and printing options.'),
 'dorothy':('businesses','Website','Photography leads the site for Dorothy’s Flower Shop, letting the flowers set the tone.'),
}
EXAMPLES={
 'intelligence':('A new inquiry comes in.','A form can create a client record, assign a follow-up and notify the right person. Your team enters the details once.'),
 'analytics':('Which email led to a booking?','Connect each campaign to the visits, inquiries and sales that follow. Use the results to decide what to send next.'),
}
def anchor(href, text, cls='under', extra=''):
    return f'<a class="{cls}" href="{esc(href)}" {extra}>{text}</a>'

def img(file, alt, first=False, cls=''):
    return f'<img class="{cls}" src="/assets/{esc(file)}" alt="{esc(alt)}" decoding="async" '+('loading="eager" fetchpriority="high"' if first else 'loading="lazy"')+'>'

def sign():
    return '<a class="logo" href="/" aria-label="MJL Collective home"><img src="/assets/lockup-ink.svg" width="634" height="164" alt="MJL Collective"></a>'

def header(path):
    links=[]
    for slug,title in [('work','Work'),('capabilities','Services'),('about','About'),('contact','Contact')]:
        here='aria-current="page"' if path=='/'+slug else ('aria-current="true"' if path.startswith('/'+slug+'/') else '')
        links.append(anchor('/'+slug,title,'navlink',here))
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="mast"><div class="shell mast-in">
    <button id="open" class="phone" aria-expanded="false" aria-controls="menu">Menu</button>
    <nav aria-label="Portfolio">{links[0]}{links[1]}</nav>{sign()}
    <nav aria-label="Studio">{links[2]}{links[3]}</nav><div class="phone">{links[3]}</div>
</div></header>
<dialog id="menu" aria-label="Navigation"><div class="shell">
    <div class="menu-head"><button id="close">Close</button>{sign()}</div>
    <nav aria-label="Menu">{''.join(links)}</nav>
    <div class="menu-end">{anchor('/clients','Client login')}{anchor('mailto:'+EMAIL,'Email Mitchell')}</div>
</div></dialog>'''

def footer(path):
    legal=''.join(anchor('/'+p,n,'') for p,n in [('privacy','Privacy'),('terms','Terms'),('cookies','Cookies'),('accessibility','Accessibility'),('sms-alerts','Text alerts')])
    nav=''.join(anchor('/'+p,n,'') for p,n in [('work','Work'),('capabilities','Services'),('about','About'),('contact','Contact'),('clients','Client login')])
    people=''.join(anchor('/'+k,v[0],'') for k,v in PEOPLE.items())
    return f'''<footer class="shell foot"><div class="directory">
    <div><a href="/" aria-label="MJL Collective home">{img("monogram.svg","MJL")}</a>
    <a class="direct" href="mailto:{EMAIL}">{EMAIL}</a></div>
    <nav aria-label="Studio directory">{nav}</nav><nav aria-label="Who we work with">{people}</nav>
    <div class="foot-contact">{anchor('/contact','Start a project','booklink') if path!='/contact' else anchor('/work','Browse work','booklink')}</div>
    </div><div class="fine"><span>© MJL Collective LLC</span><nav aria-label="Policies">{legal}</nav></div></footer>'''

def page(path,title,desc,body):
    display=title+' | MJL Collective' if title else 'MJL Collective'
    info=esc(desc)
    full=ORIGIN+path
    head=f'''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(display)}</title>
<meta name="description" content="{info}"><link rel="canonical" href="{full}">
<meta name="theme-color" content="#ffffff">
<meta property="og:title" content="{esc(display)}"><meta property="og:description" content="{info}">
<meta property="og:image" content="{ORIGIN}/assets/og.png"><meta property="og:url" content="{full}">
<meta property="og:type" content="website"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/svg+xml" href="/assets/favicon.svg"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/Baskervville-Regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/Baskervville-Italic.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/edition.css?v={VERSION}">
<script src="/assets/edition.js?v={VERSION}" defer></script>'''
    if STUDY or path=='/404': head+='<meta name="robots" content="noindex,nofollow">'
    if not STUDY: head+='<script defer src="/_vercel/insights/script.js"></script>'
    if path=='/':
        head+='<script type="application/ld+json">'+json.dumps({'@context':'https://schema.org','@type':'ProfessionalService','name':'MJL Collective','url':ORIGIN,'email':EMAIL,'founder':{'@type':'Person','name':'Mitchell Lisa'},'logo':ORIGIN+'/assets/lockup-ink.svg','description':desc})+'</script>'
    html=f'''{head}</head><body class="{'home' if path=='/' else 'inside'}">
{header(path)}
<main id="main">{body}</main>
{footer(path)}
</body></html>'''
    if STUDY:
        html=html.replace('href="/clients"','href="'+ORIGIN+'/clients"')
        html=re.sub(r'href="(/(?!assets/|compliance/)[-a-z0-9/]+)(?=[?#"])',r'href="\1/',html)
    write(path,html)

def write(path,html):
    base=ROOT/path.lstrip('/')
    f=ROOT/'index.html' if path=='/' else (base/'index.html' if STUDY and path!='/404' else base.with_suffix('.html'))
    f.parent.mkdir(parents=True,exist_ok=True)
    f.write_text(html+'\n',encoding='utf-8')

def section(title,more=None,text=''):
    return f'<div class="section-head"><h2>{title}</h2>{anchor(more,text) if more else ""}</div>'

def photo(p,first=False):
    return img('hero/home-'+p+'-1600.webp',PEOPLE[p][1],first,p)

def work_tile(k,first=False):
    p=PROJECTS[k]
    a,label,_=NOTES[k]
    slug=p['slug']
    cover,alt=COVERS[k]
    mark=' id="weekly"' if k=='miranda' else ''
    return f'''<article class="entry {k}" data-category="{a}"{mark}>
    <a href="/work/{slug}"><span class="art">{img("shots/"+cover,alt,first)}</span>
    <span class="entryinfo"><span class="client">{esc(NAMES[k])}</span><span class="medium">{esc(label)}</span></span></a></article>'''

def grid(keys,eager=False):
    return '<div class="spreads">'+''.join(work_tile(k,eager and i<2) for i,k in enumerate(keys))+'</div>'

def service_list(keys=None,ids=False):
    lines=[]
    for key in (keys or CAPS):
        c=CAPS[key]
        jumps=''.join(f'<span class="jump" id="{x}"></span>' for x in c['also']+[key]) if ids else ''
        lines.append(f'''<li>{jumps}<a href="/capabilities/{key}">
          <span>{esc(c["title"].replace(" and "," & "))}</span><small>{esc(c['intro'])}</small>
          <span class="plus" aria-hidden="true"></span></a></li>''')
    return '<ul class="services">'+''.join(lines)+'</ul>'

def hero():
    items=''.join(f'<a class="audience-link{" active" if i==0 else ""}" data-who="{p}" href="/{p}">{v[0]}</a>' for i,(p,v) in enumerate(PEOPLE.items()))
    art=''.join(f'<a href="/{p}" aria-label="For {p}" data-image="{p}" class="leaf" data-place="{i}" tabindex="-1" aria-hidden="{str(i!=0).lower()}">{photo(p,i==0)}</a>' for i,p in enumerate(PEOPLE))
    return f'''<section class="opening" id="hello">
    <div class="light" aria-hidden="true"></div>
    <div class="cover shell">
      <div class="subjects">
        <h1>Websites, branding and partnerships for<span class="sr"> creators, athletes, musicians and businesses</span></h1>
        <nav aria-label="Who we work with">{items}</nav>
        {anchor('/capabilities','All services')}
      </div>
      <div class="album"><div class="stack">{art}</div></div>
    </div></section>'''

def home():
    body=hero()+f'''
    <section class="shell block" id="work"><span id="clients-h"></span>{section('Selected work','/work','All projects')}
    {grid(['annie','denise','miranda','ashley'])}</section>
    <section class="shell block split" id="services"><div><h2 id="cap-h">Services</h2>{anchor('/about','About MJL')}</div>
    {service_list(ids=True)}</section>
    <section class="shell colophon" id="how"><h2 id="portal-h">Working with MJL</h2><p>From the first sketch to the weekly email, you work directly with Mitchell Lisa.</p>
    <div class="actions">{anchor('/contact','Start a project')}{anchor('/clients','Client login')}</div></section>'''
    page('/','', 'Websites, branding, email and partnerships for creators, athletes, musicians and businesses. A studio run by Mitchell Lisa.',body)

def work():
    filters=''.join(f'<button type="button" data-filter="{k}" aria-pressed="{str(k=="all").lower()}">{v}</button>' for k,v in [('all','All')]+[(k,v[0]) for k,v in PEOPLE.items()])
    body=f'''<div class="shell archive" id="portfolio">
    <div class="title-row"><h1 id="work-h">Work</h1><div role="group" aria-label="Layout" class="views"><button data-layout="gallery" aria-pressed="true">Gallery</button><button data-layout="list" aria-pressed="false">List</button></div></div>
    <div class="choices" role="group" aria-label="Filter projects">{filters}</div><p class="sr" id="count" role="status"></p>
    {grid(PROJECTS,True)}</div>{preview_form()}'''
    page('/work','Work','Explore the studio’s websites, campaigns, partnerships, brand identities and packaging.',body)

def services():
    body=f'''<div class="shell core overview"><h1 id="cap-h">Services</h1>{service_list(ids=True)}</div>
    <section class="shell colophon"><h2 id="ongoing">Where to begin</h2><p>Tell us what you’re working on. We’ll outline the work and the cost before you commit.</p>{anchor('/contact','Get in touch')}</section>'''
    page('/capabilities','Services','Explore websites, branding, email, partnerships, automation and analytics at MJL Collective.',body)

def one_service(k,c):
    title=c['title'].replace(' and ',' & ')
    scopes=''.join(f'<li>{esc(x)}</li>' for x in c['scope'])
    examples=[key for key,p in PROJECTS.items() if p['slug'] in c['seen']]
    body=f'''<div class="shell core service-detail">
      {anchor('/capabilities','All services','back')}
      <div class="brief"><div><h1>{esc(title)}</h1><p>{esc(c['description'])}</p>{anchor('/contact?service='+k,'Inquire about this service','ink')}</div>
      <ul class="scope">{scopes}</ul></div></div>'''
    if examples:
        body+=f'<section class="shell block">{section("Related work","/work","All work")}{grid(examples)}</section>'
    else:
        headline,example=EXAMPLES[k]
        body+=f'<section class="shell colophon example"><h2>For example</h2><p>{headline}</p><div>{example}</div></section>'
    others=list(CAPS)
    i=others.index(k)
    body+=f'<section class="shell block split"><h2>More services</h2>{service_list((others[i+1:]+others[:i])[:2])}</section>'
    page('/capabilities/'+k,c['title'],c['description'],body)

def contact_form(division=None,preview=False):
    if preview:
        options=''.join(f'<option value="{k}">{v[0]}</option>' for k,v in PEOPLE.items())
        ask=f'<input type="hidden" name="division" value="{division}">' if division else f'<label>Who is it for?<select name="division"><option value="work">Not sure yet</option>{options}</select></label>'
        fields=f'''<input type="hidden" name="kind" value="preview">{ask}
          <label class="{'wide' if division else ''}">Website or social handle<input name="handle" required maxlength="200" autocapitalize="off" spellcheck="false"></label>'''
        label='Request a preview'
    else:
        options=''.join(f'<option value="{k}">{esc(c["title"])}</option>' for k,c in CAPS.items())
        fields=f'''<label>Business <em>(optional)</em><input name="business" autocomplete="organization" maxlength="200"></label>
          <label>Phone <em>(optional)</em><input type="tel" name="phone" maxlength="60" autocomplete="tel"></label>
          <label class="wide">Service<select name="service"><option value="">Not sure yet</option>{options}</select></label>
          <label class="wide">What do you need help with?<textarea name="message" required rows="4" maxlength="3800"></textarea></label>'''
        label='Send inquiry'
    if STUDY: label='Review email'
    return f'''<form id="cf" class="inquiry" data-mode="{'draft' if STUDY else 'send'}" method="post" action="{'mailto:'+EMAIL if STUDY else '/api/contact'}">
      <input name="company" type="text" autocomplete="off" tabindex="-1" class="trap" aria-hidden="true">
      <div class="inputs">
        <label>Name<input name="name" autocomplete="name" required maxlength="200"></label>
        <label>Email<input type="email" name="email" autocomplete="email" required maxlength="200"></label>
        {fields}
        <div class="wide actions"><button class="ink" type="submit">{label}</button></div>
      </div>
      <div role="status" class="status" tabindex="-1" hidden></div>
      <div class="draft" hidden>
        <h3>Ready to send</h3><p>Open the draft in your email app to send it to Mitchell.</p>
        <textarea aria-label="Your message" rows="7" readonly></textarea>
        <div class="actions"><a class="ink compose" href="mailto:{EMAIL}">Open email app</a><button class="under" type="button" data-edit>Edit details</button></div>
        <p class="address">{anchor("mailto:"+EMAIL,EMAIL)}</p>
      </div>
    </form>'''

def preview_form(division=None):
    return f'''<section id="preview" class="shell block split request"><div><h2 id="preview-h">See a site first</h2>
      <p>Send your website or social handle. We’ll put together a free preview within a day.</p></div>
      {contact_form(division,True)}</section>'''

def project(k,p):
    who,label,description=NOTES[k]
    marks={'annie':'annie-live-d-1800.webp','jenn':'jenn-portrait-d-1800.webp'}
    still=marks.get(k,COVERS[k][0])
    alt={'annie':'ABC Styling homepage','jenn':'Portrait of Dr. Jenn Simmons'}.get(k,COVERS[k][1])
    def shot(file,alt,first=False,cls=''):
        image=img('shots/'+file,alt,first)
        return f'<a class="shot {cls}" href="/assets/shots/{file}" data-zoom aria-label="Enlarge {esc(alt)}">{image}</a>'
    links=''.join(anchor('/capabilities/'+a,esc(CAPS[a]['title'])) for a in p['disciplines'])
    names={'loftus':'View concept','jenn':'PerfeQTion Imaging','miranda':'Instagram'}
    extras=''
    if k=='annie':
        extras=f'''<div class="additional">{shot("annie-work-d-1800.webp","ABC Styling lookbook")}{shot("annie-home-p-720.webp","ABC Styling on mobile",cls='mobile-shot')}</div>'''
    if k in ['denise','miranda']:
        phone={'denise':('denise-home-p-720.webp','Denise Mercedes on mobile'),'miranda':('miranda-email-p-720.webp','The newsletter on mobile')}[k]
        extras+=f'<div class="spot">{shot(*phone,cls="mobile-shot")}</div>'
    if k=='perfeqtion':
        extras=shot(p['still2'],p['still2_alt'],cls='packaging')
    keys=list(PROJECTS)
    nxt=keys[(keys.index(k)+1)%len(keys)]
    mainshot=shot(still,alt,True)
    if k in ['miranda','denise']:
        mainshot='<div class="additional main-pair">'+mainshot+extras+'</div>'
        extras=''
    body=f'''<div class="shell core story {k}">
     {anchor('/work','All work','back')}
     <div class="story-heading"><div><h1>{esc(NAMES[k])}</h1><div class="tags">{links}</div></div>
     <div><p>{esc(description)}</p>{anchor(p['url'],names.get(k,'Visit website'),'under','target="_blank" rel="noopener noreferrer"')}</div></div>
     <div class="folio">{mainshot}{extras}</div>
     <div class="turn"><div>{anchor("/contact?service="+p["disciplines"][0],"Start a similar project")}</div><div class="upnext"><span>Next project</span>{anchor('/work/'+PROJECTS[nxt]['slug'],esc(NAMES[nxt]),'next')}</div></div>
    </div>
    <dialog class="viewer" aria-label="Project image"><button type="button" class="under" data-dismiss>Close</button><div class="magnified"></div></dialog>'''
    page('/work/'+p['slug'],NAMES[k],description,body)

def audience(k,data):
    title,alt,headline,lede,services=data
    selected=[key for key,t in NOTES.items() if t[0]==k]
    sidebar='' if k=='creators' else '<p class="portal" id="portal-h">Already a client? '+anchor('/clients','Request an edit')+'</p>'
    story=f'''<section class="shell audience-intro"><div class="portrait">{photo(k,True)}</div>
     <div class="pitch"><h1>For <i>{k}</i></h1><h2>{esc(headline)}</h2><p>{esc(lede)}</p>
     <div class="actions">{anchor('#preview','Request a free preview','ink')}{anchor('/contact?service=digital','Start a project')}</div></div></section>
     <section class="shell block">{section('Selected work','/work','All projects')}{grid(selected)}</section>
     <section class="shell block split"><div><h2 id="cap-h">Services</h2>{anchor('/capabilities','All services')}{sidebar}</div>{service_list(services)}</section>'''
    if k=='creators':
        faq=[('Can I keep my domain?','Yes. We can move your current site or build the new one on your existing domain.'),
             ('Who keeps the site current?','Your feeds sync automatically. For other updates, send a request through your client portal.'),
             ('How do brand partnerships work?','We pitch brands, manage relationships and secure paid campaigns on commission.')]
        story+='<section class="shell block split"><h2>Questions</h2><div class="answers">'+''.join(f'<details><summary>{q}<span aria-hidden="true" class="plus"></span></summary><p>{a}</p></details>' for q,a in faq)+'</div></section>'
        story=story.replace('<h2>Questions</h2>','<h2 id="brand-partnerships">Questions</h2>')
    page('/'+k,title,lede,story+preview_form(k))

def about():
    body=f'''<section class="shell audience-intro about">
     <div class="portrait">{img('mitchell-1122.webp','Mitchell Lisa in an MJL cap',True)}</div>
     <div class="pitch"><h1>Mitchell <i>Lisa</i></h1>
     <h2>Founder, MJL Collective</h2>
     <p>I work with creators, athletes, musicians and business owners. Some come to me for a website. Others need someone to run their email, find brand partners or build the tools they use every day.</p>
     <p>You work with me from the first conversation through launch and ongoing updates.</p>
     <div class="actions">{anchor('/contact','Get in touch','ink')}{anchor('/work','Explore work')}</div></div>
    </section>
    <section class="shell block split support"><div><h2>After launch</h2>
    <p>Send an edit through the client portal. Follow the request and read replies in the same thread.</p>{anchor('/clients','Client login')}</div>
    <a href="/clients">{img('shots/portal-thread-d-1800.webp','The edits thread in the MJL client portal')}</a></section>'''
    page('/about','Mitchell Lisa','Meet Mitchell Lisa, founder of MJL Collective.',body)

def contact():
    body=f'''<section class="shell core contact" id="cost"><div><h1>Get in <i>touch</i></h1>
      <p>Tell us what you have in mind. We’ll outline the work and the cost before you commit.</p>
      {anchor("mailto:"+EMAIL,EMAIL)}
      <div class="existing">Already a client? {anchor("/clients","Client login")}</div>
     </div>{contact_form()}</section>'''
    page('/contact','Contact','Contact Mitchell Lisa about a new project or ongoing work.',body)

def build(root,catalog,policies,study=False):
    global STUDY,ROOT,PROJECTS,CAPS,COVERS,NAMES
    ROOT,STUDY=Path(root),study
    CAPS={c['id']:c for c in catalog['services']}
    published={p['slug']:p for p in catalog['projects'] if p['status']=='published'}
    PROJECTS={key:published[slug] for key,slug,*_ in catalog['covers'] if slug in published}
    COVERS={k:(file,alt) for k,_,_,_,file,alt,*_ in catalog['covers']}
    NAMES={k:name for k,slug,name,*_ in catalog['covers']}
    assert set(PROJECTS)==set(NOTES), 'Update the project notes and audience categories.'
    home()
    work()
    services()
    for k,p in PROJECTS.items():project(k,p)
    for k,c in CAPS.items():one_service(k,c)
    for k,d in PEOPLE.items():audience(k,d)
    about()
    contact()
    for p in sorted(Path(policies).glob('*.html')):
        body=p.read_text()
        title=re.search('<h1>(.*?)</h1>',body).group(1)
        page('/'+p.stem,title,title+' for MJL Collective.',f'<div class="shell legal">{body}</div>')
    page('/404','Page not found','Page not found.',f'<section class="shell core missing"><h1>Page not found</h1><div class="actions">{anchor("/","Home")}{anchor("/work","Work")}{anchor("/contact","Contact")}</div></section>')
    for old,new in {'services':'capabilities','partners':'work','privacy-policy':'privacy','terms-of-service':'terms','terms-of-use':'terms'}.items():
        url='/'+new+('/' if STUDY else '')
        write('/'+old,f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>MJL Collective</title><meta http-equiv="refresh" content="0; url={url}"></head><body><a href="{url}">Continue</a></body></html>')
    if not STUDY:
        paths=['/','/work','/capabilities','/about','/contact',*['/'+k for k in PEOPLE],*['/work/'+p['slug'] for p in PROJECTS.values()],*['/capabilities/'+k for k in CAPS],*['/'+p.stem for p in Path(policies).glob('*.html')]]
        (ROOT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{ORIGIN}{p}</loc></url>\n' for p in sorted(paths))+'</urlset>\n')
