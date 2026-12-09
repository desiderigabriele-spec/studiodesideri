# Monta la pagina della proposta: prende dalla pagina attuale la parte già collaudata che sceglie e scarica il filmato,
# e ci mette intorno il logo che si disegna, il disegno che vola dal foglio al terreno e le varianti dei riquadri.
# Si lancia da qui: python3 monta.py
import re, json, os, shutil
QUI = os.path.dirname(os.path.abspath(__file__))
PRES = os.path.join(QUI, '..', '..', '2026-12-08-presentazione')   # la pagina attuale, con il filmato
LOGO = os.path.join(QUI, '..', '..', '2026-12-08-logo', 'finale')    # il logo scelto
OUT = os.path.join(QUI, '..')                                        # la cartella della proposta
p = open(f'{PRES}/index.html').read()
scripts = re.findall(r'<script>\n(.*?)\n\s*</script>', p, re.S)
testa, film = scripts[0], scripts[1]
assert 'SD.formato=new Promise' in testa and 'SD.carica=function' in film
b64 = re.findall(r'url\((data:image/webp;base64,[A-Za-z0-9+/=]+)\)', p)
assert len(b64) == 2
# 1. quando il filmato è «sicuro» non parte da solo: avvisa, e decide l'apertura
vecchio = "if(c.sicuro){ basta(); if(f.paused) f.play().catch(function(){}); return; }"
assert vecchio in film
film = film.replace(vecchio, "if(c.sicuro){ basta(); SD.pronto(); return; }")
vecchio = "if(SD.livello>=2) return p;"
assert vecchio in film
film = film.replace(vecchio, "if(SD.livello>=2){ if(f.readyState>2) SD.pronto(); else f.addEventListener('canplay',SD.pronto,{once:true}); return p; }")
vecchio = "SD.ultima=function(){"
assert vecchio in film
film = film.replace(vecchio, """/* la prima immagine del filmato, ferma: è già in arrivo dall'inizio della pagina */
      if(SD.gira) document.getElementById('prima').src='film/inizio-'+SD.serie()+'-v4.webp';
      /* «Pronto»: il filmato può scorrere senza fermarsi. Finché l'apertura con il logo non ha dato il via resta fermo
         (e nascosto sotto la prima immagine); dopo il via, riparte da solo se si era trattenuto. */
      SD.pronto=function(){
        if(SD.via){ if(f.paused) f.play().catch(function(){}); return; }
        f.pause();
        var manca=window.PROVA.lenta?5000-performance.now():0;      /* solo nella prova: rete lenta per finta */
        if(manca>0){ setTimeout(SD.pronto,manca); return; }
        SD.eccolo=true; if(SD.quandoPronto) SD.quandoPronto();
      };
      """ + vecchio, 1)
logo = open(f'{LOGO}/logo-animato.svg').read()
logo_dis = logo.replace('<polyline ', '<polyline pathLength="1" ')
logo_dis += """
<script>
/* Il logo grande sta al centro dello schermo; la posizione è in pixel perché poi deve volare nella testata. */
(function(){
  var SD=window.SD, g=document.getElementById('logo-grande');
  if(!SD.gira) return;
  SD.logoPosto=function(){
    var W=window.innerWidth, H=window.innerHeight, w=Math.min(W*.8,620), h=w/2.637;
    g.style.width=w.toFixed(1)+'px';
    g.style.transform='translate('+((W-w)/2).toFixed(1)+'px,'+((H-h)/2-H*.02).toFixed(1)+'px)';
  };
  SD.logoPosto();
  document.documentElement.classList.add('intro');
})();
</script>"""
quadri = json.load(open(f'{QUI}/linee.json'))
freccia = '<svg class="fr" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 12h17M14 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>'
m = open(f'{QUI}/modello.html').read()
fine = open(f'{QUI}/fine.js').read().replace('{{QUADRI}}', json.dumps(quadri))
for k, v in [('{{SCRIPT_TESTA}}', testa), ('{{SCRIPT_FILM}}', film), ('{{SCRIPT_FINE}}', fine), ('{{B64_O}}', b64[0]), ('{{B64_V}}', b64[1]),
             ('{{LOGO_DISEGNO}}', logo_dis), ('{{LOGO}}', logo), ('{{FRECCIA}}', freccia)]:
    assert k in m, k
    m = m.replace(k, v)
assert '{{' not in m, re.findall(r'\{\{[A-Z_0-9]+\}\}', m)
open(f'{OUT}/index.html', 'w').write(m)
# Il filmato non è copiato: «film» è un collegamento alla cartella della pagina attuale (stessi file, una volta sola nel repository).
# I caratteri stanno già in fonts/ (presi da npm, vedi docs/CREDITI.md); le linee del disegno in img/ (le fa linee.py).
os.makedirs(f'{OUT}/logo', exist_ok=True)
for f in os.listdir(LOGO):
    if f != 'logo-animato.svg': shutil.copy(f'{LOGO}/{f}', f'{OUT}/logo/')
print('ok', len(m))
