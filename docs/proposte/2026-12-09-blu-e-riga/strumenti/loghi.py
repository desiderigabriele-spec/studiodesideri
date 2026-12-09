# Disegna il logo scelto con le tre righe in prova, pronto da mettere nella pagina (colori con le variabili --t e --a).
# Usa gli strumenti del logo (cartella 2026-12-08-logo/strumenti), che hanno bisogno dei caratteri nella loro cartella «pkg».
# Si lancia da qui: python3 loghi.py
import os, sys, re, json
QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(QUI, '..', '..', '2026-12-08-logo', 'strumenti'))
from costruisci import svg, U
import costruisci7 as c7
from costruisci5 import con_variabili
RIGHE = {
    'ip':  'IMMOBILIARE · PROGETTAZIONE',
    'iep': 'IMMOBILIARE & PROGETTAZIONE',
    'gip': 'GEOMETRI · IMMOBILIARE · PROGETTAZIONE',
    'ora': 'GEOMETRI · IMMOBILIARE · PARTNER',
}
NOMI = ['studio', 'nome', 'tetto', 'terra', 'comignolo', 'data', 'riga']
out = {}
for k, testo in RIGHE.items():
    c7.RIGHE[k] = testo
    dis, box = c7.disegna(k, 'no')
    s = con_variabili(svg(dis, box, margine=0.08 * U))
    i = iter(NOMI)
    s = re.sub(r'<(path|polyline) ', lambda m: f'<{m.group(1)} class="l-{next(i)}" ', s)
    s = s.replace(' role="img" aria-label="Studio Desideri"', f' class="logo" role="img" aria-label="Studio Desideri, {testo.lower().replace(" · ", ", ").replace(" & ", " e ")}, dal 1985"')
    out[k] = s
    print(k, testo, re.search(r'viewBox="([^"]*)"', s).group(1), len(s))
json.dump(out, open(os.path.join(QUI, 'loghi.json'), 'w'), ensure_ascii=False)
