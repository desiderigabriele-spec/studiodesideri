/* Apertura con il logo. Scritto a mano per questo progetto, nessuna libreria.
   Il filmato è illustrativo (vedi docs/CREDITI.md). */
(function(){
  'use strict';
  var d=document, R=d.documentElement, corpo=d.body, SD=window.SD, P=window.PROVA;
  var apertura=d.getElementById('apertura'), film=d.getElementById('filmato'), quadro=d.getElementById('quadro');
  var comando=d.getElementById('comando'), avanza=d.getElementById('avanza'), salta=d.getElementById('salta-film');
  var grande=d.getElementById('logo-grande');
  var giro=null, visto=false, partito=false, pronto=!!SD.eccolo, finito=false, t0=performance.now();
  var volta=0;   /* «volta» cambia a ogni ripartenza: i tempi della volta prima non contano più */
  var NS='http://www.w3.org/2000/svg', LARGO=720.34;      /* larghezza del disegno del logo */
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
  /* Prepara il logo e restituisce la funzione che lo disegna: v va da 0 (niente) a 1 (logo intero).
     Non ci sono tempi fissi: ogni pezzo dipende solo da v, cioè da quanto filmato è arrivato. */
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

  /* Dopo l'apertura la testata prende una riga sotto */
  function testata(){ corpo.classList.toggle('oltre', apertura.getBoundingClientRect().bottom<=72); }
  window.addEventListener('scroll',testata,{passive:true}); testata();

  function passo(){
    giro=null;
    if(!R.classList.contains('via')) return;
    var t=film.duration?film.currentTime/film.duration:0;
    avanza.style.transform='scaleX('+t.toFixed(4)+')';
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
    SD.via=true;
    try{ film.currentTime=0; }catch(e){}
    var p=film.play();
    R.classList.add('via');
    if(p && p.catch) p.catch(function(e){ if(!e || e.name==='NotAllowedError') fine(); });
    if(!giro) giro=requestAnimationFrame(passo);
  }

  /* Il logo è finito nello stesso momento in cui il filmato è pronto: lascia il centro, va nella testata
     e il filmato parte mentre il velo scuro si alza. Nessuna attesa in mezzo. */
  function vai(){
    if(partito) return; partito=true;
    var r=d.querySelector('.testata .marchio').getBoundingClientRect(), w=parseFloat(grande.style.width)||1;
    R.classList.remove('intro'); R.classList.add('vola');
    grande.style.transform='translate('+r.left.toFixed(1)+'px,'+r.top.toFixed(1)+'px) scale('+(r.width/w).toFixed(5)+')';
    var v=volta;
    setTimeout(function(){ if(v===volta || finito){ R.classList.add('arrivato'); R.classList.remove('vola'); } },820);
    setTimeout(function(){ if(v===volta) lancia(); },300);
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

  film.addEventListener('playing',function(){ if(SD.via){ visto=true; setTimeout(SD.ultima,1200); } });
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
     Il disegno segue lo scaricamento vero del filmato (SD.quanto, da 0 a 1: quanto manca perché possa scorrere
     senza fermarsi). Quando il filmato è pronto il disegno si chiude e il logo parte verso la testata.
     Due sole regole di movimento, nessuna durata fissa:
     - il primo tratto parte subito, anche prima che arrivi il primo pezzo di filmato, così si vede che qualcosa succede;
     - la penna non corre mai più di tanto (un logo intero in non meno di 0,9 secondi), se no non si vedrebbe. */
  function inizia(){
    var v=++volta, disegna=penna(), p=0, prima=0;
    t0=performance.now(); partito=false; finito=false;
    comando.textContent='Salta';
    disegna(0);
    /* se dopo 9 secondi non è ancora pronto, si parte lo stesso */
    setTimeout(function(){ if(v===volta) pronto=true; },9000);
    function traccia(ora){
      if(v!==volta || partito || finito) return;
      var dt=prima?Math.min(.05,(ora-prima)/1000):0, s=(ora-t0)/1000, q=SD.quanto?SD.quanto():0; prima=ora;
      if(P.lenta) q=Math.min(q,s/5);                                   /* solo nella prova: rete lenta per finta */
      var meta=pronto?1:Math.max(.9*tra(q,0,1), .1*(1-Math.exp(-s/.6)));   /* il 10% finale si chiude solo quando è pronto davvero */
      var corsa=pronto?1/.9:Math.min(1/.9,(meta-p)*5+.04);
      p=Math.max(p,Math.min(meta,p+Math.max(0,corsa)*dt));      /* non torna mai indietro */
      disegna(p);
      if(p>=1){ vai(); return; }
      requestAnimationFrame(traccia);
    }
    requestAnimationFrame(traccia);
  }
  /* il filmato è pronto: lo dice la parte che lo scarica, più in alto nella pagina */
  SD.quandoPronto=function(){ pronto=true; };
  window.addEventListener('resize',function(){ if(!partito && SD.logoPosto) SD.logoPosto(); });
  if(R.classList.contains('gira')) inizia();

  /* Solo per la prova: rifà l'apertura da capo, senza ricaricare la pagina */
  function riparti(){
    window.scrollTo(0,0);
    SD.via=false; film.pause(); try{ film.currentTime=0; }catch(e){}
    R.classList.remove('via','arrivato','vola'); R.classList.add('gira','intro');
    d.getElementById('prima').src='film/inizio-'+SD.serie()+'-v6.webp';
    avanza.style.transform='scaleX(0)';
    if(!SD.logoPosto) SD.logoPosto=function(){
      var W=window.innerWidth, H=window.innerHeight, w=Math.min(W*.8,620), h=w/2.637;
      grande.style.width=w.toFixed(1)+'px'; grande.style.transform='translate('+((W-w)/2).toFixed(1)+'px,'+((H-h)/2-H*.02).toFixed(1)+'px)';
    };
    SD.logoPosto();
    var gia=film.readyState>2 || !!SD.eccolo;   /* il filmato di solito è già arrivato */
    pronto=gia && !P.lenta;
    inizia();
    var v=volta;
    if(P.lenta) setTimeout(function(){ if(v===volta) pronto=true; },5000);
    else if(!gia) SD.carica().then(function(){ return SD.avvia(); }).catch(function(){});
  }

  /* pannello delle prove: segna la scelta attiva e fa ripartire l'apertura */
  var bottoni=d.querySelectorAll('.prove button');
  function segna(){ [].forEach.call(bottoni,function(b){ b.setAttribute('aria-pressed',String((P.lenta?'lenta':'')===b.getAttribute('data-v'))); }); }
  [].forEach.call(bottoni,function(b){ b.addEventListener('click',function(){
    P.lenta=b.getAttribute('data-v')==='lenta';
    segna(); d.getElementById('prove').open=false; riparti();
  }); });
  segna();
})();
