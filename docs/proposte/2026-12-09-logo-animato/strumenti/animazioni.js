/* Sei varianti del logo che si compone. Ogni variante riceve il logo (svg) e restituisce due funzioni:
   p(v) con v da 0 a 1 = quanto è arrivato; fine() = ultimi pezzi, e dice quanti millisecondi dura.
   Tutto scritto qui, nessuna libreria. */
(function(){
  var NS='http://www.w3.org/2000/svg', W=720.34, d=document;
  var modello=d.getElementById('logo-t'), fermo=matchMedia('(prefers-reduced-motion:reduce)').matches;
  function nuovo(tag,attr,dove){ var e=d.createElementNS(NS,tag); for(var k in attr) e.setAttribute(k,attr[k]); if(dove) dove.appendChild(e); return e; }
  function logo(dove){ var s=modello.content.firstElementChild.cloneNode(true); dove.appendChild(s); return s; }

  /* Divide una scritta (un solo tracciato) nelle sue lettere. I pezzi che si sovrappongono in orizzontale
     (per esempio il buco della D) restano insieme. Ogni lettera sa dov'è il suo centro, da 0 a 1 sulla larghezza del logo. */
  function lettere(svg,cls){
    var p=svg.querySelector('.'+cls), tr=p.getAttribute('transform'), tx=parseFloat((/translate\(([-\d.]+)/.exec(tr)||[0,0])[1]);
    var g=nuovo('g',{'class':cls,transform:tr}); p.parentNode.replaceChild(g,p);
    var pezzi=p.getAttribute('d').split(/(?=M)/).filter(Boolean).map(function(dd){
      var e=nuovo('path',{d:dd},g), b=e.getBBox(); g.removeChild(e); return {d:dd,a:b.x,b:b.x+b.width}; });
    pezzi.sort(function(x,y){ return x.a-y.a; });
    var L=[];
    pezzi.forEach(function(s){ var c=L[L.length-1], sopra=c?Math.min(c.b,s.b)-Math.max(c.a,s.a):-1;
      if(c && sopra>.5*Math.min(c.b-c.a,s.b-s.a)){ c.d+=s.d; c.b=Math.max(c.b,s.b); } else L.push({d:s.d,a:s.a,b:s.b}); });
    return L.map(function(l){ var e=nuovo('path',{d:l.d,style:p.getAttribute('style'),'class':'lt'},g); e.c=((l.a+l.b)/2+tx)/W; return e; });
  }
  /* Prepara il logo: lettere separate e linee pronte a essere tracciate */
  function prepara(svg){
    var r={N:lettere(svg,'l-nome'),S:lettere(svg,'l-studio'),R:lettere(svg,'l-riga'),data:svg.querySelector('.l-data')};
    r.data.classList.add('fd');
    ['tetto','terra','comignolo'].forEach(function(k){ var e=svg.querySelector('.l-'+k); e.setAttribute('pathLength','1'); e.classList.add('ln'); r[k]=e; });
    return r;
  }
  function tra(v,a,b){ return Math.max(a,Math.min(b,v)); }

  var V={
    /* 01. La linea sotto il nome cresce con il caricamento; dove passa, la lettera sale */
    linea:function(svg,st,dopo){
      var r=prepara(svg), su=r.N.concat(r.S);
      su.forEach(function(e){ e.classList.add('giu'); }); r.terra.classList.add('dir');
      return {p:function(v){ r.terra.style.strokeDashoffset=1-v; su.forEach(function(e){ if(v>=e.c) e.classList.add('on'); }); },
        fine:function(){ r.tetto.classList.add('on'); dopo(550,function(){ r.comignolo.classList.add('on'); }); dopo(700,function(){ r.data.classList.add('on'); });
          r.R.forEach(function(e,i){ dopo(850+i*22,function(){ e.classList.add('on'); }); }); return 2000; }};
    },
    /* 02. Le lettere del nome tracciate nel contorno una dopo l'altra, poi piene */
    penna:function(svg,st,dopo){
      var r=prepara(svg), n=r.N.length;
      r.N.forEach(function(e){ e.setAttribute('pathLength','1'); e.classList.add('pen'); }); r.terra.classList.add('dir');
      return {p:function(v){ r.terra.style.strokeDashoffset=1-v;
          r.N.forEach(function(e,i){ var q=tra(v*n-i,0,1); e.style.strokeDashoffset=1-q; if(q>=1) e.classList.add('pieno'); });
          r.S.forEach(function(e,i){ if(v>=.06+i*.05) e.classList.add('on'); }); },
        fine:function(){ r.tetto.classList.add('on'); dopo(550,function(){ r.comignolo.classList.add('on'); }); dopo(700,function(){ r.data.classList.add('on'); });
          r.R.forEach(function(e,i){ dopo(850+i*22,function(){ e.classList.add('on'); }); }); return 2000; }};
    },
    /* 03. Le due falde del tetto partono dai lati e si incontrano in cima a caricamento finito */
    tetto:function(svg,st,dopo){
      var r=prepara(svg), pt=r.tetto.getAttribute('points').trim().split(/\s+/), falde=[pt[0]+' '+pt[1],pt[2]+' '+pt[1]].map(function(p){
        var e=r.tetto.cloneNode(false); e.setAttribute('points',p); e.classList.add('dir'); r.tetto.parentNode.insertBefore(e,r.tetto); return e; });
      r.tetto.parentNode.removeChild(r.tetto);
      r.N.forEach(function(e){ e.classList.add('su'); });
      dopo(60,function(){ r.terra.classList.add('on'); });
      return {p:function(v){ falde.forEach(function(e){ e.style.strokeDashoffset=1-v; });
          r.N.forEach(function(e,i){ if(v>=(i+.5)/r.N.length) e.classList.add('on'); });
          r.S.forEach(function(e,i){ if(v>=.04+i*.04) e.classList.add('on'); }); },
        fine:function(){ r.comignolo.classList.add('on'); dopo(250,function(){ r.data.classList.add('on'); });
          r.R.forEach(function(e,i){ dopo(400+i*22,function(){ e.classList.add('on'); }); }); return 1500; }};
    },
    /* 04. Il logo spento sotto; quello acceso sopra, scoperto da sinistra a destra da un filo rosso */
    livello:function(svg,st){
      var dentro=svg.parentNode; svg.classList.add('spento');
      var box=d.createElement('div'); box.className='acceso'; dentro.appendChild(box); var acceso=logo(box);
      var filo=d.createElement('i'); filo.className='filo'; dentro.appendChild(filo);
      return {p:function(v){ acceso.style.clipPath='inset(-10% '+(100-100*v).toFixed(2)+'% -10% 0)'; filo.style.left=(100*v).toFixed(2)+'%'; },
        fine:function(){ filo.style.opacity=0; return 600; }};
    },
    /* 05. Una linea di misura con il numero, al posto della riga sotto; alla fine arriva la riga */
    quota:function(svg,st,dopo){
      var r=prepara(svg), y=262, g=nuovo('g',{'class':'quota'},svg);
      var l=nuovo('line',{x1:0,y1:y,x2:0,y2:y},g), a=nuovo('line',{x1:-6,y1:y+8,x2:6,y2:y-8},g), b=nuovo('line',{x1:-6,y1:y+8,x2:6,y2:y-8},g);
      var t=nuovo('text',{x:W/2,y:y-12},g);
      r.N.forEach(function(e){ e.classList.add('giu'); });
      dopo(60,function(){ r.terra.classList.add('on'); });
      return {p:function(v){ var x=v*W; l.setAttribute('x2',x); b.setAttribute('transform','translate('+x+' 0)'); t.textContent=Math.round(v*100)+' %';
          r.N.forEach(function(e){ if(v>=e.c) e.classList.add('on'); }); r.S.forEach(function(e,i){ if(v>=.04+i*.04) e.classList.add('on'); }); },
        fine:function(){ dopo(350,function(){ g.style.opacity=0; r.tetto.classList.add('on'); }); dopo(900,function(){ r.comignolo.classList.add('on'); r.data.classList.add('on'); });
          r.R.forEach(function(e,i){ dopo(800+i*22,function(){ e.classList.add('on'); }); }); return 2200; }};
    },
    /* 06. Il logo a strisce orizzontali, dal basso verso l'alto, una da destra e una da sinistra */
    corsi:function(svg){
      var K=10, vb=svg.getAttribute('viewBox').split(/\s+/).map(Number), h=vb[3]/K, defs=nuovo('defs',{}), tutto=nuovo('g',{id:'lg-corsi'},defs), corsi=[];
      while(svg.firstChild) tutto.appendChild(svg.firstChild);
      svg.appendChild(defs);
      for(var k=0;k<K;k++){
        var c=nuovo('clipPath',{id:'corso-'+k},defs); nuovo('rect',{x:vb[0]-60,y:vb[1]+vb[3]-(k+1)*h-.3,width:vb[2]+120,height:h+.6},c);
        var fuori=nuovo('g',{'clip-path':'url(#corso-'+k+')'},svg), g=nuovo('g',{'class':'corso',style:'--dx:'+(k%2?36:-36)+'px'},fuori);
        nuovo('use',{href:'#lg-corsi'},g); corsi.push(g);
      }
      return {p:function(v){ corsi.forEach(function(g,k){ if(v>=(k+1)/K-.001) g.classList.add('on'); }); }, fine:function(){ return 700; }};
    }
  };

  /* Il caricamento finto: quanto è arrivato (0–1) dopo t millisecondi. La rete lenta ogni tanto si ferma. */
  var RETI={veloce:{T:800,k:[[0,0],[1,1]]}, media:{T:3500,k:[[0,0],[.3,.4],[.45,.46],[1,1]]}, lenta:{T:8000,k:[[0,0],[.12,.2],[.3,.26],[.45,.55],[.62,.6],[.8,.82],[1,1]]}};
  var rete='media';
  function arrivato(t){ var R=RETI[rete], x=Math.min(1,t/R.T), k=R.k; for(var i=1;i<k.length;i++) if(x<=k[i][0]) return k[i-1][1]+(k[i][1]-k[i-1][1])*(x-k[i-1][0])/(k[i][0]-k[i-1][0]); return 1; }

  [].forEach.call(d.querySelectorAll('.carta'),function(carta){
    var st=carta.querySelector('.st'), giro=0;
    carta.parti=function(){
      var mio=++giro; st.innerHTML=''; var dentro=d.createElement('div'); dentro.className='dentro'; st.appendChild(dentro);
      var svg=logo(dentro); if(fermo) return;
      function dopo(ms,f){ setTimeout(function(){ if(mio===giro) f(); },ms); }
      var api=V[carta.getAttribute('data-v')](svg,st,dopo), t0=performance.now(), prima=t0, visto=0;
      api.p(0);
      (function passo(ora){
        if(mio!==giro) return;
        /* il segno segue lo scaricamento, ma non corre mai più di tutto il logo in 1,2 secondi */
        visto=Math.min(arrivato(ora-t0), visto+Math.max(0,ora-prima)/1200); prima=ora; api.p(visto);
        if(visto<1) requestAnimationFrame(passo); else api.fine();
      })(t0);
    };
    carta.querySelector('button').addEventListener('click',carta.parti);
  });
  /* ogni variante parte quando arriva sullo schermo */
  var carte=d.querySelectorAll('.carta');
  if('IntersectionObserver' in window){
    var oss=new IntersectionObserver(function(v){ v.forEach(function(x){ x.target.inVista=x.isIntersecting; if(x.isIntersecting && !x.target.partita){ x.target.partita=true; x.target.parti(); } }); },{threshold:.55});
    [].forEach.call(carte,function(c){ oss.observe(c.querySelector('.st')); c.querySelector('.st').parti=c.parti; });
  } else [].forEach.call(carte,function(c){ c.parti(); });
  var tasti=d.querySelectorAll('[data-rete]');
  function segna(){ [].forEach.call(tasti,function(b){ b.setAttribute('aria-pressed',String(b.getAttribute('data-rete')===rete)); }); }
  [].forEach.call(tasti,function(b){ b.addEventListener('click',function(){ rete=b.getAttribute('data-rete'); segna();
    [].forEach.call(carte,function(c){ var s=c.querySelector('.st'); if(s.inVista) c.parti(); }); }); });
  segna();
})();
