/* Studio Desideri · prova del sito «La home con le due porte» (10 dicembre 2026). Nessun codice di terzi. */
(function(){
  var H=document.documentElement, Q=new URLSearchParams(location.search);

  /* modi da provare (riquadri 1-4, barra a-b): arrivano dalla guida e restano uguali passando da una pagina all'altra */
  var opz={riquadri:'1',barra:'a'};
  try{ var s=JSON.parse(sessionStorage.getItem('sd-opz')||'{}'); for(var k in s) opz[k]=s[k]; }catch(e){}
  ['riquadri','barra'].forEach(function(k){ if(Q.get(k)) opz[k]=Q.get(k); });
  try{ sessionStorage.setItem('sd-opz',JSON.stringify(opz)); }catch(e){}
  H.dataset.riquadri=opz.riquadri; H.dataset.barra=opz.barra;
  var suff='riquadri='+opz.riquadri+'&barra='+opz.barra;
  document.querySelectorAll('a[href]').forEach(function(a){
    var m=a.getAttribute('href').match(/^([a-z-]+\.html)(\?[^#]*)?(#.*)?$/); if(!m) return;
    a.setAttribute('href', m[1]+(m[2]?m[2]+'&':'?')+suff+(m[3]||''));
  });
  document.querySelectorAll('form[action]').forEach(function(f){
    ['riquadri','barra'].forEach(function(k){ var i=document.createElement('input'); i.type='hidden'; i.name=k; i.value=opz[k]; f.appendChild(i); });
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
  }

  /* foglio «Contatti» (modo B della barra) */
  var af=document.querySelector('.apri-foglio'), fg=document.getElementById('foglio');
  function chiudiFoglio(torna){ if(!fg||fg.hidden) return; fg.hidden=true; af.setAttribute('aria-expanded','false'); if(torna) af.focus(); }
  if(af&&fg){
    af.addEventListener('click',function(){ fg.hidden=false; af.setAttribute('aria-expanded','true'); fg.querySelector('a').focus(); });
    fg.addEventListener('click',function(e){ if(e.target===fg||e.target.closest('.chiudi-foglio')) chiudiFoglio(true); else if(e.target.closest('a')) chiudiFoglio(false); });
  }

  /* immobili: vendita o affitto, e i filtri (sul telefono in un foglio che sale dal basso) */
  var radios=document.querySelectorAll('input[name="c"]');
  if(radios.length){
    var PREZZI={vendita:['Qualsiasi','50.000 €','100.000 €','150.000 €','200.000 €','300.000 €','400.000 €','600.000 €'],
                affitto:['Qualsiasi','400 € al mese','600 € al mese','800 € al mese','1.000 € al mese','1.500 € al mese']};
    var contratto=function(c){
      document.querySelectorAll('[data-contr]').forEach(function(x){ x.textContent = c==='affitto'?'in affitto':'in vendita'; });
      var l=document.querySelector('[data-prezzo]'); if(l) l.textContent = c==='affitto'?'Canone':'Prezzo';
      document.querySelectorAll('[data-p]').forEach(function(sel){ sel.innerHTML=PREZZI[c].map(function(p){ return '<option>'+p+'</option>'; }).join(''); });
    };
    var iniz=Q.get('contratto')==='affitto'?'affitto':'vendita';
    radios.forEach(function(r){ r.checked = r.value===iniz; r.addEventListener('change',function(){ contratto(r.value); }); });
    contratto(iniz);
  }
  var fi=document.getElementById('filtri'), ap=document.querySelector('.apri-filtri');
  function chiudiFiltri(){ if(!fi||!fi.classList.contains('su')) return; fi.classList.remove('su'); ap.setAttribute('aria-expanded','false'); ap.focus(); }
  if(fi&&ap){
    ap.addEventListener('click',function(){ fi.classList.add('su'); ap.setAttribute('aria-expanded','true'); var x=fi.querySelector('select'); if(x) x.focus(); });
    fi.querySelector('.chiudi-filtri').addEventListener('click',chiudiFiltri);
    fi.addEventListener('submit',function(e){ e.preventDefault(); chiudiFiltri(); var c=document.querySelector('.conta'); if(c) c.textContent='0 immobili: l’agenzia apre presto'; });
  }

  document.addEventListener('keydown',function(e){ if(e.key!=='Escape') return; if(aperta){ var b=aperta; chiudi(); b.focus(); } chiudiMenu(); chiudiFoglio(true); chiudiFiltri(); });

  /* le carte sopra la casa (pagina Progettazione) */
  var v=document.getElementById('v'), so=document.getElementById('sovra');
  if(v&&so){ var agg=function(){ so.style.setProperty('--v', v.value/100); }; v.addEventListener('input',agg); agg(); }
})();
