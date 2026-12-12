/* Studio Desideri · movimento delle sezioni della home (12 dicembre 2026). Scritto per questo sito, nessuna libreria.
   - le cose entrano quando arrivano nello schermo (IntersectionObserver);
   - i titoli salgono parola per parola; il testo della Tav. 02 si accende mentre scorri;
   - la prova in 30 secondi (Tav. 02) e la casa con i numeri della rete;
   - nella Progettazione: che pratica serve, le tolleranze del Salva Casa, il conto della detrazione;
   - la linea dei passi si riempie; il nastro dei mestieri si muove solo quando scorri tu (niente movimento da solo);
   - le file da scorrere di lato hanno frecce, conteggio e linea di avanzamento; col mouse si possono trascinare.
   Chi ha chiesto meno movimento vede tutto fermo e già al suo posto (la classe «moto» non c'è). */
(function(){
  'use strict';
  window.__hs = true;
  var H = document.documentElement, moto = H.classList.contains('moto');

  /* titoli: ogni parola in una «riga» che la nasconde, così può salire */
  if(moto) document.querySelectorAll('[data-righe]').forEach(function(h){
    var w = 0;
    (function giro(n){
      Array.prototype.slice.call(n.childNodes).forEach(function(c){
        if(c.nodeType === 3){
          var f = document.createDocumentFragment();
          c.textContent.split(/(\s+)/).forEach(function(p){
            if(!p) return;
            if(/^\s+$/.test(p)){ f.appendChild(document.createTextNode(p)); return; }
            var a = document.createElement('span'), b = document.createElement('span');
            a.className = 'pr'; b.textContent = p; b.style.setProperty('--w', w++); a.appendChild(b); f.appendChild(a);
          });
          n.replaceChild(f, c);
        } else if(c.nodeType === 1 && !c.classList.contains('dc')) giro(c);
      });
    })(h);
  });

  /* il testo che si accende: una parola alla volta */
  var accendi = [];
  document.querySelectorAll('[data-accendi]').forEach(function(p){
    var parole = [];
    p.innerHTML = p.textContent.split(/(\s+)/).map(function(x){ return /^\s+$/.test(x) || !x ? x : '<span class="pa">' + x + '</span>'; }).join('');
    p.querySelectorAll('.pa').forEach(function(s){ parole.push(s); });
    accendi.push({el:p, parole:parole});
  });

  /* entrare nello schermo */
  var entra = document.querySelectorAll('[data-entra],[data-righe],.hs .tv');
  if(moto && 'IntersectionObserver' in window){
    var io = new IntersectionObserver(function(es){
      es.forEach(function(e){ if(e.isIntersecting){ e.target.classList.add('visto'); io.unobserve(e.target); } });
    }, {rootMargin:'0px 0px -12% 0px', threshold:.01});
    entra.forEach(function(el){ io.observe(el); });
  } else entra.forEach(function(el){ el.classList.add('visto'); });

  /* prima e dopo */
  document.querySelectorAll('[data-confronto]').forEach(function(c){
    var r = c.querySelector('input'), toccato = false;
    function agg(){ c.style.setProperty('--c', r.value + '%'); }
    r.addEventListener('input', function(e){ if(e.isTrusted) toccato = true; agg(); });
    agg();
    /* un piccolo invito a muoverlo, una volta sola, quando si vede */
    if(moto && 'IntersectionObserver' in window){
      var o = new IntersectionObserver(function(es){
        if(!es[0].isIntersecting) return; o.disconnect();
        var t0 = null;
        function passo(t){
          if(toccato) return; if(t0 === null) t0 = t;
          var k = Math.min(1, (t - t0) / 1600);
          r.value = Math.round(50 + Math.sin(k * Math.PI * 2) * 18 * (1 - k)); agg();
          if(k < 1) requestAnimationFrame(passo);
        }
        setTimeout(function(){ requestAnimationFrame(passo); }, 700);
      }, {threshold:.6});
      o.observe(c);
    }
  });

  /* le file da scorrere di lato */
  document.querySelectorAll('[data-scorre]').forEach(function(s){
    var t = s.querySelector('.sc-t'), li = t.querySelectorAll('li'), n = s.querySelector('.sc-n b'),
        bi = s.querySelector('[data-dir="-1"]'), ba = s.querySelector('[data-dir="1"]'), linea = s.querySelector('.sc-l');
    function passo(){ return li.length > 1 ? li[1].offsetLeft - li[0].offsetLeft : t.clientWidth; }
    function agg(){
      var max = t.scrollWidth - t.clientWidth;
      s.classList.toggle('tutto', max < 4);
      var k = max > 0 ? t.scrollLeft / max : 1, vis = Math.max(1, Math.round(t.clientWidth / passo()));
      var i = Math.min(li.length - 1, Math.round(t.scrollLeft / passo()));
      n.textContent = Math.min(li.length, i + 1);
      linea.style.setProperty('--sp', Math.min(1, (vis + k * (li.length - vis)) / li.length));
      bi.disabled = t.scrollLeft < 4; ba.disabled = t.scrollLeft > max - 4;
    }
    [bi, ba].forEach(function(b){ b.addEventListener('click', function(){
      t.scrollBy({left: passo() * +b.dataset.dir, behavior: moto ? 'smooth' : 'auto'});
    }); });
    t.addEventListener('keydown', function(e){
      if(e.target !== t) return;
      if(e.key === 'ArrowRight'){ e.preventDefault(); ba.click(); }
      if(e.key === 'ArrowLeft'){ e.preventDefault(); bi.click(); }
    });
    t.addEventListener('scroll', function(){ requestAnimationFrame(agg); }, {passive:true});
    window.addEventListener('resize', agg);
    /* trascinare col mouse (sul telefono basta il dito) */
    var giu = null, x0 = 0, l0 = 0, mosso = false;
    t.addEventListener('pointerdown', function(e){
      if(e.pointerType !== 'mouse' || e.button !== 0 || t.scrollWidth <= t.clientWidth) return;
      giu = e.pointerId; x0 = e.clientX; l0 = t.scrollLeft; mosso = false;
    });
    t.addEventListener('pointermove', function(e){
      if(giu !== e.pointerId) return;
      var dx = e.clientX - x0;
      if(!mosso && Math.abs(dx) > 6){ mosso = true; t.classList.add('tira'); t.setPointerCapture(giu); }
      if(mosso) t.scrollLeft = l0 - dx;
    });
    function lascia(){
      if(giu === null) return; giu = null;
      if(mosso){ t.classList.remove('tira'); var p = passo(); t.scrollTo({left: Math.round(t.scrollLeft / p) * p, behavior:'smooth'}); }
    }
    t.addEventListener('pointerup', lascia); t.addEventListener('pointercancel', lascia);
    t.addEventListener('click', function(e){ if(mosso){ e.preventDefault(); e.stopPropagation(); mosso = false; } }, true);
    agg();
  });


  /* Tav. 02: la prova in 30 secondi. Le risposte restano qui: niente viene salvato o mandato. */
  document.querySelectorAll('[data-prova]').forEach(function(pr){
    var ris = pr.querySelector('[data-ris]'), tt = ris.querySelector('.ris-t'), dd = ris.querySelector('.ris-d'), tot = pr.querySelectorAll('.pv').length;
    /* una domanda alla volta: si scorre di lato, con il conteggio e «Indietro» */
    var pv = pr.querySelectorAll('.pv'), ora = 0;
    var bar = document.createElement('div'); bar.className = 'pv-pr';
    bar.innerHTML = '<span aria-live="polite">Domanda <b>1</b> di ' + tot + '</span><span class="barra-p" aria-hidden="true"><i></i></span><button type="button" hidden>Indietro</button>';
    pr.insertBefore(bar, pr.firstChild); pr.classList.add('a-passi');
    var nb = bar.querySelector('b'), ind = bar.querySelector('button'), cont = bar.querySelector('span');
    function vai(k, fuoco){
      ora = k; pr.classList.toggle('fine', k >= tot);
      pv.forEach(function(x, i){ x.classList.toggle('qui', i === k); });
      bar.querySelector('i').style.setProperty('--p', Math.min(k, tot) / tot);
      cont.innerHTML = k >= tot ? 'Fatto: <b>' + tot + '</b> di ' + tot : 'Domanda <b>' + (k + 1) + '</b> di ' + tot;
      ind.hidden = k === 0; ind.textContent = k >= tot ? 'Rifai la prova' : 'Indietro';
      if(fuoco && pv[k]){ var q = pv[k].querySelector('.pv-q'); q.tabIndex = -1; q.focus({preventScroll:true}); }
    }
    ind.addEventListener('click', function(){
      if(ora >= tot){ pr.querySelectorAll('.pv-r button').forEach(function(x){ x.setAttribute('aria-pressed','false'); }); ris.className = 'ris'; tt.textContent = 'Rispondi alle domande.'; vai(0, true); }
      else vai(Math.max(0, ora - 1), true);
    });
    vai(0);
    pr.addEventListener('click', function(e){
      var b = e.target.closest('.pv-r button'); if(!b) return;
      b.parentNode.querySelectorAll('button').forEach(function(x){ x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
      b.closest('.pv').classList.add('fatta');
      var dove = [].indexOf.call(pv, b.closest('.pv'));
      setTimeout(function(){ if(dove === ora) vai(ora + 1, ora + 1 < tot); }, moto ? 380 : 0);
      var v = [].map.call(pr.querySelectorAll('[aria-pressed="true"]'), function(x){ return x.dataset.v; });
      var si = v.indexOf('s') > -1, forse = v.indexOf('?') > -1;
      ris.classList.remove('si', 'forse', 'ok');
      if(si){ ris.classList.add('si'); tt.textContent = 'Conviene controllare la documentazione prima di vendere.'; dd.textContent = 'Ti diciamo cosa serve, quanto tempo e quanto costa. Prima dell’annuncio, quando puoi ancora scegliere.'; }
      else if(forse){ ris.classList.add('forse'); tt.textContent = 'Non saperlo è normale.'; dd.textContent = 'Succede spesso in una casa con tanti anni e tanti lavori. Con il controllo lo sai prima, e decidi tu.'; }
      else if(v.length === tot){ ris.classList.add('ok'); tt.textContent = 'Bene: probabilmente è a posto.'; dd.textContent = 'Questa prova non è un controllo. Prima del compromesso, guardare la documentazione te lo conferma.'; }
      else { tt.textContent = 'Ancora ' + (tot - v.length) + (tot - v.length === 1 ? ' domanda.' : ' domande.'); }
    });
  });

  /* La rete: una casa, tante mani. Il numero toccato e il nome nell'elenco sono lo stesso pulsante. */
  document.querySelectorAll('[data-mani]').forEach(function(m){
    var dati = m.dataset.mani.split('|').map(function(r){ return r.split('~'); }), s = m.querySelector('.mani-s');
    var tutti = m.querySelectorAll('[data-i]');
    m.querySelectorAll('.mp').forEach(function(b, i){ b.style.setProperty('--k', i); });
    function scegli(i){
      tutti.forEach(function(b){ b.setAttribute('aria-pressed', b.dataset.i == i ? 'true' : 'false'); });
      var d = dati[i];
      s.innerHTML = '<p class="ms-n"></p><p class="ms-d"></p><p class="ms-q"><b>Ti serve quando</b> <span></span></p>';
      s.querySelector('.ms-n').textContent = d[0]; s.querySelector('.ms-d').textContent = d[1]; s.querySelector('.ms-q span').textContent = d[2];
      s.classList.remove('cambia'); void s.offsetWidth; s.classList.add('cambia');
    }
    tutti.forEach(function(b){ b.addEventListener('click', function(){ scegli(+b.dataset.i); }); });
  });

  /* le carte «Compro all'asta» e «Ho ereditato» aprono la loro domanda */
  function apriDomanda(){
    if(!/^#d-/.test(location.hash)) return;
    var d = document.getElementById(location.hash.slice(1)); if(d && d.tagName === 'DETAILS'){ d.open = true; d.classList.add('visto'); }
  }
  addEventListener('hashchange', apriDomanda); apriDomanda();


  /* Progettazione, Tav. 02: che pratica serve. Testo e fonte stanno nel pulsante. */
  document.querySelectorAll('[data-pratica]').forEach(function(w){
    var r = w.querySelector('.pt-r');
    w.addEventListener('click', function(e){
      var b = e.target.closest('.pt-l button'); if(!b) return;
      w.querySelectorAll('.pt-l button').forEach(function(x){ x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
      r.innerHTML = '<p class="pt-t"></p><p class="pt-d"></p><p class="pt-f">Fonte: <a></a></p>';
      r.querySelector('.pt-t').textContent = b.dataset.t; r.querySelector('.pt-d').textContent = b.dataset.d;
      var a = r.querySelector('a'); a.textContent = b.dataset.f; a.href = b.dataset.u;
      r.classList.add('pieno'); r.classList.remove('cambia'); void r.offsetWidth; r.classList.add('cambia');
    });
  });

  function num(n, d){ return n.toLocaleString('it-IT', {maximumFractionDigits: d || 0, useGrouping: 'always'}); }

  /* Progettazione, Tav. 03: le tolleranze del Salva Casa (lavori fatti entro il 24 maggio 2024) */
  document.querySelectorAll('[data-toll]').forEach(function(w){
    var n = w.querySelector('input[type=number]'), r = w.querySelector('input[type=range]');
    function soglia(m){ return m > 500 ? 2 : m >= 300 ? 3 : m >= 100 ? 4 : m >= 60 ? 5 : 6; }
    function calc(v){
      var m = Math.max(1, Math.round(+v || 0)), s = soglia(m);
      w.querySelector('[data-mq]').textContent = num(m); w.querySelector('[data-pc]').textContent = s;
      w.querySelector('[data-es]').textContent = num(m * s / 100, 1);
    }
    n.addEventListener('input', function(){ r.value = n.value; calc(n.value); });
    r.addEventListener('input', function(){ n.value = r.value; calc(r.value); });
    calc(n.value);
  });

  /* Progettazione, Tav. 04: la detrazione per ristrutturare (Agenzia delle Entrate) */
  document.querySelectorAll('[data-bonus]').forEach(function(w){
    var st = {casa: 'p', anno: '2026'}, inp = w.querySelector('input');
    var PC = {'2026': {p: 50, a: 36}, '2027': {p: 36, a: 30}};
    function calc(){
      var sp = Math.max(0, +inp.value || 0), base = Math.min(sp, 96000), pc = PC[st.anno][st.casa], d = base * pc / 100;
      w.querySelector('[data-bp]').textContent = pc; w.querySelector('[data-bt]').textContent = num(d) + ' €';
      w.querySelector('[data-ba]').textContent = num(d / 10) + ' €';
      w.querySelector('[data-bx]').textContent = sp > 96000 ? ' Oltre 96.000 € di spesa non si detrae.' : (st.anno === '2026' && st.casa === 'p' ? ' Nel 2027, sulla casa dove abiti, scende al 36%.' : '');
    }
    w.addEventListener('click', function(e){
      var b = e.target.closest('.seg-b button'); if(!b) return;
      var k = b.dataset.casa ? 'casa' : 'anno'; st[k] = b.dataset[k];
      b.parentNode.querySelectorAll('button').forEach(function(x){ x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
      calc();
    });
    inp.addEventListener('input', calc); calc();
  });

  if(!moto) return;

  /* legati allo scorrere della pagina */
  var sovra = document.getElementById('sovra'), v = document.getElementById('v'), mano = false;
  if(v){
    ['pointerdown','keydown','touchstart'].forEach(function(ev){ v.addEventListener(ev, function(){ mano = true; }, {passive:true}); });
    v.value = 0; v.dispatchEvent(new Event('input'));
  }
  var linea = document.querySelector('[data-linea]'), passi = linea ? linea.querySelectorAll('li') : [];
  var nastro = document.querySelector('[data-nastro]'), nin = nastro && nastro.querySelector('.ns-in');

  function quanto(el, da, a){ /* 0 quando la cima dell'elemento è a «da» dello schermo, 1 quando è ad «a» */
    var r = el.getBoundingClientRect(), h = innerHeight;
    return Math.max(0, Math.min(1, (h * da - r.top) / (h * (da - a))));
  }
  function fuori(el){ var r = el.getBoundingClientRect(); return r.bottom < -100 || r.top > innerHeight + 100; }

  var chiesto = false;
  function giro(){
    chiesto = false;
    accendi.forEach(function(a){
      if(fuori(a.el)) return;
      var r = a.el.getBoundingClientRect(), h = innerHeight;
      var k = Math.max(0, Math.min(1, (h * .85 - r.top) / (r.height + h * .35)));
      var quante = Math.round(k * a.parole.length);
      a.parole.forEach(function(p, i){ p.classList.toggle('on', i < quante); });
    });
    if(v && !mano && !fuori(sovra)){
      var k = quanto(sovra, .85, .3);
      v.value = Math.round(k * 100); v.dispatchEvent(new Event('input'));
    }
    if(linea && !fuori(linea)){
      var lr = linea.getBoundingClientRect(), mezzo = innerHeight * .6;
      var p = Math.max(0, Math.min(1, (mezzo - lr.top) / lr.height));
      if(innerWidth >= 896) p = quanto(linea, .85, .35);
      linea.style.setProperty('--p', p);
      passi.forEach(function(li, i){ li.classList.toggle('qui', p >= (i + .15) / passi.length || (p > 0 && i === 0)); });
    }
    if(nin && !fuori(nastro)){
      var r2 = nastro.getBoundingClientRect(), metà = nin.scrollWidth / 2;
      var k2 = (innerHeight - r2.top) / (innerHeight + r2.height);
      nin.style.setProperty('--x', (-k2 * metà * .6) + 'px');
    }
  }
  function chiedi(){ if(!chiesto){ chiesto = true; requestAnimationFrame(giro); } }
  addEventListener('scroll', chiedi, {passive:true});
  addEventListener('resize', chiedi);
  giro();
})();
