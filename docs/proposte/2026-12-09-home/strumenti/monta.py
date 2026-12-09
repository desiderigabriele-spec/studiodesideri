# Monta la pagina della proposta partendo dai pezzi di questa cartella:
#   modello.html  la pagina, con i segnaposto {{...}}
#   testa.js      prima di tutto: filmato sì o no, quale file, quale formato
#   film.js       scarica il filmato e dice quando può scorrere senza fermarsi
#   fine.js       il logo che si disegna, la linea di caricamento, la partenza
#   b64.json      le due immagini piccolissime che fanno da fondo finché non arriva la prima immagine vera
# Il filmato è il v7 (cartella ../film/), in due livelli tutti e due a 1080: i file li preparano unisci7.sh e codifica7.sh.
# Si lancia da qui: python3 monta.py   (serve ffprobe, che arriva insieme a ffmpeg)
import re, json, os, shutil, subprocess
QUI = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.join(QUI, '..', '..', '2026-12-08-logo', 'finale')    # il logo scelto
OUT = os.path.join(QUI, '..')                                        # la cartella della proposta
leggi = lambda n: open(f'{QUI}/{n}').read()
testa, film, fine, m = leggi('testa.js'), leggi('film.js'), leggi('fine.js'), leggi('modello.html')
b64 = json.loads(leggi('b64.json'))
DUR = 181 / 30    # durata del filmato v7 in secondi (181 fotogrammi a 30 al secondo)
PASSI = 30        # la curva di ogni file ha 30 tratti (uno ogni 0,2 secondi)
# La «curva» di un file: il peso in megabyte, poi quanta parte del file serve per vedere il filmato fino a ogni tratto.
# Si misura sui file veri con ffprobe (posizione e grandezza di ogni fotogramma nel file).
def curva(nome):
    f = f'{OUT}/film/{nome}'
    tot = os.path.getsize(f)
    righe = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'packet=pts_time,size,pos', '-of', 'csv=p=0', f],
                           capture_output=True, text=True, check=True).stdout.split()
    pk = sorted((float(t), int(p) + int(s)) for t, s, p in (r.split(',')[:3] for r in righe))   # (secondo, fin dove bisogna aver scaricato)
    c, fin, i = [], 0, 0
    for k in range(PASSI + 1):
        while i < len(pk) and pk[i][0] <= k * DUR / PASSI + 1e-6:
            fin = max(fin, pk[i][1]); i += 1
        c.append(round(fin / tot, 3))
    c[-1] = 1
    return [round(tot / 1e6, 2)] + c
curve = {f'{o}-{l}-{k}': curva(f'presentazione-{o}-v7-{"media-" if l else ""}{k}.mp4') for o in ('orizzontale', 'verticale') for l in (0, 1) for k in ('av1', 'h264')}
film = film.replace('{{CURVA}}', json.dumps(curve, separators=(',', ':'))).replace('{{PASSI}}', str(PASSI)).replace('{{DURATA}}', f'{DUR:.2f}')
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
assert not any(x in m for x in ('leggera', '-v4', '-v5', '-v6', '#06090F', 'rgba(6,9,15'))
open(f'{OUT}/index.html', 'w').write(m)
# I caratteri stanno già in fonts/ (presi da npm, vedi docs/CREDITI.md); il filmato in film/.
os.makedirs(f'{OUT}/logo', exist_ok=True)
for f in os.listdir(LOGO):
    if f != 'logo-animato.svg': shutil.copy(f'{LOGO}/{f}', f'{OUT}/logo/')
print('ok', len(m), 'forma', FORMA)
for k, c in curve.items(): print(k, c[0], 'MB', 'a metà filmato serve il', round(c[1 + PASSI // 2] * 100), '% del file')
