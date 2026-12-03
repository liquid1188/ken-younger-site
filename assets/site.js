(function(){
  var btn=document.querySelector('.menu-btn'),nav=document.getElementById('nav');
  if(btn){btn.addEventListener('click',function(){var o=nav.classList.toggle('open');btn.setAttribute('aria-expanded',o)})}
  // desktop view toggle
  var t=document.querySelector('.desk-toggle'),root=document.documentElement,es=root.lang==='es';
  function label(){if(t)t.textContent=root.classList.contains('desktop-view')?(es?'Ver versión móvil':'View mobile version'):(es?'Ver versión de escritorio':'View desktop version')}
  label();
  if(t)t.addEventListener('click',function(){var on=!root.classList.contains('desktop-view');
    try{localStorage.setItem('desktopView',on?'1':'0')}catch(e){}
    root.classList.toggle('desktop-view',on);
    document.querySelector('meta[name=viewport]').setAttribute('content',on?'width=1280':'width=device-width, initial-scale=1');label()});
  // contact form (Web3Forms, Ken's own key)
  document.querySelectorAll('.contact-form').forEach(function(f){f.addEventListener('submit',function(ev){
    ev.preventDefault();var note=f.querySelector('.form-note');
    if(f.access_key.value.indexOf('KEN_')===0){note.textContent=es?'El formulario se activará pronto.':'This form goes live once the site launches.';return}
    note.textContent=es?'Enviando…':'Sending…';
    fetch(f.action,{method:'POST',body:new FormData(f)}).then(function(r){return r.json()}).then(function(d){
      note.textContent=d.success?(es?'Gracias. Su mensaje fue enviado.':'Thank you. Your message was sent.'):(es?'No se pudo enviar. Intente de nuevo.':'Something went wrong. Please try again.');if(d.success)f.reset()})
    .catch(function(){note.textContent=es?'No se pudo enviar.':'Something went wrong.'})})});
  // course rail: mile markers placed by section position, violet fill tracks scroll
  var rail=document.querySelector('.rail');if(!rail)return;
  var secs=[].slice.call(document.querySelectorAll('[data-mile]')),fill=rail.querySelector('.fill'),marks=[];
  secs.forEach(function(s){var a=document.createElement('a');a.href='#'+s.id;a.textContent=s.dataset.mile==='26.2'?'26.2':s.dataset.mile;if(s.dataset.mile==='26.2')a.className='fin';rail.appendChild(a);marks.push(a)});
  function place(){var H=document.documentElement.scrollHeight-innerHeight,h=rail.clientHeight;
    secs.forEach(function(s,i){var p=Math.min(1,Math.max(0,(s.offsetTop-80)/H));marks[i].style.top=(p*h)+'px'});update()}
  function update(){var H=document.documentElement.scrollHeight-innerHeight,p=H>0?scrollY/H:0;fill.style.height=(p*rail.clientHeight)+'px';
    secs.forEach(function(s,i){marks[i].classList.toggle('on',scrollY+innerHeight*.4>=s.offsetTop)})}
  addEventListener('scroll',update,{passive:true});addEventListener('resize',place);addEventListener('load',place);place();
})();
