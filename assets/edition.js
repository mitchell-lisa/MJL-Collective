(() => {
  'use strict';
  const one = (q, el = document) => el.querySelector(q);
  const all = (q, el = document) => [...el.querySelectorAll(q)];
  const menu = one('#menu');
  const openMenu = one('#open');
  const query = new URLSearchParams(location.search);
  const address = 'mitchell@mjlcollective.com';
  openMenu.addEventListener('click', () => {
    openMenu.setAttribute('aria-expanded','true');
    menu.showModal();
  });
  menu.addEventListener('click', e => {
    if(e.target.closest('a, button')) menu.close();
  });
  menu.addEventListener('close', () => openMenu.setAttribute('aria-expanded','false'));
  window.addEventListener('resize', () => {
    if(menu.open && window.innerWidth > 760) menu.close();
  });

  const stack = one('.stack');
  if (stack) {
    const leaves = all('[data-image]');
    const subjects = all('[data-who]');
    let displayed = 0;
    function select(i) {
      displayed = (i + leaves.length) % leaves.length;
      leaves.forEach((leaf,j) => {
        leaf.dataset.place = (j - displayed + leaves.length) % leaves.length;
        leaf.setAttribute('aria-hidden',j !== displayed);
        subjects[j].classList.toggle('active',j === displayed);
      });
    }
    subjects.forEach((a,i) => {
      a.addEventListener('pointerenter',e=>{if (e.pointerType === 'mouse') select(i)});
      a.addEventListener('focus',()=>select(i));
    });
    let start, moved=false;
    stack.addEventListener('touchstart',e => {
      start = e.touches.length===1 ? e.touches[0] : null;
      moved = false;
    },{passive:true});
    stack.addEventListener('touchend',e => {
      if (!start) return;
      const dx=e.changedTouches[0].clientX-start.clientX;
      const dy=e.changedTouches[0].clientY-start.clientY;
      if(Math.abs(dx)>32 && Math.abs(dx)>Math.abs(dy)*1.45){
        select(displayed+(dx<0 ? 1 : -1));
        moved=true;
        if(e.cancelable) e.preventDefault();
      }
      start=null;
    },{passive:false});
    stack.addEventListener('click',e=>{if(moved){e.preventDefault();moved=false;}});
  }

  const portfolio=one('#portfolio');
  if (portfolio) {
    const filters=all('[data-filter]');
    const layouts=all('[data-layout]');
    const entries=all('[data-category]');
    function display() {
      const category=filters.some(b=>b.dataset.filter===query.get('for')) ? query.get('for') : 'all';
      const layout=query.get('view')==='list' ? 'list' : 'gallery';
      filters.forEach(b=>b.setAttribute('aria-pressed', b.dataset.filter===category));
      layouts.forEach(b=>b.setAttribute('aria-pressed', b.dataset.layout===layout));
      let count=0;
      entries.forEach(a=>{
        a.hidden=category!=='all' && a.dataset.category!==category;
        if(!a.hidden) count++;
      });
      portfolio.classList.toggle('list',layout==='list');
      one('#count').textContent=count+(count===1?' project':' projects');
    }
    function choose(key,value) {
      if(['all','gallery'].includes(value)) query.delete(key);
      else query.set(key,value);
      const suffix=query.toString();
      history.replaceState(null,'',location.pathname+(suffix ? '?'+suffix : ''));
      display();
    }
    filters.forEach(b=>b.addEventListener('click',()=>choose('for',b.dataset.filter)));
    layouts.forEach(b=>b.addEventListener('click',()=>choose('view',b.dataset.layout)));
    display();
  }

  const viewer=one('.viewer');
  if(viewer) {
    const windowImage=one('.magnified');
    all('[data-zoom]').forEach(link=>link.addEventListener('click',e=>{
      if(e.metaKey||e.ctrlKey||e.shiftKey) return;
      e.preventDefault();
      const img=one('img',link).cloneNode();
      img.loading='eager';
      img.addEventListener('click',()=>{
        img.classList.toggle('actual');
        if(!img.classList.contains('actual')) viewer.scrollTo(0,0);
      });
      windowImage.replaceChildren(img);
      viewer.showModal();
      viewer.scrollTo(0,0);
    }));
    viewer.addEventListener('click',e=>{if(e.target.tagName!=='IMG') viewer.close()});
    viewer.addEventListener('close',()=>windowImage.replaceChildren());
  }

  all('.inquiry').forEach(form=>{
    const inputs=one('.inputs',form);
    const button=one('button[type=submit]',form);
    const service=one('[name=service]',form);
    const status=one('.status',form);
    const draft=one('.draft',form);
    const label=button.textContent;
    if(service && query.has('service')){
      service.value=query.get('service');
      if(service.selectedIndex<0)service.selectedIndex=0;
    }
    one('[data-edit]',draft).addEventListener('click',()=>{
      draft.hidden=true;
      inputs.hidden=false;
      one('input[required]',form).focus();
    });
    all('[required]',form).forEach(field=>{
      field.addEventListener('input',()=>field.setCustomValidity(''));
    });
    form.addEventListener('submit',async e=>{
      e.preventDefault();
      if(button.disabled) return;
      for(const field of all('[required]',form)){
        if(!field.value.trim()){
          field.setCustomValidity('Please complete this field.');
          field.reportValidity();return;
        }
      }
      if(!form.reportValidity())return;
      const data=Object.fromEntries(new FormData(form));
      if(data.company) return;
      if(service && service.value) data.message=service.selectedOptions[0].textContent+'\n\n'+data.message;
      delete data.service;
      const preview=data.kind==='preview';
      if(form.dataset.mode==='draft'){
        const subject=(preview?'Website preview':'Project inquiry')+' from '+data.name;
        const body=[data.name,data.business,data.email,data.phone,preview?'\nWebsite preview request for '+data.division+'\n'+data.handle:'\n'+data.message].filter(Boolean).join('\n');
        one('textarea',draft).value=body;
        one('.compose',draft).href='mailto:'+address+'?subject='+encodeURIComponent(subject)+'&body='+encodeURIComponent(body);
        draft.hidden=false;
        inputs.hidden=true;
        one('.compose',draft).focus();
        return;
      }
      button.disabled=true;
      button.textContent='Sending…';
      status.hidden=true;
      try {
        const response=await fetch('/api/contact',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)});
        if(!response.ok || !response.headers.get('Content-Type')?.includes('application/json')) throw new Error('Request failed');
        const result=await response.json();
        if(result.ok!==true)throw new Error('Request failed');
        inputs.hidden=true;
        form.reset();
        status.textContent=preview?'Thank you. We’ll send your preview within a day.':'Thank you. Mitchell will be in touch.';
      } catch {
        const link=document.createElement('a');
        link.href='mailto:'+address;link.textContent=address;link.className='under';
        status.replaceChildren('Your request couldn’t be sent. Please try again or email ',link,'.');
      } finally {
        status.hidden=false;
        status.focus();
        button.textContent=label;
        button.disabled=false;
      }
    });
  });
})();
