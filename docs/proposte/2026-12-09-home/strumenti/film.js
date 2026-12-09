    /* Parte subito: appena il filmato è in pagina comincia a scaricarlo, senza aspettare nient'altro. */
    (function(){
      var SD=window.SD, f=document.getElementById('filmato'), u=document.getElementById('ultima');
      /* la prima immagine del filmato, ferma: è già in arrivo dall'inizio della pagina */
      if(SD.gira) document.getElementById('prima').src='film/inizio-'+SD.serie()+'-v7.webp';
      SD.ultima=function(){ if(!u.getAttribute('src')) u.src='film/fine-'+SD.serie()+'-v7.webp'; };
      /* nome dei file per livello (0 alta, 1 media: tutti e due a 1080) */
      var LIV=['v7-','v7-media-'], DURATA={{DURATA}};
      /* La «curva» di ogni file, misurata sui file veri quando si monta la pagina (monta.py): il primo numero è il peso
         in megabyte, gli altri dicono quanta parte del file serve per vedere il filmato fino a ogni trentesimo della durata.
         Serve perché il filmato non pesa uguale dappertutto: la fine (si entra in casa) pesa più dell'inizio. */
      var CURVA={{CURVA}}, N={{PASSI}};
      SD.carica=function(forza){
        return SD.formato.then(function(k){
          var serie=SD.serie(), nome;
          if(forza) SD.forza=forza;   /* se AV1 ha dato errore, si resta su H.264 anche cambiando livello */
          k=SD.forza||k;
          nome='film/presentazione-'+serie+'-'+LIV[SD.livello]+k+'.mp4';
          if(f.getAttribute('data-file')===nome) return;
          f.setAttribute('data-file',nome); f.setAttribute('data-formato',k); f.setAttribute('data-curva',serie+'-'+SD.livello+'-'+k);
          f.poster='film/inizio-'+serie+'-v7.webp';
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
      /* Dall'alta alla media, una volta sola e solo prima che il filmato sia partito. Più giù non si scende: la media è il minimo. */
      SD.passa=function(){
        if(SD.livello>=1 || !gira() || f.currentTime>.3) return;
        SD.livello=1; SD.m.media=1;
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
        SD.eccolo=true; if(!SD.m.pronto) SD.m.pronto=performance.now();
        if(SD.quandoPronto) SD.quandoPronto();
      };
      /* Qualità senza fermate. Si misura quanto scarica davvero la rete e si lascia correre il filmato solo quando
         ogni suo tratto arriverà prima che serva (con un margine). Intanto resta ferma la prima immagine e il logo
         si disegna. Se con l'alta l'attesa supererebbe 3 secondi e la media farebbe guadagnare almeno un secondo,
         si passa alla media. Con la media si aspetta e basta: la linea sotto il logo dice a che punto è.
         Il filmato si avvia comunque subito (e al massimo si trattiene): alcuni telefoni non scaricano niente prima. */
      var giro=null, t0=0, b0=0, h0=0, t1=0, b1=0, ult=-1, mosso=0;
      function scaricato(){   /* fin dove è arrivato il filmato, a partire dal punto in cui si è */
        var b=f.buffered, c=f.currentTime;
        for(var i=0;i<b.length;i++) if(b.start(i)<=c+.1 && b.end(i)>=c) return b.end(i);
        return c;
      }
      /* quanta parte del file è arrivata, se il filmato è scaricato fino al secondo t */
      function parte(C,t,dur){ var x=Math.max(0,Math.min(1,t/dur))*N, i=Math.min(N-1,Math.floor(x)); return C[i+1]+(C[i+2]-C[i+1])*(x-i); }
      /* quanti secondi bisogna ancora aspettare perché il filmato, partendo dal secondo c, non si fermi mai:
         «ha» è la parte di file già arrivata, v la parte di file che arriva in un secondo. Zero o meno: si può partire. */
      function manca(C,c,dur,ha,v){
        if(v<=0) return 99;
        var W=-99, passo=dur/N;
        for(var k=Math.floor(c/passo)+1;k<=N;k++) W=Math.max(W,(C[k+1]-ha)/v-Math.max(0,(k-1)*passo-c));
        return W;
      }
      function conti(){
        var ora=performance.now(), s=(ora-t0)/1000, fin=scaricato(), dur=f.duration||DURATA, C=CURVA[f.getAttribute('data-curva')];
        var ha=parte(C,fin,dur);
        /* la velocità si misura dal primo pezzo arrivato: così non conta l'attesa iniziale della rete */
        if(!t1 && fin>b0+.05){ t1=ora; b1=ha; }
        if(fin>ult+.01){ ult=fin; mosso=ora; }   /* l'ultima volta che lo scaricamento è andato avanti */
        var w=t1?(ora-t1)/1000:0, v=w>.25?(ha-b1)/w:(s>0?(ha-h0)/s:0);   /* parte di file scaricata in un secondo */
        var tutto=fin>=dur-.05, W=tutto?0:manca(C,f.currentTime,dur,ha,v*.85);   /* .85: un margine, la rete non è mai costante */
        return { s:s, v:v, mb:v*C[0], w:w,
                 W:W, attesa: s+Math.max(0,W),
                 /* Si può partire quando i conti dicono che non si fermerà. Due uscite di sicurezza, perché nessuno resti
                    fermo sul logo: 1) alcuni browser, a filmato trattenuto, a un certo punto smettono di scaricare: se c'è
                    almeno un secondo di filmato e da 2 secondi non arriva altro, si parte; 2) fuori da Chromium, se dopo
                    un secondo e mezzo il browser stesso dice che può scorrere fino in fondo, ci si fida di lui. */
                 sicuro: f.duration>0 && f.readyState>2 && (W<=0 || (fin-f.currentTime>1 && (ora-mosso>2000 || (!CR && f.readyState>3 && s>1.5)))),
                 /* da 0 a 1: quanta parte dell'attesa è già passata. È il numero che muove la linea di caricamento */
                 q: W<=0?1:(W>=99?0:s/(s+W)) };
      }
      SD.quanto=function(){ return conti().q; };
      SD.manca=function(){ return conti().W; };
      function basta(){ clearInterval(giro); f.removeEventListener('playing',guarda); }
      function guarda(){
        if(!gira()) return basta();
        var c=conti();
        if(c.sicuro){ if(!SD.m.mb) SD.m.mb=c.mb; basta(); SD.pronto(); return; }
        if(CR || f.currentTime>0) tieni();   /* già partito ma la rete non basta: si trattiene */
        /* la misura è affidabile dopo un secondo; se però l'attesa prevista è lunghissima (più di 8 secondi) basta mezzo secondo */
        if(SD.livello===0 && c.attesa>3 && (c.w>1 || (c.w>.5 && c.attesa>8))){
          /* quanto ci metterebbe la media, ripartendo adesso da capo, con la velocità misurata */
          var M=CURVA[SD.serie()+'-1-'+f.getAttribute('data-formato')], media=c.s+Math.max(0,manca(M,0,DURATA,0,c.mb/M[0]*.85));
          if(media<c.attesa-1){ basta(); SD.passa(); }
        }
      }
      SD.avvia=function(){
        f.playbackRate=(CR && !SD.via)?0:1;   /* prima del via resta fermo sulla prima immagine */
        var p=f.play();
        basta();
        t0=performance.now(); b0=scaricato(); t1=0; ult=-1; mosso=t0;   /* da qui si misura la velocità vera */
        h0=parte(CURVA[f.getAttribute('data-curva')],b0,f.duration||DURATA);
        f.addEventListener('playing',guarda);
        giro=setInterval(guarda,100);
        return p;
      };
      /* Il filmato si è fermato a metà per aspettare la rete (succede se la rete cala dopo la partenza). Non si tocca
         niente: riparte da solo appena arriva il pezzo che manca. Prima qui si passava al file più leggero, ma voleva
         dire buttare via il filmato già scaricato e ricominciare: misurato il 9 dicembre 2026 con un calo di rete di
         3 secondi, il filmato restava fermo da 1,8 a 2,6 secondi invece di qualche decimo. Qui si conta soltanto. */
      f.addEventListener('waiting',function(){
        if(SD.via && f.currentTime>.05 && f.duration && f.currentTime<f.duration-.3) SD.m.ferme=(SD.m.ferme||0)+1;
      });
      if(SD.gira) SD.primo=SD.carica().then(function(){ return SD.avvia(); });
      else SD.ultima();
    })();
