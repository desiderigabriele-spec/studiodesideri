/* Studio Desideri · due strade: Immobiliare e Progettazione.
   Una sola logica per le tre varianti:
   - ogni pulsante o link con data-vai="imm" o "pro" porta a quella parte;
   - la parte scelta si vede, l'altra si nasconde; i pulsanti del cambio segnano quella attiva (aria-current);
   - l'indirizzo cambia in #immobiliare o #progettazione, così si può tornare indietro e mandare il link;
   - la barra in basso compare quando l'apertura è passata.
   Nel sito vero le due parti saranno due pagine con un indirizzo ciascuno: qui cambiano sul posto, per la prova.
   La variante può mettere window.GIRA = funzione di animazione (la usa «Fronte e retro»). */
(function(){
  var NOMI={imm:'immobiliare',pro:'progettazione'}, DA={immobiliare:'imm',progettazione:'pro'};
  var CHIAMA={imm:"Chiama l'agenzia",pro:'Chiama lo studio','':'Chiama lo studio'};
  var calmo=window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var ora='';
  var corpo=document.body;

  function mostra(l){
    ora=l;
    corpo.dataset.lato=l||'';
    document.querySelectorAll('.lato').forEach(function(s){ s.hidden = s.dataset.lato!==l; });
    var b=document.getElementById('bivio'); if(b) b.hidden = !!l;
    document.querySelectorAll('[data-vai]').forEach(function(a){
      if(a.closest('.cambio') && !a.hasAttribute('data-gira')){ if(a.dataset.vai===l) a.setAttribute('aria-current','page'); else a.removeAttribute('aria-current'); }
    });
    document.querySelectorAll('.cambio').forEach(function(c){ c.dataset.pos = l || ''; });
    document.querySelectorAll('[data-chiama]').forEach(function(x){ x.textContent = CHIAMA[l]; });
    document.querySelectorAll('[data-altro]').forEach(function(x){ x.textContent = l==='pro' ? 'Immobiliare' : 'Progettazione'; });
    document.querySelectorAll('[data-gira]').forEach(function(x){ x.dataset.vai = l==='pro' ? 'imm' : 'pro'; x.setAttribute('href', '#'+NOMI[x.dataset.vai]); x.hidden=!l; });
  }

  function vai(l, comeCambio){
    if(l===ora){ salta(); return; }
    var fai=function(){ mostra(l); salta(); };
    if(!calmo && document.startViewTransition){
      var t = (window.GIRA && comeCambio) ? window.GIRA(fai) : document.startViewTransition(fai);
      if(t && t.finished) t.finished.then(fuoco); else fuoco();
    } else { fai(); fuoco(); }
  }
  function salta(){
    var lato=document.querySelector('.lato:not([hidden])'); if(!lato) return;
    var h=(document.querySelector('.testata')||{}).offsetHeight||0;
    window.scrollTo(0, lato.getBoundingClientRect().top + window.pageYOffset - h);
  }
  function fuoco(){ var h=document.querySelector('.lato:not([hidden]) h2'); if(h){ h.setAttribute('tabindex','-1'); h.focus({preventScroll:true}); } }

  document.addEventListener('click',function(e){
    var a=e.target.closest('[data-vai]'); if(!a) return;
    e.preventDefault();
    var l=a.dataset.vai;
    try{ history.pushState(null,'','#'+NOMI[l]); }catch(err){}
    vai(l, !!a.closest('.cambio,[data-gira]') && !!ora);
  });
  window.addEventListener('popstate',function(){ var l=DA[location.hash.slice(1)]||''; mostra(l); if(l) salta(); else window.scrollTo(0,0); });

  /* all'apertura: se l'indirizzo dice già una parte, si va lì */
  var inizio=DA[location.hash.slice(1)]||'';
  mostra(inizio);
  if(inizio) setTimeout(salta,0);

  /* la barra compare quando l'apertura non si vede più */
  var barra=document.querySelector('.barra'), ap=document.querySelector('.apertura');
  if(barra){
    if('IntersectionObserver' in window && ap){
      new IntersectionObserver(function(es){ barra.classList.toggle('su', !es[0].isIntersecting); },{threshold:0,rootMargin:'-30% 0px 0px 0px'}).observe(ap);
    } else barra.classList.add('su');
  }

  /* il cursore delle carte sopra la casa */
  var v=document.getElementById('v'), s=document.getElementById('sovra');
  if(v&&s){ var agg=function(){ s.style.setProperty('--v', v.value/100); }; v.addEventListener('input',agg); agg(); }
})();
