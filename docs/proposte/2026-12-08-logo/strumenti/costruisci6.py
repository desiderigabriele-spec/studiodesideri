# Ottavo giro: la scelta del cliente (Playfair Display + Raleway, sabbia, data nel tetto)
# con varianti per allontanarla dal pacchetto di sigarette: forma del tetto, colori, nome in minuscolo,
# e la riga sotto (italiano / inglese).
import re
from costruisci import *
from costruisci5 import F, con_variabili, colora, TX, AC
import costruisci
costruisci.FEAT['lnum'] = True   # Raleway ha di serie le cifre «all'antica»: qui le voglio allineate

SER = 'playfair-display-latin-500-normal.woff2'
ITA = 'playfair-display-latin-500-italic.woff2'
SAN = 'raleway-latin-500-normal.woff2'

TETTI = {
    'base': 'Tetto semplice (il tuo)',
    'comignolo': 'Con il comignolo',
    'casa': 'Con la parete: casa aperta',
}
NOMI = {
    'maiuscolo': 'DESIDERI maiuscolo',
    'minuscolo': 'Desideri minuscolo',
    'corsivo': 'Desideri corsivo',
}
RIGHE = {
    'it': 'GEOMETRI & IMMOBILIARE',
    'punto': 'GEOMETRI · IMMOBILIARE',
    'e': 'GEOMETRI E IMMOBILIARE',
    'misto': 'GEOMETRI & REAL ESTATE',
    'en': 'SURVEYORS & REAL ESTATE',
    'geometry': 'GEOMETRY & REAL ESTATE',
}
PALETTE = {   # testo, accento, fondo, etichetta
    'sabbia':  ('#1E2724', '#C29A64', '#F3EEE4', 'Sabbia (la tua scelta)'),
    'coppo':   ('#1E2724', '#B4623A', '#F3EEE4', 'Coppo (terracotta)'),
    'verde':   ('#1F3A2E', '#C29A64', '#F3EEE4', 'Verde e sabbia'),
    'fverde':  ('#F3EEE4', '#C29A64', '#1F3A2E', 'Su fondo verde'),
    'fscuro':  ('#F3EEE4', '#C29A64', '#1E2724', 'Su fondo scuro'),
    'mono':    ('#1E2724', '#1E2724', '#F3EEE4', 'Un colore solo'),
}
SCHIARISCI = {'#B4623A': '#D9774F'}

def disegna(tetto='base', nome='maiuscolo', riga='it'):
    fN = F(ITA if nome == 'corsivo' else SER); fS = F(SAN)
    d = Disegno()
    cS = 0.42 * U; gap = 0.36 * U; w = T * 0.9
    if nome == 'maiuscolo':
        cD = U; dD, wD = testo(fN, 'DESIDERI', cD, 0.08)
    else:
        # in minuscolo il nome si stringe: lo alzo finché è largo quanto il maiuscolo meno il 15 %
        ref = testo(F(SER), 'DESIDERI', U, 0.08)[1] * 0.85
        tr = 0.02 if nome == 'minuscolo' else 0.0
        cD = U * ref / testo(fN, 'Desideri', U, tr)[1]
        dD, wD = testo(fN, 'Desideri', cD, tr)
    dS, wS = testo(fS, 'STUDIO', cS, 0.26)
    yS = cS; yD = cS + gap + cD
    d.path(dS, 0, yS, TX); d.path(dD, 0, yD, TX)
    ye = cS + gap / 2
    xl = wS + 0.42 * U
    casa = tetto == 'casa'
    xr = wD + (0.34 * U if casa else 0); xc = (xl + xr) / 2
    W = xr                                  # larghezza totale del disegno
    yg = yD + 0.3 * U
    if casa:
        d.linea([(xl, ye), (xc, 0), (xr, ye), (xr, yg), (0, yg)], AC, w)
    else:
        d.linea([(xl, ye), (xc, 0), (xr, ye)], AC, w)
        d.linea([(0, yg), (W, yg)], AC, w)
    pend = ye / ((xr - xl) / 2)
    if tetto == 'comignolo':
        # comignolo sulla falda destra, a 0,42 tra colmo e gronda; la cima all'altezza del colmo
        cw = 0.24 * U
        x1 = xc + (xr - xc) * 0.42; x2 = x1 + cw
        yt = 0.0
        d.linea([(x1, pend * (x1 - xc)), (x1, yt), (x2, yt), (x2, pend * (x2 - xc))], AC, w)
    # data sotto il colmo
    cY = 0.15 * U
    dY, wY = testo(fS, 'DAL 1985', cY, 0.3)
    yb = ye - 0.07 * U
    meta = (xr - xl) / 2 * ((yb - cY) / ye)
    assert wY / 2 + 0.1 * U < meta, (tetto, nome, 'data troppo larga per il tetto')
    d.path(dY, xc - wY / 2, yb, TX)
    # riga sotto: corpo 0,2 U, ma mai più larga del nome
    s = RIGHE[riga]
    cG = 0.2 * U
    dG, wG = testo(fS, s, cG, 0.3)
    if wG > wD:
        cG *= wD / wG; dG, wG = testo(fS, s, cG, 0.3)
    yT = yg + 0.36 * U + cG
    d.path(dG, (wD - wG) / 2, yT, TX)
    fondo = yT
    # guide
    d.g_oriz(0, -15, W + 15, 'colmo = cima di STUDIO'); d.g_oriz(ye, -15, W + 15)
    d.g_oriz(yD, -15, W + 15); d.g_oriz(yg, -15, W + 15, 'linea di terra')
    d.g_vert(0, -20, fondo + 15); d.g_vert(W, -20, fondo + 15); d.g_vert(xc, -20, ye)
    d.g_testo(xl + 10, ye + 26, f'falde a {math.degrees(math.atan(pend)):.0f}°')
    if casa: d.g_testo(W + 20, (ye + yg) / 2, '← parete a 0,34 U')
    if tetto == 'comignolo': d.g_testo(W + 20, 0.42 * U, '← comignolo 0,24 U')
    if nome != 'maiuscolo': d.g_testo(W + 20, yD - 0.1 * U, f'← nome alto {cD / U:.2f} U')
    return d, (0, 0, W, fondo)

SCELTI = [   # nome file, tetto, nome, colori, titolo, perché
    ('p1', 'base', 'maiuscolo', 'sabbia', 'La tua scelta', 'Playfair, sabbia, data nel tetto: è il punto di partenza. Il tetto a punta, l\'oro e il nome tutto maiuscolo insieme ricordano il pacchetto di sigarette.'),
    ('p2', 'base', 'maiuscolo', 'coppo', 'Coppo', 'Tutto uguale, ma tetto e linea color coppo toscano invece dell\'oro. Il tetto torna a essere un tetto, non una decorazione dorata.'),
    ('p3', 'comignolo', 'maiuscolo', 'sabbia', 'Il comignolo', 'Stesso oro, ma il comignolo trasforma la «V» in una casa vera. Basta un dettaglio.'),
    ('p4', 'casa', 'maiuscolo', 'sabbia', 'Casa aperta', 'Il tetto scende con una parete fino alla linea di terra: il nome sta dentro una casa aperta a sinistra.'),
    ('p5', 'base', 'minuscolo', 'sabbia', 'Desideri minuscolo', 'Il nome con le minuscole è più accogliente e meno «etichetta». È un cognome, si legge come una firma.'),
    ('p6', 'base', 'corsivo', 'sabbia', 'Desideri corsivo', 'Il corsivo di Playfair: più personale, da studio di famiglia. Tetto e data come li hai scelti.'),
    ('p7', 'comignolo', 'maiuscolo', 'coppo', 'Coppo e comignolo', 'Le due mosse più forti insieme: colore dei tetti toscani e comignolo. Della sigaretta non resta niente.'),
    ('p8', 'casa', 'minuscolo', 'coppo', 'Casa aperta, coppo, minuscolo', 'La versione più «casa»: parete, colore coppo, nome in minuscolo.'),
    ('p9', 'comignolo', 'maiuscolo', 'verde', 'Verde e sabbia', 'Tieni l\'oro, ma le scritte in verde bosco: l\'oro sul verde fa pensare alla campagna, non al nero e oro del pacchetto.'),
    ('p10', 'comignolo', 'maiuscolo', 'fverde', 'Su fondo verde', 'Per insegna, biglietto e profilo social: crema e sabbia su verde bosco.'),
]

def contrasto(a, b):
    def L(h):
        c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        c = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c]
        return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]
    a, b = L(a), L(b); return (max(a, b) + .05) / (min(a, b) + .05)

if __name__ == '__main__':
    out = os.path.join(QUI, 'out8'); cfg = os.path.join(out, 'cfg')
    os.makedirs(cfg, exist_ok=True)
    for t in TETTI:
        for n in NOMI:
            for r in RIGHE:
                dis, box = disegna(t, n, r)
                open(f'{cfg}/{t}-{n}-{r}.svg', 'w').write(con_variabili(svg(dis, box, margine=0.5 * U)))
    dati = {}
    for nome, t, n, pal, titolo, perche in SCELTI:
        dis, box = disegna(t, n, 'it')
        tx, a, fondo, _ = PALETTE[pal]
        base = svg(dis, box, margine=0.5 * U)
        scuro = pal in ('fverde', 'fscuro')
        v = {
            'colore': colora(base, tx, a, fondo if scuro else None),
            'costruzione': colora(svg(dis, box, guide=True, margine=0.9 * U), tx, a, fondo if scuro else None),
            'uncolore': colora(base, '#1E2724', '#1E2724'),
            'negativo': colora(base, '#F3EEE4', SCHIARISCI.get(a, a)),
        }
        for k, s in v.items():
            open(f'{out}/{nome}-{k}.svg', 'w').write(s)
        dati[nome] = {'titolo': titolo, 'perche': perche, **v}
    # la riga sotto, provata sulla versione consigliata (coppo e comignolo)
    tx, a, _, _ = PALETTE['coppo']
    for r in RIGHE:
        dis, box = disegna('comignolo', 'maiuscolo', r)
        open(f'{out}/riga-{r}.svg', 'w').write(colora(svg(dis, box, margine=0.5 * U), tx, a))
    json.dump(dati, open(f'{out}/dati.json', 'w'))
    json.dump({'tetti': TETTI, 'nomi': NOMI, 'righe': RIGHE,
               'palette': {k: list(v) for k, v in PALETTE.items()}}, open(f'{out}/scelte.json', 'w'), ensure_ascii=False)
    for k, (tx, a, f, n) in PALETTE.items():
        print(f'{k:7s} testo {contrasto(tx, f):5.2f}  accento {contrasto(a, f):4.2f}')
    print('coppo chiaro su scuro', round(contrasto('#D9774F', '#1E2724'), 2))
    print('ok', len(dati))
