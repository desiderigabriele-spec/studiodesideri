/* Apertura con il logo. Scritto a mano per questo progetto, nessuna libreria.
   Il filmato è illustrativo (vedi docs/CREDITI.md). */
(function(){
  'use strict';
  var d=document, R=d.documentElement, corpo=d.body, SD=window.SD, P=window.PROVA;
  var apertura=d.getElementById('apertura'), film=d.getElementById('filmato'), quadro=d.getElementById('quadro');
  var comando=d.getElementById('comando'), avanza=d.getElementById('avanza'), salta=d.getElementById('salta-film');
  var grande=d.getElementById('logo-grande');
  var giro=null, visto=false, partito=false, pronto=!!SD.eccolo, disegnato=false, finito=false, t0=performance.now();
  var volta=0, linea=null;   /* «volta» cambia a ogni ripartenza: i tempi della volta prima non contano più */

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

  /* Il filmato parte. Il disegno che si accende e si alza dal foglio è dentro il filmato. */
  function lancia(){
    if(finito) return;
    SD.via=true;
    try{ film.currentTime=0; }catch(e){}
    var p=film.play();
    R.classList.add('via');
    if(p && p.catch) p.catch(function(e){ if(!e || e.name==='NotAllowedError') fine(); });
    if(!giro) giro=requestAnimationFrame(passo);
  }

  /* Il logo lascia il centro e va nella testata; poi parte il filmato.
     Partenza A: il filmato parte quando il logo è quasi arrivato. Partenza B: parte subito, mentre il logo vola. */
  function vai(){
    if(partito) return; partito=true;
    var b=P.modo==='b';
    var r=d.querySelector('.testata .marchio').getBoundingClientRect(), w=parseFloat(grande.style.width)||1;
    R.classList.remove('intro'); R.classList.add('vola');
    grande.style.transform='translate('+r.left.toFixed(1)+'px,'+r.top.toFixed(1)+'px) scale('+(r.width/w).toFixed(5)+')';
    var v=volta;
    setTimeout(function(){ if(v===volta || finito){ R.classList.add('arrivato'); R.classList.remove('vola'); } },820);
    setTimeout(function(){ if(v===volta) lancia(); },b?120:650);
  }
  function prova(){ if(pronto && disegnato && !partito) vai(); }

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

  /* L'apertura con il logo: tempi di attesa e linea di caricamento. Serve all'inizio e a ogni ripartenza dal pannello «Prove». */
  function inizia(){
    var v=++volta;
    t0=performance.now(); partito=false; finito=false; disegnato=false;
    comando.textContent='Salta';
    /* il logo ha finito di disegnarsi (nella partenza B basta che si sia visto) */
    setTimeout(function(){ if(v===volta){ disegnato=true; prova(); } }, P.modo==='b'?900:1900);
    /* se dopo 9 secondi non è ancora pronto, si parte lo stesso */
    setTimeout(function(){ if(v===volta){ pronto=true; prova(); } },9000);
    /* la linea sotto il logo: quanto filmato è arrivato */
    clearInterval(linea);
    linea=setInterval(function(){
      if(partito || v!==volta){ clearInterval(linea); return; }
      var c=d.getElementById('carica'), b=film.buffered, f=0;
      if(film.duration && b.length) f=b.end(b.length-1)/film.duration;
      if(P.lenta) f=Math.min(f,(performance.now()-t0)/5000);
      else if(pronto) f=1;
      if(c) c.style.transform='scaleX('+Math.max(.03,Math.min(1,f)).toFixed(3)+')';
    },150);
  }
  /* il filmato è pronto: lo dice la parte che lo scarica, più in alto nella pagina */
  SD.quandoPronto=function(){ pronto=true; prova(); };
  window.addEventListener('resize',function(){ if(!partito && SD.logoPosto) SD.logoPosto(); });
  if(R.classList.contains('gira')) inizia();

  /* Solo per la prova: rifà l'apertura da capo, senza ricaricare la pagina */
  function riparti(){
    window.scrollTo(0,0);
    SD.via=false; film.pause(); try{ film.currentTime=0; }catch(e){}
    R.classList.remove('via','arrivato','vola'); R.classList.add('gira','intro');
    d.getElementById('prima').src='film/inizio-'+SD.serie()+'-v5.webp';
    avanza.style.transform='scaleX(0)';
    grande.innerHTML=grande.innerHTML;      /* il logo si ridisegna */
    if(!SD.logoPosto) SD.logoPosto=function(){
      var W=window.innerWidth, H=window.innerHeight, w=Math.min(W*.8,620), h=w/2.637;
      grande.style.width=w.toFixed(1)+'px'; grande.style.transform='translate('+((W-w)/2).toFixed(1)+'px,'+((H-h)/2-H*.02).toFixed(1)+'px)';
    };
    SD.logoPosto();
    var gia=film.readyState>2 || !!SD.eccolo;   /* il filmato di solito è già arrivato */
    pronto=gia && !P.lenta;
    inizia();
    var v=volta;
    if(P.lenta) setTimeout(function(){ if(v===volta){ pronto=true; prova(); } },5000);
    else if(!gia) SD.carica().then(function(){ return SD.avvia(); }).catch(function(){});
  }

  /* pannello delle prove: segna la scelta attiva. «Come parte» e «Rete» fanno ripartire l'apertura;
     «Sfondo» e «Riga» cambiano la pagina sul posto e lasciano il pannello aperto, per confrontare in fretta. */
  var bottoni=d.querySelectorAll('.prove button, .tono'), RE=d.querySelectorAll('.re');
  [].forEach.call(RE,function(e){ e.setAttribute('data-re',e.textContent); });
  function adesso(k){ return k==='modo'?P.modo:k==='rete'?(P.lenta?'lenta':''):k==='fondo'?String(P.fondo):(P.immo?'immo':''); }
  function segna(){
    [].forEach.call(bottoni,function(b){ b.setAttribute('aria-pressed',String(adesso(b.getAttribute('data-k'))===b.getAttribute('data-v'))); });
    /* le parole nei testi e la voce del logo seguono la riga scelta */
    [].forEach.call(RE,function(e){ var t=e.getAttribute('data-re'); e.textContent=P.immo?(t.charAt(0)==='R'?'Immobiliare':'immobiliare'):t; });
    [].forEach.call(d.querySelectorAll('svg.logo[aria-label]'),function(s){ s.setAttribute('aria-label','Studio Desideri, geometri, '+(P.immo?'immobiliare':'real estate')+' e partner, dal 1985'); });
  }
  [].forEach.call(bottoni,function(b){ b.addEventListener('click',function(){
    var k=b.getAttribute('data-k'), v=b.getAttribute('data-v');
    if(k==='fondo'||k==='riga'){ if(k==='fondo') P.fondo=+v; else P.immo=v==='immo'; P.tinta(); segna(); return; }
    if(k==='modo') P.modo=v; else P.lenta=v==='lenta';
    segna(); d.getElementById('prove').open=false; riparti();
  }); });
  segna();
})();
