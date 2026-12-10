/* Studio Desideri · prova: elenco degli immobili con i filtri (10 dicembre 2026). Nessun codice di terzi.
   I filtri seguono quelli di Immobiliare.it e idealista.it (fonti nella guida). Le case qui sotto sono d'ESEMPIO, finte:
   servono solo a provare i filtri. Sul sito vero arrivano dagli annunci dell'agenzia. */
(function(){
  var Q=new URLSearchParams(location.search);
  var TIPI={app:'Appartamento',terra:'Terratetto o villetta a schiera',indip:'Casa indipendente o villa',casale:'Casale o rustico',terreno:'Terreno',garage:'Garage o magazzino',negozio:'Negozio o ufficio'};
  /* ESEMPI FINTI: valori scelti io, dentro i prezzi degli annunci di Lamporecchio su idealista.it (10 dicembre 2026) */
  var CASE=[
    {id:1,c:'vendita',tipo:'terra',comune:'Lamporecchio',prezzo:189000,mq:130,locali:4,bagni:2,stato:'buono',piano:'',car:['garage'],classe:'EG',pianta:1,scheda:1,giorni:3},
    {id:2,c:'vendita',tipo:'app',comune:'Lamporecchio',prezzo:155000,mq:95,locali:4,bagni:1,stato:'buono',piano:'mezzo',car:['ascensore','terrazzo','cantina'],classe:'CD',pianta:1,scheda:1,giorni:9},
    {id:3,c:'vendita',tipo:'casale',comune:'Lamporecchio',prezzo:340000,mq:220,locali:7,bagni:2,stato:'ristr',piano:'',car:['giardino'],classe:'EG',pianta:0,scheda:0,giorni:14},
    {id:4,c:'vendita',tipo:'indip',comune:'Lamporecchio',prezzo:295000,mq:160,locali:6,bagni:2,stato:'buono',piano:'',car:['giardino','garage','piscina'],classe:'CD',pianta:1,scheda:1,giorni:20},
    {id:5,c:'vendita',tipo:'app',comune:'Lamporecchio',prezzo:118000,mq:70,locali:3,bagni:1,stato:'buono',piano:'terra',car:['giardino'],classe:'EG',pianta:1,scheda:1,giorni:31},
    {id:6,c:'affitto',tipo:'app',comune:'Lamporecchio',prezzo:650,mq:80,locali:3,bagni:1,stato:'buono',piano:'ultimo',car:['arredato','terrazzo'],classe:'CD',pianta:1,scheda:1,giorni:5},
    {id:7,c:'affitto',tipo:'terra',comune:'Lamporecchio',prezzo:850,mq:110,locali:4,bagni:2,stato:'nuovo',piano:'',car:['garage','giardino'],classe:'AB',pianta:1,scheda:1,giorni:12}
  ];
  var PREZZI={vendita:[50000,100000,150000,200000,250000,300000,400000,600000],affitto:[400,500,600,800,1000,1500]};
  var f=document.getElementById('filtri'); if(!f) return;
  var $=function(s){ return document.querySelector(s); }, $$=function(s){ return Array.prototype.slice.call(document.querySelectorAll(s)); };
  var eur=function(n){ return n.toLocaleString('it-IT')+' €'; };
  var contr=Q.get('contratto')==='affitto'?'affitto':'vendita', oggi=Q.get('oggi')==='1';

  function prezzi(){
    var l=$('[data-prezzo]'); l.textContent= contr==='affitto'?'Canone al mese':'Prezzo';
    ['da','a'].forEach(function(k){ var sel=f.elements[k], v=sel.value;
      sel.innerHTML='<option value="">Qualsiasi</option>'+PREZZI[contr].map(function(p){ return '<option value="'+p+'">'+eur(p)+'</option>'; }).join('');
      if(PREZZI[contr].indexOf(+v)>=0) sel.value=v; });
    $$('[data-contr]').forEach(function(x){ x.textContent= contr==='affitto'?'in affitto':'in vendita'; });
    var arr=f.querySelector('input[value="arredato"]'); if(arr) arr.closest('label').hidden = contr!=='affitto';
  }
  function letti(){
    var F={}; ['comune','da','a','mqda','mqa'].forEach(function(k){ F[k]=f.elements[k].value; });
    ['tipo','locali','bagni','stato','piano','car','classe'].forEach(function(k){ F[k]=$$('#filtri input[name="'+k+'"]:checked').map(function(i){ return i.value; }); });
    F.pianta=f.elements.pianta.checked; F.scheda=f.elements.scheda.checked; return F;
  }
  function va(h,F,salta){
    if(h.c!==contr) return false;
    if(salta!=='comune' && F.comune && h.comune!==F.comune) return false;
    if(salta!=='tipo' && F.tipo.length && F.tipo.indexOf(h.tipo)<0) return false;
    if(F.da && h.prezzo<+F.da) return false; if(F.a && h.prezzo>+F.a) return false;
    if(F.mqda && h.mq<+F.mqda) return false; if(F.mqa && h.mq>+F.mqa) return false;
    if(salta!=='locali' && F.locali.length && F.locali.indexOf(String(Math.min(h.locali,5)))<0) return false;
    if(salta!=='bagni' && F.bagni.length && F.bagni.indexOf(String(Math.min(h.bagni,3)))<0) return false;
    if(salta!=='stato' && F.stato.length && F.stato.indexOf(h.stato)<0) return false;
    if(salta!=='piano' && F.piano.length && F.piano.indexOf(h.piano)<0) return false;
    if(salta!=='classe' && F.classe.length && F.classe.indexOf(h.classe)<0) return false;
    if(F.car.some(function(x){ return h.car.indexOf(x)<0; })) return false;
    if(F.pianta && !h.pianta) return false; if(F.scheda && !h.scheda) return false;
    return true;
  }
  /* quante case per ogni scelta: con poche case aiuta a non finire a zero */
  function conti(F){
    var val=function(h,k){ return k==='locali'?String(Math.min(h.locali,5)):k==='bagni'?String(Math.min(h.bagni,3)):h[k]; };
    ['tipo','locali','bagni','stato','piano','classe'].forEach(function(k){
      $$('#filtri input[name="'+k+'"]').forEach(function(i){
        var n=CASE.filter(function(h){ return va(h,F,k) && val(h,k)===i.value; }).length;
        i.nextElementSibling.querySelector('[data-n]').textContent=' ('+n+')'; i.closest('label').classList.toggle('zero',n===0 && !i.checked);
      });
    });
    $$('#filtri input[name="car"]').forEach(function(i){
      var G=JSON.parse(JSON.stringify(F)); if(G.car.indexOf(i.value)<0) G.car.push(i.value);
      var n=CASE.filter(function(h){ return va(h,G); }).length;
      i.nextElementSibling.querySelector('[data-n]').textContent=' ('+n+')'; i.closest('label').classList.toggle('zero',n===0 && !i.checked);
    });
  }
  function scheda(h){
    var pr= h.c==='affitto'? eur(h.prezzo)+' al mese' : eur(h.prezzo);
    var mq= h.c==='vendita'? '<span class="mqp">'+Math.round(h.prezzo/h.mq).toLocaleString('it-IT')+' €/m²</span>' : '';
    var cl={AB:'A–B',CD:'C–D',EG:'E–G'}[h.classe];
    return '<li class="casa"><div class="foto"><span class="es">Esempio · non in vendita</span>Qui la foto vera della casa</div><div class="dati">'+
      '<span class="pr">'+pr+' '+mq+'</span><span class="tp">'+TIPI[h.tipo]+' · '+h.comune+'</span>'+
      '<span class="nn">'+h.mq+' m² · '+h.locali+' locali · '+h.bagni+(h.bagni>1?' bagni':' bagno')+' · classe '+cl+'</span>'+
      (h.scheda?'<span class="bollino"><span class="segno"></span>Scheda di controllo completa</span>':'<span class="bollino in-corso"><span class="segno"></span>Scheda di controllo in preparazione</span>')+
      '</div></li>';
  }
  var ORD={nuovi:function(a,b){return a.giorni-b.giorni;},pu:function(a,b){return a.prezzo-b.prezzo;},pg:function(a,b){return b.prezzo-a.prezzo;},mq:function(a,b){return b.mq-a.mq;}};
  function etichette(F){
    var c=[];
    if(F.comune) c.push(['comune','',F.comune]);
    F.tipo.forEach(function(v){ c.push(['tipo',v,TIPI[v]]); });
    if(F.da) c.push(['da','','da '+eur(+F.da)]); if(F.a) c.push(['a','','fino a '+eur(+F.a)]);
    F.locali.forEach(function(v){ c.push(['locali',v,(v==='5'?'5 o più':v)+' locali']); });
    if(F.mqda) c.push(['mqda','','da '+F.mqda+' m²']); if(F.mqa) c.push(['mqa','','fino a '+F.mqa+' m²']);
    F.bagni.forEach(function(v){ c.push(['bagni',v,(v==='3'?'3 o più':v)+(v==='1'?' bagno':' bagni')]); });
    var T={nuovo:'nuovo',buono:'in buono stato',ristr:'da ristrutturare',terra:'piano terra',mezzo:'piano intermedio',ultimo:'ultimo piano',giardino:'con giardino',garage:'con garage o posto auto',terrazzo:'con terrazzo o balcone',ascensore:'con ascensore',cantina:'con cantina',piscina:'con piscina',arredato:'arredato',AB:'classe A–B',CD:'classe C–D',EG:'classe E–G'};
    ['stato','piano','car','classe'].forEach(function(k){ F[k].forEach(function(v){ c.push([k,v,T[v]]); }); });
    if(F.pianta) c.push(['pianta','','con la planimetria']); if(F.scheda) c.push(['scheda','','con la scheda completa']);
    return c;
  }
  function messaggio(F,c){
    var cosa = F.tipo.length? F.tipo.map(function(v){ return TIPI[v].toLowerCase(); }).join(' o ') : 'una casa';
    var resto=c.filter(function(x){ return x[0]!=='tipo' && x[0]!=='comune'; }).map(function(x){ return x[2]; });
    return 'Buongiorno, cerco '+cosa+(contr==='affitto'?' in affitto':' da comprare')+(F.comune?' a '+F.comune:' in zona')+(resto.length?': '+resto.join(', '):'')+'. Mi avvisate quando ne arriva una così? Grazie.';
  }
  function togli(k,v){
    if(['comune','da','a','mqda','mqa'].indexOf(k)>=0) f.elements[k].value='';
    else if(k==='pianta'||k==='scheda') f.elements[k].checked=false;
    else { var i=f.querySelector('input[name="'+k+'"][value="'+v+'"]'); if(i) i.checked=false; }
    tutto();
  }
  function tutto(){
    var F=letti(), c=etichette(F), lista=CASE.filter(function(h){ return va(h,F); }).sort(ORD[$('#ordina').value]);
    var tutte=CASE.filter(function(h){ return h.c===contr; });
    conti(F);
    var n=lista.length;
    $('[data-conta]').textContent= oggi? '0 case' : n+(n===1?' casa':' case');
    $('[data-attivi]').textContent= c.length? ' · '+c.length : '';
    var altri=c.filter(function(x){ return ['mqda','mqa','bagni','stato','piano','car','classe','pianta'].indexOf(x[0])>=0; }).length;
    $('[data-altri]').textContent= altri? '('+altri+')' : '';
    $('[data-mostra]').textContent= n===0? 'Nessuna casa: cambia i filtri' : 'Mostra '+n+(n===1?' casa':' case');
    $('[data-chip]').innerHTML= c.length? c.map(function(x){ return '<button type="button" class="chip" data-k="'+x[0]+'" data-v="'+x[1]+'">'+x[2]+'<span aria-hidden="true">×</span><span class="sr">, togli</span></button>'; }).join('')+'<button type="button" class="btn-t" data-togli>Togli tutti</button>' : '';
    var vu=$('[data-vuoto]');
    if(oggi){
      vu.hidden=false; $('[data-vuoto-t]').textContent="Gli annunci arrivano quando apre l'agenzia."; $('[data-vuoto-d]').hidden=false; $('[data-vuoto-az]').innerHTML='';
      $('[data-case]').innerHTML=''; $('[data-altre]').innerHTML=''; $('[data-altre-t]').hidden=true;
    } else if(n===0){
      vu.hidden=false; $('[data-vuoto-t]').textContent='Nessuna casa con tutti questi filtri.'; $('[data-vuoto-d]').hidden=true;
      var ult=c[c.length-1];
      $('[data-vuoto-az]').innerHTML=(ult?'<button type="button" class="btn-l" data-k="'+ult[0]+'" data-v="'+ult[1]+'">Togli «'+ult[2]+'»</button>':'')+'<button type="button" class="btn-t" data-togli>Togli tutti i filtri</button>';
      $('[data-case]').innerHTML=''; $('[data-altre-t]').hidden=!tutte.length; $('[data-altre]').innerHTML=tutte.map(scheda).join('');
    } else {
      vu.hidden=true; $('[data-case]').innerHTML=lista.map(scheda).join(''); $('[data-altre-t]').hidden=true; $('[data-altre]').innerHTML='';
    }
    $('[data-msg]').textContent=messaggio(F,c);
  }
  /* dalla tendina del menu: contratto, comune, tipo, prezzo massimo, locali minimi */
  if(Q.get('comune')) f.elements.comune.value=Q.get('comune');
  if(Q.get('tipo')){ var t=f.querySelector('input[name="tipo"][value="'+Q.get('tipo')+'"]'); if(t) t.checked=true; }
  if(Q.get('locmin')) $$('#filtri input[name="locali"]').forEach(function(i){ i.checked = +i.value >= +Q.get('locmin'); });
  $$('input[name="c"]').forEach(function(r){ r.checked=r.value===contr; r.addEventListener('change',function(){ contr=r.value; prezzi(); tutto(); }); });
  prezzi();
  if(Q.get('a')) f.elements.a.value=Q.get('a');
  f.addEventListener('change',tutto); $('#ordina').addEventListener('change',tutto);
  document.addEventListener('click',function(e){
    var b=e.target.closest('[data-k]'); if(b){ togli(b.dataset.k,b.dataset.v); return; }
    if(e.target.closest('[data-togli]')){ f.reset(); prezzi(); tutto(); return; }
    var o=e.target.closest('[data-oggi]'); if(o){ oggi=!oggi; document.body.classList.toggle('oggi',oggi); o.textContent= oggi? 'Torna alle case d’esempio' : 'Vedi com’è oggi, senza case'; tutto(); }
  });
  document.body.classList.toggle('oggi',oggi);
  /* sul telefono i filtri salgono dal basso */
  var ap=$('.apri-filtri');
  function chiudiF(){ if(!f.classList.contains('su')) return; f.classList.remove('su'); ap.setAttribute('aria-expanded','false'); ap.focus(); }
  ap.addEventListener('click',function(){ f.classList.add('su'); ap.setAttribute('aria-expanded','true'); f.querySelector('select,input').focus(); });
  f.querySelector('.chiudi-filtri').addEventListener('click',chiudiF);
  f.addEventListener('submit',function(e){ e.preventDefault(); chiudiF(); });
  document.addEventListener('keydown',function(e){ if(e.key==='Escape') chiudiF(); });
  tutto();
})();
