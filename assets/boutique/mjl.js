import {services,entries,getEntry,email} from './data.js';
const $=(s,base=document)=>base.querySelector(s);
const $$=(s,base=document)=>Array.from(base.querySelectorAll(s));
const els={
  stage:$('#stage'), shot:$('#home-shot'), panel:$('#service'), page:$('#service-page'),
  rail:$('#services'), close:$('#reset'), announce:$('#announce'),
  gallery:$('#window'), index:$('#index'), work:$('#work'), modal:$('#sheet')
};
const reduce=matchMedia('(prefers-reduced-motion: reduce)');
const details={
  web:{slug:'web-design',example:'annie',src:'/assets/boutique/doorway.webp',style:'cover',alt:'Annie Culbertson in front of a carved wooden door',copy:'Websites, online stores and booking platforms. We design, build and maintain them.'},
  brand:{slug:'branding',example:'terrain',src:'/assets/boutique/terrain.webp',alt:'Packaging for the Terrain Test',copy:'Brand strategy, art direction, visual identity, packaging and brand guidelines.'},
  email:{slug:'email-marketing',example:'miranda',style:'letter',src:'/assets/shots/miranda-email-p-720.webp',alt:'A shoppable email for Miranda Parker',copy:'Newsletters, shoppable emails and automated campaigns, from list building to the final send.'},
  partners:{slug:'partnerships',example:'ashley',style:'frame',src:'/assets/shots/ashley-home-d-1800.webp',alt:'Sweet Southern Prep, a partnership client',copy:'We find sponsors and manage brand partnerships and affiliate programs for creators.'},
  ai:{slug:'ai-automation',style:'frame',src:'/assets/shots/portal-thread-d-1800.webp',alt:'Site edits and replies in the MJL client portal',copy:'We connect your tools and build software to automate tasks like routing requests and approvals.'},
  analytics:{slug:'analytics',copy:'We track traffic, sales and campaign performance to see where people leave and what to improve.'}
};
const catalogue=services.map(s=>({...s,...details[s.id]}));
const byId=id=>catalogue.find(s=>s.id===id);
const bySlug=slug=>catalogue.find(s=>s.slug===slug);
const projectShot=p=>'/assets/shots/'+p.shot+'-d-1800.webp';
function poster(p){
  if(p.id==='annie')return '/assets/boutique/doorway.webp';
  if(p.id==='marie')return '/assets/hero/home-athletes-1600.webp';
  return p.photo?'/assets/boutique/'+p.photo:projectShot(p);
}
const isPortrait=p=>['annie','marie','denise','jenn','aspen'].includes(p.id);
const mark='<span class="mjl" role="img" aria-label="MJL"></span>';
const external=(url,title,cls='text-link')=>'<a class="'+cls+'" href="'+url+'" rel="noopener" target="_blank">'+title+'</a>';
const portal='/clients';
const showFor=id=>entries.filter(p=>p.tags.includes(id));
let current=null;
function report(){
  return `<figure class="report"><figcaption>Sample traffic report</figcaption>
    <table><thead><tr><th scope="col">Month</th><th scope="col">Visitors</th><th scope="col">Page views</th></tr></thead>
    <tbody><tr><th scope="row">October</th><td>100</td><td>160</td></tr>
    <tr><th scope="row">November</th><td>240</td><td>380</td></tr>
    <tr><th scope="row">December to date</th><td>80</td><td>120</td></tr></tbody></table>
    <small>Illustrative figures</small></figure>`;
}
function servicePage(s){
  const media=s.id==='analytics'?report():'<img alt="'+s.alt+'" src="'+s.src+'" class="'+(s.style==='letter'?'letter':'')+'">';
  const example=s.example?getEntry(s.example):null;
  const picture=example?`<button class="scene ${s.style||''}" data-piece="${s.example}" aria-label="View ${example.name}" aria-haspopup="dialog">${media}</button>`:
    `<div class="scene ${s.style||''}">${media}</div>`;
  let extra='';
  if(example)extra=`<button class="text-link" data-piece="${example.id}" aria-haspopup="dialog">View ${example.name}</button>`;
  if(s.id==='ai')extra='<button class="text-link" data-piece="portal" aria-haspopup="dialog">View client portal</button>';
  return picture+`<div class="service-body"><h2>${s.name}</h2><p>${s.copy}</p><div class="actions">${extra}<button class="text-link" data-pop="contact" aria-haspopup="dialog">Inquire</button></div></div>`;
}
function setService(s,interactive=false){
  current=s||null;
  els.panel.hidden=!current;els.shot.hidden=!!current;
  els.stage.classList.toggle('open',!!current);
  els.panel.dataset.id=current?.id||'';
  $$('[data-service]',els.rail).forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.service===current?.id)));
  if(current){
    els.page.innerHTML=servicePage(s);
    els.announce.textContent=s.name+'. '+s.copy;
    els.page.getAnimations().forEach(anim=>{anim.cancel();anim.play()});
  }else{
    els.page.replaceChildren();
    els.announce.textContent='Studio overview';
    els.shot.classList.remove('over');
  }
  if(interactive){
    const url=current?'#'+s.slug:location.pathname;
    history.pushState({},'',url);
    if(els.stage.getBoundingClientRect().top<0||scrollY>0)window.scrollTo({top:0,behavior:reduce.matches?'instant':'smooth'});
  }
}
els.rail.addEventListener('click',e=>{
  const btn=e.target.closest('button[data-service]');
  if(!btn)return;
  setService(btn.dataset.service===current?.id?null:byId(btn.dataset.service),true);
});
function reset(){
  const id=current?.id;
  if(!id)return;
  setService(null,true);
  $('[data-service="'+id+'"]').focus({preventScroll:true});
}
els.close.onclick=reset;
document.addEventListener('keydown',e=>{
  if(e.key==='Escape'&&!els.modal.open&&current&&els.stage.getBoundingClientRect().bottom>0)reset();
});
const cursor=$('.hint');
els.shot.addEventListener('pointermove',e=>{
  if(e.pointerType!=='mouse'||reduce.matches)return;
  const rect=els.shot.getBoundingClientRect();
  const clamp=(v,mx)=>Math.max(14,Math.min(v,mx));
  const x=clamp(e.clientX-rect.left-cursor.offsetWidth/2,rect.width-cursor.offsetWidth-14);
  const y=clamp(e.clientY-rect.top-cursor.offsetHeight/2,rect.height-cursor.offsetHeight-14);
  cursor.style.transform='translate3d('+x+'px,'+y+'px,0)';
  els.shot.classList.add('over');
});
els.shot.onpointerleave=()=>els.shot.classList.remove('over');
function fillIndex(){
  els.index.innerHTML=`<div class="index-layout"><aside aria-hidden="true"><img alt="" src="${poster(entries[0])}"></aside><div class="rows">${entries.map(p=>
    `<button class="row" data-piece="${p.id}" aria-haspopup="dialog"><img loading="lazy" alt="" class="${isPortrait(p)?'cropped':''}" src="${poster(p)}"><span>${p.name}</span><small>${p.label}</small></button>`).join('')}</div></div>`;
  const peek=$('aside img',els.index);
  const rows=$$('.row',els.index);
  function highlight(b){
    if(b.hasAttribute('data-seen')||matchMedia('(max-width:720px)').matches)return;
    rows.forEach(row=>row.toggleAttribute('data-seen',row===b));
    peek.src=poster(getEntry(b.dataset.piece));
  }
  rows.forEach(b=>{b.onpointerenter=()=>highlight(b);b.onfocus=()=>highlight(b)});
  highlight(rows[0]);
}
function indexMode(active,move=false){
  if(active&&!els.index.firstElementChild)fillIndex();
  els.index.hidden=!active;els.gallery.hidden=active;
  $('#work-title').textContent=active?'All projects':'Selected work';
  $$('.flip').forEach(b=>{
    b.setAttribute('aria-expanded',String(active));
    b.textContent=active?'Selected work':'All projects';
  });
  if(move){
    els.work.scrollIntoView({block:'start',behavior:'instant'});
    $('.flip').focus({preventScroll:true});
  }
}
$$('.flip').forEach(b=>b.onclick=()=>{
  const on=els.index.hidden;indexMode(on,true);
  history.pushState({},'',on?'#index':'#work');
});
function route(){
  const id=location.hash.slice(1);
  const selected=bySlug(id);
  if((selected||null)!==current)setService(selected);
  if(id==='index'||id==='work'){
    indexMode(id==='index');
    els.work.scrollIntoView({block:'start',behavior:'instant'});
  }else if(selected||id==='top'||!id)window.scrollTo({top:0,behavior:'instant'});
}
window.addEventListener('hashchange',route);
if(location.hash)route();

const portalProject={
 id:'portal',name:'Client portal',note:'Send an edit, attach files and review replies in one thread.',url:portal,link:'Client login',shot:'portal-thread',mobile:'portal-alerts'
};
const getProject=id=>id==='portal'?portalProject:getEntry(id);
function slides(p){
 const type=p.id==='miranda'?'Email':p.id==='jenn'?'Portrait':p.id==='portal'?'Requests':p.id==='ashley'?'Partner':'Website';
 const list=[[type,projectShot(p)],...(p.more||[])];
 if(p.id==='jenn')list.splice(0,1,['Portrait','/assets/shots/jenn-portrait-d-1800.webp'],['Identity','/assets/logos/dr-jenn-simmons.png']);
 if(p.id==='terrain')list.reverse();
 if(p.mobile)list.push([p.id==='portal'?'Alerts':'Mobile','/assets/shots/'+p.mobile+'-p-720.webp']);
 if(p.id==='marie'||p.id==='denise'||p.id==='aspen')list.push(['Campaign',poster(p)]);
 return list;
}
const page=els.modal;
let view={},trail=[],origin,originScroll=0;
function projectMarkup(p){
  const items=slides(p);
  const within=showFor(current?.id);
  const flow=within.includes(p)&&within.length>1&&origin?.closest('#stage')?within:entries;
  const next=flow[(flow.indexOf(p)+1)%flow.length];
  const tabs=items.length>1?`<nav class="shots" aria-label="Project views">${items.map(([name],i)=>`<button data-slide="${i}" aria-pressed="${i===view.slide}">${name}</button>`).join('')}</nav>`:'';
  const item=items[view.slide];
  return `<header class="project-description">
    <div><h2 id="dialog-title">${p.name}</h2><p>${p.note}</p></div>
    ${external(p.url,p.link||'Visit website')}
    </header>
    <div class="project-display">
      <button class="view-image ${item[1].endsWith('-p-720.webp')?'mobile':''}" aria-label="Enlarge image" aria-pressed="false"><img alt="${p.name} · ${item[0]}" src="${item[1]}"></button>
      ${tabs}
    </div>
    <div class="endcase"><button class="text-link" data-pop="contact">Start a project</button>
      ${p.id==='portal'?'':`<button class="text-link" data-next="${next.id}">Next project</button>`}
    </div>`;
}
function letter(){
  const source=trail.findLast(p=>p.kind==='piece');
  const example=source&&getProject(source.id);
  const field=origin?.closest('#stage')?current:null;
  const subject=field?field.name+' inquiry':'Project inquiry';
  const interest=field?'I’d like to discuss '+field.name+'.':'I’d like to discuss a project.';
  const lines=['Hi Mitchell,','',interest];
  if(example)lines.push('I liked the work on '+example.name+'.');
  lines.push('','','');
  const link='mailto:'+email+'?subject='+encodeURIComponent(subject)+'&body='+encodeURIComponent(lines.join('\n'));
  return `<section class="contact">${mark}<h2 id="dialog-title">${field?field.name+' inquiry':'Start a project'}</h2>
    <p>Tell me what you’re working on and when you’d like to launch.</p>
    <div class="actions"><a class="direct" href="${link}">${email}</a><button data-copy class="text-link" aria-live="polite">Copy email</button></div>
  </section>`;
}
function menu(){
  return `<nav class="menu"><h2 id="dialog-title" class="sr">Main menu</h2><a href="#work">Work</a><a href="#studio">Studio</a><button data-pop="contact">Contact</button>${external(portal,'Client login','login')}</nav>`;
}
function draw(){
  const center=view.kind==='piece'?projectMarkup(getProject(view.id)):view.kind==='contact'?letter():menu();
  page.innerHTML=`<div class="dialog-frame">
    <div class="panel-top">
     ${trail.length?'<button class="go-back" data-back>Back</button>':'<img src="/assets/boutique/mjl-collective.svg" alt="MJL Collective">'}
     <button class="cross" data-exit aria-label="Close" title="Close"></button>
    </div>${center}</div>`;
  if(!page.open)page.showModal();
  page.scrollTop=0;
  $('[data-exit]',page).focus({preventScroll:true});
}
function openPage(kind,id='',source=null){
  if(!page.open){
    origin=source||document.activeElement;
    originScroll=scrollY;trail=[];
  }else if(view.kind!==kind)trail.push(view);
  view={kind,id,slide:0};draw();
}
function close(){
  page.close();
  page.replaceChildren();
  window.scrollTo({top:originScroll,behavior:'instant'});
  if(origin?.isConnected)origin.focus({preventScroll:true});
}
page.addEventListener('cancel',e=>{e.preventDefault();close()});
async function copyAddress(btn){
  try{await navigator.clipboard.writeText(email);btn.textContent='Copied'}
  catch{
    const node=$('.direct',page);
    if(!node)return;
    const range=document.createRange();range.selectNodeContents(node);
    const selection=window.getSelection();selection.removeAllRanges();selection.addRange(range);
    btn.textContent='Email selected';
  }
}
document.addEventListener('click',e=>{
  const b=e.target.closest('a,button');
  if(!b)return;
  const v=b.dataset;
  if(v.pop){openPage(v.pop,'',b);return}
  if(v.piece||v.next){openPage('piece',v.piece||v.next,b);return}
  if(b.matches('[data-exit]')){close();return}
  if(b.matches('[data-back]')){view=trail.pop();draw();return}
  if(b.matches('[data-copy]')){copyAddress(b);return}
  if('slide' in v){
    view.slide=Number(v.slide);
    const [title,src]=slides(getProject(view.id))[view.slide];
    const wrap=$('.view-image',page);
    wrap.classList.remove('full');
    wrap.classList.toggle('mobile',src.endsWith('-p-720.webp'));
    wrap.setAttribute('aria-pressed','false');wrap.setAttribute('aria-label','Enlarge image');
    const img=$('img',wrap);img.src=src;img.alt=getProject(view.id).name+' · '+title;
    $$('.shots button',page).forEach(t=>t.setAttribute('aria-pressed',String(t===b)));
    page.scrollTo({top:0,behavior:'instant'});return;
  }
  if(b.matches('.view-image')){
    const grow=b.classList.toggle('full');
    b.setAttribute('aria-pressed',String(grow));b.setAttribute('aria-label',grow?'Fit image':'Enlarge image');
    if(grow)page.scrollTo({top:b.offsetTop-$('.panel-top',page).offsetHeight-8,behavior:'instant'});
    else page.scrollTo({top:0,behavior:'instant'});
    return;
  }
  if(b.matches('a[href^="#"]')){
    const id=b.getAttribute('href');
    if(page.open)close();
    if(id==='#work')indexMode(false);
    if(current)setService(null);
  }
});
