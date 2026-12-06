{
  const root=document.documentElement, es=root.lang==='es';
  const T=(en,sp)=>es?sp:en;
  // menu
  const btn=document.querySelector('.menu-btn'), nav=document.getElementById('nav');
  if(btn) btn.addEventListener('click',()=>{const o=nav.classList.toggle('open');btn.setAttribute('aria-expanded',o)});
  // desktop view toggle
  const t=document.querySelector('.desk-toggle');
  const label=()=>{if(t)t.textContent=root.classList.contains('desktop-view')?T('View mobile version','Ver versión móvil'):T('View desktop version','Ver versión de escritorio')};
  label();
  if(t) t.addEventListener('click',()=>{const on=!root.classList.contains('desktop-view');
    try{localStorage.setItem('desktopView',on?'1':'0')}catch(e){}
    root.classList.toggle('desktop-view',on);
    document.querySelector('meta[name=viewport]').setAttribute('content',on?'width=1280':'width=device-width, initial-scale=1');label()});

  // forms (Web3Forms, Ken's own key once he has one)
  document.querySelectorAll('form.w3f').forEach(f=>f.addEventListener('submit',ev=>{
    ev.preventDefault(); const note=f.querySelector('.form-note');
    if(f.access_key.value.startsWith('KEN_')){note.textContent=T('Thank you. This form goes live when the site launches.','Gracias. Este formulario se activará cuando se lance el sitio.');return}
    note.textContent=T('Sending…','Enviando…');
    fetch(f.action,{method:'POST',body:new FormData(f)}).then(r=>r.json()).then(d=>{
      note.textContent=d.success?T('Thank you. Your message was sent.','Gracias. Su mensaje fue enviado.'):T('Something went wrong. Please try again.','No se pudo enviar. Intente de nuevo.'); if(d.success)f.reset()})
      .catch(()=>{note.textContent=T('Something went wrong. Please try again.','No se pudo enviar. Intente de nuevo.')})}));

  // copy buttons (media kit bios)
  document.querySelectorAll('.copy').forEach(b=>b.addEventListener('click',()=>{
    const txt=b.parentElement.querySelector('.bio-text').innerText;
    navigator.clipboard.writeText(txt).then(()=>{b.textContent=T('Copied','Copiado');setTimeout(()=>b.textContent=T('Copy','Copiar'),1800)}).catch(()=>{})}));

  // endorsement tabs
  document.querySelectorAll('.praise').forEach(box=>{
    const tabs=[...box.querySelectorAll('[role=tab]')];
    const show=(i,focus)=>{tabs.forEach((tb,j)=>{const on=i===j;tb.setAttribute('aria-selected',on);tb.tabIndex=on?0:-1;document.getElementById(tb.getAttribute('aria-controls')).hidden=!on});if(focus)tabs[i].focus()};
    tabs.forEach((tb,i)=>{tb.addEventListener('click',()=>show(i));tb.addEventListener('keydown',e=>{
      if(['ArrowDown','ArrowRight'].includes(e.key)){e.preventDefault();show((i+1)%tabs.length,true)}
      if(['ArrowUp','ArrowLeft'].includes(e.key)){e.preventDefault();show((i+tabs.length-1)%tabs.length,true)}})});
  });

  // course map: the fourteen Stations of the Cross along a marathon route
  document.querySelectorAll('.map').forEach(map=>{
    const data=JSON.parse(map.querySelector('script[type="application/json"]').textContent); const names=data.map(d=>d.n);
    const RN=['I','II','III','IV','V','VI','VII','VIII','IX','X','XI','XII','XIII','XIV'];
    const box=map.querySelector('.map-svg'), card=map.querySelector('.station-card');
    const mq=matchMedia('(max-width:700px)'); const NS='http://www.w3.org/2000/svg';
    let cur=-1, L=0, prog, marks=[], timer=null, seen=false;
    const el=(n,a)=>{const e=document.createElementNS(NS,n);for(const k in a)e.setAttribute(k,a[k]);return e};
    function draw(){
      const v=mq.matches, W=v?360:1000, H=v?660:300;
      const d=v?'M60 46 V566 A60 60 0 0 0 180 566 V94 A60 60 0 0 1 300 94 V614':'M40 50 H920 A50 50 0 0 1 920 150 H80 A50 50 0 0 0 80 250 H960';
      const svg=el('svg',{viewBox:`0 0 ${W} ${H}`,role:'group','aria-label':T('Course map of the fourteen Stations of the Cross','Mapa del recorrido de las catorce estaciones del Vía Crucis')});
      const road=el('path',{d,class:'road'}); svg.append(road, el('path',{d,class:'centre'}));
      prog=el('path',{d,class:'prog'}); svg.append(prog);
      box.replaceChildren(svg); L=road.getTotalLength();
      prog.style.strokeDasharray=L; prog.style.strokeDashoffset=L;
      const s=road.getPointAtLength(0), f=road.getPointAtLength(L);
      svg.append(el('text',{x:v?s.x:s.x-6,y:s.y-26,class:'flag','text-anchor':v?'middle':'start'}));svg.lastChild.textContent=T('START','SALIDA');
      svg.append(el('text',{x:v?f.x:f.x+6,y:f.y+(v?38:40),class:'flag fin','text-anchor':v?'middle':'end'}));svg.lastChild.textContent=T('FINISH','META');
      marks=names.map((nm,i)=>{const p=road.getPointAtLength(L*(i+1)/15);
        const g=el('g',{class:'st',tabindex:0,role:'button','aria-label':`${T('Station','Estación')} ${RN[i]}: ${nm}`,transform:`translate(${p.x.toFixed(1)} ${p.y.toFixed(1)})`});
        g.append(el('circle',{r:16}));const tx=el('text',{});tx.textContent=RN[i];g.append(tx);
        g.addEventListener('click',()=>{stop();go(i)});g.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();stop();go(i)}});
        svg.append(g);return g});
      if(cur>=0)go(cur,true);
    }
    function go(i,instant){
      cur=i; if(instant)prog.style.transition='none';
      prog.style.strokeDashoffset=L*(1-(i+1)/15);
      if(instant){prog.getBoundingClientRect();prog.style.transition=''}
      marks.forEach((m,j)=>{m.classList.toggle('on',j===i);m.classList.toggle('passed',j<i)});
      card.querySelector('.rn').textContent=RN[i];
      card.querySelector('h3').textContent=names[i];
      card.querySelector('.of').innerHTML=T(`Station ${i+1} of 14`,`Estación ${i+1} de 14`)+' · <span class="mi"></span>';card.querySelector('.mi').textContent=data[i].m;card.querySelector('.verse').textContent=data[i].v;{const ch=card.querySelector('.chap');if(ch)ch.textContent=data[i].c||''}card.querySelector('.ref').textContent=data[i].r;
    }
    const runBtn=card.querySelector('.run'), runLabel=runBtn.textContent;
    function setRun(state){runBtn.textContent=state==='running'?T('Pause','Pausar'):state==='paused'?T('Keep running','Seguir'):runLabel;runBtn.setAttribute('aria-pressed',state==='running')}
    let paused=false;
    function stop(p){if(timer){clearInterval(timer);timer=null}paused=!!p;setRun(p?'paused':'idle')}
    function run(){
      if(timer){stop(true);return}
      let i=(paused&&cur<13)?cur:0; if(i===0)go(0);
      paused=false; setRun('running');
      timer=setInterval(()=>{i++;if(i>13){stop();return}go(i)},matchMedia('(prefers-reduced-motion:reduce)').matches?5000:3500);
    }
    card.querySelector('.prev').addEventListener('click',()=>{stop();go(Math.max(0,cur-1))});
    card.querySelector('.next').addEventListener('click',()=>{stop();go(Math.min(13,cur+1))});
    card.querySelector('.run').addEventListener('click',run);
    map.addEventListener('keydown',e=>{if(e.key==='ArrowRight'){stop();go(Math.min(13,cur+1))}if(e.key==='ArrowLeft'){stop();go(Math.max(0,cur-1))}});
    draw(); mq.addEventListener('change',draw);
    new IntersectionObserver((en,ob)=>{if(en[0].isIntersecting&&!seen){seen=true;ob.disconnect();go(0)}},{threshold:.4}).observe(map);
  });
}

/* endorser names: no divider before the first name on each line */
(function(){const strips=document.querySelectorAll('.praised');if(!strips.length)return;
const mark=()=>strips.forEach(st=>{let top=null;st.querySelectorAll('a').forEach(a=>{a.classList.remove('row-start');});st.querySelectorAll('a').forEach(a=>{const y=a.offsetTop;if(top!==null&&y>top+4)a.classList.add('row-start');top=y;});});
mark();addEventListener('resize',mark);if(document.fonts)document.fonts.ready.then(mark);})();
