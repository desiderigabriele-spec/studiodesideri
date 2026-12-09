/* Apertura con il logo. Scritto a mano per questo progetto, nessuna libreria.
   Il filmato è illustrativo (vedi docs/CREDITI.md). */
(function(){
  'use strict';
  var d=document, R=d.documentElement, SD=window.SD, P=window.PROVA;
  var film=d.getElementById('filmato');
  var comando=d.getElementById('comando'), avanza=d.getElementById('avanza'), salta=d.getElementById('salta-film');
  var grande=d.getElementById('logo-grande');
  var giro=null, visto=false, partito=false, pronto=!!SD.eccolo, finito=false, t0=performance.now();
  var volta=0;   /* «volta» cambia a ogni ripartenza: i tempi della volta prima non contano più */
  var NS='http://www.w3.org/2000/svg', LARGO=720.34, FORMA={{FORMA}};      /* larghezza del disegno del logo */
  var intero=grande.querySelector('svg').outerHTML;       /* il logo com'è, prima di dividerlo in lettere */

  /* ---- Il logo disegnato a penna ----
     Divide una scritta (un solo tracciato) nelle sue lettere. I pezzi che si sovrappongono in orizzontale
     (per esempio il buco della D) restano insieme. Ogni lettera sa dov'è il suo centro, da 0 a 1 sulla larghezza del logo. */
  function nuovo(tag,attr,dove){ var e=d.createElementNS(NS,tag); for(var k in attr) e.setAttribute(k,attr[k]); if(dove) dove.appendChild(e); return e; }
  function lettere(svg,cls){
    var p=svg.querySelector('.'+cls), tr=p.getAttribute('transform'), tx=parseFloat((/translate\(([-\d.]+)/.exec(tr)||[0,0])[1]);
    var g=nuovo('g',{'class':cls,transform:tr}); p.parentNode.replaceChild(g,p);
    var pezzi=p.getAttribute('d').split(/(?=M)/).filter(Boolean).map(function(dd){
      var e=nuovo('path',{d:dd},g), b=e.getBBox(); g.removeChild(e); return {d:dd,a:b.x,b:b.x+b.width}; });
    pezzi.sort(function(x,y){ return x.a-y.a; });
    var L=[];
    pezzi.forEach(function(s){ var c=L[L.length-1], sopra=c?Math.min(c.b,s.b)-Math.max(c.a,s.a):-1;
      if(c && sopra>.5*Math.min(c.b-c.a,s.b-s.a)){ c.d+=s.d; c.b=Math.max(c.b,s.b); } else L.push({d:s.d,a:s.a,b:s.b}); });
    return L.map(function(l){ var e=nuovo('path',{d:l.d,style:p.getAttribute('style'),'class':'lt'},g); e.c=((l.a+l.b)/2+tx)/LARGO; return e; });
  }
  function tra(v,a,b){ return Math.max(a,Math.min(b,v)); }
  /* Prepara il logo e restituisce la funzione che lo disegna: v va da 0 (niente) a 1 (logo intero). */
  function penna(){
    grande.querySelector('svg').outerHTML=intero;
    var svg=grande.querySelector('svg');
    var N=lettere(svg,'l-nome'), S=lettere(svg,'l-studio'), Rg=lettere(svg,'l-riga'), data=svg.querySelector('.l-data'), L={};
    data.classList.add('fd');
    ['tetto','terra','comignolo'].forEach(function(k){ var e=svg.querySelector('.l-'+k); e.setAttribute('pathLength','1'); e.classList.add('ln'); L[k]=e; });
    N.forEach(function(e){ e.setAttribute('pathLength','1'); e.classList.add('pen'); });
    svg.classList.add('pr');
    var n=N.length;
    return function(v){
      L.terra.style.strokeDashoffset=(1-v).toFixed(4);                               /* la linea sotto il nome: da sinistra a destra, per tutto il tempo */
      N.forEach(function(e,i){ var q=tra(v/.85*n-i,0,1); e.style.strokeDashoffset=(1-q).toFixed(4); e.classList.toggle('pieno',q>=1); });   /* DESIDERI, una lettera dopo l'altra */
      S.forEach(function(e,i){ e.classList.toggle('on',v>=.03+i*.04); });            /* STUDIO */
      L.tetto.style.strokeDashoffset=(1-tra((v-.55)/.4,0,1)).toFixed(4);             /* il tetto */
      Rg.forEach(function(e){ e.classList.toggle('on',v>=.5+e.c*.45); });            /* la riga sotto, da sinistra a destra */
      data.classList.toggle('on',v>=.88);                                            /* «dal 1985» */
      L.comignolo.style.strokeDashoffset=(1-tra((v-.9)/.1,0,1)).toFixed(4);          /* il comignolo, per ultimo */
    };
  }

  function passo(){
    giro=null;
    if(!R.classList.contains('via')) return;
    var t=film.duration?film.currentTime/film.duration:0;
    avanza.style.transform='scaleX('+t.toFixed(4)+')';
    /* L'ultima immagine si chiede solo quando non toglie più rete al filmato: quando il filmato è arrivato tutto,
       oppure a due secondi dalla fine. */
    if(film.duration){ var b=film.buffered; if((b.length && b.end(b.length-1)>=film.duration-.1) || film.currentTime>film.duration-2) SD.ultima(); }
    giro=requestAnimationFrame(passo);
  }

  /* Fine (o «Salta»): ultima immagine, poche parole, due pulsanti. Il logo è nella testata. */
  function fine(){
    finito=true; partito=true;
    SD.ultima();
    R.classList.remove('gira','intro','vola','via'); R.classList.add('arrivato');
    film.pause();
    comando.textContent=visto?'Rivedi':'Guarda';
  }

  /* Il filmato parte. Il disegno che si accende sul foglio è dentro il filmato. */
  function lancia(){
    if(finito) return;
    SD.via=true; if(!SD.m.via) SD.m.via=performance.now();
    /* di solito il filmato è già fermo all'inizio: tornare indietro costa un attimo di attesa, si fa solo se serve */
    if(film.currentTime>.2){ try{ film.currentTime=0; }catch(e){} }
    film.playbackRate=1;
    var p=film.play();
    R.classList.add('via');
    if(p && p.catch) p.catch(function(e){ if(!e || e.name==='NotAllowedError') fine(); });
    if(!giro) giro=requestAnimationFrame(passo);
  }

  /* Logo finito e filmato pronto: il filmato parte subito, senza altre attese, e intanto il logo lascia il centro
     e va nella testata mentre il velo scuro si alza. */
  function vai(){
    if(partito) return; partito=true;
    var r=d.querySelector('.testata .marchio').getBoundingClientRect(), w=parseFloat(grande.style.width)||1;
    R.classList.remove('intro'); R.classList.add('vola');
    grande.style.transform='translate('+r.left.toFixed(1)+'px,'+r.top.toFixed(1)+'px) scale('+(r.width/w).toFixed(5)+')';
    var v=volta;
    setTimeout(function(){ if(v===volta || finito){ R.classList.add('arrivato'); R.classList.remove('vola'); } },670);
    lancia();
  }

  /* Rivedere il filmato: il logo resta nella testata */
  function rivedi(){
    finito=false; partito=true; SD.via=true;
    R.classList.add('gira','via','arrivato');
    comando.textContent='Salta';
    avanza.style.transform='scaleX(0)';
    SD.carica().then(function(){ try{ film.currentTime=0; }catch(e){} return SD.avvia(); }).catch(function(e){ if(!e || e.name==='NotAllowedError') fine(); });
    if(!giro) giro=requestAnimationFrame(passo);
  }

  film.addEventListener('playing',function(){ if(SD.via) visto=true; });
  film.addEventListener('ended',function(){ if(SD.via) fine(); });
  /* se un formato leggero non va, si riprova una volta con quello che leggono tutti */
  film.addEventListener('error',function(){
    if(film.getAttribute('data-formato')!=='h264' && R.classList.contains('gira')){
      SD.carica('h264').then(function(){ return SD.avvia(); }).catch(fine);
    } else fine();
  });
  comando.addEventListener('click',function(){
    if(R.classList.contains('gira')) fine();
    else{ window.scrollTo(0,0); rivedi(); }
  });
  salta.addEventListener('click',fine);
  d.addEventListener('keydown',function(e){ if(e.key==='Escape' && R.classList.contains('gira')) fine(); });
  [].forEach.call(d.querySelectorAll('.testata a[href^="#"], .chiusa a'),function(a){ a.addEventListener('click',function(){ if(R.classList.contains('gira')) fine(); }); });

  /* L'apertura con il logo. Serve all'inizio e a ogni ripartenza dal pannello «Prove».
     Due cose separate:
     - il LOGO si disegna con il suo tempo (1,5 secondi), senza fermarsi mai, qualunque sia la rete:
       serve a tenere occupato l'occhio mentre arriva il filmato. Appena il filmato è pronto la penna va al doppio
       (un logo intero in 0,7 secondi), così nessuno aspetta il logo;
     - la LINEA sotto il logo, con il numero da 0 a 100, segue lo scaricamento vero (SD.quanto: quanto manca perché
       il filmato possa scorrere senza fermarsi). Può rallentare o fermarsi, se la rete si ferma. Non torna mai indietro.
     Si parte appena il logo è finito e il filmato è pronto: la linea a quel punto va a 100 da sola. */
  var barra=d.getElementById('carica'), numero=d.getElementById('percento');
  /* solo nella prova: una rete lenta per finta, che si ferma a 20, 40 e 60 */
  function finta(s){
    var T=[[0,0],[1,.2],[1.9,.2],[2.6,.4],[3.4,.4],[4,.6],[4.7,.6],[6,1]];
    for(var i=1;i<T.length;i++) if(s<=T[i][0]) return T[i-1][1]+(T[i][1]-T[i-1][1])*(s-T[i-1][0])/(T[i][0]-T[i-1][0]);
    return 1;
  }
  function inizia(){
    var v=++volta, disegna=penna(), p=0, q=0, linea=0, prima=0, scritto=0;
    t0=performance.now(); partito=false; finito=false;
    comando.textContent='Salta';
    disegna(0); barra.style.transform='scaleX(0)'; numero.textContent='0%';
    /* se dopo 15 secondi il filmato non è ancora pronto non si tiene fermo nessuno: si mostra il testo con l'ultima
       immagine (il filmato si può vedere dopo, con «Guarda»). Solo se mancano meno di 3 secondi si aspetta ancora quel poco. */
    function scade(ancora){
      if(v!==volta || pronto || partito || finito) return;
      if(ancora && SD.manca && SD.manca()<=3){ SD.m.r15='aspettato ancora un attimo'; setTimeout(function(){ scade(false); },3500); }
      else{ SD.m.r15='saltato'; fine(); }
    }
    setTimeout(function(){ scade(true); },15000);
    function traccia(ora){
      if(v!==volta || partito || finito) return;
      var dt=prima?Math.min(.1,(ora-prima)/1000):0, s=(ora-t0)/1000; prima=ora;
      p=Math.min(1,p+dt/(pronto?.7:1.5));
      disegna(p);
      var vero=SD.quanto?SD.quanto():0;
      if(P.lenta) vero=Math.min(vero,finta(s));
      q=Math.max(q,Math.min(.98,vero));                 /* l'ultimo pezzetto si chiude solo quando è pronto davvero */
      var meta=pronto?1:q;
      linea+=(meta-linea)*Math.min(1,dt*(pronto?16:9));  /* la linea raggiunge il valore vero con un movimento morbido */
      if(meta-linea<.004) linea=meta;
      barra.style.transform='scaleX('+linea.toFixed(4)+')';
      var n=Math.round(linea*100); if(n!==scritto){ scritto=n; numero.textContent=n+'%'; }
      if(p>=1 && pronto){ barra.style.transform='scaleX(1)'; numero.textContent='100%'; vai(); return; }
      requestAnimationFrame(traccia);
    }
    requestAnimationFrame(traccia);
  }
  /* il filmato è pronto: lo dice la parte che lo scarica, più in alto nella pagina */
  SD.quandoPronto=function(){ pronto=true; };
  window.addEventListener('resize',function(){ if(!partito && SD.logoPosto) SD.logoPosto(); });
  if(R.classList.contains('gira')) inizia();
  /* il telefono non lascia partire i filmati da soli (per esempio in risparmio energetico): niente attesa,
     si mostra subito il testo e il filmato si vede con «Guarda» */
  if(SD.primo) SD.primo.catch(function(e){ if(e && e.name==='NotAllowedError' && !partito){ SD.m.no='il telefono non fa partire i filmati da soli'; fine(); } });

  /* Solo per la prova: rifà l'apertura da capo, senza ricaricare la pagina */
  function riparti(){
    window.scrollTo(0,0);
    SD.via=false; film.pause(); film.playbackRate=1; try{ film.currentTime=0; }catch(e){}
    R.classList.remove('via','arrivato','vola'); R.classList.add('gira','intro');
    d.getElementById('prima').src='film/inizio-'+SD.serie()+'-v7.webp';
    avanza.style.transform='scaleX(0)';
    if(!SD.logoPosto) SD.logoPosto=function(){
      var W=window.innerWidth, H=window.innerHeight, w=Math.min(W*.8,620), h=w/FORMA;
      grande.style.width=w.toFixed(1)+'px'; grande.style.transform='translate('+((W-w)/2).toFixed(1)+'px,'+((H-h)/2-H*.03).toFixed(1)+'px)';
    };
    SD.logoPosto();
    var gia=film.readyState>2 || !!SD.eccolo;   /* il filmato di solito è già arrivato */
    pronto=gia && !P.lenta;
    inizia();
    var v=volta;
    if(P.lenta) setTimeout(function(){ if(v===volta) pronto=true; },P.lenta*1000);
    else if(!gia) SD.carica().then(function(){ return SD.avvia(); }).catch(function(){});
  }

  /* Solo per la prova: i tempi veri di questa apertura, su questo dispositivo, da mandare a chi fa il sito.
     I secondi si contano dall'apertura della pagina. */
  function misura(){
    var m=SD.m, cn=navigator.connection, u=navigator.userAgent;
    function sec(x){ return (x/1000).toFixed(1).replace('.',',')+' secondi'; }
    var chi=(/iPhone|iPad|Android|Macintosh|Windows|Linux/.exec(u)||['?'])[0]+' '+((/(?:OS|Android|Version)[ \/]([\d_.]+)/.exec(u)||[0,''])[1])+' '+
      ((/CriOS|FxiOS|EdgA?|SamsungBrowser|Firefox|Chrome|Safari/.exec(u)||['?'])[0]);
    return ['filmato '+(film.getAttribute('data-formato')||'?')+' '+(SD.livello?'media':'alta')+' '+SD.serie(),
      m.pronto?'pronto dopo '+sec(m.pronto):'non ancora pronto', m.via?'partito dopo '+sec(m.via):'non partito',
      'fermate a metà '+(m.ferme||0), m.media?'passato alla media':'', m.no||'', m.r15?'regola dei 15 secondi: '+m.r15:'',
      m.mb?'rete misurata '+(m.mb*8).toFixed(1).replace('.',',')+' megabit':'',
      cn?'il browser dice '+(cn.effectiveType||'?')+' '+(cn.downlink||'?')+' megabit':'', chi.replace(/\s+/g,' ').trim(),
      window.innerWidth+'×'+window.innerHeight].filter(Boolean).join(' · ');
  }

  /* pannello delle prove (è in fondo alla pagina, questo pezzo arriva prima): segna la scelta attiva e fa ripartire l'apertura */
  function pannello(){
    var bottoni=d.querySelectorAll('.prove .scelte button'), prove=d.getElementById('prove'), testo=d.getElementById('misura'), copia=d.getElementById('copia');
    function segna(){ [].forEach.call(bottoni,function(b){ b.setAttribute('aria-pressed',String((P.lenta?'lenta':'')===b.getAttribute('data-v'))); }); }
    [].forEach.call(bottoni,function(b){ b.addEventListener('click',function(){
      P.lenta=b.getAttribute('data-v')==='lenta'?6:0;
      segna(); prove.open=false; riparti();
    }); });
    segna();
    prove.addEventListener('toggle',function(){ if(prove.open) testo.textContent=misura(); });
    copia.addEventListener('click',function(){
      var t='Misura Studio Desideri: '+misura();
      function fatto(){ copia.textContent='Copiata'; setTimeout(function(){ copia.textContent='Copia la misura'; },1600); }
      function amano(){ var r=d.createRange(); r.selectNodeContents(testo); var g=window.getSelection(); g.removeAllRanges(); g.addRange(r);
        try{ if(d.execCommand('copy')) fatto(); else copia.textContent='Tieni premuto sul testo per copiarlo'; }catch(e){ copia.textContent='Tieni premuto sul testo per copiarlo'; } }
      if(navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(t).then(fatto,amano); else amano();
    });
  }
  if(d.readyState==='loading') d.addEventListener('DOMContentLoaded',pannello); else pannello();
})();
