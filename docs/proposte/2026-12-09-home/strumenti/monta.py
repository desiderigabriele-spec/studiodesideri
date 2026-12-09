# Monta la pagina della proposta: prende dalla pagina attuale la parte già collaudata che sceglie e scarica il filmato,
# e ci mette intorno il logo che si disegna e le varianti dei riquadri. Il filmato è il v5 (cartella ../film/), con lo spezzone
# nuovo del disegno che si alza dal foglio: i file li preparano unisci.sh e codifica.sh.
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
      if(SD.gira) document.getElementById('prima').src='film/inizio-'+SD.serie()+'-v5.webp';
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
# 2. filmato v5: nomi dei file, peso dei livelli misurato sui file veri, prima e ultima immagine
def peso(k):
    g = [os.path.getsize(f'{OUT}/film/presentazione-orizzontale-v5-{t}{k}.mp4') + os.path.getsize(f'{OUT}/film/presentazione-verticale-v5-{t}{k}.mp4') for t in ('', 'media-', 'leggera-')]
    return '[1,' + ','.join(f'{x / g[0]:.2f}'.lstrip('0') for x in g[1:]) + ']'
vecchio = "var LIV=['v4-','v4-media-','v3-leggera-'], PESO={av1:[1,.61,.19],h264:[1,.38,.17]};"
assert vecchio in film
film = film.replace(vecchio, f"var LIV=['v5-','v5-media-','v5-leggera-'], PESO={{av1:{peso('av1')},h264:{peso('h264')}}};")
DUR = 256 / 30    # durata del filmato v5 in secondi (256 fotogrammi a 30 al secondo)
def banda(k, o):
    return '[' + ','.join(f"{os.path.getsize(f'{OUT}/film/presentazione-{o}-v5-{t}{k}.mp4') * 8 / 1e6 / DUR:.2f}" for t in ('', 'media-')) + ']'
vecchio = "var BANDA={av1:{verticale:[4.74,2.86],orizzontale:[5.52,3.41]},h264:{verticale:[7.42,2.74],orizzontale:[8.33,3.27]}};"
assert vecchio in film
film = film.replace(vecchio, "var BANDA={" + ','.join(f"{k}:{{verticale:{banda(k, 'verticale')},orizzontale:{banda(k, 'orizzontale')}}}" for k in ('av1', 'h264')) + "};")
vecchio = "(grandezza del file / 7 secondi)"
assert vecchio in film
film = film.replace(vecchio, "(grandezza del file / 8,5 secondi)")
vecchio = "vm>0 && 7*(1-Math.min(1,vm))"
assert vecchio in film
film = film.replace(vecchio, f"vm>0 && {DUR:.2f}*(1-Math.min(1,vm))")
vecchio = "function attesa(i){ return b[i]*7/(mbit*.85)-7; }"
assert vecchio in film
film = film.replace(vecchio, f"function attesa(i){{ return b[i]*{DUR:.2f}/(mbit*.85)-{DUR:.2f}; }}")
for vecchio, nuovo in (("'inizio-'+SD.serie()+'-v4'", "'inizio-'+SD.serie()+'-v5'"), ("'fine-'+SD.serie())+'.webp'", "'fine-'+SD.serie()+'-v5')+'.webp'")):
    assert testa.count(vecchio) == 1, vecchio
    testa = testa.replace(vecchio, nuovo)
for vecchio, nuovo in (("'film/fine-'+SD.serie()+'.webp'", "'film/fine-'+SD.serie()+'-v5.webp'"), ("'film/inizio-'+serie+'-v4.webp'", "'film/inizio-'+serie+'-v5.webp'")):
    assert film.count(vecchio) == 1, vecchio
    film = film.replace(vecchio, nuovo)
assert 'v4' not in film and 'v4' not in testa and 'v3' not in film
logo = open(f'{LOGO}/logo-animato.svg').read()
# la riga del logo in due versioni (REAL ESTATE, quella dei file del logo, e IMMOBILIARE in prova): la pagina ne mostra una
immo = open(f'{QUI}/riga-immobiliare.txt').read().strip()
riga_re = re.findall(r'<path class="l-riga"[^>]* d="([^"]+)"', logo)
assert len(riga_re) == 1
assert logo.count('</svg>') == 1 and 'l-riga' in logo
logo = logo.replace('</svg>', f'\n<path class="l-riga l-immo" transform="translate(-0.00 263.14)" d="{immo}" style="fill:var(--t,#1E2724)"/></svg>')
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
freccia = '<svg class="fr" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 12h17M14 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>'
m = open(f'{QUI}/modello.html').read()
fine = open(f'{QUI}/fine.js').read()
FONDO = 2   # lo sfondo con cui si apre la prova: 0 blu notte (quello di prima), 1 inchiostro, 2 mezzanotte, 3 quasi nero
FONDI = ['#131B2B', '#0E1420', '#0A0F18', '#06090F']
for k, v in [('{{FONDO}}', str(FONDO)), ('{{FONDO_HEX}}', FONDI[FONDO]), ('{{RIGA_RE}}', riga_re[0]), ('{{RIGA_IMMO}}', immo), ('{{SCRIPT_TESTA}}', testa), ('{{SCRIPT_FILM}}', film), ('{{SCRIPT_FINE}}', fine), ('{{B64_O}}', b64[0]), ('{{B64_V}}', b64[1]),
             ('{{LOGO_DISEGNO}}', logo_dis), ('{{LOGO}}', logo), ('{{FRECCIA}}', freccia)]:
    assert k in m, k
    m = m.replace(k, v)
assert '{{' not in m, re.findall(r'\{\{[A-Z_0-9]+\}\}', m)
open(f'{OUT}/index.html', 'w').write(m)
# I caratteri stanno già in fonts/ (presi da npm, vedi docs/CREDITI.md); il filmato in film/.
os.makedirs(f'{OUT}/logo', exist_ok=True)
for f in os.listdir(LOGO):
    if f != 'logo-animato.svg': shutil.copy(f'{LOGO}/{f}', f'{OUT}/logo/')
print('ok', len(m))
