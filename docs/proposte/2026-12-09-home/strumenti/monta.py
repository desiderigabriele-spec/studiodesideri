# Monta la pagina della proposta partendo dai pezzi di questa cartella:
#   modello.html  la pagina, con i segnaposto {{...}}
#   testa.js      prima di tutto: filmato sì o no, quale file, quale formato
#   film.js       scarica il filmato e dice quando può scorrere senza fermarsi
#   fine.js       il logo che si disegna, la linea di caricamento, la partenza
#   b64.json      le due immagini piccolissime che fanno da fondo finché non arriva la prima immagine vera
# Il filmato è il v6 (cartella ../film/), in due livelli tutti e due a 1080: i file li preparano unisci6.sh e codifica6.sh.
# Si lancia da qui: python3 monta.py
import re, json, os, shutil
QUI = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.join(QUI, '..', '..', '2026-12-08-logo', 'finale')    # il logo scelto
OUT = os.path.join(QUI, '..')                                        # la cartella della proposta
leggi = lambda n: open(f'{QUI}/{n}').read()
testa, film, fine, m = leggi('testa.js'), leggi('film.js'), leggi('fine.js'), leggi('modello.html')
b64 = json.loads(leggi('b64.json'))
# peso della qualità media rispetto all'alta, misurato sui file veri (orizzontale + verticale)
def peso(k):
    g = [sum(os.path.getsize(f'{OUT}/film/presentazione-{o}-v6-{t}{k}.mp4') for o in ('orizzontale', 'verticale')) for t in ('', 'media-')]
    return f'{g[1] / g[0]:.2f}'.lstrip('0')
DUR = 178 / 30    # durata del filmato v6 in secondi (178 fotogrammi a 30 al secondo)
film = film.replace('{{PESO}}', '{av1:%s,h264:%s}' % (peso('av1'), peso('h264'))).replace('{{DURATA}}', f'{DUR:.2f}')
logo = open(f'{LOGO}/logo-animato.svg').read()
vb = [float(x) for x in re.search(r'viewBox="([^"]+)"', logo).group(1).split()]
FORMA = f'{vb[2] / vb[3]:.3f}'      # larghezza diviso altezza del logo
logo_dis = logo.replace('<polyline ', '<polyline pathLength="1" ')
posto = """<script>
/* Il logo grande sta al centro dello schermo; la posizione è in pixel perché poi deve volare nella testata. */
(function(){
  var SD=window.SD, g=document.getElementById('logo-grande');
  if(!SD.gira) return;
  SD.logoPosto=function(){
    var W=window.innerWidth, H=window.innerHeight, w=Math.min(W*.8,620), h=w/{{FORMA}};
    g.style.width=w.toFixed(1)+'px';
    g.style.transform='translate('+((W-w)/2).toFixed(1)+'px,'+((H-h)/2-H*.03).toFixed(1)+'px)';
  };
  SD.logoPosto();
  document.documentElement.classList.add('intro');
})();
</script>"""
freccia = '<svg class="fr" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 12h17M14 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>'
for k, v in [('{{SCRIPT_TESTA}}', testa), ('{{SCRIPT_FILM}}', film), ('{{SCRIPT_FINE}}', fine), ('{{B64_O}}', b64[0]), ('{{B64_V}}', b64[1]),
             ('{{LOGO_DISEGNO}}', logo_dis), ('{{LOGO_POSTO}}', posto), ('{{LOGO}}', logo), ('{{FRECCIA}}', freccia), ('{{FORMA}}', FORMA)]:
    assert k in m, k
    m = m.replace(k, v)
assert '{{' not in m, re.findall(r'\{\{[A-Z_0-9]+\}\}', m)
assert not any(x in m for x in ('leggera', '-v4', '-v5', '#06090F', 'rgba(6,9,15'))
open(f'{OUT}/index.html', 'w').write(m)
# I caratteri stanno già in fonts/ (presi da npm, vedi docs/CREDITI.md); il filmato in film/.
os.makedirs(f'{OUT}/logo', exist_ok=True)
for f in os.listdir(LOGO):
    if f != 'logo-animato.svg': shutil.copy(f'{LOGO}/{f}', f'{OUT}/logo/')
print('ok', len(m), 'forma', FORMA, 'peso', peso('av1'), peso('h264'))
