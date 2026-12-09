# Nono giro: la scelta del cliente (Playfair + Raleway, tetto col comignolo, DESIDERI maiuscolo,
# data nel tetto) con i tre colori della ricerca (blu, terracotta, verde) al posto del sabbia,
# varianti della riga sotto e frasi di accompagnamento.
import re
from costruisci import *
import costruisci6 as c6
from costruisci5 import F, con_variabili, colora, TX, AC

RIGHE = {
    'gre':     'GEOMETRI & REAL ESTATE',
    'grep':    'GEOMETRI · REAL ESTATE',
    'prog':    'PROGETTI & REAL ESTATE',
    'tec':     'SERVIZI TECNICI & REAL ESTATE',
    'repart':  'REAL ESTATE & PARTNER',
    'partner': 'GEOMETRI · REAL ESTATE · PARTNER',
    'immo':    'GEOMETRI · IMMOBILIARE · PARTNER',
    'ip':      'IMMOBILIARE · PROGETTAZIONE',
    'gi':      'GEOMETRI & IMMOBILIARE',
}
FRASI = {
    'no':    'Nessuna frase',
    'rif':   'Un solo riferimento per la tua casa',
    'carta': 'Dalle carte alle chiavi',
    'rete':  'Con una rete di professionisti di fiducia',
}
PALETTE = {   # testo, accento, fondo, etichetta
    'sabbia':  ('#1E2724', '#C29A64', '#F3EEE4', 'Sabbia (la tua scelta)'),
    'blu1':    ('#1E2724', '#3D6A96', '#F3EEE4', 'Blu: solo tetto e linea'),
    'blu2':    ('#1D2A3F', '#3D6A96', '#F3EEE4', 'Blu: tutto blu'),
    'terra1':  ('#1E2724', '#B4623A', '#F3EEE4', 'Terracotta: solo tetto e linea'),
    'terra2':  ('#3B2A22', '#B4623A', '#F3EEE4', 'Terracotta: scritte marrone'),
    'verde1':  ('#1E2724', '#4F7A5A', '#F3EEE4', 'Verde: solo tetto e linea'),
    'verde2':  ('#1F3A2E', '#4F7A5A', '#F3EEE4', 'Verde: tutto verde'),
    'fblu':    ('#F3EEE4', '#8FB3D9', '#1D2A3F', 'Su fondo blu'),
    'fterra':  ('#F3EEE4', '#D9774F', '#3B2A22', 'Su fondo marrone'),
    'fverde':  ('#F3EEE4', '#9DBF9E', '#1F3A2E', 'Su fondo verde'),
}
SCHIARISCI = {'#3D6A96': '#8FB3D9', '#B4623A': '#D9774F', '#4F7A5A': '#9DBF9E'}
ITA = F(c6.ITA)

def disegna(riga='gre', frase='no'):
    c6.RIGHE[riga] = RIGHE[riga]
    d, (x0, y0, W, fondo) = c6.disegna('comignolo', 'maiuscolo', riga)
    if frase != 'no':
        wD = testo(F(c6.SER), 'DESIDERI', U, 0.08)[1]
        cF = 0.24 * U
        dF, wF = testo(ITA, FRASI[frase], cF, 0.02)
        if wF > wD * 0.92:
            cF *= wD * 0.92 / wF; dF, wF = testo(ITA, FRASI[frase], cF, 0.02)
        yF = fondo + 0.46 * U + cF
        d.path(dF, (wD - wF) / 2, yF, TX)
        d.g_testo(W + 20, yF, '← frase in Playfair corsivo')
        fondo = yF + 0.06 * U    # spazio per le discendenti del corsivo
    return d, (x0, y0, W, fondo)

SCELTI = [   # file, colori, riga, frase, titolo, perché
    ('q1', 'sabbia', 'gre', 'no', 'La tua scelta, in sabbia', 'Tetto col comignolo, DESIDERI maiuscolo, GEOMETRI & REAL ESTATE: il punto di partenza.'),
    ('q2', 'blu1', 'gre', 'no', 'Blu: solo tetto e linea', 'Scritte inchiostro, tetto e linea blu. Il blu è il colore più legato alla competenza.'),
    ('q3', 'blu2', 'gre', 'no', 'Blu: tutto blu', 'Scritte blu notte e tetto blu: più deciso, da studio tecnico.'),
    ('q4', 'terra1', 'gre', 'no', 'Terracotta: solo tetto e linea', 'Scritte inchiostro, tetto color coppo: il colore dei tetti toscani.'),
    ('q5', 'terra2', 'gre', 'no', 'Terracotta: scritte marrone', 'Scritte marrone scuro e tetto coppo: il più caldo dei tre.'),
    ('q6', 'verde1', 'gre', 'no', 'Verde: solo tetto e linea', 'Scritte inchiostro, tetto e linea verde salvia.'),
    ('q7', 'verde2', 'gre', 'no', 'Verde: tutto verde', 'Scritte verde bosco e tetto verde salvia: campagna e natura.'),
]

if __name__ == '__main__':
    out = os.path.join(QUI, 'out9'); cfg = os.path.join(out, 'cfg')
    os.makedirs(cfg, exist_ok=True)
    for r in RIGHE:
        for f in FRASI:
            dis, box = disegna(r, f)
            open(f'{cfg}/{r}-{f}.svg', 'w').write(con_variabili(svg(dis, box, margine=0.5 * U)))
    dati = {}
    for nome, pal, r, f, titolo, perche in SCELTI:
        dis, box = disegna(r, f)
        tx, a, fondo, _ = PALETTE[pal]
        base = svg(dis, box, margine=0.5 * U)
        v = {
            'colore': colora(base, tx, a),
            'costruzione': colora(svg(dis, box, guide=True, margine=0.9 * U), tx, a),
            'uncolore': colora(base, tx, tx),
            'negativo': colora(base, '#F3EEE4', SCHIARISCI.get(a, a)),
        }
        for k, s in v.items():
            open(f'{out}/{nome}-{k}.svg', 'w').write(s)
        dati[nome] = {'titolo': titolo, 'perche': perche, **v}
    # i tre colori su fondo scuro, per biglietto e social
    for pal in ('fblu', 'fterra', 'fverde'):
        tx, a, fondo, _ = PALETTE[pal]
        dis, box = disegna('gre', 'no')
        open(f'{out}/{pal}.svg', 'w').write(colora(svg(dis, box, margine=0.5 * U), tx, a, fondo))
    # le righe sotto e le frasi, sulla versione consigliata (terracotta, scritte inchiostro)
    tx, a, _, _ = PALETTE['terra1']
    for r in RIGHE:
        dis, box = disegna(r, 'no')
        open(f'{out}/riga-{r}.svg', 'w').write(colora(svg(dis, box, margine=0.5 * U), tx, a))
    for f in FRASI:
        if f == 'no': continue
        dis, box = disegna('gre', f)
        open(f'{out}/frase-{f}.svg', 'w').write(colora(svg(dis, box, margine=0.5 * U), tx, a))
    json.dump(dati, open(f'{out}/dati.json', 'w'))
    json.dump({'righe': RIGHE, 'frasi': FRASI, 'palette': {k: list(v) for k, v in PALETTE.items()}},
              open(f'{out}/scelte.json', 'w'), ensure_ascii=False)
    for k, (tx, a, f, n) in PALETTE.items():
        print(f'{k:7s} testo {c6.contrasto(tx, f):5.2f}  accento {c6.contrasto(a, f):4.2f}')
    print('ok', len(dati))
