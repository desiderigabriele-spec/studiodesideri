/* Apertura con il logo. Scritto a mano per questo progetto, nessuna libreria.
   Il filmato è illustrativo (vedi docs/CREDITI.md). */
(function(){
  'use strict';
  var d=document, R=d.documentElement, corpo=d.body, SD=window.SD, P=window.PROVA;
  var apertura=d.getElementById('apertura'), film=d.getElementById('filmato'), quadro=d.getElementById('quadro');
  var comando=d.getElementById('comando'), avanza=d.getElementById('avanza'), salta=d.getElementById('salta-film');
  var disegno=d.getElementById('disegno'), grande=d.getElementById('logo-grande');
  var giro=null, visto=false, partito=false, pronto=!!SD.eccolo, disegnato=false, finito=false, t0=performance.now();
  var volta=0, linea=null;   /* «volta» cambia a ogni ripartenza: i tempi della volta prima non contano più */

  /* Dove stanno pianta e facciata nel primo fotogramma (in pixel del fotogramma) e dove devono arrivare:
     la pianta sul punto del terreno dove nasceranno le fondamenta, la facciata in piedi lì sopra. */
  var QUADRI={{QUADRI}};
  var META={
    orizzontale:{w:1920,h:1080,px:.38, fa:[800,455,1.5], pi:[800,640,1.45]},
    verticale:{w:1080,h:1920,px:.5, fa:[490,880,1.6], pi:[490,1120,1.3]}
  };
  function metti(){
    if(partito) return;
    var s=SD.serie(), m=META[s], q=QUADRI[s], r=quadro.getBoundingClientRect(), k=Math.max(r.width/m.w,r.height/m.h);
    disegno.style.width=m.w+'px'; disegno.style.height=m.h+'px';
    disegno.style.transform='translate('+((r.width-m.w*k)*m.px).toFixed(1)+'px,'+((r.height-m.h*k)*.5).toFixed(1)+'px) scale('+k.toFixed(5)+')';
    [['d-pi','pianta'],['d-fa','facciata']].forEach(function(c){
      var e=d.getElementById(c[0]), b=q[c[1]], nome='img/linee-'+s+'-'+c[1]+'.png';
      e.style.left=b[0]+'px'; e.style.top=b[1]+'px'; e.style.width=b[2]+'px'; e.style.height=b[3]+'px';
      if(e.getAttribute('src')!==nome) e.src=nome;
    });
    function verso(b,a,giu){ return 'translate('+(a[0]-b[0]-b[2]/2)+'px,'+(a[1]-b[1]-b[3]/2)+'px) '+(giu?'perspective(900px) rotateX(62deg) ':'')+'scale('+a[2]+')'; }
    apertura.style.setProperty('--verso-fa',verso(q.facciata,m.fa,false));
    apertura.style.setProperty('--verso-pi',verso(q.pianta,m.pi,true));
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
    apertura.classList.remove('accende','alza','svanisce');
    film.pause();
    comando.textContent=visto?'Rivedi':'Guarda';
  }

  /* Il filmato parte e il disegno si alza dal foglio */
  function lancia(){
    if(finito) return;
    SD.via=true;
    try{ film.currentTime=0; }catch(e){}
    var p=film.play();
    R.classList.add('via'); apertura.classList.add('alza');
    var v=volta; setTimeout(function(){ if(v===volta && !finito) apertura.classList.add('svanisce'); },60);
    if(p && p.catch) p.catch(function(e){ if(!e || e.name==='NotAllowedError') fine(); });
    if(!giro) giro=requestAnimationFrame(passo);
  }

  /* Il logo lascia il centro e va nella testata; intanto il foglio si accende */
  function vai(){
    if(partito) return; partito=true;
    var b=P.modo==='b', acc=b?300:700;
    apertura.style.setProperty('--acc',acc+'ms');
    var r=d.querySelector('.testata .marchio').getBoundingClientRect(), w=parseFloat(grande.style.width)||1;
    R.classList.remove('intro'); R.classList.add('vola');
    grande.style.transform='translate('+r.left.toFixed(1)+'px,'+r.top.toFixed(1)+'px) scale('+(r.width/w).toFixed(5)+')';
    var v=volta;
    setTimeout(function(){ if(v===volta || finito){ R.classList.add('arrivato'); R.classList.remove('vola'); } },820);
    if(b){ apertura.classList.add('accende'); setTimeout(function(){ if(v===volta) lancia(); },120); }
    else{
      setTimeout(function(){ if(v===volta && !finito) apertura.classList.add('accende'); },450);
      setTimeout(function(){ if(v===volta) lancia(); },450+acc*1.35+350);
    }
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
    metti();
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
  window.addEventListener('resize',function(){ metti(); if(!partito && SD.logoPosto) SD.logoPosto(); });
  if(R.classList.contains('gira')) inizia();

  /* Solo per la prova: rifà l'apertura da capo, senza ricaricare la pagina */
  function riparti(){
    window.scrollTo(0,0);
    SD.via=false; film.pause(); try{ film.currentTime=0; }catch(e){}
    apertura.classList.remove('accende','alza','svanisce');
    R.classList.remove('via','arrivato','vola'); R.classList.add('gira','intro');
    d.getElementById('prima').src='film/inizio-'+SD.serie()+'-v4.webp';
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

  /* pannello delle prove: segna la scelta attiva e fa ripartire l'apertura */
  var bottoni=d.querySelectorAll('.prove button');
  function segna(){ [].forEach.call(bottoni,function(b){ var k=b.getAttribute('data-k'), v=b.getAttribute('data-v'); b.setAttribute('aria-pressed',String(k==='modo'?P.modo===v:(P.lenta?'lenta':'')===v)); }); }
  [].forEach.call(bottoni,function(b){ b.addEventListener('click',function(){
    var k=b.getAttribute('data-k'), v=b.getAttribute('data-v');
    if(k==='modo') P.modo=v; else P.lenta=v==='lenta';
    segna(); d.getElementById('prove').open=false; riparti();
  }); });
  segna();
})();
