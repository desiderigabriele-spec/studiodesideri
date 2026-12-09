    /* Parte subito: appena il filmato è in pagina comincia a scaricarlo, senza aspettare nient'altro. */
    (function(){
      var SD=window.SD, f=document.getElementById('filmato'), u=document.getElementById('ultima');
      /* la prima immagine del filmato, ferma: è già in arrivo dall'inizio della pagina */
      if(SD.gira) document.getElementById('prima').src='film/inizio-'+SD.serie()+'-v6.webp';
      SD.ultima=function(){ if(!u.getAttribute('src')) u.src='film/fine-'+SD.serie()+'-v6.webp'; };
      /* nome dei file per livello (0 alta, 1 media: tutti e due a 1080) e peso della media rispetto all'alta, misurato sui file */
      var LIV=['v6-','v6-media-'], PESO={{PESO}}, DURATA={{DURATA}};
      SD.carica=function(forza){
        return SD.formato.then(function(k){
          var serie=SD.serie(), nome;
          if(forza) SD.forza=forza;   /* se AV1 ha dato errore, si resta su H.264 anche cambiando livello */
          k=SD.forza||k;
          nome='film/presentazione-'+serie+'-'+LIV[SD.livello]+k+'.mp4';
          if(f.getAttribute('data-file')===nome) return;
          f.setAttribute('data-file',nome); f.setAttribute('data-formato',k);
          f.poster='film/inizio-'+serie+'-v6.webp';
          f.src=nome;
        });
      };
      function gira(){ return document.documentElement.classList.contains('gira'); }
      /* Trattenere il filmato senza farlo scorrere. Nei browser nati da Chromium (Chrome, Edge, Samsung e altri) un filmato
         in pausa dopo poco smette di scaricare: misurato il 9 dicembre 2026 con una rete da 1,5 megabit, lo scaricamento
         si fermava a meno di metà e la linea restava al 78 %. Lì il filmato resta acceso ma a velocità zero, e lo
         scaricamento continua. Negli altri browser si mette in pausa, come prima. */
      var CR=/Chrome\/|Chromium\//.test(navigator.userAgent);
      function tieni(){ if(CR) f.playbackRate=0; else if(!f.paused) f.pause(); }
      /* Dall'alta alla media, una volta sola e dallo stesso punto del filmato. Più giù non si scende: la media è il minimo. */
      SD.passa=function(){
        if(SD.livello>=1 || !gira()) return;
        SD.livello=1;
        var t=f.currentTime||0;
        SD.carica().then(function(){ if(t>.05){ try{ f.currentTime=t; }catch(e){} } return SD.avvia(); }).catch(function(){});
      };
      /* «Pronto»: il filmato può scorrere senza fermarsi. Finché l'apertura con il logo non ha dato il via resta fermo
         (e nascosto sotto la prima immagine); dopo il via, riparte da solo se si era trattenuto. */
      SD.pronto=function(){
        if(SD.via){ f.playbackRate=1; if(f.paused) f.play().catch(function(){}); return; }
        tieni();
        var manca=window.PROVA.lenta?window.PROVA.lenta*1000-performance.now():0;      /* solo nella prova: rete lenta per finta */
        if(manca>0){ setTimeout(SD.pronto,manca); return; }
        SD.eccolo=true; if(SD.quandoPronto) SD.quandoPronto();
      };
      /* Qualità senza fermate. Si misura quanto scarica davvero la rete e si lascia correre il filmato
         solo quando il resto arriverà prima che serva (con un margine). Intanto resta ferma la prima immagine
         e il logo si disegna. Se con l'alta l'attesa supererebbe 4 secondi e la media farebbe guadagnare
         almeno un secondo, si passa alla media. Con la media si aspetta e basta: la linea sotto il logo dice a che punto è.
         Il filmato si avvia comunque subito (e al massimo si trattiene): alcuni telefoni non scaricano niente prima. */
      var giro=null, t0=0, b0=0, t1=0, b1=0;
      function scaricato(){   /* fin dove è arrivato il filmato, a partire dal punto in cui si è */
        var b=f.buffered, c=f.currentTime;
        for(var i=0;i<b.length;i++) if(b.start(i)<=c+.1 && b.end(i)>=c) return b.end(i);
        return c;
      }
      function conti(){
        var ora=performance.now(), s=(ora-t0)/1000, fin=scaricato(), dur=f.duration||0;
        /* la velocità si misura dal primo pezzo arrivato: così non conta l'attesa iniziale della rete */
        if(!t1 && fin>b0+.05){ t1=ora; b1=fin; }
        var w=t1?(ora-t1)/1000:0, v=w>.25?(fin-b1)/w:(s>0?(fin-b0)/s:0);   /* secondi di filmato scaricati in un secondo */
        var resto=dur-f.currentTime, davanti=fin-f.currentTime;
        var serve=resto*(1-Math.min(1,v*.85));          /* quanto deve esserci già, perché il resto arrivi in tempo */
        /* quanto manca al «pronto», da 0 a 1: è il numero che muove la linea di caricamento */
        var q=dur>0 ? Math.min(1,Math.max(0,davanti)/Math.max(.25,Math.min(resto,serve))) : 0;
        return { q:q, s:s, v:v, misurato:w>.4, sicuro: dur>0 && f.readyState>2 && (davanti>=resto-.05 || davanti>=serve),
                 attesa: v>0 ? s+Math.max(0,serve-davanti)/v : 99 };
      }
      SD.quanto=function(){ return conti().q; };
      function basta(){ clearInterval(giro); f.removeEventListener('playing',guarda); }
      function guarda(){
        if(!gira()) return basta();
        var c=conti();
        if(c.sicuro){ basta(); SD.pronto(); return; }
        if(CR || f.currentTime>0) tieni();   /* già partito ma la rete non basta: si trattiene */
        if(SD.livello===0 && c.misurato && c.attesa>4){
          /* quanto ci metterebbe la media, ripartendo adesso, con la velocità misurata */
          var w=PESO[f.getAttribute('data-formato')]||PESO.h264, vm=c.v/w;
          var media=c.s+(vm>0 ? DURATA*(1-Math.min(1,vm*.85))/vm : 99);
          if(media<c.attesa-1){ basta(); SD.passa(); }
        }
      }
      SD.avvia=function(){
        f.playbackRate=(CR && !SD.via)?0:1;   /* prima del via resta fermo sulla prima immagine */
        var p=f.play();
        basta();
        t0=performance.now(); b0=scaricato(); t1=0;   /* da qui si misura la velocità vera */
        f.addEventListener('playing',guarda);
        giro=setInterval(guarda,100);
        return p;
      };
      f.addEventListener('waiting',function(){   /* si è fermato a metà per aspettare la rete: dall'alta si passa alla media */
        if(SD.via && f.currentTime>.05 && f.duration && f.currentTime<f.duration-1) SD.passa();
      });
      if(SD.gira) SD.primo=SD.carica().then(function(){ return SD.avvia(); });
      else SD.ultima();
    })();
