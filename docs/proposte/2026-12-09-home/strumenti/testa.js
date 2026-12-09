/* Il filmato parte subito solo per chi non ha chiesto meno movimento o il risparmio dati.
   Gli altri vedono direttamente il testo con l'ultima immagine.
   Qui, prima di tutto il resto, si decide anche quale file serve: orizzontale o verticale,
   e il formato: AV1 (più leggero) se il dispositivo lo legge bene, altrimenti H.264, che leggono tutti. */
(function(){
  var w=window, d=document, mm=w.matchMedia;
  var fermo=mm && mm('(prefers-reduced-motion: reduce)').matches;
  var risparmio=navigator.connection && navigator.connection.saveData;
  var gira=!(fermo||risparmio);
  d.documentElement.className='js'+(gira?' gira':'');
  var SD=w.SD={gira:gira,m:{}};   /* m: le misure di questa apertura, per il pannello «Prove» */
  /* Due livelli del filmato, tutti e due a 1080: 0 alta qualità, 1 media (stessa grandezza dell'immagine, file più leggero).
     Si parte sempre dall'alta e si misura come scarica davvero la rete; solo se l'attesa sarebbe lunga si passa alla media.
     Una rete che il browser dichiara lenta (2G, 3G, o meno di 2,5 megabit al secondo) parte subito dalla media,
     senza perdere tempo a cominciare l'alta. Non tutti i browser lo dicono (Safari no): per gli altri vale la misura vera.
     Non c'è più una versione a 720: piuttosto si aspetta un po' di più, con il logo e la linea di caricamento. */
  var cn=navigator.connection;
  SD.livello=(cn && (/2g|3g/.test(cn.effectiveType||'') || (cn.downlink>0 && cn.downlink<2.5)))?1:0;
  SD.serie=function(){ return mm && mm('(max-aspect-ratio: 1/1)').matches?'verticale':'orizzontale'; };
  /* la sola immagine che serve subito: la prima del filmato oppure, senza filmato, l'ultima */
  var l=d.createElement('link'); l.rel='preload'; l.as='image';
  l.href='film/'+(gira?'inizio-'+SD.serie()+'-v7':'fine-'+SD.serie()+'-v7')+'.webp';
  l.setAttribute('fetchpriority','high');
  d.head.appendChild(l);
  var v=d.createElement('video');
  function sa(t){ try{ return !!v.canPlayType && v.canPlayType(t)!==''; }catch(e){ return false; } }
  var AV1='video/mp4; codecs="av01.0.08M.08"';
  SD.formato=new Promise(function(ok){
    var mc=navigator.mediaCapabilities, deciso=false;
    function di(k){ if(!deciso){ deciso=true; ok(k); } }
    if(!sa(AV1) || !mc || !mc.decodingInfo){ di('h264'); return; }
    setTimeout(function(){ di('h264'); },120);   /* non si aspetta mai più di un attimo */
    var alto=SD.serie()==='verticale';
    mc.decodingInfo({type:'file',video:{contentType:AV1,width:alto?1080:1920,height:alto?1920:1080,bitrate:5500000,framerate:30}}).then(function(r){
      /* sui telefoni AV1 solo se il dispositivo lo legge senza fatica; sui computer basta che vada liscio */
      var dito=mm && mm('(pointer: coarse)').matches;
      di(r.supported && r.smooth && (r.powerEfficient || !dito)?'av1':'h264');
    },function(){ di('h264'); });
  });
})();
