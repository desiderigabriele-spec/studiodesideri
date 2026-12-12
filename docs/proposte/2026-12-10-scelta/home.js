/* Studio Desideri · movimento delle sezioni della home (12 dicembre 2026). Scritto per questo sito, nessuna libreria.
   - le cose entrano quando arrivano nello schermo (IntersectionObserver);
   - i titoli salgono parola per parola; il testo della Tav. 02 si accende mentre scorri;
   - le carte si sovrappongono alla casa mentre scorri, finché non tocchi tu il cursore;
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
