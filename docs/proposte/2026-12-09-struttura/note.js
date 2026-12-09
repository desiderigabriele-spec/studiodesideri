/* Note per chi sceglie: si accendono con il pulsante «Note». I testi stanno in fondo a questo file, uno per sezione. */
(function(){
  var b=document.querySelector('.note-btn'); if(!b) return;
  var pagina=(location.pathname.split('/').pop()||'').replace('.html','');
  var N=(window.NOTE||{})[pagina]||{};
  document.querySelectorAll('[data-nota]').forEach(function(s){
    var t=N[s.dataset.nota]; if(!t) return;
    var a=document.createElement('aside'); a.className='nota'; a.setAttribute('aria-label','Nota per chi sceglie');
    a.innerHTML='<div>'+t+'</div>'; s.appendChild(a);
  });
  function metti(su){ document.documentElement.classList.toggle('note-on',su); b.setAttribute('aria-pressed',su?'true':'false'); b.textContent=su?'Note: accese':'Note'; }
  b.addEventListener('click',function(){ metti(b.getAttribute('aria-pressed')!=='true'); });
  if(location.hash==='#note') metti(true);
})();
