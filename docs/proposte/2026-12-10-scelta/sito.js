/* Studio Desideri · prova del sito «La home con le due porte» (10 dicembre 2026). Nessun codice di terzi. */
(function(){
  var H=document.documentElement, Q=new URLSearchParams(location.search);

  /* modi da provare (riquadri 1-4, barra a-b): arrivano dalla guida e restano uguali passando da una pagina all'altra */
  var opz={riquadri:'2',barra:'c',cint:'bianco',scorri:'piccola'};
  try{ var s=JSON.parse(sessionStorage.getItem('sd-opz2')||'{}'); for(var k in s) opz[k]=s[k]; }catch(e){}
  ['riquadri','barra','cint','scorri'].forEach(function(k){ if(Q.get(k)) opz[k]=Q.get(k); });
  try{ sessionStorage.setItem('sd-opz2',JSON.stringify(opz)); }catch(e){}
  H.dataset.riquadri=opz.riquadri; H.dataset.barra=opz.barra; H.dataset.cint=opz.cint; H.dataset.scorri=opz.scorri;
  var suff='riquadri='+opz.riquadri+'&barra='+opz.barra+'&cint='+opz.cint+'&scorri='+opz.scorri;
  document.querySelectorAll('a[href]').forEach(function(a){
    var m=a.getAttribute('href').match(/^([a-z-]+\.html)(\?[^#]*)?(#.*)?$/); if(!m) return;
    a.setAttribute('href', m[1]+(m[2]?m[2]+'&':'?')+suff+(m[3]||''));
  });
  document.querySelectorAll('form[action]').forEach(function(f){
    ['riquadri','barra','cint','scorri'].forEach(function(k){ var i=document.createElement('input'); i.type='hidden'; i.name=k; i.value=opz[k]; f.appendChild(i); });
  });

  /* «Chiama»: nell'Immobiliare chiami l'agenzia, nella Progettazione lo studio */
  var qui=H.dataset.qui||'';
  var CH={imm:"Chiama l'agenzia",pro:'Chiama lo studio','':'Chiama lo studio'};
  document.querySelectorAll('[data-chiama]').forEach(function(x){ x.textContent = x.closest('.testata') && !qui ? 'Chiama' : CH[qui]; });

  /* tendine del menu sul computer: si aprono col clic, o tenendo fermo il mouse mezzo secondo (NN/g, «Mega Menus Work Well», 2017) */
  var aperta=null, timer=null, mouse=window.matchMedia && matchMedia('(hover:hover) and (pointer:fine)').matches;
  function tendina(b){ return document.getElementById(b.getAttribute('aria-controls')); }
  function apri(b){ if(aperta===b) return; chiudi(); tendina(b).hidden=false; b.setAttribute('aria-expanded','true'); aperta=b; }
  function chiudi(){ if(!aperta) return; tendina(aperta).hidden=true; aperta.setAttribute('aria-expanded','false'); aperta=null; }
  document.querySelectorAll('.voce').forEach(function(b){
    b.addEventListener('click',function(){ clearTimeout(timer); if(aperta===b) chiudi(); else apri(b); });
    if(mouse){
      b.addEventListener('mouseenter',function(){ clearTimeout(timer); timer=setTimeout(function(){ apri(b); }, aperta?0:500); });
      b.addEventListener('mouseleave',function(){ clearTimeout(timer); timer=setTimeout(chiudi,500); });
    }
  });
  document.querySelectorAll('.mega').forEach(function(m){
    m.addEventListener('mouseenter',function(){ clearTimeout(timer); });
    m.addEventListener('mouseleave',function(){ if(mouse){ clearTimeout(timer); timer=setTimeout(chiudi,500); } });
  });
  document.addEventListener('click',function(e){ if(aperta && !e.target.closest('.mega,.voce')) chiudi(); });

  /* tendina Immobiliare: nella scelta della zona solo le zone dove ci sono case (dalle case d'esempio della prova) */
  var zm=document.querySelector('[data-zone-menu]');
  if(zm && window.ZONE){
    var riempi=function(c){ zm.innerHTML='<option value="">Tutte le zone</option>'+window.ZONE(c).map(function(z){ return '<option value="'+z.zona+'">'+z.nome+' · '+z.n+(z.n===1?' casa':' case')+'</option>'; }).join(''); };
    riempi('vendita');
    document.querySelectorAll('#mm-imm input[name="contratto"]').forEach(function(r){ r.addEventListener('change',function(){ riempi(r.value); }); });
  }

  /* menu del telefono */
  var am=document.querySelector('.apri-menu'), mt=document.getElementById('menu-tel');
  function chiudiMenu(){ if(!mt||mt.hidden) return; mt.hidden=true; am.setAttribute('aria-expanded','false'); document.body.classList.remove('menu-aperto'); }
  if(am&&mt){
    am.addEventListener('click',function(){ if(mt.hidden){ mt.hidden=false; am.setAttribute('aria-expanded','true'); document.body.classList.add('menu-aperto'); } else chiudiMenu(); });
    mt.addEventListener('click',function(e){ if(e.target.closest('a')) chiudiMenu(); });
  }

  /* barra in basso (telefono): nella home compare quando i due riquadri escono dallo schermo, nelle altre pagine c'è sempre */
  var barra=document.querySelector('.barra'), porte=document.querySelector('.porte2');
  if(barra){
    if(porte && 'IntersectionObserver' in window){
      new IntersectionObserver(function(es){ var e=es[0]; barra.classList.toggle('su', !e.isIntersecting && e.boundingClientRect.top<0); }).observe(porte);
    } else barra.classList.add('su');
    /* quando scorri verso il basso l'orologio si fa da parte (piccolo, via o trasparente, secondo la prova);
       appena risali di qualche pixel torna com'era. Torna anche in cima, in fondo alla pagina e se ci arrivi con il tasto Tab.
       Soglia di 12 px, come consiglia NN/g («Sticky Headers», 2021), così un dito che trema non la fa muovere. */
    if(opz.barra==='c' && opz.scorri!=='ferma'){
      var ultimo=Math.max(0,scrollY), somma=0, attesa=false;
      var metti=function(v){ barra.classList.toggle('giu',v); };
      addEventListener('scroll',function(){ if(attesa) return; attesa=true; requestAnimationFrame(function(){ attesa=false;
        var y=Math.max(0,scrollY), d=y-ultimo; ultimo=y;
        if(y<120 || y+innerHeight>=document.documentElement.scrollHeight-80){ somma=0; metti(false); return; }
        if((d>0&&somma<0)||(d<0&&somma>0)) somma=0;
        somma+=d; if(somma>12) metti(true); else if(somma<-12) metti(false);
      }); },{passive:true});
      barra.addEventListener('focusin',function(){ metti(false); });
    }
  }

  /* foglio «Contatta lo studio»: si apre dal tondo (barra C) o da «Contatti» (barra B).
     Si chiude con «Chiudi», toccando fuori, con Esc o con il tasto Indietro del telefono; il fuoco resta dentro finché è aperto. */
  var fg=document.getElementById('foglio'), da=null;
  function chiudiFoglio(torna,dallIndietro){ if(!fg||fg.hidden) return; fg.hidden=true; document.body.classList.remove('foglio-aperto');
    document.querySelectorAll('.apri-foglio').forEach(function(b){ b.setAttribute('aria-expanded','false'); });
    if(torna&&da) da.focus();
    if(!dallIndietro && history.state && history.state.foglio) history.back(); }
  if(fg){
    document.querySelectorAll('.apri-foglio').forEach(function(b){ b.addEventListener('click',function(){
      da=b; fg.hidden=false; b.setAttribute('aria-expanded','true'); document.body.classList.add('foglio-aperto');
      try{ history.pushState({foglio:1},''); }catch(e){} fg.querySelector('.voce').focus(); }); });
    fg.addEventListener('click',function(e){ if(e.target===fg||e.target.closest('.chiudi-foglio')) chiudiFoglio(true); else if(e.target.closest('a')) chiudiFoglio(false,true); });
    window.addEventListener('popstate',function(){ chiudiFoglio(true,true); });
    fg.addEventListener('keydown',function(e){ if(e.key!=='Tab') return; var el=fg.querySelectorAll('a,button'), p=el[0], u=el[el.length-1];
      if(e.shiftKey&&document.activeElement===p){ e.preventDefault(); u.focus(); } else if(!e.shiftKey&&document.activeElement===u){ e.preventDefault(); p.focus(); } });
  }

  document.addEventListener('keydown',function(e){ if(e.key!=='Escape') return; if(aperta){ var b=aperta; chiudi(); b.focus(); } chiudiMenu(); chiudiFoglio(true); });

  /* le carte sopra la casa (pagina Progettazione) */
  var v=document.getElementById('v'), so=document.getElementById('sovra');
  if(v&&so){ var agg=function(){ so.style.setProperty('--v', v.value/100); }; v.addEventListener('input',agg); agg(); }
  /* video in alto, dietro al titolo (Immobiliare e Progettazione).
     Si carica e parte solo se la persona non ha chiesto meno movimento; il pulsante lo ferma e lo fa ripartire
     (WCAG 2.2.2 «Pausa, stop, nascondi»). Ogni 2,5 s cambia la parola che dice la scena. */
  var poco = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.querySelectorAll('[data-vid-box]').forEach(function(box){
    var v=box.querySelector('video'), b=box.querySelector('[data-vid-btn]'), t=b.querySelector('.t');
    var parole=(box.dataset.parole||'').split('|'), pp=box.querySelector('.parola'), pw=box.querySelector('[data-parola]'), pn=box.querySelector('[data-n]'), ora=0;
    function stato(){ var fermo=v.paused; t.textContent = fermo ? 'Fai partire il video' : 'Ferma il video'; box.classList.toggle('fermo', fermo); }
    function parola(){
      var k=Math.min(parole.length-1, Math.floor(v.currentTime/2.5)); if(k===ora) return; ora=k;
      pp.classList.add('cambia'); setTimeout(function(){ pw.textContent=parole[k]; pn.textContent=('0'+(k+1)).slice(-2); pp.classList.remove('cambia'); }, 350);
    }
    b.addEventListener('click', function(){ if(v.paused){ v.play(); } else { v.pause(); } });
    v.addEventListener('play', stato); v.addEventListener('pause', stato); v.addEventListener('timeupdate', parola);
    var ultima=v.querySelectorAll('source'); ultima=ultima[ultima.length-1];
    ultima.addEventListener('error', function(){ box.classList.add('senza-video'); }); /* tutte le versioni del video hanno fallito: resta l'immagine ferma */
    if(poco){ box.classList.add('senza-video'); }
    else { v.preload='auto'; v.load(); var p=v.play(); if(p && p.catch) p.catch(function(){ stato(); }); }
    stato();
  });
})();
