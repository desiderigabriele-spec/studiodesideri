# Undicesimo giro: impostazione scelta dal cliente sul giro 9 (comignolo, DESIDERI maiuscolo,
# «GEOMETRI · REAL ESTATE · PARTNER», nessuna frase) sui tre fondi scuri blu, marrone e verde.
# Sei colori per tetto e linea, scelti perché siano davvero diversi tra loro (CIEDE2000 almeno 20).
import json, itertools
from costruisci import *
import costruisci7 as c7
import costruisci6 as c6
from costruisci5 import con_variabili, colora
from colori import de2000

CREMA = '#F3EEE4'
DETTAGLI = [   # chiave, nome, colore
    ('azzurro', 'Azzurro polvere', '#8FB3D9'),
    ('salvia',  'Verde salvia',    '#9DBF9E'),
    ('oro',     'Oro sabbia',      '#D9B26F'),
    ('arancio', 'Arancio cotto',   '#E07A45'),
    ('rosa',    'Rosa cipria',     '#E3A3A8'),
    ('crema',   'Tutto crema',     '#F3EEE4'),
]
FAMIGLIE = [   # chiave, nome, fondo principale (quello del giro 9), colore del giro 9, altri due fondi
    ('blu',     'Fondo blu',     '#1D2A3F', 'azzurro', [('navy', 'Blu navy', '#16233F'), ('quasi', 'Blu quasi nero', '#131B2B')]),
    ('marrone', 'Fondo marrone', '#3B2A22', 'arancio', [('cioc', 'Cioccolato', '#2C1E18'), ('noce', 'Noce', '#4A3329')]),
    ('verde',   'Fondo verde',   '#1F3A2E', 'salvia',  [('inglese', 'Verde inglese', '#173226'), ('petrolio', 'Verde petrolio', '#1E3B3A')]),
]
NOMI_F = {'blu': 'Blu notte', 'marrone': 'Caffè', 'verde': 'Verde bosco'}

if __name__ == '__main__':
    out = os.path.join(QUI, 'out11'); img = os.path.join(out, 'img', 'g11')
    os.makedirs(img, exist_ok=True)
    dis, box = c7.disegna('partner', 'no')
    base = svg(dis, box, margine=0.5 * U)
    SPESSO = '%.2f' % (T * 1.4); NORM = '%.2f' % (T * 0.9)
    open(f'{img}/vivo.svg', 'w').write(con_variabili(base))
    open(f'{img}/vivo-spesso.svg', 'w').write(con_variabili(base).replace(f'stroke-width="{NORM}"', f'stroke-width="{SPESSO}"'))
    n = 78; loghi = []; fondi = {}
    for fk, fn, fondo, mio, altri in FAMIGLIE:
        fondi[fk] = (fondo, NOMI_F[fk] + ' (giro 9)', fk)
        for k, nome, col in altri: fondi[k] = (col, nome, fk)
        ordine = [d for d in DETTAGLI if d[0] == mio] + [d for d in DETTAGLI if d[0] != mio]
        for dk, dn, col in ordine:
            s = colora(base, CREMA, col, fondo)
            open(f'{img}/{fk}-{dk}.svg', 'w').write(s)
            loghi.append({'n': n, 'fam': fk, 'k': dk, 'nome': dn, 'col': col, 'fondo': fondo, 'giro9': dk == mio,
                          'contrasto': round(c6.contrasto(col, fondo), 2)})
            n += 1
    # contrasti peggiori su tutti i fondi (anche quelli solo nello strumento)
    peggio = min((c6.contrasto(c, f[0]), k, fk) for _, k, c in DETTAGLI for fk, f in fondi.items())
    dmin = min((de2000(a[2], b[2]), a[0], b[0]) for a, b in itertools.combinations(DETTAGLI, 2))
    testo = {fk: round(c6.contrasto(CREMA, f[0]), 1) for fk, f in fondi.items()}
    json.dump({'loghi': loghi, 'fondi': fondi, 'dettagli': DETTAGLI, 'peggio': peggio, 'dmin': dmin, 'testo': testo},
              open(f'{out}/dati.json', 'w'), ensure_ascii=False)
    # file per le prove (linee più spesse) dei consigliati
    for f in ('blu-arancio', 'blu-oro', 'marrone-oro', 'verde-oro'):
        s = open(f'{img}/{f}.svg').read().replace(f'stroke-width="{NORM}"', f'stroke-width="{SPESSO}"')
        open(f'{img}/{f}-spesso.svg', 'w').write(s)
    for l in loghi: print(l['n'], l['fam'], l['nome'], l['contrasto'])
    print('peggior contrasto', peggio, 'differenza minima', dmin, 'crema', testo)
