/* Prova della prima schermata (10 dicembre 2026). Scritto da zero, niente librerie.
   - il filmato d'apertura parte DENTRO la foto: il titolo e il pulsante si leggono dal primo istante;
     un solo tasto per fermarlo (WCAG 2.2.2), niente «Salta» perché non nasconde nulla;
   - non parte per chi ha chiesto meno movimento o il risparmio dati, né con «?film=no»;
   - sul computer, finito il filmato, nei riquadri girano i video piccoli, senza velo (scelta del cliente: solo sul computer);
   - in basso i comandi della prova: cambiare proposta e rivedere il filmato. */
(function(){
  var H=document.documentElement, mm=window.matchMedia, nc=navigator.connection;
  var calmo=(mm && mm('(prefers-reduced-motion: reduce)').matches) || (nc && nc.saveData);
  var pc=function(){ return mm('(min-width:56rem)').matches; };
  var sel=document.getElementById('sc-p'), film=null, timer=[], miniStop=null;

  function eroe(){ return document.querySelector('.e'+H.getAttribute('data-p')); }
  function pulisci(){
    timer.forEach(clearTimeout); timer=[];
    if(film){ film.pause(); film.removeAttribute('src'); film.load(); if(film.parentNode) film.parentNode.removeChild(film); film=null; }
    document.querySelectorAll('.didas').forEach(function(d){ d.classList.remove('gira'); d.querySelector('.dt').textContent='Immagine illustrativa'; d.querySelector('.ferma').hidden=true; });
    if(miniStop){ miniStop(); miniStop=null; }
  }

  function avviaFilm(forza){
    pulisci();
    var e=eroe(), box=e && e.querySelector('.media'); if(!box) return;
    if(!forza && (calmo || /[?&]film=no/.test(location.search))){ avviaMini(); return; }
    var oriz=pc() || box.getAttribute('data-tel')==='h', serie=oriz?'orizzontale':'verticale';
    var d=box.querySelector('.didas'), dt=d.querySelector('.dt'), b=d.querySelector('.ferma'), fermate=0, finito=false;
    var v=document.createElement('video');
    v.className='film'; v.muted=true; v.playsInline=true; v.setAttribute('playsinline',''); v.setAttribute('aria-hidden','true'); v.tabIndex=-1;
    v.poster='film/inizio-'+serie+'-v7.webp'; v.preload='auto'; v.src='film/presentazione-'+serie+'-v7-media-h264.mp4';
    box.insertBefore(v,d); film=v;
    d.classList.add('gira'); dt.textContent='Filmato illustrativo'; b.hidden=false; b.classList.remove('fermo'); b.setAttribute('aria-label','Ferma il filmato');
    function fine(){
      if(finito) return; finito=true; timer.forEach(clearTimeout);
      v.classList.add('via'); d.classList.remove('gira'); dt.textContent='Immagine illustrativa';
      if(document.activeElement===b){ var h=e.querySelector('h1'); h.setAttribute('tabindex','-1'); h.focus(); }
      b.hidden=true;
      /* finita la dissolvenza il filmato smette di scaricarsi */
      timer.push(setTimeout(function(){ if(film===v){ v.removeAttribute('src'); v.load(); } avviaMini(); },800));
    }
    b.onclick=function(){
      if(v.paused){ v.play(); b.classList.remove('fermo'); b.setAttribute('aria-label','Ferma il filmato'); }
      else { v.pause(); b.classList.add('fermo'); b.setAttribute('aria-label','Fai ripartire il filmato'); }
    };
    v.addEventListener('ended',fine);
    v.addEventListener('error',fine);
    /* rete lenta: film a scatti (3 fermate) o fermo più di 2,5 s → si resta sulla foto */
    var aspetta=function(ev){ if(ev.type==='waiting' && v.currentTime>0 && ++fermate>=3){ fine(); return; }
      timer.push(setTimeout(function(){ if(v.readyState<3 && !v.paused) fine(); },2500)); };
    v.addEventListener('waiting',aspetta); v.addEventListener('stalled',aspetta);
    timer.push(setTimeout(function(){ if(v.currentTime<0.1) fine(); },7000));
    var p=v.play(); if(p && p.catch) p.catch(fine);
  }

  function avviaMini(){
    if(calmo || !pc()) return;
    var e=eroe(), minis=[].slice.call(e.querySelectorAll('video.mini')); if(!minis.length) return;
    var nota=e.querySelector('.mini-n'), btn=nota.querySelector('.mini-f'), fermati=false, visibili=false, io=null;
    function agg(){
      minis.forEach(function(v){ if(visibili && !fermati){ var p=v.play(); if(p && p.catch) p.catch(function(){}); } else v.pause(); });
      btn.classList.toggle('fermi',fermati); btn.setAttribute('aria-label', fermati ? 'Fai partire i video dei riquadri' : 'Ferma i video dei riquadri');
    }
    minis.forEach(function(v){ v.preload='auto'; v.onplaying=function(){ v.parentNode.classList.add('con-video'); nota.hidden=false; }; });
    btn.onclick=function(){ fermati=!fermati; agg(); };
    if('IntersectionObserver' in window){ io=new IntersectionObserver(function(es){ visibili=es[0].isIntersecting; agg(); },{threshold:.2}); io.observe(minis[0].closest('nav')); }
    else { visibili=true; agg(); }
    miniStop=function(){ if(io) io.disconnect(); minis.forEach(function(v){ v.pause(); v.parentNode.classList.remove('con-video'); }); nota.hidden=true; };
  }

  function vai(n){
    n=((n-1+5)%5)+1; H.setAttribute('data-p',n); sel.value=String(n);
    /* «#p2» e non «?p=2»: dentro l'artifact passa solo il nome dopo il cancelletto */
    try{ history.replaceState(null,'','#p'+n); }catch(x){}
    window.scrollTo(0,0); avviaFilm();
  }
  sel.value=H.getAttribute('data-p');
  window.addEventListener('hashchange',function(){ var m=/^#p([1-5])$/.exec(location.hash); if(m && m[1]!==H.getAttribute('data-p')) vai(+m[1]); });
  sel.addEventListener('change',function(){ vai(+sel.value); });
  document.querySelectorAll('.sc-f').forEach(function(a){ a.addEventListener('click',function(ev){ ev.preventDefault(); vai(+H.getAttribute('data-p') + (+a.getAttribute('data-dir'))); }); });
  document.getElementById('sc-r').addEventListener('click',function(){ window.scrollTo(0,0); avviaFilm(true); });
  avviaFilm();
})();
