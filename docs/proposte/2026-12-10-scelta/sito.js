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

  /* barra in basso (telefono): nella home compare quando «Chiama lo studio» del cartiglio non si vede tutto
     (sopra, sotto la testata fissa, o sotto lo schermo su un telefono basso o in orizzontale),
     così un modo per chiamare c'è sempre; nelle altre pagine c'è sempre */
  var barra=document.querySelector('.barra'), porte=document.querySelector('.cart .tasti .btn, .cart .cc .btn'), apre=document.documentElement.getAttribute('data-apertura');
  if(barra){
    if(porte && 'IntersectionObserver' in window){
      var tt=document.querySelector('.testata'), alto=tt ? Math.round(tt.getBoundingClientRect().height) : 60;
      new IntersectionObserver(function(es){ barra.classList.toggle('su', es[0].intersectionRatio<1); },{threshold:[0,1],rootMargin:'-'+alto+'px 0px 0px 0px'}).observe(porte);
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

  /* ---------------------------------------------------------------- home: filmato d'apertura e video piccoli nei riquadri
     La prima schermata è una tavola: il filmato (circa 6 secondi) gira DENTRO la cornice, sotto il cartiglio,
     e finisce sulla foto che resta lì, uguale, così il passaggio non si vede. Il titolo e i pulsanti si leggono dal primo istante:
     per questo niente «Salta», solo il tasto per fermarlo (WCAG 2.2.2). Non parte con il risparmio dati o con «?film=no».
     Logo, filmato e video piccoli partono sempre allo stesso modo: stesso movimento per tutti, scelta del cliente
     del 15 dicembre 2026; il tasto per fermarli resta.
     Rete lenta: il filmato parte solo quando c'è la prova che arriva in fondo senza fermarsi (vedi «basta»): l'attesa
     dura finché lo scaricamento va avanti, ma non oltre 6 secondi dalla fine del logo; poi resta la foto.
     La scritta e il tasto compaiono solo quando si muove.
     Il formato: AV1, più leggero, solo se il dispositivo lo legge senza fatica (sui telefoni deve farlo l'hardware); altrimenti H.264.
     Con «?film=perche» nell'indirizzo, in basso a sinistra compare perché il filmato non è partito o è finito:
     serve a chi lo prova sul suo telefono o computer per mandarci una foto dello schermo. */
  var box=document.querySelector('[data-film]');
  var pc=function(){ return matchMedia('(min-width:56rem)').matches; };
  /* «?film=perche»: la scritta con il motivo, il formato, il browser, i secondi da quando la pagina è aperta
     e i secondi di filmato già scaricati. Senza «?film=perche» non si crea niente. */
  var perche=/[?&]film=perche/.test(location.search), cartello=null;
  function browser(){
    var u=navigator.userAgent, m, nome='', so='';
    if((m=u.match(/Edg\/(\d+)/))) nome='Edge '+m[1];
    else if((m=u.match(/(?:CriOS|Chrome)\/(\d+)/))) nome='Chrome '+m[1];
    else if((m=u.match(/(?:FxiOS|Firefox)\/(\d+)/))) nome='Firefox '+m[1];
    else if((m=u.match(/Version\/([\d.]+).*Safari/))) nome='Safari '+m[1];
    if(/iPhone|iPad|iPod/.test(u)) so='iPhone/iPad'; else if(/Mac OS X/.test(u)) so=navigator.maxTouchPoints>1?'iPad':'Mac';
    else if(/Android/.test(u)) so='Android'; else if(/Windows/.test(u)) so='Windows'; else if(/Linux/.test(u)) so='Linux';
    return nome ? nome+(so?' · '+so:'') : u.slice(0,60);
  }
  function sec(x){ return (Math.round(x*10)/10).toFixed(1).replace('.',','); }
  /* fin dove è scaricato il filmato, dall'inizio, in secondi di filmato */
  function scaricati(v){ try{ var bf=v.buffered; if(bf.length && bf.start(0)<=0.25) return bf.end(0); }catch(e){} return 0; }
  function scrivi(motivo,v,fmt){
    if(!perche) return;
    if(!cartello){
      cartello=document.createElement('p'); cartello.className='film-perche';
      cartello.style.cssText='position:fixed;left:8px;bottom:8px;z-index:2147483000;margin:0;max-width:calc(100vw - 16px);box-sizing:border-box;'+
        'padding:6px 10px;border-radius:3px;background:#0F1E38;color:#fff;font:400 13px/1.45 var(--testo);white-space:pre-line;overflow-wrap:anywhere;pointer-events:none';
      document.body.appendChild(cartello);
    }
    var d=v && v.duration;
    cartello.textContent='Filmato: '+motivo+'\nFormato: '+(fmt||'—')+'\nBrowser: '+browser()+
      '\nPagina aperta da '+sec(performance.now()/1000)+' s'+
      '\nScaricati: '+(v ? sec(scaricati(v))+' s di filmato'+(d>0 && isFinite(d) ? ' su '+sec(d) : '') : 'niente');
  }
  function formato(v,w,h,ok){
    var AV1='video/mp4; codecs="av01.0.08M.08"', mc=navigator.mediaCapabilities, fatto=false;
    function di(x){ if(!fatto){ fatto=true; ok(x); } }
    if(!v.canPlayType || v.canPlayType(AV1)==='' || !mc || !mc.decodingInfo){ di(false); return; }
    setTimeout(function(){ di(false); },150);
    mc.decodingInfo({type:'file',video:{contentType:AV1,width:w,height:h,bitrate:8000000,framerate:30}}).then(function(r){
      var dito=matchMedia('(pointer: coarse)').matches; di(r.supported && r.smooth && (r.powerEfficient || !dito));
    },function(){ di(false); });
  }
  /* video piccoli nei riquadri: solo sul computer (schermo da 56rem in su), dopo il filmato e solo quando i riquadri si vedono.
     Sul telefono restano le foto ferme: niente traffico in più (scelta del cliente, 10 dicembre 2026).
     Stesso movimento per tutti, scelta del cliente del 15 dicembre 2026; il tasto li ferma */
  function avviaMini(){
    var minis=[].slice.call(document.querySelectorAll('video.mini')), nc=navigator.connection;
    if(!minis.length || (nc && nc.saveData) || !pc()) return;
    var nota=document.querySelector('.mini-n'), btn=nota.querySelector('.mini-f'), fermati=false, visibili=false;
    function aggiorna(){
      minis.forEach(function(v){
        if(visibili && !fermati){ var p=v.play(); if(p && p.catch) p.catch(function(){}); }
        else v.pause();
      });
      btn.setAttribute('aria-label', fermati ? 'Fai partire i video dei riquadri' : 'Ferma i video dei riquadri');
      btn.classList.toggle('fermi', fermati);
    }
    minis.forEach(function(v){ v.preload='auto'; v.addEventListener('playing',function(){ v.parentNode.classList.add('con-video'); nota.hidden=false; }); });
    btn.addEventListener('click',function(){ fermati=!fermati; aggiorna(); });
    if('IntersectionObserver' in window){
      new IntersectionObserver(function(es){ visibili=es[0].isIntersecting; aggiorna(); },{threshold:.2}).observe(document.querySelector('.porte-n'));
    } else { visibili=true; aggiorna(); }
  }
  /* L'apertura della home (scelta dal cliente il 10 dicembre sera):
     1. il logo si disegna al centro su bianco (circa 1,8 s), poi vola al suo posto nella testata (0,7 s);
     2. il filmato a tutto schermo, senza cornice e senza scritte; parte solo quando può arrivare in fondo senza fermarsi;
     3. alla fine (o se il filmato non arriva, o si ferma) la tavola si disegna e salgono titolo, sottotitolo e tasti.
     Il logo e il filmato partono quando arrivi sul sito o ricarichi la pagina; tornando alla home da un'altra pagina
     del sito si vede subito la tavola finita. Il tasto in alto lo fa partire, senza il logo: «Guarda il video» se in questa
     visita il filmato non è mai arrivato in fondo, «Rivedi il video» se l'hai già visto (richiesta del cliente, 15 dicembre 2026).
     Ogni volta che il filmato non parte o finisce, «fine» riceve il motivo (lo mostra «?film=perche»). */
  if(box) (function(){
    var nc0=navigator.connection, filmNo=/[?&]film=no/.test(location.search);
    var pc0=box.closest('.primo-c'), rv=pc0 && pc0.querySelector('.rivedi'), rvT=rv && rv.querySelector('span'), rvG=rv && rv.querySelector('[data-ico="guarda"]'), rvR=rv && rv.querySelector('[data-ico="rivedi"]'), intro=document.getElementById('intro');
    var oriz=matchMedia('(min-width:56rem), (orientation:landscape)').matches, serie=oriz?'orizzontale':'verticale', d=box.querySelector('.didas'), b=d.querySelector('.ferma');
    var img=box.querySelector('picture img'), src=box.querySelector('picture source'), miniPartiti=false;
    function foto(quale){ if(img) img.src='film/'+quale+'-verticale-v8.webp'; if(src) src.srcset='film/'+quale+'-orizzontale-v8.webp'; }
    /* «sd-film-visto» in sessionStorage: il filmato è arrivato in fondo almeno una volta in questa visita */
    function visto(){ try{ return sessionStorage.getItem('sd-film-visto')==='1'; }catch(e){ return false; } }
    function pronto(){
      if(rv){ var v0=visto(); if(rvT) rvT.textContent = v0 ? 'Rivedi il video' : 'Guarda il video'; if(rvG) rvG.toggleAttribute('hidden',v0); if(rvR) rvR.toggleAttribute('hidden',!v0); /* sulle icone «hidden» è solo un attributo: lo nasconde sito.css */ rv.hidden=false; }
      if(!miniPartiti){ miniPartiti=true; avviaMini(); }
    }
    var nav=performance.getEntriesByType && performance.getEntriesByType('navigation')[0], ricarica=nav && nav.type==='reload';
    var daQui=false; try{ daQui=document.referrer && new URL(document.referrer).origin===location.origin; }catch(e){}
    /* quanto spazio lasciare sotto la tavola: il segno «Scorri» e i due riquadri, misurati davvero */
    var sc=pc0 && pc0.querySelector('.scorri'), pn=pc0 && pc0.querySelector('.porte-n');
    function misura(){ if(sc && pn) pc0.style.setProperty('--sotto', Math.ceil(sc.offsetHeight+pn.offsetHeight)+'px'); }
    misura(); addEventListener('resize',misura);
    var salta = (nc0 && nc0.saveData) ? 'risparmio dati' : filmNo ? 'film=no' : (apre && daQui && !ricarica) ? "arrivi da un'altra pagina" : '';
    /* il tasto in alto fa partire il filmato anche quando all'apertura è stato saltato (risparmio dati, «?film=no», arrivo da un'altra pagina) */
    var b0=null;
    if(rv) rv.addEventListener('click',function(){ b0=rv; scrollTo({top:0,behavior:'smooth'}); filmato(false,true); });
    if(salta){ document.documentElement.classList.remove('intro-on'); pronto(); scrivi(salta); return; }
    /* conLogo: prima il logo che si disegna; dalClic: l'ha chiesto la persona con il tasto in alto */
    function filmato(conLogo,dalClic){
      var v=document.createElement('video'), finito=false, partito=false, chiesto=false, fermate=0, attesa=null, giro=null,
          logoFatto=false, tLogo=0, tSrc=0, tPassi=performance.now(), ultimo=0, fmt='', limite=null;
      if(apre && pc0){ pc0.classList.add('attesa'); foto('inizio'); }
      if(rv) rv.hidden=true;
      v.className='film'; v.muted=true; v.playsInline=true; v.setAttribute('playsinline',''); v.setAttribute('aria-hidden','true');
      v.setAttribute('disablepictureinpicture',''); v.tabIndex=-1;
      /* finché non si muove il filmato è trasparente, non nascosto: Safari mette in pausa i video muti che non si vedono
         («visibility:hidden»), e così non partirebbe mai. Quando si muove si vede di colpo (niente dissolvenza all'inizio) */
      v.style.visibility='visible'; v.style.opacity='0'; v.style.transition='none';
      box.insertBefore(v,d);
      /* il tocco sul tasto sblocca il video: dopo, Safari lo lascia partire anche con «Risparmio energetico»,
         quando il file è pronto (che può essere qualche secondo dopo il tocco) */
      if(dalClic){ try{ var p0=v.play(); if(p0 && p0.catch) p0.catch(function(){}); v.pause(); }catch(e){} }
      function vai(){
        if(finito || chiesto) return; chiesto=true;
        var p=v.play();
        if(p && p.catch) p.catch(function(e){ fine('il browser non lo fa partire da solo ('+((e && e.name) || 'play rifiutato')+')'); });
      }
      v.addEventListener('playing',function(){
        if(finito) return; partito=true;
        v.style.opacity=''; v.classList.add('va'); void v.offsetWidth; v.style.transition='';
        d.classList.add('gira'); b.hidden=false; if(b0===rv) b.focus();
      },{once:true});
      var fine=function(motivo){
        if(finito) return; finito=true; clearTimeout(attesa); clearTimeout(limite); clearInterval(giro);
        if(motivo==='finito normalmente'){ try{ sessionStorage.setItem('sd-film-visto','1'); }catch(e){} }
        scrivi(motivo,v,fmt);
        if(pc0 && pc0.classList.contains('attesa')){ foto('fine'); pc0.classList.remove('attesa'); }
        v.classList.add('via'); d.classList.remove('gira');
        /* se il fuoco era sul tasto (che sparisce), lo portiamo su «Rivedi il video»: chi usa la tastiera non perde il segno */
        var eraQui=document.activeElement===b;
        b.hidden=true; pronto();
        if(eraQui){ (rv||document.querySelector('.cart h1')).focus(); }
        b.onclick=null;
        /* finita la dissolvenza (0,6 s) il filmato smette di scaricarsi: sulle reti lente non ruba banda al resto della pagina */
        setTimeout(function(){ v.removeAttribute('src'); v.load(); if(v.parentNode) v.parentNode.removeChild(v); },800);
      };
      b.onclick=function(){
        if(v.paused){ var p=v.play(); if(p && p.catch) p.catch(function(){}); b.classList.remove('fermo'); b.setAttribute('aria-label','Ferma il filmato'); }
        else { v.pause(); b.classList.add('fermo'); b.setAttribute('aria-label','Fai ripartire il filmato'); }
      };
      b.classList.remove('fermo'); b.setAttribute('aria-label','Ferma il filmato');
      v.addEventListener('ended',function(){ fine('finito normalmente'); });
      v.addEventListener('error',function(){ fine('errore del file'+(v.error && v.error.code ? ' ('+v.error.code+')' : '')); });
      /* a filmato partito: se si ferma ad aspettare il file (tre volte, o per più di 2,5 s), resta la tavola */
      var aspetta=function(e){ if(!partito || finito) return; clearTimeout(attesa);
        if(e.type==='waiting' && v.currentTime>0 && ++fermate>=3){ fine('si fermava'); return; }
        attesa=setTimeout(function(){ if(v.readyState<3 && !v.paused) fine('si fermava'); },2500); };
      v.addEventListener('waiting',aspetta); v.addEventListener('stalled',aspetta);
      v.addEventListener('playing',function(){ clearTimeout(attesa); });
      /* la prova che arriva in fondo senza fermarsi: o il file è tutto scaricato, o, al ritmo tenuto finora
         (secondi di filmato scaricati per ogni secondo passato, da quando è partito lo scaricamento), il resto
         arriva almeno 1 secondo prima che serva, e almeno 1 secondo è già qui. Il ritmo si misura in secondi di filmato,
         non in byte: per questo il resto si conta una volta e mezza (nei nostri file la parte finale pesa fino a 1,5 volte
         l'inizio, al secondo; senza questa riserva a 9 Mbit/s il filmato si fermava un attimo poco prima della fine).
         Non basta «canplaythrough»: su una rete lenta Chrome lo dà troppo presto (a 5 Mbit/s il filmato si fermava a metà),
         Safari a volte troppo tardi */
      function basta(){
        var D=v.duration, s=scaricati(v), t=(performance.now()-tSrc)/1000;
        if(!tSrc || !(D>0) || !isFinite(D)) return false;
        if(s>=D-0.1) return true;
        if(s<1 || t<=0) return false;
        return (D-s)*1.5/(s/t)+1 <= D;
      }
      /* ogni 0,2 s: parte appena c'è la prova; altrimenti aspetta finché lo scaricamento va avanti, ma non oltre
         6 secondi dalla fine del logo (e non oltre 3 secondi senza che arrivi niente): poi resta la tavola */
      function guarda(){
        if(finito) return;
        var ora=performance.now(), s=scaricati(v);
        if(s>ultimo+0.01){ ultimo=s; tPassi=ora; }
        if(logoFatto && !partito){
          if(!chiesto && basta()) vai();
          else if(ora-tLogo>=6000){ fine(chiesto ? 'il browser non lo fa partire da solo (play senza risposta)' : 'non arrivato in tempo'); return; }
          else if(!chiesto && ora-Math.max(tLogo,tPassi)>=3000){ fine('non arrivato in tempo'); return; }
        }
        scrivi(partito ? 'sta girando' : 'aspetto il file', v, fmt);
      }
      giro=setInterval(guarda,200);
      v.addEventListener('progress',guarda); v.addEventListener('loadedmetadata',guarda);
      function dopoLogo(){ logoFatto=true; tLogo=performance.now(); guarda(); limite=setTimeout(guarda,6000); }
      if(conLogo) logo(dopoLogo); else dopoLogo();
      formato(v, oriz?1920:1080, oriz?1080:1920, function(av1){
        if(finito) return;
        fmt=av1?'AV1':'H.264'; tSrc=performance.now();
        v.src='film/presentazione-'+serie+'-v8-'+(av1?'av1':'h264')+'.mp4'; v.preload='auto'; v.load();
      });
    }
    /* il logo grande: al centro, poi vola dove sta il logo della testata (stesso disegno, stessa proporzione) */
    function logo(poi){
      var meta=document.querySelector('.marchio img');
      if(!intro || !meta){ poi(); return; }
      var il=intro.querySelector('.il');
      document.documentElement.classList.add('intro-on'); intro.hidden=false;
      setTimeout(function(){
        var r=meta.getBoundingClientRect(), q=il.getBoundingClientRect(), s=r.width/q.width;
        intro.classList.add('vola'); il.style.transform='translate('+(r.left-q.left)+'px,'+(r.top-q.top)+'px) scale('+s+')';
        setTimeout(poi,250);
        setTimeout(function(){ document.documentElement.classList.remove('intro-on'); intro.hidden=true; intro.classList.remove('vola'); },720);
      },1900);
    }
    filmato(!!apre);
  })();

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
     Si carica e parte da solo, sempre: stesso movimento per tutti (scelta del cliente,
     15 dicembre 2026). Il pulsante lo ferma e lo fa ripartire (WCAG 2.2.2 «Pausa, stop, nascondi»).
     Ogni 2,5 s cambia la parola che dice la scena. */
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
    v.preload='auto'; v.load(); var p=v.play(); if(p && p.catch) p.catch(function(){ stato(); });
    stato();
  });
})();
