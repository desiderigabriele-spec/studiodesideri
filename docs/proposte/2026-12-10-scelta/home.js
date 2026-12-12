/* Studio Desideri · movimento delle sezioni della home (12 dicembre 2026). Scritto per questo sito, nessuna libreria.
   - le cose entrano quando arrivano nello schermo (IntersectionObserver);
   - i titoli salgono parola per parola; il testo della Tav. 02 si accende mentre scorri;
   - la storia in quattro quadri (Tav. 02) e il percorso della rete (Compro, Vendo, Ristrutturo);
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


  /* La rete: il percorso. Tre schede (Compro, Vendo, Ristrutturo); con le frecce si passa dall'una all'altra. */
  document.querySelectorAll('[data-percorso]').forEach(function(w){
    var tab = [].slice.call(w.querySelectorAll('[role="tab"]'));
    function scegli(t, fuoco){
      tab.forEach(function(x){
        var si = x === t; x.setAttribute('aria-selected', si ? 'true' : 'false'); x.tabIndex = si ? 0 : -1;
        document.getElementById(x.getAttribute('aria-controls')).hidden = !si;
      });
      if(fuoco) t.focus();
    }
    tab.forEach(function(t, i){
      t.addEventListener('click', function(){ scegli(t); });
      t.addEventListener('keydown', function(e){
        var k = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0; if(!k) return;
        e.preventDefault(); scegli(tab[(i + k + tab.length) % tab.length], true);
      });
    });
  });

  /* le carte «Compro all'asta» e «Ho ereditato» aprono la loro domanda */
  function apriDomanda(){
    if(!/^#d-/.test(location.hash)) return;
    var d = document.getElementById(location.hash.slice(1)); if(d && d.tagName === 'DETAILS'){ d.open = true; d.classList.add('visto'); }
  }
  addEventListener('hashchange', apriDomanda); apriDomanda();


  function num(n, d){ return n.toLocaleString('it-IT', {maximumFractionDigits: d || 0, useGrouping: 'always'}); }
  function premi(b){ b.parentNode.querySelectorAll('button').forEach(function(x){ x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); }); }
  function rinnova(r){ r.classList.remove('cambia'); void r.offsetWidth; r.classList.add('cambia'); }

  /* Progettazione, Tav. 02: tre domande, una risposta. Domande e risposte stanno nella pagina (albero-dati). */
  document.querySelectorAll('[data-albero]').forEach(function(w){
    var D = JSON.parse(document.getElementById('albero-dati').textContent);
    var q = w.querySelector('[data-q]'), ris = w.querySelector('[data-ris]'), o = w.querySelector('[data-out]'), ri = w.querySelector('[data-ricomincia]'), ps = w.querySelector('[data-pass]'), n = 0;
    function p(c, t){ var e = document.createElement('p'); e.className = c; e.textContent = t; return e; }
    function vai(k, fuoco){
      if(k.charAt(0) === '='){
        var r = D.risposte[k.slice(1)]; q.textContent = ''; ris.innerHTML = ''; ps.textContent = 'La risposta';
        o.innerHTML = ''; o.hidden = false; o.append(p('pt-t', r[0]), p('pt-d', r[1]));
        if(r[2]){ var f = p('pt-f', 'Fonte: '), a = document.createElement('a'); a.href = r[3]; a.textContent = r[2]; f.append(a); o.append(f); }
        o.append(p('pt-f', D.catasto)); o.classList.add('pieno'); rinnova(o); ri.hidden = false; ri.focus(); return;
      }
      n++; ps.textContent = 'Domanda ' + n; q.textContent = D.domande[k][0]; ris.innerHTML = ''; o.hidden = true; ri.hidden = n === 1;
      D.domande[k][1].forEach(function(s){ var b = document.createElement('button'); b.type = 'button'; b.textContent = s[0]; b.dataset.va = s[1]; ris.append(b); });
      if(fuoco) ris.querySelector('button').focus();
      rinnova(w.querySelector('.alb-r'));
    }
    ris.addEventListener('click', function(e){ var b = e.target.closest('button'); if(b) vai(b.dataset.va, true); });
    ri.addEventListener('click', function(){ n = 0; vai('a', true); });
  });

  /* Progettazione, Tav. 03: lo scarto tollerato in due tocchi (DL 69/2024; dopo il 24 maggio 2024 resta il 2%) */
  document.querySelectorAll('[data-toll2]').forEach(function(w){
    function calc(){
      var qq = w.querySelector('[data-g="q"] [aria-pressed="true"]').dataset.v, b = w.querySelector('[data-g="m"] [aria-pressed="true"]');
      var s = +b.dataset.v, m = b.textContent.replace(/^./, function(c){ return c.toLowerCase(); }), pc = qq === 'dopo' ? 2 : s;
      w.querySelector('[data-pc]').textContent = (qq === 'boh' ? 'fino al ' : '') + pc;
      w.querySelector('[data-tp]').textContent = 'Per una casa ' + (/^da /.test(m) ? m : 'di ' + m) + (qq === 'dopo' ? ', lavori dopo il 24 maggio 2024' : qq === 'boh' ? ', data dei lavori da trovare' : ', lavori entro il 24 maggio 2024');
      w.querySelector('[data-td]').textContent = qq === 'dopo' ? 'di scarto, uguale per tutte le case, su altezza, distanze, cubatura e superficie.' :
        qq === 'boh' ? 'se i lavori sono di prima del 24 maggio 2024; se sono dopo, il 2%. La data la troviamo noi nelle pratiche del Comune.' :
        'di scarto tollerato su altezza, distanze, cubatura e superficie.';
      rinnova(w.querySelector('.tl-r'));
    }
    w.addEventListener('click', function(e){ var b = e.target.closest('[data-g] button'); if(!b) return; premi(b); calc(); });
    calc();
  });

  /* Progettazione, Tav. 06: cosa ti serve, quanto costa */
  document.querySelectorAll('[data-prezzi]').forEach(function(w){
    var r = w.parentNode.querySelector('.pz-r');
    w.addEventListener('click', function(e){
      var b = e.target.closest('button'); if(!b) return; premi(b);
      r.querySelector('[data-pt]').textContent = b.dataset.t;
      var su = r.querySelector('[data-ps]'); su.firstChild.textContent = b.dataset.s + ' ';
      var pa = r.querySelector('[data-pa]'); pa.textContent = b.dataset.a; pa.hidden = !b.dataset.a;
      rinnova(r);
    });
  });

  /* Progettazione, Tav. 10: il messaggio WhatsApp già scritto (link wa.me con il testo, guida ufficiale di WhatsApp) */
  document.querySelectorAll('[data-msg]').forEach(function(w){
    var t = w.querySelector('[data-msg-t]'), a = w.querySelector('[data-msg-a]'), num = w.dataset.num || '';
    function scrivi(){
      var b = w.querySelector('[data-g="sit"] [aria-pressed="true"]'), m = 'Buongiorno, ' + b.dataset.v + '. Potete aiutarmi?';
      t.textContent = m; a.href = 'https://wa.me/' + num + '?text=' + encodeURIComponent(m); rinnova(t);
    }
    w.addEventListener('click', function(e){ var b = e.target.closest('[data-g] button'); if(!b) return; premi(b); scrivi(); });
    scrivi();
  });

  /* Progettazione, Tav. 04: la detrazione per ristrutturare (Agenzia delle Entrate) */
  /* Tav. 04 · i bonus: i dati arrivano da bonus.json (dentro la pagina). I periodi scaduti spariscono da soli. */
  document.querySelectorAll('[data-bonus]').forEach(function(w){
    var el = document.getElementById('bonus-dati'); if(!el) return;
    var D = JSON.parse(el.textContent), oggi = new Date().toISOString().slice(0, 10);
    var B = D.bonus.map(function(b){ return Object.assign({}, b, {periodi: b.periodi.filter(function(p){ return p.fino >= oggi; })}); })
                   .filter(function(b){ return b.periodi.length; });
    var st = {bn: B.length ? B[0].id : null, casa: 'principale', per: 0};
    var inp = w.querySelector('#spesa'), rg = w.querySelector('.bn-rg'), anni = w.querySelector('[data-bn-anni]'), casa = w.querySelector('[data-bn-casa]');
    var barre = w.querySelectorAll('.bn-b i'), q = function(s){ return w.querySelector(s); };
    w.querySelectorAll('[data-bn]').forEach(function(x){ if(!B.some(function(b){ return b.id === x.dataset.bn; })) x.remove(); });
    if(!B.length){ w.hidden = true; return; }
    function bonus(){ return B.filter(function(b){ return b.id === st.bn; })[0] || B[0]; }
    function quanto(b, p, sp){ var base = p.limite ? Math.min(sp, p.limite) : sp; return base * p[st.casa] / 100; }
    function disegnaAnni(){
      var b = bonus(); anni.innerHTML = '';
      if(st.per >= b.periodi.length) st.per = 0;
      b.periodi.forEach(function(p, i){
        var x = document.createElement('button'); x.type = 'button'; x.textContent = p.etichetta;
        x.setAttribute('aria-pressed', i === st.per ? 'true' : 'false'); x.dataset.per = i; anni.append(x);
      });
      anni.style.gridTemplateColumns = 'repeat(' + Math.min(b.periodi.length, 3) + ',1fr)';
      anni.hidden = b.periodi.length < 2;
      casa.hidden = b.periodi.every(function(p){ return p.principale === p.altre; });
    }
    function calc(){
      var b = bonus(), p = b.periodi[st.per], sp = Math.max(0, +inp.value || 0), d = quanto(b, p, sp), r = b.rate || 10;
      q('[data-bn-nome]').textContent = b.nome + ': ' + p[st.casa] + '% della spesa, circa';
      q('[data-bt]').textContent = num(d) + ' €';
      q('[data-bn-rate]').textContent = r; q('[data-ba]').textContent = num(d / r) + ' €';
      barre.forEach(function(x, i){ x.hidden = i >= r; });
      var dopo = b.periodi[st.per + 1], poi = q('[data-bn-poi]');
      if(dopo){ var d2 = quanto(b, dopo, sp); poi.textContent = d2 < d ? (dopo.etichetta + ': ' + num(d2) + ' €, cioè ' + num(d - d2) + ' € in meno.') : (dopo.etichetta + ': ' + num(d2) + ' €.'); }
      else poi.textContent = '';
      var x = []; if(p.limite && sp > p.limite) x.push('Oltre ' + num(p.limite) + ' € di spesa non si detrae.'); if(b.nota) x.push(b.nota);
      q('[data-bx]').textContent = x.join(' ');
      var f = q('[data-bn-f]'); f.textContent = 'Fonte: ';
      b.fonti.forEach(function(s, i){ if(i) f.append(' · '); var a = document.createElement('a'); a.href = s.url; a.textContent = s.nome; f.append(a); });
      var rr = q('.bn-r'); rr.classList.remove('cambia'); void rr.offsetWidth; rr.classList.add('cambia');
    }
    w.addEventListener('click', function(e){
      var x = e.target.closest('button'); if(!x || !w.contains(x)) return;
      if(x.dataset.bn){ st.bn = x.dataset.bn; st.per = 0; disegnaAnni(); }
      else if(x.dataset.casa) st.casa = x.dataset.casa;
      else if(x.dataset.per) st.per = +x.dataset.per;
      else return;
      x.parentNode.querySelectorAll('button').forEach(function(y){ y.setAttribute('aria-pressed', y === x ? 'true' : 'false'); });
      calc();
    });
    inp.addEventListener('input', function(){ rg.value = inp.value; calc(); });
    rg.addEventListener('input', function(){ inp.value = rg.value; calc(); });
    disegnaAnni(); calc();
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
